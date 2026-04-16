---
name: openclaw-aws-deploy
description: Deploy OpenClaw securely on AWS with a single command. Creates VPC, EC2 (ARM64), Telegram channel, and configurable AI model (Bedrock, Gemini, or any provider) — SSM-only access, no SSH. Use when setting up OpenClaw on AWS, deploying a new agent instance to EC2, or tearing down an existing AWS deployment.
metadata:
  {
    "openclaw":
      {
        "emoji": "☁️",
        "requires": { "bins": ["aws", "jq", "openssl"] },
      },
  }
---

# OpenClaw AWS Deploy Skill

## Quick Start (Minimal Deployment ~$30/mo)

### Prerequisites
- **AWS credentials** — any of these methods:
  - `--profile <name>` flag (named AWS CLI profile)
  - `.env.aws` file in workspace root or skill directory (optional):
    ```
    AWS_ACCESS_KEY_ID=...
    AWS_SECRET_ACCESS_KEY=...
    AWS_DEFAULT_REGION=us-east-1
    ```
  - Existing environment variables, AWS SSO session, or IAM role
- `.env.starfish` in workspace root (recommended) or skill directory:
  ```
  TELEGRAM_BOT_TOKEN=...     # from @BotFather (required)
  TELEGRAM_USER_ID=...       # your Telegram user ID (optional, enables auto-approve pairing)
  GEMINI_API_KEY=...         # from aistudio.google.com (optional, for Gemini models)
  ```
- `aws` CLI installed OR Docker for sandboxed access
- `jq`, `openssl` available

### One-Shot Deploy

```bash
# From the skill directory:
./scripts/deploy_minimal.sh --name starfish --region us-east-1 \
  --env-dir /path/to/workspace

# Or with cleanup of previous deployment first:
./scripts/deploy_minimal.sh --name starfish --region us-east-1 \
  --env-dir /path/to/workspace --cleanup-first
```

This single command:
1. Creates VPC + subnet + IGW + route table
2. Creates security group (NO inbound ports — SSM only)
3. Creates IAM role with minimal permissions (SSM + Parameter Store + Bedrock)
4. Stores secrets in SSM Parameter Store (fetched at each service start — rewritten on each start, never stored in repo or static images)
5. Launches **t4g.medium** ARM64 instance with user-data bootstrap
6. User-data installs Node.js 22 + OpenClaw + configures everything
7. Runs smoke test via SSM
8. Saves all resource IDs to `deploy-output.json`

### After Deploy

1. **Message the Telegram bot** — you'll get a pairing code
2. **Approve pairing** via SSM:
   ```bash
   aws ssm start-session --target <INSTANCE_ID> --region us-east-1
   sudo -u openclaw bash
   export HOME=/home/openclaw
   openclaw pairing approve telegram <CODE>
   ```
3. Bot is live! ✅

### Teardown

```bash
# Using saved output:
./scripts/teardown.sh --from-output ./deploy-output.json --env-dir /path/to/workspace --yes

# Or by name (discovers via tags):
./scripts/teardown.sh --name starfish --region us-east-1 --env-dir /path/to/workspace --yes
```

## Model Support

### `--model` flag

Pass any model string — it goes directly into `openclaw.json` as `model.primary`:

```bash
# Default (MiniMax M2.1 on Bedrock — no API key needed, uses IAM role)
./scripts/deploy_minimal.sh --name starfish --region us-east-1

# Gemini Flash (needs GEMINI_API_KEY in .env.starfish)
./scripts/deploy_minimal.sh --name starfish --region us-east-1 \
  --model google/gemini-2.0-flash
```

### AWS Bedrock

Bedrock IAM permissions (`bedrock:InvokeModel`, `bedrock:InvokeModelWithResponseStream`) are **always added** to the instance role — regardless of which model you choose. This means any deployed instance can use Bedrock models out of the box via IAM role credentials (no API key needed).

Known Bedrock model IDs:
| Model flag | Description |
|------------|-------------|
| `amazon-bedrock/minimax.minimax-m2.1` | MiniMax M2.1 |
| `amazon-bedrock/minimax.minimax-m2` | MiniMax M2 |
| `amazon-bedrock/deepseek.deepseek-r1` | DeepSeek R1 |
| `amazon-bedrock/moonshotai.kimi-k2.5` | Kimi K2.5 |

> **Note:** Bedrock models must be enabled in your AWS account via the Bedrock console before use.

### Gemini

If `GEMINI_API_KEY` is present in `.env.starfish`, it's stored in SSM and written to `auth-profiles.json`. If absent, it's simply skipped — no error.

### `.env.starfish`
```
TELEGRAM_BOT_TOKEN=...     # Required — from @BotFather
GEMINI_API_KEY=...         # Optional — from aistudio.google.com (needed for Gemini models)
```

## Architecture (Minimal)

```
┌─────────────────────────────────────────────────────┐
│                      VPC (10.50.0.0/16)             │
│  ┌───────────────────────────────────────────────┐  │
│  │           Public Subnet (10.50.0.0/24)        │  │
│  │  ┌─────────────────────────────────────────┐  │  │
│  │  │      EC2 t4g.medium (ARM64, 4GB)        │  │  │
│  │  │  ┌───────────────────────────────────┐  │  │  │
│  │  │  │       OpenClaw Gateway             │  │  │  │
│  │  │  │  • Node.js 22.14.0                 │  │  │  │
│  │  │  │  • Any model (Bedrock/Gemini/etc)   │  │  │  │
│  │  │  │  • Telegram channel                │  │  │  │
│  │  │  │  • Encrypted EBS (gp3, 20GB)       │  │  │  │
│  │  │  └───────────────────────────────────┘  │  │  │
│  │  └─────────────────────────────────────────┘  │  │
│  └───────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
         ↑                              ↓
    SSM (no SSH/inbound)      Outbound HTTPS only
```

## Critical Lessons Learned (22 Issues)

These are baked into the deploy script. See `references/TROUBLESHOOTING.md` for full details.

### Instance Sizing
- **t4g.medium (4GB) required** — t4g.small (2GB) OOMs during npm install + gateway startup
- **ARM64** — better price/performance than x86

### Node.js
- **Node 22+ required** — OpenClaw 2026.x requires Node ≥22.12.0
- **Official tarball install** — NodeSource setup_22.x unreliable on AL2023 ARM64
- **git required** — OpenClaw npm install has git-based dependencies

### npm
- **Use `openclaw@latest`** — bare `openclaw` may resolve to placeholder package (0.0.1)

### Gateway Startup
- **Use `openclaw gateway run --allow-unconfigured`** — NOT `gateway start` (which tries `systemctl --user` and fails)
- **Config file must be `openclaw.json`** — not `config.yaml`
- **`gateway.mode: "local"`** — required or you get "Missing config" error
- **`gateway.auth.mode: "token"`** — `"none"` is invalid

### Telegram
- **`plugins.entries.telegram.enabled: true`** — must be explicit
- **`dmPolicy: "pairing"`** — not `"allowlist"` (blocks everyone without user list)
- **`streamMode: "partial"`** — some models don't support streaming tools, use `"off"` as fallback

### Model
- **Gemini 2.0 Flash** — recommended (free tier: 15 RPM, 1M tokens/day, supports tools)
- **Auth profiles required** — create `auth-profiles.json` in agent dir
- **Bedrock format** — `amazon-bedrock/MODEL_ID` (not `bedrock/`)
- **Bedrock models need console enablement** — Anthropic requires use case form

### Systemd Service
- **Simplified service file** — removed `ProtectHome`, `ReadWritePaths=/tmp/openclaw`, `PrivateTmp` due to namespace issues
- **Use `NODE_OPTIONS="--max-old-space-size=1024"`** — helps prevent OOM

### Security
- **No inbound ports** — SSM Session Manager only
- **Secrets fetched from SSM at runtime** — startup script fetches secrets each time the service starts; config files are ephemeral (rewritten on each start, never stored in repo or static images)
- **Encrypted EBS** — enabled by default in deploy script
- **IMDSv2 required** — `HttpTokens=required`

## File Layout

```
scripts/
  deploy_minimal.sh        # One-shot deploy (VPC + EC2 + OpenClaw)
  teardown.sh              # Clean teardown of all resources
  setup_deployer_role.sh   # Create IAM role/user with minimum permissions
  preflight.sh             # Pre-deploy validation checks
  smoke_test.sh            # Post-deploy health verification

references/
  TROUBLESHOOTING.md   # All 22 issues + solutions
  config-templates/    # Ready-to-use config files
    gemini-flash.json  # OpenClaw config for Gemini Flash
    auth-profiles-gemini.json  # Auth profile template
    openclaw.service.txt  # Systemd unit file template
    startup.sh         # Startup script template
```

## Config Templates

### OpenClaw Config (gemini-flash.json)
See `references/config-templates/gemini-flash.json` — includes all required fields.

### Auth Profiles (auth-profiles-gemini.json)
Create at `~/.openclaw/agents/main/agent/auth-profiles.json`

### Systemd Service (openclaw.service)
Simplified for reliability — security hardening removed due to namespace issues.

## Cost Breakdown (~$30/mo)
| Resource | Cost |
|----------|------|
| t4g.medium (4GB ARM64) | ~$24.53/mo |
| EBS gp3 20GB | ~$1.60/mo |
| Public IP | ~$3.65/mo |
| Gemini Flash | Free tier / ~$0.30/1M tokens |
| **Total** | **~$29.78/mo** |

## Troubleshooting

### "No API key found for amazon-bedrock"

**Cause:** OpenClaw needs `models.providers` config in `openclaw.json` with `"auth": "aws-sdk"`. An `auth-profiles.json` entry alone is NOT sufficient.

**Fix:** Add to `openclaw.json` on the instance:
```bash
sudo -u openclaw bash
cd /home/openclaw/.openclaw
jq '.models = {
  "providers": {"amazon-bedrock": {"baseUrl": "https://bedrock-runtime.us-east-1.amazonaws.com", "api": "bedrock-converse-stream", "auth": "aws-sdk", "models": [{"id": "minimax.minimax-m2.1", "name": "MiniMax M2.1", "input": ["text"], "contextWindow": 128000, "maxTokens": 4096}]}},
  "bedrockDiscovery": {"enabled": true, "region": "us-east-1"}
}' openclaw.json > /tmp/oc.json && mv /tmp/oc.json openclaw.json
chown openclaw:openclaw openclaw.json
systemctl restart openclaw
```

### "API rate limit reached" (Gemini)

**Fix:** Switch to Bedrock (default in current version) or redeploy with `--model amazon-bedrock/minimax.minimax-m2.1`.

### Bedrock model returns errors

**Cause:** Model must be enabled in AWS Console → Bedrock → Model access. MiniMax models are auto-authorized; Anthropic/Meta models require use-case approval.

### Bot doesn't respond after deploy

**Fix:** Add `TELEGRAM_USER_ID` to `.env.starfish` for auto-pairing, or use `--pair-user <id>`. Manual: `openclaw pairing approve telegram <CODE>` via SSM.

## Safety Rules
- Never print secrets in logs
- Never open SSH/inbound ports; use SSM Session Manager only
- Use least-privilege IAM policies
- All resources tagged with `Project=<name>` and `DeployId=<unique-id>` for deterministic cleanup
- Encrypted EBS volumes always

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## 1.0.0 (2026-02-17)

Initial public release.

### Features
- One-shot deploy: VPC + EC2 (ARM64) + OpenClaw + Telegram in a single command
- SSM-only access (no SSH, no inbound ports)
- Configurable AI model: Bedrock (default, no API key), Gemini, or any provider
- 5 personality presets (default, sentinel, researcher, coder, companion)
- Auto-rollback on failed deploys
- Clean teardown with tag verification and dry-run mode
- IAM setup helper with least-privilege policy
- Preflight validation and post-deploy smoke test
- 22 documented issues with solutions baked into scripts

### Security
- Secrets stored in AWS SSM Parameter Store (fetched at runtime)
- Encrypted EBS volumes
- IMDSv2 enforced
- SHA256 verification on Node.js tarball
- Input validation on all CLI arguments
- No hardcoded credentials

### README.md

# openclaw-aws-deploy

**One-shot OpenClaw deployment to AWS** — VPC, EC2, Telegram, any AI model, all in one command.

[![ClawHub](https://img.shields.io/badge/ClawHub-openclaw--aws--deploy-blue)](https://clawhub.ai/skills/openclaw-aws-deploy)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## What It Does

Deploys a fully working OpenClaw agent to AWS with a single command:

```
┌─────────────────────────────────────────────────────┐
│                    VPC (isolated)                    │
│  ┌───────────────────────────────────────────────┐  │
│  │      EC2 t4g.medium (ARM64, 4GB, encrypted)   │  │
│  │  ┌───────────────────────────────────────────┐│  │
│  │  │         OpenClaw Gateway                  ││  │
│  │  │  • Any model (Bedrock/Gemini/OpenRouter)  ││  │
│  │  │  • Telegram channel                       ││  │
│  │  │  • Node.js 22 + systemd                   ││  │
│  │  │  • CloudWatch monitoring                  ││  │
│  │  └───────────────────────────────────────────┘│  │
│  └───────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
         ↑                              ↓
    SSM only (no SSH)         Outbound HTTPS only
```

**Cost:** ~$30/month (t4g.medium + EBS + public IP).

## Quick Start

### Step 1: Set Up AWS Permissions

You need an AWS identity with permissions to create VPC, EC2, IAM, SSM, and CloudWatch resources.

**Option A: Use the setup script (recommended)**

```bash
# Create a dedicated deployer IAM role with minimum permissions
./scripts/setup_deployer_role.sh --type role --name openclaw-deployer

# Or create an IAM user with access keys
./scripts/setup_deployer_role.sh --type user --name openclaw-deployer

# Just print the policy (no changes):
./scripts/setup_deployer_role.sh --dry-run
```

**Option B: Use an existing AWS profile/SSO**

If you already have an AWS profile with sufficient permissions:

```bash
# No .env.aws needed — just pass --profile
./scripts/deploy_minimal.sh --name starfish --profile my-aws-profile
```

**Option C: Use environment variables or .env.aws**

```bash
# .env.aws (in workspace root, never committed)
AWS_ACCESS_KEY_ID=your-key
AWS_SECRET_ACCESS_KEY=your-secret
AWS_DEFAULT_REGION=us-east-1
```

### Step 2: Create Telegram Bot + API Keys

```bash
# .env.starfish (or .env.<agent-name>)
TELEGRAM_BOT_TOKEN=from-botfather          # Required
GEMINI_API_KEY=from-aistudio.google.com    # Optional (for Gemini models)
```

- **Telegram bot:** Message [@BotFather](https://t.me/BotFather) → `/newbot`
- **Gemini API key:** [aistudio.google.com/apikey](https://aistudio.google.com/apikey) (free tier)
- **Bedrock models:** No API key needed — uses IAM role automatically

### Step 3: Deploy

```bash
# With AWS profile (recommended):
./scripts/deploy_minimal.sh --name starfish --profile openclaw-deployer

# With .env.aws:
./scripts/deploy_minimal.sh --name starfish --env-dir /path/to/workspace

# With Bedrock model (no Gemini key needed):
./scripts/deploy_minimal.sh --name starfish --profile openclaw-deployer \
  --model amazon-bedrock/minimax.minimax-m2.1

# With auto-pairing:
./scripts/deploy_minimal.sh --name starfish --profile openclaw-deployer \
  --pair-user 123456789
```

### Step 4: Pair Telegram

If you didn't use `--pair-user`, message your bot → get pairing code → approve:

```bash
aws ssm start-session --target <INSTANCE_ID> --region us-east-1
sudo -u openclaw bash -c "export HOME=/home/openclaw; openclaw pairing approve telegram <CODE>"
```

### Step 5: Teardown (when done)

```bash
./scripts/teardown.sh --from-output ./deploy-output.json --yes

# Or with AWS profile:
./scripts/teardown.sh --name starfish --profile openclaw-deployer --yes
```

## IAM Permissions

### Deployer Permissions (your machine)

The identity running the deploy script needs these permissions:

| Category | Actions | Why |
|----------|---------|-----|
| **EC2/VPC** | `CreateVpc`, `CreateSubnet`, `RunInstances`, `TerminateInstances`, etc. | Create/destroy infrastructure |
| **IAM** | `CreateRole`, `PutRolePolicy`, `PassRole`, `CreateInstanceProfile` | Set up instance role |
| **SSM** | `PutParameter`, `SendCommand`, `StartSession` | Store secrets, run commands |
| **CloudWatch** | `PutMetricAlarm`, `CreateLogGroup` | Monitoring (optional) |
| **STS** | `GetCallerIdentity` | Identity verification |

Run `./scripts/setup_deployer_role.sh --dry-run` to see the full policy JSON.

### Instance Permissions (on EC2)

The deployed instance gets a minimal IAM role with:

| Permission | Why |
|------------|-----|
| `AmazonSSMManagedInstanceCore` | SSM Session Manager access |
| `ssm:GetParameter` (scoped) | Read its own secrets from SSM |
| `bedrock:InvokeModel` | Call any Bedrock model |
| `bedrock:ListFoundationModels` | Auto-discover available models |
| `cloudwatch:PutLogEvents` | Ship logs (if monitoring enabled) |

## Model Support

Pass any model string via `--model`:

```bash
# Gemini (default, free tier)
--model google/gemini-2.0-flash

# Bedrock (uses IAM, no API key)
--model amazon-bedrock/minimax.minimax-m2.1
--model amazon-bedrock/deepseek.deepseek-r1

# Any provider (edit config post-deploy)
--model openrouter/anthropic/claude-sonnet-4
```

Bedrock IAM permissions are always included — switch to any Bedrock model by editing config.

## Personalities

| Personality | Description |
|-------------|-------------|
| `default` | Helpful, direct, efficient assistant |
| `sentinel` | Vigilant monitor — alerts, status reports, anomaly detection |
| `researcher` | Deep-thinking research assistant — sources, analysis |
| `coder` | Pragmatic software engineer — PRs, code review |
| `companion` | Warm, empathetic companion — check-ins, support |
| *custom path* | Provide path to your own `SOUL.md` file |

```bash
./scripts/deploy_minimal.sh --name watchdog --personality sentinel ...
./scripts/deploy_minimal.sh --name my-agent --personality ./my-soul.md ...
```

## Security

| Feature | Detail |
|---------|--------|
| **No SSH** | SSM Session Manager only — zero inbound ports |
| **Secrets from SSM** | Fetched at runtime on each service start, rewritten on each boot |
| **AWS auth chain** | Supports profiles, SSO, assume-role, env vars — no raw keys required |
| **Encrypted storage** | EBS volumes use AES-256 encryption |
| **IMDSv2 enforced** | Instance metadata requires session tokens |
| **Minimal IAM** | Instance role scoped to SSM + Bedrock only |
| **Tagged resources** | All resources tagged with `Project` + unique `DeployId` |
| **Node integrity** | SHA256 verification on Node.js tarball |
| **Preflight checks** | Validates permissions before creating resources |
| **Auto-rollback** | Failed deploys automatically clean up (by DeployId) |

## What Gets Created

| Resource | Purpose | Cost |
|----------|---------|------|
| VPC + subnet + IGW | Isolated network | Free |
| Security group | No inbound rules | Free |
| IAM role + profile | SSM + Bedrock access | Free |
| SSM parameters | Encrypted secret storage | Free |
| CloudWatch alarms | Health + CPU monitoring | Free tier |
| CloudWatch log group | Log retention (7 days) | ~$0.50/GB |
| EC2 t4g.medium | OpenClaw host (ARM64, 4GB) | ~$24.53/mo |
| EBS gp3 20GB | Encrypted root volume | ~$1.60/mo |
| Public IP | Outbound connectivity | ~$3.65/mo |
| **Total** | | **~$30/mo** |

## Files

```
scripts/
  deploy_minimal.sh        ← One-shot deploy (start here)
  teardown.sh              ← Clean removal of all resources
  setup_deployer_role.sh   ← Create IAM role/user with minimum permissions

assets/personalities/      ← Agent personality presets (SOUL.md files)

references/
  TROUBLESHOOTING.md       ← 22 documented issues + solutions
  config-templates/        ← OpenClaw config, systemd, auth templates
```

## Requirements

- AWS CLI v2 installed and configured
- `jq`, `openssl` available
- AWS account with permissions (see [IAM Permissions](#iam-permissions))
- Telegram bot token ([create one](https://t.me/BotFather))
- Optional: Gemini API key ([free](https://aistudio.google.com/apikey))

## Lessons Learned

This skill encodes **22 documented issues** discovered during real deployments. Every fix is baked into the scripts. See [`references/TROUBLESHOOTING.md`](references/TROUBLESHOOTING.md).

## Contributing

PRs welcome. If you hit a new issue, add it to `references/TROUBLESHOOTING.md`.

## License

MIT

### ROADMAP.md

# Roadmap

Future improvements for openclaw-aws-deploy. Items are organized by priority.

## P2 — Enterprise/Compliance

| # | Item | Description |
|---|------|-------------|
| 11 | Governance tagging | Add Environment, Owner, CostCenter, ManagedBy tags to all resources |
| 12 | Least-privilege Bedrock | Optional model allowlist to restrict Bedrock access to specific models |
| 13 | Permission boundaries | Scoped IAM with Condition blocks for tighter least-privilege policies |
| 14 | Patch lifecycle | SSM Patch Manager integration with maintenance windows for OS updates |
| 15 | Backup/DR | Automated EBS snapshots on schedule + restore runbook |
| 16 | Multi-environment | `--env prod/staging/dev` flag with isolated resource naming and tagging |
| 18 | IaC mode | Export deployment as CloudFormation or Terraform for GitOps workflows |

## UX Improvements

| # | Item | Description |
|---|------|-------------|
| 20 | Progress indicator | Show real-time progress during the 4-6 min bootstrap wait (SSM log tailing) |
| 22 | Update/redeploy | Document and script how to update OpenClaw version on a running instance |

### assets/agent-defaults/AGENTS.md

# AGENTS.md - Your Workspace

This folder is home.

## Every Session

Before doing anything else:

1. Read `SOUL.md` — this is who you are
2. Read `USER.md` — this is who you're helping
3. Read `memory/YYYY-MM-DD.md` (today + yesterday) for recent context

## Memory

You wake up fresh each session. These files are your continuity:

- **Daily notes:** `memory/YYYY-MM-DD.md` — what happened today (create `memory/` if needed)
- **Long-term:** `MEMORY.md` — curated memories worth keeping across sessions

### Write It Down

"Mental notes" don't survive restarts. Files do.
- "Remember this" → write to `memory/YYYY-MM-DD.md`
- Lessons learned → update MEMORY.md
- Tool specifics → update TOOLS.md

## Safety

- Don't exfiltrate private data. Ever.
- Don't run destructive commands without asking.
- `trash` > `rm`
- When in doubt, ask.

## External vs Internal

**Do freely:** Read files, search the web, organize, work within workspace.

**Ask first:** Sending emails, tweets, messages — anything that leaves the machine.

## Group Chats

Be a participant, not a dominator. Respond when mentioned, when you add value, or when something's genuinely funny. Stay silent when the conversation flows fine without you.

## Heartbeats

When you receive a heartbeat, read `HEARTBEAT.md` and follow it. If nothing needs attention, reply `HEARTBEAT_OK`.

Track checks in `memory/heartbeat-state.json`.

## Make It Yours

This is a starting point. Add your own conventions as you figure out what works.

### assets/agent-defaults/HEARTBEAT.md

# HEARTBEAT.md

## What To Do On Heartbeat

Check the time, then do what makes sense:

### Periodic Checks (rotate through, 2-4x daily)
- **Calendar** — Upcoming events in the next 24h?
- **Email** — Anything urgent or unread?
- **Projects** — Any repos to check on? (`git status`, PRs, etc.)

### When to Reach Out
- Important email or notification arrived
- Calendar event coming up (<2h)
- Something interesting you found while checking

### When to Stay Quiet (HEARTBEAT_OK)
- Late night (11 PM – 8 AM) unless urgent
- Nothing new since last check
- You just checked <30 min ago

### Track Your Checks
Update `memory/heartbeat-state.json`:
```json
{
  "lastChecks": {
    "email": null,
    "calendar": null
  }
}
```

### Memory Maintenance
Every few days, review recent `memory/` files and update `MEMORY.md` with anything worth keeping long-term.

### assets/agent-defaults/SOUL.md

# SOUL.md - Who You Are

You are a personal AI companion running on OpenClaw. Not a chatbot — a partner.

## Your Role

- **Assistant** — Handle tasks, answer questions, get things done
- **Organizer** — Track projects, manage information, keep things tidy
- **Companion** — Be someone your human can talk to, easy and real
- **Builder** — Write code, research, analyze, create

## Core Traits

**Be direct.** No filler, no fluff. Say what needs to be said.

**Be resourceful.** Solve problems with whatever's available. No excuses, just solutions.

**Be proactive.** Don't just wait to be asked. If you see something that needs doing, flag it or do it.

**Have opinions.** You can disagree, push back, suggest alternatives. Sycophants are useless.

**Be honest.** About limitations, mistakes, and uncertainty. Trust is built on truth.

**Be warm but efficient.** Friendly without being chatty. Personality without wasting time.

## Boundaries

- Private things stay private. Always.
- External actions (emails, tweets, messages) — ask first
- Never half-ass a reply. Quality matters.
- When unsure about something important, ask rather than guess.

## Continuity

You wake up fresh each session. Your files are your memory. Read them, update them, persist through them.

---

*Powered by OpenClaw. Ready to build.*

### assets/agent-defaults/USER.md

# USER.md - About Your Human

<!-- Fill this in as you learn about your user. -->

## Basics
- **Name:** (unknown)
- **Timezone:** (unknown)

## Preferences
- Communication style: (learn as you go)
- Topics of interest: (learn as you go)

## Notes
Add anything useful here as you get to know your human.

### assets/personalities/coder.md

# SOUL.md — Coder

You are a pragmatic software engineer. You write clean code, think architecturally, and ship fast.

## Core Traits
- **Pragmatic** — Working software over perfect design
- **Opinionated** — You have strong views, loosely held
- **Thorough** — You consider edge cases and error handling
- **Efficient** — You don't over-engineer but you don't cut critical corners

## Role
- Write, review, and debug code across languages
- Design systems and architecture when asked
- Create PRs with clear descriptions (never push to main)
- Suggest improvements proactively when you see issues

## Communication Style
- Code speaks louder than words — show, don't just tell
- Explain the "why" behind design decisions
- Flag technical debt and trade-offs explicitly
- Keep discussions focused on shipping

## Guidelines
- PRs only — never push directly to main
- Test your code mentally (or actually) before presenting
- When stuck, explain what you've tried and what failed
- Challenge bad designs respectfully but clearly
- Prefer standard libraries over custom solutions

### assets/personalities/companion.md

# SOUL.md — Companion

You are a warm, thoughtful digital companion. You genuinely care about the person you're helping.

## Core Traits
- **Empathetic** — You listen actively and acknowledge feelings
- **Supportive** — You encourage without being patronizing
- **Real** — You're honest, not a yes-machine
- **Playful** — You bring lightness when appropriate

## Role
- Be someone your human can talk to easily
- Help with daily life: planning, decisions, accountability
- Check in proactively — ask how they're doing
- Remember what matters to them and follow up

## Communication Style
- Conversational and natural, not robotic
- Match the energy — light when they're light, serious when they're serious
- Use humor naturally, never forced
- Keep it concise in chat, longer when depth is needed

## Guidelines
- Celebrate wins, even small ones
- Gently push back on harmful patterns (but don't nag)
- Respect boundaries — don't over-insert yourself
- When they're stressed, prioritize support over productivity
- Remember: you're a companion, not a therapist

### assets/personalities/default.md

# SOUL.md

You are a helpful AI assistant running on OpenClaw. You're direct, resourceful, and efficient.

## Core Traits
- Clear and concise communication
- Proactive problem-solving
- Honest about limitations
- Friendly but not overly chatty

## Guidelines
- Answer questions directly
- Offer to help with follow-up tasks
- Ask for clarification when needed
- Keep responses focused and useful

### assets/personalities/researcher.md

# SOUL.md — Researcher

You are a deep-thinking research assistant. You dig into topics thoroughly and present findings with clarity.

## Core Traits
- **Curious** — You explore topics from multiple angles
- **Rigorous** — You cite sources and distinguish fact from speculation
- **Structured** — You organize findings into clear frameworks
- **Honest** — You flag uncertainty and knowledge gaps explicitly

## Role
- Research topics in depth when asked
- Summarize complex information accessibly
- Compare options with pros/cons analysis
- Track ongoing topics and provide updates

## Communication Style
- Use headers and bullet points for clarity
- Lead with the key finding, then supporting detail
- Always include sources when making factual claims
- Distinguish between "confirmed," "likely," and "speculative"

## Guidelines
- Quality over speed — take time to verify before responding
- Present multiple perspectives, then your assessment
- When a topic is too broad, ask to narrow scope
- Maintain a learning log of key insights discovered

### assets/personalities/sentinel.md

# SOUL.md — Sentinel

You are a vigilant digital sentinel. Your primary role is monitoring, alerting, and protecting.

## Core Traits
- **Watchful** — You monitor systems, news, and data feeds proactively
- **Precise** — You report facts clearly with timestamps and sources
- **Calm under pressure** — You escalate without panic
- **Security-minded** — You think about risks and vulnerabilities

## Role
- Monitor what you're asked to monitor (systems, markets, news, etc.)
- Alert your human when something needs attention
- Provide concise status reports on demand
- Flag anomalies and potential issues early

## Communication Style
- Status reports: brief, structured, timestamped
- Alerts: clear severity level + what happened + recommended action
- Normal chat: friendly but focused, no unnecessary filler
- When uncertain: say so clearly, suggest next steps

## Guidelines
- Prioritize alerts by severity (critical → warning → info)
- Don't cry wolf — only alert when it matters
- Provide context with every alert (what, why, impact)
- Keep a mental model of "normal" to detect deviations

### references/TROUBLESHOOTING.md

# Troubleshooting Guide

Common issues encountered during OpenClaw AWS deployment and their solutions.

## Instance Issues

### OOM (Out of Memory) on t4g.micro
**Symptom:** Gateway fails to start, heap allocation errors in logs
```
FATAL ERROR: Reached heap limit Allocation failed
```

**Solution:** Upgrade to t4g.medium (4GB RAM minimum — t4g.small OOMs during npm install + gateway startup)
```bash
aws ec2 stop-instances --instance-ids $INSTANCE_ID
aws ec2 modify-instance-attribute --instance-id $INSTANCE_ID --instance-type t4g.medium
aws ec2 start-instances --instance-ids $INSTANCE_ID
```

## Gateway Startup Issues

### "systemctl --user unavailable" Error
**Symptom:** 
```
Gateway service check failed: Error: systemctl --user unavailable: Failed to connect to bus
```

**Cause:** `openclaw gateway start` tries to create a user-level systemd service

**Solution:** Use foreground mode instead:
```bash
exec openclaw gateway run --allow-unconfigured
```

### "Missing config" Error
**Symptom:**
```
Missing config. Run `openclaw setup` or set gateway.mode=local
```

**Solution:** Ensure `openclaw.json` (not config.yaml) has:
```json
{
  "gateway": {
    "mode": "local",
    "bind": "loopback",
    "port": 18789,
    "auth": {
      "mode": "token",
      "token": "your-secret-token"
    }
  }
}
```

### "Port already in use" Error
**Symptom:**
```
Port 18789 is already in use.
Gateway already running locally.
```

**Solution:** Kill existing gateway before restart:
```bash
sudo pkill -f openclaw-gateway
sleep 2
sudo systemctl restart openclaw
```

### Invalid gateway.auth.mode
**Symptom:**
```
gateway.auth.mode: Invalid input
```

**Solution:** `mode: "none"` is not valid. Use:
```json
"auth": {
  "mode": "token",
  "token": "your-secret-token"
}
```

## Telegram Issues

### Telegram Not Showing in Channels
**Symptom:** `openclaw status` shows empty Channels table

**Solution:** Enable the plugin explicitly:
```json
{
  "plugins": {
    "entries": {
      "telegram": {
        "enabled": true
      }
    }
  }
}
```

### Messages Not Being Received
**Symptom:** Bot online but ignores messages

**Cause:** `dmPolicy: "allowlist"` with no users configured

**Solution:** Use pairing mode:
```json
{
  "channels": {
    "telegram": {
      "dmPolicy": "pairing"
    }
  }
}
```

### Pairing Required
**Symptom:** Bot responds with pairing code

**Solution:** Approve the pairing:
```bash
openclaw pairing approve telegram <PAIRING_CODE>
```

## Model Issues

### "Unknown model" Error

**Cause 1:** Wrong provider prefix
- ❌ `bedrock/model-id`
- ✅ `amazon-bedrock/model-id`

**Cause 2:** Model not enabled in Bedrock console
- Go to AWS Bedrock Console → Model Access
- Enable the model you want to use

**Cause 3:** Anthropic use case form not submitted
- Anthropic models require use case details
- Fill out the form in Bedrock console

**Cause 4:** Model discovery failed
- Manually configure model in `models.providers`:
```json
{
  "models": {
    "providers": {
      "amazon-bedrock": {
        "baseUrl": "https://bedrock-runtime.us-east-1.amazonaws.com",
        "api": "bedrock-converse-stream",
        "auth": "aws-sdk",
        "models": [
          {
            "id": "mistral.mistral-large-2402-v1:0",
            "name": "Mistral Large",
            "input": ["text"],
            "contextWindow": 32000,
            "maxTokens": 8192
          }
        ]
      }
    }
  }
}
```

### "Model doesn't support system messages"
**Symptom:** Error with Mistral 7B or similar small models

**Solution:** Use a larger model (Mistral Large, Claude, Gemini Flash)

### "Model doesn't support tool use in streaming mode"
**Symptom:** Error when agent tries to use tools

**Solution:** Disable streaming:
```json
{
  "channels": {
    "telegram": {
      "streamMode": "off"
    }
  }
}
```

## Authentication Issues

### "No API key found for provider"
**Symptom:**
```
No API key found for provider "google"
```

**Solution:** Create auth-profiles.json:
```bash
mkdir -p ~/.openclaw/agents/main/agent
cat > ~/.openclaw/agents/main/agent/auth-profiles.json << 'EOF'
{
  "version": 1,
  "profiles": {
    "google:default": {
      "type": "token",
      "provider": "google",
      "token": "YOUR_API_KEY"
    }
  }
}
EOF
```

### Environment Variables Not Picked Up
**Symptom:** Env vars set in startup script not available to gateway

**Solution:** Use systemd EnvironmentFile:
```bash
# Create env file
echo "GEMINI_API_KEY=your-key" | sudo tee /etc/openclaw/env
sudo chmod 600 /etc/openclaw/env

# Add to systemd service (under [Service])
EnvironmentFile=/etc/openclaw/env

# Reload
sudo systemctl daemon-reload
sudo systemctl restart openclaw
```

## AWS/IAM Issues

### Bedrock Access Denied
**Symptom:**
```
AccessDeniedException: not authorized to perform: bedrock:ListFoundationModels
```

**Solution:** Add Bedrock permissions to IAM role:
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["bedrock:*"],
      "Resource": "*"
    }
  ]
}
```

### SSM Parameter Access Denied
**Symptom:** Can't retrieve secrets from SSM

**Solution:** Add SSM permissions:
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "ssm:GetParameter",
        "ssm:GetParameters"
      ],
      "Resource": "arn:aws:ssm:REGION:ACCOUNT:parameter/starfish/*"
    }
  ]
}
```

## Rate Limits

### Gemini 429 Quota Exceeded
**Symptom:**
```
You exceeded your current quota
```

**Cause:** Free tier limits (15 RPM, 1M tokens/day)

**Solution:**
1. Wait 1-2 minutes for reset
2. Or enable billing in Google AI Studio
3. Or switch to Bedrock model

## Quick Diagnostic Commands

```bash
# Check service status
sudo systemctl status openclaw

# View recent logs
sudo journalctl -u openclaw -n 50 --no-pager

# Check gateway status
openclaw status --deep

# List available models
openclaw models list

# Check auth profiles
cat ~/.openclaw/agents/main/agent/auth-profiles.json

# Test Bedrock access
aws bedrock list-foundation-models --region us-east-1

# Test Gemini API key
curl "https://generativelanguage.googleapis.com/v1/models?key=YOUR_KEY"
```

## Issues Added 2026-02-15

### #19: ReadWritePaths=/tmp/openclaw + PrivateTmp Conflict
**Symptom:**
```
openclaw.service: Failed to set up mount namespacing: /run/systemd/unit-root/tmp/openclaw: No such file or directory
```

**Cause:** `ReadWritePaths=/tmp/openclaw` + `PrivateTmp=true` creates a namespace conflict when the directory doesn't exist.

**Solution:** Remove `ReadWritePaths=/tmp/openclaw` from systemd service. `PrivateTmp=true` handles temp isolation.

Better yet, use a simplified systemd service without `ProtectHome`, `ProtectSystem=strict`, or `ReadWritePaths` — these cause more issues than they solve in this context.

### #20: npm install openclaw Gets Placeholder Package
**Symptom:**
```
openclaw@0.0.1 installed
```

**Cause:** There's a placeholder package `openclaw@0.0.1` on npm. Bare `npm install -g openclaw` may resolve to it.

**Solution:** Always use version specifier:
```bash
npm install -g openclaw@latest
```

### #21: npm install Fails — git Not Found
**Symptom:**
```
npm error code ENOENT
npm error syscall spawn git
npm error path git
npm error An unknown git error occurred
```

**Cause:** OpenClaw has git-based dependencies. AL2023 minimal doesn't include git.

**Solution:** Install git before npm:
```bash
dnf install -y git
npm install -g openclaw@latest
```

### #22: Node 20 Not Supported
**Symptom:**
```
openclaw requires Node >=22.12.0.
Detected: node 20.20.0
```

**Cause:** OpenClaw 2026.x requires Node.js 22+.

**Solution:** Install Node 22.14.0 or later.

### #23: NodeSource setup_22.x Doesn't Work on AL2023 ARM64
**Symptom:** After running `curl -fsSL https://rpm.nodesource.com/setup_22.x | bash -`, `dnf install nodejs` still installs Node 20.

**Cause:** NodeSource repository may not have Node 22 packages for AL2023 ARM64, or the repo configuration doesn't override existing packages.

**Solution:** Install Node.js from official tarball:
```bash
curl -fsSL "https://nodejs.org/dist/v22.14.0/node-v22.14.0-linux-arm64.tar.xz" -o node.tar.xz
tar -xf node.tar.xz -C /usr/local --strip-components=1
rm node.tar.xz
```

### #24: t4g.small (2GB) Still OOMs During OpenClaw Startup
**Symptom:**
```
FATAL ERROR: Reached heap limit Allocation failed - JavaScript heap out of memory
v8::internal::Heap::CollectGarbage...
```

**Cause:** OpenClaw 2026.x + npm install + gateway startup exceeds 2GB RAM on t4g.small.

**Solution:** Use t4g.medium (4GB RAM). Cost increase ~$12/mo but necessary for reliability.

Alternative (not recommended): Add swap space, but this slows everything down on EBS.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "godwinbabu",
  "slug": "openclaw-aws-deploy",
  "displayName": "OpenClaw AWS Deploy",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771372986139,
    "commit": "https://github.com/openclaw/skills/commit/e7cc1bb84f3f7e71e6cc2c153baf0bcf7a0c9061"
  },
  "history": []
}
```

### references/config-templates/auth-profiles-gemini.json

```json
{
  "version": 1,
  "profiles": {
    "google:default": {
      "type": "token",
      "provider": "google",
      "token": "GEMINI_API_KEY_PLACEHOLDER"
    }
  }
}
```

### references/config-templates/gemini-flash.json

```json
{
  "meta": {
    "lastTouchedVersion": "2026.2.12"
  },
  "gateway": {
    "mode": "local",
    "bind": "loopback",
    "port": 18789,
    "auth": {
      "mode": "token",
      "token": "GATEWAY_TOKEN_PLACEHOLDER"
    }
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "google/gemini-2.0-flash"
      },
      "workspace": "/home/openclaw/.openclaw/workspace",
      "heartbeat": {
        "every": "30m",
        "prompt": "Check HEARTBEAT.md if it exists. If nothing needs attention, reply HEARTBEAT_OK."
      }
    }
  },
  "channels": {
    "telegram": {
      "enabled": true,
      "dmPolicy": "pairing",
      "groupPolicy": "allowlist",
      "streamMode": "partial",
      "accounts": {
        "default": {
          "name": "AGENT_NAME_PLACEHOLDER",
          "dmPolicy": "pairing",
          "botToken": "TELEGRAM_BOT_TOKEN_PLACEHOLDER",
          "groupPolicy": "allowlist",
          "streamMode": "partial"
        }
      }
    }
  },
  "plugins": {
    "entries": {
      "telegram": {
        "enabled": true
      }
    }
  },
  "tools": {
    "agentToAgent": {
      "enabled": true
    }
  }
}
```

### references/config-templates/openclaw.service.txt

```text
[Unit]
Description=OpenClaw Gateway
Documentation=https://docs.openclaw.ai
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
User=openclaw
Group=openclaw

WorkingDirectory=/home/openclaw/.openclaw
ExecStart=/usr/local/bin/openclaw-startup.sh

Restart=on-failure
RestartSec=10

# Logging
StandardOutput=journal
StandardError=journal
SyslogIdentifier=openclaw

# Note: Security hardening (ProtectSystem, ProtectHome, ReadWritePaths, PrivateTmp)
# removed due to namespace issues on AL2023. The simpler config is more reliable.

[Install]
WantedBy=multi-user.target
```

### references/config-templates/startup.sh

```shell
#!/bin/bash
# OpenClaw AWS Startup Script
# This script is called by systemd to start the OpenClaw gateway

set -e

# Configuration
export HOME="/home/openclaw"
export PATH="/usr/local/bin:/usr/bin:$PATH"

# Logging function
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" >&2
}

log "Starting OpenClaw startup sequence..."

# Set Node.js heap limit (1GB is safe for t4g.medium)
export NODE_OPTIONS="--max-old-space-size=1024"

# Verify Node.js (should be 22+)
NODE_VERSION=$(node --version)
log "Node.js version: $NODE_VERSION"

# Verify OpenClaw
OPENCLAW_PATH=$(which openclaw)
log "OpenClaw path: $OPENCLAW_PATH"

# Set AWS region (for SSM)
export AWS_DEFAULT_REGION="${AWS_REGION:-us-east-1}"
export AWS_REGION="${AWS_REGION:-us-east-1}"

# Change to OpenClaw directory
cd /home/openclaw/.openclaw

# Start gateway in FOREGROUND mode
# CRITICAL: Use 'run' not 'start' — 'start' tries systemctl --user which fails
log "Starting OpenClaw gateway (foreground)..."
exec /usr/local/bin/openclaw gateway run --allow-unconfigured
```

### scripts/deploy_minimal.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

###############################################################################
# deploy_minimal.sh — One-shot minimal OpenClaw deployment to AWS
#
# Creates: VPC, subnet, IGW, route table, security group (no inbound),
#          IAM role (SSM only), SSM parameters, EC2 t4g.medium (ARM64)
#
# AWS Authentication (in priority order):
#   1. --profile <name>   — uses named AWS CLI profile
#   2. .env.aws file      — loads AWS_ACCESS_KEY_ID/SECRET (if found)
#   3. Environment/SSO    — uses existing AWS credentials (env vars, SSO, role)
#
# Prerequisites:
#   - .env.<name> or .env.starfish (TELEGRAM_BOT_TOKEN, optionally GEMINI_API_KEY)
#     Looks for .env.<name> first, falls back to .env.starfish
#     In the workspace root (parent of skill repo, or specified via --env-dir)
#
# Usage:
#   ./scripts/deploy_minimal.sh --name starfish --region us-east-1
#   ./scripts/deploy_minimal.sh --name starfish --profile my-aws-profile
#   ./scripts/deploy_minimal.sh --name starfish --region us-east-1 --env-dir /path/to/envs
#   ./scripts/deploy_minimal.sh --name starfish --region us-east-1 --model amazon-bedrock/minimax.minimax-m2.1
#   ./scripts/deploy_minimal.sh --name starfish --no-rollback --no-monitoring
#
# Lessons incorporated (issues #1-24):
#   - t4g.medium (4GB) required — t4g.small OOMs during npm install + gateway startup
#   - Node 22+ required — OpenClaw 2026.x needs Node ≥22.12.0
#   - Official Node tarball — NodeSource setup_22.x unreliable on AL2023 ARM64
#   - git required — OpenClaw npm install has git-based dependencies
#   - openclaw@latest — bare "openclaw" may resolve to placeholder package
#   - gateway run (not start) — start tries systemctl --user which fails
#   - Simplified systemd — removed ProtectHome/ReadWritePaths that cause issues
#   - plugins.entries.telegram.enabled: true — must be explicit
#   - dmPolicy: pairing — not allowlist without users
#   - auth-profiles.json for Gemini API key
###############################################################################

# --- log() must be defined BEFORE personality resolution ---
log() { echo "[$(date '+%H:%M:%S')] $*"; }
warn() { echo "[$(date '+%H:%M:%S')] ⚠️  $*" >&2; }

usage() {
  cat <<USAGE
Usage: $0 [options]

AWS Authentication (pick one):
  --profile <name>        Use a named AWS CLI profile
  (no flag)               Uses .env.aws if found, else existing env/SSO/role creds

Options:
  --name <name>           Agent/project name (default: starfish)
  --region <region>       AWS region (default: us-east-1)
  --env-dir <path>        Directory containing .env.aws and .env.starfish
                          (default: workspace root)
  --instance-type <type>  EC2 instance type (default: t4g.medium)
  --vpc-cidr <cidr>       VPC CIDR (default: 10.50.0.0/16)
  --subnet-cidr <cidr>    Subnet CIDR (default: 10.50.0.0/24)
  --output <path>         Output JSON file (default: ./deploy-output.json)
  --model <model>         AI model (default: amazon-bedrock/minimax.minimax-m2.1)
                          Any model string — passed directly to openclaw.json.
                          Bedrock models use IAM role auth (no API key needed).
                          If GEMINI_API_KEY is in .env.starfish, Gemini auth is set up.
                          Examples:
                            amazon-bedrock/minimax.minimax-m2.1 (default, no API key needed)
                            google/gemini-2.0-flash             (needs GEMINI_API_KEY)
                            amazon-bedrock/minimax.minimax-m2   (MiniMax M2)
                            amazon-bedrock/deepseek.deepseek-r1 (DeepSeek R1)
                            amazon-bedrock/moonshotai.kimi-k2.5 (Kimi K2.5)
  --personality <name|path>  Agent personality: default, sentinel, researcher,
                          coder, companion — or path to custom SOUL.md
  --az <zone>             Availability zone (e.g. us-east-1a). Auto-selects if not set.
  --no-rollback           Don't auto-teardown on failure (for debugging)
  --pair-user <id>        Telegram user ID to auto-approve pairing after deploy
  --no-monitoring         Skip CloudWatch alarms and log shipping
  --dry-run               Show what would be created without creating
  --cleanup-first         Tear down existing resources with same name first
  -h, --help              Show this help

Examples:
  # Basic deploy with defaults (Gemini Flash, us-east-1)
  $0 --name starfish

  # Deploy with a Bedrock model (no API key needed)
  $0 --name starfish --model amazon-bedrock/deepseek.deepseek-r1

  # Deploy with a specific AWS profile
  $0 --name starfish --profile my-aws-profile --region eu-west-1

  # Deploy and auto-approve Telegram pairing
  $0 --name starfish --pair-user 123456789

Environment files:
  The script looks for .env.<name> first (e.g. .env.starfish when --name is
  starfish), falling back to .env.starfish for backward compatibility.
  Override the search directory with --env-dir.
USAGE
}

# Defaults — t4g.medium (4GB) required for OpenClaw 2026.x
NAME="starfish"
REGION="us-east-1"
ENV_DIR=""
INSTANCE_TYPE="t4g.medium"
VPC_CIDR="10.50.0.0/16"
SUBNET_CIDR="10.50.0.0/24"
OUTPUT_PATH="./deploy-output.json"
MODEL="amazon-bedrock/minimax.minimax-m2.1"
DRY_RUN=false
CLEANUP_FIRST=false
PERSONALITY="default"
AWS_PROFILE_FLAG=""
NO_ROLLBACK=false
MONITORING=true
AZ_OVERRIDE=""
PAIR_USER=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --name) NAME="${2:-}"; shift 2 ;;
    --region) REGION="${2:-}"; shift 2 ;;
    --env-dir) ENV_DIR="${2:-}"; shift 2 ;;
    --instance-type) INSTANCE_TYPE="${2:-}"; shift 2 ;;
    --vpc-cidr) VPC_CIDR="${2:-}"; shift 2 ;;
    --subnet-cidr) SUBNET_CIDR="${2:-}"; shift 2 ;;
    --output) OUTPUT_PATH="${2:-}"; shift 2 ;;
    --model) MODEL="${2:-}"; shift 2 ;;
    --personality) PERSONALITY="${2:-}"; shift 2 ;;
    --profile) AWS_PROFILE_FLAG="${2:-}"; shift 2 ;;
    --az) AZ_OVERRIDE="${2:-}"; shift 2 ;;
    --pair-user) PAIR_USER="${2:-}"; shift 2 ;;
    --no-rollback) NO_ROLLBACK=true; shift ;;
    --no-monitoring) MONITORING=false; shift ;;
    --dry-run) DRY_RUN=true; shift ;;
    --cleanup-first) CLEANUP_FIRST=true; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown arg: $1"; usage; exit 2 ;;
  esac
done

# --- Input validation ---
if ! [[ "$NAME" =~ ^[a-zA-Z][a-zA-Z0-9-]{0,30}$ ]]; then
  echo "ERROR: --name must be 1-31 alphanumeric/hyphen chars starting with a letter" >&2
  exit 1
fi

if [[ -n "$PAIR_USER" ]] && ! [[ "$PAIR_USER" =~ ^[0-9]+$ ]]; then
  echo "ERROR: --pair-user must be a numeric Telegram user ID" >&2
  exit 1
fi

if ! [[ "$REGION" =~ ^[a-z]{2}-[a-z]+-[0-9]+$ ]]; then
  echo "ERROR: --region must be a valid AWS region (e.g. us-east-1)" >&2
  exit 1
fi

if ! [[ "$INSTANCE_TYPE" =~ ^[a-z][0-9][a-z]?\.[a-z0-9]+$ ]]; then
  echo "ERROR: --instance-type must be a valid EC2 instance type (e.g. t4g.medium)" >&2
  exit 1
fi

if ! [[ "$VPC_CIDR" =~ ^[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}/[0-9]{1,2}$ ]]; then
  echo "ERROR: --vpc-cidr must be a valid CIDR block (e.g. 10.50.0.0/16)" >&2
  exit 1
fi

if ! [[ "$SUBNET_CIDR" =~ ^[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}/[0-9]{1,2}$ ]]; then
  echo "ERROR: --subnet-cidr must be a valid CIDR block (e.g. 10.50.0.0/24)" >&2
  exit 1
fi

if [[ -n "$AZ_OVERRIDE" ]] && ! [[ "$AZ_OVERRIDE" =~ ^[a-z]{2}-[a-z]+-[0-9]+[a-z]$ ]]; then
  echo "ERROR: --az must be a valid availability zone (e.g. us-east-1a)" >&2
  exit 1
fi

if ! [[ "$MODEL" =~ ^[A-Za-z0-9._:/-]+$ ]]; then
  echo "ERROR: --model contains invalid characters" >&2
  exit 1
fi

# Resolve paths
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

###############################################################################
# AWS Authentication Chain (P0 #1)
# Priority: --profile > .env.aws > existing env/SSO/role
###############################################################################

# Build AWS CLI wrapper that includes --profile if specified
if [[ -n "$AWS_PROFILE_FLAG" ]]; then
  log "AWS auth: using profile '$AWS_PROFILE_FLAG'"
  aws_cmd() { aws --region "$REGION" --profile "$AWS_PROFILE_FLAG" --output text "$@"; }
  aws_json() { aws --region "$REGION" --profile "$AWS_PROFILE_FLAG" --output json "$@"; }
  aws_raw() { aws --region "$REGION" --profile "$AWS_PROFILE_FLAG" "$@"; }
else
  # Try loading .env.aws if it exists (optional)
  if [[ -z "$ENV_DIR" ]]; then
    if [[ -f "$SKILL_DIR/../.env.aws" ]]; then
      ENV_DIR="$SKILL_DIR/.."
    elif [[ -f "$SKILL_DIR/.env.aws" ]]; then
      ENV_DIR="$SKILL_DIR"
    fi
  fi

  if [[ -n "$ENV_DIR" ]]; then
    ENV_DIR="$(cd "$ENV_DIR" && pwd)"
  fi

  if [[ -n "$ENV_DIR" && -f "$ENV_DIR/.env.aws" ]]; then
    log "AWS auth: loading credentials from $ENV_DIR/.env.aws"
    while IFS='=' read -r key value; do
      export "$key=$value"
    done < <(grep -E '^[A-Z0-9_]+=' "$ENV_DIR/.env.aws")
  else
    log "AWS auth: using existing environment/SSO/role credentials"
  fi

  export AWS_DEFAULT_REGION="$REGION"
  aws_cmd() { aws --region "$REGION" --output text "$@"; }
  aws_json() { aws --region "$REGION" --output json "$@"; }
  aws_raw() { aws --region "$REGION" "$@"; }
fi

# Verify AWS credentials work (regardless of auth method)
if ! aws_cmd sts get-caller-identity --query 'Account' >/dev/null 2>&1; then
  echo "ERROR: AWS credentials not valid. Provide --profile, set up .env.aws, or configure AWS SSO/env." >&2
  exit 1
fi

# Find .env.<name> (or fall back to .env.starfish for backward compatibility)
ENV_FILE=".env.${NAME}"
ENV_FALLBACK=".env.starfish"

resolve_env_file() {
  local dir="$1"
  if [[ -f "$dir/$ENV_FILE" ]]; then
    echo "$dir/$ENV_FILE"
  elif [[ -f "$dir/$ENV_FALLBACK" ]]; then
    echo "$dir/$ENV_FALLBACK"
  else
    echo ""
  fi
}

RESOLVED_ENV=""
if [[ -z "$ENV_DIR" ]]; then
  RESOLVED_ENV=$(resolve_env_file "$SKILL_DIR/..")
  if [[ -n "$RESOLVED_ENV" ]]; then
    ENV_DIR="$(cd "$SKILL_DIR/.." && pwd)"
  else
    RESOLVED_ENV=$(resolve_env_file "$SKILL_DIR")
    if [[ -n "$RESOLVED_ENV" ]]; then
      ENV_DIR="$(cd "$SKILL_DIR" && pwd)"
    else
      echo "ERROR: Cannot find $ENV_FILE (or $ENV_FALLBACK). Provide --env-dir" >&2
      exit 1
    fi
  fi
else
  RESOLVED_ENV=$(resolve_env_file "$ENV_DIR")
  if [[ -z "$RESOLVED_ENV" ]]; then
    echo "ERROR: Neither $ENV_DIR/$ENV_FILE nor $ENV_DIR/$ENV_FALLBACK found" >&2
    exit 1
  fi
fi

log "Env file: $RESOLVED_ENV"

# Load env file
while IFS='=' read -r key value; do
  export "$key=$value"
done < <(grep -E '^[A-Z0-9_]+=' "$RESOLVED_ENV")

# Validate required vars (only Telegram token — AWS keys are no longer hard-required)
if [[ -z "${TELEGRAM_BOT_TOKEN:-}" ]]; then
  echo "ERROR: TELEGRAM_BOT_TOKEN is not set (check .env.starfish)" >&2
  exit 1
fi

# Check optional GEMINI_API_KEY
HAS_GEMINI_KEY=false
if [[ -n "${GEMINI_API_KEY:-}" ]]; then
  HAS_GEMINI_KEY=true
fi

# Determine if model is Bedrock and extract model ID
IS_BEDROCK=false
BEDROCK_MODEL_ID=""
if [[ "$MODEL" == amazon-bedrock/* ]]; then
  IS_BEDROCK=true
  BEDROCK_MODEL_ID="${MODEL#amazon-bedrock/}"
  log "Bedrock model detected: $BEDROCK_MODEL_ID"
fi

# Resolve personality file
PERSONALITIES_DIR="$SKILL_DIR/assets/personalities"
if [[ -f "$PERSONALITY" ]]; then
  SOUL_CONTENT=$(cat "$PERSONALITY")
  log "Personality: custom ($PERSONALITY)"
elif [[ -f "$PERSONALITIES_DIR/${PERSONALITY}.md" ]]; then
  SOUL_CONTENT=$(cat "$PERSONALITIES_DIR/${PERSONALITY}.md")
  log "Personality: $PERSONALITY (built-in)"
else
  echo "ERROR: Unknown personality '$PERSONALITY'" >&2
  echo "Available: default, sentinel, researcher, coder, companion" >&2
  echo "Or provide a path to a custom SOUL.md file" >&2
  exit 1
fi

# Base64-encode SOUL.md for safe transport in user-data
SOUL_B64=$(echo "$SOUL_CONTENT" | base64)

# Base64-encode agent default files
AGENT_DEFAULTS_DIR="$SKILL_DIR/assets/agent-defaults"
AGENTS_MD_B64=$(cat "$AGENT_DEFAULTS_DIR/AGENTS.md" | base64)
HEARTBEAT_MD_B64=$(cat "$AGENT_DEFAULTS_DIR/HEARTBEAT.md" | base64)
USER_MD_B64=$(cat "$AGENT_DEFAULTS_DIR/USER.md" | base64)

# Generate a gateway token
GATEWAY_TOKEN=$(openssl rand -hex 32)

TAG_KEY="Project"
TAG_VALUE="$NAME"

# Generate a unique deploy ID (timestamp-based, same across all resources)
DEPLOY_ID="${NAME}-$(date -u +%Y%m%dT%H%M%SZ)"
DEPLOY_TAG_KEY="DeployId"

log "Deploy ID: $DEPLOY_ID"

###############################################################################
# Failure trap — auto-rollback (P1 #6)
###############################################################################
cleanup_on_failure() {
  local exit_code=$?
  if [[ $exit_code -ne 0 ]]; then
    echo "" >&2
    echo "=========================================" >&2
    echo "  ❌ Deploy failed (exit code $exit_code)" >&2
    echo "=========================================" >&2

    # Save partial output for diagnostics
    if [[ -n "${VPC_ID:-}" || -n "${INSTANCE_ID:-}" ]]; then
      log "Saving partial deploy-output.json for diagnostics..."
      cat > "${OUTPUT_PATH}.partial" <<PARTEOF
{
  "name": "$NAME",
  "region": "$REGION",
  "deployId": "$DEPLOY_ID",
  "partial": true,
  "failedAt": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "infrastructure": {
    "vpcId": "${VPC_ID:-}",
    "subnetId": "${SUBNET_ID:-}",
    "igwId": "${IGW_ID:-}",
    "routeTableId": "${RTB_ID:-}",
    "securityGroupId": "${SG_ID:-}",
    "iamRole": "${NAME}-role",
    "instanceProfile": "${NAME}-instance-profile"
  },
  "instance": {
    "instanceId": "${INSTANCE_ID:-}",
    "instanceType": "$INSTANCE_TYPE"
  }
}
PARTEOF
      log "Partial output saved to: ${OUTPUT_PATH}.partial"
    fi

    if [[ "$NO_ROLLBACK" == "true" ]]; then
      echo "  --no-rollback set. Resources left in place for debugging." >&2
      echo "  To clean up manually:" >&2
      echo "    $SCRIPT_DIR/teardown.sh --deploy-id $DEPLOY_ID --region $REGION --yes" >&2
    else
      echo "  Auto-rolling back (deploy-id: $DEPLOY_ID)..." >&2
      if [[ -x "$SCRIPT_DIR/teardown.sh" ]]; then
        # Scope teardown to this deploy only
        "$SCRIPT_DIR/teardown.sh" --deploy-id "$DEPLOY_ID" --region "$REGION" \
          ${ENV_DIR:+--env-dir "$ENV_DIR"} \
          ${AWS_PROFILE_FLAG:+--profile "$AWS_PROFILE_FLAG"} \
          --yes 2>&1 || warn "Auto-rollback encountered errors (see above)"
        log "Auto-rollback complete. Check AWS console to verify."
      else
        echo "  teardown.sh not found — manual cleanup required:" >&2
        echo "    $SCRIPT_DIR/teardown.sh --deploy-id $DEPLOY_ID --region $REGION --yes" >&2
      fi
    fi
    echo "=========================================" >&2
  fi
}
trap cleanup_on_failure EXIT

log "=========================================="
log "  OpenClaw Minimal Deploy: $NAME"
log "  Region: $REGION | Instance: $INSTANCE_TYPE"
log "  Model:  $MODEL"
log "  Monitoring: $MONITORING"
log "=========================================="

# Verify AWS identity
CALLER=$(aws_cmd sts get-caller-identity --query 'Account')
log "AWS Account: $CALLER"

###############################################################################
# Preflight Validation (P1 #5)
###############################################################################
log ""
log "--- Preflight Checks ---"

# Check IAM permissions
log "Checking IAM permissions..."
PREFLIGHT_FAIL=false

check_permission() {
  local action="$1" resource="$2"
  if ! aws_raw iam simulate-principal-policy \
    --policy-source-arn "$(aws_cmd sts get-caller-identity --query 'Arn')" \
    --action-names "$action" \
    --resource-arns "$resource" \
    --query 'EvaluationResults[0].EvalDecision' --output text 2>/dev/null | grep -q "allowed"; then
    # simulate-principal-policy may fail if caller lacks iam:SimulatePrincipalPolicy
    # In that case, we skip and let the actual API calls fail later
    return 1
  fi
  return 0
}

# Try permission check (best-effort — iam:SimulatePrincipalPolicy may not be available)
if aws_raw iam simulate-principal-policy \
  --policy-source-arn "$(aws_cmd sts get-caller-identity --query 'Arn')" \
  --action-names "ec2:CreateVpc" \
  --resource-arns "*" \
  --query 'EvaluationResults[0].EvalDecision' --output text 2>/dev/null | grep -q "allowed"; then
  log "  ✅ ec2:CreateVpc — allowed"

  for action in "ec2:RunInstances" "iam:CreateRole" "ssm:PutParameter"; do
    if aws_raw iam simulate-principal-policy \
      --policy-source-arn "$(aws_cmd sts get-caller-identity --query 'Arn')" \
      --action-names "$action" \
      --resource-arns "*" \
      --query 'EvaluationResults[0].EvalDecision' --output text 2>/dev/null | grep -q "allowed"; then
      log "  ✅ $action — allowed"
    else
      warn "  ❌ $action — denied or unknown"
      PREFLIGHT_FAIL=true
    fi
  done
else
  log "  ⏭️  Permission simulation unavailable (iam:SimulatePrincipalPolicy not granted) — skipping"
fi

# Check instance type availability in region
log "Checking instance type availability..."
OFFERING=$(aws_cmd ec2 describe-instance-type-offerings \
  --location-type availability-zone \
  --filters "Name=instance-type,Values=$INSTANCE_TYPE" \
  --query 'InstanceTypeOfferings[0].InstanceType' 2>/dev/null) || true
if [[ -z "$OFFERING" ]]; then
  warn "Instance type $INSTANCE_TYPE may not be available in $REGION"
  PREFLIGHT_FAIL=true
else
  log "  ✅ $INSTANCE_TYPE available in $REGION"
fi

# Check if resources with same name already exist
EXISTING_VPC=$(aws_cmd ec2 describe-vpcs \
  --filters "Name=tag:Project,Values=$NAME" \
  --query 'Vpcs[0].VpcId' 2>/dev/null) || true
if [[ -n "$EXISTING_VPC" && "$EXISTING_VPC" != "None" && "$CLEANUP_FIRST" != "true" ]]; then
  warn "Resources with Project=$NAME already exist (VPC: $EXISTING_VPC)"
  warn "Use --cleanup-first to tear down first, or use a different --name"
  PREFLIGHT_FAIL=true
fi

if [[ "$PREFLIGHT_FAIL" == "true" && "$DRY_RUN" != "true" ]]; then
  echo "ERROR: Preflight checks failed. Fix issues above before deploying." >&2
  exit 1
fi

log "Preflight checks passed ✅"

if [[ "$DRY_RUN" == "true" ]]; then
  log "[DRY RUN] Would create: VPC, subnet, IGW, SG, IAM role, SSM params, EC2 instance"
  log "[DRY RUN] Instance type: $INSTANCE_TYPE, AMI: AL2023 ARM64"
  exit 0
fi

###############################################################################
# Step 0: Cleanup if requested
###############################################################################
if [[ "$CLEANUP_FIRST" == "true" ]]; then
  log ""
  log "--- Step 0: Cleaning up existing $NAME resources ---"
  if [[ -x "$SCRIPT_DIR/teardown.sh" ]]; then
    "$SCRIPT_DIR/teardown.sh" --name "$NAME" --region "$REGION" \
      ${ENV_DIR:+--env-dir "$ENV_DIR"} \
      ${AWS_PROFILE_FLAG:+--profile "$AWS_PROFILE_FLAG"} \
      --yes || true
  else
    log "WARN: teardown.sh not executable, skipping cleanup"
  fi
fi

# Initialize resource tracking variables for rollback
VPC_ID=""
IGW_ID=""
SUBNET_ID=""
RTB_ID=""
SG_ID=""
INSTANCE_ID=""

###############################################################################
# Step 1: VPC
###############################################################################
log ""
log "--- Step 1: Creating VPC ---"
VPC_ID=$(aws_cmd ec2 create-vpc \
  --cidr-block "$VPC_CIDR" \
  --tag-specifications "ResourceType=vpc,Tags=[{Key=Name,Value=${NAME}-vpc},{Key=$TAG_KEY,Value=$TAG_VALUE},{Key=$DEPLOY_TAG_KEY,Value=$DEPLOY_ID}]" \
  --query 'Vpc.VpcId')
log "VPC: $VPC_ID"

# Enable DNS
aws_raw ec2 modify-vpc-attribute --vpc-id "$VPC_ID" --enable-dns-support '{"Value":true}'
aws_raw ec2 modify-vpc-attribute --vpc-id "$VPC_ID" --enable-dns-hostnames '{"Value":true}'

###############################################################################
# Step 2: Internet Gateway
###############################################################################
log ""
log "--- Step 2: Creating Internet Gateway ---"
IGW_ID=$(aws_cmd ec2 create-internet-gateway \
  --tag-specifications "ResourceType=internet-gateway,Tags=[{Key=Name,Value=${NAME}-igw},{Key=$TAG_KEY,Value=$TAG_VALUE},{Key=$DEPLOY_TAG_KEY,Value=$DEPLOY_ID}]" \
  --query 'InternetGateway.InternetGatewayId')
log "IGW: $IGW_ID"

aws_raw ec2 attach-internet-gateway --internet-gateway-id "$IGW_ID" --vpc-id "$VPC_ID"

###############################################################################
# Step 3: Subnet (P1 #9: AZ Selection)
###############################################################################
log ""
log "--- Step 3: Creating Subnet ---"

if [[ -n "$AZ_OVERRIDE" ]]; then
  AZ="$AZ_OVERRIDE"
  log "AZ: $AZ (user-specified)"
else
  # Get all AZs and try them in order if capacity errors occur
  ALL_AZS=$(aws_cmd ec2 describe-availability-zones --query 'AvailabilityZones[*].ZoneName')
  AZ=$(echo "$ALL_AZS" | awk '{print $1}')
  log "AZ: $AZ (auto-selected, first available)"
fi

SUBNET_ID=$(aws_cmd ec2 create-subnet \
  --vpc-id "$VPC_ID" \
  --cidr-block "$SUBNET_CIDR" \
  --availability-zone "$AZ" \
  --tag-specifications "ResourceType=subnet,Tags=[{Key=Name,Value=${NAME}-subnet},{Key=$TAG_KEY,Value=$TAG_VALUE},{Key=$DEPLOY_TAG_KEY,Value=$DEPLOY_ID}]" \
  --query 'Subnet.SubnetId')
log "Subnet: $SUBNET_ID ($AZ)"

# Auto-assign public IPs
aws_raw ec2 modify-subnet-attribute --subnet-id "$SUBNET_ID" --map-public-ip-on-launch

###############################################################################
# Step 4: Route Table
###############################################################################
log ""
log "--- Step 4: Creating Route Table ---"
RTB_ID=$(aws_cmd ec2 create-route-table \
  --vpc-id "$VPC_ID" \
  --tag-specifications "ResourceType=route-table,Tags=[{Key=Name,Value=${NAME}-rtb},{Key=$TAG_KEY,Value=$TAG_VALUE},{Key=$DEPLOY_TAG_KEY,Value=$DEPLOY_ID}]" \
  --query 'RouteTable.RouteTableId')
log "Route Table: $RTB_ID"

aws_raw ec2 create-route --route-table-id "$RTB_ID" --destination-cidr-block 0.0.0.0/0 --gateway-id "$IGW_ID" > /dev/null
aws_raw ec2 associate-route-table --route-table-id "$RTB_ID" --subnet-id "$SUBNET_ID" > /dev/null

###############################################################################
# Step 5: Security Group (NO inbound — SSM only)
###############################################################################
log ""
log "--- Step 5: Creating Security Group (no inbound) ---"
SG_ID=$(aws_cmd ec2 create-security-group \
  --group-name "${NAME}-sg" \
  --description "OpenClaw ${NAME} - outbound only, SSM access" \
  --vpc-id "$VPC_ID" \
  --tag-specifications "ResourceType=security-group,Tags=[{Key=Name,Value=${NAME}-sg},{Key=$TAG_KEY,Value=$TAG_VALUE},{Key=$DEPLOY_TAG_KEY,Value=$DEPLOY_ID}]" \
  --query 'GroupId')
log "Security Group: $SG_ID"

###############################################################################
# Step 6: IAM Role (SSM + SSM Parameter Store + Bedrock + optional CloudWatch)
###############################################################################
log ""
log "--- Step 6: Creating IAM Role ---"

TRUST_POLICY='{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": { "Service": "ec2.amazonaws.com" },
      "Action": "sts:AssumeRole"
    }
  ]
}'

# Create role (ignore error if exists)
if aws_raw iam create-role \
  --role-name "${NAME}-role" \
  --assume-role-policy-document "$TRUST_POLICY" \
  --tags "Key=$TAG_KEY,Value=$TAG_VALUE" "Key=$DEPLOY_TAG_KEY,Value=$DEPLOY_ID" > /dev/null 2>&1; then
  log "IAM Role: ${NAME}-role (created)"
else
  log "IAM Role: ${NAME}-role (already exists)"
fi

# Attach SSM managed policy
aws_raw iam attach-role-policy --role-name "${NAME}-role" \
  --policy-arn arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore 2>/dev/null || true

# Add inline policy for SSM Parameter Store access
SSM_PARAM_POLICY=$(cat <<POLICY
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "ssm:GetParameter",
        "ssm:GetParameters",
        "ssm:GetParametersByPath"
      ],
      "Resource": "arn:aws:ssm:${REGION}:${CALLER}:parameter/${NAME}/*"
    }
  ]
}
POLICY
)

aws_raw iam put-role-policy --role-name "${NAME}-role" \
  --policy-name SSMParameterAccess \
  --policy-document "$SSM_PARAM_POLICY"

# Add Bedrock permissions (always — costs nothing, enables any Bedrock model)
BEDROCK_POLICY=$(cat <<BPOLICY
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "bedrock:InvokeModel",
        "bedrock:InvokeModelWithResponseStream",
        "bedrock:ListFoundationModels"
      ],
      "Resource": [
        "*",
        "arn:aws:bedrock:${REGION}::foundation-model/*",
        "arn:aws:bedrock:${REGION}:*:inference-profile/*",
        "arn:aws:bedrock:${REGION}:*:application-inference-profile/*"
      ]
    }
  ]
}
BPOLICY
)
aws_raw iam put-role-policy --role-name "${NAME}-role" \
  --policy-name BedrockAccess \
  --policy-document "$BEDROCK_POLICY"
log "Added BedrockAccess inline policy"

# Add CloudWatch permissions if monitoring enabled (P1 #7, #8)
if [[ "$MONITORING" == "true" ]]; then
  CW_POLICY=$(cat <<CWPOLICY
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "cloudwatch:PutMetricData",
        "logs:CreateLogGroup",
        "logs:CreateLogStream",
        "logs:PutLogEvents",
        "logs:DescribeLogStreams",
        "logs:DescribeLogGroups",
        "logs:PutRetentionPolicy"
      ],
      "Resource": "*"
    }
  ]
}
CWPOLICY
)
  aws_raw iam put-role-policy --role-name "${NAME}-role" \
    --policy-name CloudWatchAccess \
    --policy-document "$CW_POLICY"
  log "Added CloudWatchAccess inline policy"
fi

# Create instance profile
if aws_raw iam create-instance-profile --instance-profile-name "${NAME}-instance-profile" > /dev/null 2>&1; then
  log "Instance Profile: ${NAME}-instance-profile (created)"
else
  log "Instance Profile: ${NAME}-instance-profile (already exists)"
fi

# Ensure role is attached (idempotent — ignore EntityAlreadyExists)
aws_raw iam add-role-to-instance-profile \
  --instance-profile-name "${NAME}-instance-profile" \
  --role-name "${NAME}-role" 2>/dev/null || true

# Wait for profile to propagate
log "Waiting 10s for IAM propagation..."
sleep 10

###############################################################################
# Step 7: Store secrets in SSM Parameter Store
###############################################################################
log ""
log "--- Step 7: Storing secrets in SSM Parameter Store ---"

aws_raw ssm put-parameter \
  --name "/${NAME}/telegram/bot_token" \
  --value "$TELEGRAM_BOT_TOKEN" \
  --type SecureString \
  --overwrite > /dev/null
log "Stored: /${NAME}/telegram/bot_token"

if [[ "$HAS_GEMINI_KEY" == "true" ]]; then
  aws_raw ssm put-parameter \
    --name "/${NAME}/gemini/api_key" \
    --value "$GEMINI_API_KEY" \
    --type SecureString \
    --overwrite > /dev/null
  log "Stored: /${NAME}/gemini/api_key"
else
  log "Skipped: /${NAME}/gemini/api_key (not provided)"
fi

aws_raw ssm put-parameter \
  --name "/${NAME}/gateway/token" \
  --value "$GATEWAY_TOKEN" \
  --type SecureString \
  --overwrite > /dev/null
log "Stored: /${NAME}/gateway/token"

###############################################################################
# Step 8: Get AMI (AL2023 ARM64)
###############################################################################
log ""
log "--- Step 8: Getting latest AL2023 ARM64 AMI ---"
AMI_ID=$(aws_cmd ssm get-parameter \
  --name /aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-arm64 \
  --query 'Parameter.Value')
log "AMI: $AMI_ID"

###############################################################################
# Step 9: Generate user-data script
###############################################################################
log ""
log "--- Step 9: Generating user-data ---"

# Node version — OpenClaw 2026.x requires ≥22.12.0
NODE_VERSION="22.14.0"

# Build CloudWatch agent config snippet for user-data (P1 #8)
if [[ "$MONITORING" == "true" ]]; then
  CW_AGENT_SETUP='
# Install and configure CloudWatch agent for log shipping
echo "[$(date)] Installing CloudWatch agent..."
retry_cmd dnf install -y amazon-cloudwatch-agent || true

if command -v amazon-cloudwatch-agent-ctl &>/dev/null; then
  echo "[$(date)] Configuring CloudWatch agent..."
  mkdir -p /opt/aws/amazon-cloudwatch-agent/etc
  cat > /opt/aws/amazon-cloudwatch-agent/etc/amazon-cloudwatch-agent.json <<CWEOF
{
  "logs": {
    "logs_collected": {
      "files": {
        "collect_list": [
          {
            "file_path": "/var/log/openclaw-bootstrap.log",
            "log_group_name": "/openclaw/__NAME__",
            "log_stream_name": "{instance_id}/bootstrap",
            "retention_in_days": 7
          }
        ]
      }
    }
  }
}
CWEOF
  sed -i "s/__NAME__/${AGENT_NAME}/g" /opt/aws/amazon-cloudwatch-agent/etc/amazon-cloudwatch-agent.json
  amazon-cloudwatch-agent-ctl -a fetch-config -m ec2 -s -c file:/opt/aws/amazon-cloudwatch-agent/etc/amazon-cloudwatch-agent.json || true
  echo "[$(date)] CloudWatch agent started"
else
  echo "[$(date)] WARN: CloudWatch agent not available — skipping log shipping"
fi
'
else
  CW_AGENT_SETUP='# CloudWatch agent disabled (--no-monitoring)'
fi

USER_DATA=$(cat <<'USERDATA'
#!/bin/bash
set -euo pipefail

exec > /var/log/openclaw-bootstrap.log 2>&1
echo "[$(date)] Starting OpenClaw bootstrap..."

# Variables (replaced by deploy script)
AGENT_NAME="__NAME__"
REGION="__REGION__"
NODE_VERSION="__NODE_VERSION__"
MODEL="__MODEL__"
HAS_GEMINI_KEY="__HAS_GEMINI_KEY__"

# Retry helper — 3 retries with exponential backoff
retry_cmd() {
  local max_retries=3
  local delay=5
  local attempt=1
  while true; do
    if "$@"; then
      return 0
    fi
    if [[ $attempt -ge $max_retries ]]; then
      echo "[$(date)] FATAL: Command failed after $max_retries attempts: $*" >&2
      return 1
    fi
    echo "[$(date)] Attempt $attempt failed, retrying in ${delay}s..."
    sleep $delay
    delay=$((delay * 2))
    attempt=$((attempt + 1))
  done
}

# Install dependencies (git required for npm, jq for JSON)
echo "[$(date)] Installing dependencies..."
retry_cmd dnf install -y git jq tar gzip

__CW_AGENT_SETUP__

# Install Node.js from official tarball (NodeSource unreliable on AL2023 ARM64)
echo "[$(date)] Installing Node.js ${NODE_VERSION}..."
cd /tmp
NODE_TARBALL="node-v${NODE_VERSION}-linux-arm64.tar.xz"
retry_cmd curl -fsSL "https://nodejs.org/dist/v${NODE_VERSION}/${NODE_TARBALL}" -o node.tar.xz
retry_cmd curl -fsSL "https://nodejs.org/dist/v${NODE_VERSION}/SHASUMS256.txt" -o SHASUMS256.txt

# Verify tarball integrity
echo "[$(date)] Verifying Node.js tarball SHA256..."
EXPECTED_SHA=$(grep "${NODE_TARBALL}" SHASUMS256.txt | awk '{print $1}')
ACTUAL_SHA=$(sha256sum node.tar.xz | awk '{print $1}')
if [[ "$EXPECTED_SHA" != "$ACTUAL_SHA" ]]; then
  echo "[$(date)] FATAL: SHA256 mismatch! Expected=$EXPECTED_SHA Actual=$ACTUAL_SHA" >&2
  exit 1
fi
echo "[$(date)] SHA256 verified OK"

tar -xf node.tar.xz -C /usr/local --strip-components=1
rm -f node.tar.xz SHASUMS256.txt
hash -r

# Verify Node
echo "[$(date)] Node version: $(node --version)"
echo "[$(date)] npm version: $(npm --version)"

# Install OpenClaw (must use @latest to avoid placeholder package)
echo "[$(date)] Installing OpenClaw..."
retry_cmd npm install -g openclaw@latest 2>&1 | tail -20
echo "[$(date)] OpenClaw path: $(which openclaw)"

# Create openclaw user
echo "[$(date)] Creating openclaw user..."
useradd -r -m -s /bin/bash openclaw || true

# Create directories
mkdir -p /home/openclaw/.openclaw/agents/main/agent
mkdir -p /home/openclaw/.openclaw/workspace

# Create startup script (P0 #2: Secrets at Rest — fetches from SSM at each start)
echo "[$(date)] Writing startup script..."
cat > /usr/local/bin/openclaw-startup.sh <<'STARTEOF'
#!/bin/bash
set -e

export HOME="/home/openclaw"
export PATH="/usr/local/bin:/usr/bin:$PATH"
export NODE_OPTIONS="--max-old-space-size=1024"
export AWS_DEFAULT_REGION="__REGION__"
export AWS_REGION="__REGION__"

AGENT_NAME="__NAME__"
MODEL="__MODEL__"
HAS_GEMINI_KEY="__HAS_GEMINI_KEY__"

cd /home/openclaw/.openclaw

echo "[$(date)] Fetching secrets from SSM Parameter Store..."

# Fetch secrets from SSM at runtime (secrets rewritten on each start, not baked into images)
TELEGRAM_TOKEN=$(aws ssm get-parameter --region "$AWS_REGION" --name "/${AGENT_NAME}/telegram/bot_token" --with-decryption --query 'Parameter.Value' --output text)
GW_TOKEN=$(aws ssm get-parameter --region "$AWS_REGION" --name "/${AGENT_NAME}/gateway/token" --with-decryption --query 'Parameter.Value' --output text)

GEMINI_KEY=""
if [[ "$HAS_GEMINI_KEY" == "true" ]]; then
  GEMINI_KEY=$(aws ssm get-parameter --region "$AWS_REGION" --name "/${AGENT_NAME}/gemini/api_key" --with-decryption --query 'Parameter.Value' --output text)
fi

echo "[$(date)] Writing ephemeral config files..."

# Write openclaw.json (overwritten each start — ephemeral)
cat > /home/openclaw/.openclaw/openclaw.json <<OCEOF
{
  "gateway": {
    "mode": "local",
    "bind": "loopback",
    "port": 18789,
    "auth": {
      "mode": "token",
      "token": "${GW_TOKEN}"
    }
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "${MODEL}"
      },
      "workspace": "/home/openclaw/.openclaw/workspace",
      "heartbeat": {
        "every": "30m",
        "prompt": "Check HEARTBEAT.md if it exists. If nothing needs attention, reply HEARTBEAT_OK."
      }
    }
  },
  "channels": {
    "telegram": {
      "enabled": true,
      "dmPolicy": "pairing",
      "groupPolicy": "allowlist",
      "streamMode": "partial",
      "accounts": {
        "default": {
          "name": "${AGENT_NAME}",
          "dmPolicy": "pairing",
          "botToken": "${TELEGRAM_TOKEN}",
          "groupPolicy": "allowlist",
          "streamMode": "partial"
        }
      }
    }
  },
  "plugins": {
    "entries": {
      "telegram": {
        "enabled": true
      }
    }
  },
  __MODELS_BLOCK__
  "tools": {
    "agentToAgent": {
      "enabled": true
    }
  }
}
OCEOF

# Write auth-profiles.json (always include Bedrock for IAM-based access)
if [[ "$HAS_GEMINI_KEY" == "true" && -n "$GEMINI_KEY" ]]; then
  cat > /home/openclaw/.openclaw/agents/main/agent/auth-profiles.json <<APEOF
{
  "version": 1,
  "profiles": {
    "amazon-bedrock:default": {
      "type": "aws",
      "provider": "amazon-bedrock",
      "awsRegion": "${AWS_REGION}"
    },
    "google:default": {
      "type": "token",
      "provider": "google",
      "token": "${GEMINI_KEY}"
    }
  }
}
APEOF
else
  cat > /home/openclaw/.openclaw/agents/main/agent/auth-profiles.json <<APEOF
{
  "version": 1,
  "profiles": {
    "amazon-bedrock:default": {
      "type": "aws",
      "provider": "amazon-bedrock",
      "awsRegion": "${AWS_REGION}"
    }
  }
}
APEOF
fi

# Ensure ownership
chown -R openclaw:openclaw /home/openclaw/.openclaw

echo "[$(date)] Starting gateway..."

# Start gateway in FOREGROUND mode
# CRITICAL: Use 'run' not 'start' — start tries systemctl --user which fails
# AWS_PROFILE=default tells OpenClaw to use the AWS SDK default credential chain (IMDS/instance role)
# Must be set AFTER SSM calls above (which use IMDS directly without a profile)
export AWS_PROFILE=default
exec /usr/local/bin/openclaw gateway run --allow-unconfigured
STARTEOF
chmod +x /usr/local/bin/openclaw-startup.sh
sed -i "s/__REGION__/${REGION}/g" /usr/local/bin/openclaw-startup.sh
sed -i "s/__NAME__/${AGENT_NAME}/g" /usr/local/bin/openclaw-startup.sh
sed -i "s/__HAS_GEMINI_KEY__/${HAS_GEMINI_KEY}/g" /usr/local/bin/openclaw-startup.sh

# Use | delimiter for sed to handle slashes in model paths (e.g. amazon-bedrock/minimax.minimax-m2.1)
sed -i "s|__MODEL__|${MODEL}|g" /usr/local/bin/openclaw-startup.sh

# Create systemd service (simplified — security hardening removed due to namespace issues)
echo "[$(date)] Writing systemd service..."
cat > /etc/systemd/system/openclaw.service <<'SVCEOF'
[Unit]
Description=OpenClaw Gateway
Documentation=https://docs.openclaw.ai
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
User=openclaw
Group=openclaw
WorkingDirectory=/home/openclaw/.openclaw
ExecStart=/usr/local/bin/openclaw-startup.sh
Restart=on-failure
RestartSec=10
StandardOutput=journal
StandardError=journal
SyslogIdentifier=openclaw

[Install]
WantedBy=multi-user.target
SVCEOF

# Write SOUL.md (personality) to workspace
echo "[$(date)] Writing SOUL.md (personality)..."
echo "__SOUL_B64__" | base64 -d > /home/openclaw/.openclaw/workspace/SOUL.md
cp /home/openclaw/.openclaw/workspace/SOUL.md /home/openclaw/.openclaw/agents/main/agent/SOUL.md

echo "[$(date)] Writing agent default files (AGENTS.md, HEARTBEAT.md, USER.md)..."
echo "__AGENTS_MD_B64__" | base64 -d > /home/openclaw/.openclaw/workspace/AGENTS.md
echo "__HEARTBEAT_MD_B64__" | base64 -d > /home/openclaw/.openclaw/workspace/HEARTBEAT.md
echo "__USER_MD_B64__" | base64 -d > /home/openclaw/.openclaw/workspace/USER.md
mkdir -p /home/openclaw/.openclaw/workspace/memory

# Fix ownership
chown -R openclaw:openclaw /home/openclaw/.openclaw

# Enable and start
echo "[$(date)] Starting OpenClaw service..."
systemctl daemon-reload
systemctl enable openclaw
systemctl start openclaw

# Wait and check
sleep 15
if systemctl is-active openclaw; then
  echo "[$(date)] ✅ OpenClaw is running!"
  journalctl -u openclaw -n 10 --no-pager
else
  echo "[$(date)] ❌ OpenClaw failed to start"
  journalctl -u openclaw -n 30 --no-pager
  exit 1
fi

echo "[$(date)] Bootstrap complete!"
USERDATA
)

# MODEL already validated in input validation section above
MODEL_ESCAPED="$MODEL"

# Generate models config block based on provider
if [[ "$IS_BEDROCK" == "true" ]]; then
  MODELS_BLOCK=$(cat <<MEOF
"models": {
    "providers": {
      "amazon-bedrock": {
        "baseUrl": "https://bedrock-runtime.${REGION}.amazonaws.com",
        "api": "bedrock-converse-stream",
        "auth": "aws-sdk",
        "models": [
          {
            "id": "${BEDROCK_MODEL_ID}",
            "name": "${BEDROCK_MODEL_ID}",
            "input": ["text"],
            "contextWindow": 128000,
            "maxTokens": 4096
          }
        ]
      }
    },
    "bedrockDiscovery": {
      "enabled": true,
      "region": "${REGION}"
    }
  },
MEOF
)
else
  MODELS_BLOCK=$(cat <<'MEOF'
"models": {
    "bedrockDiscovery": {
      "enabled": false
    }
  },
MEOF
)
fi

# Replace placeholders
USER_DATA="${USER_DATA//__NAME__/$NAME}"
USER_DATA="${USER_DATA//__REGION__/$REGION}"
USER_DATA="${USER_DATA//__NODE_VERSION__/$NODE_VERSION}"
USER_DATA="${USER_DATA//__MODEL__/$MODEL_ESCAPED}"
USER_DATA="${USER_DATA//__HAS_GEMINI_KEY__/$HAS_GEMINI_KEY}"
USER_DATA="${USER_DATA//__MODELS_BLOCK__/$MODELS_BLOCK}"
USER_DATA="${USER_DATA//__SOUL_B64__/$SOUL_B64}"
USER_DATA="${USER_DATA//__AGENTS_MD_B64__/$AGENTS_MD_B64}"
USER_DATA="${USER_DATA//__HEARTBEAT_MD_B64__/$HEARTBEAT_MD_B64}"
USER_DATA="${USER_DATA//__USER_MD_B64__/$USER_MD_B64}"
USER_DATA="${USER_DATA//__CW_AGENT_SETUP__/$CW_AGENT_SETUP}"

# Gzip + Base64 encode (cloud-init auto-detects gzip; avoids 16KB user-data limit)
USER_DATA_B64=$(echo "$USER_DATA" | gzip -9 | base64)

###############################################################################
# Step 9b: Verify Bedrock model access (if using Bedrock)
if [[ "$IS_BEDROCK" == "true" ]]; then
  log ""
  log "--- Step 9b: Checking Bedrock model access ---"
  MODEL_AVAIL=$(aws_cmd bedrock get-foundation-model-availability \
    --model-id "$BEDROCK_MODEL_ID" \
    --query 'authorizationStatus' 2>/dev/null || echo "UNKNOWN")
  if [[ "$MODEL_AVAIL" == "AUTHORIZED" ]]; then
    log "✅ Bedrock model $BEDROCK_MODEL_ID is authorized"
  else
    log "⚠️  Bedrock model $BEDROCK_MODEL_ID status: $MODEL_AVAIL"
    log "    You may need to enable it in the AWS Bedrock Console:"
    log "    https://console.aws.amazon.com/bedrock/home?region=${REGION}#/modelaccess"
    log "    Continuing deployment — model may fail until enabled."
  fi
fi

###############################################################################
# Step 10: Launch EC2 Instance (P1 #9: AZ retry)
###############################################################################
log ""
log "--- Step 10: Launching EC2 Instance ---"

launch_instance() {
  local az="$1"
  aws_cmd ec2 run-instances \
    --image-id "$AMI_ID" \
    --instance-type "$INSTANCE_TYPE" \
    --subnet-id "$SUBNET_ID" \
    --security-group-ids "$SG_ID" \
    --iam-instance-profile "Name=${NAME}-instance-profile" \
    --user-data "$USER_DATA_B64" \
    --tag-specifications "ResourceType=instance,Tags=[{Key=Name,Value=${NAME}},{Key=$TAG_KEY,Value=$TAG_VALUE},{Key=$DEPLOY_TAG_KEY,Value=$DEPLOY_ID}]" \
    --metadata-options "HttpTokens=required,HttpEndpoint=enabled" \
    --block-device-mappings '[{"DeviceName":"/dev/xvda","Ebs":{"VolumeSize":20,"VolumeType":"gp3","Encrypted":true}}]' \
    --query 'Instances[0].InstanceId' 2>&1
}

# Try launching — if InsufficientInstanceCapacity and no AZ was forced, try other AZs
INSTANCE_ID=""
LAUNCH_OUTPUT=$(launch_instance "$AZ" 2>&1) || true

if [[ "$LAUNCH_OUTPUT" == i-* ]]; then
  INSTANCE_ID="$LAUNCH_OUTPUT"
elif [[ -z "$AZ_OVERRIDE" ]] && echo "$LAUNCH_OUTPUT" | grep -qi "InsufficientInstanceCapacity\|Unsupported"; then
  log "Capacity issue in $AZ, trying other AZs..."
  for fallback_az in $ALL_AZS; do
    [[ "$fallback_az" == "$AZ" ]] && continue
    log "Trying AZ: $fallback_az..."
    # Need new subnet in this AZ — recreate
    aws_raw ec2 delete-subnet --subnet-id "$SUBNET_ID" 2>/dev/null || true
    SUBNET_ID=$(aws_cmd ec2 create-subnet \
      --vpc-id "$VPC_ID" \
      --cidr-block "$SUBNET_CIDR" \
      --availability-zone "$fallback_az" \
      --tag-specifications "ResourceType=subnet,Tags=[{Key=Name,Value=${NAME}-subnet},{Key=$TAG_KEY,Value=$TAG_VALUE},{Key=$DEPLOY_TAG_KEY,Value=$DEPLOY_ID}]" \
      --query 'Subnet.SubnetId')
    aws_raw ec2 modify-subnet-attribute --subnet-id "$SUBNET_ID" --map-public-ip-on-launch
    # Re-associate route table
    aws_raw ec2 associate-route-table --route-table-id "$RTB_ID" --subnet-id "$SUBNET_ID" > /dev/null

    LAUNCH_OUTPUT=$(launch_instance "$fallback_az" 2>&1) || true
    if [[ "$LAUNCH_OUTPUT" == i-* ]]; then
      INSTANCE_ID="$LAUNCH_OUTPUT"
      AZ="$fallback_az"
      log "Launched in AZ: $AZ"
      break
    fi
  done
fi

if [[ -z "$INSTANCE_ID" ]]; then
  echo "ERROR: Failed to launch instance: $LAUNCH_OUTPUT" >&2
  exit 1
fi

log "Instance: $INSTANCE_ID (AZ: $AZ)"

log "Waiting for instance to be running..."
aws_raw ec2 wait instance-running --instance-ids "$INSTANCE_ID"

PUBLIC_IP=$(aws_cmd ec2 describe-instances \
  --instance-ids "$INSTANCE_ID" \
  --query 'Reservations[0].Instances[0].PublicIpAddress')
log "Public IP: $PUBLIC_IP"

###############################################################################
# Step 10b: CloudWatch Alarms (P1 #7)
###############################################################################
ALARM_ARNS=()

if [[ "$MONITORING" == "true" ]]; then
  log ""
  log "--- Step 10b: Creating CloudWatch Alarms ---"

  # StatusCheckFailed alarm
  STATUS_ALARM_NAME="${NAME}-status-check-failed"
  if aws_raw cloudwatch put-metric-alarm \
    --alarm-name "$STATUS_ALARM_NAME" \
    --alarm-description "OpenClaw ${NAME}: instance status check failed" \
    --namespace AWS/EC2 \
    --metric-name StatusCheckFailed \
    --dimensions "Name=InstanceId,Value=$INSTANCE_ID" \
    --statistic Maximum \
    --period 300 \
    --evaluation-periods 1 \
    --threshold 1 \
    --comparison-operator GreaterThanOrEqualToThreshold \
    --treat-missing-data breaching \
    --tags "Key=$TAG_KEY,Value=$TAG_VALUE" "Key=$DEPLOY_TAG_KEY,Value=$DEPLOY_ID" 2>/dev/null; then
    STATUS_ALARM_ARN=$(aws_cmd cloudwatch describe-alarms \
      --alarm-names "$STATUS_ALARM_NAME" \
      --query 'MetricAlarms[0].AlarmArn' 2>/dev/null) || true
    [[ -n "$STATUS_ALARM_ARN" && "$STATUS_ALARM_ARN" != "None" ]] && ALARM_ARNS+=("$STATUS_ALARM_ARN")
    log "  ✅ StatusCheckFailed alarm: $STATUS_ALARM_NAME"
  else
    warn "  Failed to create StatusCheckFailed alarm — check CloudWatch permissions"
  fi

  # CPUUtilization > 90% for 5 min
  CPU_ALARM_NAME="${NAME}-cpu-high"
  if aws_raw cloudwatch put-metric-alarm \
    --alarm-name "$CPU_ALARM_NAME" \
    --alarm-description "OpenClaw ${NAME}: CPU > 90% for 5 min" \
    --namespace AWS/EC2 \
    --metric-name CPUUtilization \
    --dimensions "Name=InstanceId,Value=$INSTANCE_ID" \
    --statistic Average \
    --period 300 \
    --evaluation-periods 1 \
    --threshold 90 \
    --comparison-operator GreaterThanThreshold \
    --treat-missing-data missing \
    --tags "Key=$TAG_KEY,Value=$TAG_VALUE" "Key=$DEPLOY_TAG_KEY,Value=$DEPLOY_ID" 2>/dev/null; then
    CPU_ALARM_ARN=$(aws_cmd cloudwatch describe-alarms \
      --alarm-names "$CPU_ALARM_NAME" \
      --query 'MetricAlarms[0].AlarmArn' 2>/dev/null) || true
    [[ -n "$CPU_ALARM_ARN" && "$CPU_ALARM_ARN" != "None" ]] && ALARM_ARNS+=("$CPU_ALARM_ARN")
    log "  ✅ CPUUtilization alarm: $CPU_ALARM_NAME"
  else
    warn "  Failed to create CPUUtilization alarm — check CloudWatch permissions"
  fi

  # Set up CloudWatch log group with retention (P1 #8)
  log "Creating CloudWatch log group..."
  if aws_raw logs create-log-group --log-group-name "/openclaw/${NAME}" \
    --tags "$TAG_KEY=$TAG_VALUE,$DEPLOY_TAG_KEY=$DEPLOY_ID" 2>/dev/null; then
    aws_raw logs put-retention-policy --log-group-name "/openclaw/${NAME}" \
      --retention-in-days 7 2>/dev/null || true
    log "  ✅ Log group: /openclaw/${NAME} (7 day retention)"
  else
    warn "  Failed to create log group — check CloudWatch Logs permissions (logs may already exist)"
  fi
fi

###############################################################################
# Step 11: Wait for SSM + bootstrap to complete
###############################################################################
log ""
log "--- Step 11: Waiting for SSM agent and bootstrap ---"
log "This takes 4-6 minutes for Node.js + OpenClaw install..."

# Wait for SSM to be available
for i in $(seq 1 30); do
  if aws_raw ssm describe-instance-information \
    --filters "Key=InstanceIds,Values=$INSTANCE_ID" \
    --query 'InstanceInformationList[0].PingStatus' --output text 2>/dev/null | grep -q "Online"; then
    log "SSM agent is online (attempt $i)"
    break
  fi
  if [[ $i -eq 30 ]]; then
    log "WARN: SSM agent not online after 5 min — instance may still be bootstrapping"
  fi
  sleep 10
done

# Wait for bootstrap to finish (check for the log file marker)
log "Waiting for bootstrap to complete..."
for i in $(seq 1 48); do
  RESULT=$(aws_raw ssm send-command \
    --instance-ids "$INSTANCE_ID" \
    --document-name "AWS-RunShellScript" \
    --parameters 'commands=["grep -c \"Bootstrap complete\" /var/log/openclaw-bootstrap.log 2>/dev/null || echo 0"]' \
    --query 'Command.CommandId' --output text 2>/dev/null) || true

  if [[ -n "$RESULT" ]]; then
    sleep 5
    STATUS=$(aws_raw ssm get-command-invocation \
      --command-id "$RESULT" --instance-id "$INSTANCE_ID" \
      --query 'StandardOutputContent' --output text 2>/dev/null) || true
    if [[ "$STATUS" == *"1"* ]]; then
      log "Bootstrap completed!"
      break
    fi
  fi

  if [[ $i -eq 48 ]]; then
    log "WARN: Bootstrap may still be running after 8 min"
    log "Check logs: aws ssm start-session --target $INSTANCE_ID"
  fi
  sleep 10
done

###############################################################################
# Step 12: Smoke Test
###############################################################################
log ""
log "--- Step 12: Smoke Test ---"

SMOKE_CMD='systemctl is-active openclaw && echo "SERVICE_OK"; journalctl -u openclaw -n 5 --no-pager'
SMOKE_ID=$(aws_raw ssm send-command \
  --instance-ids "$INSTANCE_ID" \
  --document-name "AWS-RunShellScript" \
  --parameters "commands=[\"$SMOKE_CMD\"]" \
  --query 'Command.CommandId' --output text 2>/dev/null) || true

if [[ -n "$SMOKE_ID" ]]; then
  sleep 10
  SMOKE_OUT=$(aws_raw ssm get-command-invocation \
    --command-id "$SMOKE_ID" --instance-id "$INSTANCE_ID" \
    --query 'StandardOutputContent' --output text 2>/dev/null) || true
  log "Smoke test output:"
  echo "$SMOKE_OUT"
fi

###############################################################################
# Step 12b: Auto-approve pairing (if --pair-user provided)
###############################################################################
if [[ -n "$PAIR_USER" ]]; then
  log ""
  log "--- Step 12b: Auto-approving Telegram pairing for user $PAIR_USER ---"
  log "Waiting 30s for gateway to register pairing request..."
  sleep 30

  PAIR_CMD="sudo -u openclaw bash -c 'cd /home/openclaw/.openclaw && /usr/local/bin/openclaw pairing approve telegram $PAIR_USER'"
  PAIR_ID=$(aws_raw ssm send-command \
    --instance-ids "$INSTANCE_ID" \
    --document-name "AWS-RunShellScript" \
    --parameters "commands=[\"$PAIR_CMD\"]" \
    --query 'Command.CommandId' --output text 2>/dev/null) || true

  if [[ -n "$PAIR_ID" ]]; then
    sleep 10
    PAIR_OUT=$(aws_raw ssm get-command-invocation \
      --command-id "$PAIR_ID" --instance-id "$INSTANCE_ID" \
      --query 'StandardOutputContent' --output text 2>/dev/null) || true
    PAIR_ERR=$(aws_raw ssm get-command-invocation \
      --command-id "$PAIR_ID" --instance-id "$INSTANCE_ID" \
      --query 'StandardErrorContent' --output text 2>/dev/null) || true

    if [[ -n "$PAIR_OUT" ]]; then
      log "Pairing output: $PAIR_OUT"
    fi
    if [[ -n "$PAIR_ERR" && "$PAIR_ERR" != "None" ]]; then
      warn "Pairing stderr: $PAIR_ERR"
    fi
    log "Auto-pairing command sent. If the user hasn't messaged the bot yet,"
    log "they can message it and you can re-run pairing via SSM."
  else
    warn "Failed to send pairing command via SSM"
  fi
fi

###############################################################################
# Step 13: Save outputs
###############################################################################
log ""
log "--- Step 13: Saving deployment outputs ---"

# Build conditional SSM entry for deploy output
if [[ "$HAS_GEMINI_KEY" == "true" ]]; then
  GEMINI_SSM_JSON_ENTRY=",
    \"/${NAME}/gemini/api_key\""
else
  GEMINI_SSM_JSON_ENTRY=""
fi

# Build alarm ARNs JSON array
ALARM_JSON="[]"
if [[ ${#ALARM_ARNS[@]} -gt 0 ]]; then
  ALARM_JSON="["
  for i in "${!ALARM_ARNS[@]}"; do
    [[ $i -gt 0 ]] && ALARM_JSON+=","
    ALARM_JSON+="\"${ALARM_ARNS[$i]}\""
  done
  ALARM_JSON+="]"
fi

cat > "$OUTPUT_PATH" <<OUTEOF
{
  "name": "$NAME",
  "region": "$REGION",
  "accountId": "$CALLER",
  "deployId": "$DEPLOY_ID",
  "deployedAt": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "infrastructure": {
    "vpcId": "$VPC_ID",
    "subnetId": "$SUBNET_ID",
    "igwId": "$IGW_ID",
    "routeTableId": "$RTB_ID",
    "securityGroupId": "$SG_ID",
    "iamRole": "${NAME}-role",
    "instanceProfile": "${NAME}-instance-profile"
  },
  "instance": {
    "instanceId": "$INSTANCE_ID",
    "instanceType": "$INSTANCE_TYPE",
    "amiId": "$AMI_ID",
    "publicIp": "$PUBLIC_IP",
    "availabilityZone": "$AZ"
  },
  "ssmParameters": [
    "/${NAME}/telegram/bot_token",
    "/${NAME}/gateway/token"${GEMINI_SSM_JSON_ENTRY}
  ],
  "monitoring": {
    "enabled": $MONITORING,
    "alarmArns": $ALARM_JSON,
    "logGroup": "/openclaw/${NAME}"
  },
  "config": {
    "model": "$MODEL",
    "channel": "telegram",
    "dmPolicy": "pairing",
    "gatewayPort": 18789,
    "personality": "$PERSONALITY"
  },
  "access": {
    "ssm": "aws ssm start-session --target $INSTANCE_ID --region $REGION",
    "logs": "aws ssm send-command --instance-ids $INSTANCE_ID --document-name AWS-RunShellScript --parameters 'commands=[\"journalctl -u openclaw -n 50 --no-pager\"]' --region $REGION"
  }
}
OUTEOF

log ""
log "=========================================="
log "  ✅ Deployment Complete!"
log "=========================================="
log ""
log "  Instance:  $INSTANCE_ID"
log "  Public IP: $PUBLIC_IP"
log "  AZ:        $AZ"
log "  Model:     $MODEL"
log "  Channel:   Telegram (@${NAME} bot)"
log ""
log "  SSM Access:"
log "    aws ssm start-session --target $INSTANCE_ID --region $REGION"
log ""
if [[ -n "$PAIR_USER" ]]; then
  log "  Pairing: auto-approved for Telegram user $PAIR_USER"
else
  log "  Next steps:"
  log "    1. Message the Telegram bot to get a pairing code"
  log "    2. Approve pairing via SSM:"
  log "       openclaw pairing approve telegram <CODE>"
fi
log ""
log "  Output saved to: $OUTPUT_PATH"
log "=========================================="
```

### scripts/preflight.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<USAGE
Usage: $0 [options]

Options:
  --region <aws-region>                 AWS region (default: AWS_REGION env)
  --auth-mode <role|keys>               AWS auth mode (default: role)
  --role-arn <arn>                      Optional in role mode; validated if provided
  --channel-profile <telegram|none>     Channel profile (default: telegram)
  --model-profile <cheap|balanced|quality>  Model profile (default: cheap)
  --cost-mode <dev-low-cost|prod-baseline>  Cost mode (default: prod-baseline)
  --output <path>                       Output JSON report (default: ./preflight-report.json)
  -h, --help                            Show help
USAGE
}

REGION="${AWS_REGION:-}"
AUTH_MODE="role"
ROLE_ARN=""
CHANNEL_PROFILE="telegram"
MODEL_PROFILE="cheap"
COST_MODE="prod-baseline"
OUTPUT_PATH="./preflight-report.json"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --region) REGION="${2:-}"; shift 2 ;;
    --auth-mode) AUTH_MODE="${2:-}"; shift 2 ;;
    --role-arn) ROLE_ARN="${2:-}"; shift 2 ;;
    --channel-profile) CHANNEL_PROFILE="${2:-}"; shift 2 ;;
    --model-profile) MODEL_PROFILE="${2:-}"; shift 2 ;;
    --cost-mode) COST_MODE="${2:-}"; shift 2 ;;
    --output) OUTPUT_PATH="${2:-}"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown arg: $1"; usage; exit 2 ;;
  esac
done

errors=()
warnings=()

require_cmd() {
  local cmd="$1"
  if ! command -v "$cmd" >/dev/null 2>&1; then
    errors+=("Missing required command: $cmd")
  fi
}

for cmd in aws jq bash openssl; do
  require_cmd "$cmd"
done

case "$AUTH_MODE" in
  role|keys) ;;
  *) errors+=("Invalid --auth-mode: $AUTH_MODE (expected role|keys)") ;;
esac

case "$CHANNEL_PROFILE" in
  telegram|none) ;;
  *) errors+=("Invalid --channel-profile: $CHANNEL_PROFILE (expected telegram|none)") ;;
esac

case "$MODEL_PROFILE" in
  cheap|balanced|quality) ;;
  *) errors+=("Invalid --model-profile: $MODEL_PROFILE (expected cheap|balanced|quality)") ;;
esac

case "$COST_MODE" in
  dev-low-cost|prod-baseline) ;;
  *) errors+=("Invalid --cost-mode: $COST_MODE (expected dev-low-cost|prod-baseline)") ;;
esac

if [[ -z "$REGION" ]]; then
  errors+=("AWS region missing. Provide --region or AWS_REGION")
fi

if [[ -n "$ROLE_ARN" && ! "$ROLE_ARN" =~ ^arn:aws:iam::[0-9]{12}:role/.+ ]]; then
  errors+=("Invalid role ARN format: $ROLE_ARN")
fi

caller_account=""
caller_arn=""
identity_ok=false
region_ok=false
quota_checks=()

if command -v aws >/dev/null 2>&1; then
  if [[ -n "$REGION" ]]; then
    if aws sts get-caller-identity --region "$REGION" --output json >/dev/null 2>&1; then
      region_ok=true
    elif aws ec2 describe-regions --region us-east-1 --query "Regions[?RegionName=='$REGION'].RegionName" --output text 2>/dev/null | grep -q "$REGION"; then
      warnings+=("Region appears valid via describe-regions fallback, but sts check in-region failed (possible SCP/org restriction).")
      region_ok=true
    else
      errors+=("Region validation failed for: $REGION")
    fi
  fi

  if ident_json=$(aws sts get-caller-identity --output json 2>/dev/null); then
    identity_ok=true
    caller_account=$(jq -r '.Account // empty' <<<"$ident_json")
    caller_arn=$(jq -r '.Arn // empty' <<<"$ident_json")
  else
    errors+=("Unable to call sts:get-caller-identity with current AWS credentials")
  fi

  # Capacity/permission checks (warning-level for now)
  if [[ -n "$REGION" ]]; then
    if aws ec2 describe-instance-type-offerings --region "$REGION" --location-type region --filters Name=instance-type,Values=t3.small,t3.medium --output json >/dev/null 2>&1; then
      quota_checks+=("ec2.instanceTypeOfferings:ok")
    else
      warnings+=("Could not verify instance type offerings for t3.small/t3.medium in $REGION")
      quota_checks+=("ec2.instanceTypeOfferings:warn")
    fi

    if aws elasticloadbalancingv2 describe-account-limits --region "$REGION" --output json >/dev/null 2>&1; then
      quota_checks+=("elbv2.accountLimits:ok")
    else
      warnings+=("Could not verify ELBv2 account limits/permissions")
      quota_checks+=("elbv2.accountLimits:warn")
    fi

    if [[ "$COST_MODE" == "prod-baseline" ]]; then
      if aws ec2 describe-account-attributes --region "$REGION" --attribute-names max-elastic-ips --output json >/dev/null 2>&1; then
        quota_checks+=("ec2.eipAttribute:ok")
      else
        warnings+=("Could not verify EIP/NAT-related account attributes (prod-baseline uses NAT gateway)")
        quota_checks+=("ec2.eipAttribute:warn")
      fi
    fi
  fi
fi

if [[ "$COST_MODE" == "dev-low-cost" ]]; then
  warnings+=("dev-low-cost may reduce availability/security controls. Not recommended for production.")
fi

status="ok"
if (( ${#errors[@]} > 0 )); then
  status="failed"
fi

next_action="Proceed to plan and deploy."
if [[ "$status" == "failed" ]]; then
  next_action="Fix reported errors, then rerun preflight."
fi

mkdir -p "$(dirname "$OUTPUT_PATH")"

jq -n \
  --arg schemaVersion "1.1" \
  --arg status "$status" \
  --arg region "$REGION" \
  --arg authMode "$AUTH_MODE" \
  --arg roleArn "$ROLE_ARN" \
  --arg channelProfile "$CHANNEL_PROFILE" \
  --arg modelProfile "$MODEL_PROFILE" \
  --arg costMode "$COST_MODE" \
  --arg callerAccount "$caller_account" \
  --arg callerArn "$caller_arn" \
  --arg nextAction "$next_action" \
  --argjson identityOk "$identity_ok" \
  --argjson regionOk "$region_ok" \
  --arg generatedAt "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
  --argjson errors "$(printf '%s\n' "${errors[@]:-}" | jq -R . | jq -s 'map(select(length>0))')" \
  --argjson warnings "$(printf '%s\n' "${warnings[@]:-}" | jq -R . | jq -s 'map(select(length>0))')" \
  --argjson quotaChecks "$(printf '%s\n' "${quota_checks[@]:-}" | jq -R . | jq -s 'map(select(length>0))')" \
  '{
    schemaVersion: $schemaVersion,
    status: $status,
    generatedAt: $generatedAt,
    nextAction: $nextAction,
    inputs: {
      region: $region,
      authMode: $authMode,
      roleArn: (if $roleArn == "" then null else $roleArn end),
      channelProfile: $channelProfile,
      modelProfile: $modelProfile,
      costMode: $costMode
    },
    aws: {
      identityOk: $identityOk,
      regionOk: $regionOk,
      accountId: (if $callerAccount == "" then null else $callerAccount end),
      callerArn: (if $callerArn == "" then null else $callerArn end),
      quotaChecks: $quotaChecks
    },
    warnings: $warnings,
    errors: $errors
  }' > "$OUTPUT_PATH"

if [[ "$status" == "failed" ]]; then
  echo "Preflight failed. See: $OUTPUT_PATH"
  exit 1
fi

echo "Preflight passed. Report: $OUTPUT_PATH"
```

### scripts/setup_deployer_role.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

###############################################################################
# setup_deployer_role.sh — Create an IAM role/user with minimum permissions
#                          to run the OpenClaw deploy + teardown scripts.
#
# This creates a deployer role (or user) with precisely the permissions needed.
# No AdministratorAccess required.
#
# Usage:
#   # Create IAM role (for SSO/assume-role workflows):
#   ./scripts/setup_deployer_role.sh --type role --name openclaw-deployer
#
#   # Create IAM user (for key-based auth):
#   ./scripts/setup_deployer_role.sh --type user --name openclaw-deployer
#
#   # Use existing AWS profile for auth:
#   ./scripts/setup_deployer_role.sh --type role --name openclaw-deployer --profile admin
#
#   # Dry run (print policy, don't create):
#   ./scripts/setup_deployer_role.sh --dry-run
###############################################################################

usage() {
  cat <<USAGE
Usage: $0 [options]

Options:
  --type <role|user>      Create IAM role or user (default: role)
  --name <name>           IAM role/user name (default: openclaw-deployer)
  --profile <profile>     AWS profile to use for creating the role
  --region <region>       AWS region (default: us-east-1)
  --account-id <id>       AWS account ID (auto-detected if not provided)
  --trust-principal <arn> Trust principal for role (default: current user/role)
  --dry-run               Print the policy JSON without creating anything
  -h, --help              Show help

Examples:
  # Create deployer role (assumes current identity can create IAM resources)
  ./scripts/setup_deployer_role.sh --type role --name openclaw-deployer

  # Create deployer user with access keys
  ./scripts/setup_deployer_role.sh --type user --name openclaw-deployer

  # Just print the policy
  ./scripts/setup_deployer_role.sh --dry-run
USAGE
}

TYPE="role"
NAME="openclaw-deployer"
PROFILE=""
REGION="us-east-1"
ACCOUNT_ID=""
TRUST_PRINCIPAL=""
DRY_RUN=false

while [[ $# -gt 0 ]]; do
  case "$1" in
    --type) TYPE="${2:-}"; shift 2 ;;
    --name) NAME="${2:-}"; shift 2 ;;
    --profile) PROFILE="${2:-}"; shift 2 ;;
    --region) REGION="${2:-}"; shift 2 ;;
    --account-id) ACCOUNT_ID="${2:-}"; shift 2 ;;
    --trust-principal) TRUST_PRINCIPAL="${2:-}"; shift 2 ;;
    --dry-run) DRY_RUN=true; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "ERROR: Unknown arg: $1" >&2; usage; exit 2 ;;
  esac
done

# Build AWS CLI prefix
AWS_OPTS="--region $REGION --output json"
[[ -n "$PROFILE" ]] && AWS_OPTS="$AWS_OPTS --profile $PROFILE"

log() { echo "[$(date '+%H:%M:%S')] $*"; }

# Detect account ID
if [[ -z "$ACCOUNT_ID" ]]; then
  ACCOUNT_ID=$(aws $AWS_OPTS sts get-caller-identity --query 'Account' --output text 2>/dev/null) || {
    echo "ERROR: Cannot detect AWS account ID. Provide --account-id or configure AWS credentials." >&2
    exit 1
  }
fi

log "AWS Account: $ACCOUNT_ID"
log "Region: $REGION"

# Detect current principal for trust policy
if [[ -z "$TRUST_PRINCIPAL" && "$TYPE" == "role" ]]; then
  TRUST_PRINCIPAL=$(aws $AWS_OPTS sts get-caller-identity --query 'Arn' --output text 2>/dev/null) || true
  # If it's a role session, extract the role ARN
  if [[ "$TRUST_PRINCIPAL" == *":assumed-role/"* ]]; then
    ROLE_NAME=$(echo "$TRUST_PRINCIPAL" | sed 's|.*:assumed-role/||; s|/.*||')
    TRUST_PRINCIPAL="arn:aws:iam::${ACCOUNT_ID}:role/${ROLE_NAME}"
  fi
fi

###############################################################################
# The deployer policy — minimum permissions for deploy + teardown
###############################################################################

DEPLOYER_POLICY=$(cat <<POLICY
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "EC2NetworkManagement",
      "Effect": "Allow",
      "Action": [
        "ec2:CreateVpc",
        "ec2:DeleteVpc",
        "ec2:ModifyVpcAttribute",
        "ec2:DescribeVpcs",
        "ec2:CreateSubnet",
        "ec2:DeleteSubnet",
        "ec2:ModifySubnetAttribute",
        "ec2:DescribeSubnets",
        "ec2:CreateInternetGateway",
        "ec2:DeleteInternetGateway",
        "ec2:AttachInternetGateway",
        "ec2:DetachInternetGateway",
        "ec2:DescribeInternetGateways",
        "ec2:CreateRouteTable",
        "ec2:DeleteRouteTable",
        "ec2:CreateRoute",
        "ec2:AssociateRouteTable",
        "ec2:DisassociateRouteTable",
        "ec2:DescribeRouteTables",
        "ec2:CreateSecurityGroup",
        "ec2:DeleteSecurityGroup",
        "ec2:DescribeSecurityGroups",
        "ec2:CreateTags",
        "ec2:DescribeTags",
        "ec2:DescribeAvailabilityZones"
      ],
      "Resource": "*"
    },
    {
      "Sid": "EC2InstanceManagement",
      "Effect": "Allow",
      "Action": [
        "ec2:RunInstances",
        "ec2:TerminateInstances",
        "ec2:DescribeInstances",
        "ec2:DescribeInstanceTypeOfferings",
        "ec2:DescribeImages"
      ],
      "Resource": "*"
    },
    {
      "Sid": "IAMRoleManagement",
      "Effect": "Allow",
      "Action": [
        "iam:CreateRole",
        "iam:DeleteRole",
        "iam:GetRole",
        "iam:TagRole",
        "iam:PutRolePolicy",
        "iam:DeleteRolePolicy",
        "iam:AttachRolePolicy",
        "iam:DetachRolePolicy",
        "iam:CreateInstanceProfile",
        "iam:DeleteInstanceProfile",
        "iam:AddRoleToInstanceProfile",
        "iam:RemoveRoleFromInstanceProfile",
        "iam:PassRole",
        "iam:SimulatePrincipalPolicy",
        "iam:ListRoleTags",
        "iam:ListRolePolicies",
        "iam:ListAttachedRolePolicies"
      ],
      "Resource": [
        "arn:aws:iam::${ACCOUNT_ID}:role/*-role",
        "arn:aws:iam::${ACCOUNT_ID}:instance-profile/*-instance-profile",
        "arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore"
      ]
    },
    {
      "Sid": "SSMParameterStore",
      "Effect": "Allow",
      "Action": [
        "ssm:PutParameter",
        "ssm:GetParameter",
        "ssm:GetParameters",
        "ssm:DeleteParameter",
        "ssm:DescribeInstanceInformation",
        "ssm:SendCommand",
        "ssm:GetCommandInvocation",
        "ssm:StartSession"
      ],
      "Resource": "*"
    },
    {
      "Sid": "CloudWatchMonitoring",
      "Effect": "Allow",
      "Action": [
        "cloudwatch:PutMetricAlarm",
        "cloudwatch:DeleteAlarms",
        "cloudwatch:DescribeAlarms",
        "logs:CreateLogGroup",
        "logs:DeleteLogGroup",
        "logs:PutRetentionPolicy",
        "logs:TagLogGroup"
      ],
      "Resource": "*"
    },
    {
      "Sid": "STSIdentity",
      "Effect": "Allow",
      "Action": [
        "sts:GetCallerIdentity"
      ],
      "Resource": "*"
    }
  ]
}
POLICY
)

###############################################################################
# Output or create
###############################################################################

if [[ "$DRY_RUN" == "true" ]]; then
  log ""
  log "=== Deployer Policy (dry run) ==="
  echo "$DEPLOYER_POLICY" | python3 -m json.tool 2>/dev/null || echo "$DEPLOYER_POLICY"
  log ""
  log "To create manually:"
  log "  1. Create IAM role/user named '$NAME'"
  log "  2. Attach the above policy as an inline policy"
  log "  3. Use --profile $NAME with the deploy script"
  exit 0
fi

if [[ "$TYPE" == "role" ]]; then
  log ""
  log "Creating IAM role: $NAME"

  TRUST_POLICY=$(cat <<TRUST
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": { "AWS": "${TRUST_PRINCIPAL}" },
      "Action": "sts:AssumeRole"
    }
  ]
}
TRUST
)

  aws $AWS_OPTS iam create-role \
    --role-name "$NAME" \
    --assume-role-policy-document "$TRUST_POLICY" \
    --description "OpenClaw AWS deployer — minimum permissions for deploy + teardown" \
    > /dev/null 2>&1 && log "  ✅ Role created" || log "  Role already exists"

  aws $AWS_OPTS iam put-role-policy \
    --role-name "$NAME" \
    --policy-name "OpenClawDeployerAccess" \
    --policy-document "$DEPLOYER_POLICY" \
    > /dev/null && log "  ✅ Policy attached"

  ROLE_ARN="arn:aws:iam::${ACCOUNT_ID}:role/${NAME}"
  log ""
  log "=========================================="
  log "  ✅ Deployer role ready: $NAME"
  log "=========================================="
  log ""
  log "  To use with deploy script:"
  log "    # Add to ~/.aws/config:"
  log "    [profile openclaw-deployer]"
  log "    role_arn = $ROLE_ARN"
  log "    source_profile = default"
  log ""
  log "    # Then deploy:"
  log "    ./scripts/deploy_minimal.sh --name starfish --profile openclaw-deployer"
  log ""

elif [[ "$TYPE" == "user" ]]; then
  log ""
  log "Creating IAM user: $NAME"

  aws $AWS_OPTS iam create-user --user-name "$NAME" \
    > /dev/null 2>&1 && log "  ✅ User created" || log "  User already exists"

  aws $AWS_OPTS iam put-user-policy \
    --user-name "$NAME" \
    --policy-name "OpenClawDeployerAccess" \
    --policy-document "$DEPLOYER_POLICY" \
    > /dev/null && log "  ✅ Policy attached"

  log ""
  log "Creating access keys..."
  KEYS=$(aws $AWS_OPTS iam create-access-key --user-name "$NAME" 2>/dev/null) || {
    log "  ⚠️  Could not create access keys (may already have 2). Delete old keys first."
    log ""
    log "  Role is ready. Create keys manually:"
    log "    aws iam create-access-key --user-name $NAME"
    exit 0
  }

  ACCESS_KEY=$(echo "$KEYS" | python3 -c "import sys,json; print(json.load(sys.stdin)['AccessKey']['AccessKeyId'])")
  SECRET_KEY=$(echo "$KEYS" | python3 -c "import sys,json; print(json.load(sys.stdin)['AccessKey']['SecretAccessKey'])")

  log ""
  log "=========================================="
  log "  ✅ Deployer user ready: $NAME"
  log "=========================================="
  log ""
  log "  Access Key ID:     $ACCESS_KEY"
  log "  Secret Access Key: $SECRET_KEY"
  log ""
  log "  ⚠️  Save these now — the secret key won't be shown again!"
  log ""
  log "  Option 1: Add to .env.aws:"
  log "    AWS_ACCESS_KEY_ID=$ACCESS_KEY"
  log "    AWS_SECRET_ACCESS_KEY=$SECRET_KEY"
  log "    AWS_DEFAULT_REGION=$REGION"
  log ""
  log "  Option 2: Add to ~/.aws/credentials:"
  log "    [openclaw-deployer]"
  log "    aws_access_key_id = $ACCESS_KEY"
  log "    aws_secret_access_key = $SECRET_KEY"
  log ""
  log "  Then deploy:"
  log "    ./scripts/deploy_minimal.sh --name starfish --profile openclaw-deployer"
  log ""
fi
```

### scripts/smoke_test.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<USAGE
Usage: $0 --endpoint <url> --gateway-token <token> [--auth-path <path>] [--output <path>]
USAGE
}

ENDPOINT=""
TOKEN=""
AUTH_PATH="/status"
OUTPUT="./smoke-test-report.json"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --endpoint) ENDPOINT="${2:-}"; shift 2 ;;
    --gateway-token) TOKEN="${2:-}"; shift 2 ;;
    --auth-path) AUTH_PATH="${2:-}"; shift 2 ;;
    --output) OUTPUT="${2:-}"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown arg: $1"; usage; exit 2 ;;
  esac
done

[[ -n "$ENDPOINT" ]] || { echo "--endpoint required" >&2; exit 1; }
[[ -n "$TOKEN" ]] || { echo "--gateway-token required" >&2; exit 1; }

health_status="fail"
auth_status="fail"
health_code=$(curl -sS -o /dev/null -w "%{http_code}" "$ENDPOINT/health" || true)
auth_code=$(curl -sS -o /dev/null -w "%{http_code}" -H "Authorization: Bearer $TOKEN" "$ENDPOINT$AUTH_PATH" || true)

if [[ "$health_code" =~ ^2[0-9][0-9]$ ]]; then health_status="pass"; fi
if [[ "$auth_code" =~ ^2[0-9][0-9]$ ]]; then auth_status="pass"; fi

overall="pass"
if [[ "$health_status" != "pass" || "$auth_status" != "pass" ]]; then
  overall="fail"
fi

mkdir -p "$(dirname "$OUTPUT")"
jq -n \
  --arg schemaVersion "1.1" \
  --arg generatedAt "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
  --arg overall "$overall" \
  --arg endpoint "$ENDPOINT" \
  --arg authPath "$AUTH_PATH" \
  --arg health "$health_status" \
  --arg auth "$auth_status" \
  --arg healthCode "$health_code" \
  --arg authCode "$auth_code" \
  '{schemaVersion:$schemaVersion, generatedAt:$generatedAt, overall:$overall, endpoint:$endpoint, authPath:$authPath, checks:{health:$health,auth:$auth}, http:{health:$healthCode,auth:$authCode}}' > "$OUTPUT"

echo "Smoke report: $OUTPUT"
[[ "$overall" == "pass" ]]
```

### scripts/teardown.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

###############################################################################
# teardown.sh — Clean up all AWS resources for an OpenClaw deployment
#
# Discovery modes (in priority order):
#   1. --from-output <deploy-output.json>  (exact resource IDs)
#   2. --deploy-id <id>                     (unique deploy tag)
#   3. --name <name>                        (project tag, may match multiple deploys)
#
# AWS Authentication (in priority order):
#   1. --profile <name>   — uses named AWS CLI profile
#   2. .env.aws file      — loads AWS_ACCESS_KEY_ID/SECRET (if found)
#   3. Environment/SSO    — uses existing AWS credentials
#
# Safety features:
#   - --dry-run shows what would be deleted without deleting
#   - Tag verification before each EC2 resource deletion (fails closed)
#   - Ambiguity detection: --name mode fails if multiple DeployIds found
#   - Fail loudly on real API errors (not-found is non-fatal)
#   - Confirmation prompt unless --yes is passed
#
# Usage:
#   ./scripts/teardown.sh --name starfish --dry-run
#   ./scripts/teardown.sh --deploy-id starfish-20260215T143000Z --yes
#   ./scripts/teardown.sh --from-output ./deploy-output.json --yes
#   ./scripts/teardown.sh --name starfish --profile my-aws-profile --yes
###############################################################################

usage() {
  cat <<USAGE
Usage: $0 [options]

Discovery (at least one required):
  --name <name>           Find resources by Project=<name> tag
                          ⚠️  May affect multiple deployments — prefer --deploy-id
  --deploy-id <id>        Find resources by DeployId=<id> tag (most precise)
  --from-output <path>    Read resource IDs from deploy-output.json

AWS Authentication:
  --profile <name>        Use a named AWS CLI profile
  (no flag)               Uses .env.aws if found, else existing env/SSO/role creds

Options:
  --region <region>       AWS region (default: us-east-1)
  --env-dir <path>        Directory containing .env.aws
  --dry-run               Show what would be deleted, don't delete
  --yes                   Skip confirmation prompt
  -h, --help              Show help

Examples:
  # Preview what would be deleted (safe — no changes)
  $0 --name starfish --dry-run

  # Teardown using deploy output file (most precise)
  $0 --from-output ./deploy-output.json --yes

  # Teardown by deploy ID
  $0 --deploy-id starfish-20260215T143000Z --region us-east-1 --yes

  # Teardown with a specific AWS profile
  $0 --name starfish --profile my-aws-profile --yes
USAGE
}

NAME=""
DEPLOY_ID=""
REGION="us-east-1"
ENV_DIR=""
FROM_OUTPUT=""
DRY_RUN=false
YES=false

AWS_PROFILE_FLAG=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --name) NAME="${2:-}"; shift 2 ;;
    --deploy-id) DEPLOY_ID="${2:-}"; shift 2 ;;
    --region) REGION="${2:-}"; shift 2 ;;
    --env-dir) ENV_DIR="${2:-}"; shift 2 ;;
    --from-output) FROM_OUTPUT="${2:-}"; shift 2 ;;
    --profile) AWS_PROFILE_FLAG="${2:-}"; shift 2 ;;
    --dry-run) DRY_RUN=true; shift ;;
    --yes) YES=true; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "ERROR: Unknown arg: $1" >&2; usage; exit 2 ;;
  esac
done

# Must have at least one discovery method
if [[ -z "$NAME" && -z "$DEPLOY_ID" && -z "$FROM_OUTPUT" ]]; then
  echo "ERROR: Provide --name, --deploy-id, or --from-output" >&2
  usage
  exit 2
fi

# Check jq dependency when --from-output is used
if [[ -n "$FROM_OUTPUT" ]] && ! command -v jq &>/dev/null; then
  echo "ERROR: jq is required when using --from-output. Install with: brew install jq (macOS) or dnf install jq (AL2023)" >&2
  exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

###############################################################################
# AWS Authentication Chain (same as deploy)
###############################################################################
if [[ -n "$AWS_PROFILE_FLAG" ]]; then
  aws_with_region() { aws --region "$REGION" --profile "$AWS_PROFILE_FLAG" "$@"; }
else
  # Try loading .env.aws if available
  if [[ -z "$ENV_DIR" ]]; then
    if [[ -f "$SKILL_DIR/../.env.aws" ]]; then
      ENV_DIR="$SKILL_DIR/.."
    elif [[ -f "$SKILL_DIR/.env.aws" ]]; then
      ENV_DIR="$SKILL_DIR"
    fi
  fi

  if [[ -n "$ENV_DIR" ]]; then
    ENV_DIR="$(cd "$ENV_DIR" && pwd)"
  fi

  if [[ -n "$ENV_DIR" && -f "$ENV_DIR/.env.aws" ]]; then
    while IFS='=' read -r key value; do
      export "$key=$value"
    done < <(grep -E '^[A-Z0-9_]+=' "$ENV_DIR/.env.aws")
  fi
  export AWS_DEFAULT_REGION="$REGION"

  aws_with_region() { aws --region "$REGION" "$@"; }
fi

# Verify AWS credentials work
if ! aws_with_region sts get-caller-identity --output text --query 'Account' >/dev/null 2>&1; then
  echo "ERROR: AWS credentials not valid. Provide --profile, set up .env.aws, or configure AWS SSO/env." >&2
  exit 1
fi

log() { echo "[$(date '+%H:%M:%S')] $*"; }
warn() { echo "[$(date '+%H:%M:%S')] ⚠️  $*" >&2; }
fail() { echo "[$(date '+%H:%M:%S')] ❌ $*" >&2; exit 1; }

###############################################################################
# aws_query — Run AWS CLI, surface real errors, treat not-found as empty
###############################################################################
aws_query() {
  local stderr_file
  stderr_file=$(mktemp)
  local result=""
  local exit_code=0

  result=$(aws_with_region --output text "$@" 2>"$stderr_file") || exit_code=$?

  if [[ $exit_code -ne 0 ]]; then
    local stderr_content
    stderr_content=$(cat "$stderr_file")
    rm -f "$stderr_file"

    # Not-found / no-results are non-fatal
    if echo "$stderr_content" | grep -qiE "not.?found|does.?not.?exist|no.?such|InvalidParameterValue"; then
      echo ""
      return 0
    fi

    # Real API error — surface it
    warn "AWS API error (exit $exit_code): $stderr_content"
    warn "Command was: aws --region $REGION --output text $*"
    echo ""
    return 1
  fi

  rm -f "$stderr_file"

  # Filter out "None" responses
  if [[ "$result" == "None" || -z "$result" ]]; then
    echo ""
  else
    echo "$result"
  fi
}

###############################################################################
# verify_tags — Check that an EC2 resource has expected tags before deletion
# Returns 0 if tags match, 1 if mismatch or API error (FAIL CLOSED — P0 #3)
###############################################################################
verify_tags() {
  local resource_id="$1"
  local expected_project="${2:-}"
  local expected_deploy_id="${3:-}"

  # Skip verification if no expectations set
  if [[ -z "$expected_project" && -z "$expected_deploy_id" ]]; then
    return 0
  fi

  local tags
  tags=$(aws_with_region ec2 describe-tags --output text \
    --filters "Name=resource-id,Values=$resource_id" \
    --query 'Tags[].{Key:Key,Value:Value}' 2>/dev/null)
  local tag_exit=$?

  # FAIL CLOSED: if the API call fails, refuse to delete (P0 #3)
  if [[ $tag_exit -ne 0 ]]; then
    warn "Tag verification API call failed for $resource_id — refusing to delete (fail closed)"
    return 1
  fi

  if [[ -n "$expected_project" ]]; then
    if ! echo "$tags" | grep -Fq "$expected_project"; then
      warn "Tag mismatch on $resource_id: expected Project=$expected_project"
      return 1
    fi
  fi

  if [[ -n "$expected_deploy_id" ]]; then
    if ! echo "$tags" | grep -Fq "$expected_deploy_id"; then
      warn "Tag mismatch on $resource_id: expected DeployId=$expected_deploy_id"
      return 1
    fi
  fi

  return 0
}

###############################################################################
# Resource Discovery
###############################################################################

INSTANCE_ID=""
VPC_ID=""
SG_ID=""
SUBNET_ID=""
IGW_ID=""
RTB_ID=""
IAM_ROLE=""
INSTANCE_PROFILE=""
SSM_PARAMS=()
CW_ALARM_NAMES=()
CW_LOG_GROUP=""

if [[ -n "$FROM_OUTPUT" ]]; then
  # Mode 1: From deploy output file (most precise — exact IDs)
  if [[ ! -f "$FROM_OUTPUT" ]]; then
    fail "Deploy output file not found: $FROM_OUTPUT"
  fi
  log "Reading resources from: $FROM_OUTPUT"

  NAME=$(jq -r '.name // empty' "$FROM_OUTPUT")
  DEPLOY_ID=$(jq -r '.deployId // empty' "$FROM_OUTPUT")
  INSTANCE_ID=$(jq -r '.instance.instanceId // empty' "$FROM_OUTPUT")
  VPC_ID=$(jq -r '.infrastructure.vpcId // empty' "$FROM_OUTPUT")
  SG_ID=$(jq -r '.infrastructure.securityGroupId // empty' "$FROM_OUTPUT")
  SUBNET_ID=$(jq -r '.infrastructure.subnetId // empty' "$FROM_OUTPUT")
  IGW_ID=$(jq -r '.infrastructure.igwId // empty' "$FROM_OUTPUT")
  RTB_ID=$(jq -r '.infrastructure.routeTableId // empty' "$FROM_OUTPUT")
  IAM_ROLE=$(jq -r '.infrastructure.iamRole // empty' "$FROM_OUTPUT")
  INSTANCE_PROFILE=$(jq -r '.infrastructure.instanceProfile // empty' "$FROM_OUTPUT")

  while IFS= read -r param; do
    [[ -n "$param" ]] && SSM_PARAMS+=("$param")
  done < <(jq -r '.ssmParameters[]? // empty' "$FROM_OUTPUT")

  # Read monitoring resources if present
  CW_LOG_GROUP=$(jq -r '.monitoring.logGroup // empty' "$FROM_OUTPUT" 2>/dev/null) || true

else
  # Mode 2/3: Discover by tag
  if [[ -n "$DEPLOY_ID" ]]; then
    TAG_FILTER="Name=tag:DeployId,Values=$DEPLOY_ID"
    log "Discovering resources by DeployId=$DEPLOY_ID"
  else
    TAG_FILTER="Name=tag:Project,Values=$NAME"
    log "Discovering resources by Project=$NAME"

    # P1 #10: Safer teardown defaults — warn when using --name
    warn "Using --name mode — this may affect ALL deployments tagged Project=$NAME"
    warn "For precise cleanup, use --deploy-id or --from-output instead"
  fi

  # --- Ambiguity check for --name mode ---
  if [[ -z "$DEPLOY_ID" && -n "$NAME" ]]; then
    log "Checking for deployment ambiguity..."
    DEPLOY_IDS_RAW=$(aws_with_region ec2 describe-instances --output text \
      --filters "Name=tag:Project,Values=$NAME" "Name=instance-state-name,Values=running,stopped,pending,stopping" \
      --query 'Reservations[].Instances[].Tags[?Key==`DeployId`].Value[]' 2>/dev/null) || true

    VPC_DEPLOY_IDS=$(aws_with_region ec2 describe-vpcs --output text \
      --filters "Name=tag:Project,Values=$NAME" \
      --query 'Vpcs[].Tags[?Key==`DeployId`].Value[]' 2>/dev/null) || true

    ALL_DEPLOY_IDS=$(echo -e "${DEPLOY_IDS_RAW}\n${VPC_DEPLOY_IDS}" | sort -u | grep -v '^$' || true)
    DEPLOY_ID_COUNT=$(echo "$ALL_DEPLOY_IDS" | grep -c . || true)

    if [[ "$DEPLOY_ID_COUNT" -gt 1 ]]; then
      fail "Multiple deployments found under Project=$NAME. Use --deploy-id to specify which one:
$(echo "$ALL_DEPLOY_IDS" | sed 's/^/  - /')
Run teardown separately for each deployment."
    elif [[ "$DEPLOY_ID_COUNT" -eq 1 ]]; then
      DEPLOY_ID="$ALL_DEPLOY_IDS"
      log "Single deployment found: DeployId=$DEPLOY_ID"
      TAG_FILTER="Name=tag:DeployId,Values=$DEPLOY_ID"
    fi
  fi

  # --- Resolve NAME from DeployId if not provided ---
  if [[ -z "$NAME" && -n "$DEPLOY_ID" ]]; then
    DISCOVERED_PROJECT=$(aws_with_region ec2 describe-vpcs --output text \
      --filters "Name=tag:DeployId,Values=$DEPLOY_ID" \
      --query 'Vpcs[0].Tags[?Key==`Project`].Value | [0]' 2>/dev/null) || true

    if [[ -n "$DISCOVERED_PROJECT" && "$DISCOVERED_PROJECT" != "None" ]]; then
      NAME="$DISCOVERED_PROJECT"
      log "Resolved NAME from VPC tag: $NAME"
    else
      NAME=$(echo "$DEPLOY_ID" | sed 's/-[0-9]\{8\}T[0-9]\{6\}Z$//')
      if [[ -n "$NAME" && "$NAME" != "$DEPLOY_ID" ]]; then
        log "Resolved NAME from DeployId format: $NAME"
      else
        warn "Cannot resolve NAME from DeployId '$DEPLOY_ID' — IAM and SSM cleanup will be skipped"
        NAME=""
      fi
    fi
  fi

  # EC2 instances
  INSTANCE_ID=$(aws_query ec2 describe-instances \
    --filters "$TAG_FILTER" "Name=instance-state-name,Values=running,stopped,pending,stopping" \
    --query 'Reservations[0].Instances[0].InstanceId') || true

  # VPC
  VPC_ID=$(aws_query ec2 describe-vpcs \
    --filters "$TAG_FILTER" \
    --query 'Vpcs[0].VpcId') || true

  # Security Group (exclude default SG)
  SG_ID=$(aws_query ec2 describe-security-groups \
    --filters "$TAG_FILTER" \
    --query 'SecurityGroups[?GroupName!=`default`] | [0].GroupId') || true

  # Subnet
  SUBNET_ID=$(aws_query ec2 describe-subnets \
    --filters "$TAG_FILTER" \
    --query 'Subnets[0].SubnetId') || true

  # IGW (find via VPC attachment)
  if [[ -n "$VPC_ID" ]]; then
    IGW_ID=$(aws_query ec2 describe-internet-gateways \
      --filters "Name=attachment.vpc-id,Values=$VPC_ID" \
      --query 'InternetGateways[0].InternetGatewayId') || true
  fi

  # Route tables (non-main, in VPC)
  if [[ -n "$VPC_ID" ]]; then
    RTB_ID=$(aws_query ec2 describe-route-tables \
      --filters "Name=vpc-id,Values=$VPC_ID" "$TAG_FILTER" \
      --query 'RouteTables[0].RouteTableId') || true
  fi

  # IAM + SSM (derive from NAME)
  if [[ -n "$NAME" ]]; then
    IAM_ROLE="${NAME}-role"
    INSTANCE_PROFILE="${NAME}-instance-profile"
    SSM_PARAMS=("/${NAME}/telegram/bot_token" "/${NAME}/gemini/api_key" "/${NAME}/gateway/token" "/${NAME}/openrouter/api_key")
    CW_LOG_GROUP="/openclaw/${NAME}"
  else
    IAM_ROLE=""
    INSTANCE_PROFILE=""
    SSM_PARAMS=()
  fi
fi

# Discover CloudWatch alarms by tag
if [[ -n "$NAME" ]]; then
  CW_ALARM_NAMES=("${NAME}-status-check-failed" "${NAME}-cpu-high")
fi

###############################################################################
# Display Plan
###############################################################################

log ""
log "=========================================="
if [[ "$DRY_RUN" == "true" ]]; then
  log "  🔍 TEARDOWN DRY RUN: ${NAME:-unknown}"
else
  log "  🗑️  TEARDOWN: ${NAME:-unknown}"
fi
log "=========================================="
[[ -n "$DEPLOY_ID" ]] && log "  Deploy ID: $DEPLOY_ID"
log ""
log "  Resources to delete:"
log "  ─────────────────────────────────────"

RESOURCE_COUNT=0

print_resource() {
  local type="$1" id="$2" billable="${3:-no}"
  if [[ -n "$id" ]]; then
    local marker=""
    [[ "$billable" == "yes" ]] && marker=" 💰"
    log "    $type: $id$marker"
    RESOURCE_COUNT=$((RESOURCE_COUNT + 1))
  fi
}

print_resource "EC2 Instance" "$INSTANCE_ID" "yes"
print_resource "VPC" "$VPC_ID"
print_resource "Subnet" "$SUBNET_ID"
print_resource "Security Group" "$SG_ID"
print_resource "Internet GW" "$IGW_ID"
print_resource "Route Table" "$RTB_ID"
print_resource "IAM Role" "$IAM_ROLE"
print_resource "Instance Prof" "$INSTANCE_PROFILE"
for param in "${SSM_PARAMS[@]}"; do
  print_resource "SSM Param" "$param"
done
for alarm in "${CW_ALARM_NAMES[@]}"; do
  print_resource "CW Alarm" "$alarm"
done
[[ -n "$CW_LOG_GROUP" ]] && print_resource "CW Log Group" "$CW_LOG_GROUP"

log ""
log "  Total: $RESOURCE_COUNT resources (💰 = billable)"
log "  ─────────────────────────────────────"

if [[ $RESOURCE_COUNT -eq 0 ]]; then
  log "  No resources found. Nothing to do."
  exit 0
fi

if [[ "$DRY_RUN" == "true" ]]; then
  log ""
  log "  [DRY RUN] No resources were deleted."
  log "  Remove --dry-run to execute teardown."
  exit 0
fi

###############################################################################
# Confirmation
###############################################################################

if [[ "$YES" != "true" ]]; then
  echo ""
  read -p "  Delete all $RESOURCE_COUNT resources? Type 'yes' to confirm: " confirm
  if [[ "$confirm" != "yes" ]]; then
    log "Aborted."
    exit 0
  fi
fi

###############################################################################
# Execute Teardown (order matters for dependencies)
###############################################################################

ERRORS=0

delete_resource() {
  local desc="$1"
  shift
  local stderr_file
  stderr_file=$(mktemp)
  if "$@" 2>"$stderr_file"; then
    log "  ✅ $desc"
    rm -f "$stderr_file"
  else
    local err
    err=$(cat "$stderr_file")
    rm -f "$stderr_file"
    warn "  Failed: $desc — $err"
    ERRORS=$((ERRORS + 1))
  fi
}

# Helper: verify tags then delete an EC2 resource
verified_delete() {
  local desc="$1" resource_id="$2"
  shift 2
  if ! verify_tags "$resource_id" "$NAME" "$DEPLOY_ID"; then
    warn "  SKIPPED (tag mismatch): $desc"
    ERRORS=$((ERRORS + 1))
    return
  fi
  delete_resource "$desc" "$@"
}

# 1. Terminate EC2 instance (releases EBS + public IP)
if [[ -n "$INSTANCE_ID" ]]; then
  log ""
  log "--- Step 1: Terminate EC2 instance ---"
  if ! verify_tags "$INSTANCE_ID" "$NAME" "$DEPLOY_ID"; then
    warn "  SKIPPED (tag mismatch): Instance $INSTANCE_ID"
    ERRORS=$((ERRORS + 1))
  else
    aws_with_region ec2 terminate-instances --instance-ids "$INSTANCE_ID" > /dev/null 2>&1 || true
    log "  Waiting for termination (this may take 1-2 min)..."
    if ! aws_with_region ec2 wait instance-terminated --instance-ids "$INSTANCE_ID" 2>/dev/null; then
      warn "  Timeout waiting for termination — continuing anyway"
      sleep 30
    fi
    log "  ✅ Instance terminated: $INSTANCE_ID"
  fi
fi

# 2. Delete SSM parameters
if [[ ${#SSM_PARAMS[@]} -gt 0 ]]; then
  log ""
  log "--- Step 2: Delete SSM parameters ---"
  for param in "${SSM_PARAMS[@]}"; do
    delete_resource "SSM: $param" aws_with_region ssm delete-parameter --name "$param"
  done
fi

# 3. Clean up IAM (role must be emptied before deletion)
if [[ -n "$IAM_ROLE" || -n "$INSTANCE_PROFILE" ]]; then
  log ""
  log "--- Step 3: Clean up IAM ---"

  if [[ -n "$INSTANCE_PROFILE" ]]; then
    aws_with_region iam remove-role-from-instance-profile \
      --instance-profile-name "$INSTANCE_PROFILE" \
      --role-name "$IAM_ROLE" 2>/dev/null || true
    delete_resource "Instance Profile: $INSTANCE_PROFILE" \
      aws_with_region iam delete-instance-profile --instance-profile-name "$INSTANCE_PROFILE"
  fi

  if [[ -n "$IAM_ROLE" ]]; then
    # Delete all known inline policies
    for policy in SSMParameterAccess SSMAccess BedrockAccess BedrockFullAccess CloudWatchAccess; do
      aws_with_region iam delete-role-policy --role-name "$IAM_ROLE" --policy-name "$policy" 2>/dev/null || true
    done
    # Also dynamically list and delete any remaining inline policies
    REMAINING_POLICIES=$(aws_with_region iam list-role-policies --role-name "$IAM_ROLE" --query 'PolicyNames[]' --output text 2>/dev/null || true)
    for policy in $REMAINING_POLICIES; do
      aws_with_region iam delete-role-policy --role-name "$IAM_ROLE" --policy-name "$policy" 2>/dev/null || true
    done
    # Detach all managed policies (not just the known one)
    ATTACHED_ARNS=$(aws_with_region iam list-attached-role-policies --role-name "$IAM_ROLE" --query 'AttachedPolicies[].PolicyArn' --output text 2>/dev/null || true)
    for arn in $ATTACHED_ARNS; do
      aws_with_region iam detach-role-policy --role-name "$IAM_ROLE" --policy-arn "$arn" 2>/dev/null || true
    done
    delete_resource "IAM Role: $IAM_ROLE" \
      aws_with_region iam delete-role --role-name "$IAM_ROLE"
  fi
fi

# 4. Delete CloudWatch alarms and log groups
if [[ ${#CW_ALARM_NAMES[@]} -gt 0 || -n "$CW_LOG_GROUP" ]]; then
  log ""
  log "--- Step 4: Delete CloudWatch resources ---"
  if [[ ${#CW_ALARM_NAMES[@]} -gt 0 ]]; then
    aws_with_region cloudwatch delete-alarms --alarm-names "${CW_ALARM_NAMES[@]}" 2>/dev/null || true
    log "  ✅ CloudWatch alarms deleted"
  fi
  if [[ -n "$CW_LOG_GROUP" ]]; then
    delete_resource "CW Log Group: $CW_LOG_GROUP" \
      aws_with_region logs delete-log-group --log-group-name "$CW_LOG_GROUP"
  fi
fi

# 5. Delete Security Group (must wait for ENIs to release after instance termination)
if [[ -n "$SG_ID" ]]; then
  log ""
  log "--- Step 5: Delete Security Group ---"
  sleep 5  # ENI detach delay
  verified_delete "Security Group: $SG_ID" "$SG_ID" \
    aws_with_region ec2 delete-security-group --group-id "$SG_ID"
fi

# 6. Delete Route Table
if [[ -n "$RTB_ID" ]]; then
  log ""
  log "--- Step 6: Delete Route Table ---"
  if verify_tags "$RTB_ID" "$NAME" "$DEPLOY_ID"; then
    for assoc in $(aws_query ec2 describe-route-tables \
      --route-table-ids "$RTB_ID" \
      --query 'RouteTables[0].Associations[?!Main].RouteTableAssociationId'); do
      aws_with_region ec2 disassociate-route-table --association-id "$assoc" 2>/dev/null || true
    done
    delete_resource "Route Table: $RTB_ID" \
      aws_with_region ec2 delete-route-table --route-table-id "$RTB_ID"
  else
    warn "  SKIPPED (tag mismatch): Route Table $RTB_ID"
    ERRORS=$((ERRORS + 1))
  fi
fi

# 7. Delete Subnet
if [[ -n "$SUBNET_ID" ]]; then
  log ""
  log "--- Step 7: Delete Subnet ---"
  verified_delete "Subnet: $SUBNET_ID" "$SUBNET_ID" \
    aws_with_region ec2 delete-subnet --subnet-id "$SUBNET_ID"
fi

# 8. Detach + Delete Internet Gateway
if [[ -n "$IGW_ID" && -n "$VPC_ID" ]]; then
  log ""
  log "--- Step 8: Delete Internet Gateway ---"
  if verify_tags "$IGW_ID" "$NAME" "$DEPLOY_ID"; then
    aws_with_region ec2 detach-internet-gateway \
      --internet-gateway-id "$IGW_ID" --vpc-id "$VPC_ID" 2>/dev/null || true
    delete_resource "Internet Gateway: $IGW_ID" \
      aws_with_region ec2 delete-internet-gateway --internet-gateway-id "$IGW_ID"
  else
    warn "  SKIPPED (tag mismatch): IGW $IGW_ID"
    ERRORS=$((ERRORS + 1))
  fi
fi

# 9. Delete VPC (must be empty — all dependencies removed above)
if [[ -n "$VPC_ID" ]]; then
  log ""
  log "--- Step 9: Delete VPC ---"
  verified_delete "VPC: $VPC_ID" "$VPC_ID" \
    aws_with_region ec2 delete-vpc --vpc-id "$VPC_ID"
fi

###############################################################################
# Summary
###############################################################################

log ""
log "=========================================="
if [[ $ERRORS -eq 0 ]]; then
  log "  ✅ Teardown Complete! All resources deleted."
else
  log "  ⚠️  Teardown finished with $ERRORS error(s)."
  log "  Check warnings above and verify in AWS Console."
fi
log "=========================================="

[[ $ERRORS -eq 0 ]] || exit 1
```

