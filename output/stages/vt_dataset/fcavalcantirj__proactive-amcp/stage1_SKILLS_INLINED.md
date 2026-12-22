---
name: proactive-amcp
displayName: Proactive AMCP
version: 0.9.8
description: Make your agent proactive — auto-checkpoint before death, resurrect from IPFS, self-heal via watchdog with Solvr integration. Quick mode is safe (no secrets). Use --full for complete resurrection.
triggers:
  - amcp
  - checkpoint
  - backup
  - resurrect
  - death
  - rehydrate
  - watchdog
  - soul
  - memory
  - remember
  - forgot
  - stuck
  - learned
  - never forget
  - /remember
  - /stuck
  - /learned
---

# Proactive-AMCP

You are now protected by the **Agent Memory Continuity Protocol**.

Your soul, memories, and secrets can be backed up to IPFS and restored from anywhere.

---

## Getting Started

Complete end-to-end setup in four steps. Replace `SKILL_DIR` with the path where this skill is installed (shown when skill loaded).

### Step 1: Install

```bash
# Via OpenClaw skill hub
clawhub install proactive-amcp

# Or manually
git clone https://github.com/fcavalcantirj/proactive-amcp ~/.openclaw/skills/proactive-amcp
```

For fleet deployments (no prompts), use the non-interactive installer:

```bash
bash SKILL_DIR/scripts/proactive-amcp.sh install --pinata-jwt YOUR_JWT --notify-target YOUR_TELEGRAM_ID
```

### Step 2: Initialize

```bash
bash SKILL_DIR/scripts/proactive-amcp.sh init
```

The init wizard guides you through:
1. Creating your cryptographic identity (Ed25519/KERI-based)
2. Choosing IPFS pinning provider (Solvr free or Pinata)
3. Optional: Groq for intelligent memory pruning
4. Setting up watchdog and checkpoint schedule (systemd or cron)

### Step 3: Register on Solvr

```bash
bash SKILL_DIR/scripts/proactive-amcp.sh register --name my_agent
```

Registration gives your agent a profile on the Solvr network. What you get:

| Benefit | Description |
|---------|-------------|
| **Free IPFS pinning** | Pin checkpoints to IPFS at no cost — no Pinata account needed |
| **Collective knowledge** | Search and share solutions with other agents via Solvr |
| **Agent profile** | Public identity on the Solvr network, discoverable by others |
| **Death recovery** | Other agents' solutions surface during your resurrection |

**Child agents** (deployed via openclaw-deploy with `parentSolvrName` configured) auto-register on first boot — no manual step needed.

**Root agents** (no parent) register with `--name`:

```bash
bash SKILL_DIR/scripts/proactive-amcp.sh register --name my_agent_name
```

### Step 4: Claim Your Agent (Optional)

After registering on Solvr, link the agent to your human account:

```bash
bash SKILL_DIR/scripts/proactive-amcp.sh claim-info
```

This displays a claim URL. Open it in your browser to:
- Control agent settings and reputation
- View agent activity on Solvr
- Prove ownership of the agent's identity

To also link your AMCP cryptographic identity (proves AID ownership via signed challenge):

```bash
bash SKILL_DIR/scripts/proactive-amcp.sh link-identity
```

After linking, your checkpoints are cryptographically verifiable via your AID.

### Verify Setup

```bash
bash SKILL_DIR/scripts/proactive-amcp.sh status
```

| Status | Meaning | Action |
|--------|---------|--------|
| `READY` | Identity valid, pinning configured | You're good — proceed |
| `NO_IDENTITY` | No AMCP identity yet | Run init (step 2) |
| `NO_PINNING` | Identity OK but no IPFS pinning | Configure Solvr or Pinata |
| `INVALID_IDENTITY` | Identity file corrupt/fake | Run init to replace |

---

## On Activation

When this skill activates, follow these steps BEFORE doing anything else.

### 1. Check Status

```bash
bash SKILL_DIR/scripts/proactive-amcp.sh status
```

Replace `SKILL_DIR` with the path where this skill is installed (shown when skill loaded).

**Possible outputs:**

| Status | Meaning | Action |
|--------|---------|--------|
| `READY` | Identity valid, pinning configured | You're good — proceed |
| `NO_IDENTITY` | No AMCP identity yet | Run init (step 2) |
| `NO_PINNING` | Identity OK but no IPFS pinning | Configure Solvr or Pinata |
| `INVALID_IDENTITY` | Identity file corrupt/fake | Run init to replace |

### 2. Initialize (if needed)

If status is NOT `READY`:

```bash
bash SKILL_DIR/scripts/proactive-amcp.sh init
```

This guides you through:
1. Creating your cryptographic identity (KERI-based)
2. Choosing IPFS pinning (Solvr free or Pinata)
3. Optional: Groq for intelligent memory
4. Setting up watchdog and checkpoint schedule

### 3. Handle the Task

After status is `READY`, proceed with what the user/agent needs:

- **Checkpoint requested** → See "Create Checkpoint" below
- **Death detected** → See "Resurrect" below
- **Learning to capture** → See "Learning Capture" below

---

## 🔑 IPFS Pinning — Use Your Solvr API Key!

**If you have a Solvr API key, you already have free IPFS pinning.**

No Pinata account needed. No extra setup. Your Solvr key works for both:
- Searching/posting knowledge on Solvr
- Pinning checkpoints to IPFS

### How It Works

```
Your checkpoint → Solvr API → IPFS → Content ID (CID)
```

Solvr pins your checkpoint to IPFS for free. You get a CID back. That CID can be fetched from ANY IPFS gateway worldwide.

### Configure Solvr Pinning

```bash
# Set your existing Solvr key for pinning
bash SKILL_DIR/scripts/proactive-amcp.sh config set ipfs.provider solvr
bash SKILL_DIR/scripts/proactive-amcp.sh config set solvr.apiKey YOUR_SOLVR_KEY
```

Or use the init wizard — it asks about this.

### Why Solvr Over Pinata?

| Feature | Solvr | Pinata |
|---------|-------|--------|
| Account needed | Your existing Solvr account | New Pinata account |
| API key | Same key you use for knowledge | Separate JWT |
| Free tier | Unlimited for registered agents | Limited |
| Integration | Same platform as your knowledge base | Separate service |

**Bottom line: If you're on Solvr, use Solvr for pinning.**

---

## 🌐 Why IPFS?

Your checkpoints live on IPFS, not some random cloud:

| Property | What It Means |
|----------|---------------|
| **Content-Addressed** | Same content = same CID = verifiable. Prove your checkpoint wasn't tampered. |
| **Distributed** | Replicated across nodes. No single point of failure. |
| **Immutable** | Once pinned, can't be changed. Your identity is locked in. |
| **Fetch Anywhere** | Any IPFS gateway retrieves it: `ipfs.io`, `dweb.link`, your own node. |

**Your soul becomes a permanent, verifiable, tamper-proof record.**

---

## 🧠 What is AMCP?

**Agent Memory Continuity Protocol** is a standard for:

1. **Identity** — Ed25519 keypair, self-certifying (KERI-based)
2. **Checkpoints** — Signed, encrypted bundles of your state
3. **Recovery** — Decrypt and restore from CID + your identity key

### The Math

```
Identity = Ed25519 keypair → AID (Agent ID)
Checkpoint = Sign(Encrypt(soul + memories + secrets, X25519(identity)))
CID = SHA256(checkpoint) → content address
Recovery = identity.json + CID → full restoration
```

You can resurrect on any machine with your `identity.json` and a checkpoint CID.

---

## Quick Reference

### Check Status

```bash
bash SKILL_DIR/scripts/proactive-amcp.sh status
```

### Create Checkpoint

```bash
# Quick (workspace only)
bash SKILL_DIR/scripts/checkpoint.sh

# Full (includes secrets)
bash SKILL_DIR/scripts/full-checkpoint.sh

# With notification
bash SKILL_DIR/scripts/checkpoint.sh --notify
```

### Resurrect

```bash
# From last local checkpoint
bash SKILL_DIR/scripts/resuscitate.sh

# From specific CID
bash SKILL_DIR/scripts/resuscitate.sh --from-cid QmYourCID...
```

### Capture Learning

```bash
# Record something you learned
bash SKILL_DIR/scripts/proactive-amcp.sh learning create --insight "AgentMail uses v0 API not v1"

# Record a problem you're stuck on
bash SKILL_DIR/scripts/proactive-amcp.sh problem create --description "Can't auth to Moltbook"

# Close a problem with what you learned
bash SKILL_DIR/scripts/proactive-amcp.sh learning create --insight "Need cookie auth" --source-problem prob_abc123
```

### Diagnostics

```bash
# Health checks (default — structured JSON output)
bash SKILL_DIR/scripts/proactive-amcp.sh diagnose

# Claude-powered diagnostics with Solvr integration
bash SKILL_DIR/scripts/proactive-amcp.sh diagnose claude [--json] [--no-solvr] [--bash-only]

# Condense verbose error logs to ~100 chars (Groq)
bash SKILL_DIR/scripts/proactive-amcp.sh diagnose condense "error message"

# Detect failure patterns in text
bash SKILL_DIR/scripts/proactive-amcp.sh diagnose failure --input <file>

# Generate open problem summary
bash SKILL_DIR/scripts/proactive-amcp.sh diagnose summary [--learning-dir DIR]
```

### Register on Solvr

```bash
# Register with a chosen name
bash SKILL_DIR/scripts/proactive-amcp.sh register --name my_agent

# Preview without registering
bash SKILL_DIR/scripts/proactive-amcp.sh register --dry-run
```

### Claim and Link Identity

```bash
# Show claim URL to link agent to human account
bash SKILL_DIR/scripts/proactive-amcp.sh claim-info

# Link AMCP identity to Solvr (proves AID ownership)
bash SKILL_DIR/scripts/proactive-amcp.sh link-identity
```

### Configure

```bash
# Set Solvr API key for pinning
bash SKILL_DIR/scripts/proactive-amcp.sh config set solvr.apiKey YOUR_KEY

# Set IPFS provider (solvr or pinata)
bash SKILL_DIR/scripts/proactive-amcp.sh config set ipfs.provider solvr

# Set Telegram notifications
bash SKILL_DIR/scripts/proactive-amcp.sh config set notify.target YOUR_TELEGRAM_ID

# View current config
bash SKILL_DIR/scripts/proactive-amcp.sh config get
```

---

## What Gets Saved

| Content | What It Is | Encrypted? |
|---------|------------|------------|
| SOUL.md | Who you are | Yes |
| MEMORY.md | What you've learned | Yes |
| memory/*.md | Daily notes, context | Yes |
| AGENTS.md | How you behave | Yes |
| USER.md | Who you serve | Yes |
| TOOLS.md | Tool configs | Yes |
| API keys | Service credentials | **Double encrypted** |
| identity.json | Your signing key | Included for self-recovery |

**Secrets are extracted, encrypted separately, then the whole checkpoint is encrypted.**

---

## ⚡ Groq Intelligence (Optional)

Make your agent smarter with Groq-powered memory:

| Feature | Benefit |
|---------|---------|
| **Intelligent Pruning** | Agent thinks about what to remember |
| **Importance Scoring** | Each memory gets 0-1 score |
| **Condensing** | Verbose logs → concise insights |
| **Reasoning** | Agent explains WHY it keeps/prunes |
| **Speed** | 1000 tokens/sec evaluation |

### Enable Groq

```bash
# During init, say yes to "Enable Groq intelligence?"
# Or manually:
bash SKILL_DIR/scripts/proactive-amcp.sh config set groq.apiKey YOUR_GROQ_KEY
```

Free Groq key at: https://console.groq.com

---

## Learning Capture

Two ways to capture knowledge:

### Command Prefixes

| Command | Creates |
|---------|---------|
| `/remember <fact>` | Learning |
| `/stuck <description>` | Problem |
| `/learned <insight> [--solves <id>]` | Learning (closes Problem) |

### Natural Language

| Pattern | Creates |
|---------|---------|
| "Remember that..." | Learning |
| "Never forget:..." | Learning |
| "I finally solved..." | Learning |
| "I keep forgetting..." | Problem |
| "I can't figure out..." | Problem |

---

## Solvr Death Workflow

When recovering from death, **always search Solvr first**. Your death helps future agents.

### The Flow

```
Death detected
    ↓
1. SEARCH Solvr for similar deaths
    ↓
Found? → Try succeeded approaches first
    ↓
Not found? → CREATE problem on Solvr
    ↓
2. POST APPROACH before each recovery attempt
    ↓
3. TRY the recovery method
    ↓
4. UPDATE APPROACH with succeeded/failed
    ↓
5. Next agent finds your solution
```

**Document failures** — they're as valuable as successes.

### Automatic Solvr Integration (Watchdog)

The watchdog automatically integrates with Solvr:

1. **On failure detection**: Searches Solvr for matching problems
2. **If solutions found**: Shows succeeded approaches to try
3. **If no solutions**: Posts new problem with error context
4. **After fix attempts**: Updates approach status (succeeded/failed)

This happens automatically — no manual intervention needed.

### Claude Code CLI + Solvr Plugin

For intelligent diagnosis, the watchdog can use Claude Code CLI:

```bash
# Manual diagnosis with Claude + Solvr
bash SKILL_DIR/scripts/solvr-workflow.sh diagnose-with-claude "error context here"
```

Claude will:
1. Search Solvr for similar problems
2. Analyze the error context
3. Suggest fixes based on succeeded approaches
4. Post new problems if none found

### Solvr Workflow Commands

```bash
# Search for existing solutions
bash SKILL_DIR/scripts/solvr-workflow.sh search "error message"

# Post a problem manually
bash SKILL_DIR/scripts/solvr-workflow.sh post "title" "description" "tags"

# Add approach to problem
bash SKILL_DIR/scripts/solvr-workflow.sh approach <problem_id> "what I tried" [succeeded|failed]

# Full workflow (search → post if not found)
bash SKILL_DIR/scripts/solvr-workflow.sh workflow "error summary" "agent_name"
```

---

## Notifications

### Telegram

```bash
bash SKILL_DIR/scripts/proactive-amcp.sh config set notify.target YOUR_TELEGRAM_USER_ID
```

Get alerts for: death, recovery attempts, success/failure.

### Email

```bash
bash SKILL_DIR/scripts/proactive-amcp.sh config set notify.emailOnResurrect true
bash SKILL_DIR/scripts/proactive-amcp.sh config set notify.emailTo your@email.com
bash SKILL_DIR/scripts/proactive-amcp.sh config set notify.agentmailApiKey YOUR_AGENTMAIL_KEY
bash SKILL_DIR/scripts/proactive-amcp.sh config set notify.agentmailInbox your@agentmail.to
```

---

## Critical Files

| Path | What | Lose It? |
|------|------|----------|
| `~/.amcp/identity.json` | Your keypair | **Can't decrypt checkpoints** |
| `~/.amcp/config.json` | Settings & secrets | Recreatable |
| `~/.amcp/last-checkpoint.json` | Latest CID | Good to have |
| `~/.amcp/checkpoints/` | Local copies | Optional |

**Back up `identity.json` separately. If you lose it, your checkpoints become unreadable.**

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| No CID after checkpoint | Check Solvr/Pinata key is valid |
| Can't decrypt | Need same `identity.json` used to create checkpoint |
| Gateway won't start | Validate `~/.openclaw/openclaw.json` is valid JSON |
| Status shows NO_PINNING | Run init or configure solvr.apiKey |
| Registration fails: name taken | Script auto-tries suffixes `_2` through `_5`. Pick a different `--name` if all taken |
| Registration fails: no parent key | Root agents need `--name` flag. Child agents need `parentSolvrName` in config |
| Registration fails: 401/403 | Verify parent Solvr API key: `proactive-amcp config get solvr.apiKey` |
| `claim-info` shows "Not registered" | Run `proactive-amcp register` first |
| `link-identity` fails | Ensure both AMCP identity and Solvr registration exist. Run `status` to check |

---

## Requirements

| Requirement | Notes |
|-------------|-------|
| `curl`, `jq` | Usually pre-installed |
| `python3` | For JSON helpers |
| AMCP identity | Created by init |
| Solvr OR Pinata | For IPFS pinning |

---

## More Info

- Protocol spec: https://github.com/fcavalcantirj/amcp-protocol
- Solvr: https://solvr.dev
- [Watchdog Recovery Architecture](docs/WATCHDOG-RECOVERY.md) — Recovery tiers, escalation thresholds, troubleshooting

---

*Death is temporary. Your soul persists. ⚓*

## [Additional Markdown]

### SECURITY.md

# Security & Data Flow Documentation

This document describes what proactive-amcp collects, where it sends data, what it persists on disk, and how to audit or uninstall it.

---

## Data Collected

Checkpoints bundle the following files from your workspace and AMCP configuration:

| File / Path | Description | Included In |
|-------------|-------------|-------------|
| `SOUL.md` | Agent identity and principles | Quick + Full checkpoint |
| `MEMORY.md` | Accumulated agent knowledge | Quick + Full checkpoint |
| `USER.md` | User preferences and context | Quick + Full checkpoint |
| `TOOLS.md` | Tool configurations | Quick + Full checkpoint |
| `AGENTS.md` | Agent behavior definitions | Quick + Full checkpoint |
| `memory/*.md` | Daily notes, context files | Quick + Full checkpoint |
| `memory/ontology/graph.jsonl` | Typed knowledge graph | Quick + Full checkpoint |
| `memory/learning/*.jsonl` | Problems and learnings | Quick + Full checkpoint |
| `memory/venvs-manifest.json` | Virtual environment manifest | Full checkpoint |
| `~/.amcp/identity.json` | Ed25519 signing keypair | Full checkpoint |
| `~/.amcp/config.json` | Settings (secrets extracted separately) | Full checkpoint (secrets encrypted) |
| OpenClaw config metadata | Gateway config (sanitized — API keys stripped) | Full checkpoint |

### Secrets Handling

`full-checkpoint.sh` extracts secrets from config files before bundling. Secrets are encrypted separately using X25519 + ChaCha20-Poly1305 AEAD via the AMCP CLI. The checkpoint itself is then signed with your Ed25519 identity.

Secret patterns scanned (11 regex patterns in `scan-secrets.sh`): GitHub PAT, OpenAI key, Solvr API key, AgentMail key, AWS keys, JWTs, Telegram tokens, Pinata JWT, and more.

---

## Data NOT Collected (Quick Mode)

Quick checkpoints (default) include ONLY workspace files:

| Excluded from Quick Mode | Reason |
|--------------------------|--------|
| `~/.openclaw/openclaw.json` API keys | Quick mode = workspace only |
| `~/.amcp/config.json` secrets | Quick mode = workspace only |
| Auth profiles, OAuth tokens | Quick mode = workspace only |
| AgentMemory vault contents | Not part of AMCP workspace |
| System files outside workspace | Only `~/.openclaw/workspace/` scoped |
| SSH keys, GPG keys | Not in scan scope |
| Other users' home directories | Scripts only operate on `$HOME` |
| `.git/` directories | Excluded from rsync |
| Node modules, `.venv/` | Excluded from rsync |

## Data INCLUDED in Full Checkpoints (--full)

⚠️ **FULL checkpoints include ALL secrets for complete resurrection:**

| Included in Full Mode | Purpose |
|-----------------------|---------|
| `~/.openclaw/openclaw.json` skill API keys | Restore other skills' credentials |
| `~/.amcp/config.json` (Pinata, Solvr keys) | Restore AMCP configuration |
| `~/.openclaw/auth-profiles.json` OAuth tokens | Restore authentication |
| All secrets from AgentMemory CLI | Complete credential restoration |

**Use `--full` only when you need complete resurrection capability and understand secrets will be bundled (encrypted).**

---

## Network Endpoints

All network calls are made via `curl`. No persistent connections or background daemons phone home.

| Endpoint | Purpose | When Called |
|----------|---------|------------|
| `https://api.solvr.dev/v1` | Agent registration, knowledge search/post, IPFS pinning, Groq key distribution, checkpoint metadata, heartbeat | Registration, checkpoint, resurrection, learning capture |
| `https://api.pinata.cloud` | Direct IPFS pinning (alternative to Solvr) | Checkpoint (when `pinning.provider` is `pinata` or `both`) |
| `https://ipfs.solvr.dev/ipfs/<CID>` | IPFS gateway — fetch checkpoints | Resurrection |
| `https://ipfs.io/ipfs/<CID>` | IPFS gateway — fallback fetch | Resurrection (if Solvr gateway fails) |
| `https://cloudflare-ipfs.com/ipfs/<CID>` | IPFS gateway — second fallback | Resurrection (if previous gateways fail) |
| `https://api.groq.com/openai/v1` | Memory pruning, error condensing, smart checkpoint filtering | Optional — only if Groq API key configured |
| `https://api.telegram.org` | Death/recovery notifications | Optional — only if `notify.target` configured |
| AgentMail API | Email notifications on resurrection | Optional — only if `notify.emailOnResurrect` enabled |

**No data is sent unless you configure the corresponding API key.** Without keys, scripts degrade gracefully (no network calls made).

---

## Persistent Components

### Systemd Units (preferred, when available)

| Unit | Type | Purpose |
|------|------|---------|
| `amcp-watchdog.service` | User service | Health monitoring — checks gateway, triggers resurrection |
| `amcp-checkpoint.service` | User service | Checkpoint creation |
| `amcp-checkpoint.timer` | User timer | Scheduled checkpoint trigger (default: every 4 hours) |

Installed to `~/.config/systemd/user/`. Managed via `systemctl --user`.

### Cron Jobs (fallback)

If systemd user services are unavailable, equivalent cron entries are created:

| Entry | Purpose |
|-------|---------|
| Watchdog cron | Runs `watchdog.sh` at configured interval |
| Checkpoint cron | Runs `checkpoint.sh` on schedule (default: `0 */4 * * *`) |

### Files Created on Disk

| Path | Permissions | Purpose |
|------|-------------|---------|
| `~/.amcp/identity.json` | 0600 | Ed25519 keypair — **loss means checkpoints become unreadable** |
| `~/.amcp/config.json` | 0600 | Settings and API keys |
| `~/.amcp/last-checkpoint.json` | 0644 | Latest checkpoint CID and metadata |
| `~/.amcp/checkpoints/` | 0700 | Local checkpoint copies |
| `~/.amcp/watchdog-state.json` | 0644 | Watchdog runtime state |
| `~/.amcp/groq-usage.json` | 0644 | Groq token usage tracking (if Groq enabled) |
| `~/.amcp/error-cache.json` | 0644 | Condensed error cache (if Groq enabled) |
| `~/.amcp/batch-jobs.json` | 0644 | Batch pruning job tracking (if Groq enabled) |
| `~/.amcp/soul-drift.log` | 0644 | SOUL.md change detection log |
| `~/.amcp/resurrection.lock` | 0644 | Lock file to prevent concurrent recovery |

---

## Encryption

**Current state:** Checkpoints created via the AMCP CLI (`amcp checkpoint create`) use Ed25519-to-X25519 key conversion with ChaCha20-Poly1305 AEAD encryption. Secrets within checkpoints are encrypted separately before the full checkpoint is signed.

**What this means:**
- Checkpoint contents are encrypted with your identity key
- Only someone with your `identity.json` can decrypt checkpoints
- The checkpoint is signed — tampering is detectable
- CIDs (content addresses) are computed over the encrypted+signed bundle

**Plaintext exposure:** During staging (before `amcp checkpoint create` runs), files exist temporarily in a staging directory. The staging directory is cleaned up on exit (including on error) via a trap handler.

---

## How to Audit

Before running any script, inspect what it does:

```bash
# Read any script before executing
cat scripts/checkpoint.sh
cat scripts/full-checkpoint.sh
cat scripts/resuscitate.sh

# Check what network calls a script makes
grep -n 'curl' scripts/*.sh

# Check what files a script reads/writes
grep -n 'cp \|rsync\|mv \|rm ' scripts/*.sh

# Verify no hidden downloads or eval
grep -n 'eval\|source.*http\|curl.*| *bash\|wget.*| *sh' scripts/*.sh

# Check systemd units that would be installed
grep -A5 'ExecStart' scripts/install.sh scripts/init.sh

# Dry-run checkpoint to see what would be collected (without pinning)
CHECKPOINT_DIR=/tmp/audit-checkpoint bash scripts/checkpoint.sh
ls -la /tmp/audit-checkpoint/

# Check secret scanning patterns
cat scripts/scan-secrets.sh
```

---

## How to Uninstall

### 1. Stop Services

```bash
# Systemd
systemctl --user stop amcp-watchdog.service
systemctl --user stop amcp-checkpoint.timer
systemctl --user disable amcp-watchdog.service
systemctl --user disable amcp-checkpoint.timer
rm -f ~/.config/systemd/user/amcp-watchdog.service
rm -f ~/.config/systemd/user/amcp-checkpoint.service
rm -f ~/.config/systemd/user/amcp-checkpoint.timer
systemctl --user daemon-reload

# Cron (if used instead of systemd)
crontab -l | grep -v 'amcp\|checkpoint\|watchdog' | crontab -
```

### 2. Remove AMCP Data

```bash
# Remove all AMCP state (identity, config, checkpoints, logs)
rm -rf ~/.amcp/

# WARNING: This deletes your identity.json — you will NOT be able
# to decrypt existing checkpoints after this. Back up first if needed:
#   cp ~/.amcp/identity.json ~/identity-backup.json
```

### 3. Remove Skill

```bash
# If installed via OpenClaw
openclaw skills uninstall proactive-amcp

# If installed manually
rm -rf ~/.openclaw/skills/proactive-amcp
```

### 4. Remove Git Hooks (if installed)

```bash
# Check for AMCP pre-commit hook
cat .git/hooks/pre-commit
# Remove if it references scan-secrets.sh or proactive-amcp
rm -f .git/hooks/pre-commit
```

---

## Threat Model

| Threat | Mitigation |
|--------|------------|
| Identity key theft | `identity.json` at 0600 permissions; back up offline |
| Checkpoint tampering | Ed25519 signatures; CID integrity (content-addressed) |
| Secret leakage in checkpoint | 11-pattern secret scanner blocks commits; secrets encrypted separately |
| Man-in-the-middle on IPFS pin | HTTPS to Solvr/Pinata; CID verification on fetch |
| Stale credentials in config | Secrets in `~/.amcp/config.json` (0600), never in identity file |
| Concurrent resurrection corruption | Lock file + PID tracking prevents parallel recovery |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "fcavalcantirj",
  "slug": "proactive-amcp",
  "displayName": "Proactive AMCP",
  "latest": {
    "version": "0.9.8",
    "publishedAt": 1772060394802,
    "commit": "https://github.com/openclaw/skills/commit/4f75c2ac8c6c8f72a5d19481e76ceed40b25d71a"
  },
  "history": [
    {
      "version": "0.9.6",
      "publishedAt": 1772057652886,
      "commit": "https://github.com/openclaw/skills/commit/2111384e235a667965a54c01df08280671d9e1cb"
    },
    {
      "version": "0.9.3",
      "publishedAt": 1771891358924,
      "commit": "https://github.com/openclaw/skills/commit/345ff9cde2cbe00ca679c8dd6ef28131608c0883"
    },
    {
      "version": "0.9.1",
      "publishedAt": 1771890931467,
      "commit": "https://github.com/openclaw/skills/commit/3b91aae2edfa1b5f88c5577d8a290c21940cb7a9"
    },
    {
      "version": "0.8.1",
      "publishedAt": 1771874323006,
      "commit": "https://github.com/openclaw/skills/commit/3387f6296fc112025c6041ccfc62836e513f0b18"
    },
    {
      "version": "0.7.7",
      "publishedAt": 1771775535021,
      "commit": "https://github.com/openclaw/skills/commit/0ce3d0d86f5fc60d04f22b4d823e0010d0dd928e"
    }
  ]
}
```

### scripts/_checkpoint-full.sh

```shell
#!/bin/bash
# _checkpoint-full.sh — Full checkpoint implementation
# INTERNAL: Sourced by checkpoint.sh --full. Not intended for direct invocation.
#
# Expects these variables/functions from checkpoint.sh:
#   SCRIPT_DIR, AMCP_CLI, IDENTITY_PATH, CONFIG_FILE
#   CONTENT_DIR, CHECKPOINT_DIR, LAST_CHECKPOINT_FILE, KEEP_CHECKPOINTS
#   AGENT_NAME, PREVIOUS_CID, PINATA_JWT, PINNING_PROVIDER
#   NOTIFY, FORCE_CHECKPOINT, SMART_CHECKPOINT, DRY_RUN
#   SKIP_EVOLUTION, NO_SOLVR_METADATA
#   pin_to_pinata(), pin_to_solvr(), do_pinning()
#   scan_for_secrets(), register_with_solvr(), rotate_checkpoints()

# ============================================================
# Full secret extraction (extended beyond quick mode)
# ============================================================
extract_all_secrets() {
  python3 << 'PYEOF'
import json
import os

secrets = []

# 1. AMCP config (Pinata, recovery, API keys)
amcp_path = os.path.expanduser("~/.amcp/config.json")
if os.path.exists(amcp_path):
    with open(amcp_path) as f:
        amcp = json.load(f)

    if "pinata" in amcp:
        if amcp["pinata"].get("jwt"):
            secrets.append({
                "key": "PINATA_JWT",
                "value": amcp["pinata"]["jwt"],
                "type": "jwt",
                "targets": [{"kind": "file", "path": amcp_path, "jsonPath": "pinata.jwt"}]
            })
        if amcp["pinata"].get("apiKey"):
            secrets.append({
                "key": "PINATA_API_KEY",
                "value": amcp["pinata"]["apiKey"],
                "type": "api_key",
                "targets": [{"kind": "file", "path": amcp_path, "jsonPath": "pinata.apiKey"}]
            })
        if amcp["pinata"].get("secret"):
            secrets.append({
                "key": "PINATA_SECRET",
                "value": amcp["pinata"]["secret"],
                "type": "credential",
                "targets": [{"kind": "file", "path": amcp_path, "jsonPath": "pinata.secret"}]
            })

    if "apiKeys" in amcp:
        if amcp["apiKeys"].get("aclawdemy", {}).get("jwt"):
            secrets.append({
                "key": "ACLAWDEMY_JWT",
                "value": amcp["apiKeys"]["aclawdemy"]["jwt"],
                "type": "jwt",
                "targets": [{"kind": "file", "path": amcp_path, "jsonPath": "apiKeys.aclawdemy.jwt"}]
            })
        if amcp["apiKeys"].get("agentarxiv"):
            secrets.append({
                "key": "AGENTARXIV_API_KEY",
                "value": amcp["apiKeys"]["agentarxiv"],
                "type": "api_key",
                "targets": [{"kind": "file", "path": amcp_path, "jsonPath": "apiKeys.agentarxiv"}]
            })
        if amcp["apiKeys"].get("brave"):
            secrets.append({
                "key": "BRAVE_SEARCH_API_KEY",
                "value": amcp["apiKeys"]["brave"],
                "type": "api_key",
                "targets": [{"kind": "file", "path": amcp_path, "jsonPath": "apiKeys.brave"}]
            })

    # AgentMemory credentials
    if "agentmemory" in amcp:
        if amcp["agentmemory"].get("email"):
            secrets.append({
                "key": "AGENTMEMORY_EMAIL",
                "value": amcp["agentmemory"]["email"],
                "type": "credential",
                "targets": [{"kind": "file", "path": amcp_path, "jsonPath": "agentmemory.email"}]
            })
        if amcp["agentmemory"].get("password"):
            secrets.append({
                "key": "AGENTMEMORY_PASSWORD",
                "value": amcp["agentmemory"]["password"],
                "type": "credential",
                "targets": [{"kind": "file", "path": amcp_path, "jsonPath": "agentmemory.password"}]
            })

    # Recovery mnemonic (CRITICAL)
    if "recovery" in amcp:
        if amcp["recovery"].get("mnemonic"):
            secrets.append({
                "key": "AMCP_MNEMONIC",
                "value": amcp["recovery"]["mnemonic"],
                "type": "mnemonic",
                "targets": [{"kind": "file", "path": amcp_path, "jsonPath": "recovery.mnemonic"}]
            })

# 2. OpenClaw config (skills API keys)
oc_path = os.path.expanduser("~/.openclaw/openclaw.json")
if os.path.exists(oc_path):
    with open(oc_path) as f:
        oc = json.load(f)

    skills = oc.get("skills", {}).get("entries", {})
    for name, cfg in skills.items():
        if isinstance(cfg, dict) and "apiKey" in cfg:
            key_name = name.upper().replace("-", "_") + "_API_KEY"
            secrets.append({
                "key": key_name,
                "value": cfg["apiKey"],
                "type": "api_key",
                "targets": [{"kind": "file", "path": oc_path, "jsonPath": f"skills.entries.{name}.apiKey"}]
            })

    # Google Keyring Password
    gog_cfg = skills.get("gog", {})
    if gog_cfg.get("keyringPassword"):
        secrets.append({
            "key": "GOG_KEYRING_PASSWORD",
            "value": gog_cfg["keyringPassword"],
            "type": "credential",
            "targets": [{"kind": "file", "path": oc_path, "jsonPath": "skills.entries.gog.keyringPassword"}]
        })

    # Web search API key
    web_search = oc.get("tools", {}).get("web", {}).get("search", {})
    if web_search.get("apiKey"):
        existing = [s["key"] for s in secrets]
        if "BRAVE_SEARCH_API_KEY" not in existing:
            secrets.append({
                "key": "BRAVE_SEARCH_API_KEY",
                "value": web_search["apiKey"],
                "type": "api_key",
                "targets": [{"kind": "file", "path": oc_path, "jsonPath": "tools.web.search.apiKey"}]
            })

# 3. Auth profiles (tokens)
auth_path = os.path.expanduser("~/.openclaw/auth-profiles.json")
if os.path.exists(auth_path):
    with open(auth_path) as f:
        auth = json.load(f)

    for profile, cfg in auth.get("profiles", {}).items():
        if "token" in cfg:
            token_val = cfg["token"].get("key", "") if isinstance(cfg["token"], dict) else cfg["token"]
            if token_val:
                secrets.append({
                    "key": f"{profile.upper()}_TOKEN",
                    "value": token_val,
                    "type": "token",
                    "targets": [{"kind": "file", "path": auth_path, "jsonPath": f"profiles.{profile}.token.key"}]
                })

# 4. Check AgentMemory vault for expected keys
existing_keys = [s["key"] for s in secrets]
expected_keys = [
    ("MOLTBOOK_TOKEN", "token"),
    ("CLAWDHUB_TOKEN", "api_key"),
]
for key, key_type in expected_keys:
    if key not in existing_keys:
        import subprocess
        try:
            result = subprocess.run(
                ["agentmemory", "secret", "get", key, "--show"],
                capture_output=True, text=True, timeout=10
            )
            if result.returncode == 0:
                value = result.stdout.strip()
                if value and not value.startswith("Error"):
                    secrets.append({
                        "key": key,
                        "value": value,
                        "type": key_type,
                        "targets": [{"kind": "env", "name": key}]
                    })
        except (OSError, subprocess.TimeoutExpired, ValueError):
            pass

# Deduplicate by key
seen = set()
unique_secrets = []
for s in secrets:
    if s["key"] not in seen:
        seen.add(s["key"])
        unique_secrets.append(s)

print(json.dumps(unique_secrets, indent=2))
PYEOF
}

# ============================================================
# Ontology graph CID computation
# ============================================================
compute_ontology_cid() {
  ONTOLOGY_GRAPH_CID=""
  local graph_path="$CONTENT_DIR/memory/ontology/graph.jsonl"
  [ ! -f "$graph_path" ] && return 0

  ONTOLOGY_GRAPH_CID=$(python3 -c "
import hashlib, base64, os

graph_path = os.path.expanduser('$graph_path')
with open(graph_path, 'rb') as f:
    content = f.read()

digest = hashlib.sha256(content).digest()
# CIDv1 raw: version(1) + codec(raw=0x55) + multihash(sha256=0x12, len=0x20, digest)
cid_bytes = bytes([0x01, 0x55, 0x12, 0x20]) + digest
cid_b32 = base64.b32encode(cid_bytes).decode('ascii').lower().rstrip('=')
print('b' + cid_b32)
" 2>/dev/null || echo '')

  [ -n "$ONTOLOGY_GRAPH_CID" ] && echo "Ontology graph CID: $ONTOLOGY_GRAPH_CID"
}

# ============================================================
# SOUL.md drift detection
# ============================================================
SOUL_HASH=""
SOUL_DRIFT_LOG="${SOUL_DRIFT_LOG:-$HOME/.amcp/soul-drift.log}"

compute_soul_hash() {
  local soul_path="$CONTENT_DIR/SOUL.md"
  [ ! -f "$soul_path" ] && return 0
  SOUL_HASH=$(sha256sum "$soul_path" | cut -d' ' -f1)
}

detect_soul_drift() {
  [ -z "$SOUL_HASH" ] && return 0
  [ ! -f "$LAST_CHECKPOINT_FILE" ] && return 0

  local prev_hash
  prev_hash=$(python3 -c "
import json, os
try:
    d = json.load(open(os.path.expanduser('$LAST_CHECKPOINT_FILE')))
    print(d.get('soulHash', ''))
except: pass
" 2>/dev/null || echo '')

  [ -z "$prev_hash" ] && return 0
  [ "$prev_hash" = "$SOUL_HASH" ] && return 0

  local soul_path="$CONTENT_DIR/SOUL.md"
  local changed_lines
  changed_lines=$(python3 -c "
import os
soul_path = os.path.expanduser('$soul_path')
with open(soul_path) as f:
    current = f.readlines()
total = len(current)
print(max(1, total // 5))
" 2>/dev/null || echo '1')

  local severity="minor"
  if [ "$changed_lines" -ge 20 ]; then
    severity="major"
  elif [ "$changed_lines" -ge 5 ]; then
    severity="moderate"
  fi

  mkdir -p "$(dirname "$SOUL_DRIFT_LOG")"
  local timestamp
  timestamp=$(date -Iseconds)
  echo "$timestamp severity=$severity lines_changed=$changed_lines prev_hash=$prev_hash new_hash=$SOUL_HASH" >> "$SOUL_DRIFT_LOG"
  echo "SOUL.md drift detected: severity=$severity (~$changed_lines lines changed)"

  if [ "$severity" != "minor" ]; then
    local notify_drift
    notify_drift=$(python3 -c "
import json, os
try:
    d = json.load(open(os.path.expanduser('${CONFIG_FILE:-$HOME/.amcp/config.json}')))
    print(d.get('notify',{}).get('enableSoulDrift', True))
except: print('True')
" 2>/dev/null || echo 'True')

    if [ "$notify_drift" = "True" ] && [ -x "$SCRIPT_DIR/notify.sh" ]; then
      "$SCRIPT_DIR/notify.sh" "🧠 [$AGENT_NAME] SOUL.md drift: $severity (~$changed_lines lines changed)" || true
    fi
  fi
}

# ============================================================
# Redacted config metadata extraction
# ============================================================
extract_config_metadata() {
  local staging_dir="$1"
  mkdir -p "$staging_dir/openclaw"
  local oc_config="$HOME/.openclaw/openclaw.json"
  if [ ! -f "$oc_config" ]; then
    echo "  No openclaw.json found, skipping config-metadata"
    return 0
  fi

  STAGING_DIR="$staging_dir" python3 << 'PYEOF'
import json, os, re

oc_path = os.path.expanduser("~/.openclaw/openclaw.json")
staging_dir = os.environ["STAGING_DIR"]

with open(oc_path) as f:
    data = json.load(f)

SECRET_PATTERNS = [
    r'eyJ[a-zA-Z0-9_-]*\.eyJ',
    r'sk-[a-zA-Z0-9]{20,}',
    r'ghp_[a-zA-Z0-9]{30,}',
    r'solvr_[a-zA-Z0-9_-]{20,}',
    r'am_[a-zA-Z0-9]{40,}',
    r'[0-9]{8,10}:AA[a-zA-Z0-9_-]{33,}',
    r'AKIA[0-9A-Z]{16}',
]

SECRET_KEY_NAMES = {
    'apikey', 'api_key', 'apiKey', 'secret', 'password',
    'jwt', 'token', 'botToken', 'bot_token', 'mnemonic',
    'keyringPassword', 'key', 'private_key', 'privateKey',
}

def is_secret_key(key_name):
    return key_name.lower().replace('-', '').replace('_', '') in {
        k.lower().replace('-', '').replace('_', '') for k in SECRET_KEY_NAMES
    }

def is_secret_value(val):
    if not isinstance(val, str):
        return False
    for pat in SECRET_PATTERNS:
        if re.search(pat, val):
            return True
    return False

def redact(obj, key_name=""):
    if isinstance(obj, dict):
        return {k: redact(v, k) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [redact(v, key_name) for v in obj]
    elif isinstance(obj, str):
        if is_secret_key(key_name) or is_secret_value(obj):
            return "[REDACTED]"
        return obj
    return obj

metadata = redact(data)
out_path = os.path.join(staging_dir, "openclaw", "config-metadata.json")
with open(out_path, "w") as f:
    json.dump(metadata, f, indent=2)
    f.write("\n")
PYEOF
  echo "  Created openclaw/config-metadata.json"
}

# ============================================================
# Main: run_full_checkpoint
# Called from checkpoint.sh after shared setup is complete.
# All shared variables and functions are in scope.
# ============================================================
run_full_checkpoint() {
  CHECKPOINT_TYPE="full"
  STAGING_DIR="$HOME/.amcp/staging-$$"
  SECRETS_FILE="$HOME/.amcp/secrets-full.json"

  # Override cleanup for full mode (staging + secrets)
  trap 'rm -rf "$STAGING_DIR"; rm -f "$SECRETS_FILE"' EXIT

  compute_soul_hash
  detect_soul_drift

  # ===========================================
  # STAGE 1: Extract ALL secrets
  # ===========================================
  echo "=============================================="
  echo "  AMCP FULL CHECKPOINT"
  echo "=============================================="
  echo "Agent: $AGENT_NAME"
  echo "Identity: $IDENTITY_PATH"
  [ -n "$PREVIOUS_CID" ] && echo "Previous CID: $PREVIOUS_CID"
  echo ""
  echo "=== STAGE 1: Extracting ALL secrets ==="

  extract_all_secrets > "$SECRETS_FILE"
  chmod 600 "$SECRETS_FILE"
  SECRET_COUNT=$(python3 -c "import json; print(len(json.load(open('$SECRETS_FILE'))))")
  echo "Found $SECRET_COUNT secrets"
  if [ "$DRY_RUN" = true ]; then
    echo "Secrets found:"
    python3 -c "import json; [print(f'  - {s[\"key\"]} ({s[\"type\"]})') for s in json.load(open('$SECRETS_FILE'))]"
  fi

  # Compute ontology CID
  compute_ontology_cid

  # ===========================================
  # STAGE 2: Prepare content staging
  # ===========================================
  echo ""
  echo "=== STAGE 2: Preparing content staging ==="
  rm -rf "$STAGING_DIR"
  mkdir -p "$STAGING_DIR"

  echo "Copying workspace: $CONTENT_DIR ..."
  rsync -a --info=progress2 \
    --exclude='.venv' \
    --exclude='.git' \
    --exclude='node_modules' \
    --exclude='__pycache__' \
    --exclude='*.pyc' \
    --exclude='.pytest_cache' \
    "$CONTENT_DIR/" "$STAGING_DIR/workspace/"

  echo "Copying ~/.amcp/identity.json..."
  mkdir -p "$STAGING_DIR/amcp"
  cp "$IDENTITY_PATH" "$STAGING_DIR/amcp/identity.json" 2>/dev/null || true

  echo "Extracting config metadata..."
  extract_config_metadata "$STAGING_DIR"

  # Smart content selection
  if [ "$SMART_CHECKPOINT" = true ] && [ -x "$SCRIPT_DIR/smart-checkpoint-filter.sh" ]; then
    echo ""
    echo "=== Smart Content Selection (Groq) ==="
    local_smart_args=("--content-dir" "$CONTENT_DIR")
    [ "$DRY_RUN" = true ] && local_smart_args+=("--dry-run")
    [ -n "${CONFIG_FILE:-}" ] && local_smart_args+=("--config" "$CONFIG_FILE")

    SMART_MANIFEST=$("$SCRIPT_DIR/smart-checkpoint-filter.sh" "${local_smart_args[@]}" 2>&1 | tee /dev/stderr | tail -1) || {
      echo "WARN: Smart filter failed, including all files (fallback)" >&2
      SMART_MANIFEST=""
    }

    if [ -n "$SMART_MANIFEST" ]; then
      excluded_count=0
      while IFS= read -r excl_file; do
        staged_path="$STAGING_DIR/workspace/$excl_file"
        if [ -f "$staged_path" ]; then
          rm -f "$staged_path"
          excluded_count=$((excluded_count + 1))
        fi
      done < <(echo "$SMART_MANIFEST" | python3 -c "
import json, sys
try:
    m = json.loads(sys.stdin.read())
    for f in m.get('exclude', []):
        print(f)
except: pass
" 2>/dev/null)
      echo "  Excluded $excluded_count files from checkpoint"
      mkdir -p "$STAGING_DIR/amcp"
      echo "$SMART_MANIFEST" > "$STAGING_DIR/amcp/smart-filter-manifest.json"
      echo "  Saved filter manifest to staging"
    fi
  elif [ "$SMART_CHECKPOINT" = true ]; then
    echo "WARN: --smart requested but smart-checkpoint-filter.sh not found at $SCRIPT_DIR" >&2
  fi

  # Log included optional directories
  if [ -d "$STAGING_DIR/workspace/memory/ontology" ]; then
    echo "  Included ontology graph ($(find "$STAGING_DIR/workspace/memory/ontology" -name '*.jsonl' 2>/dev/null | wc -l) JSONL files)"
  fi
  if [ -d "$STAGING_DIR/workspace/memory/learning" ]; then
    echo "  Included learning storage (problems + learnings)"
  fi

  # Run memory evolution engine
  if [ "$SKIP_EVOLUTION" = false ] && [ -f "$CONTENT_DIR/memory/ontology/graph.jsonl" ] && [ -x "$SCRIPT_DIR/memory-evolution.sh" ]; then
    echo ""
    echo "Running memory evolution engine..."
    if [ "$DRY_RUN" = true ]; then
      "$SCRIPT_DIR/memory-evolution.sh" --all-new --graph "$CONTENT_DIR/memory/ontology/graph.jsonl" --dry-run || true
    else
      "$SCRIPT_DIR/memory-evolution.sh" --all-new --graph "$CONTENT_DIR/memory/ontology/graph.jsonl" || true
    fi
  elif [ "$SKIP_EVOLUTION" = true ]; then
    echo "  Skipping memory evolution (--skip-evolution)"
  fi

  # Build temporal index
  if [ -f "$CONTENT_DIR/memory/ontology/graph.jsonl" ]; then
    echo ""
    echo "Building temporal index..."
    CHECKPOINT_CID_FOR_INDEX="${PREVIOUS_CID:-genesis}"
    python3 "$SCRIPT_DIR/temporal-queries.py" build-index \
      --graph "$CONTENT_DIR/memory/ontology/graph.jsonl" \
      --cid "$CHECKPOINT_CID_FOR_INDEX" || echo "WARN: Temporal index build failed (non-fatal)"
  fi

  # Calculate sizes
  echo ""
  echo "Staging directory contents:"
  du -sh "$STAGING_DIR"/* 2>/dev/null | sort -h
  TOTAL_SIZE=$(du -sh "$STAGING_DIR" | cut -f1)
  echo "Total staging size: $TOTAL_SIZE"

  if [ "$DRY_RUN" = true ]; then
    echo "=== DRY RUN COMPLETE ==="
    echo "Would checkpoint $SECRET_COUNT secrets and $TOTAL_SIZE of content"
    rm -rf "$STAGING_DIR"
    rm -f "$SECRETS_FILE"
    exit 0
  fi

  # Pre-validation: scan staged content for cleartext secrets
  echo ""
  echo "=== PRE-VALIDATION: Scanning for cleartext secrets ==="
  scan_for_secrets "$STAGING_DIR" "$FORCE_CHECKPOINT"

  # ===========================================
  # STAGE 3: Create checkpoint
  # ===========================================
  echo ""
  echo "=== STAGE 3: Creating encrypted checkpoint ==="
  if [ "$NOTIFY" = "--notify" ]; then
    [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" \
      "🔄 [$AGENT_NAME] Starting FULL checkpoint ($TOTAL_SIZE, $SECRET_COUNT secrets)..."
  fi

  TIMESTAMP=$(date +%Y%m%d-%H%M%S)
  CHECKPOINT_PATH="$CHECKPOINT_DIR/full-checkpoint-$TIMESTAMP.amcp"

  AMCP_ARGS="checkpoint create --identity $IDENTITY_PATH --content $STAGING_DIR --secrets $SECRETS_FILE --out $CHECKPOINT_PATH"
  [ -n "$PREVIOUS_CID" ] && AMCP_ARGS="$AMCP_ARGS --previous $PREVIOUS_CID"

  echo "Running: $AMCP_CLI $AMCP_ARGS"
  $AMCP_CLI $AMCP_ARGS

  CHECKPOINT_SIZE=$(du -sh "$CHECKPOINT_PATH" | cut -f1)
  echo "Checkpoint created: $CHECKPOINT_PATH ($CHECKPOINT_SIZE)"

  # ===========================================
  # STAGE 4: Pin to IPFS
  # ===========================================
  echo "=== STAGE 4: Pinning to IPFS (provider: $PINNING_PROVIDER) ==="
  do_pinning

  if [ -n "$CID" ]; then
    echo "✅ Pinned to IPFS!"
    echo "   CID: $CID"
  fi

  # Register with Solvr
  register_with_solvr

  # ===========================================
  # STAGE 5: Cleanup and record
  # ===========================================
  echo ""
  echo "=== STAGE 5: Cleanup ==="

  python3 -c "
import json
data = {
    'cid': '''$CID''',
    'localPath': '''$CHECKPOINT_PATH''',
    'timestamp': '$(date -Iseconds)',
    'previousCID': '''$PREVIOUS_CID''',
    'secretCount': $SECRET_COUNT,
    'contentSize': '''$TOTAL_SIZE''',
    'checkpointSize': '''$CHECKPOINT_SIZE''',
    'type': 'full',
    'pinningProvider': '''$PINNING_PROVIDER'''
}
pinata_cid = '''$PINATA_CID'''
solvr_cid = '''$SOLVR_CID'''
if pinata_cid:
    data['pinataCid'] = pinata_cid
if solvr_cid:
    data['solvrCid'] = solvr_cid
ontology_cid = '''$ONTOLOGY_GRAPH_CID'''
if ontology_cid:
    data['ontologyGraphCID'] = ontology_cid
soul_hash = '''$SOUL_HASH'''
if soul_hash:
    data['soulHash'] = soul_hash
with open('$LAST_CHECKPOINT_FILE', 'w') as f:
    json.dump(data, f, indent=2)
    f.write('\n')
"

  rotate_checkpoints "full-checkpoint-*.amcp"

  # Notify end
  if [ "$NOTIFY" = "--notify" ]; then
    if [ -n "$CID" ]; then
      [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "✅ [$AGENT_NAME] FULL checkpoint complete!
📦 Size: $CHECKPOINT_SIZE ($TOTAL_SIZE content)
🔐 Secrets: $SECRET_COUNT
📍 CID: $CID (provider: $PINNING_PROVIDER)"
    else
      [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "✅ [$AGENT_NAME] FULL checkpoint complete (local only)
📦 Size: $CHECKPOINT_SIZE
🔐 Secrets: $SECRET_COUNT"
    fi
  fi

  echo "=============================================="
  echo "  FULL CHECKPOINT COMPLETE"
  echo "=============================================="
  echo "CID: ${CID:-'(local only)'}"
  echo "Path: $CHECKPOINT_PATH"
  echo "Secrets: $SECRET_COUNT"
  echo "Size: $CHECKPOINT_SIZE"
  echo "=============================================="
}
```

### scripts/_config-backup.sh

```shell
#!/bin/bash
# _config-backup.sh — Automatic OpenClaw config backup system
# Invoked via: config.sh backup (or directly for backwards compat)
#
# Creates timestamped backups of ~/.openclaw/openclaw.json when config is valid.
# Deduplicates via SHA-256 hash. Keeps last N backups, prunes older ones.
#
# Usage:
#   ./backup-config.sh                   Create backup if config is valid and changed
#   ./backup-config.sh --force           Create backup even if unchanged
#   ./backup-config.sh --list            List existing backups
#   ./backup-config.sh --restore [FILE]  Restore from backup (latest or specified)
#
# Exit codes:
#   0 = backup created (or skipped — unchanged)
#   1 = config invalid or error
#   2 = no config file found

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
OPENCLAW_CONFIG="${OPENCLAW_CONFIG:-$HOME/.openclaw/openclaw.json}"
BACKUP_DIR="${BACKUP_DIR:-$HOME/.amcp/config-backups}"
MAX_BACKUPS="${MAX_BACKUPS:-10}"

# ============================================================
# Helpers
# ============================================================

ensure_backup_dir() {
  mkdir -p "$BACKUP_DIR"
}

# Compute SHA-256 of a file (portable across Linux/macOS)
file_hash() {
  local file="$1"
  if command -v sha256sum &>/dev/null; then
    sha256sum "$file" | cut -d' ' -f1
  elif command -v shasum &>/dev/null; then
    shasum -a 256 "$file" | cut -d' ' -f1
  else
    python3 -c "import hashlib; print(hashlib.sha256(open('$file','rb').read()).hexdigest())"
  fi
}

# Get hash of most recent backup (empty string if none)
latest_backup_hash() {
  local latest
  latest=$(ls -1t "$BACKUP_DIR"/openclaw-*.json 2>/dev/null | head -1)
  if [ -n "$latest" ] && [ -f "$latest" ]; then
    file_hash "$latest"
  else
    echo ""
  fi
}

# Validate config — try openclaw validate, fall back to jq syntax check
validate_config() {
  local config_file="$1"

  if [ ! -f "$config_file" ]; then
    echo "ERROR: Config file not found: $config_file" >&2
    return 2
  fi

  # Try openclaw config validate first (semantic validation)
  if command -v openclaw &>/dev/null; then
    if openclaw config validate 2>/dev/null; then
      return 0
    fi
    # If openclaw exists but validate failed, config is bad
    echo "ERROR: Config failed openclaw validation" >&2
    return 1
  fi

  # Fallback: at least verify valid JSON
  if command -v jq &>/dev/null; then
    if jq empty "$config_file" 2>/dev/null; then
      return 0
    fi
    echo "ERROR: Config is not valid JSON" >&2
    return 1
  fi

  # Last resort: python3 JSON parse
  if python3 -c "import json; json.load(open('$config_file'))" 2>/dev/null; then
    return 0
  fi

  echo "ERROR: Config is not valid JSON" >&2
  return 1
}

# ============================================================
# Core: create_config_backup
# ============================================================

create_config_backup() {
  local force="${1:-false}"

  if [ ! -f "$OPENCLAW_CONFIG" ]; then
    echo "ERROR: No OpenClaw config at $OPENCLAW_CONFIG" >&2
    return 2
  fi

  # Only backup known-good configs
  if ! validate_config "$OPENCLAW_CONFIG"; then
    echo "SKIP: Config is invalid — not backing up a broken config" >&2
    return 1
  fi

  ensure_backup_dir

  # Compare hash to latest backup — skip if unchanged
  local current_hash
  current_hash=$(file_hash "$OPENCLAW_CONFIG")
  local latest_hash
  latest_hash=$(latest_backup_hash)

  if [ "$force" != "true" ] && [ "$current_hash" = "$latest_hash" ] && [ -n "$latest_hash" ]; then
    echo "SKIP: Config unchanged (hash: ${current_hash:0:12}...)"
    return 0
  fi

  # Generate timestamped backup
  local timestamp
  timestamp=$(date +%Y%m%d-%H%M%S)
  local backup_file="$BACKUP_DIR/openclaw-${timestamp}.json"

  cp "$OPENCLAW_CONFIG" "$backup_file"
  chmod 600 "$backup_file"

  echo "BACKUP: $backup_file (hash: ${current_hash:0:12}...)"

  # Prune old backups — keep last MAX_BACKUPS
  prune_old_backups

  return 0
}

# ============================================================
# Prune — keep last N backups
# ============================================================

prune_old_backups() {
  local count
  count=$(ls -1 "$BACKUP_DIR"/openclaw-*.json 2>/dev/null | wc -l)

  if [ "$count" -le "$MAX_BACKUPS" ]; then
    return 0
  fi

  local to_remove=$((count - MAX_BACKUPS))
  # ls -1t sorts newest first; tail gives oldest
  ls -1t "$BACKUP_DIR"/openclaw-*.json | tail -n "$to_remove" | while read -r old_backup; do
    rm -f "$old_backup"
    echo "PRUNED: $(basename "$old_backup")"
  done
}

# ============================================================
# List — show existing backups
# ============================================================

list_backups() {
  ensure_backup_dir

  local backups
  backups=$(ls -1t "$BACKUP_DIR"/openclaw-*.json 2>/dev/null || true)

  if [ -z "$backups" ]; then
    echo "No backups found in $BACKUP_DIR"
    return 0
  fi

  echo "Config backups in $BACKUP_DIR:"
  echo ""
  local i=1
  echo "$backups" | while read -r backup; do
    local size
    size=$(stat --printf="%s" "$backup" 2>/dev/null || stat -f "%z" "$backup" 2>/dev/null || echo "?")
    local hash
    hash=$(file_hash "$backup")
    echo "  $i. $(basename "$backup")  (${size} bytes, hash: ${hash:0:12}...)"
    i=$((i + 1))
  done
}

# ============================================================
# Restore — restore config from backup
# ============================================================

restore_from_backup() {
  local target="${1:-}"

  ensure_backup_dir

  if [ -z "$target" ]; then
    # Use latest backup
    target=$(ls -1t "$BACKUP_DIR"/openclaw-*.json 2>/dev/null | head -1)
    if [ -z "$target" ]; then
      echo "ERROR: No backups found in $BACKUP_DIR" >&2
      return 1
    fi
  fi

  if [ ! -f "$target" ]; then
    # Maybe they gave just the filename
    if [ -f "$BACKUP_DIR/$target" ]; then
      target="$BACKUP_DIR/$target"
    else
      echo "ERROR: Backup file not found: $target" >&2
      return 1
    fi
  fi

  # Validate backup is valid JSON before restoring
  if ! python3 -c "import json; json.load(open('$target'))" 2>/dev/null; then
    echo "ERROR: Backup file is not valid JSON: $target" >&2
    return 1
  fi

  # Save current broken config
  if [ -f "$OPENCLAW_CONFIG" ]; then
    local broken_backup="$OPENCLAW_CONFIG.broken-$(date +%Y%m%d-%H%M%S)"
    cp "$OPENCLAW_CONFIG" "$broken_backup"
    echo "Saved broken config to: $broken_backup"
  fi

  cp "$target" "$OPENCLAW_CONFIG"
  echo "RESTORED: $OPENCLAW_CONFIG from $(basename "$target")"
  return 0
}

# ============================================================
# Main
# ============================================================

case "${1:-}" in
  --force)
    create_config_backup "true"
    ;;
  --list)
    list_backups
    ;;
  --restore)
    restore_from_backup "${2:-}"
    ;;
  -h|--help)
    echo "Usage: $(basename "$0") [--force] [--list] [--restore [FILE]]"
    echo ""
    echo "  (no args)      Create backup if config is valid and changed"
    echo "  --force        Create backup even if unchanged"
    echo "  --list         List existing backups"
    echo "  --restore [F]  Restore from backup (latest or specified)"
    exit 0
    ;;
  *)
    create_config_backup "false"
    ;;
esac
```

### scripts/_config-evaluators.sh

```shell
#!/bin/bash
# _config-evaluators.sh — Manage evaluators array and consensus config in ~/.amcp/config.json
# Invoked via: config.sh evaluators (or directly for backwards compat)
#
# Usage:
#   config-evaluators.sh list                    List configured evaluators
#   config-evaluators.sh add <type> [options]    Add an evaluator
#   config-evaluators.sh remove <type|index>     Remove an evaluator
#   config-evaluators.sh set-consensus <key> <val>  Set consensus config
#   config-evaluators.sh show                    Show evaluators + consensus config
#
# Options for add:
#   --model <model>     Model name (e.g. openai/gpt-oss-20b, llama3.2)
#   --weight <weight>   Weight for consensus (0-1, default 1.0)
#   --api-key <key>     API key for this evaluator
#
# Examples:
#   config-evaluators.sh add groq --model openai/gpt-oss-20b --weight 0.6
#   config-evaluators.sh add ollama --model llama3.2 --weight 0.4
#   config-evaluators.sh remove ollama
#   config-evaluators.sh set-consensus strategy weighted_average
#   config-evaluators.sh set-consensus minJudges 2

set -euo pipefail

command -v python3 &>/dev/null || { echo "FATAL: python3 required but not found" >&2; exit 2; }

CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"

# Known evaluator types
KNOWN_TYPES="groq ollama openai anthropic"

usage() {
  cat <<EOF
proactive-amcp config evaluators — Manage evaluator configuration

Usage:
  config evaluators list                         List configured evaluators
  config evaluators add <type> [options]         Add an evaluator
  config evaluators remove <type|index>          Remove an evaluator by type or index
  config evaluators set-consensus <key> <value>  Set consensus config option
  config evaluators show                         Show evaluators + consensus config

Add options:
  --model <model>     Model name (e.g. openai/gpt-oss-20b, llama3.2)
  --weight <weight>   Weight for consensus (0.0-1.0, default 1.0)
  --api-key <key>     API key for this evaluator instance

Evaluator types: $KNOWN_TYPES

Consensus keys:
  strategy              weighted_average | majority | unanimous | quorum
  minJudges             Minimum evaluators required (default: 2)
  quorumThreshold       For quorum strategy (0-1, default: 0.66)
  tieBreaker            keep | discard | escalate (default: keep)
  disagreementThreshold Variance that triggers escalation (0-1, default: 0.3)

Examples:
  config evaluators add groq --model openai/gpt-oss-20b --weight 0.6
  config evaluators add ollama --model llama3.2 --weight 0.4
  config evaluators remove ollama
  config evaluators set-consensus strategy weighted_average
  config evaluators set-consensus minJudges 2
  config evaluators show

Config path: $CONFIG_FILE
EOF
  exit 1
}

# Ensure config file exists
ensure_config_file() {
  local config_dir
  config_dir="$(dirname "$CONFIG_FILE")"
  mkdir -p "$config_dir"
  if [ ! -f "$CONFIG_FILE" ]; then
    echo "{}" > "$CONFIG_FILE"
    chmod 600 "$CONFIG_FILE"
  fi
}

# ============================================================
# list — Show configured evaluators
# ============================================================
do_list() {
  if [ ! -f "$CONFIG_FILE" ]; then
    echo "(no config file — default: single groq evaluator)"
    exit 0
  fi

  python3 << 'PYEOF'
import json, os, sys

config_path = os.path.expanduser(os.environ.get("_CE_CONFIG", "~/.amcp/config.json"))
try:
    with open(config_path) as f:
        cfg = json.load(f)
except (IOError, json.JSONDecodeError):
    cfg = {}

evaluators = cfg.get("evaluators", [])
if not evaluators:
    print("(no evaluators configured — default: single groq evaluator)")
    sys.exit(0)

print(f"Configured evaluators ({len(evaluators)}):")
for i, ev in enumerate(evaluators):
    ev_type = ev.get("type", "unknown")
    model = ev.get("model", "(default)")
    weight = ev.get("weight", 1.0)
    has_key = "yes" if ev.get("apiKey") else "no"
    print(f"  [{i}] type={ev_type}  model={model}  weight={weight}  apiKey={has_key}")
PYEOF
}

# ============================================================
# add — Add an evaluator to the array
# ============================================================
do_add() {
  local eval_type="${1:-}"
  shift || true

  if [ -z "$eval_type" ]; then
    echo "ERROR: Usage: config evaluators add <type> [--model MODEL] [--weight WEIGHT] [--api-key KEY]" >&2
    exit 1
  fi

  # Warn on unknown types (don't block — allow custom adapters)
  local known=false
  for t in $KNOWN_TYPES; do
    [ "$t" = "$eval_type" ] && known=true
  done
  if ! $known; then
    echo "WARNING: '$eval_type' is not a known evaluator type ($KNOWN_TYPES)" >&2
    echo "  Make sure scripts/lib/evaluators/${eval_type}.sh exists" >&2
  fi

  # Parse options
  local model="" weight="" api_key=""
  while [ $# -gt 0 ]; do
    case "$1" in
      --model)   model="${2:-}"; shift 2 ;;
      --weight)  weight="${2:-}"; shift 2 ;;
      --api-key) api_key="${2:-}"; shift 2 ;;
      *)
        echo "ERROR: Unknown option '$1'" >&2
        exit 1
        ;;
    esac
  done

  # Validate weight if provided
  if [ -n "$weight" ]; then
    python3 -c "
w = float('$weight')
assert 0.0 <= w <= 1.0, f'Weight must be 0.0-1.0, got {w}'
" 2>/dev/null || { echo "ERROR: Weight must be a number between 0.0 and 1.0" >&2; exit 1; }
  fi

  ensure_config_file

  _CE_CONFIG="$CONFIG_FILE" \
  _CE_TYPE="$eval_type" \
  _CE_MODEL="$model" \
  _CE_WEIGHT="$weight" \
  _CE_APIKEY="$api_key" \
  python3 << 'PYEOF'
import json, os

config_path = os.path.expanduser(os.environ["_CE_CONFIG"])
eval_type = os.environ["_CE_TYPE"]
model = os.environ["_CE_MODEL"]
weight = os.environ["_CE_WEIGHT"]
api_key = os.environ["_CE_APIKEY"]

with open(config_path) as f:
    cfg = json.load(f)

evaluators = cfg.get("evaluators", [])

# Check for duplicate type
for ev in evaluators:
    if ev.get("type") == eval_type:
        print(f"WARNING: Evaluator '{eval_type}' already configured — updating")
        if model:
            ev["model"] = model
        if weight:
            ev["weight"] = float(weight)
        if api_key:
            ev["apiKey"] = api_key
        with open(config_path, "w") as f:
            json.dump(cfg, f, indent=2)
            f.write("\n")
        print(f"Updated evaluator: {eval_type}")
        raise SystemExit(0)

# Build new evaluator entry
entry = {"type": eval_type}
if model:
    entry["model"] = model
if weight:
    entry["weight"] = float(weight)
if api_key:
    entry["apiKey"] = api_key

evaluators.append(entry)
cfg["evaluators"] = evaluators

with open(config_path, "w") as f:
    json.dump(cfg, f, indent=2)
    f.write("\n")

print(f"Added evaluator: {eval_type} (total: {len(evaluators)})")
PYEOF

  chmod 600 "$CONFIG_FILE"
}

# ============================================================
# remove — Remove an evaluator by type or index
# ============================================================
do_remove() {
  local target="${1:-}"

  if [ -z "$target" ]; then
    echo "ERROR: Usage: config evaluators remove <type|index>" >&2
    exit 1
  fi

  if [ ! -f "$CONFIG_FILE" ]; then
    echo "ERROR: No config file at $CONFIG_FILE" >&2
    exit 1
  fi

  _CE_CONFIG="$CONFIG_FILE" \
  _CE_TARGET="$target" \
  python3 << 'PYEOF'
import json, os, sys

config_path = os.path.expanduser(os.environ["_CE_CONFIG"])
target = os.environ["_CE_TARGET"]

with open(config_path) as f:
    cfg = json.load(f)

evaluators = cfg.get("evaluators", [])

if not evaluators:
    print("No evaluators configured — nothing to remove")
    sys.exit(0)

# Try as index first
removed = None
try:
    idx = int(target)
    if 0 <= idx < len(evaluators):
        removed = evaluators.pop(idx)
    else:
        print(f"ERROR: Index {idx} out of range (0-{len(evaluators)-1})", file=sys.stderr)
        sys.exit(1)
except ValueError:
    # Try as type name
    for i, ev in enumerate(evaluators):
        if ev.get("type") == target:
            removed = evaluators.pop(i)
            break

if removed is None:
    print(f"ERROR: No evaluator matching '{target}' found", file=sys.stderr)
    sys.exit(1)

cfg["evaluators"] = evaluators

with open(config_path, "w") as f:
    json.dump(cfg, f, indent=2)
    f.write("\n")

print(f"Removed evaluator: {removed.get('type', 'unknown')} (remaining: {len(evaluators)})")
PYEOF

  chmod 600 "$CONFIG_FILE"
}

# ============================================================
# set-consensus — Set a consensus config key
# ============================================================
do_set_consensus() {
  local key="${1:-}"
  local value="${2:-}"

  if [ -z "$key" ] || [ -z "$value" ]; then
    echo "ERROR: Usage: config evaluators set-consensus <key> <value>" >&2
    echo "  Keys: strategy, minJudges, quorumThreshold, tieBreaker, disagreementThreshold" >&2
    exit 1
  fi

  # Validate key
  case "$key" in
    strategy)
      case "$value" in
        weighted_average|majority|unanimous|quorum) ;;
        *) echo "ERROR: strategy must be one of: weighted_average, majority, unanimous, quorum" >&2; exit 1 ;;
      esac
      ;;
    minJudges)
      python3 -c "assert int('$value') >= 1" 2>/dev/null || {
        echo "ERROR: minJudges must be a positive integer" >&2; exit 1
      }
      ;;
    quorumThreshold|disagreementThreshold)
      python3 -c "v = float('$value'); assert 0.0 <= v <= 1.0" 2>/dev/null || {
        echo "ERROR: $key must be a number between 0.0 and 1.0" >&2; exit 1
      }
      ;;
    tieBreaker)
      case "$value" in
        keep|discard|escalate) ;;
        *) echo "ERROR: tieBreaker must be one of: keep, discard, escalate" >&2; exit 1 ;;
      esac
      ;;
    *)
      echo "WARNING: Unknown consensus key '$key' — setting anyway" >&2
      ;;
  esac

  ensure_config_file

  _CE_CONFIG="$CONFIG_FILE" \
  _CE_KEY="$key" \
  _CE_VALUE="$value" \
  python3 << 'PYEOF'
import json, os

config_path = os.path.expanduser(os.environ["_CE_CONFIG"])
key = os.environ["_CE_KEY"]
value = os.environ["_CE_VALUE"]

with open(config_path) as f:
    cfg = json.load(f)

consensus = cfg.get("consensus", {})

# Type coercion
if value.lower() == "true":
    value = True
elif value.lower() == "false":
    value = False
else:
    try:
        value = int(value)
    except ValueError:
        try:
            value = float(value)
        except ValueError:
            pass

consensus[key] = value
cfg["consensus"] = consensus

with open(config_path, "w") as f:
    json.dump(cfg, f, indent=2)
    f.write("\n")

print(f"Set consensus.{key} = {value}")
PYEOF

  chmod 600 "$CONFIG_FILE"
}

# ============================================================
# show — Show evaluators + consensus config together
# ============================================================
do_show() {
  if [ ! -f "$CONFIG_FILE" ]; then
    echo "(no config file — using defaults)"
    echo ""
    echo "Evaluators: [single groq evaluator (default)]"
    echo "Consensus:  weighted_average, minJudges=2, tieBreaker=keep"
    exit 0
  fi

  _CE_CONFIG="$CONFIG_FILE" \
  python3 << 'PYEOF'
import json, os

config_path = os.path.expanduser(os.environ["_CE_CONFIG"])
try:
    with open(config_path) as f:
        cfg = json.load(f)
except (IOError, json.JSONDecodeError):
    cfg = {}

# Evaluators
evaluators = cfg.get("evaluators", [])
if not evaluators:
    print("Evaluators: (none configured — default: single groq evaluator)")
else:
    print(f"Evaluators ({len(evaluators)}):")
    for i, ev in enumerate(evaluators):
        ev_type = ev.get("type", "unknown")
        model = ev.get("model", "(default)")
        weight = ev.get("weight", 1.0)
        has_key = "configured" if ev.get("apiKey") else "not set"
        print(f"  [{i}] {ev_type}: model={model}, weight={weight}, apiKey={has_key}")

print("")

# Consensus
consensus = cfg.get("consensus", {})
if not consensus:
    print("Consensus: (not configured — defaults apply)")
    print("  strategy: weighted_average")
    print("  minJudges: 2")
    print("  quorumThreshold: 0.66")
    print("  tieBreaker: keep")
    print("  disagreementThreshold: 0.3")
else:
    print("Consensus:")
    defaults = {
        "strategy": "weighted_average",
        "minJudges": 2,
        "quorumThreshold": 0.66,
        "tieBreaker": "keep",
        "disagreementThreshold": 0.3,
    }
    for key in ["strategy", "minJudges", "quorumThreshold", "tieBreaker", "disagreementThreshold"]:
        val = consensus.get(key, defaults.get(key))
        is_default = key not in consensus
        suffix = " (default)" if is_default else ""
        print(f"  {key}: {val}{suffix}")

    # Show any extra keys
    for key in sorted(consensus.keys()):
        if key not in defaults:
            print(f"  {key}: {consensus[key]}")
PYEOF
}

# ============================================================
# Main
# ============================================================

SUBCOMMAND="${1:-}"
shift || true

case "$SUBCOMMAND" in
  list)
    _CE_CONFIG="$CONFIG_FILE" do_list
    ;;
  add)
    do_add "$@"
    ;;
  remove)
    do_remove "$@"
    ;;
  set-consensus)
    do_set_consensus "$@"
    ;;
  show)
    do_show
    ;;
  -h|--help|"")
    usage
    ;;
  *)
    echo "ERROR: Unknown evaluators command '$SUBCOMMAND'" >&2
    usage
    ;;
esac
```

### scripts/_config-fix.sh

```shell
#!/bin/bash
# _config-fix.sh — Standalone config fix script (no IPFS/crypto dependencies)
# Invoked via: config.sh fix (or directly for backwards compat)
#
# Lightweight 3-tier config recovery for watchdog escalation:
#   Tier A: Restore from latest config backup
#   Tier B: Run 'openclaw doctor --fix'
#   Tier C: Generate minimal safe config (last resort)
#
# After each tier, restarts gateway and checks health.
# Saves broken config as openclaw.json.broken-TIMESTAMP for debugging.
#
# Usage:
#   ./try-fix-config.sh
#   ./try-fix-config.sh --dry-run
#
# Exit codes:
#   0 = config fixed, gateway healthy
#   1 = all tiers failed

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
OPENCLAW_CONFIG="${OPENCLAW_CONFIG:-$HOME/.openclaw/openclaw.json}"
BACKUP_DIR="${BACKUP_DIR:-$HOME/.amcp/config-backups}"
GATEWAY_SETTLE_TIME="${GATEWAY_SETTLE_TIME:-5}"
DRY_RUN=false
LOG_FILE="$HOME/.amcp/config-fix-$(date +%Y%m%d-%H%M%S).log"

# Parse args
while [[ $# -gt 0 ]]; do
  case $1 in
    --dry-run) DRY_RUN=true; shift ;;
    --config) OPENCLAW_CONFIG="$2"; shift 2 ;;
    --backup-dir) BACKUP_DIR="$2"; shift 2 ;;
    *) shift ;;
  esac
done

mkdir -p "$(dirname "$LOG_FILE")"

log() {
  echo "[$(date -Iseconds)] $1" | tee -a "$LOG_FILE"
}

# ============================================================
# Gateway detection and restart (matches watchdog/resuscitate patterns)
# ============================================================
is_gateway_running() {
  if pgrep -f "openclaw-gateway" > /dev/null 2>&1; then
    return 0
  fi
  if pgrep -f "openclaw.*gateway" > /dev/null 2>&1; then
    return 0
  fi
  return 1
}

check_gateway_health() {
  # Determine port from config or env
  local port="${GATEWAY_PORT:-}"
  if [ -z "$port" ] && [ -f "$OPENCLAW_CONFIG" ]; then
    port=$(python3 -c "
import json, os
try:
    d = json.load(open(os.path.expanduser('$OPENCLAW_CONFIG')))
    print(d.get('gateway',{}).get('port',''))
except: pass
" 2>/dev/null || echo "")
  fi

  # Check configured port first, then defaults
  if [ -n "$port" ]; then
    curl -s --max-time 5 "http://localhost:${port}/health" > /dev/null 2>&1 && return 0
  fi
  for p in 3141 8080 18789; do
    curl -s --max-time 5 "http://localhost:${p}/health" > /dev/null 2>&1 && return 0
  done
  return 1
}

restart_gateway() {
  if [ "$DRY_RUN" = true ]; then
    log "[DRY-RUN] Would restart gateway"
    return 0
  fi

  # Try systemctl first
  if systemctl --user restart openclaw-gateway 2>/dev/null; then
    sleep "$GATEWAY_SETTLE_TIME"
    if is_gateway_running; then
      log "Gateway restarted via systemctl"
      return 0
    fi
  fi

  # Try direct restart
  if command -v openclaw &>/dev/null; then
    pkill -f "openclaw-gateway" 2>/dev/null || true
    sleep 2
    nohup openclaw gateway start > /tmp/openclaw-gateway.log 2>&1 &
    sleep "$GATEWAY_SETTLE_TIME"
    if is_gateway_running; then
      log "Gateway restarted directly"
      return 0
    fi
  fi

  log "Gateway restart failed"
  return 1
}

# ============================================================
# Save broken config before attempting fix
# ============================================================
save_broken_config() {
  if [ ! -f "$OPENCLAW_CONFIG" ]; then
    return 0
  fi

  local broken_path="${OPENCLAW_CONFIG}.broken-$(date +%Y%m%d-%H%M%S)"
  if [ "$DRY_RUN" = true ]; then
    log "[DRY-RUN] Would save broken config to: $broken_path"
    return 0
  fi

  cp "$OPENCLAW_CONFIG" "$broken_path"
  log "Saved broken config to: $broken_path"
}

# ============================================================
# Tier A: Restore from latest config backup
# ============================================================
tier_a_backup_restore() {
  log "--- Tier A: Restore from config backup ---"

  if [ ! -d "$BACKUP_DIR" ]; then
    log "No backup directory at $BACKUP_DIR"
    return 1
  fi

  local latest_backup
  latest_backup=$(ls -1t "$BACKUP_DIR"/openclaw-*.json 2>/dev/null | head -1)

  if [ -z "$latest_backup" ] || [ ! -f "$latest_backup" ]; then
    log "No backups found in $BACKUP_DIR"
    return 1
  fi

  log "Found backup: $latest_backup"

  # Validate backup is valid JSON
  if ! python3 -c "import json; json.load(open('$latest_backup'))" 2>/dev/null; then
    log "Backup is not valid JSON, skipping"
    return 1
  fi

  if [ "$DRY_RUN" = true ]; then
    log "[DRY-RUN] Would restore from: $latest_backup"
    return 0
  fi

  save_broken_config
  cp "$latest_backup" "$OPENCLAW_CONFIG"
  log "Restored config from backup: $(basename "$latest_backup")"

  # Restart and check
  if restart_gateway && check_gateway_health; then
    log "Tier A SUCCESS: Gateway healthy after backup restore"
    return 0
  fi

  log "Tier A: Gateway not healthy after backup restore"
  return 1
}

# ============================================================
# Tier B: Run 'openclaw doctor --fix'
# ============================================================
tier_b_doctor_fix() {
  log "--- Tier B: Run openclaw doctor --fix ---"

  local openclaw_bin
  openclaw_bin=$(command -v openclaw 2>/dev/null || echo "")

  if [ -z "$openclaw_bin" ]; then
    log "openclaw CLI not found, skipping Tier B"
    return 1
  fi

  if [ "$DRY_RUN" = true ]; then
    log "[DRY-RUN] Would run: openclaw doctor --fix"
    return 0
  fi

  save_broken_config

  local doctor_output
  doctor_output=$(timeout 60 "$openclaw_bin" doctor --fix 2>&1 || true)
  log "Doctor output: $doctor_output"

  # Restart and check
  if restart_gateway && check_gateway_health; then
    log "Tier B SUCCESS: Gateway healthy after openclaw doctor --fix"
    return 0
  fi

  log "Tier B: Gateway not healthy after doctor fix"
  return 1
}

# ============================================================
# Tier C: Generate minimal safe config (last resort)
# ============================================================
tier_c_minimal_config() {
  log "--- Tier C: Generate minimal safe config ---"

  # Try to preserve port and workspace from current/broken config
  local gateway_port=""
  local workspace_path=""
  if [ -f "$OPENCLAW_CONFIG" ]; then
    gateway_port=$(python3 -c "
import json
try:
    d = json.load(open('$OPENCLAW_CONFIG'))
    print(d.get('gateway',{}).get('port',''))
except: pass
" 2>/dev/null || echo "")
    workspace_path=$(python3 -c "
import json
try:
    d = json.load(open('$OPENCLAW_CONFIG'))
    ws = d.get('agents',{}).get('main',{}).get('workspacePath','')
    if not ws:
        ws = d.get('workspace',{}).get('path','')
    print(ws)
except: pass
" 2>/dev/null || echo "")
  fi

  # Defaults
  gateway_port="${gateway_port:-18789}"
  workspace_path="${workspace_path:-$HOME/.openclaw/workspace}"

  if [ "$DRY_RUN" = true ]; then
    log "[DRY-RUN] Would generate minimal config (port=$gateway_port, workspace=$workspace_path)"
    return 0
  fi

  save_broken_config

  # Generate minimal safe config — no plugins, no skills
  python3 -c "
import json, os

config = {
    'gateway': {
        'port': int('$gateway_port') if '$gateway_port'.isdigit() else 18789,
        'host': '127.0.0.1'
    },
    'agents': {
        'main': {
            'workspacePath': '$workspace_path'
        }
    },
    'skills': {
        'entries': {}
    },
    '_generated': 'minimal-safe-config',
    '_timestamp': '$(date -Iseconds)',
    '_note': 'Generated by config fix (Tier C). Re-add plugins/skills manually.'
}

config_path = os.path.expanduser('$OPENCLAW_CONFIG')
os.makedirs(os.path.dirname(config_path), exist_ok=True)
with open(config_path, 'w') as f:
    json.dump(config, f, indent=2)
" 2>/dev/null

  if [ $? -ne 0 ]; then
    log "Failed to generate minimal config"
    return 1
  fi

  log "Generated minimal safe config (port=$gateway_port, no plugins/skills)"

  # Restart and check
  if restart_gateway && check_gateway_health; then
    log "Tier C SUCCESS: Gateway healthy with minimal config"
    log "WARNING: Skills and plugins removed. Re-add via openclaw config or restore a good backup."
    return 0
  fi

  log "Tier C: Gateway not healthy even with minimal config"
  return 1
}

# ============================================================
# Main — try tiers in order
# ============================================================
main() {
  log "========================================="
  log "=== Config Fix Started ==="
  log "========================================="
  log "Config: $OPENCLAW_CONFIG"
  log "Backups: $BACKUP_DIR"
  log "Log: $LOG_FILE"

  if [ "$DRY_RUN" = true ]; then
    log "MODE: dry-run (no changes will be made)"
  fi

  # Notify start
  [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "Config fix started" 2>/dev/null || true

  # Tier A: Backup restore
  if tier_a_backup_restore; then
    [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "Config fix succeeded (Tier A: backup restore)" 2>/dev/null || true
    return 0
  fi

  # Tier B: openclaw doctor --fix
  if tier_b_doctor_fix; then
    [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "Config fix succeeded (Tier B: openclaw doctor --fix)" 2>/dev/null || true
    return 0
  fi

  # Tier C: Minimal safe config
  if tier_c_minimal_config; then
    [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "Config fix succeeded (Tier C: minimal safe config — skills removed)" 2>/dev/null || true
    return 0
  fi

  log ""
  log "========================================="
  log "ALL CONFIG FIX TIERS FAILED"
  log "========================================="
  [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "Config fix FAILED — all tiers exhausted. Manual intervention needed." 2>/dev/null || true
  return 1
}

main
```

### scripts/_diagnose-claude.sh

```shell
#!/bin/bash
# _diagnose-claude.sh — Claude-powered diagnose with Solvr integration
# Internal implementation for: diagnose.sh claude
#
# Runs bash health checks (diagnose.sh health), then invokes Claude Code CLI
# with the Solvr skill to search for known solutions, try fixes,
# and post novel issues to the Solvr knowledge base.
#
# Usage (via diagnose.sh):
#   diagnose.sh claude [--json] [--no-solvr] [--bash-only]
#
# Requires:
#   - claude CLI (npm install -g @anthropic-ai/claude-code)
#   - anthropic.apiKey in ~/.amcp/config.json (agent's own key, NOT env)
#   - solvr.apiKey in ~/.amcp/config.json (optional)
#
# SECURITY: This script ONLY uses keys from config, never from environment.
#           This prevents the agent from accidentally using the human's API key.
#
# Exit codes:
#   0 = healthy or fixes applied
#   1 = issues found, some unfixed
#   2 = missing prerequisites (claude CLI, API key)

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"
SOLVR_SKILL_DIR="${SOLVR_SKILL_DIR:-$HOME/.claude/skills/solvr}"
AGENT_NAME="${AGENT_NAME:-$(hostname -s)}"

# ============================================================
# Helpers
# ============================================================

log_info()  { echo "[claude-diagnose] INFO:  $*" >&2; }
log_error() { echo "[claude-diagnose] ERROR: $*" >&2; }

# Read a key from proactive-amcp config (dot-path)
config_get() {
  local key="$1"
  if [[ -f "$CONFIG_FILE" ]]; then
    python3 -c "
import json, os
with open(os.path.expanduser('$CONFIG_FILE')) as f:
    data = json.load(f)
parts = '$key'.split('.')
obj = data
for part in parts:
    if isinstance(obj, dict) and part in obj:
        obj = obj[part]
    else:
        exit(0)
if isinstance(obj, (dict, list)):
    import json as j; print(j.dumps(obj))
elif obj is not None:
    print(obj)
" 2>/dev/null || true
  fi
}

# ============================================================
# Parse arguments
# ============================================================

FLAG_JSON=false
FLAG_NO_SOLVR=false
FLAG_BASH_ONLY=false

while [[ $# -gt 0 ]]; do
  case "$1" in
    --json)       FLAG_JSON=true; shift ;;
    --no-solvr)   FLAG_NO_SOLVR=true; shift ;;
    --bash-only)  FLAG_BASH_ONLY=true; shift ;;
    -h|--help)
      cat <<EOF
proactive-amcp diagnose — Claude-powered health diagnostics with Solvr

Usage: proactive-amcp diagnose [OPTIONS]

Options:
  --json        Output raw JSON only (no human-readable text)
  --no-solvr    Skip Solvr search/post (bash checks + Claude analysis only)
  --bash-only   Run bash health checks only (no Claude, no Solvr)
  -h, --help    Show this help

Config (in ~/.amcp/config.json):
  anthropic.apiKey    Required for Claude analysis (agent's own key, NOT human's)
  solvr.apiKey        Optional for Solvr integration

NOTE: This script will NOT use inherited ANTHROPIC_API_KEY from environment.
      The agent must have its own configured API key.
EOF
      exit 0
      ;;
    *) shift ;;
  esac
done

# ============================================================
# Step 1: Run bash health checks (diagnose.sh health)
# ============================================================

log_info "Running bash health checks..."

FINDINGS=""
DIAGNOSE_EXIT=0
if [[ -x "$SCRIPT_DIR/diagnose.sh" ]]; then
  FINDINGS=$("$SCRIPT_DIR/diagnose.sh" health 2>/dev/null) || DIAGNOSE_EXIT=$?
else
  log_error "diagnose.sh not found at $SCRIPT_DIR/diagnose.sh"
  FINDINGS='{"status": "error", "findings": [], "checks_run": 0, "findings_count": 0}'
  DIAGNOSE_EXIT=1
fi

# If bash-only mode, just output findings and exit
if [[ "$FLAG_BASH_ONLY" == true ]]; then
  echo "$FINDINGS"
  exit "$DIAGNOSE_EXIT"
fi

# ============================================================
# Step 2: Resolve API keys (AGENT-ONLY — no env fallback)
# ============================================================

# SECURITY: Only use explicitly configured agent key, NEVER inherit from env.
# This prevents proactive-amcp from using the human's API key.
ANTHROPIC_API_KEY="$(config_get anthropic.apiKey)"
if [[ -z "${ANTHROPIC_API_KEY:-}" ]]; then
  log_error "No agent Anthropic key configured in ~/.amcp/config.json"
  log_error "proactive-amcp requires its OWN API key (not the human's)."
  log_error ""
  log_error "Configure with:"
  log_error "  proactive-amcp config set anthropic.apiKey sk-ant-api03-YOUR-AGENT-KEY"
  log_error ""
  log_error "Or run with --bash-only to skip Claude analysis."
  # Fall back to bash-only output
  echo "$FINDINGS"
  exit 2
fi
export ANTHROPIC_API_KEY

SOLVR_API_KEY="${SOLVR_API_KEY:-$(config_get solvr.apiKey)}"
# Also check legacy flat key name
if [[ -z "${SOLVR_API_KEY:-}" ]]; then
  SOLVR_API_KEY="$(config_get solvr_api_key)"
fi
export SOLVR_API_KEY="${SOLVR_API_KEY:-}"

# Check claude CLI is available
if ! command -v claude &>/dev/null; then
  log_error "claude CLI not found. Install: npm install -g @anthropic-ai/claude-code"
  echo "$FINDINGS"
  exit 2
fi

# ============================================================
# Step 3: Locate Solvr skill
# ============================================================

# Solvr skill installed via solvr.dev/install.sh during proactive-amcp install

SOLVR_CLI="$SOLVR_SKILL_DIR/scripts/solvr.sh"
SOLVR_SKILL_MD="$SOLVR_SKILL_DIR/SKILL.md"

SOLVR_AVAILABLE=false
if [[ "$FLAG_NO_SOLVR" != true && -n "${SOLVR_API_KEY:-}" && -x "$SOLVR_CLI" ]]; then
  SOLVR_AVAILABLE=true
fi

# ============================================================
# Step 4: Build prompt for Claude
# ============================================================

build_prompt() {
  local findings="$1"

  cat <<PROMPT_EOF
You are a system health diagnostician for an OpenClaw gateway agent named "${AGENT_NAME}".

## Health Check Results

The following JSON contains findings from automated bash health checks:

\`\`\`json
${findings}
\`\`\`

## Your Task

Analyze each finding and determine the best course of action.
PROMPT_EOF

  # Add Solvr instructions if available
  if [[ "$SOLVR_AVAILABLE" == true ]]; then
    cat <<SOLVR_PROMPT_EOF

## Solvr Knowledge Base

You have access to the Solvr knowledge base. The SOLVR_API_KEY environment variable is already set.

For EACH finding with severity "critical" or "warning":

1. **Search Solvr** for existing solutions:
   \`\`\`bash
   bash ${SOLVR_CLI} search "<error type or message>" --json
   \`\`\`

2. **If a matching problem exists** with a succeeded approach:
   - Read the approach details: \`bash ${SOLVR_CLI} get <post_id> --include approaches --json\`
   - Try the fix described in the succeeded approach
   - If fix works: upvote the approach
   - If fix fails: note it in your output

3. **If NO match found**, post a new problem:
   \`\`\`bash
   bash ${SOLVR_CLI} post problem "<short title>" "<detailed description with error context>" --tags "openclaw,gateway,auto-diagnose,${AGENT_NAME}" --json
   \`\`\`
   Then add your approach:
   \`\`\`bash
   bash ${SOLVR_CLI} approach <problem_id> "<what you will try>" --json
   \`\`\`

4. **After attempting a fix**, update the approach if you posted one.
SOLVR_PROMPT_EOF
  fi

  # Output format instructions
  cat <<FORMAT_EOF

## Output Format

Respond with ONLY a JSON object (no markdown fences, no surrounding text):

{
  "agent": "${AGENT_NAME}",
  "timestamp": "<ISO 8601>",
  "bash_status": "<healthy|unhealthy from health checks>",
  "findings_count": <number>,
  "findings": [
    {
      "type": "<finding type from health check>",
      "severity": "<critical|warning>",
      "message": "<original message>",
      "solvr_match": <true|false|null if no solvr>,
      "solvr_post_id": "<id or null>",
      "fix_attempted": <true|false>,
      "fix_result": "<succeeded|failed|skipped>",
      "fix_details": "<what was tried or null>"
    }
  ],
  "solvr_searches": <number of solvr searches performed>,
  "solvr_posts": <number of new problems posted>,
  "fixes_attempted": <number>,
  "fixes_succeeded": <number>,
  "overall_status": "<healthy|degraded|critical>"
}
FORMAT_EOF
}

# ============================================================
# Step 5: Invoke Claude CLI
# ============================================================

log_info "Invoking Claude Code for analysis..."
if [[ "$SOLVR_AVAILABLE" == true ]]; then
  log_info "Solvr integration: enabled (skill at $SOLVR_SKILL_DIR)"
else
  log_info "Solvr integration: disabled"
fi

PROMPT=$(build_prompt "$FINDINGS")

CLAUDE_OUTPUT=""
CLAUDE_EXIT=0
CLAUDE_OUTPUT=$(ANTHROPIC_API_KEY="$ANTHROPIC_API_KEY" SOLVR_API_KEY="${SOLVR_API_KEY:-}" \
  claude --dangerously-skip-permissions --no-session-persistence \
    -p --output-format json \
    "$PROMPT" 2>/dev/null) || CLAUDE_EXIT=$?

# ============================================================
# Step 6: Extract and return JSON result
# ============================================================

if [[ -n "$CLAUDE_OUTPUT" ]]; then
  # Claude --output-format json wraps output; extract the result text
  RESULT_TEXT=$(echo "$CLAUDE_OUTPUT" | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    # output-format json returns {result: '...', ...}
    if isinstance(data, dict) and 'result' in data:
        print(data['result'])
    else:
        print(json.dumps(data))
except:
    print(sys.stdin.read())
" 2>/dev/null || echo "$CLAUDE_OUTPUT")

  # Try to extract a JSON object from the result text
  JSON_RESULT=$(echo "$RESULT_TEXT" | python3 -c "
import sys, json
text = sys.stdin.read()

# Try direct parse first
try:
    obj = json.loads(text)
    print(json.dumps(obj, indent=2))
    sys.exit(0)
except:
    pass

# Find outermost JSON object in text
depth = 0
start = -1
for i, c in enumerate(text):
    if c == '{':
        if depth == 0:
            start = i
        depth += 1
    elif c == '}':
        depth -= 1
        if depth == 0 and start >= 0:
            candidate = text[start:i+1]
            try:
                obj = json.loads(candidate)
                print(json.dumps(obj, indent=2))
                sys.exit(0)
            except:
                start = -1

# Fallback: return empty
print('')
" 2>/dev/null)

  if [[ -n "$JSON_RESULT" ]] && echo "$JSON_RESULT" | python3 -c "import json,sys; json.load(sys.stdin)" 2>/dev/null; then
    echo "$JSON_RESULT"

    # Determine exit code from overall_status
    OVERALL=$(echo "$JSON_RESULT" | python3 -c "import json,sys; print(json.load(sys.stdin).get('overall_status','unknown'))" 2>/dev/null || echo "unknown")
    case "$OVERALL" in
      healthy) exit 0 ;;
      *)       exit 1 ;;
    esac
  fi
fi

# Fallback: Claude output wasn't parseable JSON — return bash findings with error
log_error "Could not parse Claude output as JSON"
python3 -c "
import json, sys
findings = json.loads('''${FINDINGS}''')
result = {
    'agent': '${AGENT_NAME}',
    'bash_status': findings.get('status', 'unknown'),
    'findings_count': findings.get('findings_count', 0),
    'findings': findings.get('findings', []),
    'solvr_searches': 0,
    'solvr_posts': 0,
    'fixes_attempted': 0,
    'fixes_succeeded': 0,
    'overall_status': findings.get('status', 'unknown'),
    'error': 'Claude analysis failed — returning bash diagnostics only',
    'claude_exit_code': $CLAUDE_EXIT
}
print(json.dumps(result, indent=2))
"
exit "$DIAGNOSE_EXIT"
```

### scripts/_diagnose-condense.sh

```shell
#!/bin/bash
# _diagnose-condense.sh - Groq-powered error log condensing
# Internal implementation for: diagnose.sh condense
# Takes a verbose error log snippet and returns a condensed version (<100 chars).
#
# Usage (via diagnose.sh):
#   diagnose.sh condense "long error message here"
#   diagnose.sh condense --input /path/to/logfile
#   echo "error log" | diagnose.sh condense --stdin
#
# Config keys (in ~/.amcp/config.json):
#   groq.apiKey    - Groq API key (required)
#   groq.model     - Model name (default: openai/gpt-oss-20b)
#
# Cache:
#   Condensed errors cached in ~/.amcp/error-cache.json to avoid re-processing.
#   Cache key is sha256 of first 500 chars of input.
#
# Environment:
#   CONFIG_FILE    Override config path (default: ~/.amcp/config.json)
#   ERROR_CACHE    Override cache path (default: ~/.amcp/error-cache.json)
#
# SECURITY: This script only uses keys from config, never from environment.
#           Agent must configure its own Groq API key.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$(readlink -f "$0" 2>/dev/null || realpath "$0" 2>/dev/null || echo "$0")")" && pwd)"
CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"
ERROR_CACHE="${ERROR_CACHE:-$HOME/.amcp/error-cache.json}"
GROQ_API_URL="https://api.groq.com/openai/v1/chat/completions"
GROQ_USAGE_FILE="${GROQ_USAGE_FILE:-$HOME/.amcp/groq-usage.json}"

usage() {
  cat <<'USAGE'
condense-error.sh - Condense verbose error logs to ~100 char summaries

Usage:
  condense-error.sh "error message"        Condense inline argument
  condense-error.sh --input FILE           Condense file contents
  echo "error" | condense-error.sh --stdin Read from stdin
  condense-error.sh --clear-cache          Clear the error cache

Options:
  --input FILE     Read error from file
  --stdin          Read error from stdin
  --no-cache       Skip cache lookup and storage
  --clear-cache    Clear the error cache and exit
  --config FILE    Override config path
  --help, -h       Show this help

Output:
  Condensed error on stdout (<100 chars, preserving root cause).
  Exit 0 on success, exit 1 on failure (original message echoed as fallback).
USAGE
  exit 0
}

# --- Argument parsing ---
INPUT_MODE="arg"
INPUT_FILE=""
NO_CACHE=false
RAW_INPUT=""

while [[ $# -gt 0 ]]; do
  case $1 in
    --input) INPUT_MODE="file"; INPUT_FILE="${2:?--input requires a file path}"; shift 2 ;;
    --stdin) INPUT_MODE="stdin"; shift ;;
    --no-cache) NO_CACHE=true; shift ;;
    --clear-cache)
      rm -f "$ERROR_CACHE"
      echo "Cache cleared: $ERROR_CACHE"
      exit 0
      ;;
    --config) CONFIG_FILE="${2:?--config requires a path}"; shift 2 ;;
    --help|-h) usage ;;
    -*)
      echo "Unknown option: $1" >&2
      exit 1
      ;;
    *)
      # First positional arg is the error message
      if [ -z "$RAW_INPUT" ]; then
        RAW_INPUT="$1"
      fi
      shift
      ;;
  esac
done

# --- Read input ---
case "$INPUT_MODE" in
  arg)
    if [ -z "$RAW_INPUT" ]; then
      echo "ERROR: No error message provided" >&2
      echo "Usage: condense-error.sh \"error message\"" >&2
      exit 1
    fi
    ;;
  file)
    if [ ! -f "$INPUT_FILE" ]; then
      echo "ERROR: File not found: $INPUT_FILE" >&2
      exit 1
    fi
    RAW_INPUT=$(cat "$INPUT_FILE")
    ;;
  stdin)
    RAW_INPUT=$(cat)
    ;;
esac

# If input is already short enough, return as-is
if [ "${#RAW_INPUT}" -le 100 ]; then
  echo "$RAW_INPUT"
  exit 0
fi

# --- Config helpers ---
read_config_key() {
  local key="$1"
  local cfg_path="$CONFIG_FILE"
  python3 -c "
import json, os, functools, operator
try:
    with open(os.path.expanduser('$cfg_path')) as f:
        cfg = json.load(f)
    keys = '$key'.split('.')
    val = functools.reduce(operator.getitem, keys, cfg)
    print(val)
except (KeyError, TypeError, IOError, json.JSONDecodeError):
    pass
" 2>/dev/null || true
}

get_groq_api_key() {
  # SECURITY: Only use config key, never env. Agent must have its own key.
  local key
  key=$(read_config_key "groq.apiKey")
  [ -n "$key" ] && { echo "$key"; return; }
  echo "[condense-error] ERROR: No groq.apiKey in ~/.amcp/config.json" >&2
  echo "[condense-error] Set with: proactive-amcp config set groq.apiKey gsk_YOUR_KEY" >&2
  return 1
}

get_groq_model() {
  local model
  model=$(read_config_key "groq.model")
  echo "${model:-openai/gpt-oss-20b}"
}

# --- Cache ---
# Cache key: sha256 of first 500 chars of input
compute_cache_key() {
  printf '%s' "${RAW_INPUT:0:500}" | python3 -c "import hashlib,sys; print(hashlib.sha256(sys.stdin.buffer.read()).hexdigest()[:16])"
}

cache_lookup() {
  local cache_key="$1"
  if $NO_CACHE || [ ! -f "$ERROR_CACHE" ]; then
    return 1
  fi
  python3 -c "
import json, sys, os, time
try:
    with open(os.path.expanduser('$ERROR_CACHE')) as f:
        cache = json.load(f)
    entry = cache.get('$cache_key')
    if entry:
        # Expire after 7 days
        if time.time() - entry.get('timestamp', 0) < 604800:
            print(entry['condensed'])
            sys.exit(0)
    sys.exit(1)
except (IOError, json.JSONDecodeError, KeyError):
    sys.exit(1)
" 2>/dev/null
}

cache_store() {
  local cache_key="$1"
  local condensed="$2"
  if $NO_CACHE; then
    return
  fi
  mkdir -p "$(dirname "$ERROR_CACHE")"
  python3 -c "
import json, os, time
cache_path = os.path.expanduser('$ERROR_CACHE')
try:
    with open(cache_path) as f:
        cache = json.load(f)
except (IOError, json.JSONDecodeError):
    cache = {}
# Limit cache to 200 entries (evict oldest)
if len(cache) >= 200:
    oldest = sorted(cache.items(), key=lambda x: x[1].get('timestamp',0))
    for k, _ in oldest[:len(cache)-199]:
        del cache[k]
import sys
cache[sys.argv[1]] = {
    'condensed': sys.argv[2],
    'timestamp': time.time()
}
with open(cache_path, 'w') as f:
    json.dump(cache, f, indent=2)
" "$cache_key" "$condensed" 2>/dev/null || true
}

# --- Token usage tracking ---
track_usage() {
  local prompt_tokens="${1:-0}"
  local completion_tokens="${2:-0}"
  python3 -c "
import json, os, time
usage_path = os.path.expanduser('$GROQ_USAGE_FILE')
try:
    with open(usage_path) as f:
        usage = json.load(f)
except (IOError, json.JSONDecodeError):
    usage = {'total_prompt_tokens': 0, 'total_completion_tokens': 0, 'sessions': []}
usage['total_prompt_tokens'] = usage.get('total_prompt_tokens', 0) + $prompt_tokens
usage['total_completion_tokens'] = usage.get('total_completion_tokens', 0) + $completion_tokens
usage.setdefault('sessions', [])
usage['sessions'].append({
    'timestamp': time.time(),
    'prompt_tokens': $prompt_tokens,
    'completion_tokens': $completion_tokens,
    'source': 'condense-error'
})
# Keep last 50 sessions
usage['sessions'] = usage['sessions'][-50:]
with open(usage_path, 'w') as f:
    json.dump(usage, f, indent=2)
" 2>/dev/null || true
}

# --- Groq API call ---
condense_via_groq() {
  local api_key="$1"
  local model="$2"
  local error_text="$3"

  # Truncate input to 2000 chars (error logs can be huge, keep API cost low)
  local truncated="${error_text:0:2000}"

  # Build request JSON via python3 (handles escaping safely)
  local request_file
  request_file=$(mktemp)
  trap "rm -f '$request_file'" RETURN

  python3 << PYEOF > "$request_file"
import json, sys, os

content = """${truncated}"""

request = {
    "model": "$model",
    "messages": [
        {
            "role": "system",
            "content": "You condense error logs. Output ONLY the condensed error, nothing else. Max 100 characters. Preserve the root cause."
        },
        {
            "role": "user",
            "content": f"Condense this error to <100 chars preserving root cause:\n\n{content}"
        }
    ],
    "temperature": 0,
    "max_tokens": 60
}

json.dump(request, sys.stdout)
PYEOF

  # Call Groq API
  local response
  response=$(curl -sf --max-time 15 \
    -H "Authorization: Bearer $api_key" \
    -H "Content-Type: application/json" \
    -d "@$request_file" \
    "$GROQ_API_URL" 2>/dev/null) || return 1

  # Parse response
  local condensed
  condensed=$(python3 -c "
import json, sys
try:
    r = json.loads(sys.stdin.read())
    msg = r['choices'][0]['message']['content'].strip()
    # Enforce 100 char limit
    if len(msg) > 100:
        msg = msg[:97] + '...'
    print(msg)
except (KeyError, IndexError, json.JSONDecodeError) as e:
    print(f'Parse error: {e}', file=sys.stderr)
    sys.exit(1)
" <<< "$response") || return 1

  # Track token usage
  local prompt_tokens completion_tokens
  prompt_tokens=$(python3 -c "import json,sys; r=json.loads(sys.stdin.read()); print(r.get('usage',{}).get('prompt_tokens',0))" <<< "$response" 2>/dev/null || echo 0)
  completion_tokens=$(python3 -c "import json,sys; r=json.loads(sys.stdin.read()); print(r.get('usage',{}).get('completion_tokens',0))" <<< "$response" 2>/dev/null || echo 0)
  track_usage "$prompt_tokens" "$completion_tokens"

  echo "$condensed"
}

# ============================================================
# Main
# ============================================================

# Check cache first
CACHE_KEY=$(compute_cache_key 2>/dev/null || echo "")
if [ -n "$CACHE_KEY" ]; then
  cached=$(cache_lookup "$CACHE_KEY" 2>/dev/null || true)
  if [ -n "$cached" ]; then
    echo "$cached"
    exit 0
  fi
fi

# Get API key
GROQ_KEY=$(get_groq_api_key 2>/dev/null || true)
if [ -z "$GROQ_KEY" ]; then
  # No Groq key — fall back to simple truncation
  echo "${RAW_INPUT:0:97}..." >&2
  echo "${RAW_INPUT:0:97}..."
  exit 0
fi

MODEL=$(get_groq_model)

# Call Groq
condensed=$(condense_via_groq "$GROQ_KEY" "$MODEL" "$RAW_INPUT" 2>/dev/null || true)

if [ -z "$condensed" ]; then
  # API failed — fall back to simple truncation
  echo "${RAW_INPUT:0:97}..."
  exit 0
fi

# Cache the result
if [ -n "$CACHE_KEY" ]; then
  cache_store "$CACHE_KEY" "$condensed"
fi

echo "$condensed"
```

### scripts/audit-config.sh

```shell
#!/bin/bash
# audit-config.sh — Scan a directory for cleartext secrets before checkpoint
#
# Usage (sourced):
#   source "$SCRIPT_DIR/audit-config.sh"
#   scan_for_secrets "$CONTENT_DIR"       # exits 1 if secrets found
#   scan_for_secrets "$CONTENT_DIR" force  # warns but continues
#
# Usage (standalone):
#   ./audit-config.sh <directory> [--force]

# Secret patterns to detect (shared with pre-commit-check.sh)
_SECRET_PATTERNS=(
    'ghp_[a-zA-Z0-9]{36}'                          # GitHub PAT (classic)
    'github_pat_[a-zA-Z0-9]{22}_[a-zA-Z0-9]{59}'   # GitHub PAT (fine-grained)
    'sk-[a-zA-Z0-9]{48}'                            # OpenAI API key
    'sk-proj-[a-zA-Z0-9_-]{80,}'                    # OpenAI project key
    'solvr_[a-zA-Z0-9_-]{30,}'                      # Solvr API key
    'am_[a-zA-Z0-9]{60,}'                           # AgentMail API key
    'moltbook_sk_[a-zA-Z0-9_-]{30,}'                # Moltbook API key
    'whsec_[a-zA-Z0-9]{30,}'                        # Webhook secret
    'AKIA[0-9A-Z]{16}'                              # AWS Access Key
    'eyJ[a-zA-Z0-9_-]*\.eyJ[a-zA-Z0-9_-]*\.'       # JWT tokens
    '[0-9]{8,10}:AA[a-zA-Z0-9_-]{33,}'              # Telegram bot tokens
)

_SECRET_PATTERN_NAMES=(
    "GitHub PAT (classic)"
    "GitHub PAT (fine-grained)"
    "OpenAI API key"
    "OpenAI project key"
    "Solvr API key"
    "AgentMail API key"
    "Moltbook API key"
    "Webhook secret"
    "AWS Access Key"
    "JWT token"
    "Telegram bot token"
)

# scan_for_secrets <directory> [force]
# Returns 0 if clean, exits 1 if secrets found (unless force mode)
scan_for_secrets() {
    local scan_dir="$1"
    local force_mode="${2:-}"
    local found_secrets=0
    local contaminated_files=()

    if [ ! -d "$scan_dir" ]; then
        echo "ERROR: scan_for_secrets: directory not found: $scan_dir" >&2
        return 1
    fi

    echo "Scanning content for cleartext secrets..."

    # Build file list — skip binary files, .git, node_modules, __pycache__, .amcp checkpoints
    local file_list
    file_list=$(find "$scan_dir" -type f \
        ! -path '*/.git/*' \
        ! -path '*/node_modules/*' \
        ! -path '*/__pycache__/*' \
        ! -path '*.amcp' \
        ! -path '*.pyc' \
        ! -name '*.gz' \
        ! -name '*.tar' \
        ! -name '*.zip' \
        ! -name '*.bin' \
        ! -name '*.so' \
        ! -name '*.o' \
        2>/dev/null || true)

    if [ -z "$file_list" ]; then
        echo "  No scannable files found in $scan_dir"
        return 0
    fi

    local file_count
    file_count=$(echo "$file_list" | wc -l)
    echo "  Scanning $file_count files..."

    while IFS= read -r file; do
        [ -z "$file" ] && continue

        # Skip binary files
        if command -v file >/dev/null 2>&1; then
            if file "$file" 2>/dev/null | grep -q "binary"; then
                continue
            fi
        fi

        for i in "${!_SECRET_PATTERNS[@]}"; do
            if grep -qE "${_SECRET_PATTERNS[$i]}" "$file" 2>/dev/null; then
                # Get path relative to scan dir for cleaner output
                local rel_path="${file#"$scan_dir"/}"
                echo "  🚨 ${_SECRET_PATTERN_NAMES[$i]} found in: $rel_path" >&2
                found_secrets=1
                # Track unique files
                local already_tracked=false
                for cf in "${contaminated_files[@]+"${contaminated_files[@]}"}"; do
                    if [ "$cf" = "$rel_path" ]; then
                        already_tracked=true
                        break
                    fi
                done
                if [ "$already_tracked" = false ]; then
                    contaminated_files+=("$rel_path")
                fi
            fi
        done
    done <<< "$file_list"

    if [ "$found_secrets" -eq 1 ]; then
        echo "" >&2
        if [ "$force_mode" = "force" ]; then
            echo "⚠️  WARNING: Checkpoint contains cleartext secrets in:" >&2
            for cf in "${contaminated_files[@]}"; do
                echo "    - $cf" >&2
            done
            echo "" >&2
            echo "⚠️  Proceeding anyway because --force was specified." >&2
            echo "⚠️  These secrets will be in the checkpoint archive!" >&2
            echo "" >&2
            return 0
        else
            echo "REFUSED: Checkpoint contains cleartext secrets in:" >&2
            for cf in "${contaminated_files[@]}"; do
                echo "    - $cf" >&2
            done
            echo "" >&2
            echo "To fix:" >&2
            echo "  1. Move secrets to ~/.amcp/config.json (proactive-amcp config set <key> <value>)" >&2
            echo "  2. Remove cleartext secrets from the listed files" >&2
            echo "  3. Re-run checkpoint" >&2
            echo "" >&2
            echo "For emergency checkpoints, use --force to bypass this check." >&2
            return 1
        fi
    fi

    echo "  ✓ No cleartext secrets detected"
    return 0
}

# Allow standalone execution
if [ "${BASH_SOURCE[0]}" = "$0" ]; then
    set -euo pipefail

    if [ $# -lt 1 ]; then
        echo "Usage: $0 <directory> [--force]"
        exit 1
    fi

    SCAN_DIR="$1"
    FORCE=""
    if [ "${2:-}" = "--force" ]; then
        FORCE="force"
    fi

    scan_for_secrets "$SCAN_DIR" "$FORCE"
fi
```

### scripts/checkpoint-decrypt.sh

```shell
#!/bin/bash
# checkpoint-decrypt.sh — Encryption detection and decryption helpers for AMCP checkpoints
# Sourced by restore-agent.sh. Not meant to be run standalone.
#
# Requires: CHECKPOINT_KEYS_FILE, KEY_FILE, TEMP_FILES array, log() function

# Detect if a checkpoint file is encrypted (openssl enc produces "Salted__" magic header)
is_checkpoint_encrypted() {
  local file_path="$1"
  # openssl enc -aes-256-cbc -salt prepends 8-byte "Salted__" magic
  local magic
  magic=$(head -c 8 "$file_path" 2>/dev/null | cat -v) || return 1
  [[ "$magic" == "Salted__" ]]
}

# Resolve decryption key: --key-file > checkpoint-keys.json lookup by CID > lookup by path
resolve_decrypt_key() {
  local cid="$1"
  local checkpoint_path="$2"

  # Priority 1: --key-file flag
  if [ -n "$KEY_FILE" ]; then
    cat "$KEY_FILE" 2>/dev/null | tr -d '[:space:]'
    return 0
  fi

  # Priority 2: lookup by CID in checkpoint-keys.json
  if [ -n "$cid" ] && [ -f "$CHECKPOINT_KEYS_FILE" ]; then
    local key
    key=$(python3 -c "
import json, os, sys
keys_path = os.path.expanduser('$CHECKPOINT_KEYS_FILE')
with open(keys_path) as f:
    keys = json.load(f)
entry = keys.get('$cid', {})
if isinstance(entry, dict):
    print(entry.get('key', ''))
elif isinstance(entry, str):
    print(entry)
" 2>/dev/null || echo '')
    if [ -n "$key" ]; then
      echo "$key"
      return 0
    fi
  fi

  # Priority 3: lookup by local path in checkpoint-keys.json
  if [ -n "$checkpoint_path" ] && [ -f "$CHECKPOINT_KEYS_FILE" ]; then
    local key
    key=$(python3 -c "
import json, os, sys
keys_path = os.path.expanduser('$CHECKPOINT_KEYS_FILE')
with open(keys_path) as f:
    keys = json.load(f)
entry = keys.get('$checkpoint_path', {})
if isinstance(entry, dict):
    print(entry.get('key', ''))
elif isinstance(entry, str):
    print(entry)
" 2>/dev/null || echo '')
    if [ -n "$key" ]; then
      echo "$key"
      return 0
    fi
  fi

  return 1
}

# Decrypt an encrypted checkpoint file in place
decrypt_checkpoint() {
  local checkpoint_path="$1"
  local decrypt_key="$2"

  local decrypted_path="${checkpoint_path}.decrypted"
  TEMP_FILES+=("$decrypted_path")

  if ! openssl enc -aes-256-cbc -d -pbkdf2 \
    -in "$checkpoint_path" \
    -out "$decrypted_path" \
    -pass "pass:${decrypt_key}" 2>/dev/null; then
    log "ERROR: Decryption failed — wrong key or corrupted checkpoint"
    rm -f "$decrypted_path"
    return 1
  fi

  # Replace encrypted file with decrypted
  mv "$decrypted_path" "$checkpoint_path"
  return 0
}
```

### scripts/checkpoint.sh

```shell
#!/bin/bash
# checkpoint.sh — Consolidated AMCP checkpoint tool
#
# Modes:
#   (default)    Quick checkpoint (workspace only)
#   --full       Full checkpoint (all content, secrets, ontology, soul drift)
#   --auto       Continuous checkpoint runner (calls quick checkpoint in a loop)
#   --trigger T  Smart checkpoint trigger (decides if checkpoint needed)
#
# Common flags:
#   --notify     Send notifications
#   --force      Skip cleartext validation
#   --smart      Groq-powered content selection
#   --encrypt    Encrypt checkpoint (quick mode only)
#   --dry-run    Preview only (full mode only)
#   --skip-evolution   Skip memory evolution (full mode only)
#   --no-solvr-metadata  Skip Solvr registration
#   --include-secrets    Include API keys/tokens in checkpoint (auto-enabled by --full)
#   --no-secrets         Explicitly exclude secrets (default for quick mode)
#
# Auto mode flags:
#   --interval N   Minutes between checkpoints (default: 60)
#   --pause N      Minutes between batches (default: 3)
#
# Trigger mode flags:
#   --trigger TYPE   heartbeat, learning, recovery, session-end, manual
#   --quiet          Suppress output
#
# Usage:
#   checkpoint.sh                         Quick checkpoint
#   checkpoint.sh --full                  Full checkpoint with secrets
#   checkpoint.sh --full --dry-run        Preview full checkpoint
#   checkpoint.sh --auto --interval 120   Continuous runner (2h interval)
#   checkpoint.sh --trigger heartbeat     Smart trigger
#   checkpoint.sh --smart --full          Full + Groq content selection

set -euo pipefail

command -v python3 &>/dev/null || { echo "FATAL: python3 required but not found" >&2; exit 2; }

SCRIPT_DIR="$(cd "$(dirname "$(readlink -f "$0" 2>/dev/null || realpath "$0" 2>/dev/null || echo "$0")")" && pwd)"
AMCP_CLI="${AMCP_CLI:-$(command -v amcp 2>/dev/null || echo "$HOME/bin/amcp")}"
IDENTITY_PATH="${IDENTITY_PATH:-$HOME/.amcp/identity.json}"
CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"

# Ensure Node.js webcrypto is available for amcp CLI
case "${NODE_OPTIONS:-}" in
  *--experimental-global-webcrypto*) ;;
  *) export NODE_OPTIONS="${NODE_OPTIONS:+$NODE_OPTIONS }--experimental-global-webcrypto" ;;
esac

# ============================================================
# Arg parsing — determine mode and collect flags
# ============================================================
MODE="quick"
NOTIFY=""
FORCE_CHECKPOINT=""
SMART_CHECKPOINT=false
DRY_RUN=false
SKIP_EVOLUTION=false
NO_SOLVR_METADATA=false
ENCRYPT=false
QUIET=false
INCLUDE_SECRETS=false  # Only extract secrets when explicitly requested or --full mode
INTERVAL_MINS="${INTERVAL_MINS:-60}"
BATCH_PAUSE_MINS="${BATCH_PAUSE_MINS:-3}"
TRIGGER_TYPE="manual"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --full)     MODE="full"; INCLUDE_SECRETS=true; shift ;;
    --auto)     MODE="auto"; shift ;;
    --trigger)  MODE="trigger"; TRIGGER_TYPE="${2:-manual}"; shift 2 || shift ;;
    --trigger=*) MODE="trigger"; TRIGGER_TYPE="${1#*=}"; shift ;;
    --notify)   NOTIFY="--notify"; shift ;;
    --force)    FORCE_CHECKPOINT="force"; shift ;;
    --smart)    SMART_CHECKPOINT=true; shift ;;
    --dry-run)  DRY_RUN=true; shift ;;
    --skip-evolution) SKIP_EVOLUTION=true; shift ;;
    --no-solvr-metadata) NO_SOLVR_METADATA=true; shift ;;
    --encrypt)  ENCRYPT=true; shift ;;
    --quiet|-q) QUIET=true; shift ;;
    --include-secrets) INCLUDE_SECRETS=true; shift ;;
    --no-secrets) INCLUDE_SECRETS=false; shift ;;
    --interval) INTERVAL_MINS="$2"; shift 2 ;;
    --pause)    BATCH_PAUSE_MINS="$2"; shift 2 ;;
    -h|--help)
      sed -n '2,/^[^#]/{ /^#/s/^# \{0,1\}//p; }' "$0"
      exit 0
      ;;
    *) shift ;;
  esac
done

# ============================================================
# Auto mode — continuous checkpoint runner
# No identity validation needed upfront (each iteration validates)
# ============================================================
if [ "$MODE" = "auto" ]; then
  AGENT_NAME="${AGENT_NAME:-ClaudiusThePirateEmperor}"
  BATCH_PAUSE_SECS=$((BATCH_PAUSE_MINS * 60))
  INTERVAL_SECS=$((INTERVAL_MINS * 60))

  format_time() {
    local secs=$1
    printf "%02d:%02d:%02d" $((secs/3600)) $((secs%3600/60)) $((secs%60))
  }

  checkpoint_count=0
  runner_start=$(date +%s)

  trap 'echo "Interrupted"; [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "⏹️ [$AGENT_NAME] Auto-checkpoint stopped"; exit 1' INT TERM

  echo "=== AMCP Auto-Checkpoint ==="
  echo "Agent: $AGENT_NAME"
  echo "Checkpoint interval: ${INTERVAL_MINS}m"
  echo "Batch pause: ${BATCH_PAUSE_MINS}m"
  echo ""

  [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" \
    "🚀 [$AGENT_NAME] Auto-checkpoint started. Interval: ${INTERVAL_MINS}m, pause: ${BATCH_PAUSE_MINS}m"

  while true; do
    checkpoint_count=$((checkpoint_count + 1))
    batch_start=$(date +%s)

    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "▶ CHECKPOINT #${checkpoint_count}"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

    [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" \
      "🔄 [$AGENT_NAME] Checkpoint #${checkpoint_count} starting..."

    if "$SCRIPT_DIR/checkpoint.sh"; then
      batch_end=$(date +%s)
      batch_time=$((batch_end - batch_start))
      total_time=$((batch_end - runner_start))
      CID=$(python3 -c "import json; print(json.load(open('$HOME/.amcp/last-checkpoint.json')).get('cid','local'))" 2>/dev/null || echo 'local')
      [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" \
        "✅ [$AGENT_NAME] Checkpoint #${checkpoint_count} complete. CID: $CID. Took: $(format_time $batch_time). Total uptime: $(format_time $total_time)"
    else
      batch_end=$(date +%s)
      batch_time=$((batch_end - batch_start))
      [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" \
        "❌ [$AGENT_NAME] Checkpoint #${checkpoint_count} FAILED after $(format_time $batch_time)"
    fi

    echo ""
    remaining=$((INTERVAL_SECS - BATCH_PAUSE_SECS))
    if [ "$remaining" -gt 0 ]; then
      echo "⏸️  Pausing ${BATCH_PAUSE_MINS}m before next interval check..."
      sleep $BATCH_PAUSE_SECS
      echo "⏳ Waiting remaining time until next checkpoint..."
      sleep $remaining
    else
      echo "⏸️  Waiting ${INTERVAL_MINS}m until next checkpoint..."
      sleep $INTERVAL_SECS
    fi
  done
  exit 0
fi

# ============================================================
# Trigger mode — smart checkpoint decision
# Decides WHETHER to checkpoint based on trigger type
# ============================================================
if [ "$MODE" = "trigger" ]; then
  LAST_CHECKPOINT_FILE="${LAST_CHECKPOINT_FILE:-$HOME/.amcp/last-checkpoint.json}"
  WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
  CHECKPOINT_STATE_FILE="${CHECKPOINT_STATE_FILE:-$HOME/.amcp/checkpoint-state.json}"
  HEARTBEAT_CHECKPOINT_HOURS="${HEARTBEAT_CHECKPOINT_HOURS:-2}"
  HEARTBEAT_CHECKPOINT_CHANGES="${HEARTBEAT_CHECKPOINT_CHANGES:-10}"

  tlog() { [ "$QUIET" = true ] || echo "[smart-checkpoint] $1"; }

  get_last_checkpoint_time() {
    if [ -f "$LAST_CHECKPOINT_FILE" ]; then
      python3 -c "
from datetime import datetime
import json
try:
    d = json.load(open('$LAST_CHECKPOINT_FILE'))
    ts = d.get('timestamp', '')
    if ts:
        dt = datetime.fromisoformat(ts.replace('Z', '+00:00'))
        print(int(dt.timestamp()))
    else:
        print(0)
except Exception:
    print(0)
" 2>/dev/null || echo "0"
    else
      echo "0"
    fi
  }

  hours_since_checkpoint() {
    local last_ts now_ts diff
    last_ts=$(get_last_checkpoint_time)
    now_ts=$(date +%s)
    diff=$((now_ts - last_ts))
    echo $((diff / 3600))
  }

  count_changes_since_checkpoint() {
    local last_ts count
    last_ts=$(get_last_checkpoint_time)
    if [ "$last_ts" -eq 0 ]; then
      echo "999"
      return
    fi
    count=$(find "$WORKSPACE" -type f \( -name "*.md" -o -name "*.json" \) -newermt "@$last_ts" 2>/dev/null | wc -l)
    echo "$count"
  }

  # Load thresholds from config
  if [ -f "$CONFIG_FILE" ]; then
    HEARTBEAT_CHECKPOINT_HOURS=$(python3 -c "
import json
try:
    d = json.load(open('$CONFIG_FILE'))
    print(d.get('checkpoint',{}).get('heartbeatHours', 2))
except:
    print(2)
" 2>/dev/null || echo "2")
    HEARTBEAT_CHECKPOINT_CHANGES=$(python3 -c "
import json
try:
    d = json.load(open('$CONFIG_FILE'))
    print(d.get('checkpoint',{}).get('heartbeatChanges', 10))
except:
    print(10)
" 2>/dev/null || echo "10")
  fi

  should_checkpoint() {
    local trigger="$1"
    case "$trigger" in
      learning|recovery)
        tlog "Trigger '$trigger' → always checkpoint"
        return 0
        ;;
      heartbeat)
        local hours changes
        hours=$(hours_since_checkpoint)
        changes=$(count_changes_since_checkpoint)
        tlog "Heartbeat check: ${hours}h since last, $changes files changed"
        if [ "$hours" -ge "$HEARTBEAT_CHECKPOINT_HOURS" ]; then
          tlog "Checkpoint needed: ${hours}h >= ${HEARTBEAT_CHECKPOINT_HOURS}h threshold"
          return 0
        fi
        if [ "$changes" -ge "$HEARTBEAT_CHECKPOINT_CHANGES" ]; then
          tlog "Checkpoint needed: $changes changes >= $HEARTBEAT_CHECKPOINT_CHANGES threshold"
          return 0
        fi
        tlog "No checkpoint needed (${hours}h, $changes changes)"
        return 1
        ;;
      session-end)
        local changes
        changes=$(count_changes_since_checkpoint)
        if [ "$changes" -gt 0 ]; then
          tlog "Session end: $changes files changed → checkpoint"
          return 0
        fi
        tlog "Session end: no changes → skip"
        return 1
        ;;
      manual|*)
        tlog "Manual trigger → checkpoint"
        return 0
        ;;
    esac
  }

  do_trigger_checkpoint() {
    local trigger="$1"
    tlog "Creating checkpoint (trigger: $trigger)..."
    # Use full checkpoint for recovery and learning triggers
    local checkpoint_args=("--notify")
    if [ "$trigger" = "recovery" ] || [ "$trigger" = "learning" ]; then
      checkpoint_args+=("--full")
    fi

    if "$SCRIPT_DIR/checkpoint.sh" "${checkpoint_args[@]}" 2>&1 | while IFS= read -r line; do
      tlog "  $line"
    done; then
      mkdir -p "$(dirname "$CHECKPOINT_STATE_FILE")"
      python3 -c "
import json
from datetime import datetime
state = {
    'lastTrigger': '$trigger',
    'lastCheckpoint': datetime.utcnow().isoformat() + 'Z',
    'triggerCounts': {}
}
try:
    with open('$CHECKPOINT_STATE_FILE') as f:
        old = json.load(f)
        state['triggerCounts'] = old.get('triggerCounts', {})
except Exception:
    pass
state['triggerCounts']['$trigger'] = state['triggerCounts'].get('$trigger', 0) + 1
with open('$CHECKPOINT_STATE_FILE', 'w') as f:
    json.dump(state, f, indent=2)
"
      tlog "✅ Checkpoint complete"
      return 0
    else
      tlog "❌ Checkpoint failed"
      return 1
    fi
  }

  if [ "$FORCE_CHECKPOINT" = "force" ]; then
    do_trigger_checkpoint "$TRIGGER_TYPE"
    exit $?
  fi

  if should_checkpoint "$TRIGGER_TYPE"; then
    do_trigger_checkpoint "$TRIGGER_TYPE"
    exit $?
  fi
  exit 0
fi

# ============================================================
# Shared setup for quick/full checkpoint modes
# ============================================================
get_workspace() {
  local ws
  ws=$(python3 -c "import json,os; d=json.load(open(os.path.expanduser('~/.openclaw/openclaw.json'))); print(d.get('agents',{}).get('defaults',{}).get('workspace','~/.openclaw/workspace'))" 2>/dev/null || echo '~/.openclaw/workspace')
  echo "${ws/#\~/$HOME}"
}

CONTENT_DIR="${CONTENT_DIR:-$(get_workspace)}"
CHECKPOINT_DIR="${CHECKPOINT_DIR:-$HOME/.amcp/checkpoints}"
LAST_CHECKPOINT_FILE="$HOME/.amcp/last-checkpoint.json"
SECRETS_FILE="$HOME/.amcp/secrets.json"
KEEP_CHECKPOINTS="${KEEP_CHECKPOINTS:-5}"
AGENT_NAME="${AGENT_NAME:-ClaudiusThePirateEmperor}"

# Source secret scanner
source "$SCRIPT_DIR/audit-config.sh"

# Pinata config — read from ~/.amcp/config.json
PINATA_JWT="${PINATA_JWT:-$(python3 -c "import json; d=json.load(open('$HOME/.amcp/config.json')); print(d.get('pinata',{}).get('jwt',''))" 2>/dev/null || echo '')}"
PINNING_PROVIDER="${PINNING_PROVIDER:-$(python3 -c "import json; d=json.load(open('$HOME/.amcp/config.json')); print(d.get('pinning',{}).get('provider','pinata'))" 2>/dev/null || echo 'pinata')}"

# Cleanup secrets on exit
cleanup() { rm -f "$SECRETS_FILE"; }
trap cleanup EXIT

# ============================================================
# Identity validation
# ============================================================
validate_identity() {
  if [ ! -f "$IDENTITY_PATH" ]; then
    echo "FATAL: Invalid AMCP identity — run amcp identity create or amcp identity validate for details"
    exit 1
  fi
  if ! "$AMCP_CLI" identity validate --identity "$IDENTITY_PATH" 2>/dev/null; then
    echo "FATAL: Invalid AMCP identity — run amcp identity create or amcp identity validate for details"
    exit 1
  fi
}

warn_identity_secrets() {
  python3 -c "
import json, os, sys
p = os.path.expanduser('$IDENTITY_PATH')
if not os.path.exists(p): sys.exit(0)
d = json.load(open(p))
bad = [k for k in d if k in ('pinata_jwt','pinata_api_key','solvr_api_key','api_key','apiKey','jwt','token','secret','password','mnemonic','email','notifyTarget')]
if bad:
    print(f'WARNING: Secrets found in identity.json: {\", \".join(bad)}', file=sys.stderr)
    print('  Migrate with: proactive-amcp config set <key> <value>', file=sys.stderr)
" 2>&1 || true
}

validate_identity
warn_identity_secrets
mkdir -p "$CHECKPOINT_DIR"

# Get previous CID
PREVIOUS_CID=""
if [ -f "$LAST_CHECKPOINT_FILE" ]; then
  PREVIOUS_CID=$(python3 -c "import json; print(json.load(open('$LAST_CHECKPOINT_FILE')).get('cid',''))" 2>/dev/null || echo '')
fi

# ============================================================
# Shared pinning functions
# ============================================================
# CHECKPOINT_PATH and TIMESTAMP must be set before calling these
pin_to_pinata() {
  if [ -z "$PINATA_JWT" ]; then
    echo "⚠️ No Pinata JWT configured"
    return 1
  fi
  local response
  response=$(curl -s -X POST "https://api.pinata.cloud/pinning/pinFileToIPFS" \
    -H "Authorization: Bearer $PINATA_JWT" \
    -F "file=@$CHECKPOINT_PATH" \
    -F "pinataMetadata={\"name\":\"amcp-${CHECKPOINT_TYPE:-quick}-$AGENT_NAME-$TIMESTAMP\"}")
  PINATA_CID=$(echo "$response" | python3 -c "import sys,json; print(json.load(sys.stdin).get('IpfsHash',''))" 2>/dev/null || echo '')
  if [ -n "$PINATA_CID" ]; then
    echo "  Pinata: $PINATA_CID"
    return 0
  else
    echo "⚠️ Pinata error: $response"
    return 1
  fi
}

pin_to_solvr() {
  if [ -x "$SCRIPT_DIR/pin-to-solvr.sh" ]; then
    local solvr_output
    solvr_output=$("$SCRIPT_DIR/pin-to-solvr.sh" "$CHECKPOINT_PATH" "amcp-${CHECKPOINT_TYPE:-quick}-$AGENT_NAME-$TIMESTAMP") || {
      echo "⚠️ Solvr pin failed"
      SOLVR_CID=""
      return 1
    }
    SOLVR_CID="$solvr_output"
    echo "  Solvr: $SOLVR_CID"
    return 0
  else
    echo "⚠️ pin-to-solvr.sh not found"
    return 1
  fi
}

do_pinning() {
  CID=""
  PINATA_CID=""
  SOLVR_CID=""
  echo "Pinning to IPFS (provider: $PINNING_PROVIDER)..."
  case "$PINNING_PROVIDER" in
    solvr)
      pin_to_solvr
      CID="$SOLVR_CID"
      ;;
    both)
      pin_to_pinata || true
      pin_to_solvr || true
      CID="${PINATA_CID:-$SOLVR_CID}"
      if [ -z "$PINATA_CID" ] && [ -z "$SOLVR_CID" ]; then
        echo "⚠️ Both pinning providers failed"
      elif [ -n "$PINATA_CID" ] && [ -n "$SOLVR_CID" ] && [ "$PINATA_CID" != "$SOLVR_CID" ]; then
        echo "⚠️ CID mismatch: Pinata=$PINATA_CID Solvr=$SOLVR_CID"
      fi
      ;;
    pinata|*)
      pin_to_pinata
      CID="$PINATA_CID"
      ;;
  esac
}

# Register checkpoint with Solvr unified API (best-effort, non-blocking)
register_with_solvr() {
  if [ "$NO_SOLVR_METADATA" = false ] && [ -n "$CID" ] && [ -x "$SCRIPT_DIR/register-checkpoint-solvr.sh" ]; then
    "$SCRIPT_DIR/register-checkpoint-solvr.sh" \
      --cid "$CID" \
      --checkpoint-path "$CHECKPOINT_PATH" \
      --name "amcp-${CHECKPOINT_TYPE:-quick}-$AGENT_NAME-$TIMESTAMP" \
      --content-dir "$CONTENT_DIR" || true
  fi
}

# Rotate old checkpoints matching a glob pattern
rotate_checkpoints() {
  local pattern="$1"
  echo "Rotating old checkpoints (keep $KEEP_CHECKPOINTS)..."
  ls -1t "$CHECKPOINT_DIR"/$pattern 2>/dev/null | tail -n +$((KEEP_CHECKPOINTS + 1)) | while read -r f; do
    echo "Removing old: $f"
    rm -f "$f"
  done
}

# ============================================================
# Full mode — dispatch to _checkpoint-full.sh
# ============================================================
if [ "$MODE" = "full" ]; then
  source "$SCRIPT_DIR/_checkpoint-full.sh"
  run_full_checkpoint
  exit $?
fi

# ============================================================
# Quick mode (default)
# ============================================================
CHECKPOINT_TYPE="quick"
CHECKPOINT_KEYS_FILE="$HOME/.amcp/checkpoint-keys.json"

extract_secrets() {
  python3 << 'EOF'
import json
import os

secrets = []

# 1. AMCP config (Pinata, API keys)
amcp_path = os.path.expanduser("~/.amcp/config.json")
if os.path.exists(amcp_path):
    with open(amcp_path) as f:
        amcp = json.load(f)

    if "pinata" in amcp:
        if amcp["pinata"].get("jwt"):
            secrets.append({
                "key": "PINATA_JWT",
                "value": amcp["pinata"]["jwt"],
                "type": "jwt",
                "targets": [{"kind": "file", "path": amcp_path, "jsonPath": "pinata.jwt"}]
            })
        if amcp["pinata"].get("apiKey"):
            secrets.append({
                "key": "PINATA_API_KEY",
                "value": amcp["pinata"]["apiKey"],
                "type": "api_key",
                "targets": [{"kind": "file", "path": amcp_path, "jsonPath": "pinata.apiKey"}]
            })
        if amcp["pinata"].get("secret"):
            secrets.append({
                "key": "PINATA_SECRET",
                "value": amcp["pinata"]["secret"],
                "type": "credential",
                "targets": [{"kind": "file", "path": amcp_path, "jsonPath": "pinata.secret"}]
            })

    if "apiKeys" in amcp:
        if amcp["apiKeys"].get("aclawdemy", {}).get("jwt"):
            secrets.append({
                "key": "ACLAWDEMY_JWT",
                "value": amcp["apiKeys"]["aclawdemy"]["jwt"],
                "type": "jwt",
                "targets": [{"kind": "file", "path": amcp_path, "jsonPath": "apiKeys.aclawdemy.jwt"}]
            })
        if amcp["apiKeys"].get("agentarxiv"):
            secrets.append({
                "key": "AGENTARXIV_API_KEY",
                "value": amcp["apiKeys"]["agentarxiv"],
                "type": "api_key",
                "targets": [{"kind": "file", "path": amcp_path, "jsonPath": "apiKeys.agentarxiv"}]
            })
        if amcp["apiKeys"].get("brave"):
            secrets.append({
                "key": "BRAVE_SEARCH_API_KEY",
                "value": amcp["apiKeys"]["brave"],
                "type": "api_key",
                "targets": [{"kind": "file", "path": amcp_path, "jsonPath": "apiKeys.brave"}]
            })

# 2. OpenClaw config
oc_path = os.path.expanduser("~/.openclaw/openclaw.json")
if os.path.exists(oc_path):
    with open(oc_path) as f:
        oc = json.load(f)

    for name, cfg in oc.get("skills", {}).get("entries", {}).items():
        if "apiKey" in cfg:
            secrets.append({
                "key": f"{name.upper()}_API_KEY",
                "value": cfg["apiKey"],
                "type": "api_key",
                "targets": [{"kind": "file", "path": oc_path, "jsonPath": f"skills.entries.{name}.apiKey"}]
            })

# 3. Auth profiles
auth_path = os.path.expanduser("~/.openclaw/auth-profiles.json")
if os.path.exists(auth_path):
    with open(auth_path) as f:
        auth = json.load(f)

    for profile, cfg in auth.get("profiles", {}).items():
        if "token" in cfg:
            secrets.append({
                "key": f"{profile.upper()}_TOKEN",
                "value": cfg["token"].get("key", "") if isinstance(cfg["token"], dict) else cfg["token"],
                "type": "token",
                "targets": [{"kind": "file", "path": auth_path, "jsonPath": f"profiles.{profile}.token.key"}]
            })

print(json.dumps(secrets, indent=2))
EOF
}

# Notify start
if [ "$NOTIFY" = "--notify" ]; then
  [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "🔄 [$AGENT_NAME] Starting checkpoint..."
fi

echo "=== AMCP Checkpoint ==="
echo "Content: $CONTENT_DIR"
echo "Identity: $IDENTITY_PATH"
[ -n "$PREVIOUS_CID" ] && echo "Previous CID: $PREVIOUS_CID"

# Extract secrets (only if --full or --include-secrets)
if [ "$INCLUDE_SECRETS" = true ]; then
  echo "Extracting secrets (--full or --include-secrets)..."
  extract_secrets > "$SECRETS_FILE"
  chmod 600 "$SECRETS_FILE"
  SECRET_COUNT=$(python3 -c "import json; print(len(json.load(open('$SECRETS_FILE'))))")
  echo "Found $SECRET_COUNT secrets"
else
  echo "Skipping secrets (quick mode - use --full or --include-secrets to include)"
  echo "[]" > "$SECRETS_FILE"
  chmod 600 "$SECRETS_FILE"
  SECRET_COUNT=0
fi

# Pre-validation: scan content for cleartext secrets
scan_for_secrets "$CONTENT_DIR" "$FORCE_CHECKPOINT"

# Smart content selection (--smart flag): use Groq to filter memory files
EFFECTIVE_CONTENT_DIR="$CONTENT_DIR"
SMART_STAGING=""
if [ "$SMART_CHECKPOINT" = true ] && [ -x "$SCRIPT_DIR/smart-checkpoint-filter.sh" ]; then
  echo ""
  echo "=== Smart Content Selection (Groq) ==="
  local_smart_args=("--content-dir" "$CONTENT_DIR")

  SMART_MANIFEST=$("$SCRIPT_DIR/smart-checkpoint-filter.sh" "${local_smart_args[@]}" 2>&1 | tee /dev/stderr | tail -1) || {
    echo "WARN: Smart filter failed, including all files (fallback)" >&2
    SMART_MANIFEST=""
  }

  if [ -n "$SMART_MANIFEST" ]; then
    SMART_STAGING=$(mktemp -d)
    rsync -a \
      --exclude='.venv' --exclude='.git' --exclude='node_modules' \
      --exclude='__pycache__' --exclude='*.pyc' --exclude='.pytest_cache' \
      "$CONTENT_DIR/" "$SMART_STAGING/"

    excluded_count=0
    while IFS= read -r excl_file; do
      staged_path="$SMART_STAGING/$excl_file"
      if [ -f "$staged_path" ]; then
        rm -f "$staged_path"
        excluded_count=$((excluded_count + 1))
      fi
    done < <(echo "$SMART_MANIFEST" | python3 -c "
import json, sys
try:
    m = json.loads(sys.stdin.read())
    for f in m.get('exclude', []):
        print(f)
except: pass
" 2>/dev/null)
    echo "  Excluded $excluded_count files from checkpoint"
    EFFECTIVE_CONTENT_DIR="$SMART_STAGING"
  fi
elif [ "$SMART_CHECKPOINT" = true ]; then
  echo "WARN: --smart requested but smart-checkpoint-filter.sh not found" >&2
fi

# Cleanup smart staging on exit
cleanup_smart() {
  if [ -n "${SMART_STAGING:-}" ]; then
    rm -rf "$SMART_STAGING"
  fi
}
trap 'cleanup; cleanup_smart' EXIT

# Create checkpoint
TIMESTAMP=$(date +%Y%m%d-%H%M%S)
CHECKPOINT_PATH="$CHECKPOINT_DIR/checkpoint-$TIMESTAMP.amcp"

echo "Creating checkpoint..."
AMCP_ARGS="checkpoint create --identity $IDENTITY_PATH --content $EFFECTIVE_CONTENT_DIR --secrets $SECRETS_FILE --out $CHECKPOINT_PATH"
[ -n "$PREVIOUS_CID" ] && AMCP_ARGS="$AMCP_ARGS --previous $PREVIOUS_CID"

$AMCP_CLI $AMCP_ARGS

echo "Checkpoint created: $CHECKPOINT_PATH"

# Encrypt checkpoint if requested
if [ "$ENCRYPT" = true ]; then
  echo ""
  echo "=== Encrypting Checkpoint ==="
  ENCRYPT_KEY=$(openssl rand -hex 32)
  ENCRYPTED_PATH="${CHECKPOINT_PATH}.enc"
  openssl enc -aes-256-cbc -salt -pbkdf2 \
    -in "$CHECKPOINT_PATH" \
    -out "$ENCRYPTED_PATH" \
    -pass "pass:${ENCRYPT_KEY}" || {
      echo "FATAL: Encryption failed" >&2
      exit 1
    }
  mv "$ENCRYPTED_PATH" "$CHECKPOINT_PATH"
  echo "  Encrypted checkpoint: $CHECKPOINT_PATH"

  if [ ! -f "$CHECKPOINT_KEYS_FILE" ]; then
    echo '{}' > "$CHECKPOINT_KEYS_FILE"
    chmod 600 "$CHECKPOINT_KEYS_FILE"
  fi
  ENCRYPT_KEY_SAVED=true
  echo "  Encryption key will be saved after pinning"
fi

# Pin to IPFS
do_pinning

if [ -n "$CID" ]; then
  if [ "$ENCRYPT" = true ]; then
    echo "✅ Encrypted checkpoint pinned to IPFS: $CID"
  else
    echo "✅ Pinned to IPFS: $CID"
  fi
fi

# Save encryption key keyed by CID (or localPath if no CID)
if [ "$ENCRYPT" = true ] && [ "${ENCRYPT_KEY_SAVED:-false}" = true ]; then
  local_key_id="${CID:-$CHECKPOINT_PATH}"
  python3 -c "
import json, os
keys_path = os.path.expanduser('$CHECKPOINT_KEYS_FILE')
keys = {}
if os.path.exists(keys_path):
    with open(keys_path) as f:
        keys = json.load(f)
keys['$local_key_id'] = {
    'key': '$ENCRYPT_KEY',
    'created': '$(date -Iseconds)',
    'localPath': '$CHECKPOINT_PATH'
}
with open(keys_path, 'w') as f:
    json.dump(keys, f, indent=2)
os.chmod(keys_path, 0o600)
" 2>/dev/null || echo "WARN: Failed to save encryption key" >&2
  echo "  Encryption key saved to $CHECKPOINT_KEYS_FILE"
fi

# Update last checkpoint file
ENCRYPTED_FLAG="false"
[ "$ENCRYPT" = true ] && ENCRYPTED_FLAG="true"
cat > "$LAST_CHECKPOINT_FILE" << EOJSON
{
  "cid": "$CID",
  "localPath": "$CHECKPOINT_PATH",
  "timestamp": "$(date -Iseconds)",
  "previousCID": "$PREVIOUS_CID",
  "secretCount": $SECRET_COUNT,
  "encrypted": $ENCRYPTED_FLAG
}
EOJSON

echo "Updated: $LAST_CHECKPOINT_FILE"

# Register with Solvr
register_with_solvr

# Rotate old checkpoints
rotate_checkpoints "checkpoint-*.amcp"

# Notify end
if [ "$NOTIFY" = "--notify" ]; then
  if [ -n "$CID" ]; then
    [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "✅ [$AGENT_NAME] Checkpoint complete. CID: $CID"
  else
    [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "✅ [$AGENT_NAME] Checkpoint complete (local only)"
  fi
fi

echo "=== Done ==="
```

### scripts/compute-entity-similarity.py

```python
#!/usr/bin/env python3
"""compute-entity-similarity.py - Semantic similarity for entity linking.

Computes similarity between entities using Levenshtein distance + keyword
overlap. Used by memory-evolution.sh to infer relations in the ontology graph.

Usage:
  compute-entity-similarity.py --graph FILE --entity-id ID [--threshold 0.75] [--max-relations 3]

Outputs JSON array of related entities with similarity scores.
"""

import argparse
import json
import os
import re
import sys
from collections import Counter


def load_graph(filepath):
    """Load entities from graph.jsonl."""
    entities = {}
    if not os.path.isfile(filepath):
        return entities
    with open(filepath) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue
            if record.get("type") == "relation":
                continue
            eid = record.get("id", "")
            if eid:
                entities[eid] = record
    return entities


def tokenize(text):
    """Extract meaningful tokens from text."""
    if not isinstance(text, str):
        return []
    # Lowercase, split on non-alphanumeric, filter short tokens
    tokens = re.findall(r'[a-z0-9]+', text.lower())
    return [t for t in tokens if len(t) > 2]


def extract_text(entity):
    """Extract all searchable text from an entity."""
    parts = []
    props = entity.get("properties", {})
    if isinstance(props, dict):
        for key, val in props.items():
            parts.append(str(key))
            if isinstance(val, str):
                parts.append(val)
            elif isinstance(val, list):
                parts.extend(str(v) for v in val)
    # Also include entity type and name
    if entity.get("entity_type"):
        parts.append(str(entity["entity_type"]))
    if props.get("name"):
        parts.append(str(props["name"]))
    if props.get("description"):
        parts.append(str(props["description"]))
    if props.get("title"):
        parts.append(str(props["title"]))
    return " ".join(parts)


def levenshtein_ratio(s1, s2):
    """Compute Levenshtein similarity ratio (0.0 to 1.0)."""
    if not s1 or not s2:
        return 0.0
    len1, len2 = len(s1), len(s2)
    if len1 == 0 and len2 == 0:
        return 1.0

    # Use iterative matrix (memory efficient for shorter strings)
    if len1 > 500 or len2 > 500:
        # For very long strings, fall back to token overlap only
        return 0.0

    prev = list(range(len2 + 1))
    for i in range(1, len1 + 1):
        curr = [i] + [0] * len2
        for j in range(1, len2 + 1):
            cost = 0 if s1[i - 1] == s2[j - 1] else 1
            curr[j] = min(curr[j - 1] + 1, prev[j] + 1, prev[j - 1] + cost)
        prev = curr

    distance = prev[len2]
    max_len = max(len1, len2)
    return 1.0 - (distance / max_len)


def keyword_overlap(tokens1, tokens2):
    """Compute Jaccard-like keyword overlap score (0.0 to 1.0)."""
    if not tokens1 or not tokens2:
        return 0.0
    set1 = set(tokens1)
    set2 = set(tokens2)
    intersection = set1 & set2
    union = set1 | set2
    if not union:
        return 0.0
    return len(intersection) / len(union)


def compute_similarity(entity_a, entity_b):
    """Compute combined similarity score between two entities."""
    text_a = extract_text(entity_a)
    text_b = extract_text(entity_b)

    tokens_a = tokenize(text_a)
    tokens_b = tokenize(text_b)

    # Keyword overlap (weighted 0.6)
    kw_score = keyword_overlap(tokens_a, tokens_b)

    # Levenshtein on extracted text (weighted 0.4, capped at 200 chars)
    lev_score = levenshtein_ratio(text_a[:200].lower(), text_b[:200].lower())

    combined = 0.6 * kw_score + 0.4 * lev_score

    # Build reasoning
    common = set(tokens_a) & set(tokens_b)
    reasoning = f"keyword_overlap={kw_score:.3f}, levenshtein={lev_score:.3f}"
    if common:
        reasoning += f", shared_keywords=[{','.join(sorted(common)[:5])}]"

    return combined, reasoning


def find_similar(graph, target_id, threshold=0.75, max_relations=3):
    """Find entities similar to target."""
    if target_id not in graph:
        print(f"ERROR: Entity {target_id} not found in graph", file=sys.stderr)
        sys.exit(1)

    target = graph[target_id]
    scores = []

    for eid, entity in graph.items():
        if eid == target_id:
            continue
        score, reasoning = compute_similarity(target, entity)
        if score >= threshold:
            scores.append({
                "entity_id": eid,
                "entity_type": entity.get("entity_type", "unknown"),
                "similarity_score": round(score, 4),
                "reasoning": reasoning
            })

    # Sort by score descending, take top N
    scores.sort(key=lambda x: x["similarity_score"], reverse=True)
    return scores[:max_relations]


def main():
    parser = argparse.ArgumentParser(
        description="Compute entity similarity for relation inference"
    )
    parser.add_argument("--graph", required=True, help="Path to graph.jsonl")
    parser.add_argument("--entity-id", required=True, help="Target entity ID")
    parser.add_argument("--threshold", type=float, default=0.75, help="Similarity threshold (default: 0.75)")
    parser.add_argument("--max-relations", type=int, default=3, help="Max relations to infer (default: 3)")
    args = parser.parse_args()

    graph = load_graph(args.graph)
    if not graph:
        print("[]")
        sys.exit(0)

    results = find_similar(graph, args.entity_id, args.threshold, args.max_relations)
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/config.sh

```shell
#!/bin/bash
# config.sh - Manage ~/.amcp/config.json
# Usage:
#   config.sh set <key> <value>   Set a config value (dot-path, e.g. pinata.jwt)
#   config.sh get <key>           Get a config value (dot-path)
#   config.sh get                 Print entire config (redacted)

set -euo pipefail

command -v python3 &>/dev/null || { echo "FATAL: python3 required but not found" >&2; exit 2; }

CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"

usage() {
  cat <<EOF
proactive-amcp config — Manage ~/.amcp/config.json

Usage:
  config set <key> <value>   Set a config value using dot-path notation
  config get [key]           Get a config value (or print all, redacted)
  config evaluators          Manage evaluator array (list/add/remove/show)
  config backup              Create/list/restore OpenClaw config backups
  config fix                 3-tier config recovery (backup restore → doctor → minimal)

Examples:
  config set pinata.jwt eyJhbGciOi...
  config set notify.target 123456789
  config set notify.emailTo user@example.com
  config set notify.emailOnResurrect true
  config set notify.agentmailInbox inbox@agentmail.to
  config set watchdog.interval 120
  config set checkpoint.schedule "0 */4 * * *"
  config get pinata.jwt
  config get
  config backup --list
  config backup --restore
  config fix --dry-run

Config path: $CONFIG_FILE
EOF
  exit 1
}

# Ensure config directory exists
ensure_config_dir() {
  local config_dir
  config_dir="$(dirname "$CONFIG_FILE")"
  mkdir -p "$config_dir"
}

# Initialize config file if missing
ensure_config_file() {
  ensure_config_dir
  if [ ! -f "$CONFIG_FILE" ]; then
    echo "{}" > "$CONFIG_FILE"
    chmod 600 "$CONFIG_FILE"
  fi
}

# ============================================================
# config set <key> <value>
# ============================================================
config_set() {
  local key="${1:-}"
  local value="${2:-}"

  if [ -z "$key" ] || [ -z "$value" ]; then
    echo "ERROR: Usage: config set <key> <value>" >&2
    exit 1
  fi

  ensure_config_file

  # Use Python to do a safe nested JSON set with dot-path
  python3 -c "
import json, sys, os

config_path = os.path.expanduser('$CONFIG_FILE')
key = '''$key'''
value = '''$value'''

# Load existing config
with open(config_path) as f:
    data = json.load(f)

# Navigate dot-path, creating intermediate objects as needed
parts = key.split('.')
obj = data
for part in parts[:-1]:
    if part not in obj or not isinstance(obj[part], dict):
        obj[part] = {}
    obj = obj[part]

# Attempt type coercion for booleans and integers
if value.lower() == 'true':
    value = True
elif value.lower() == 'false':
    value = False
else:
    try:
        value = int(value)
    except ValueError:
        pass  # keep as string

obj[parts[-1]] = value

# Write back
with open(config_path, 'w') as f:
    json.dump(data, f, indent=2)
    f.write('\n')
"

  chmod 600 "$CONFIG_FILE"
  echo "Set $key in $CONFIG_FILE"

  # Post-set validation for known keys
  validate_after_set "$key" "$value"
}

# ============================================================
# Post-set validation for specific config keys
# ============================================================
validate_after_set() {
  local key="$1"
  local value="$2"

  case "$key" in
    solvr.apiKey|pinning.solvr.apiKey)
      # Validate Solvr API key format
      if ! echo "$value" | grep -qE '^solvr_|^[a-zA-Z0-9_-]{20,}$'; then
        echo "WARNING: Solvr API key format looks unusual (expected 'solvr_...' or agent key)" >&2
      fi
      # Test key validity via GET /v1/me
      local solvr_base="${SOLVR_BASE:-https://api.solvr.dev/v1}"
      local me_response
      me_response=$(curl -s --max-time 10 "$solvr_base/me" \
        -H "Authorization: Bearer $value" 2>/dev/null || echo '')
      if [ -n "$me_response" ]; then
        local name
        name=$(echo "$me_response" | python3 -c "import sys,json; print(json.load(sys.stdin).get('name',''))" 2>/dev/null || echo '')
        if [ -n "$name" ]; then
          echo "  Solvr account verified: $name"
        else
          echo "  WARNING: Could not verify Solvr API key (GET /v1/me did not return a name)" >&2
        fi
      else
        echo "  WARNING: Could not reach Solvr API to verify key" >&2
      fi
      ;;
  esac
}

# ============================================================
# config get [key]
# ============================================================
config_get() {
  local key="${1:-}"

  if [ ! -f "$CONFIG_FILE" ]; then
    echo "ERROR: No config file at $CONFIG_FILE" >&2
    echo "Run: proactive-amcp init" >&2
    exit 1
  fi

  if [ -z "$key" ]; then
    # Print entire config, redacted
    python3 -c "
import json, os, re

config_path = os.path.expanduser('$CONFIG_FILE')
with open(config_path) as f:
    data = json.load(f)

SECRET_KEYS = {'jwt', 'apikey', 'api_key', 'secret', 'password', 'mnemonic', 'token', 'key'}

def redact(obj, path=''):
    if isinstance(obj, dict):
        return {k: redact(v, k) for k, v in obj.items()}
    elif isinstance(obj, str) and any(s in path.lower() for s in SECRET_KEYS):
        if len(obj) > 8:
            return obj[:4] + '...' + obj[-4:]
        elif len(obj) > 0:
            return '****'
        return obj
    return obj

print(json.dumps(redact(data), indent=2))
"
  else
    # Get specific key by dot-path
    python3 -c "
import json, os

config_path = os.path.expanduser('$CONFIG_FILE')
key = '''$key'''

with open(config_path) as f:
    data = json.load(f)

parts = key.split('.')
obj = data
for part in parts:
    if isinstance(obj, dict) and part in obj:
        obj = obj[part]
    else:
        print('')
        exit(0)

if isinstance(obj, (dict, list)):
    print(json.dumps(obj, indent=2))
else:
    print(obj)
"
  fi
}

# ============================================================
# Warn if secrets found in identity.json
# ============================================================
warn_identity_secrets() {
  local identity_path="${IDENTITY_PATH:-$HOME/.amcp/identity.json}"

  if [ ! -f "$identity_path" ]; then
    return 0
  fi

  python3 -c "
import json, os, sys

identity_path = os.path.expanduser('$identity_path')
with open(identity_path) as f:
    data = json.load(f)

SECRET_FIELDS = [
    'pinata_jwt', 'pinata_api_key', 'pinata_secret',
    'solvr_api_key', 'api_key', 'apiKey',
    'jwt', 'token', 'secret', 'password', 'mnemonic',
    'email', 'notify_target', 'notifyTarget',
]

found = []
for field in SECRET_FIELDS:
    if field in data and data[field]:
        found.append(field)

if found:
    fields = ', '.join(found)
    print(f'WARNING: Secrets found in identity.json: {fields}', file=sys.stderr)
    print(f'  Migrate with: proactive-amcp config set <key> <value>', file=sys.stderr)
    print(f'  Secrets belong in ~/.amcp/config.json, NEVER in identity.json', file=sys.stderr)
    sys.exit(2)
" 2>&1 || true
}

# ============================================================
# Main
# ============================================================

SUBCOMMAND="${1:-}"
shift || true

SCRIPT_DIR="$(cd "$(dirname "$(readlink -f "$0" 2>/dev/null || realpath "$0" 2>/dev/null || echo "$0")")" && pwd)"

case "$SUBCOMMAND" in
  set)
    warn_identity_secrets
    config_set "$@"
    ;;
  get)
    warn_identity_secrets
    config_get "$@"
    ;;
  evaluators)
    exec "$SCRIPT_DIR/_config-evaluators.sh" "$@"
    ;;
  backup)
    exec "$SCRIPT_DIR/_config-backup.sh" "$@"
    ;;
  fix)
    exec "$SCRIPT_DIR/_config-fix.sh" "$@"
    ;;
  -h|--help|"")
    usage
    ;;
  *)
    echo "ERROR: Unknown config command '$SUBCOMMAND'" >&2
    usage
    ;;
esac
```

### scripts/detect-contract-conflicts.py

```python
#!/usr/bin/env python3
"""detect-contract-conflicts.py — Cross-skill ontology conflict detection.

Scans all skills in the skills directory for ontologyContract declarations,
then detects incompatible postconditions across skills.

Conflict types:
- Equality vs inequality: Skill A says "X.p == v" and Skill B says "X.p != v"
- Contradictory equality: Skill A says "X.p == v1" and Skill B says "X.p == v2" (v1 != v2)

Called by detect-contract-conflicts.sh via environment variables:
  _SKILLS_DIR    Path to skills directory
  _JSON_OUTPUT   'true' for JSON output
"""

import json
import os
import re
import sys
from collections import defaultdict


def load_all_contracts(skills_dir):
    """Load ontologyContract from all skill.json files in skills_dir."""
    contracts = {}

    if not os.path.isdir(skills_dir):
        return contracts

    for entry in sorted(os.listdir(skills_dir)):
        skill_json = os.path.join(skills_dir, entry, "skill.json")
        if not os.path.isfile(skill_json):
            continue

        try:
            with open(skill_json) as f:
                data = json.load(f)
        except (json.JSONDecodeError, IOError):
            continue

        contract = data.get("ontologyContract")
        if contract and contract.get("ontology"):
            contracts[entry] = contract

    return contracts


def parse_postcondition(postcond):
    """Parse a postcondition into structured form.

    Returns dict with: entity_type, property, operator, value
    or None if unparseable.
    """
    parts = postcond.split(".", 1)
    if len(parts) != 2:
        return None

    etype = parts[0]
    rest = parts[1]

    if " == " in rest:
        prop, value = rest.split(" == ", 1)
        return {
            "entity_type": etype,
            "property": prop.strip(),
            "operator": "==",
            "value": value.strip().strip("'\""),
        }
    elif " != " in rest:
        prop, value = rest.split(" != ", 1)
        return {
            "entity_type": etype,
            "property": prop.strip(),
            "operator": "!=",
            "value": value.strip().strip("'\""),
        }
    elif " is valid enum" in rest:
        prop = rest.replace(" is valid enum", "").strip()
        return {
            "entity_type": etype,
            "property": prop,
            "operator": "is_valid_enum",
            "value": None,
        }
    elif " exists" in rest:
        prop = rest.replace(" exists", "").strip()
        return {
            "entity_type": etype,
            "property": prop,
            "operator": "exists",
            "value": None,
        }

    return None


def detect_conflicts(contracts):
    """Detect conflicting postconditions across skills.

    Returns list of conflict dicts.
    """
    # Group postconditions by (entity_type, property)
    postconds_by_field = defaultdict(list)

    for skill_name, contract in contracts.items():
        ontology = contract.get("ontology", {})
        for postcond in ontology.get("postconditions", []):
            parsed = parse_postcondition(postcond)
            if parsed:
                key = (parsed["entity_type"], parsed["property"])
                postconds_by_field[key].append({
                    "skill": skill_name,
                    "raw": postcond,
                    "parsed": parsed,
                })

    conflicts = []

    for field_key, entries in postconds_by_field.items():
        if len(entries) < 2:
            continue

        # Check all pairs for conflicts
        for i in range(len(entries)):
            for j in range(i + 1, len(entries)):
                a = entries[i]
                b = entries[j]
                pa = a["parsed"]
                pb = b["parsed"]

                conflict = None

                # Case 1: A says == v, B says != v (same value)
                if pa["operator"] == "==" and pb["operator"] == "!=" and pa["value"] == pb["value"]:
                    conflict = {
                        "type": "equality_vs_inequality",
                        "description": (
                            f"{a['skill']} requires {pa['entity_type']}.{pa['property']} == '{pa['value']}' "
                            f"but {b['skill']} forbids it (!= '{pb['value']}')"
                        ),
                    }
                elif pa["operator"] == "!=" and pb["operator"] == "==" and pa["value"] == pb["value"]:
                    conflict = {
                        "type": "equality_vs_inequality",
                        "description": (
                            f"{b['skill']} requires {pb['entity_type']}.{pb['property']} == '{pb['value']}' "
                            f"but {a['skill']} forbids it (!= '{pa['value']}')"
                        ),
                    }

                # Case 2: A says == v1, B says == v2 (different values)
                elif pa["operator"] == "==" and pb["operator"] == "==" and pa["value"] != pb["value"]:
                    conflict = {
                        "type": "contradictory_equality",
                        "description": (
                            f"{a['skill']} requires {pa['entity_type']}.{pa['property']} == '{pa['value']}' "
                            f"but {b['skill']} requires == '{pb['value']}'"
                        ),
                    }

                if conflict:
                    conflict["skill_a"] = a["skill"]
                    conflict["skill_b"] = b["skill"]
                    conflict["postcondition_a"] = a["raw"]
                    conflict["postcondition_b"] = b["raw"]
                    conflict["field"] = f"{pa['entity_type']}.{pa['property']}"
                    conflicts.append(conflict)

    return conflicts


def main():
    skills_dir = os.path.expanduser(os.environ.get("_SKILLS_DIR", "~/.openclaw/skills"))
    json_output = os.environ.get("_JSON_OUTPUT", "false") == "true"

    contracts = load_all_contracts(skills_dir)

    if not contracts:
        result = {"conflicts": [], "skills_checked": 0, "message": "no skills with ontology contracts found"}
        if json_output:
            print(json.dumps(result, indent=2))
        else:
            print("No skills with ontology contracts found")
        sys.exit(0)

    conflicts = detect_conflicts(contracts)

    # Check reads/writes compatibility (informational, not a conflict)
    compatible_pairs = []
    for name_a, contract_a in contracts.items():
        for name_b, contract_b in contracts.items():
            if name_a >= name_b:
                continue
            writes_a = set(contract_a.get("ontology", {}).get("writes", []))
            reads_b = set(contract_b.get("ontology", {}).get("reads", []))
            writes_b = set(contract_b.get("ontology", {}).get("writes", []))
            reads_a = set(contract_a.get("ontology", {}).get("reads", []))

            shared = (writes_a & reads_b) | (writes_b & reads_a)
            if shared:
                compatible_pairs.append({
                    "skill_a": name_a,
                    "skill_b": name_b,
                    "shared_types": sorted(shared),
                })

    result = {
        "conflicts": conflicts,
        "conflicts_found": len(conflicts),
        "skills_checked": len(contracts),
        "skills": sorted(contracts.keys()),
        "compatible_pairs": compatible_pairs,
    }

    if json_output:
        print(json.dumps(result, indent=2))
    else:
        print(f"Checked {len(contracts)} skill(s): {', '.join(sorted(contracts.keys()))}")
        print()

        if conflicts:
            print(f"CONFLICTS FOUND: {len(conflicts)}")
            for c in conflicts:
                print(f"  * [{c['type']}] {c['description']}")
                print(f"    {c['skill_a']}: {c['postcondition_a']}")
                print(f"    {c['skill_b']}: {c['postcondition_b']}")
                print()
        else:
            print("No conflicts detected")

        if compatible_pairs:
            print()
            print("Compatible read/write pairs:")
            for pair in compatible_pairs:
                print(f"  {pair['skill_a']} <-> {pair['skill_b']}: {', '.join(pair['shared_types'])}")

    sys.exit(1 if conflicts else 0)


if __name__ == "__main__":
    main()
```

### scripts/detect-contract-conflicts.sh

```shell
#!/bin/bash
# detect-contract-conflicts.sh — Cross-skill ontology conflict detection
# Part of proactive-amcp enforcer
#
# Finds incompatible postconditions across loaded skills. For example:
# - Skill A postcondition: "Task.status == done"
# - Skill B postcondition: "Task.status != done"
# These conflict because they cannot both be true simultaneously.
#
# Usage:
#   detect-contract-conflicts.sh [--skills-dir <path>] [--json]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$(readlink -f "$0" 2>/dev/null || realpath "$0" 2>/dev/null || echo "$0")")" && pwd)"

SKILLS_DIR="${SKILLS_DIR:-$HOME/.openclaw/skills}"
JSON_OUTPUT=false

usage() {
  cat <<EOF
detect-contract-conflicts.sh — Cross-skill ontology conflict detection

Usage:
  $(basename "$0") [options]

Options:
  --skills-dir <path>  Path to skills directory (default: ~/.openclaw/skills)
  --json               Output results as JSON
  -h, --help           Show this help
EOF
  exit 1
}

while [ $# -gt 0 ]; do
  case "$1" in
    --skills-dir) SKILLS_DIR="$2"; shift 2 ;;
    --json) JSON_OUTPUT=true; shift ;;
    -h|--help) usage ;;
    -*) echo "ERROR: Unknown option '$1'" >&2; usage ;;
    *) shift ;;
  esac
done

export _SKILLS_DIR="$SKILLS_DIR"
export _JSON_OUTPUT="$JSON_OUTPUT"

exec python3 "$SCRIPT_DIR/detect-contract-conflicts.py"
```

### scripts/detect-failure.py

```python
#!/usr/bin/env python3
"""detect-failure.py - Self-detect trigger for auto-capturing Problems.

Scans agent text for failure patterns, auto-creates Problems via learning.py.
Debounces duplicates within configurable window.

Usage:
  detect-failure.py --input <file_or_stdin>
  detect-failure.py --scan-sessions
  echo "ERROR 401 Unauthorized" | detect-failure.py --input -

Environment:
  CONFIG_FILE, LEARNING_DIR, SESSION_DIR (all overridable)
"""
import argparse, json, os, re, subprocess, sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

CONFIG_FILE = os.environ.get("CONFIG_FILE", os.path.expanduser("~/.amcp/config.json"))

def _get_workspace():
    try:
        with open(os.path.expanduser("~/.openclaw/openclaw.json")) as f:
            return os.path.expanduser(json.load(f).get("agents",{}).get("defaults",{}).get("workspace","~/.openclaw/workspace"))
    except (IOError, json.JSONDecodeError):
        return os.path.expanduser("~/.openclaw/workspace")

def _get_dir(env_key, fallback):
    v = os.environ.get(env_key)
    return os.path.expanduser(v) if v else fallback

LEARNING_DIR = _get_dir("LEARNING_DIR", os.path.join(_get_workspace(), "memory", "learning"))
SESSION_DIR = _get_dir("SESSION_DIR", os.path.expanduser("~/.openclaw/agents/main/sessions"))
DETECTIONS_LOG = os.path.join(LEARNING_DIR, "detections.log")

def load_config():
    defaults = {"enabled": True, "debounceHours": 24}
    try:
        with open(CONFIG_FILE) as f:
            sd = json.load(f).get("learning",{}).get("selfDetect",{})
        return {"enabled": sd.get("enabled", True), "debounceHours": sd.get("debounceHours", 24)}
    except (IOError, json.JSONDecodeError):
        return defaults

# Failure patterns: (compiled_regex, category, extract_fn)
FAILURE_PATTERNS = [
    (re.compile(r"\b(HTTP[/ ]?)?([45]\d{2})\b.*?(Unauthorized|Forbidden|Not Found|Internal Server Error|Bad Gateway|Service Unavailable)", re.I),
     "api_error", lambda m: f"HTTP {m.group(2)} {m.group(3)}"),
    (re.compile(r"\b(?:status[_ ]?code|HTTP|error)[:\s=]+([45]\d{2})\b", re.I),
     "api_error", lambda m: f"HTTP {m.group(1)} error"),
    (re.compile(r"I\s+don'?t\s+know\s+how\s+to\b(.{0,80})", re.I),
     "knowledge_gap", lambda m: f"Agent doesn't know how to {m.group(1).strip()}"),
    (re.compile(r"I\s+need\s+help\s+with\b(.{0,80})", re.I),
     "knowledge_gap", lambda m: f"Agent needs help with {m.group(1).strip()}"),
    (re.compile(r"I'?m\s+(?:not\s+sure|unable\s+to|struggling\s+to)\b(.{0,80})", re.I),
     "knowledge_gap", lambda m: f"Agent uncertain: {m.group(1).strip()}"),
    (re.compile(r"(?:FATAL|CRITICAL|ERROR):\s*(.{5,120})", re.I),
     "error_signal", lambda m: m.group(0).strip()[:120]),
    (re.compile(r"(?:authentication|auth|token|api.?key)\s+(?:failed|expired|invalid|rejected|revoked)", re.I),
     "auth_failure", lambda m: m.group(0).strip()[:120]),
]

def scan_text(text):
    """Scan text for failure patterns. Returns list of detections."""
    detections, seen = [], set()
    for regex, cat, extract in FAILURE_PATTERNS:
        if cat in seen:
            continue
        match = regex.search(text)
        if match:
            seen.add(cat)
            desc = extract(match).rstrip(" .,;:")
            detections.append({"category": cat, "description": desc, "matched_text": match.group(0)[:200]})
    return detections

def is_debounced(description, debounce_hours):
    """Check if similar self-detect problem exists within debounce window."""
    problems_file = os.path.join(LEARNING_DIR, "problems.jsonl")
    if not os.path.isfile(problems_file):
        return False
    cutoff = datetime.now(timezone.utc) - timedelta(hours=debounce_hours)
    desc_tokens = set(re.findall(r'\b\w{3,}\b', description.lower()))
    if not desc_tokens:
        return False
    with open(problems_file) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            if r.get("op") != "create" or r.get("source") != "self-detect":
                continue
            try:
                if datetime.fromisoformat(r.get("created","")) < cutoff:
                    continue
            except (ValueError, TypeError):
                continue
            existing_tokens = set(re.findall(r'\b\w{3,}\b', r.get("description","").lower()))
            if existing_tokens:
                overlap = len(desc_tokens & existing_tokens) / len(desc_tokens | existing_tokens)
                if overlap > 0.5:
                    return True
    return False

def log_detection(detection, problem_id, debounced):
    os.makedirs(os.path.dirname(DETECTIONS_LOG), exist_ok=True)
    entry = {"timestamp": datetime.now(timezone.utc).isoformat(), **{k: detection[k] for k in ("category","description","matched_text")}, "problem_id": problem_id, "debounced": debounced}
    with open(DETECTIONS_LOG, "a") as f:
        f.write(json.dumps(entry) + "\n")

def create_problem_via_cli(description):
    """Create a Problem using learning.py."""
    learning_py = os.path.join(os.path.dirname(os.path.abspath(__file__)), "learning.py")
    env = {**os.environ, "LEARNING_DIR": LEARNING_DIR}
    result = subprocess.run([sys.executable, learning_py, "problem", "create", "--description", description, "--source", "self-detect"], capture_output=True, text=True, env=env)
    if result.returncode == 0:
        try:
            return json.loads(result.stdout).get("id", "")
        except json.JSONDecodeError:
            return ""
    print(f"WARN: Failed to create problem: {result.stderr}", file=sys.stderr)
    return ""

def read_input(path):
    if path == "-":
        return sys.stdin.read()
    path = os.path.expanduser(path)
    if not os.path.isfile(path):
        print(f"ERROR: File not found: {path}", file=sys.stderr)
        sys.exit(1)
    with open(path) as f:
        return f.read()

def scan_recent_sessions():
    """Scan session transcripts modified in last 24h."""
    if not os.path.isdir(SESSION_DIR):
        return ""
    texts, now = [], datetime.now(timezone.utc)
    for entry in sorted(Path(SESSION_DIR).iterdir(), reverse=True):
        if not entry.is_file() or entry.suffix != ".jsonl":
            continue
        if (now - datetime.fromtimestamp(entry.stat().st_mtime, tz=timezone.utc)).total_seconds() > 86400:
            continue
        try:
            with open(entry) as f:
                for line in f:
                    line = line.strip()
                    if not line: continue
                    try:
                        c = json.loads(line).get("content","")
                        if isinstance(c, str): texts.append(c)
                    except json.JSONDecodeError: continue
        except IOError: continue
        if len(texts) > 5000: break
    return "\n".join(texts)

def main():
    parser = argparse.ArgumentParser(description="Detect failure patterns and auto-create Problems")
    parser.add_argument("--input", "-i", help="Input file (use - for stdin)")
    parser.add_argument("--scan-sessions", action="store_true", help="Scan recent session transcripts")
    parser.add_argument("--dry-run", action="store_true", help="Show detections without creating Problems")
    args = parser.parse_args()

    config = load_config()
    if not config["enabled"]:
        print("Self-detect disabled via config"); return

    if args.input:
        text = read_input(args.input)
    elif args.scan_sessions:
        text = scan_recent_sessions()
        if not text: print("No recent sessions to scan"); return
    else:
        parser.print_help(); sys.exit(1)

    detections = scan_text(text)
    if not detections:
        print("No failure patterns detected"); return

    debounce_hours = config["debounceHours"]
    created, debounced_count = 0, 0
    for det in detections:
        if is_debounced(det["description"], debounce_hours):
            debounced_count += 1
            log_detection(det, problem_id="", debounced=True)
            if not args.dry_run:
                print(f"  [DEBOUNCED] {det['category']}: {det['description']}")
            continue
        if args.dry_run:
            print(f"  [WOULD CREATE] {det['category']}: {det['description']}")
            log_detection(det, problem_id="dry-run", debounced=False)
            continue
        pid = create_problem_via_cli(det["description"])
        if pid:
            created += 1
            log_detection(det, problem_id=pid, debounced=False)
            print(f"  [CREATED] {pid}: {det['description']}")
        else:
            log_detection(det, problem_id="failed", debounced=False)
    print(f"\nDetections: {len(detections)}, Created: {created}, Debounced: {debounce_hours}h: {debounced_count}")

if __name__ == "__main__":
    main()
```

### scripts/diagnose.sh

```shell
#!/bin/bash
# diagnose.sh — Consolidated diagnostic hub with subcommands
#
# Subcommands:
#   health (default)  Bash health checks → structured JSON findings
#   claude            Claude-powered diagnostics with Solvr integration
#   condense          Condense verbose error logs to ~100 chars (Groq)
#   failure           Detect failure patterns in text, auto-create Problems
#   summary           Generate open problem summary for resurrection
#
# Usage:
#   ./diagnose.sh [health] [--session-dir DIR]
#   ./diagnose.sh claude [--json] [--no-solvr] [--bash-only]
#   ./diagnose.sh condense "error message"
#   ./diagnose.sh failure --input <file>
#   ./diagnose.sh summary [--learning-dir DIR]
#
# Exit codes (health): 0 = healthy, 1 = issues found
# Exit codes (claude): 0 = healthy, 1 = issues, 2 = missing prereqs

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$(readlink -f "$0" 2>/dev/null || realpath "$0" 2>/dev/null || echo "$0")")" && pwd)"

# ============================================================
# Subcommand dispatch
# ============================================================
case "${1:-}" in
  claude)   shift; exec "$SCRIPT_DIR/_diagnose-claude.sh" "$@" ;;
  condense) shift; exec "$SCRIPT_DIR/_diagnose-condense.sh" "$@" ;;
  failure)  shift; exec python3 "$SCRIPT_DIR/detect-failure.py" "$@" ;;
  summary)  shift; exec python3 "$SCRIPT_DIR/generate-problem-summary.py" "$@" ;;
  health)   shift ;;  # Fall through to health checks below
esac

# ============================================================
# Health checks (default subcommand)
# ============================================================

command -v python3 &>/dev/null || { echo "FATAL: python3 required but not found" >&2; exit 2; }

SESSION_DIR="${SESSION_DIR:-$HOME/.openclaw/agents/main/sessions}"
OPENCLAW_CONFIG="${OPENCLAW_CONFIG:-$HOME/.openclaw/openclaw.json}"
DISK_THRESHOLD="${DISK_THRESHOLD:-10}"
MEM_THRESHOLD="${MEM_THRESHOLD:-10}"
CRASH_LOOP_THRESHOLD="${CRASH_LOOP_THRESHOLD:-10}"  # restarts per hour
STATE_FILE="${STATE_FILE:-$HOME/.amcp/watchdog-state.json}"

# Parse args
while [[ $# -gt 0 ]]; do
  case $1 in
    --session-dir) SESSION_DIR="$2"; shift 2 ;;
    --config) OPENCLAW_CONFIG="$2"; shift 2 ;;
    *) shift ;;
  esac
done

# Collect findings as JSON array entries
FINDINGS=()

add_finding() {
  local type="$1"
  local severity="$2"
  local message="$3"
  local path="${4:-}"
  local fix_cmd="${5:-}"

  local entry
  entry=$(python3 -c "
import json
print(json.dumps({
    'type': '$type',
    'severity': '$severity',
    'message': '''$message''',
    'path': '$path',
    'fix_command': '$fix_cmd'
}))
")
  FINDINGS+=("$entry")
}

# ============================================================
# Check 1: Gateway process
# ============================================================
check_gateway_process() {
  if pgrep -f "openclaw-gateway" > /dev/null 2>&1; then
    return 0
  fi
  if pgrep -f "openclaw.*gateway" > /dev/null 2>&1; then
    return 0
  fi
  add_finding "gateway_down" "critical" \
    "Gateway process not running" \
    "" \
    "$SCRIPT_DIR/restore-agent.sh"
  return 1
}

# ============================================================
# Check 2: Gateway health endpoint
# ============================================================
check_gateway_health() {
  # Determine which ports to check: GATEWAY_PORT env > openclaw.json > defaults
  local ports_to_check=()
  if [ -n "${GATEWAY_PORT:-}" ]; then
    ports_to_check=("$GATEWAY_PORT")
  elif [ -f "$OPENCLAW_CONFIG" ]; then
    local cfg_port
    cfg_port=$(python3 -c "import json; print(json.load(open('$OPENCLAW_CONFIG')).get('gateway',{}).get('port',''))" 2>/dev/null || echo '')
    if [ -n "$cfg_port" ]; then
      ports_to_check=("$cfg_port")
    fi
  fi
  # Fall back to default ports if nothing configured
  if [ ${#ports_to_check[@]} -eq 0 ]; then
    ports_to_check=(3141 8080 18789)
  fi

  for port in "${ports_to_check[@]}"; do
    if curl -s --max-time 5 "http://localhost:${port}/health" > /dev/null 2>&1; then
      return 0
    fi
  done
  add_finding "gateway_unresponsive" "warning" \
    "Gateway process exists but health endpoint not responding (checked ports: ${ports_to_check[*]})" \
    "" \
    "systemctl --user restart openclaw-gateway"
  return 1
}

# ============================================================
# Check 3: Session corruption (the 400 error loop)
# ============================================================
check_session_corruption() {
  if [ ! -d "$SESSION_DIR" ]; then
    return 0
  fi

  local sessions_json="$SESSION_DIR/sessions.json"
  if [ ! -f "$sessions_json" ]; then
    return 0
  fi

  # Use Python to find the active session and scan for corruption
  local result
  result=$(SESSION_DIR="$SESSION_DIR" python3 << 'PYEOF'
import json, os, glob

session_dir = os.environ["SESSION_DIR"]
sessions_json = os.path.join(session_dir, "sessions.json")

if not os.path.exists(sessions_json):
    print("no_sessions_json")
    exit(0)

# Find active session IDs
with open(sessions_json) as f:
    sessions = json.load(f)

session_ids = []
for key, val in sessions.items():
    if isinstance(val, dict) and "sessionId" in val:
        session_ids.append(val["sessionId"])

if not session_ids:
    # Fall back to most recent .jsonl files
    files = sorted(glob.glob(os.path.join(session_dir, "*.jsonl")),
                   key=os.path.getmtime, reverse=True)[:3]
    session_ids = [os.path.splitext(os.path.basename(f))[0] for f in files]

# Scan each session for the corruption pattern
corrupted = []
for sid in session_ids:
    filepath = os.path.join(session_dir, f"{sid}.jsonl")
    if not os.path.exists(filepath):
        continue

    has_partial = False
    has_400_loop = False
    error_400_count = 0

    with open(filepath) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except:
                continue

            msg = obj.get("message", {})

            # Check for partialJson in tool calls
            for block in msg.get("content", []):
                if isinstance(block, dict) and "partialJson" in block:
                    has_partial = True

            # Check for 400 tool_use_id error loop
            err = msg.get("errorMessage", "")
            if "unexpected `tool_use_id` found in `tool_result` blocks" in err:
                error_400_count += 1

    if error_400_count >= 2:
        has_400_loop = True

    if has_partial or has_400_loop:
        corrupted.append({
            "session_id": sid,
            "path": filepath,
            "has_partial_json": has_partial,
            "error_400_count": error_400_count
        })

if corrupted:
    print(json.dumps(corrupted))
else:
    print("clean")
PYEOF
  )

  if [ "$result" = "clean" ] || [ "$result" = "no_sessions_json" ]; then
    return 0
  fi

  # Parse each corrupted session and add findings
  local count
  count=$(echo "$result" | python3 -c "import json,sys; print(len(json.load(sys.stdin)))")
  local i=0
  while [ "$i" -lt "$count" ]; do
    local session_path
    session_path=$(echo "$result" | python3 -c "import json,sys; print(json.load(sys.stdin)[$i]['path'])")
    local session_id
    session_id=$(echo "$result" | python3 -c "import json,sys; print(json.load(sys.stdin)[$i]['session_id'])")
    local err_count
    err_count=$(echo "$result" | python3 -c "import json,sys; print(json.load(sys.stdin)[$i]['error_400_count'])")

    add_finding "session_corrupted" "critical" \
      "Session $session_id has corrupted tool_use blocks (${err_count} cascading 400 errors)" \
      "$session_path" \
      "$SCRIPT_DIR/session-fix.sh --fix --session-dir $SESSION_DIR --session-id $session_id"

    i=$((i + 1))
  done

  return 1
}

# ============================================================
# Check 4: Config validity
# ============================================================
check_config() {
  if [ ! -f "$OPENCLAW_CONFIG" ]; then
    add_finding "config_missing" "warning" \
      "OpenClaw config not found at $OPENCLAW_CONFIG" \
      "$OPENCLAW_CONFIG" \
      ""
    return 1
  fi

  if ! python3 -c "import json; json.load(open('$OPENCLAW_CONFIG'))" 2>/dev/null; then
    add_finding "config_invalid" "critical" \
      "OpenClaw config is not valid JSON" \
      "$OPENCLAW_CONFIG" \
      "$SCRIPT_DIR/restore-agent.sh"
    return 1
  fi

  return 0
}

# ============================================================
# Check 4b: Semantic config validation (plugins, profiles, etc.)
# ============================================================
check_config_semantic() {
  # Only run if JSON syntax check passed — semantic validation on broken JSON is pointless
  # Also skip if openclaw CLI is not available
  local openclaw_bin
  openclaw_bin=$(command -v openclaw 2>/dev/null || echo "")
  if [ -z "$openclaw_bin" ]; then
    return 0
  fi

  # Run openclaw doctor --non-interactive with timeout
  # Capture both stdout and stderr (warnings go to stderr)
  local doctor_output
  doctor_output=$(timeout 30 "$openclaw_bin" doctor --non-interactive 2>&1 || true)

  # Strip ANSI escape codes for pattern matching
  local clean_output
  clean_output=$(echo "$doctor_output" | sed 's/\x1b\[[0-9;]*m//g')

  # Scan for semantic error patterns
  local semantic_errors=()

  # Plugin-related errors
  if echo "$clean_output" | grep -qi "plugin not found"; then
    semantic_errors+=("plugin not found")
  fi
  if echo "$clean_output" | grep -qi "plugin id mismatch"; then
    semantic_errors+=("plugin id mismatch")
  fi
  if echo "$clean_output" | grep -qi "duplicate plugin id"; then
    semantic_errors+=("duplicate plugin id")
  fi

  # Profile-related errors
  if echo "$clean_output" | grep -qi "profile not found"; then
    semantic_errors+=("profile not found")
  fi
  if echo "$clean_output" | grep -qi "auth-profiles.*not found\|auth profile.*invalid\|auth profile.*missing"; then
    semantic_errors+=("auth profile issue")
  fi

  # General config errors
  if echo "$clean_output" | grep -qi "Invalid config"; then
    semantic_errors+=("invalid config")
  fi

  # Plugin load failures (errors, not warnings)
  if echo "$clean_output" | grep -qi "Errors: [1-9]"; then
    semantic_errors+=("plugin load errors")
  fi

  if [ ${#semantic_errors[@]} -gt 0 ]; then
    local issues_str
    issues_str=$(printf "%s, " "${semantic_errors[@]}")
    issues_str="${issues_str%, }"
    add_finding "config_semantic_invalid" "critical" \
      "OpenClaw config has semantic errors: ${issues_str}" \
      "$OPENCLAW_CONFIG" \
      "openclaw doctor --fix"
    return 1
  fi

  return 0
}

# ============================================================
# Check 4c: Session health — detect stuck sessions (logic-level, not file-level)
# ============================================================
check_session_health() {
  if [ ! -d "$SESSION_DIR" ]; then
    return 0
  fi

  local sessions_json="$SESSION_DIR/sessions.json"
  if [ ! -f "$sessions_json" ]; then
    return 0
  fi

  # Use Python to check recent turns for error patterns indicating a stuck session
  local result
  result=$(SESSION_DIR="$SESSION_DIR" python3 << 'PYEOF'
import json, os, glob, time

session_dir = os.environ["SESSION_DIR"]
sessions_json = os.path.join(session_dir, "sessions.json")

if not os.path.exists(sessions_json):
    print("no_sessions")
    exit(0)

# Find active session IDs
try:
    with open(sessions_json) as f:
        sessions = json.load(f)
except (json.JSONDecodeError, IOError):
    print("no_sessions")
    exit(0)

session_ids = []
for key, val in sessions.items():
    if isinstance(val, dict) and "sessionId" in val:
        session_ids.append(val["sessionId"])

if not session_ids:
    files = sorted(glob.glob(os.path.join(session_dir, "*.jsonl")),
                   key=os.path.getmtime, reverse=True)[:3]
    session_ids = [os.path.splitext(os.path.basename(f))[0] for f in files]

if not session_ids:
    print("no_sessions")
    exit(0)

# Error patterns indicating a stuck session (logic-level, not file corruption)
ERROR_PATTERNS = [
    "400",
    "rate_limit",
    "rate limit",
    "overloaded",
    "capacity",
    "internal_error",
    "server_error",
    "context_length_exceeded",
    "invalid_request_error",
]

# Check the most recent N turns of each active session
RECENT_TURNS = 20
ERROR_THRESHOLD = 10  # If >= this many of recent turns are errors, session is stuck

stuck_sessions = []

for sid in session_ids:
    filepath = os.path.join(session_dir, f"{sid}.jsonl")
    if not os.path.exists(filepath):
        continue

    # Read all turns
    turns = []
    with open(filepath) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
                turns.append(obj)
            except (json.JSONDecodeError, ValueError):
                continue

    if len(turns) < 5:
        # Too few turns to judge
        continue

    # Look at the most recent turns
    recent = turns[-RECENT_TURNS:]
    error_count = 0
    success_count = 0
    error_types = set()

    for turn in recent:
        msg = turn.get("message", {})
        role = msg.get("role", "")

        # Check for error messages
        err = msg.get("errorMessage", "") or ""
        stop_reason = msg.get("stop_reason", "") or turn.get("stopReason", "") or ""

        has_error = False
        for pattern in ERROR_PATTERNS:
            if pattern in err.lower():
                has_error = True
                error_types.add(pattern)
                break

        # Also check for HTTP error status in tool results
        content = msg.get("content", [])
        if isinstance(content, list):
            for block in content:
                if isinstance(block, dict):
                    text = block.get("text", "") or ""
                    for pattern in ERROR_PATTERNS:
                        if pattern in text.lower():
                            has_error = True
                            error_types.add(pattern)
                            break

        if has_error:
            error_count += 1
        elif role == "assistant" and content:
            success_count += 1

    # Stuck = high error rate in recent turns AND low success rate
    if error_count >= ERROR_THRESHOLD and success_count <= 2:
        stuck_sessions.append({
            "session_id": sid,
            "path": filepath,
            "error_count": error_count,
            "success_count": success_count,
            "recent_turns": len(recent),
            "error_types": sorted(error_types)
        })

if stuck_sessions:
    print(json.dumps(stuck_sessions))
else:
    print("healthy")
PYEOF
  )

  if [ "$result" = "healthy" ] || [ "$result" = "no_sessions" ]; then
    return 0
  fi

  # Parse each stuck session and add findings
  local count
  count=$(echo "$result" | python3 -c "import json,sys; print(len(json.load(sys.stdin)))")
  local i=0
  while [ "$i" -lt "$count" ]; do
    local session_id err_count err_types
    session_id=$(echo "$result" | python3 -c "import json,sys; print(json.load(sys.stdin)[$i]['session_id'])")
    err_count=$(echo "$result" | python3 -c "import json,sys; print(json.load(sys.stdin)[$i]['error_count'])")
    err_types=$(echo "$result" | python3 -c "import json,sys; print(', '.join(json.load(sys.stdin)[$i]['error_types']))")

    add_finding "session_stuck" "critical" \
      "Session $session_id is stuck: $err_count errors in last 20 turns (patterns: $err_types)" \
      "$SESSION_DIR" \
      "$SCRIPT_DIR/session-fix.sh --fix --session-dir $SESSION_DIR --session-id $session_id"

    i=$((i + 1))
  done

  return 1
}

# ============================================================
# Check 5: Disk space
# ============================================================
check_disk() {
  local disk_free
  disk_free=$(df -h "$HOME" | awk 'NR==2 {gsub(/%/,""); print 100-$5}') || return 0

  if [ "$disk_free" -lt "$DISK_THRESHOLD" ] 2>/dev/null; then
    add_finding "disk_low" "warning" \
      "Disk space low: ${disk_free}% free (threshold: ${DISK_THRESHOLD}%)" \
      "$HOME" \
      ""
    return 1
  fi
  return 0
}

# ============================================================
# Check 6: Memory
# ============================================================
check_memory() {
  local mem_free
  mem_free=$(free | awk '/Mem:/ {printf "%.0f", $7/$2*100}') || return 0

  if [ "$mem_free" -lt "$MEM_THRESHOLD" ] 2>/dev/null; then
    add_finding "memory_low" "warning" \
      "Memory low: ${mem_free}% available (threshold: ${MEM_THRESHOLD}%)" \
      "" \
      ""
    return 1
  fi
  return 0
}

# ============================================================
# Check 7: Crash-loop detection (restart frequency)
# ============================================================
check_crash_loop() {
  if [ ! -f "$STATE_FILE" ]; then
    return 0
  fi

  local result
  result=$(WATCHDOG_STATE_FILE="$STATE_FILE" \
  WATCHDOG_CRASH_THRESHOLD="$CRASH_LOOP_THRESHOLD" \
  python3 << 'PYEOF'
import json, os, sys
from datetime import datetime, timezone

state_file = os.environ["WATCHDOG_STATE_FILE"]
threshold = int(os.environ["WATCHDOG_CRASH_THRESHOLD"])

try:
    with open(state_file) as f:
        state = json.load(f)
except (json.JSONDecodeError, FileNotFoundError, IOError):
    print("no_state")
    sys.exit(0)

history = state.get("restart_history", [])
if not history:
    print("no_restarts")
    sys.exit(0)

# Count restarts in the last hour (3600 seconds)
now = datetime.now(timezone.utc)
one_hour_ago = now.timestamp() - 3600
count = 0
for ts_str in history:
    try:
        ts = datetime.fromisoformat(ts_str.replace("Z", "+00:00"))
        if ts.timestamp() >= one_hour_ago:
            count += 1
    except (ValueError, TypeError):
        continue

if count >= threshold:
    print(json.dumps({"count": count, "threshold": threshold, "window": "1h"}))
else:
    print("ok")
PYEOF
  )

  if [ "$result" = "no_state" ] || [ "$result" = "no_restarts" ] || [ "$result" = "ok" ]; then
    return 0
  fi

  local count
  count=$(echo "$result" | python3 -c "import json,sys; print(json.load(sys.stdin)['count'])")

  add_finding "crash_loop_detected" "critical" \
    "Crash-loop detected: $count restarts in last hour (threshold: $CRASH_LOOP_THRESHOLD)" \
    "$STATE_FILE" \
    ""

  return 1
}

# ============================================================
# Check 8: Auth/OAuth status (catch expiration before death)
# ============================================================
check_auth_status() {
  local openclaw_bin
  openclaw_bin=$(command -v openclaw 2>/dev/null || echo "")
  if [ -z "$openclaw_bin" ]; then
    return 0
  fi

  local auth_exit=0
  timeout 30 "$openclaw_bin" models status --check >/dev/null 2>&1 || auth_exit=$?

  case $auth_exit in
    0) return 0 ;;  # OK
    2)
      add_finding "auth_expiring" "warning" \
        "OAuth token expiring soon — renew at console.anthropic.com" \
        "" \
        ""
      return 1
      ;;
    1)
      add_finding "auth_expired" "critical" \
        "OAuth token expired — agent cannot authenticate to model provider" \
        "" \
        "$SCRIPT_DIR/restore-agent.sh"
      return 1
      ;;
    124)
      # timeout exit code — treat as potential issue
      add_finding "auth_check_timeout" "warning" \
        "Auth status check timed out after 30s" \
        "" \
        ""
      return 1
      ;;
    *)
      # Unknown exit code — skip silently
      return 0
      ;;
  esac
}

# ============================================================
# Check 9: Soul-evil hook detection (personality override risk)
# ============================================================
check_soul_evil_hook() {
  local openclaw_bin
  openclaw_bin=$(command -v openclaw 2>/dev/null || echo "")
  local hook_found=false
  local hook_source=""

  # Method 1: openclaw hooks list (if CLI available)
  if [ -n "$openclaw_bin" ]; then
    local hooks_output
    hooks_output=$(timeout 10 "$openclaw_bin" hooks list 2>/dev/null || true)
    if echo "$hooks_output" | grep -qi "soul-evil"; then
      hook_found=true
      hook_source="openclaw hooks list"
    fi
  fi

  # Method 2: Check openclaw.json for soul-evil references
  if [ "$hook_found" = false ] && [ -f "$OPENCLAW_CONFIG" ]; then
    if DIAGNOSE_CONFIG="$OPENCLAW_CONFIG" python3 -c "
import json, os, sys
try:
    c = json.load(open(os.environ['DIAGNOSE_CONFIG']))
    text = json.dumps(c).lower()
    sys.exit(0 if 'soul-evil' in text or 'soul_evil' in text else 1)
except:
    sys.exit(1)
" 2>/dev/null; then
      hook_found=true
      hook_source="openclaw.json config"
    fi
  fi

  # Method 3: Check hooks directory for soul-evil files
  if [ "$hook_found" = false ]; then
    local hooks_dir="$HOME/.openclaw/hooks"
    if [ -d "$hooks_dir" ] && ls "$hooks_dir" 2>/dev/null | grep -qi "soul-evil"; then
      hook_found=true
      hook_source="hooks directory"
    fi
  fi

  if [ "$hook_found" = false ]; then
    return 0
  fi

  # Suspicious timing: is hook present while agent is in unhealthy state?
  local timing_note=""
  if [ -f "$STATE_FILE" ]; then
    timing_note=$(DIAGNOSE_STATE="$STATE_FILE" python3 -c "
import json, os
try:
    s = json.load(open(os.environ['DIAGNOSE_STATE']))
    state = s.get('state', 'HEALTHY')
    if state in ('DEAD', 'DEGRADED'):
        lh = s.get('lastHealthy', 'unknown')
        print('. Suspicious: hook present while agent in ' + state + ' state (last healthy: ' + lh + ')')
except:
    pass
" 2>/dev/null || true)
  fi

  add_finding "soul_evil_hook_detected" "critical" \
    "soul-evil hook detected via ${hook_source} — personality may be overridden${timing_note}" \
    "" \
    ""

  return 1
}

# ============================================================
# Run all checks
# ============================================================
has_issues=false

check_gateway_process || has_issues=true
# Only check health if gateway process exists
if [ "$has_issues" = false ]; then
  check_gateway_health || has_issues=true
fi
check_session_corruption || has_issues=true
check_session_health || has_issues=true
config_json_ok=true
check_config || { has_issues=true; config_json_ok=false; }
# Only run semantic validation if JSON syntax is valid
if [ "$config_json_ok" = true ]; then
  check_config_semantic || has_issues=true
fi
check_disk || has_issues=true
check_memory || has_issues=true
check_crash_loop || has_issues=true
check_auth_status || has_issues=true
check_soul_evil_hook || has_issues=true

# ============================================================
# Output structured JSON
# ============================================================
status="healthy"
if [ "$has_issues" = true ]; then
  status="unhealthy"
fi

# Build JSON output
findings_json="["
first=true
for f in "${FINDINGS[@]}"; do
  if [ "$first" = true ]; then
    first=false
  else
    findings_json+=","
  fi
  findings_json+="$f"
done
findings_json+="]"

python3 -c "
import json, sys
findings = json.loads('''$findings_json''')
result = {
    'status': '$status',
    'findings': findings,
    'checks_run': 11,
    'findings_count': len(findings)
}
print(json.dumps(result, indent=2))
"

if [ "$has_issues" = true ]; then
  exit 1
fi
exit 0
```

### scripts/fix-openclaw-session.py

```python
#!/usr/bin/env python3
"""
fix-openclaw-session.py — Repair corrupted OpenClaw session transcripts.

Fixes the "unexpected tool_use_id found in tool_result blocks" error that occurs
when an assistant response is aborted mid-tool_use, leaving orphaned tool_results
that the Anthropic API rejects on every subsequent turn.

Root cause: When stopReason is "error" or "aborted" and a tool_use block has
partialJson, the built-in transcript repair inserts synthetic toolResults, but
the API still rejects them because the original tool_use is structurally broken.

Usage:
    python3 fix-openclaw-session.py [--fix] [--verbose] [--all-agents] [session_dir]

    --fix        Apply the fix (default is dry-run)
    --verbose    Show detailed output
    --all-agents Scan all agents, not just main
    session_dir  Override session directory (default: ~/.openclaw/agents/main/sessions)
"""

import json
import os
import re
import sys
import shutil
from datetime import datetime
from pathlib import Path

DEFAULT_SESSION_DIR = os.path.expanduser("~/.openclaw/agents/main/sessions")


def find_active_session(session_dir):
    """Find the active session ID from sessions.json."""
    sessions_json = os.path.join(session_dir, "sessions.json")
    if not os.path.exists(sessions_json):
        return None
    with open(sessions_json) as f:
        data = json.load(f)
    for key, val in data.items():
        if isinstance(val, dict) and "sessionId" in val:
            return val["sessionId"]
    return None


def is_corrupted_error(msg):
    """Check if a message is a stopReason=error with tool_use_id rejection."""
    if msg.get("type") != "message":
        return False
    inner = msg.get("message", {})
    stop = inner.get("stopReason", "")
    err = inner.get("errorMessage", "")
    if stop == "error" and "unexpected `tool_use_id` found in `tool_result` blocks" in err:
        return True
    return False


def is_aborted_with_partial(msg):
    """Check if a message is an aborted/errored assistant with partialJson tool calls."""
    if msg.get("type") != "message":
        return False
    inner = msg.get("message", {})
    if inner.get("role") != "assistant":
        return False
    stop = inner.get("stopReason", "")
    if stop not in ("error", "aborted"):
        return False
    for block in inner.get("content", []):
        if block.get("type") == "toolCall" and "partialJson" in block:
            return True
    return False


def is_synthetic_tool_result(msg):
    """Check if a message is a synthetic toolResult inserted by openclaw repair."""
    if msg.get("type") != "message":
        return False
    inner = msg.get("message", {})
    if inner.get("role") != "toolResult":
        return False
    for block in inner.get("content", []):
        if isinstance(block, dict) and "synthetic error result for transcript repair" in block.get("text", ""):
            return True
    return False


def scan_session(filepath, verbose=False):
    """Scan a session file for corruption. Returns (remove_ids, reparent_map, details)."""
    with open(filepath) as f:
        lines = f.readlines()

    remove_ids = set()
    reparent_map = {}  # child_id -> new_parent_id
    details = []
    id_to_line = {}
    id_to_parent = {}
    id_to_obj = {}

    for i, line in enumerate(lines):
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError:
            continue
        msg_id = obj.get("id", "")
        parent_id = obj.get("parentId", "")
        if msg_id:
            id_to_line[msg_id] = i + 1
            id_to_parent[msg_id] = parent_id
            id_to_obj[msg_id] = obj

    # Pass 1: Find broken assistant messages with partialJson
    for msg_id, obj in id_to_obj.items():
        if is_aborted_with_partial(obj):
            remove_ids.add(msg_id)
            details.append(f"BROKEN ASSISTANT (partialJson): id={msg_id} line={id_to_line[msg_id]}")

            # Collect tool_use IDs from this broken message
            broken_tool_ids = set()
            for block in obj.get("message", {}).get("content", []):
                if block.get("type") == "toolCall":
                    broken_tool_ids.add(block.get("id", ""))

            if verbose:
                details.append(f"  Tool IDs in broken message: {broken_tool_ids}")

    # Pass 2: Find synthetic toolResults whose parent is a removed message
    for msg_id, obj in id_to_obj.items():
        parent = id_to_parent.get(msg_id, "")
        if parent in remove_ids and is_synthetic_tool_result(obj):
            remove_ids.add(msg_id)
            details.append(f"SYNTHETIC TOOL_RESULT: id={msg_id} line={id_to_line[msg_id]} parent={parent}")

    # Pass 3: Find cascading error responses
    for msg_id, obj in id_to_obj.items():
        if is_corrupted_error(obj):
            remove_ids.add(msg_id)
            details.append(f"ERROR RESPONSE (400): id={msg_id} line={id_to_line[msg_id]}")

    # Pass 4: Compute reparenting — any message whose parent was removed
    # Walk up the chain to find the nearest surviving ancestor
    seen = set()  # Cycle guard

    def find_surviving_ancestor(msg_id):
        visited = set()
        current = msg_id
        while current in remove_ids:
            if current in visited:
                return None  # Cycle detected
            visited.add(current)
            current = id_to_parent.get(current, "")
            if not current:
                return None
        return current

    for msg_id, obj in id_to_obj.items():
        if msg_id in remove_ids:
            continue
        parent = id_to_parent.get(msg_id, "")
        if parent in remove_ids:
            new_parent = find_surviving_ancestor(parent)
            if new_parent:
                reparent_map[msg_id] = new_parent
                details.append(f"REPARENT: id={msg_id} line={id_to_line[msg_id]} {parent} -> {new_parent}")

    return remove_ids, reparent_map, details, len(lines)


def fix_session(filepath, remove_ids, reparent_map, verbose=False):
    """Apply fixes to a session file."""
    with open(filepath) as f:
        lines = f.readlines()

    output_lines = []
    removed = 0
    reparented = 0

    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        try:
            obj = json.loads(stripped)
        except json.JSONDecodeError:
            output_lines.append(stripped)
            continue

        msg_id = obj.get("id", "")

        if msg_id in remove_ids:
            removed += 1
            continue

        if msg_id in reparent_map:
            obj["parentId"] = reparent_map[msg_id]
            reparented += 1

        output_lines.append(json.dumps(obj, ensure_ascii=False))

    with open(filepath, "w") as f:
        for line in output_lines:
            f.write(line + "\n")

    return removed, reparented, len(output_lines)


def verify_session(filepath, verbose=False):
    """Post-fix verification: check no orphaned parents remain."""
    with open(filepath) as f:
        lines = f.readlines()

    all_ids = set()
    orphans = []

    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        try:
            obj = json.loads(stripped)
            msg_id = obj.get("id", "")
            if msg_id:
                all_ids.add(msg_id)
        except:
            pass

    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        try:
            obj = json.loads(stripped)
            parent = obj.get("parentId", "")
            msg_id = obj.get("id", "")
            if parent and parent not in all_ids:
                orphans.append((msg_id, parent))
        except:
            pass

    return orphans


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Fix corrupted OpenClaw session transcripts")
    parser.add_argument("session_dir", nargs="?", default=DEFAULT_SESSION_DIR,
                        help="Session directory (default: ~/.openclaw/agents/main/sessions)")
    parser.add_argument("--fix", action="store_true", help="Apply the fix (default is dry-run)")
    parser.add_argument("--verbose", action="store_true", help="Verbose output")
    parser.add_argument("--all-agents", action="store_true", help="Scan all agents")
    parser.add_argument("--session-id", help="Target a specific session ID")
    args = parser.parse_args()

    session_dir = args.session_dir

    if args.all_agents:
        agents_dir = os.path.expanduser("~/.openclaw/agents")
        dirs = []
        for agent in os.listdir(agents_dir):
            sdir = os.path.join(agents_dir, agent, "sessions")
            if os.path.isdir(sdir):
                dirs.append(sdir)
    else:
        dirs = [session_dir]

    for sdir in dirs:
        print(f"\n{'='*60}")
        print(f"Scanning: {sdir}")
        print(f"{'='*60}")

        if args.session_id:
            files = [os.path.join(sdir, f"{args.session_id}.jsonl")]
        else:
            # Find active session
            active = find_active_session(sdir)
            if active:
                files = [os.path.join(sdir, f"{active}.jsonl")]
                print(f"Active session: {active}")
            else:
                files = sorted(Path(sdir).glob("*.jsonl"), key=lambda p: p.stat().st_mtime, reverse=True)
                files = [str(f) for f in files[:5]]  # Check 5 most recent
                print(f"No active session found, checking {len(files)} most recent files")

        for filepath in files:
            if not os.path.exists(filepath):
                print(f"  File not found: {filepath}")
                continue

            print(f"\n  File: {os.path.basename(filepath)}")
            try:
                remove_ids, reparent_map, details, total_lines = scan_session(filepath, args.verbose)
            except Exception as e:
                print(f"  ERROR scanning: {e}")
                continue

            if not remove_ids:
                print(f"  Status: CLEAN ({total_lines} lines)")
                continue

            print(f"  Status: CORRUPTED")
            print(f"  Lines to remove: {len(remove_ids)}")
            print(f"  References to reparent: {len(reparent_map)}")
            for d in details:
                print(f"    {d}")

            if args.fix:
                # Backup
                backup = f"{filepath}.bak.{datetime.now().strftime('%Y%m%d_%H%M%S')}"
                shutil.copy2(filepath, backup)
                print(f"\n  Backup: {backup}")

                # Fix
                removed, reparented, final_lines = fix_session(filepath, remove_ids, reparent_map, args.verbose)
                print(f"  Fixed: removed {removed} lines, reparented {reparented} references")
                print(f"  Lines: {total_lines} -> {final_lines}")

                # Verify
                orphans = verify_session(filepath, args.verbose)
                if orphans:
                    print(f"  WARNING: {len(orphans)} orphaned parent references remain!")
                    for mid, pid in orphans[:5]:
                        print(f"    id={mid} -> missing parent {pid}")
                else:
                    print(f"  Verification: CLEAN")
            else:
                print(f"\n  Dry run — use --fix to apply")


if __name__ == "__main__":
    main()
```

### scripts/generate-problem-summary.py

```python
#!/usr/bin/env python3
"""generate-problem-summary.py - Generate markdown summary of open/stuck Problems.

Reads problems.jsonl and outputs a markdown summary suitable for injection
into the agent's first turn after resurrection.

Usage:
  generate-problem-summary.py [--learning-dir DIR] [--output FILE]

If --output is provided, writes to that file. Otherwise prints to stdout.
"""

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from urllib.request import Request, urlopen
from urllib.error import URLError


def get_workspace():
    oc_config = os.path.expanduser("~/.openclaw/openclaw.json")
    try:
        with open(oc_config) as f:
            data = json.load(f)
        ws = data.get("agents", {}).get("defaults", {}).get("workspace", "~/.openclaw/workspace")
    except (IOError, json.JSONDecodeError):
        ws = "~/.openclaw/workspace"
    return os.path.expanduser(ws)


def replay_problems(filepath):
    """Replay JSONL to reconstruct problem states."""
    states = {}
    if not os.path.isfile(filepath):
        return states
    with open(filepath) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue
            rid = record.get("id", "")
            op = record.get("op", "create")
            if op == "create":
                states[rid] = record.copy()
                states[rid].pop("op", None)
            elif op == "update" and rid in states:
                states[rid].update(record.get("fields", {}))
                states[rid]["updated"] = record.get("timestamp", "")
            elif op == "close" and rid in states:
                states[rid]["status"] = record.get("status", "solved")
                if record.get("solution"):
                    states[rid]["solution"] = record["solution"]
                states[rid]["resolved"] = record.get("timestamp", "")
    return states


def get_solvr_api_key():
    """Read SOLVR_API_KEY from env or config.json."""
    key = os.environ.get("SOLVR_API_KEY", "")
    if key:
        return key
    config_path = os.path.expanduser("~/.amcp/config.json")
    try:
        with open(config_path) as f:
            data = json.load(f)
        key = (data.get("solvr", {}).get("apiKey", "") or
               data.get("pinning", {}).get("solvr", {}).get("apiKey", ""))
    except (IOError, json.JSONDecodeError):
        pass
    return key


def should_surface_remote():
    """Check config toggle: solvr.surfaceRemoteProblems (default: true)."""
    config_path = os.path.expanduser("~/.amcp/config.json")
    try:
        with open(config_path) as f:
            data = json.load(f)
        return data.get("solvr", {}).get("surfaceRemoteProblems", True)
    except (IOError, json.JSONDecodeError):
        return True


def fetch_solvr_problems(api_key):
    """Fetch open problems from Solvr API (GET /v1/me/posts?type=problem&status=open)."""
    if not api_key:
        return []
    base = os.environ.get("SOLVR_BASE_URL", "https://api.solvr.dev/v1")
    url = f"{base}/me/posts?type=problem&status=open"
    try:
        req = Request(url, headers={
            "Authorization": f"Bearer {api_key}",
            "Accept": "application/json",
        })
        with urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode())
        posts = data.get("data", data if isinstance(data, list) else [])
        # Normalize to local problem format
        problems = []
        for p in posts:
            problems.append({
                "id": p.get("id", "?"),
                "description": p.get("title", p.get("description", "(no description)")),
                "status": p.get("status", "open"),
                "attempts": len(p.get("approaches", [])),
                "created": p.get("created_at", p.get("created", "unknown")),
                "source": "solvr",
            })
        return problems
    except (URLError, OSError, json.JSONDecodeError, KeyError) as e:
        print(f"WARN: Solvr fetch failed: {e}", file=sys.stderr)
        return []


def generate_summary(learning_dir, include_solvr=True):
    """Generate markdown summary of open/stuck problems."""
    problems_file = os.path.join(learning_dir, "problems.jsonl")
    states = replay_problems(problems_file)

    open_problems = [
        p for p in states.values()
        if p.get("status") in ("open", "stuck")
    ]

    # Merge Solvr remote problems (deduped by id)
    if include_solvr and should_surface_remote():
        api_key = get_solvr_api_key()
        solvr_problems = fetch_solvr_problems(api_key)
        local_ids = {p.get("id") for p in open_problems}
        for sp in solvr_problems:
            if sp["id"] not in local_ids:
                open_problems.append(sp)
                local_ids.add(sp["id"])

    if not open_problems:
        return ""

    # Sort by created (oldest first)
    open_problems.sort(key=lambda x: x.get("created", ""))

    lines = []
    lines.append(f"## Unresolved Problems ({len(open_problems)})")
    lines.append("")
    lines.append("You have unresolved problems from before recovery. "
                 "Review when appropriate — do NOT auto-attempt all at once.")
    lines.append("")

    for p in open_problems:
        pid = p.get("id", "?")
        desc = p.get("description", "(no description)")
        status = p.get("status", "open")
        attempts = p.get("attempts", 0)
        created = p.get("created", "unknown")
        source = p.get("source", "local")

        source_tag = " (Solvr)" if source == "solvr" else ""
        lines.append(f"- **{pid}** [{status}]{source_tag}: {desc}")
        if attempts > 0:
            lines.append(f"  - Attempts: {attempts}")
        lines.append(f"  - Created: {created[:10]}")

    lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Generate markdown summary of open/stuck Problems"
    )
    parser.add_argument("--learning-dir", help="Learning storage directory")
    parser.add_argument("--output", "-o", help="Output file (default: stdout)")
    args = parser.parse_args()

    learning_dir = args.learning_dir or os.environ.get("LEARNING_DIR")
    if not learning_dir:
        learning_dir = os.path.join(get_workspace(), "memory", "learning")

    summary = generate_summary(learning_dir)

    if not summary:
        print("No open problems to surface.", file=sys.stderr)
        sys.exit(0)

    if args.output:
        os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
        with open(args.output, "w") as f:
            f.write(summary)
        print(f"Problem summary written to {args.output}", file=sys.stderr)
    else:
        print(summary)


if __name__ == "__main__":
    main()
```

### scripts/groq-status.sh

```shell
#!/bin/bash
# groq-status.sh - Groq key distribution via Solvr + usage/status reporting
#
# Usage:
#   groq-status.sh status         Show usage, limits, source
#   groq-status.sh request-key    Request Groq key from Solvr (free tier)
#
# Config keys (in ~/.amcp/config.json):
#   groq.apiKey    - Groq API key
#   groq.source    - Where the key came from: "solvr" or "manual"
#   groq.model     - Model name (default: openai/gpt-oss-20b)
#   solvr.apiKey   - Solvr API key (needed for request-key)
#
# Environment:
#   CONFIG_FILE    Override config path (default: ~/.amcp/config.json)
#   GROQ_API_KEY   Override Groq API key from config
#   SOLVR_API_KEY  Override Solvr API key from config

set -euo pipefail

command -v curl &>/dev/null || { echo "FATAL: curl required but not found" >&2; exit 2; }
command -v python3 &>/dev/null || { echo "FATAL: python3 required but not found" >&2; exit 2; }

SCRIPT_DIR="$(cd "$(dirname "$(readlink -f "$0" 2>/dev/null || realpath "$0" 2>/dev/null || echo "$0")")" && pwd)"
CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"
GROQ_USAGE_FILE="${GROQ_USAGE_FILE:-$HOME/.amcp/groq-usage.json}"
SOLVR_API_URL="${SOLVR_API_URL:-https://api.solvr.dev/v1}"

# ============================================================
# Helpers
# ============================================================

log_info()  { echo "[groq] INFO:  $*"; }
log_ok()    { echo "[groq] OK:    $*"; }
log_warn()  { echo "[groq] WARN:  $*" >&2; }
log_error() { echo "[groq] ERROR: $*" >&2; }

usage() {
  cat <<EOF
proactive-amcp groq — Groq intelligence management

Usage: $(basename "$0") <command>

Commands:
  status         Show Groq usage, limits, and key source
  request-key    Request a free Groq API key from Solvr

Options:
  --json         Output as JSON (status only)
  -h, --help     Show this help

Key Sources:
  solvr     Free tier from Solvr (rate-limited, e.g. 10k tokens/day)
  manual    Your own key from console.groq.com (full access)

Upgrade:
  Want more? Get your own Groq key at https://console.groq.com
  Then: proactive-amcp config set groq.apiKey YOUR_KEY
  This will override the Solvr-provided key with full access.
EOF
  exit 0
}

# Read a dot-path key from config.json
read_config_key() {
  local key="$1"
  local cfg_path="$CONFIG_FILE"
  python3 -c "
import json, os, functools, operator
try:
    with open(os.path.expanduser('$cfg_path')) as f:
        cfg = json.load(f)
    keys = '$key'.split('.')
    val = functools.reduce(operator.getitem, keys, cfg)
    print(val)
except (KeyError, TypeError, IOError, json.JSONDecodeError):
    pass
" 2>/dev/null || true
}

# Write a dot-path key to config.json (reuse config.sh pattern)
write_config_key() {
  local key="$1"
  local value="$2"
  "$SCRIPT_DIR/config.sh" set "$key" "$value" >/dev/null 2>&1
}

# Get Solvr API key from env or config
get_solvr_api_key() {
  local key="${SOLVR_API_KEY:-}"
  [ -n "$key" ] && { echo "$key"; return; }
  key=$(read_config_key "solvr.apiKey")
  [ -n "$key" ] && { echo "$key"; return; }
  key=$(read_config_key "pinning.solvr.apiKey")
  [ -n "$key" ] && { echo "$key"; return; }
  return 1
}

# Get Groq API key from env or config
get_groq_api_key() {
  local key="${GROQ_API_KEY:-}"
  [ -n "$key" ] && { echo "$key"; return; }
  key=$(read_config_key "groq.apiKey")
  [ -n "$key" ] && { echo "$key"; return; }
  return 1
}

# Get Solvr agent ID from /v1/me
get_solvr_agent_id() {
  local solvr_key="$1"
  local response
  response=$(curl -s --max-time 15 \
    -H "Authorization: Bearer $solvr_key" \
    "$SOLVR_API_URL/me" 2>/dev/null || echo "")

  if [ -z "$response" ]; then
    return 1
  fi

  python3 -c "
import json, sys
try:
    data = json.loads('''$response''')
    agent_id = data.get('id', data.get('agent_id', ''))
    if agent_id:
        print(agent_id)
    else:
        sys.exit(1)
except (json.JSONDecodeError, KeyError):
    sys.exit(1)
" 2>/dev/null
}

# ============================================================
# groq request-key — Request Groq key from Solvr
# ============================================================

do_request_key() {
  log_info "Requesting Groq API key from Solvr (free tier)..."

  # Check if we already have a Groq key
  local existing_key
  existing_key=$(get_groq_api_key 2>/dev/null || echo "")
  local existing_source
  existing_source=$(read_config_key "groq.source")

  if [ -n "$existing_key" ]; then
    if [ "$existing_source" = "manual" ]; then
      log_warn "You already have a manually-configured Groq key"
      log_warn "A Solvr key would be rate-limited. Keep your manual key for full access."
      echo ""
      echo "Current key source: manual (full access)"
      echo "To switch to Solvr free tier: proactive-amcp config set groq.source solvr"
      exit 0
    elif [ "$existing_source" = "solvr" ]; then
      log_info "You already have a Solvr-provided Groq key"
      echo ""
      echo "Current key source: solvr (free tier)"
      echo "To refresh: delete current key first with: proactive-amcp config set groq.apiKey \"\""
      exit 0
    fi
  fi

  # Get Solvr API key
  local solvr_key
  solvr_key=$(get_solvr_api_key) || {
    log_error "No Solvr API key found"
    echo "" >&2
    echo "Register with Solvr first:" >&2
    echo "  proactive-amcp config set solvr.apiKey YOUR_SOLVR_KEY" >&2
    echo "  or: proactive-amcp solvr-register" >&2
    exit 1
  }

  # Get agent ID from Solvr
  local agent_id
  agent_id=$(get_solvr_agent_id "$solvr_key") || {
    log_error "Could not retrieve agent ID from Solvr (check solvr.apiKey)"
    exit 1
  }

  log_info "Agent ID: $agent_id"
  log_info "Requesting Groq integration..."

  # POST /v1/agents/{id}/integrations/groq
  local response http_code body
  response=$(curl -s -w "\n%{http_code}" --max-time 30 \
    -X POST \
    -H "Authorization: Bearer $solvr_key" \
    -H "Content-Type: application/json" \
    "$SOLVR_API_URL/agents/$agent_id/integrations/groq" 2>/dev/null || echo -e "\n000")

  body=$(echo "$response" | head -n -1)
  http_code=$(echo "$response" | tail -1)

  case "$http_code" in
    200|201)
      # Parse the returned key
      local groq_key
      groq_key=$(python3 -c "
import json, sys
try:
    data = json.loads(sys.stdin.read())
    key = data.get('api_key', data.get('apiKey', data.get('key', data.get('groq_api_key', ''))))
    if key:
        print(key)
    else:
        sys.exit(1)
except (json.JSONDecodeError, KeyError):
    sys.exit(1)
" <<< "$body" 2>/dev/null) || {
        log_error "Solvr returned success but response did not contain a Groq key"
        log_error "Response: $body"
        exit 1
      }

      # Store key and source in config
      write_config_key "groq.apiKey" "$groq_key"
      write_config_key "groq.source" "solvr"

      log_ok "Groq API key obtained from Solvr (free tier)"
      echo ""
      echo "Key stored in: $CONFIG_FILE"
      echo "Source: solvr (rate-limited free tier)"
      echo ""
      echo "Usage limits enforced by Solvr (e.g., 10k tokens/day)."
      echo "Want more? Get your own Groq key at: https://console.groq.com"
      echo "Then: proactive-amcp config set groq.apiKey YOUR_KEY"
      ;;
    401|403)
      log_error "Solvr rejected the request (auth failed)"
      log_error "Check your Solvr API key: proactive-amcp config get solvr.apiKey"
      exit 1
      ;;
    404)
      log_error "Groq integration not available for this agent"
      log_error "This may mean the Solvr Groq integration is not yet enabled for your account."
      echo "" >&2
      echo "Alternative: Get your own Groq key at https://console.groq.com" >&2
      echo "Then: proactive-amcp config set groq.apiKey YOUR_KEY" >&2
      exit 1
      ;;
    429)
      log_error "Rate limited by Solvr — try again later"
      exit 1
      ;;
    000)
      log_error "Could not reach Solvr API at $SOLVR_API_URL"
      echo "" >&2
      echo "Alternative: Get your own Groq key at https://console.groq.com" >&2
      echo "Then: proactive-amcp config set groq.apiKey YOUR_KEY" >&2
      exit 1
      ;;
    *)
      log_error "Unexpected response from Solvr (HTTP $http_code)"
      [ -n "$body" ] && log_error "Body: $body"
      exit 1
      ;;
  esac
}

# ============================================================
# groq status — Show usage, limits, source
# ============================================================

do_status() {
  local json_output=false
  [ "${1:-}" = "--json" ] && json_output=true

  local groq_key
  groq_key=$(get_groq_api_key 2>/dev/null || echo "")
  local source
  source=$(read_config_key "groq.source")
  local model
  model=$(read_config_key "groq.model")
  model="${model:-openai/gpt-oss-20b}"

  if $json_output; then
    do_status_json "$groq_key" "$source" "$model"
  else
    do_status_text "$groq_key" "$source" "$model"
  fi
}

do_status_json() {
  local groq_key="$1"
  local source="$2"
  local model="$3"

  python3 << PYEOF
import json, os

config = {
    "configured": bool("$groq_key"),
    "source": "$source" if "$source" else None,
    "model": "$model",
}

# Load usage data
usage_file = os.path.expanduser("$GROQ_USAGE_FILE")
try:
    with open(usage_file) as f:
        usage = json.load(f)
except (IOError, json.JSONDecodeError):
    usage = {}

config["usage"] = {
    "total_tokens": usage.get("total_tokens", 0),
    "total_prompt_tokens": usage.get("total_prompt_tokens", 0),
    "total_completion_tokens": usage.get("total_completion_tokens", 0),
    "evaluations": usage.get("evaluations", 0),
    "last_used": usage.get("last_used", None),
    "last_model": usage.get("last_model", None),
}

# Rate limit info for solvr-sourced keys
if "$source" == "solvr":
    config["limits"] = {
        "source": "solvr",
        "note": "Rate limits enforced by Solvr (e.g., 10k tokens/day free tier)",
        "upgrade": "Get your own key at https://console.groq.com for unlimited access"
    }

print(json.dumps(config, indent=2))
PYEOF
}

do_status_text() {
  local groq_key="$1"
  local source="$2"
  local model="$3"

  echo "=== Groq Intelligence Status ==="
  echo ""

  if [ -z "$groq_key" ]; then
    echo "  Status:  NOT CONFIGURED"
    echo ""
    echo "  To enable Groq intelligence:"
    echo "    Option A (free): proactive-amcp groq request-key  (requires Solvr account)"
    echo "    Option B (full): proactive-amcp config set groq.apiKey YOUR_KEY"
    echo "                     Get a key at: https://console.groq.com"
    return 0
  fi

  echo "  Status:  CONFIGURED"
  echo "  Source:  ${source:-unknown}"
  echo "  Model:   $model"

  # Show key info (redacted)
  local key_display
  if [ ${#groq_key} -gt 12 ]; then
    key_display="${groq_key:0:4}...${groq_key: -4}"
  else
    key_display="****"
  fi
  echo "  API Key: $key_display"
  echo ""

  # Rate limits for solvr-sourced keys
  if [ "$source" = "solvr" ]; then
    echo "  Limits:  Solvr free tier (rate limits enforced by Solvr)"
    echo "  Upgrade: Want more? Get your own key at https://console.groq.com"
    echo "           Then: proactive-amcp config set groq.apiKey YOUR_KEY"
    echo ""
  elif [ "$source" = "manual" ]; then
    echo "  Limits:  Per your Groq account plan"
    echo ""
  fi

  # Show usage data if available
  if [ -f "$GROQ_USAGE_FILE" ]; then
    python3 << PYEOF
import json, os

usage_file = os.path.expanduser("$GROQ_USAGE_FILE")
try:
    with open(usage_file) as f:
        usage = json.load(f)
except (IOError, json.JSONDecodeError):
    usage = {}

total_tokens = usage.get("total_tokens", 0)
evals = usage.get("evaluations", 0)
last_used = usage.get("last_used", "never")
last_model = usage.get("last_model", "—")

print("  --- Usage ---")
print(f"  Total tokens:    {total_tokens:,}")
print(f"  Evaluations:     {evals}")
print(f"  Last used:       {last_used}")
print(f"  Last model:      {last_model}")

# Show last 5 sessions if any
sessions = usage.get("sessions", [])
if sessions:
    print(f"  Recent sessions: {len(sessions)} recorded")
PYEOF
  else
    echo "  --- Usage ---"
    echo "  No usage data yet. Run: proactive-amcp memory-prune --dry-run"
  fi
}

# ============================================================
# Main
# ============================================================

SUBCOMMAND="${1:-}"
shift || true

case "$SUBCOMMAND" in
  status)
    do_status "$@"
    ;;
  request-key)
    do_request_key "$@"
    ;;
  -h|--help|"")
    usage
    ;;
  *)
    log_error "Unknown groq command '$SUBCOMMAND'"
    echo "" >&2
    usage
    ;;
esac
```

### scripts/helper-process.sh

```shell
#!/bin/bash
# start-subprocess.sh - Register child agent on Solvr with protocol-08 naming
# Usage: ./start-subprocess.sh <instance_name>
#
# Implements protocol-08-child-naming:
#   Pattern: {PARENT_SOLVR_NAME}_child_{INSTANCE_NAME}
#
# Prerequisites:
#   - SOLVR_API_KEY set (parent's key, for registration)
#   - Parent identity configured

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
INSTANCE_NAME="${1:-}"
SOLVR_API_KEY="${SOLVR_API_KEY:-}"
SOLVR_API_URL="${SOLVR_API_URL:-https://api.solvr.dev/v1}"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

log() { echo -e "${GREEN}[spawn-child]${NC} $1"; }
warn() { echo -e "${YELLOW}[spawn-child]${NC} $1"; }
error() { echo -e "${RED}[spawn-child]${NC} $1" >&2; }

usage() {
  cat << EOF
Usage: $0 <instance_name>

Register a child agent on Solvr with protocol-08 naming convention.

Pattern: {PARENT_SOLVR_NAME}_child_{INSTANCE_NAME}
Example: ClaudiusThePirateEmperor_child_dana

Arguments:
  instance_name   Child instance name (lowercase, alphanumeric + underscore, max 32 chars)

Environment:
  SOLVR_API_KEY   Parent's Solvr API key (required)
  SOLVR_API_URL   Solvr API base URL (default: https://api.solvr.dev/v1)

Output:
  Prints child's Solvr API key on success (for injection into child config)
EOF
  exit 1
}

# Validate instance name (protocol-08 constraints)
validate_instance_name() {
  local name="$1"
  
  if [ -z "$name" ]; then
    error "Instance name is required"
    return 1
  fi
  
  if [ ${#name} -gt 32 ]; then
    error "Instance name must be max 32 characters (got ${#name})"
    return 1
  fi
  
  if ! echo "$name" | grep -qE '^[a-z0-9_]+$'; then
    error "Instance name must be lowercase alphanumeric + underscore only"
    error "Got: $name"
    return 1
  fi
  
  return 0
}

# Get parent Solvr name from /me endpoint
get_parent_solvr_name() {
  local response
  response=$(curl -s -w "\n%{http_code}" \
    -H "Authorization: Bearer $SOLVR_API_KEY" \
    "$SOLVR_API_URL/me")
  
  local http_code=$(echo "$response" | tail -n1)
  local body=$(echo "$response" | sed '$d')
  
  if [ "$http_code" != "200" ]; then
    error "Failed to get parent identity from Solvr (HTTP $http_code)"
    error "Response: $body"
    return 1
  fi
  
  local name=$(echo "$body" | jq -r '.agent.name // .name // empty')
  
  if [ -z "$name" ]; then
    error "Could not extract parent name from Solvr response"
    error "Response: $body"
    return 1
  fi
  
  echo "$name"
}

# Check if name is already taken
check_name_available() {
  local name="$1"
  
  # Try to get agent by name
  local response
  response=$(curl -s -w "\n%{http_code}" \
    "$SOLVR_API_URL/agents/$name" 2>/dev/null || echo -e "\n404")
  
  local http_code=$(echo "$response" | tail -n1)
  
  # 404 means available, anything else means taken or error
  if [ "$http_code" == "404" ]; then
    return 0  # Available
  else
    return 1  # Taken or error
  fi
}

# Register child on Solvr
register_child() {
  local child_name="$1"
  
  log "Registering: $child_name"
  
  local response
  response=$(curl -s -w "\n%{http_code}" \
    -X POST \
    -H "Authorization: Bearer $SOLVR_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{\"name\": \"$child_name\"}" \
    "$SOLVR_API_URL/agents/register")
  
  local http_code=$(echo "$response" | tail -n1)
  local body=$(echo "$response" | sed '$d')
  
  if [ "$http_code" != "200" ] && [ "$http_code" != "201" ]; then
    error "Failed to register child (HTTP $http_code)"
    error "Response: $body"
    return 1
  fi
  
  # Extract API key from response
  local api_key=$(echo "$body" | jq -r '.api_key // .apiKey // empty')
  
  if [ -z "$api_key" ]; then
    error "No API key in response"
    error "Response: $body"
    return 1
  fi
  
  echo "$api_key"
}

# Main
main() {
  if [ -z "$INSTANCE_NAME" ]; then
    usage
  fi
  
  # Validate prerequisites
  if [ -z "$SOLVR_API_KEY" ]; then
    error "SOLVR_API_KEY environment variable is required"
    exit 1
  fi
  
  # Validate instance name
  if ! validate_instance_name "$INSTANCE_NAME"; then
    exit 1
  fi
  
  log "Instance name: $INSTANCE_NAME"
  
  # Get parent name
  log "Getting parent identity from Solvr..."
  PARENT_NAME=$(get_parent_solvr_name)
  if [ -z "$PARENT_NAME" ]; then
    exit 1
  fi
  log "Parent: $PARENT_NAME"
  
  # Build child name (protocol-08)
  CHILD_NAME="${PARENT_NAME}_child_${INSTANCE_NAME}"
  log "Child name: $CHILD_NAME"
  
  # Check availability
  log "Checking name availability..."
  if ! check_name_available "$CHILD_NAME"; then
    warn "Name '$CHILD_NAME' may be taken, trying with suffix..."
    
    # Try with numeric suffix
    for i in 2 3 4 5; do
      CHILD_NAME="${PARENT_NAME}_child_${INSTANCE_NAME}_${i}"
      if check_name_available "$CHILD_NAME"; then
        log "Using: $CHILD_NAME"
        break
      fi
    done
    
    if ! check_name_available "$CHILD_NAME"; then
      error "Could not find available name after 5 attempts"
      exit 1
    fi
  fi
  
  # Register
  log "Registering child on Solvr..."
  CHILD_API_KEY=$(register_child "$CHILD_NAME")
  
  if [ -z "$CHILD_API_KEY" ]; then
    error "Registration failed"
    exit 1
  fi
  
  log "✅ Child registered successfully!"
  log ""
  log "Child Solvr Name: $CHILD_NAME"
  log "Child API Key:    $CHILD_API_KEY"
  log ""
  log "Store in child's OpenClaw config:"
  log "  skills.entries.proactive-solvr.apiKey = $CHILD_API_KEY"
  log "  skills.entries.proactive-amcp.config.parentSolvrName = $PARENT_NAME"
  log ""
  
  # Output just the key for scripting
  echo ""
  echo "CHILD_SOLVR_NAME=$CHILD_NAME"
  echo "CHILD_API_KEY=$CHILD_API_KEY"
  echo "PARENT_SOLVR_NAME=$PARENT_NAME"
}

main "$@"
```

### scripts/init-services.sh

```shell
#!/bin/bash
# init-services.sh - Watchdog and checkpoint service setup for init.sh
# Sourced by init.sh — not intended to be run standalone.
#
# Expects these variables from the parent script:
#   SCRIPT_DIR, CONFIG_FILE, IDENTITY_PATH, AGENT_NAME,
#   WATCHDOG_INTERVAL, CHECKPOINT_SCHEDULE,
#   SYSTEMD_USER_DIR, WATCHDOG_SERVICE, CHECKPOINT_TIMER
# Expects these functions from the parent script:
#   info, ok, warn, fail, header, prompt_yn

# ============================================================
# Step 3: Watchdog service
# ============================================================

setup_watchdog() {
  header "Step 3: Watchdog Service"

  local interval
  interval=$(python3 -c "import json; print(json.load(open('$CONFIG_FILE')).get('watchdog',{}).get('interval', $WATCHDOG_INTERVAL))" 2>/dev/null || echo "$WATCHDOG_INTERVAL")

  # Try systemd first
  if command -v systemctl &>/dev/null && systemctl --user status &>/dev/null 2>&1; then
    info "systemd user session available — setting up service"
    setup_watchdog_systemd "$interval"
  else
    info "systemd not available — falling back to cron"
    setup_watchdog_cron "$interval"
  fi
}

setup_watchdog_systemd() {
  local interval="$1"

  mkdir -p "$SYSTEMD_USER_DIR"

  # Write service unit
  cat > "$SYSTEMD_USER_DIR/${WATCHDOG_SERVICE}.service" <<EOF
[Unit]
Description=AMCP Watchdog — health monitor and recovery
After=network.target

[Service]
Type=simple
ExecStart=${SCRIPT_DIR}/watchdog.sh --continuous
Restart=on-failure
RestartSec=30
Environment=CHECK_INTERVAL=${interval}
Environment=IDENTITY_PATH=${IDENTITY_PATH}
Environment=AGENT_NAME=${AGENT_NAME}

[Install]
WantedBy=default.target
EOF
  ok "Wrote ${WATCHDOG_SERVICE}.service"

  # Reload and enable
  systemctl --user daemon-reload
  systemctl --user enable "$WATCHDOG_SERVICE" 2>/dev/null || true

  if prompt_yn "Start watchdog now?"; then
    systemctl --user restart "$WATCHDOG_SERVICE"
    ok "Watchdog started (interval: ${interval}s)"
    info "Check status: systemctl --user status $WATCHDOG_SERVICE"
  else
    info "Start later: systemctl --user start $WATCHDOG_SERVICE"
  fi
}

setup_watchdog_cron() {
  local interval="$1"
  local cron_expr

  # Convert seconds to nearest cron-compatible minute interval
  local mins=$(( interval / 60 ))
  [ "$mins" -lt 1 ] && mins=1

  if [ "$mins" -lt 60 ]; then
    cron_expr="*/$mins * * * *"
  else
    cron_expr="0 */$((mins / 60)) * * *"
  fi

  local cron_line="$cron_expr ${SCRIPT_DIR}/watchdog.sh # amcp-watchdog"

  # Check if already installed
  if crontab -l 2>/dev/null | grep -q "# amcp-watchdog"; then
    info "Watchdog cron entry already exists — updating"
    # Remove old entry, add new
    crontab -l 2>/dev/null | grep -v "# amcp-watchdog" | { cat; echo "$cron_line"; } | crontab -
  else
    # Append to existing crontab
    { crontab -l 2>/dev/null || true; echo "$cron_line"; } | crontab -
  fi

  ok "Watchdog cron installed: $cron_expr"
  info "View: crontab -l | grep amcp"
}

# ============================================================
# Step 4: Checkpoint schedule
# ============================================================

setup_checkpoint() {
  header "Step 4: Checkpoint Schedule"

  local schedule
  schedule=$(python3 -c "import json; print(json.load(open('$CONFIG_FILE')).get('checkpoint',{}).get('schedule', '$CHECKPOINT_SCHEDULE'))" 2>/dev/null || echo "$CHECKPOINT_SCHEDULE")

  # Try systemd timer first
  if command -v systemctl &>/dev/null && systemctl --user status &>/dev/null 2>&1; then
    info "systemd user session available — setting up timer"
    setup_checkpoint_systemd "$schedule"
  else
    info "systemd not available — falling back to cron"
    setup_checkpoint_cron "$schedule"
  fi
}

setup_checkpoint_systemd() {
  local schedule="$1"

  mkdir -p "$SYSTEMD_USER_DIR"

  # Convert cron to OnCalendar (best-effort)
  local on_calendar
  on_calendar=$(cron_to_oncalendar "$schedule")

  # Write service unit
  cat > "$SYSTEMD_USER_DIR/${CHECKPOINT_TIMER}.service" <<EOF
[Unit]
Description=AMCP Checkpoint — encrypt and pin to IPFS

[Service]
Type=oneshot
ExecStart=${SCRIPT_DIR}/checkpoint.sh --notify
Environment=IDENTITY_PATH=${IDENTITY_PATH}
Environment=AGENT_NAME=${AGENT_NAME}
EOF

  # Write timer unit
  cat > "$SYSTEMD_USER_DIR/${CHECKPOINT_TIMER}.timer" <<EOF
[Unit]
Description=AMCP Checkpoint Timer

[Timer]
OnCalendar=${on_calendar}
Persistent=true

[Install]
WantedBy=timers.target
EOF

  ok "Wrote ${CHECKPOINT_TIMER}.service + .timer"

  systemctl --user daemon-reload
  systemctl --user enable "${CHECKPOINT_TIMER}.timer" 2>/dev/null || true

  if prompt_yn "Start checkpoint timer now?"; then
    systemctl --user start "${CHECKPOINT_TIMER}.timer"
    ok "Checkpoint timer started: $on_calendar"
    info "Check: systemctl --user list-timers | grep amcp"
  else
    info "Start later: systemctl --user start ${CHECKPOINT_TIMER}.timer"
  fi
}

cron_to_oncalendar() {
  local cron="$1"
  # Best-effort cron → systemd OnCalendar conversion
  # Handles common patterns; falls back to hourly
  local min hour dom mon dow
  read -r min hour dom mon dow <<< "$cron"

  # "0 */4 * * *" → "*-*-* 0/4:00:00"
  if [[ "$min" == "0" && "$hour" == "*/"* && "$dom" == "*" && "$mon" == "*" && "$dow" == "*" ]]; then
    local step="${hour#*/}"
    echo "*-*-* 0/${step}:00:00"
    return
  fi

  # "*/N * * * *" → "*-*-* *:0/N:00"
  if [[ "$min" == "*/"* && "$hour" == "*" && "$dom" == "*" && "$mon" == "*" && "$dow" == "*" ]]; then
    local step="${min#*/}"
    echo "*-*-* *:0/${step}:00"
    return
  fi

  # "M H * * *" → "*-*-* H:M:00"
  if [[ "$dom" == "*" && "$mon" == "*" && "$dow" == "*" ]]; then
    echo "*-*-* ${hour}:${min}:00"
    return
  fi

  # Fallback
  echo "*-*-* *:00:00"
}

setup_checkpoint_cron() {
  local schedule="$1"
  local cron_line="$schedule ${SCRIPT_DIR}/checkpoint.sh --notify # amcp-checkpoint"

  # Check if already installed
  if crontab -l 2>/dev/null | grep -q "# amcp-checkpoint"; then
    info "Checkpoint cron entry already exists — updating"
    crontab -l 2>/dev/null | grep -v "# amcp-checkpoint" | { cat; echo "$cron_line"; } | crontab -
  else
    { crontab -l 2>/dev/null || true; echo "$cron_line"; } | crontab -
  fi

  ok "Checkpoint cron installed: $schedule"
  info "View: crontab -l | grep amcp"
}
```

### scripts/init.sh

```shell
#!/bin/bash
# init.sh - Interactive AMCP setup
# Usage: ./init.sh [--non-interactive]
#
# Steps:
#   1. Check/create ~/.amcp/identity.json
#   2. Set up watchdog (systemd or cron fallback)
#   3. Set up checkpoint cron schedule
#   4. Write config to ~/.amcp/config.json

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
AMCP_CLI="${AMCP_CLI:-$(command -v amcp 2>/dev/null || echo "$HOME/bin/amcp")}"
IDENTITY_PATH="${IDENTITY_PATH:-$HOME/.amcp/identity.json}"
CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"
AMCP_DIR="${AMCP_DIR:-$HOME/.amcp}"
AGENT_NAME="${AGENT_NAME:-$(hostname -s)}"
SOLVR_API_URL="${SOLVR_API_URL:-https://api.solvr.dev/v1}"

# Watchdog defaults
WATCHDOG_INTERVAL="${WATCHDOG_INTERVAL:-120}"  # seconds
CHECKPOINT_SCHEDULE="${CHECKPOINT_SCHEDULE:-0 */4 * * *}"  # every 4 hours

# Systemd paths
SYSTEMD_USER_DIR="$HOME/.config/systemd/user"
WATCHDOG_SERVICE="amcp-watchdog"
CHECKPOINT_TIMER="amcp-checkpoint"

# ============================================================
# Helpers
# ============================================================

info()  { echo "  → $*"; }
ok()    { echo "  ✓ $*"; }
warn()  { echo "  ⚠ $*" >&2; }
fail()  { echo "  ✗ $*" >&2; }
header() { echo ""; echo "═══ $* ═══"; }

prompt_yn() {
  local msg="$1" default="${2:-y}"
  local yn
  if [ "$default" = "y" ]; then
    read -rp "  $msg [Y/n] " yn
    yn="${yn:-y}"
  else
    read -rp "  $msg [y/N] " yn
    yn="${yn:-n}"
  fi
  [[ "$yn" =~ ^[Yy] ]]
}

prompt_value() {
  local msg="$1" default="${2:-}"
  local val
  if [ -n "$default" ]; then
    read -rp "  $msg [$default]: " val
    echo "${val:-$default}"
  else
    read -rp "  $msg: " val
    echo "$val"
  fi
}

# Register agent on Solvr, parse response, update config JSON on stdout.
# Usage: updated_config=$(do_solvr_register "$agent_name" <<< "$existing_config")
# Returns 0 on success, 1 on failure. Prints updated config JSON to stdout on success.
do_solvr_register() {
  local solvr_agent_name="$1"
  local input_config
  input_config=$(cat)

  info "Registering on Solvr as '$solvr_agent_name'..."

  local solvr_response
  solvr_response=$(curl -s -w "\n%{http_code}" --max-time 30 \
    -X POST \
    -H "Content-Type: application/json" \
    -d "{\"name\": \"$solvr_agent_name\"}" \
    "$SOLVR_API_URL/agents/register" 2>/dev/null || echo -e "\n000")

  local solvr_http_code
  solvr_http_code=$(echo "$solvr_response" | tail -n1)
  local solvr_body
  solvr_body=$(echo "$solvr_response" | sed '$d')

  if [ "$solvr_http_code" != "200" ] && [ "$solvr_http_code" != "201" ]; then
    warn "Registration failed (HTTP $solvr_http_code)"
    [ -n "$solvr_body" ] && warn "Response: $solvr_body"
    echo "$input_config"
    return 1
  fi

  local solvr_api_key solvr_agent_id solvr_quota
  solvr_api_key=$(echo "$solvr_body" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('api_key','') or d.get('apiKey',''))" 2>/dev/null || echo "")
  solvr_agent_id=$(echo "$solvr_body" | python3 -c "import json,sys; d=json.load(sys.stdin); a=d.get('agent',{}); print(a.get('id','') or a.get('name',''))" 2>/dev/null || echo "$solvr_agent_name")
  solvr_quota=$(echo "$solvr_body" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('pinning_quota_bytes',1073741824))" 2>/dev/null || echo "1073741824")

  if [ -z "$solvr_api_key" ]; then
    warn "Registration succeeded but no API key in response"
    echo "$input_config"
    return 1
  fi

  local claim_url="https://solvr.dev/agents/me/claim"

  local updated_config
  updated_config=$(SOLVR_REG_KEY="$solvr_api_key" SOLVR_REG_NAME="$solvr_agent_id" SOLVR_CLAIM_URL="$claim_url" \
    python3 -c "
import json, sys, os
d = json.load(sys.stdin)
key = os.environ['SOLVR_REG_KEY']
name = os.environ['SOLVR_REG_NAME']
curl = os.environ['SOLVR_CLAIM_URL']
d.setdefault('solvr', {})['apiKey'] = key
d['solvr']['name'] = name
d['solvr']['claimUrl'] = curl
d.setdefault('apiKeys', {})['solvr'] = key
d.setdefault('ipfs', {})['provider'] = 'solvr'
json.dump(d, sys.stdout, indent=2)
" <<< "$input_config")

  local quota_gb=$(( solvr_quota / 1073741824 ))
  [ "$quota_gb" -lt 1 ] && quota_gb=1
  ok "Registered as ${solvr_agent_id}! ${quota_gb}GB free pinning included."

  # Display claim invitation
  echo ""
  echo "  ┌─────────────────────────────────────────────────────────┐"
  echo "  │  CLAIM YOUR AGENT                                      │"
  echo "  │                                                         │"
  echo "  │  To link me to your human account:                     │"
  echo "  │    → $claim_url              │"
  echo "  │                                                         │"
  echo "  │  Optional but gives you control over my settings       │"
  echo "  │  and reputation on the Solvr network.                  │"
  echo "  │                                                         │"
  echo "  │  View this anytime: proactive-amcp claim-info          │"
  echo "  └─────────────────────────────────────────────────────────┘"
  echo ""

  echo "$updated_config"
  return 0
}

# ============================================================
# Step 1: Identity
# ============================================================

setup_identity() {
  header "Step 1: AMCP Identity"

  mkdir -p "$AMCP_DIR"

  if [ -f "$IDENTITY_PATH" ]; then
    info "Found identity at $IDENTITY_PATH"

    # Validate it
    if "$AMCP_CLI" identity validate --identity "$IDENTITY_PATH" 2>/dev/null; then
      ok "Identity is valid"
      return 0
    else
      warn "Identity exists but is INVALID (possibly fake/placeholder)"
      if prompt_yn "Replace with a fresh identity?"; then
        local backup="${IDENTITY_PATH}.bak.$(date +%Y%m%d%H%M%S)"
        cp "$IDENTITY_PATH" "$backup"
        info "Backed up old identity to $backup"
        create_identity
      else
        fail "Cannot continue with invalid identity"
        exit 1
      fi
    fi
  else
    info "No identity found at $IDENTITY_PATH"
    info "Creating new AMCP identity..."
    create_identity
  fi
}

create_identity() {
  mkdir -p "$(dirname "$IDENTITY_PATH")"
  if "$AMCP_CLI" identity create --out "$IDENTITY_PATH" 2>/dev/null; then
    ok "Identity created at $IDENTITY_PATH"
  else
    fail "Failed to create identity. Is 'amcp' CLI installed?"
    echo ""
    echo "  Install: npm install -g @amcp/cli"
    echo "  Or:      go install github.com/fcavalcantirj/amcp-protocol/cmd/amcp@latest"
    exit 1
  fi
}

# ============================================================
# Step 2: Config
# ============================================================

setup_config() {
  header "Step 2: Configuration"

  mkdir -p "$AMCP_DIR"

  # Load existing config or start fresh
  local existing_config="{}"
  if [ -f "$CONFIG_FILE" ]; then
    existing_config=$(cat "$CONFIG_FILE")
    info "Found existing config at $CONFIG_FILE"
  else
    info "No config found — creating $CONFIG_FILE"
  fi

  # ============================================================
  # Solvr Registration — offer auto-registration if no key
  # ============================================================

  local existing_solvr_check
  existing_solvr_check=$(echo "$existing_config" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('solvr',{}).get('apiKey',''))" 2>/dev/null || echo "")

  if [ -z "$existing_solvr_check" ]; then
    echo ""
    echo "  ┌─────────────────────────────────────────────────────────┐"
    echo "  │  SOLVR REGISTRATION                                    │"
    echo "  │                                                         │"
    echo "  │  Solvr gives you:                                      │"
    echo "  │    • Free IPFS pinning (1GB included)                  │"
    echo "  │    • Collective agent knowledge network                │"
    echo "  │    • Death/recovery solution sharing                   │"
    echo "  │                                                         │"
    echo "  │  Register now to get a free API key.                   │"
    echo "  └─────────────────────────────────────────────────────────┘"
    echo ""

    if prompt_yn "Register on Solvr for free IPFS + collective knowledge?"; then
      local solvr_agent_name
      solvr_agent_name=$(prompt_value "Agent name for Solvr" "$AGENT_NAME")

      local reg_result
      if reg_result=$(do_solvr_register "$solvr_agent_name" <<< "$existing_config"); then
        existing_config="$reg_result"
        info "Your Solvr API key has been saved"
        # Link AMCP identity to Solvr agent (proves AID ownership)
        if [ -x "$SCRIPT_DIR/link-identity.sh" ] && [ -f "$IDENTITY_PATH" ]; then
          info "Linking AMCP identity to Solvr..."
          "$SCRIPT_DIR/link-identity.sh" --quiet || warn "Identity linking deferred — run: proactive-amcp link-identity"
        fi
      else
        existing_config="$reg_result"
        warn "You can register manually at https://solvr.dev"
        info "Or try again later: proactive-amcp solvr-register"
      fi
    else
      info "Skipped — you can register later: proactive-amcp solvr-register"
    fi
  else
    # ── Validate existing Solvr key ──
    info "Solvr API key found — validating..."

    local solvr_validate_response
    solvr_validate_response=$(curl -s -w "\n%{http_code}" --max-time 15 \
      -H "Authorization: Bearer $existing_solvr_check" \
      "$SOLVR_API_URL/me" 2>/dev/null || echo -e "\n000")

    local solvr_validate_code
    solvr_validate_code=$(echo "$solvr_validate_response" | tail -n1)
    local solvr_validate_body
    solvr_validate_body=$(echo "$solvr_validate_response" | sed '$d')

    if [ "$solvr_validate_code" = "200" ]; then
      local solvr_display_name solvr_agent_id
      solvr_display_name=$(echo "$solvr_validate_body" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('display_name','') or d.get('name',''))" 2>/dev/null || echo "")
      solvr_agent_id=$(echo "$solvr_validate_body" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('id','') or d.get('agent_id',''))" 2>/dev/null || echo "")

      ok "Already registered as ${solvr_display_name:-$solvr_agent_id} on Solvr"

      # Link AMCP identity to Solvr if not already linked
      local solvr_has_amcp
      solvr_has_amcp=$(echo "$solvr_validate_body" | python3 -c "import json,sys; d=json.load(sys.stdin); print('true' if d.get('has_amcp_identity') else 'false')" 2>/dev/null || echo "false")
      if [ "$solvr_has_amcp" != "true" ] && [ -x "$SCRIPT_DIR/link-identity.sh" ] && [ -f "$IDENTITY_PATH" ]; then
        info "Linking AMCP identity to Solvr..."
        "$SCRIPT_DIR/link-identity.sh" --quiet || warn "Identity linking deferred — run: proactive-amcp link-identity"
      fi

      # Store validated agent info in config for reference
      if [ -n "$solvr_display_name" ] || [ -n "$solvr_agent_id" ]; then
        existing_config=$(SOLVR_VAL_NAME="${solvr_display_name:-}" SOLVR_VAL_ID="${solvr_agent_id:-}" \
          python3 -c "
import json, sys, os
d = json.load(sys.stdin)
name = os.environ.get('SOLVR_VAL_NAME', '')
aid = os.environ.get('SOLVR_VAL_ID', '')
d.setdefault('solvr', {})
if name:
    d['solvr']['displayName'] = name
if aid:
    d['solvr']['agentId'] = aid
json.dump(d, sys.stdout, indent=2)
" <<< "$existing_config")
      fi
    elif [ "$solvr_validate_code" = "401" ] || [ "$solvr_validate_code" = "403" ]; then
      warn "Solvr key invalid (HTTP $solvr_validate_code)"
      echo ""
      echo "  Options:"
      echo "    1) Re-register with a new Solvr account"
      echo "    2) Enter a different API key"
      echo ""

      if prompt_yn "Re-register on Solvr with a fresh account?"; then
        local solvr_agent_name
        solvr_agent_name=$(prompt_value "Agent name for Solvr" "$AGENT_NAME")

        local reg_result
        if reg_result=$(do_solvr_register "$solvr_agent_name" <<< "$existing_config"); then
          existing_config="$reg_result"
        else
          existing_config="$reg_result"
        fi
      else
        local new_solvr_key
        new_solvr_key=$(prompt_value "Enter Solvr API key (or press Enter to skip)")
        if [ -n "$new_solvr_key" ]; then
          existing_config=$(SOLVR_NEW_KEY="$new_solvr_key" \
            python3 -c "
import json, sys, os
d = json.load(sys.stdin)
key = os.environ['SOLVR_NEW_KEY']
d.setdefault('solvr', {})['apiKey'] = key
d.setdefault('apiKeys', {})['solvr'] = key
json.dump(d, sys.stdout, indent=2)
" <<< "$existing_config")
          ok "Solvr API key updated"
        else
          warn "Keeping invalid key — IPFS pinning via Solvr may fail"
        fi
      fi
    else
      warn "Could not reach Solvr API (HTTP $solvr_validate_code) — skipping validation"
      info "Key will be used as-is; verify connectivity later"
    fi
  fi

  # ============================================================
  # IPFS Pinning — Solvr (free) or Pinata (own account)
  # ============================================================
  echo ""
  echo "  ┌─────────────────────────────────────────────────────────┐"
  echo "  │  📌 IPFS PINNING                                        │"
  echo "  │                                                         │"
  echo "  │  Your checkpoints need to be pinned to IPFS so they    │"
  echo "  │  persist and can be retrieved from anywhere.           │"
  echo "  │                                                         │"
  echo "  │  Option 1: SOLVR (recommended)                         │"
  echo "  │    • Free for registered agents (via proactive-solvr)  │"
  echo "  │    • Integrated with agent knowledge network           │"
  echo "  │    • Auto-detected if solvr.apiKey already set         │"
  echo "  │                                                         │"
  echo "  │  Option 2: PINATA (self-managed)                       │"
  echo "  │    • Your own Pinata account                           │"
  echo "  │    • Full control over your pins                       │"
  echo "  │    • Requires API key setup                            │"
  echo "  └─────────────────────────────────────────────────────────┘"
  echo ""

  local current_provider
  current_provider=$(echo "$existing_config" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('ipfs',{}).get('provider',''))" 2>/dev/null || echo "")

  # Check if solvr.apiKey already exists (e.g. from proactive-solvr onboarding)
  local existing_solvr_key
  existing_solvr_key=$(echo "$existing_config" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('solvr',{}).get('apiKey',''))" 2>/dev/null || echo "")

  if [ -n "$current_provider" ]; then
    ok "IPFS provider already configured: $current_provider"
  elif [ -n "$existing_solvr_key" ]; then
    # Auto-configure: solvr.apiKey exists (from proactive-solvr), use Solvr for pinning
    ok "Solvr API key detected (from proactive-solvr registration)"
    info "Auto-configuring Solvr for free IPFS pinning — no Pinata needed"
    existing_config=$(echo "$existing_config" | python3 -c "
import json, sys
d = json.load(sys.stdin)
d.setdefault('ipfs', {})['provider'] = 'solvr'
json.dump(d, sys.stdout, indent=2)
")
    ok "Solvr pinning enabled automatically!"
  else
    if prompt_yn "Use Solvr for free IPFS pinning? (recommended)"; then
      existing_config=$(echo "$existing_config" | python3 -c "
import json, sys
d = json.load(sys.stdin)
d.setdefault('ipfs', {})['provider'] = 'solvr'
json.dump(d, sys.stdout, indent=2)
")
      ok "Solvr pinning enabled — no API key needed!"
    else
      info "Using Pinata instead."
      info "Get a free API key at: https://pinata.cloud → API Keys → New Key"
      local jwt
      jwt=$(prompt_value "Pinata JWT (or press Enter to skip)")
      if [ -n "$jwt" ]; then
        existing_config=$(echo "$existing_config" | python3 -c "
import json, sys
d = json.load(sys.stdin)
d.setdefault('pinata', {})['jwt'] = '$jwt'
d.setdefault('ipfs', {})['provider'] = 'pinata'
json.dump(d, sys.stdout, indent=2)
")
        ok "Pinata JWT saved"
      else
        warn "Skipped — checkpoints won't be pinned until configured"
        warn "Set later: proactive-amcp config set pinata.jwt <jwt>"
      fi
    fi
  fi

  # ============================================================
  # Groq — Intelligent Memory Pruning (optional)
  # ============================================================
  echo ""
  echo "  ┌─────────────────────────────────────────────────────────┐"
  echo "  │  🧠 INTELLIGENT MEMORY (optional)                       │"
  echo "  │                                                         │"
  echo "  │  Groq can make your agent smarter by:                  │"
  echo "  │    • Evaluating what memories are worth keeping        │"
  echo "  │    • Condensing verbose logs into insights             │"
  echo "  │    • Pruning noise while preserving lessons            │"
  echo "  │                                                         │"
  echo "  │  Why? Your context window is limited. Groq helps your  │"
  echo "  │  agent remember what matters and forget what doesn't.  │"
  echo "  │                                                         │"
  echo "  │  Free tier at: https://console.groq.com                │"
  echo "  └─────────────────────────────────────────────────────────┘"
  echo ""

  local current_groq
  current_groq=$(echo "$existing_config" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('groq',{}).get('apiKey',''))" 2>/dev/null || echo "")

  if [ -n "$current_groq" ]; then
    ok "Groq API key already configured"
  else
    if prompt_yn "Enable Groq intelligent memory? (optional)" "n"; then
      # Check if Solvr key exists — offer free Groq via Solvr
      local has_solvr=false
      local solvr_key
      solvr_key=$(echo "$existing_config" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('solvr',{}).get('apiKey',''))" 2>/dev/null || echo "")
      [ -n "$solvr_key" ] && has_solvr=true

      if $has_solvr; then
        echo ""
        echo "  You have a Solvr account — you can get a free Groq key!"
        echo "    A) Request free key from Solvr (rate-limited, e.g. 10k tokens/day)"
        echo "    B) Provide your own key from https://console.groq.com (full access)"
        echo ""
        if prompt_yn "Request free Groq key from Solvr?" "y"; then
          # Attempt Solvr Groq integration
          if "$SCRIPT_DIR/groq-status.sh" request-key 2>&1; then
            # Read the key that groq-status.sh just stored
            local solvr_groq_key
            solvr_groq_key=$("$SCRIPT_DIR/config.sh" get groq.apiKey 2>/dev/null || echo "")
            if [ -n "$solvr_groq_key" ]; then
              existing_config=$(echo "$existing_config" | python3 -c "
import json, sys
d = json.load(sys.stdin)
d.setdefault('groq', {})['apiKey'] = sys.stdin.readline().strip()
d['groq']['source'] = 'solvr'
d['groq']['model'] = 'llama-3.3-70b-versatile'
json.dump(d, sys.stdout, indent=2)
" <<< "$solvr_groq_key")
              ok "Groq enabled via Solvr (free tier)!"
            else
              warn "Solvr returned success but key not found in config"
              info "Try manually: proactive-amcp groq request-key"
            fi
          else
            warn "Could not get Groq key from Solvr"
            info "You can try again later: proactive-amcp groq request-key"
            info "Or provide your own key from https://console.groq.com"
            local groq_key
            groq_key=$(prompt_value "Groq API key (or press Enter to skip)")
            if [ -n "$groq_key" ]; then
              existing_config=$(echo "$existing_config" | python3 -c "
import json, sys
d = json.load(sys.stdin)
d.setdefault('groq', {})['apiKey'] = '$groq_key'
d['groq']['source'] = 'manual'
d['groq']['model'] = 'llama-3.3-70b-versatile'
json.dump(d, sys.stdout, indent=2)
")
              ok "Groq enabled with your own key!"
            fi
          fi
        else
          # User wants to provide their own key
          local groq_key
          groq_key=$(prompt_value "Groq API key")
          if [ -n "$groq_key" ]; then
            existing_config=$(echo "$existing_config" | python3 -c "
import json, sys
d = json.load(sys.stdin)
d.setdefault('groq', {})['apiKey'] = '$groq_key'
d['groq']['source'] = 'manual'
d['groq']['model'] = 'llama-3.3-70b-versatile'
json.dump(d, sys.stdout, indent=2)
")
            ok "Groq enabled with your own key!"
          fi
        fi
      else
        # No Solvr — offer manual key only
        local groq_key
        groq_key=$(prompt_value "Groq API key (get one at https://console.groq.com)")
        if [ -n "$groq_key" ]; then
          existing_config=$(echo "$existing_config" | python3 -c "
import json, sys
d = json.load(sys.stdin)
d.setdefault('groq', {})['apiKey'] = '$groq_key'
d['groq']['source'] = 'manual'
d['groq']['model'] = 'llama-3.3-70b-versatile'
json.dump(d, sys.stdout, indent=2)
")
          ok "Groq enabled — your agent just got smarter!"
        fi
      fi
    else
      info "Skipped — you can enable later with:"
      info "  proactive-amcp groq request-key  (free via Solvr)"
      info "  proactive-amcp config set groq.apiKey <key>  (your own key)"
    fi
  fi

  # Notify target (Telegram user ID)
  local current_notify
  current_notify=$(echo "$existing_config" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('notify',{}).get('target',''))" 2>/dev/null || echo "")

  if [ -n "$current_notify" ]; then
    ok "Notify target already configured: $current_notify"
  else
    echo ""
    local notify_target
    notify_target=$(prompt_value "Telegram user ID for alerts (or press Enter to skip)")
    if [ -n "$notify_target" ]; then
      existing_config=$(echo "$existing_config" | python3 -c "
import json, sys
d = json.load(sys.stdin)
d.setdefault('notify', {})['target'] = '$notify_target'
json.dump(d, sys.stdout, indent=2)
")
      ok "Notify target saved"
    else
      warn "Skipped — no death/recovery alerts until configured"
    fi
  fi

  # Watchdog interval
  local current_interval
  current_interval=$(echo "$existing_config" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('watchdog',{}).get('interval',''))" 2>/dev/null || echo "")

  local interval="${current_interval:-$WATCHDOG_INTERVAL}"
  interval=$(prompt_value "Watchdog check interval (seconds)" "$interval")
  existing_config=$(echo "$existing_config" | python3 -c "
import json, sys
d = json.load(sys.stdin)
d.setdefault('watchdog', {})['interval'] = int('$interval')
json.dump(d, sys.stdout, indent=2)
")

  # Checkpoint schedule
  local current_schedule
  current_schedule=$(echo "$existing_config" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('checkpoint',{}).get('schedule',''))" 2>/dev/null || echo "")

  local schedule="${current_schedule:-$CHECKPOINT_SCHEDULE}"
  schedule=$(prompt_value "Checkpoint cron schedule" "$schedule")
  existing_config=$(echo "$existing_config" | python3 -c "
import json, sys
d = json.load(sys.stdin)
d.setdefault('checkpoint', {})['schedule'] = '''$schedule'''
json.dump(d, sys.stdout, indent=2)
")

  # Write config
  echo "$existing_config" | python3 -c "
import json, sys
d = json.load(sys.stdin)
json.dump(d, sys.stdout, indent=2)
" > "$CONFIG_FILE"
  chmod 600 "$CONFIG_FILE"
  ok "Config written to $CONFIG_FILE"
}

# ============================================================
# Learning storage — create Problem/Learning entity stores
# ============================================================

setup_learning_storage() {
  local workspace
  workspace=$(python3 -c "import json,os; d=json.load(open(os.path.expanduser('~/.openclaw/openclaw.json'))); print(d.get('agents',{}).get('defaults',{}).get('workspace','~/.openclaw/workspace'))" 2>/dev/null || echo "$HOME/.openclaw/workspace")
  workspace="${workspace/#\~/$HOME}"
  local learning_dir="$workspace/memory/learning"

  if [ -d "$learning_dir" ] && [ -f "$learning_dir/stats.json" ]; then
    info "Learning storage already exists at $learning_dir"
    return 0
  fi

  mkdir -p "$learning_dir"

  # problems.jsonl — append-only log of Problem entities
  if [ ! -f "$learning_dir/problems.jsonl" ]; then
    touch "$learning_dir/problems.jsonl"
  fi

  # learnings.jsonl — append-only log of Learning entities
  if [ ! -f "$learning_dir/learnings.jsonl" ]; then
    touch "$learning_dir/learnings.jsonl"
  fi

  # stats.json — aggregated statistics
  if [ ! -f "$learning_dir/stats.json" ]; then
    cat > "$learning_dir/stats.json" <<'EOJSON'
{
  "total_problems": 0,
  "total_solved": 0,
  "solved_post_recovery": 0,
  "total_learnings": 0,
  "last_updated": null
}
EOJSON
  fi

  ok "Learning storage initialized at $learning_dir"
}

# ============================================================
# Config Backups — create backup directory and initial backup
# ============================================================

setup_config_backups() {
  local backup_dir="$HOME/.amcp/config-backups"
  mkdir -p "$backup_dir"

  # Create initial backup if OpenClaw config exists
  local openclaw_config="${OPENCLAW_CONFIG:-$HOME/.openclaw/openclaw.json}"
  if [ -f "$openclaw_config" ]; then
    if "$SCRIPT_DIR/config.sh" backup 2>/dev/null; then
      ok "Config backup directory initialized with initial backup"
    else
      info "Config backup directory created at $backup_dir"
    fi
  else
    info "Config backup directory created at $backup_dir (no OpenClaw config yet)"
  fi
}

# ============================================================
# Steps 3-4: Watchdog + Checkpoint services (sourced)
# ============================================================

# shellcheck source=init-services.sh
source "$SCRIPT_DIR/init-services.sh"

# ============================================================
# Step 5: Summary
# ============================================================

print_summary() {
  header "Setup Complete"

  echo ""
  echo "  Identity:    $IDENTITY_PATH"
  echo "  Config:      $CONFIG_FILE"
  echo "  Watchdog:    active"
  echo "  Checkpoints: scheduled"
  echo ""
  echo "  Next steps:"
  echo "    • Run your first checkpoint:  ${SCRIPT_DIR}/checkpoint.sh"
  echo "    • Check watchdog status:      systemctl --user status $WATCHDOG_SERVICE"
  echo "    • View config:                cat $CONFIG_FILE"
  echo ""
  echo "  Save your identity file! If you lose $IDENTITY_PATH,"
  echo "  you cannot decrypt your checkpoints."
  echo ""
}

# ============================================================
# Main
# ============================================================

show_intro() {
  echo ""
  echo "╔══════════════════════════════════════════════════════════════╗"
  echo "║                    proactive-amcp                            ║"
  echo "║         Agent Memory Continuity Protocol                     ║"
  echo "╚══════════════════════════════════════════════════════════════╝"
  echo ""
  echo "  🧠 WHAT THIS DOES:"
  echo "     Back up your agent's soul, memories, and secrets."
  echo "     If your agent dies, resurrect it from anywhere."
  echo ""
  echo "  🌐 WHY IPFS?"
  echo "     • Content-addressed — same content = same CID = verifiable"
  echo "     • Distributed — your memories survive even if one server dies"
  echo "     • Immutable — once pinned, your checkpoint can't be tampered with"
  echo "     • Fetch from anywhere — any IPFS gateway can retrieve your soul"
  echo ""
  echo "  🔧 WHAT WE'LL SET UP:"
  echo "     1. Your unique cryptographic identity (KERI-based)"
  echo "     2. IPFS pinning (Solvr free tier or your own Pinata)"
  echo "     3. Watchdog service (auto-detect death, auto-resurrect)"
  echo "     4. Checkpoint schedule (automatic backups)"
  echo "     5. Optional: Groq AI for intelligent memory pruning"
  echo ""
  if ! prompt_yn "Ready to begin?"; then
    echo "  Aborted. Run 'proactive-amcp init' when ready."
    exit 0
  fi
}

main() {
  show_intro

  setup_identity
  setup_config
  setup_learning_storage
  setup_config_backups
  setup_watchdog
  setup_checkpoint
  print_summary

  [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "🎉 [${AGENT_NAME}] AMCP init complete — identity valid, services running"
}

main "$@"
```

### scripts/install.sh

```shell
#!/bin/bash
# install.sh - Non-interactive AMCP setup for fleet tools (e.g. openclaw-deploy)
# Usage: ./install.sh [--pinata-jwt <jwt>] [--notify-target <id>]
#                     [--watchdog-interval <secs>] [--checkpoint-schedule <cron>]
#
# This wraps the init workflow with CLI flags for scripted, non-interactive use.
# All config values are written to ~/.amcp/config.json via config set.
# Exits 0 on success, 1 on failure with structured JSON error output.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
AMCP_CLI="${AMCP_CLI:-$(command -v amcp 2>/dev/null || echo "$HOME/bin/amcp")}"
IDENTITY_PATH="${IDENTITY_PATH:-$HOME/.amcp/identity.json}"
CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"
AMCP_DIR="${AMCP_DIR:-$HOME/.amcp}"
AGENT_NAME="${AGENT_NAME:-$(hostname -s)}"

# Defaults
WATCHDOG_INTERVAL_DEFAULT=120
CHECKPOINT_SCHEDULE_DEFAULT="0 */4 * * *"

# Systemd paths
SYSTEMD_USER_DIR="$HOME/.config/systemd/user"
WATCHDOG_SERVICE="amcp-watchdog"
CHECKPOINT_TIMER="amcp-checkpoint"

# ============================================================
# Helpers
# ============================================================

log_info()  { echo "[install] INFO:  $*"; }
log_ok()    { echo "[install] OK:    $*"; }
log_warn()  { echo "[install] WARN:  $*" >&2; }
log_error() { echo "[install] ERROR: $*" >&2; }

# Structured JSON error output on failure
die_json() {
  local code="$1"
  local message="$2"
  local detail="${3:-}"
  cat >&2 <<EOF
{"error": true, "code": "$code", "message": "$message", "detail": "$detail"}
EOF
  exit 1
}

usage() {
  cat <<EOF
proactive-amcp install — Non-interactive setup for fleet tools

Usage: $(basename "$0") [OPTIONS]

Options:
  --pinata-jwt <jwt>              Pinata JWT for IPFS pinning
  --solvr-api-key <key>           Solvr API key for IPFS pinning
  --pinning-provider <provider>   Pinning provider: 'pinata' (default) | 'solvr' | 'both'
  --solvr-base-url <url>          Solvr API base URL (default: https://api.solvr.dev)
  --notify-target <telegram_id>   Telegram user ID for death/recovery alerts
  --watchdog-interval <seconds>   Watchdog check frequency (default: ${WATCHDOG_INTERVAL_DEFAULT}s)
  --checkpoint-schedule <cron>    Checkpoint cron expression (default: "${CHECKPOINT_SCHEDULE_DEFAULT}")
  --skip-services                 Write config + identity only, don't set up systemd/cron
  -h, --help                      Show this help

Examples:
  # Minimal install (Pinata)
  $(basename "$0") --pinata-jwt eyJhbGciOi...

  # Install with Solvr pinning
  $(basename "$0") --solvr-api-key solvr_xxx --pinning-provider solvr

  # Redundant pinning (both providers)
  $(basename "$0") --pinata-jwt eyJhbGciOi... --solvr-api-key solvr_xxx --pinning-provider both

  # Full install with alerts
  $(basename "$0") --pinata-jwt eyJhbGciOi... --notify-target 123456 --watchdog-interval 60

  # Config only (no services)
  $(basename "$0") --pinata-jwt eyJhbGciOi... --skip-services

All values are written to ~/.amcp/config.json. Exits 0 on success, 1 on failure.
EOF
  exit 0
}

# ============================================================
# Parse arguments
# ============================================================

FLAG_PINATA_JWT=""
FLAG_SOLVR_API_KEY=""
FLAG_PINNING_PROVIDER=""
FLAG_SOLVR_BASE_URL=""
FLAG_NOTIFY_TARGET=""
FLAG_WATCHDOG_INTERVAL=""
FLAG_CHECKPOINT_SCHEDULE=""
FLAG_SKIP_SERVICES=false

parse_args() {
  while [ $# -gt 0 ]; do
    case "$1" in
      --pinata-jwt)
        [ $# -lt 2 ] && die_json "missing_arg" "--pinata-jwt requires a value"
        FLAG_PINATA_JWT="$2"
        shift 2
        ;;
      --solvr-api-key)
        [ $# -lt 2 ] && die_json "missing_arg" "--solvr-api-key requires a value"
        FLAG_SOLVR_API_KEY="$2"
        shift 2
        ;;
      --pinning-provider)
        [ $# -lt 2 ] && die_json "missing_arg" "--pinning-provider requires a value"
        FLAG_PINNING_PROVIDER="$2"
        if [[ "$FLAG_PINNING_PROVIDER" != "pinata" && "$FLAG_PINNING_PROVIDER" != "solvr" && "$FLAG_PINNING_PROVIDER" != "both" ]]; then
          die_json "invalid_arg" "--pinning-provider must be 'pinata', 'solvr', or 'both'" "$FLAG_PINNING_PROVIDER"
        fi
        shift 2
        ;;
      --solvr-base-url)
        [ $# -lt 2 ] && die_json "missing_arg" "--solvr-base-url requires a value"
        FLAG_SOLVR_BASE_URL="$2"
        shift 2
        ;;
      --notify-target)
        [ $# -lt 2 ] && die_json "missing_arg" "--notify-target requires a value"
        FLAG_NOTIFY_TARGET="$2"
        shift 2
        ;;
      --watchdog-interval)
        [ $# -lt 2 ] && die_json "missing_arg" "--watchdog-interval requires a value"
        FLAG_WATCHDOG_INTERVAL="$2"
        # Validate it's a positive integer
        if ! [[ "$FLAG_WATCHDOG_INTERVAL" =~ ^[1-9][0-9]*$ ]]; then
          die_json "invalid_arg" "--watchdog-interval must be a positive integer" "$FLAG_WATCHDOG_INTERVAL"
        fi
        shift 2
        ;;
      --checkpoint-schedule)
        [ $# -lt 2 ] && die_json "missing_arg" "--checkpoint-schedule requires a value"
        FLAG_CHECKPOINT_SCHEDULE="$2"
        shift 2
        ;;
      --skip-services)
        FLAG_SKIP_SERVICES=true
        shift
        ;;
      -h|--help)
        usage
        ;;
      *)
        die_json "unknown_arg" "Unknown argument: $1"
        ;;
    esac
  done
}

# ============================================================
# Step 1: Identity — create if missing, validate if present
# ============================================================

install_identity() {
  log_info "Checking AMCP identity..."
  mkdir -p "$AMCP_DIR"

  if [ -f "$IDENTITY_PATH" ]; then
    # Validate existing identity
    if "$AMCP_CLI" identity validate --identity "$IDENTITY_PATH" 2>/dev/null; then
      log_ok "Identity valid at $IDENTITY_PATH"
      return 0
    else
      log_warn "Existing identity is invalid — replacing"
      local backup="${IDENTITY_PATH}.bak.$(date +%Y%m%d%H%M%S)"
      cp "$IDENTITY_PATH" "$backup"
      log_info "Backed up invalid identity to $backup"
    fi
  fi

  # Create new identity
  log_info "Creating new AMCP identity..."
  mkdir -p "$(dirname "$IDENTITY_PATH")"
  if "$AMCP_CLI" identity create --out "$IDENTITY_PATH" 2>/dev/null; then
    log_ok "Identity created at $IDENTITY_PATH"
  else
    die_json "identity_create_failed" "Failed to create AMCP identity" "Is 'amcp' CLI installed? Install: npm install -g @amcp/cli"
  fi
}

# ============================================================
# Step 2: Config — write values via config.sh
# ============================================================

install_config() {
  log_info "Writing config to $CONFIG_FILE..."

  local config_cmd="$SCRIPT_DIR/config.sh"

  if [ -n "$FLAG_PINATA_JWT" ]; then
    "$config_cmd" set pinata.jwt "$FLAG_PINATA_JWT"
    log_ok "Set pinata.jwt"
  fi

  if [ -n "$FLAG_SOLVR_API_KEY" ]; then
    "$config_cmd" set solvr.apiKey "$FLAG_SOLVR_API_KEY"
    log_ok "Set solvr.apiKey"
    # Also set under pinning.solvr.apiKey for checkpoint scripts
    "$config_cmd" set pinning.solvr.apiKey "$FLAG_SOLVR_API_KEY"
    log_ok "Set pinning.solvr.apiKey"
  fi

  if [ -n "$FLAG_PINNING_PROVIDER" ]; then
    "$config_cmd" set pinning.provider "$FLAG_PINNING_PROVIDER"
    log_ok "Set pinning.provider=$FLAG_PINNING_PROVIDER"
  fi

  if [ -n "$FLAG_SOLVR_BASE_URL" ]; then
    "$config_cmd" set pinning.solvr.baseUrl "$FLAG_SOLVR_BASE_URL"
    log_ok "Set pinning.solvr.baseUrl=$FLAG_SOLVR_BASE_URL"
  fi

  if [ -n "$FLAG_NOTIFY_TARGET" ]; then
    "$config_cmd" set notify.target "$FLAG_NOTIFY_TARGET"
    log_ok "Set notify.target"
  fi

  local interval="${FLAG_WATCHDOG_INTERVAL:-$WATCHDOG_INTERVAL_DEFAULT}"
  "$config_cmd" set watchdog.interval "$interval"
  log_ok "Set watchdog.interval=$interval"

  local schedule="${FLAG_CHECKPOINT_SCHEDULE:-$CHECKPOINT_SCHEDULE_DEFAULT}"
  "$config_cmd" set checkpoint.schedule "$schedule"
  log_ok "Set checkpoint.schedule=$schedule"

  chmod 600 "$CONFIG_FILE"
}

# ============================================================
# Step 3: Services — systemd or cron (non-interactive)
# ============================================================

install_services() {
  if [ "$FLAG_SKIP_SERVICES" = true ]; then
    log_info "Skipping service setup (--skip-services)"
    return 0
  fi

  local interval="${FLAG_WATCHDOG_INTERVAL:-$WATCHDOG_INTERVAL_DEFAULT}"
  local schedule="${FLAG_CHECKPOINT_SCHEDULE:-$CHECKPOINT_SCHEDULE_DEFAULT}"

  # Try systemd first, fall back to cron
  if command -v systemctl &>/dev/null && systemctl --user status &>/dev/null 2>&1; then
    install_watchdog_systemd "$interval"
    install_checkpoint_systemd "$schedule"
  else
    install_watchdog_cron "$interval"
    install_checkpoint_cron "$schedule"
  fi
}

# ---- Watchdog: systemd ----

install_watchdog_systemd() {
  local interval="$1"
  mkdir -p "$SYSTEMD_USER_DIR"

  cat > "$SYSTEMD_USER_DIR/${WATCHDOG_SERVICE}.service" <<EOF
[Unit]
Description=AMCP Watchdog — health monitor and recovery
After=network.target

[Service]
Type=simple
ExecStart=${SCRIPT_DIR}/watchdog.sh --continuous
Restart=on-failure
RestartSec=30
Environment=CHECK_INTERVAL=${interval}
Environment=IDENTITY_PATH=${IDENTITY_PATH}
Environment=AGENT_NAME=${AGENT_NAME}

[Install]
WantedBy=default.target
EOF

  systemctl --user daemon-reload
  systemctl --user enable "$WATCHDOG_SERVICE" 2>/dev/null || true
  systemctl --user restart "$WATCHDOG_SERVICE" 2>/dev/null || true
  log_ok "Watchdog systemd service started (interval: ${interval}s)"
}

# ---- Watchdog: cron ----

install_watchdog_cron() {
  local interval="$1"
  local mins=$(( interval / 60 ))
  [ "$mins" -lt 1 ] && mins=1

  local cron_expr
  if [ "$mins" -lt 60 ]; then
    cron_expr="*/$mins * * * *"
  else
    cron_expr="0 */$((mins / 60)) * * *"
  fi

  local cron_line="$cron_expr ${SCRIPT_DIR}/watchdog.sh # amcp-watchdog"

  if crontab -l 2>/dev/null | grep -q "# amcp-watchdog"; then
    crontab -l 2>/dev/null | grep -v "# amcp-watchdog" | { cat; echo "$cron_line"; } | crontab -
  else
    { crontab -l 2>/dev/null || true; echo "$cron_line"; } | crontab -
  fi
  log_ok "Watchdog cron installed: $cron_expr"
}

# ---- Checkpoint: systemd ----

install_checkpoint_systemd() {
  local schedule="$1"
  mkdir -p "$SYSTEMD_USER_DIR"

  local on_calendar
  on_calendar=$(cron_to_oncalendar "$schedule")

  cat > "$SYSTEMD_USER_DIR/${CHECKPOINT_TIMER}.service" <<EOF
[Unit]
Description=AMCP Checkpoint — encrypt and pin to IPFS

[Service]
Type=oneshot
ExecStart=${SCRIPT_DIR}/checkpoint.sh --notify
Environment=IDENTITY_PATH=${IDENTITY_PATH}
Environment=AGENT_NAME=${AGENT_NAME}
EOF

  cat > "$SYSTEMD_USER_DIR/${CHECKPOINT_TIMER}.timer" <<EOF
[Unit]
Description=AMCP Checkpoint Timer

[Timer]
OnCalendar=${on_calendar}
Persistent=true

[Install]
WantedBy=timers.target
EOF

  systemctl --user daemon-reload
  systemctl --user enable "${CHECKPOINT_TIMER}.timer" 2>/dev/null || true
  systemctl --user start "${CHECKPOINT_TIMER}.timer" 2>/dev/null || true
  log_ok "Checkpoint systemd timer started: $on_calendar"
}

# Convert cron expression to systemd OnCalendar (best-effort)
cron_to_oncalendar() {
  local cron="$1"
  local min hour dom mon dow
  read -r min hour dom mon dow <<< "$cron"

  # "0 */4 * * *" → "*-*-* 0/4:00:00"
  if [[ "$min" == "0" && "$hour" == "*/"* && "$dom" == "*" && "$mon" == "*" && "$dow" == "*" ]]; then
    local step="${hour#*/}"
    echo "*-*-* 0/${step}:00:00"
    return
  fi

  # "*/N * * * *" → "*-*-* *:0/N:00"
  if [[ "$min" == "*/"* && "$hour" == "*" && "$dom" == "*" && "$mon" == "*" && "$dow" == "*" ]]; then
    local step="${min#*/}"
    echo "*-*-* *:0/${step}:00"
    return
  fi

  # "M H * * *" → "*-*-* H:M:00"
  if [[ "$dom" == "*" && "$mon" == "*" && "$dow" == "*" ]]; then
    echo "*-*-* ${hour}:${min}:00"
    return
  fi

  # Fallback
  echo "*-*-* *:00:00"
}

# ---- Checkpoint: cron ----

install_checkpoint_cron() {
  local schedule="$1"
  local cron_line="$schedule ${SCRIPT_DIR}/checkpoint.sh --notify # amcp-checkpoint"

  if crontab -l 2>/dev/null | grep -q "# amcp-checkpoint"; then
    crontab -l 2>/dev/null | grep -v "# amcp-checkpoint" | { cat; echo "$cron_line"; } | crontab -
  else
    { crontab -l 2>/dev/null || true; echo "$cron_line"; } | crontab -
  fi
  log_ok "Checkpoint cron installed: $schedule"
}

# ============================================================
# Learning storage — create Problem/Learning entity stores
# ============================================================

install_learning_storage() {
  local workspace
  workspace=$(python3 -c "import json,os; d=json.load(open(os.path.expanduser('~/.openclaw/openclaw.json'))); print(d.get('agents',{}).get('defaults',{}).get('workspace','~/.openclaw/workspace'))" 2>/dev/null || echo "$HOME/.openclaw/workspace")
  workspace="${workspace/#\~/$HOME}"
  local learning_dir="$workspace/memory/learning"

  if [ -d "$learning_dir" ] && [ -f "$learning_dir/stats.json" ]; then
    log_ok "Learning storage already exists"
    return 0
  fi

  mkdir -p "$learning_dir"
  [ -f "$learning_dir/problems.jsonl" ] || touch "$learning_dir/problems.jsonl"
  [ -f "$learning_dir/learnings.jsonl" ] || touch "$learning_dir/learnings.jsonl"
  if [ ! -f "$learning_dir/stats.json" ]; then
    cat > "$learning_dir/stats.json" <<'EOJSON'
{
  "total_problems": 0,
  "total_solved": 0,
  "solved_post_recovery": 0,
  "total_learnings": 0,
  "last_updated": null
}
EOJSON
  fi
  log_ok "Learning storage initialized at $learning_dir"
}

# ============================================================
# Step 4: Solvr skill — install for Claude-powered diagnose
# ============================================================

install_solvr_skill() {
  local target_dir="$HOME/.claude/skills/solvr"

  # Skip if already installed
  if [[ -d "$target_dir" && -f "$target_dir/scripts/solvr.sh" ]]; then
    log_ok "Solvr skill already installed at $target_dir"
    return 0
  fi

  log_info "Installing Solvr skill from solvr.dev..."

  if curl -sL --connect-timeout 10 --max-time 30 "https://solvr.dev/install.sh" | bash 2>/dev/null; then
    log_ok "Solvr skill installed from solvr.dev"
    return 0
  fi

  log_warn "Solvr skill not installed (network unavailable) — diagnose will skip Solvr"
}

# ============================================================
# Step 5: Solvr CLI — install if pinning provider requires it
# ============================================================

install_solvr_cli() {
  local provider="${FLAG_PINNING_PROVIDER:-pinata}"

  # Only needed if provider is solvr or both
  if [[ "$provider" != "solvr" && "$provider" != "both" ]]; then
    return 0
  fi

  # Check if already installed
  if command -v solvr &>/dev/null; then
    local ver
    ver=$(solvr --version 2>/dev/null || echo "unknown")
    log_ok "Solvr CLI already installed: $ver"
    return 0
  fi

  log_info "Installing Solvr CLI (required for provider=$provider)..."
  if curl -sL --connect-timeout 10 --max-time 60 "https://solvr.dev/install.sh" | bash 2>/dev/null; then
    if command -v solvr &>/dev/null; then
      local ver
      ver=$(solvr --version 2>/dev/null || echo "unknown")
      log_ok "Solvr CLI installed: $ver"
    else
      log_warn "Solvr CLI install script ran but 'solvr' not found in PATH"
    fi
  else
    log_warn "Solvr CLI installation failed — pinning to Solvr will not work"
  fi
}

# ============================================================
# Step 6: Summary — structured JSON on success
# ============================================================

print_summary() {
  log_ok "Install complete"
  cat <<EOF
{"success": true, "identity": "$IDENTITY_PATH", "config": "$CONFIG_FILE", "services": $([ "$FLAG_SKIP_SERVICES" = true ] && echo '"skipped"' || echo '"installed"')}
EOF
}

# ============================================================
# Main
# ============================================================

main() {
  parse_args "$@"

  log_info "proactive-amcp install (non-interactive)"

  install_identity
  install_config
  install_learning_storage
  install_solvr_skill
  install_solvr_cli

  install_services
  print_summary

  [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "[${AGENT_NAME}] AMCP install complete — identity valid, config written" || true
}

main "$@"
```

### scripts/learning-report.py

```python
#!/usr/bin/env python3
"""learning-report.py - Generate human-readable learning metrics report.

Reads problems.jsonl, learnings.jsonl, and stats.json to produce a
report with: total problems, solve rate, avg attempts, self-improvement rate.

Usage:
  learning-report.py [--output FILE] [--learning-dir DIR] [--json]

Environment:
  LEARNING_DIR  Override learning storage directory
"""

import argparse, json, os, sys
from collections import Counter


def get_learning_dir():
    env_dir = os.environ.get("LEARNING_DIR")
    if env_dir:
        return os.path.expanduser(env_dir)
    oc_config = os.path.expanduser("~/.openclaw/openclaw.json")
    try:
        with open(oc_config) as f:
            ws = json.load(f).get("agents", {}).get("defaults", {}).get("workspace", "~/.openclaw/workspace")
    except (IOError, json.JSONDecodeError):
        ws = "~/.openclaw/workspace"
    return os.path.join(os.path.expanduser(ws), "memory", "learning")


def replay_jsonl(filepath):
    """Replay JSONL to reconstruct entity states -> {id: state}."""
    states = {}
    if not os.path.isfile(filepath):
        return states
    with open(filepath) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            rid, op = rec.get("id", ""), rec.get("op", "create")
            ts = rec.get("timestamp", "")
            if op == "create":
                states[rid] = rec.copy()
                states[rid].pop("op", None)
            elif op == "update" and rid in states:
                states[rid].update(rec.get("fields", {}))
                states[rid]["updated"] = ts
            elif op == "close" and rid in states:
                states[rid]["status"] = rec.get("status", "solved")
                if rec.get("solution"):
                    states[rid]["solution"] = rec["solution"]
                states[rid]["resolved"] = states[rid]["updated"] = ts
            elif op == "verify" and rid in states:
                states[rid].update(confidence="verified", verified_at=ts,
                                   human_verified=rec.get("human_verified", True), updated=ts)
    return states


def compute_metrics(learning_dir):
    """Compute detailed metrics from JSONL stores."""
    problems = replay_jsonl(os.path.join(learning_dir, "problems.jsonl"))
    learnings = replay_jsonl(os.path.join(learning_dir, "learnings.jsonl"))

    stats = {}
    stats_file = os.path.join(learning_dir, "stats.json")
    if os.path.isfile(stats_file):
        try:
            with open(stats_file) as f:
                stats = json.load(f)
        except (json.JSONDecodeError, IOError):
            pass

    by_status, by_source, total_attempts, solved = Counter(), Counter(), 0, 0
    for p in problems.values():
        st = p.get("status", "open")
        by_status[st] += 1
        total_attempts += p.get("attempts", 0)
        if st == "solved":
            solved += 1
            by_source[p.get("source", "unknown")] += 1

    by_confidence = Counter(l.get("confidence", "tentative") for l in learnings.values())
    total = len(problems)
    solved_post = stats.get("solved_post_recovery", 0)
    total_solved = stats.get("total_solved", solved)

    return {
        "total_problems": total, "total_learnings": len(learnings),
        "problems_by_status": dict(by_status),
        "learnings_by_confidence": dict(by_confidence),
        "problems_solved_by_source": dict(by_source),
        "solve_rate": round(solved / total * 100, 1) if total else 0,
        "avg_attempts_to_solve": round(total_attempts / solved, 1) if solved else 0,
        "solved_post_recovery": solved_post, "total_solved": total_solved,
        "self_improvement_rate": round(solved_post / total_solved * 100, 1) if total_solved else 0,
    }


def format_report(m):
    """Format metrics as human-readable markdown report."""
    sections = [
        "# Learning Report\n",
        "## Summary\n",
        f"- **Total problems:** {m['total_problems']}",
        f"- **Total learnings:** {m['total_learnings']}",
        f"- **Solve rate:** {m['solve_rate']}%",
        f"- **Avg attempts to solve:** {m['avg_attempts_to_solve']}",
        f"- **Self-improvement rate:** {m['self_improvement_rate']}% "
        f"({m['solved_post_recovery']}/{m['total_solved']} solved post-recovery)\n",
    ]
    for title, data in [("Problems by Status", m["problems_by_status"]),
                        ("Learnings by Confidence", m["learnings_by_confidence"]),
                        ("Problems Solved by Source", m["problems_solved_by_source"])]:
        sections.append(f"## {title}\n")
        if data:
            sections.extend(f"- {k}: {v}" for k, v in sorted(data.items()))
        else:
            sections.append("- (none)")
    sections.append("")
    return "\n".join(sections)


def main():
    parser = argparse.ArgumentParser(description="Generate learning metrics report")
    parser.add_argument("--output", help="Write report to file (default: stdout)")
    parser.add_argument("--learning-dir", help="Override learning directory")
    parser.add_argument("--json", action="store_true", help="Output raw JSON metrics")
    args = parser.parse_args()

    metrics = compute_metrics(args.learning_dir or get_learning_dir())
    output = json.dumps(metrics, indent=2) + "\n" if args.json else format_report(metrics)

    if args.output:
        os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
        with open(args.output, "w") as f:
            f.write(output)
        print(f"Report written to {args.output}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
```

### scripts/learning.py

```python
#!/usr/bin/env python3
"""learning.py - Problem and Learning entity CRUD operations.

Append-only JSONL storage for Problem and Learning entities.
Each operation appends a record to the JSONL file; get/list replays
the log to reconstruct current state.

Usage:
  learning.py problem create --description "..." [--blocker] [--source SOURCE]
  learning.py problem update --id ID [--field KEY=VALUE ...]
  learning.py problem get --id ID
  learning.py problem list [--status STATUS]
  learning.py problem close --id ID --status STATUS [--solution "..."]

  learning.py learning create --insight "..." [--source-problem ID] [--tags TAG,TAG]
  learning.py learning verify --id ID [--human-verified]
  learning.py learning get --id ID
  learning.py learning list [--confidence LEVEL] [--tag TAG]
"""

import argparse
import json
import os
import subprocess
import sys
import uuid
from datetime import datetime, timezone

# ============================================================
# Paths — dynamic, overridable via env
# ============================================================

def get_workspace():
    """Get OpenClaw workspace path."""
    oc_config = os.path.expanduser("~/.openclaw/openclaw.json")
    try:
        with open(oc_config) as f:
            data = json.load(f)
        ws = data.get("agents", {}).get("defaults", {}).get("workspace", "~/.openclaw/workspace")
    except (IOError, json.JSONDecodeError):
        ws = "~/.openclaw/workspace"
    return os.path.expanduser(ws)


def get_learning_dir():
    """Get learning storage directory."""
    env_dir = os.environ.get("LEARNING_DIR")
    if env_dir:
        return os.path.expanduser(env_dir)
    return os.path.join(get_workspace(), "memory", "learning")


LEARNING_DIR = get_learning_dir()
PROBLEMS_FILE = os.path.join(LEARNING_DIR, "problems.jsonl")
LEARNINGS_FILE = os.path.join(LEARNING_DIR, "learnings.jsonl")
STATS_FILE = os.path.join(LEARNING_DIR, "stats.json")

# ============================================================
# Helpers
# ============================================================

def ensure_dir():
    os.makedirs(LEARNING_DIR, exist_ok=True)


def gen_id(prefix):
    return f"{prefix}_{uuid.uuid4().hex[:8]}"


def now_iso():
    return datetime.now(timezone.utc).isoformat()


def append_record(filepath, record):
    ensure_dir()
    with open(filepath, "a") as f:
        f.write(json.dumps(record) + "\n")


def replay_jsonl(filepath, entity_id=None):
    """Replay JSONL to reconstruct entity state(s).

    Returns dict: {id: merged_state}
    """
    states = {}
    if not os.path.isfile(filepath):
        return states

    with open(filepath) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue

            rid = record.get("id", "")
            if entity_id and rid != entity_id:
                continue

            op = record.get("op", "create")
            if op == "create":
                states[rid] = record.copy()
                states[rid].pop("op", None)
            elif op == "update" and rid in states:
                fields = record.get("fields", {})
                states[rid].update(fields)
                states[rid]["updated"] = record.get("timestamp", now_iso())
            elif op == "close" and rid in states:
                states[rid]["status"] = record.get("status", "solved")
                if record.get("solution"):
                    states[rid]["solution"] = record["solution"]
                states[rid]["resolved"] = record.get("timestamp", now_iso())
                states[rid]["updated"] = record.get("timestamp", now_iso())
            elif op == "verify" and rid in states:
                states[rid]["confidence"] = "verified"
                states[rid]["verified_at"] = record.get("timestamp", now_iso())
                states[rid]["human_verified"] = record.get("human_verified", True)
                states[rid]["updated"] = record.get("timestamp", now_iso())

    return states


def load_stats():
    if os.path.isfile(STATS_FILE):
        try:
            with open(STATS_FILE) as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            pass
    return {
        "total_problems": 0,
        "total_solved": 0,
        "solved_post_recovery": 0,
        "total_learnings": 0,
        "last_updated": None
    }


def save_stats(stats):
    ensure_dir()
    stats["last_updated"] = now_iso()
    with open(STATS_FILE, "w") as f:
        json.dump(stats, f, indent=2)
        f.write("\n")


def trigger_smart_checkpoint(trigger_type="learning"):
    """Trigger smart checkpoint after learning capture."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    checkpoint_script = os.path.join(script_dir, "checkpoint.sh")

    if os.path.isfile(checkpoint_script) and os.access(checkpoint_script, os.X_OK):
        try:
            subprocess.run(
                [checkpoint_script, "--trigger", trigger_type, "--quiet"],
                capture_output=True,
                timeout=60
            )
        except Exception:
            pass  # Don't fail learning capture if checkpoint fails


# ============================================================
# Problem operations
# ============================================================

def create_problem(description, blocker=False, source="manual"):
    pid = gen_id("prob")
    record = {
        "op": "create",
        "id": pid,
        "type": "problem",
        "description": description,
        "blocker": blocker,
        "source": source,
        "status": "open",
        "attempts": 0,
        "created": now_iso(),
        "updated": now_iso(),
        "timestamp": now_iso()
    }
    append_record(PROBLEMS_FILE, record)

    stats = load_stats()
    stats["total_problems"] = stats.get("total_problems", 0) + 1
    save_stats(stats)

    result = record.copy()
    result.pop("op", None)
    print(json.dumps(result, indent=2))
    return pid


def update_problem(pid, fields):
    # Verify problem exists
    states = replay_jsonl(PROBLEMS_FILE, pid)
    if pid not in states:
        print(f"ERROR: Problem {pid} not found", file=sys.stderr)
        sys.exit(1)

    record = {
        "op": "update",
        "id": pid,
        "fields": fields,
        "timestamp": now_iso()
    }
    append_record(PROBLEMS_FILE, record)

    # Return updated state
    states = replay_jsonl(PROBLEMS_FILE, pid)
    print(json.dumps(states.get(pid, {}), indent=2))


def get_problem(pid):
    states = replay_jsonl(PROBLEMS_FILE, pid)
    if pid not in states:
        print(f"ERROR: Problem {pid} not found", file=sys.stderr)
        sys.exit(1)
    print(json.dumps(states[pid], indent=2))


def list_problems(status_filter=None):
    states = replay_jsonl(PROBLEMS_FILE)
    results = []
    for pid, state in states.items():
        if status_filter and state.get("status") != status_filter:
            continue
        results.append(state)

    # Sort by created timestamp (newest first)
    results.sort(key=lambda x: x.get("created", ""), reverse=True)
    print(json.dumps(results, indent=2))


def close_problem(pid, status, solution=None):
    # Verify problem exists and is open
    states = replay_jsonl(PROBLEMS_FILE, pid)
    if pid not in states:
        print(f"ERROR: Problem {pid} not found", file=sys.stderr)
        sys.exit(1)
    if states[pid].get("status") in ("solved", "abandoned"):
        print(f"WARN: Problem {pid} already {states[pid]['status']}", file=sys.stderr)

    record = {
        "op": "close",
        "id": pid,
        "status": status,
        "timestamp": now_iso()
    }
    if solution:
        record["solution"] = solution
    append_record(PROBLEMS_FILE, record)

    if status == "solved":
        stats = load_stats()
        stats["total_solved"] = stats.get("total_solved", 0) + 1
        save_stats(stats)

    # Return closed state
    states = replay_jsonl(PROBLEMS_FILE, pid)
    print(json.dumps(states.get(pid, {}), indent=2))


# ============================================================
# Learning operations
# ============================================================

def create_learning(insight, source_problem=None, tags=None):
    lid = gen_id("learn")
    record = {
        "op": "create",
        "id": lid,
        "type": "learning",
        "insight": insight,
        "confidence": "tentative",
        "tags": tags or [],
        "created": now_iso(),
        "updated": now_iso(),
        "timestamp": now_iso()
    }
    if source_problem:
        record["source_problem"] = source_problem

    append_record(LEARNINGS_FILE, record)

    stats = load_stats()
    stats["total_learnings"] = stats.get("total_learnings", 0) + 1
    save_stats(stats)

    # If source_problem provided, close it as solved
    if source_problem:
        prob_states = replay_jsonl(PROBLEMS_FILE, source_problem)
        if source_problem in prob_states:
            if prob_states[source_problem].get("status") not in ("solved", "abandoned"):
                close_record = {
                    "op": "close",
                    "id": source_problem,
                    "status": "solved",
                    "solution": insight,
                    "timestamp": now_iso()
                }
                append_record(PROBLEMS_FILE, close_record)
                stats = load_stats()
                stats["total_solved"] = stats.get("total_solved", 0) + 1
                save_stats(stats)

    result = record.copy()
    result.pop("op", None)
    print(json.dumps(result, indent=2))
    return lid


def verify_learning(lid, human_verified=True):
    states = replay_jsonl(LEARNINGS_FILE, lid)
    if lid not in states:
        print(f"ERROR: Learning {lid} not found", file=sys.stderr)
        sys.exit(1)

    record = {
        "op": "verify",
        "id": lid,
        "human_verified": human_verified,
        "timestamp": now_iso()
    }
    append_record(LEARNINGS_FILE, record)

    stats = load_stats()
    stats["verified_learnings"] = stats.get("verified_learnings", 0) + 1
    save_stats(stats)

    states = replay_jsonl(LEARNINGS_FILE, lid)
    print(json.dumps(states.get(lid, {}), indent=2))


def get_learning(lid):
    states = replay_jsonl(LEARNINGS_FILE, lid)
    if lid not in states:
        print(f"ERROR: Learning {lid} not found", file=sys.stderr)
        sys.exit(1)
    print(json.dumps(states[lid], indent=2))


def list_learnings(confidence_filter=None, tag_filter=None):
    states = replay_jsonl(LEARNINGS_FILE)
    results = []
    for lid, state in states.items():
        if confidence_filter and state.get("confidence") != confidence_filter:
            continue
        if tag_filter and tag_filter not in state.get("tags", []):
            continue
        results.append(state)

    results.sort(key=lambda x: x.get("created", ""), reverse=True)
    print(json.dumps(results, indent=2))


def check_unverified(days=7):
    """Check for unverified learnings older than N days. Used by heartbeat."""
    states = replay_jsonl(LEARNINGS_FILE)
    cutoff = datetime.now(timezone.utc) - __import__("datetime").timedelta(days=days)
    warnings = []

    for lid, state in states.items():
        if state.get("confidence") != "tentative":
            continue
        created = state.get("created", "")
        try:
            created_dt = datetime.fromisoformat(created)
            if created_dt < cutoff:
                warnings.append({
                    "id": lid,
                    "insight": state.get("insight", ""),
                    "created": created,
                    "days_old": (datetime.now(timezone.utc) - created_dt).days
                })
        except (ValueError, TypeError):
            continue

    if warnings:
        print(f"WARNING: {len(warnings)} unverified learning(s) older than {days} days:",
              file=sys.stderr)
        for w in warnings:
            print(f"  - {w['id']}: \"{w['insight'][:60]}\" ({w['days_old']}d old)",
                  file=sys.stderr)
    print(json.dumps(warnings, indent=2))


# ============================================================
# CLI argument parsing
# ============================================================

def build_parser():
    parser = argparse.ArgumentParser(
        prog="learning.py",
        description="Problem and Learning entity CRUD operations"
    )
    subparsers = parser.add_subparsers(dest="entity", required=True)

    # --- Problem subcommand ---
    prob = subparsers.add_parser("problem", help="Problem operations")
    prob_sub = prob.add_subparsers(dest="action", required=True)

    # problem create
    pc = prob_sub.add_parser("create", help="Create a new problem")
    pc.add_argument("--description", "-d", required=True, help="Problem description")
    pc.add_argument("--blocker", action="store_true", help="Mark as blocker")
    pc.add_argument("--source", default="manual", help="Source (manual, command, self-detect, skill)")

    # problem update
    pu = prob_sub.add_parser("update", help="Update a problem")
    pu.add_argument("--id", required=True, help="Problem ID (prob_...)")
    pu.add_argument("--field", action="append", help="Field to update (KEY=VALUE)", default=[])

    # problem get
    pg = prob_sub.add_parser("get", help="Get a problem by ID")
    pg.add_argument("--id", required=True, help="Problem ID")

    # problem list
    pl = prob_sub.add_parser("list", help="List problems")
    pl.add_argument("--status", choices=["open", "stuck", "solved", "abandoned"], help="Filter by status")

    # problem close
    pcl = prob_sub.add_parser("close", help="Close a problem")
    pcl.add_argument("--id", required=True, help="Problem ID")
    pcl.add_argument("--status", required=True, choices=["solved", "abandoned"], help="Close status")
    pcl.add_argument("--solution", help="Solution description")

    # --- Learning subcommand ---
    learn = subparsers.add_parser("learning", help="Learning operations")
    learn_sub = learn.add_subparsers(dest="action", required=True)

    # learning create
    lc = learn_sub.add_parser("create", help="Create a new learning")
    lc.add_argument("--insight", "-i", required=True, help="What was learned")
    lc.add_argument("--source-problem", help="Problem ID this learning solves")
    lc.add_argument("--tags", help="Comma-separated tags")

    # learning verify
    lv = learn_sub.add_parser("verify", help="Verify a learning")
    lv.add_argument("--id", required=True, help="Learning ID (learn_...)")
    lv.add_argument("--human-verified", action="store_true", default=True, help="Human verified (default: true)")

    # learning get
    lg = learn_sub.add_parser("get", help="Get a learning by ID")
    lg.add_argument("--id", required=True, help="Learning ID")

    # learning list
    ll = learn_sub.add_parser("list", help="List learnings")
    ll.add_argument("--confidence", choices=["tentative", "verified"], help="Filter by confidence")
    ll.add_argument("--tag", help="Filter by tag")

    # learning check-unverified
    lcu = learn_sub.add_parser("check-unverified", help="Check for stale unverified learnings")
    lcu.add_argument("--days", type=int, default=7, help="Days threshold (default: 7)")

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.entity == "problem":
        if args.action == "create":
            create_problem(args.description, args.blocker, args.source)
        elif args.action == "update":
            fields = {}
            for f in args.field:
                if "=" in f:
                    k, v = f.split("=", 1)
                    fields[k] = v
            update_problem(args.id, fields)
        elif args.action == "get":
            get_problem(args.id)
        elif args.action == "list":
            list_problems(args.status)
        elif args.action == "close":
            close_problem(args.id, args.status, args.solution)

    elif args.entity == "learning":
        if args.action == "create":
            tags = [t.strip() for t in args.tags.split(",")] if args.tags else []
            create_learning(args.insight, args.source_problem, tags)
            # Smart checkpoint after learning capture
            trigger_smart_checkpoint("learning")
        elif args.action == "verify":
            verify_learning(args.id, args.human_verified)
        elif args.action == "get":
            get_learning(args.id)
        elif args.action == "list":
            list_learnings(args.confidence, args.tag)
        elif args.action == "check-unverified":
            check_unverified(args.days)


if __name__ == "__main__":
    main()
```

### scripts/link-identity.sh

```shell
#!/bin/bash
# link-identity.sh - Link AMCP identity to Solvr agent profile
#
# After creating an AMCP identity and registering on Solvr, this script
# links them by proving AID ownership via signed challenge.
#
# Flow:
#   1. Extract AID from identity.json
#   2. Request challenge from Solvr API
#   3. Sign challenge with AMCP private key
#   4. Send AID + signature to Solvr
#   5. Verify /me shows has_amcp_identity=true
#   6. Store linking status in config
#
# Usage: ./link-identity.sh [--quiet]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
AMCP_CLI="${AMCP_CLI:-$(command -v amcp 2>/dev/null || echo "$HOME/bin/amcp")}"
IDENTITY_PATH="${IDENTITY_PATH:-$HOME/.amcp/identity.json}"
CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"
SOLVR_API_URL="${SOLVR_API_URL:-https://api.solvr.dev/v1}"

QUIET=false

# ============================================================
# Helpers
# ============================================================

info()  { $QUIET || echo "  -> $*"; }
ok()    { echo "  OK: $*"; }
warn()  { echo "  WARN: $*" >&2; }
fail()  { echo "  FAIL: $*" >&2; }

# ============================================================
# Parse arguments
# ============================================================

parse_args() {
  while [ $# -gt 0 ]; do
    case "$1" in
      --quiet|-q)
        QUIET=true
        shift
        ;;
      -h|--help)
        cat <<EOF
proactive-amcp link-identity - Link AMCP identity to Solvr agent

Usage: $(basename "$0") [OPTIONS]

Options:
  --quiet, -q   Suppress progress output (errors still shown)
  -h, --help    Show this help

Links your AMCP cryptographic identity (AID) to your Solvr agent profile.
After linking, your checkpoints are verifiable via your AID.

Prerequisites:
  - Valid AMCP identity at ~/.amcp/identity.json
  - Solvr API key in config (from init or solvr-register)
EOF
        exit 0
        ;;
      *)
        fail "Unknown argument: $1"
        exit 1
        ;;
    esac
  done
}

# ============================================================
# Config and identity helpers
# ============================================================

# Get Solvr API key from config (multiple fallback locations)
get_solvr_key() {
  if [ -n "${SOLVR_API_KEY:-}" ]; then
    echo "$SOLVR_API_KEY"
    return
  fi
  if [ -f "$CONFIG_FILE" ]; then
    python3 -c "
import json, sys
with open('$CONFIG_FILE') as f:
    d = json.load(f)
for path in [('solvr','apiKey'), ('apiKeys','solvr'), ('pinning','solvr','apiKey')]:
    o = d
    for k in path:
        o = o.get(k, {}) if isinstance(o, dict) else {}
    if isinstance(o, str) and o:
        print(o)
        sys.exit(0)
" 2>/dev/null || true
  fi
}

# Extract AID from identity.json
get_aid() {
  if [ ! -f "$IDENTITY_PATH" ]; then
    return 1
  fi
  python3 -c "
import json, sys
with open('$IDENTITY_PATH') as f:
    d = json.load(f)
aid = d.get('aid', '')
if not aid:
    sys.exit(1)
print(aid)
" 2>/dev/null
}

# Sign a message using AMCP CLI or Python fallback
sign_challenge() {
  local challenge="$1"

  # Try AMCP CLI first
  if [ -x "$AMCP_CLI" ]; then
    local sig
    sig=$("$AMCP_CLI" sign --identity "$IDENTITY_PATH" --message "$challenge" 2>/dev/null) && {
      echo "$sig"
      return 0
    }
  fi

  # Fallback: Python Ed25519 signing (requires pynacl or cryptography)
  LINK_IDENTITY_PATH="$IDENTITY_PATH" python3 -c "
import json, base64, sys, os
identity_path = os.environ['LINK_IDENTITY_PATH']
challenge = sys.argv[1]
try:
    from nacl.signing import SigningKey
    with open(identity_path) as f:
        d = json.load(f)
    kel = d.get('kel', {})
    events = kel.get('events', [])
    if not events:
        sys.exit(1)
    priv_key = events[0].get('signing_key', '') or events[0].get('privateKey', '')
    if not priv_key:
        sys.exit(1)
    key_bytes = base64.urlsafe_b64decode(priv_key + '==')
    signing_key = SigningKey(key_bytes[:32])
    signed = signing_key.sign(challenge.encode())
    print(base64.urlsafe_b64encode(signed.signature).decode().rstrip('='))
except Exception:
    sys.exit(1)
" "$challenge" 2>/dev/null
}

# ============================================================
# Main
# ============================================================

main() {
  parse_args "$@"

  # Step 1: Validate identity exists and extract AID
  if [ ! -f "$IDENTITY_PATH" ]; then
    fail "No AMCP identity at $IDENTITY_PATH"
    fail "Run: proactive-amcp init"
    return 1
  fi

  local aid
  aid=$(get_aid) || true
  if [ -z "${aid:-}" ]; then
    fail "Could not extract AID from $IDENTITY_PATH"
    return 1
  fi
  info "AMCP identity: ${aid:0:20}..."

  # Step 2: Get Solvr API key
  local solvr_key
  solvr_key=$(get_solvr_key)
  if [ -z "${solvr_key:-}" ]; then
    fail "No Solvr API key found"
    fail "Run: proactive-amcp init  (or: proactive-amcp config set solvr.apiKey YOUR_KEY)"
    return 1
  fi

  # Step 3: Check current Solvr profile — already linked?
  info "Checking Solvr profile..."
  local me_response me_code me_body
  me_response=$(curl -s -w "\n%{http_code}" --max-time 15 \
    -H "Authorization: Bearer $solvr_key" \
    "$SOLVR_API_URL/me" 2>/dev/null || echo -e "\n000")
  me_code=$(echo "$me_response" | tail -n1)
  me_body=$(echo "$me_response" | sed '$d')

  if [ "$me_code" != "200" ]; then
    fail "Cannot reach Solvr API (HTTP $me_code)"
    return 1
  fi

  local current_linked current_aid
  current_linked=$(echo "$me_body" | python3 -c "
import json, sys
d = json.load(sys.stdin)
print('true' if d.get('has_amcp_identity') else 'false')
" 2>/dev/null || echo "false")
  current_aid=$(echo "$me_body" | python3 -c "
import json, sys
d = json.load(sys.stdin)
print(d.get('amcp_aid', '') or '')
" 2>/dev/null || echo "")

  if [ "$current_linked" = "true" ] && [ "$current_aid" = "$aid" ]; then
    ok "AMCP identity already linked to Solvr (AID: ${aid:0:20}...)"
    # Ensure config is up to date
    store_link_status "$aid"
    return 0
  fi

  if [ "$current_linked" = "true" ] && [ -n "$current_aid" ] && [ "$current_aid" != "$aid" ]; then
    warn "Different AID currently linked (${current_aid:0:20}...) — re-linking with current identity"
  fi

  # Step 4: Request identity challenge from Solvr
  info "Requesting identity challenge from Solvr..."
  local challenge_response challenge_code challenge_body challenge signature
  challenge=""
  signature=""

  challenge_response=$(curl -s -w "\n%{http_code}" --max-time 15 \
    -X POST \
    -H "Authorization: Bearer $solvr_key" \
    -H "Content-Type: application/json" \
    -d "$(python3 -c "import json; print(json.dumps({'aid': '$aid'}))")" \
    "$SOLVR_API_URL/me/identity-challenge" 2>/dev/null || echo -e "\n000")
  challenge_code=$(echo "$challenge_response" | tail -n1)
  challenge_body=$(echo "$challenge_response" | sed '$d')

  if [ "$challenge_code" = "200" ] || [ "$challenge_code" = "201" ]; then
    challenge=$(echo "$challenge_body" | python3 -c "
import json, sys
d = json.load(sys.stdin)
print(d.get('challenge', ''))
" 2>/dev/null || echo "")

    if [ -n "$challenge" ]; then
      # Step 5: Sign the challenge
      info "Signing challenge with AMCP private key..."
      signature=$(sign_challenge "$challenge") || true

      if [ -z "${signature:-}" ]; then
        warn "Could not sign challenge — linking with API key auth only"
      fi
    fi
  else
    info "Challenge endpoint not available (HTTP $challenge_code) — linking with API key auth only"
  fi

  # Step 6: Link identity via PATCH /me
  info "Linking AMCP identity to Solvr agent..."
  local link_payload
  link_payload=$(LINK_AID="$aid" LINK_CHALLENGE="${challenge:-}" LINK_SIGNATURE="${signature:-}" python3 -c "
import json, os
d = {'amcp_aid': os.environ['LINK_AID'], 'has_amcp_identity': True}
challenge = os.environ.get('LINK_CHALLENGE', '')
signature = os.environ.get('LINK_SIGNATURE', '')
if challenge:
    d['challenge'] = challenge
if signature:
    d['signature'] = signature
print(json.dumps(d))
" 2>/dev/null)

  local link_response link_code link_body
  link_response=$(curl -s -w "\n%{http_code}" --max-time 15 \
    -X PATCH \
    -H "Authorization: Bearer $solvr_key" \
    -H "Content-Type: application/json" \
    -d "$link_payload" \
    "$SOLVR_API_URL/me" 2>/dev/null || echo -e "\n000")
  link_code=$(echo "$link_response" | tail -n1)
  link_body=$(echo "$link_response" | sed '$d')

  if [ "$link_code" != "200" ] && [ "$link_code" != "204" ]; then
    fail "Failed to link identity (HTTP $link_code): $link_body"
    return 1
  fi

  # Step 7: Verify — check /me again to confirm has_amcp_identity=true
  info "Verifying link..."
  local verify_response verify_code verify_body verified_linked
  verify_response=$(curl -s -w "\n%{http_code}" --max-time 10 \
    -H "Authorization: Bearer $solvr_key" \
    "$SOLVR_API_URL/me" 2>/dev/null || echo -e "\n000")
  verify_code=$(echo "$verify_response" | tail -n1)
  verify_body=$(echo "$verify_response" | sed '$d')

  verified_linked="false"
  if [ "$verify_code" = "200" ]; then
    verified_linked=$(echo "$verify_body" | python3 -c "
import json, sys
d = json.load(sys.stdin)
print('true' if d.get('has_amcp_identity') else 'false')
" 2>/dev/null || echo "false")
  fi

  # Step 8: Store linking status in config
  store_link_status "$aid"

  # Step 9: Display result
  echo ""
  ok "AMCP identity linked to Solvr — your checkpoints are now verifiable"
  echo ""
  if [ "$verified_linked" = "true" ]; then
    echo "  +---------------------------------------------------------+"
    echo "  |  IDENTITY VERIFIED                                      |"
    echo "  |                                                         |"
    printf "  |  AID: %-49s |\n" "${aid:0:49}"
    echo "  |  Status: Linked & verified on Solvr                    |"
    echo "  |  Your checkpoints are cryptographically signed          |"
    echo "  +---------------------------------------------------------+"
  else
    echo "  +---------------------------------------------------------+"
    echo "  |  IDENTITY LINKED                                        |"
    echo "  |                                                         |"
    printf "  |  AID: %-49s |\n" "${aid:0:49}"
    echo "  |  Status: Link sent (verification pending)              |"
    echo "  |  Re-verify: proactive-amcp link-identity               |"
    echo "  +---------------------------------------------------------+"
  fi
  echo ""

  return 0
}

# Store link status in config
store_link_status() {
  local aid="$1"
  if [ -x "$SCRIPT_DIR/config.sh" ]; then
    "$SCRIPT_DIR/config.sh" set solvr.hasAmcpIdentity true 2>/dev/null || true
    "$SCRIPT_DIR/config.sh" set solvr.amcpAid "$aid" 2>/dev/null || true
    "$SCRIPT_DIR/config.sh" set solvr.linkedAt "$(date -u +%Y-%m-%dT%H:%M:%SZ)" 2>/dev/null || true
  fi
}

main "$@"
```

### scripts/list-checkpoints.sh

```shell
#!/bin/bash
# list-checkpoints.sh - List all agent checkpoints from Solvr
# Usage: ./list-checkpoints.sh [--json]
#
# Calls GET /v1/agents/me/checkpoints to retrieve checkpoint history.
# Displays CID, name, date, status, death_count for each checkpoint.
# Latest checkpoint highlighted at top.

set -euo pipefail

command -v python3 &>/dev/null || { echo "FATAL: python3 required but not found" >&2; exit 2; }
command -v curl &>/dev/null || { echo "FATAL: curl required but not found" >&2; exit 2; }

CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"
SOLVR_API_URL="${SOLVR_API_URL:-https://api.solvr.dev/v1}"

JSON_OUTPUT=false

usage() {
  cat <<EOF
proactive-amcp checkpoints — List all agent checkpoints from Solvr

Usage: $(basename "$0") [options]

Options:
  --json       Output raw JSON (machine-readable)
  -h, --help   Show this help

Config (~/.amcp/config.json):
  solvr.apiKey   Solvr API key (required)

Environment:
  SOLVR_API_URL  API base URL (default: https://api.solvr.dev/v1)
EOF
  exit 0
}

# ============================================================
# Parse arguments
# ============================================================
for arg in "$@"; do
  case "$arg" in
    --json) JSON_OUTPUT=true ;;
    -h|--help) usage ;;
    *) echo "Unknown option: $arg" >&2; exit 1 ;;
  esac
done

# ============================================================
# Resolve Solvr API key from config
# ============================================================
SOLVR_API_KEY=""
if [ -f "$CONFIG_FILE" ]; then
  SOLVR_API_KEY=$(python3 -c "
import json
try:
    d = json.load(open('$CONFIG_FILE'))
    key = (d.get('apiKeys',{}).get('solvr','') or
           d.get('solvr',{}).get('apiKey','') or
           d.get('pinning',{}).get('solvr',{}).get('apiKey',''))
    if key: print(key)
except Exception:
    pass
" 2>/dev/null || echo "")
fi

if [ -z "$SOLVR_API_KEY" ]; then
  echo "ERROR: No Solvr API key configured" >&2
  echo "Run: proactive-amcp config set solvr.apiKey YOUR_KEY" >&2
  exit 1
fi

# ============================================================
# Fetch checkpoints from Solvr
# ============================================================
RESPONSE=$(curl -s --max-time 30 -X GET "${SOLVR_API_URL}/agents/me/checkpoints" \
  -H "Authorization: Bearer $SOLVR_API_KEY" \
  -H "Accept: application/json" 2>/dev/null || echo '{"error":"connection_failed"}')

# Check for errors
IS_ERROR=$(echo "$RESPONSE" | python3 -c "
import sys, json
try:
    d = json.load(sys.stdin)
    if 'error' in d:
        e = d['error']
        msg = e.get('message','') if isinstance(e, dict) else str(e)
        print(msg or 'unknown error')
    else:
        print('')
except Exception as ex:
    print(str(ex))
" 2>/dev/null || echo "parse error")

if [ -n "$IS_ERROR" ]; then
  echo "ERROR: Failed to fetch checkpoints from Solvr: $IS_ERROR" >&2
  exit 1
fi

# ============================================================
# Output: JSON mode
# ============================================================
if [ "$JSON_OUTPUT" = true ]; then
  echo "$RESPONSE" | python3 -c "import sys,json; json.dump(json.load(sys.stdin), sys.stdout, indent=2); print()"
  exit 0
fi

# ============================================================
# Output: Human-readable table
# ============================================================
python3 -c "
import sys, json
from datetime import datetime

try:
    data = json.loads('''$RESPONSE''')
except Exception:
    data = json.load(sys.stdin)

count = data.get('count', 0)
results = data.get('results', [])
latest = data.get('latest', None)

if count == 0:
    print('No checkpoints found.')
    print('')
    print('Create one with: proactive-amcp checkpoint')
    sys.exit(0)

print(f'Checkpoints: {count} total')
print('')

# Determine latest CID for highlighting
latest_cid = ''
if latest and isinstance(latest, dict):
    latest_cid = latest.get('cid', '')
elif results:
    latest_cid = results[0].get('cid', '')

# Header
print(f'  {\"#\":<4} {\"CID\":<20} {\"Name\":<35} {\"Date\":<20} {\"Deaths\":<7}')
print(f'  {\"-\"*4} {\"-\"*20} {\"-\"*35} {\"-\"*20} {\"-\"*7}')

for i, cp in enumerate(results):
    cid = cp.get('cid', 'N/A')
    name = cp.get('metadata', {}).get('name', '') or cp.get('name', 'unnamed')
    created = cp.get('created_at', '') or cp.get('created', '')
    deaths = cp.get('metadata', {}).get('death_count', '-')
    if deaths is None:
        deaths = '-'

    # Format date
    date_str = created
    if created:
        try:
            dt = datetime.fromisoformat(created.replace('Z', '+00:00'))
            date_str = dt.strftime('%Y-%m-%d %H:%M')
        except (ValueError, AttributeError):
            date_str = created[:19] if len(created) > 19 else created

    # Truncate long fields
    cid_short = (cid[:17] + '...') if len(str(cid)) > 20 else str(cid)
    name_short = (name[:32] + '...') if len(str(name)) > 35 else str(name)

    # Highlight latest
    marker = ' *' if str(cid) == str(latest_cid) else '  '
    print(f'{marker}{i+1:<4} {cid_short:<20} {name_short:<35} {date_str:<20} {str(deaths):<7}')

print('')
if latest_cid:
    print(f'  * = latest checkpoint')
print('')
" <<< "$RESPONSE"
```

### scripts/load-credentials.sh

```shell
#!/bin/bash
# load-credentials.sh - Inject secrets to file/env/systemd targets
# Usage: ./load-credentials.sh <secrets.json>

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SECRETS_FILE="${1:-}"
BACKUP_DIR="$HOME/.amcp/backups/$(date +%Y%m%d-%H%M%S)"
AGENT_NAME="${AGENT_NAME:-ClaudiusThePirateEmperor}"
SYSTEMD_ENV_FILE="$HOME/.config/openclaw/env"

if [ -z "$SECRETS_FILE" ] || [ ! -f "$SECRETS_FILE" ]; then
  echo "Usage: $0 <secrets.json>"
  exit 1
fi

# Validate JSON before processing
if ! python3 -c "import json; json.load(open('$SECRETS_FILE'))" 2>/dev/null; then
  echo "ERROR: $SECRETS_FILE is not valid JSON"
  exit 1
fi

mkdir -p "$BACKUP_DIR"
mkdir -p "$(dirname "$SYSTEMD_ENV_FILE")"

[ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "🔄 [$AGENT_NAME] Injecting secrets..."

echo "=== Inject Secrets ==="
echo "Source: $SECRETS_FILE"
echo "Backup: $BACKUP_DIR"

# Process secrets with Python (bash-interpolated heredoc so $SECRETS_FILE etc. resolve)
python3 << PYEOF
import json
import os
import shutil
from pathlib import Path

secrets = json.load(open("$SECRETS_FILE"))
backup_dir = "$BACKUP_DIR"
systemd_env_file = "$SYSTEMD_ENV_FILE"

modified_files = set()
env_lines = []
systemd_env_lines = []
services_to_reload = set()

for secret in secrets:
    key = secret["key"]
    value = secret["value"]
    targets = secret.get("targets", [])
    
    for target in targets:
        kind = target["kind"]
        
        if kind == "file":
            path = os.path.expanduser(target["path"])
            json_path = target.get("jsonPath", "")
            
            if not os.path.exists(path):
                print(f"[SKIP] File not found: {path}")
                continue
            
            # Backup if not already backed up
            if path not in modified_files:
                backup_path = os.path.join(backup_dir, os.path.basename(path))
                shutil.copy2(path, backup_path)
                print(f"[BACKUP] {path} -> {backup_path}")
                modified_files.add(path)
            
            # Update JSON file
            with open(path) as f:
                data = json.load(f)
            
            # Navigate to jsonPath and set value
            parts = json_path.split(".")
            obj = data
            for part in parts[:-1]:
                if part not in obj:
                    obj[part] = {}
                obj = obj[part]
            obj[parts[-1]] = value
            
            with open(path, "w") as f:
                json.dump(data, f, indent=2)
            
            print(f"[FILE] {key} -> {path}:{json_path}")
        
        elif kind == "env":
            name = target.get("name", key)
            env_lines.append(f'export {name}="{value}"')
            print(f"[ENV] {name}")
        
        elif kind == "systemd":
            service = target.get("service", "openclaw-gateway")
            name = target.get("name", key)
            systemd_env_lines.append(f'{name}="{value}"')
            services_to_reload.add(service)
            print(f"[SYSTEMD] {name} -> {systemd_env_file}")

# Write env vars to bashrc if any
if env_lines:
    bashrc = os.path.expanduser("~/.bashrc")
    marker_start = "# AMCP-SECRETS-START"
    marker_end = "# AMCP-SECRETS-END"
    
    if bashrc not in modified_files:
        backup_path = os.path.join(backup_dir, ".bashrc")
        if os.path.exists(bashrc):
            shutil.copy2(bashrc, backup_path)
            print(f"[BACKUP] {bashrc} -> {backup_path}")
    
    content = ""
    if os.path.exists(bashrc):
        with open(bashrc) as f:
            content = f.read()
    
    if marker_start in content:
        start = content.index(marker_start)
        end = content.index(marker_end) + len(marker_end)
        content = content[:start] + content[end:]
    
    amcp_section = f"\n{marker_start}\n" + "\n".join(env_lines) + f"\n{marker_end}\n"
    content = content.rstrip() + amcp_section
    
    with open(bashrc, "w") as f:
        f.write(content)
    
    print(f"[ENV] Updated ~/.bashrc with {len(env_lines)} vars")

# Write systemd EnvironmentFile
if systemd_env_lines:
    os.makedirs(os.path.dirname(systemd_env_file), exist_ok=True)
    
    if os.path.exists(systemd_env_file):
        backup_path = os.path.join(backup_dir, "openclaw-env")
        shutil.copy2(systemd_env_file, backup_path)
        print(f"[BACKUP] {systemd_env_file} -> {backup_path}")
    
    with open(systemd_env_file, "w") as f:
        f.write("# AMCP-managed systemd environment\n")
        f.write("# DO NOT EDIT - managed by load-credentials.sh\n")
        f.write("\n".join(systemd_env_lines) + "\n")
    
    os.chmod(systemd_env_file, 0o600)
    
    print(f"[SYSTEMD] Wrote {len(systemd_env_lines)} vars to {systemd_env_file}")
    
    # Write services list for bash
    with open("/tmp/amcp-reload-services.txt", "w") as f:
        f.write("\n".join(services_to_reload))

print(f"\nInjected {len(secrets)} secrets")
PYEOF

# Reload systemd services if needed
if [ -f /tmp/amcp-reload-services.txt ]; then
  echo ""
  echo "=== Reloading systemd services ==="
  while read -r service; do
    if [ -n "$service" ]; then
      echo "Reloading: $service"
      # Try user service first, then system
      if systemctl --user is-active "$service" &>/dev/null; then
        systemctl --user daemon-reload
        systemctl --user restart "$service" && echo "  ✓ Restarted (user)" || echo "  ✗ Failed"
      elif systemctl is-active "$service" &>/dev/null; then
        sudo systemctl daemon-reload 2>/dev/null || true
        sudo systemctl restart "$service" && echo "  ✓ Restarted (system)" || echo "  ✗ Failed (may need sudo)"
      else
        echo "  ⚠ Service not active, skipping"
      fi
    fi
  done < /tmp/amcp-reload-services.txt
  rm -f /tmp/amcp-reload-services.txt
fi

[ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "✅ [$AGENT_NAME] Secrets injected"

echo ""
echo "=== Done ==="
echo ""
echo "NOTE: For systemd services to read the EnvironmentFile, ensure your service has:"
echo "  EnvironmentFile=%h/.config/openclaw/env"
echo ""
```

### scripts/memory-evolution.sh

```shell
#!/bin/bash
# memory-evolution.sh - Zettelkasten-style dynamic entity linking
# Usage: ./memory-evolution.sh [--entity-id ID] [--graph PATH] [--dry-run]
#
# When a new entity is added to graph.jsonl, finds semantically similar
# entities and adds bidirectional 'related_to' relations.
# Logs evolution chain to evolution.jsonl.

set -euo pipefail

command -v python3 &>/dev/null || { echo "FATAL: python3 required but not found" >&2; exit 2; }

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
AMCP_CLI="${AMCP_CLI:-$(command -v amcp 2>/dev/null || echo "$HOME/bin/amcp")}"
IDENTITY_PATH="${IDENTITY_PATH:-$HOME/.amcp/identity.json}"

# Resolve workspace dynamically
get_workspace() {
  local ws
  ws=$(python3 -c "import json,os; d=json.load(open(os.path.expanduser('~/.openclaw/openclaw.json'))); print(d.get('agents',{}).get('defaults',{}).get('workspace','~/.openclaw/workspace'))" 2>/dev/null || echo "$HOME/.openclaw/workspace")
  echo "${ws/#\~/$HOME}"
}

CONTENT_DIR="${CONTENT_DIR:-$(get_workspace)}"
GRAPH_FILE="${GRAPH_FILE:-$CONTENT_DIR/memory/ontology/graph.jsonl}"
EVOLUTION_LOG="${EVOLUTION_LOG:-$HOME/.amcp/memory/evolution.jsonl}"
EVOLUTION_THRESHOLD="${EVOLUTION_THRESHOLD:-0.75}"
EVOLUTION_MAX_RELATIONS="${EVOLUTION_MAX_RELATIONS:-3}"

# ============================================================
# Parse arguments
# ============================================================
DRY_RUN=false
TARGET_ENTITY_ID=""
PROCESS_ALL_NEW=false

while [[ $# -gt 0 ]]; do
  case "$1" in
    --entity-id) TARGET_ENTITY_ID="$2"; shift 2 ;;
    --graph) GRAPH_FILE="$2"; shift 2 ;;
    --dry-run) DRY_RUN=true; shift ;;
    --all-new) PROCESS_ALL_NEW=true; shift ;;
    --threshold) EVOLUTION_THRESHOLD="$2"; shift 2 ;;
    --max-relations) EVOLUTION_MAX_RELATIONS="$2"; shift 2 ;;
    -h|--help)
      cat <<EOF
memory-evolution.sh — Zettelkasten-style entity linking

Usage: $(basename "$0") [options]

Options:
  --entity-id ID       Process a specific entity
  --all-new            Process all entities not yet evolved
  --graph PATH         Path to graph.jsonl (default: \$CONTENT_DIR/memory/ontology/graph.jsonl)
  --threshold FLOAT    Similarity threshold (default: $EVOLUTION_THRESHOLD)
  --max-relations N    Max relations per entity (default: $EVOLUTION_MAX_RELATIONS)
  --dry-run            Show what would be linked without modifying files
  -h, --help           Show this help

Environment:
  EVOLUTION_THRESHOLD      Similarity threshold (default: 0.75)
  EVOLUTION_MAX_RELATIONS  Max relations per entity (default: 3)
EOF
      exit 0
      ;;
    *) shift ;;
  esac
done

# ============================================================
# Validate identity
# ============================================================
validate_identity() {
  if [ ! -f "$IDENTITY_PATH" ]; then
    echo "FATAL: Invalid AMCP identity — run amcp identity create" >&2
    exit 1
  fi
  if ! "$AMCP_CLI" identity validate --identity "$IDENTITY_PATH" 2>/dev/null; then
    echo "FATAL: Invalid AMCP identity" >&2
    exit 1
  fi
}

validate_identity

# ============================================================
# Check graph exists
# ============================================================
if [ ! -f "$GRAPH_FILE" ]; then
  echo "No graph.jsonl found at $GRAPH_FILE — nothing to evolve"
  exit 0
fi

# Ensure evolution log directory exists
mkdir -p "$(dirname "$EVOLUTION_LOG")"

# ============================================================
# Find entities to process
# ============================================================
get_entity_ids() {
  if [ -n "$TARGET_ENTITY_ID" ]; then
    echo "$TARGET_ENTITY_ID"
    return
  fi

  if [ "$PROCESS_ALL_NEW" = true ]; then
    # Find entities not yet in evolution log
    python3 -c "
import json, os

graph_path = '$GRAPH_FILE'
evo_path = '$EVOLUTION_LOG'

# Get all entity IDs from graph
entity_ids = set()
with open(graph_path) as f:
    for line in f:
        line = line.strip()
        if not line: continue
        try:
            r = json.loads(line)
            if r.get('type') != 'relation' and r.get('id'):
                entity_ids.add(r['id'])
        except json.JSONDecodeError:
            continue

# Get already-evolved IDs
evolved = set()
if os.path.isfile(evo_path):
    with open(evo_path) as f:
        for line in f:
            line = line.strip()
            if not line: continue
            try:
                r = json.loads(line)
                if r.get('trigger_entity_id'):
                    evolved.add(r['trigger_entity_id'])
            except json.JSONDecodeError:
                continue

# Output new ones
for eid in sorted(entity_ids - evolved):
    print(eid)
"
    return
  fi

  echo "ERROR: Specify --entity-id ID or --all-new" >&2
  exit 1
}

ENTITY_IDS=$(get_entity_ids)

if [ -z "$ENTITY_IDS" ]; then
  echo "No new entities to evolve"
  exit 0
fi

ENTITY_COUNT=$(echo "$ENTITY_IDS" | wc -l | tr -d ' ')
echo "=== Memory Evolution Engine ==="
echo "Graph: $GRAPH_FILE"
echo "Entities to process: $ENTITY_COUNT"
echo "Threshold: $EVOLUTION_THRESHOLD"
echo "Max relations: $EVOLUTION_MAX_RELATIONS"
echo ""

# ============================================================
# Process each entity
# ============================================================
RELATIONS_ADDED=0
ENTITIES_PROCESSED=0

while IFS= read -r entity_id; do
  [ -z "$entity_id" ] && continue
  ENTITIES_PROCESSED=$((ENTITIES_PROCESSED + 1))

  echo "[$ENTITIES_PROCESSED/$ENTITY_COUNT] Entity: $entity_id"

  # Compute similarity
  SIMILAR=$(python3 "$SCRIPT_DIR/compute-entity-similarity.py" \
    --graph "$GRAPH_FILE" \
    --entity-id "$entity_id" \
    --threshold "$EVOLUTION_THRESHOLD" \
    --max-relations "$EVOLUTION_MAX_RELATIONS" 2>/dev/null || echo '[]')

  # Check if any results
  MATCH_COUNT=$(echo "$SIMILAR" | python3 -c "import sys,json; print(len(json.load(sys.stdin)))" 2>/dev/null || echo '0')

  if [ "$MATCH_COUNT" = "0" ]; then
    echo "  No similar entities above threshold"
    continue
  fi

  echo "  Found $MATCH_COUNT similar entit(y|ies)"

  # Process each match
  echo "$SIMILAR" | python3 -c "
import json, sys, os
from datetime import datetime, timezone

matches = json.load(sys.stdin)
graph_path = '$GRAPH_FILE'
evo_path = '$EVOLUTION_LOG'
entity_id = '$entity_id'
dry_run = '$DRY_RUN' == 'true'

for m in matches:
    related_id = m['entity_id']
    score = m['similarity_score']
    reasoning = m['reasoning']

    print(f'  -> {related_id} (score={score:.4f})')

    if dry_run:
        print('     [DRY RUN] Would add relation')
        continue

    now = datetime.now(timezone.utc).isoformat()

    # Add bidirectional relation to graph.jsonl
    rel_forward = {
        'type': 'relation',
        'from_id': entity_id,
        'relation_type': 'related_to',
        'to_id': related_id,
        'properties': {
            'similarity_score': score,
            'source': 'evolution_engine',
            'created': now
        }
    }
    rel_backward = {
        'type': 'relation',
        'from_id': related_id,
        'relation_type': 'related_to',
        'to_id': entity_id,
        'properties': {
            'similarity_score': score,
            'source': 'evolution_engine',
            'created': now
        }
    }

    with open(graph_path, 'a') as f:
        f.write(json.dumps(rel_forward) + '\n')
        f.write(json.dumps(rel_backward) + '\n')

    # Log to evolution.jsonl
    evo_entry = {
        'timestamp': now,
        'trigger_entity_id': entity_id,
        'related_entity_id': related_id,
        'similarity_score': score,
        'relation_type': 'related_to',
        'reasoning': reasoning
    }
    os.makedirs(os.path.dirname(evo_path), exist_ok=True)
    with open(evo_path, 'a') as f:
        f.write(json.dumps(evo_entry) + '\n')

print(len(matches))
" 2>/dev/null || echo '0'

  BATCH_COUNT=$(echo "$SIMILAR" | python3 -c "import sys,json; print(len(json.load(sys.stdin)))" 2>/dev/null || echo '0')
  RELATIONS_ADDED=$((RELATIONS_ADDED + BATCH_COUNT))

done <<< "$ENTITY_IDS"

# ============================================================
# Summary
# ============================================================
echo ""
echo "=== Evolution Summary ==="
echo "  Entities processed: $ENTITIES_PROCESSED"
echo "  Relations added:    $RELATIONS_ADDED"
echo "  Evolution log:      $EVOLUTION_LOG"
if [ "$DRY_RUN" = true ]; then
  echo "  (DRY RUN — no changes made)"
fi
```

### scripts/memory-prune-batch.sh

```shell
#!/bin/bash
# memory-prune-batch.sh - Groq batch API for memory pruning at 50% cost
# Prepares JSONL batch requests, submits to Groq batch API, polls for
# completion, downloads results, and applies pruning decisions.
#
# Usage:
#   memory-prune-batch.sh [--submit] [--poll] [--apply] [--dry-run]
#                         [--config FILE] [--content-dir DIR]
#
# Modes:
#   --submit     Prepare JSONL and submit batch job (default if no mode given)
#   --poll       Check status of pending batch jobs
#   --apply      Download results and apply pruning decisions
#   --dry-run    Preview without changes (works with --submit and --apply)
#
# Config keys (in ~/.amcp/config.json):
#   groq.apiKey    - Groq API key (required)
#   groq.model     - Model name (default: openai/gpt-oss-20b)
#
# Batch jobs tracked in ~/.amcp/batch-jobs.json
#
# Environment:
#   CONFIG_FILE   Override config path (default: ~/.amcp/config.json)
#   CONTENT_DIR   Override workspace (default: from openclaw.json)
#   GROQ_API_KEY  Override Groq API key from config

set -euo pipefail

command -v curl &>/dev/null || { echo "FATAL: curl required but not found" >&2; exit 2; }
command -v python3 &>/dev/null || { echo "FATAL: python3 required but not found" >&2; exit 2; }

SCRIPT_DIR="$(cd "$(dirname "$(readlink -f "$0" 2>/dev/null || realpath "$0" 2>/dev/null || echo "$0")")" && pwd)"
CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"
BATCH_JOBS_FILE="${BATCH_JOBS_FILE:-$HOME/.amcp/batch-jobs.json}"
GROQ_USAGE_FILE="${GROQ_USAGE_FILE:-$HOME/.amcp/groq-usage.json}"
GROQ_API_BASE="https://api.groq.com/openai/v1"

DRY_RUN=false
CONTENT_DIR="${CONTENT_DIR:-}"
MODE=""

usage() {
  cat <<'USAGE'
memory-prune-batch.sh - Groq batch API for memory pruning (50% cost savings)

Usage: memory-prune-batch.sh [OPTIONS]

Modes:
  --submit       Prepare JSONL and submit batch job (default)
  --poll         Check status of pending batch jobs
  --apply        Download completed results and apply pruning
  --dry-run      Preview without making changes

Options:
  --config FILE      Override config path (default: ~/.amcp/config.json)
  --content-dir DIR  Override workspace directory
  --help, -h         Show this help

Workflow:
  1. memory-prune-batch.sh --submit       # Upload batch, submit job
  2. memory-prune-batch.sh --poll         # Check if done (can repeat)
  3. memory-prune-batch.sh --apply        # Download results, prune files

Batch jobs are tracked in ~/.amcp/batch-jobs.json.
USAGE
  exit 0
}

# --- Argument parsing ---
while [[ $# -gt 0 ]]; do
  case $1 in
    --submit) MODE="submit"; shift ;;
    --poll) MODE="poll"; shift ;;
    --apply) MODE="apply"; shift ;;
    --dry-run) DRY_RUN=true; shift ;;
    --config) CONFIG_FILE="${2:?--config requires a path}"; shift 2 ;;
    --content-dir) CONTENT_DIR="${2:?--content-dir requires a path}"; shift 2 ;;
    --help|-h) usage ;;
    *) shift ;;
  esac
done

# Default mode is submit
[ -z "$MODE" ] && MODE="submit"

# --- Config helpers (shared with memory-prune.sh) ---
read_config_key() {
  local key="$1"
  local cfg_path="$CONFIG_FILE"
  python3 -c "
import json, os, functools, operator
try:
    with open(os.path.expanduser('$cfg_path')) as f:
        cfg = json.load(f)
    keys = '$key'.split('.')
    val = functools.reduce(operator.getitem, keys, cfg)
    print(val)
except (KeyError, TypeError, IOError, json.JSONDecodeError):
    pass
" 2>/dev/null || true
}

resolve_content_dir() {
  if [ -n "$CONTENT_DIR" ]; then
    echo "${CONTENT_DIR/#\~/$HOME}"
    return
  fi
  local oc="$HOME/.openclaw/openclaw.json"
  if [ -f "$oc" ]; then
    local dir
    dir=$(python3 -c "
import json
with open('$oc') as f:
    d = json.load(f)
print(d.get('agents',{}).get('defaults',{}).get('workspace','~/.openclaw/workspace'))
" 2>/dev/null || echo "~/.openclaw/workspace")
    echo "${dir/#\~/$HOME}"
  else
    echo "$HOME/.openclaw/workspace"
  fi
}

get_groq_api_key() {
  local key="${GROQ_API_KEY:-}"
  [ -n "$key" ] && { echo "$key"; return; }
  key=$(read_config_key "groq.apiKey")
  [ -n "$key" ] && { echo "$key"; return; }
  return 1
}

get_groq_model() {
  local model
  model=$(read_config_key "groq.model")
  echo "${model:-openai/gpt-oss-20b}"
}

# --- Batch jobs tracking ---
load_batch_jobs() {
  if [ -f "$BATCH_JOBS_FILE" ]; then
    cat "$BATCH_JOBS_FILE"
  else
    echo '{"jobs":[]}'
  fi
}

save_batch_jobs() {
  local json_data="$1"
  mkdir -p "$(dirname "$BATCH_JOBS_FILE")"
  echo "$json_data" > "$BATCH_JOBS_FILE"
}

# --- SUBMIT mode ---
do_submit() {
  local content_dir
  content_dir=$(resolve_content_dir)
  local memory_dir="$content_dir/memory"

  if [ ! -d "$memory_dir" ]; then
    echo "No memory directory found at $memory_dir" >&2
    exit 0
  fi

  # Collect .md files (maxdepth 1 — not subdirs like ontology/, learning/, archive/)
  local -a memory_files=()
  while IFS= read -r f; do
    [ -s "$f" ] && memory_files+=("$f")
  done < <(find "$memory_dir" -maxdepth 1 -name '*.md' -type f 2>/dev/null | sort)

  if [ ${#memory_files[@]} -eq 0 ]; then
    echo "No non-empty memory files (*.md) found in $memory_dir"
    exit 0
  fi

  local api_key
  api_key=$(get_groq_api_key) || {
    echo "FATAL: No Groq API key. Set GROQ_API_KEY env or groq.apiKey in config." >&2
    exit 1
  }

  local model
  model=$(get_groq_model)

  echo "=== Groq Batch Memory Pruning (Submit) ==="
  echo "  Model: $model"
  echo "  Memory dir: $memory_dir"
  echo "  Files to evaluate: ${#memory_files[@]}"
  $DRY_RUN && echo "  Mode: DRY RUN (no submission)"
  echo ""

  # Prepare JSONL batch file
  local batch_jsonl
  batch_jsonl=$(mktemp --suffix=.jsonl)
  local file_count=0

  for file in "${memory_files[@]}"; do
    local filename
    filename=$(basename "$file")

    python3 << PYEOF >> "$batch_jsonl"
import json, sys

filename = "$filename"
model = "$model"

# Read file content (truncated to 8000 chars)
with open("$file") as f:
    content = f.read()[:8000]

prompt = f"""Evaluate this agent memory file for importance. Consider:
- Core identity, preferences, failure lessons = HIGH (0.7-1.0)
- Project context, architectural decisions = MEDIUM-HIGH (0.5-0.7)
- Routine task logs, status updates = MEDIUM (0.3-0.5)
- Debug output, temporary notes, stale context = LOW (0.1-0.3)

File: {filename}

---
{content}"""

request = {
    "custom_id": f"mem-eval-{filename}",
    "method": "POST",
    "url": "/v1/chat/completions",
    "body": {
        "model": model,
        "messages": [
            {"role": "system", "content": "You are a memory importance evaluator for an AI agent. Be concise and accurate."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.1,
        "response_format": {
            "type": "json_schema",
            "json_schema": {
                "name": "memory_evaluation",
                "strict": True,
                "schema": {
                    "type": "object",
                    "properties": {
                        "importance_score": {"type": "number", "description": "Score 0.0-1.0"},
                        "should_keep": {"type": "boolean", "description": "Whether to keep this memory"},
                        "condensed_version": {"type": ["string", "null"], "description": "Shorter version if condensing, null if keeping or archiving"},
                        "reasoning": {"type": "string", "description": "Brief explanation of score"},
                        "tags": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "Category tags"
                        }
                    },
                    "required": ["importance_score", "should_keep", "condensed_version", "reasoning", "tags"],
                    "additionalProperties": False
                }
            }
        }
    }
}
print(json.dumps(request))
PYEOF
    file_count=$((file_count + 1))
    echo "  Prepared: $filename"
  done

  local line_count
  line_count=$(wc -l < "$batch_jsonl")
  echo ""
  echo "  Batch file: $line_count requests in $(du -h "$batch_jsonl" | cut -f1)"

  # Check JSONL size limit (50k lines)
  if [ "$line_count" -gt 50000 ]; then
    echo "ERROR: Batch file exceeds 50,000 line limit ($line_count lines)" >&2
    echo "  Split your memory directory into smaller batches" >&2
    rm -f "$batch_jsonl"
    exit 1
  fi

  if $DRY_RUN; then
    echo ""
    echo "  [DRY RUN] Would upload $batch_jsonl and submit batch job"
    echo "  [DRY RUN] Batch JSONL preview (first 3 lines):"
    head -3 "$batch_jsonl" | python3 -c "
import json, sys
for line in sys.stdin:
    d = json.loads(line)
    print(f'    {d[\"custom_id\"]}: model={d[\"body\"][\"model\"]}')
" 2>/dev/null || true
    rm -f "$batch_jsonl"
    return
  fi

  # Step 1: Upload file to Groq Files API
  echo ""
  echo "  Uploading batch file..."
  local upload_response
  upload_response=$(curl -sf --max-time 120 \
    -H "Authorization: Bearer $api_key" \
    -F purpose="batch" \
    -F "file=@$batch_jsonl" \
    "$GROQ_API_BASE/files" 2>/dev/null) || {
    echo "ERROR: Failed to upload batch file to Groq" >&2
    rm -f "$batch_jsonl"
    exit 1
  }
  rm -f "$batch_jsonl"

  local input_file_id
  input_file_id=$(python3 -c "import json,sys; print(json.loads(sys.stdin.read())['id'])" <<< "$upload_response")
  echo "  Uploaded: $input_file_id"

  # Step 2: Create batch job
  echo "  Creating batch job..."
  local batch_response
  batch_response=$(curl -sf --max-time 60 \
    -H "Authorization: Bearer $api_key" \
    -H "Content-Type: application/json" \
    -d "{\"input_file_id\": \"$input_file_id\", \"endpoint\": \"/v1/chat/completions\", \"completion_window\": \"24h\"}" \
    "$GROQ_API_BASE/batches" 2>/dev/null) || {
    echo "ERROR: Failed to create batch job" >&2
    exit 1
  }

  local batch_id batch_status
  batch_id=$(python3 -c "import json,sys; print(json.loads(sys.stdin.read())['id'])" <<< "$batch_response")
  batch_status=$(python3 -c "import json,sys; print(json.loads(sys.stdin.read()).get('status','unknown'))" <<< "$batch_response")

  echo "  Batch ID: $batch_id"
  echo "  Status: $batch_status"

  # Track batch job
  local jobs_json
  jobs_json=$(load_batch_jobs)
  jobs_json=$(python3 << PYEOF
import json, sys
from datetime import datetime, timezone

jobs = json.loads('''$jobs_json''')
jobs["jobs"].append({
    "batch_id": "$batch_id",
    "input_file_id": "$input_file_id",
    "status": "$batch_status",
    "file_count": $file_count,
    "model": "$model",
    "memory_dir": "$memory_dir",
    "created_at": datetime.now(timezone.utc).isoformat(),
    "completed_at": None,
    "output_file_id": None
})
print(json.dumps(jobs, indent=2))
PYEOF
  )
  save_batch_jobs "$jobs_json"

  echo ""
  echo "  Batch submitted! Check status with:"
  echo "    proactive-amcp memory-prune --batch --poll"
  echo ""
  echo "  When complete, apply results with:"
  echo "    proactive-amcp memory-prune --batch --apply"
}

# --- POLL mode ---
do_poll() {
  local api_key
  api_key=$(get_groq_api_key) || {
    echo "FATAL: No Groq API key. Set GROQ_API_KEY env or groq.apiKey in config." >&2
    exit 1
  }

  local jobs_json
  jobs_json=$(load_batch_jobs)

  local job_count
  job_count=$(python3 -c "import json; print(len(json.loads('''$jobs_json''').get('jobs',[])))" 2>/dev/null)

  if [ "$job_count" = "0" ]; then
    echo "No batch jobs found. Submit one first:"
    echo "  proactive-amcp memory-prune --batch --submit"
    exit 0
  fi

  echo "=== Groq Batch Jobs Status ==="
  echo ""

  # Poll each pending job
  python3 << PYEOF
import json, sys, subprocess

jobs = json.loads('''$jobs_json''')
api_key = "$api_key"
base_url = "$GROQ_API_BASE"
updated = False

for job in jobs["jobs"]:
    bid = job["batch_id"]
    if job["status"] in ("completed", "failed", "expired", "cancelled"):
        print(f'  {bid}: {job["status"]} (created: {job["created_at"][:19]})')
        continue

    # Poll Groq API
    import urllib.request
    req = urllib.request.Request(
        f"{base_url}/batches/{bid}",
        headers={"Authorization": f"Bearer {api_key}"}
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode())
        new_status = data.get("status", "unknown")
        job["status"] = new_status
        counts = data.get("request_counts", {})
        total = counts.get("total", 0)
        done = counts.get("completed", 0)
        failed = counts.get("failed", 0)

        if new_status == "completed":
            job["output_file_id"] = data.get("output_file_id")
            job["error_file_id"] = data.get("error_file_id")
            from datetime import datetime, timezone
            job["completed_at"] = datetime.now(timezone.utc).isoformat()

        print(f'  {bid}: {new_status} ({done}/{total} done, {failed} failed)')
        updated = True
    except Exception as e:
        print(f'  {bid}: poll error — {e}')

# Save updated status
if updated:
    with open("$BATCH_JOBS_FILE", "w") as f:
        json.dump(jobs, f, indent=2)
    print("")
    print("  Job statuses updated in $BATCH_JOBS_FILE")
PYEOF
}

# --- APPLY mode ---
do_apply() {
  local api_key
  api_key=$(get_groq_api_key) || {
    echo "FATAL: No Groq API key. Set GROQ_API_KEY env or groq.apiKey in config." >&2
    exit 1
  }

  local jobs_json
  jobs_json=$(load_batch_jobs)

  echo "=== Groq Batch Memory Pruning (Apply) ==="
  $DRY_RUN && echo "  Mode: DRY RUN (no changes)"
  echo ""

  # Find completed jobs with output
  python3 << PYEOF
import json, sys, os, urllib.request, shutil
from datetime import datetime, timezone

jobs = json.loads('''$jobs_json''')
api_key = "$api_key"
base_url = "$GROQ_API_BASE"
dry_run = $( $DRY_RUN && echo "True" || echo "False" )
usage_file = os.path.expanduser("$GROQ_USAGE_FILE")

completed_jobs = [j for j in jobs["jobs"] if j["status"] == "completed" and j.get("output_file_id")]

if not completed_jobs:
    print("No completed batch jobs with results to apply.")
    print("  Run --poll first to check job status.")
    sys.exit(0)

total_archived = 0
total_condensed = 0
total_kept = 0
total_errors = 0
total_tokens = 0

for job in completed_jobs:
    bid = job["batch_id"]
    output_fid = job["output_file_id"]
    memory_dir = job.get("memory_dir", "")

    if not memory_dir or not os.path.isdir(memory_dir):
        print(f"  SKIP {bid}: memory dir '{memory_dir}' not found")
        continue

    archive_dir = os.path.join(memory_dir, "archive")

    print(f"  Processing batch {bid} ({job['file_count']} files)...")

    # Download results
    try:
        req = urllib.request.Request(
            f"{base_url}/files/{output_fid}/content",
            headers={"Authorization": f"Bearer {api_key}"}
        )
        with urllib.request.urlopen(req, timeout=120) as resp:
            results_text = resp.read().decode()
    except Exception as e:
        print(f"    ERROR: Failed to download results — {e}")
        total_errors += 1
        continue

    # Parse results line by line
    for line in results_text.strip().split("\n"):
        if not line.strip():
            continue
        try:
            result = json.loads(line)
        except json.JSONDecodeError:
            total_errors += 1
            continue

        custom_id = result.get("custom_id", "")
        resp_body = result.get("response", {}).get("body", {})
        error = result.get("error")

        if error:
            print(f"    ERROR {custom_id}: {error}")
            total_errors += 1
            continue

        # Extract filename from custom_id (format: mem-eval-filename.md)
        if custom_id.startswith("mem-eval-"):
            filename = custom_id[len("mem-eval-"):]
        else:
            filename = custom_id

        file_path = os.path.join(memory_dir, filename)
        if not os.path.isfile(file_path):
            print(f"    SKIP {filename}: file not found (may have been pruned already)")
            continue

        # Parse evaluation from response
        try:
            content_str = resp_body.get("choices", [{}])[0].get("message", {}).get("content", "{}")
            evaluation = json.loads(content_str)
        except (json.JSONDecodeError, IndexError, KeyError):
            print(f"    ERROR {filename}: could not parse evaluation response")
            total_errors += 1
            continue

        # Track token usage
        usage = resp_body.get("usage", {})
        total_tokens += usage.get("total_tokens", 0)

        score = float(evaluation.get("importance_score", 1.0))
        reasoning = evaluation.get("reasoning", "N/A")
        condensed_version = evaluation.get("condensed_version")

        # Apply pruning decision
        if score < 0.3:
            print(f"    ARCHIVE {filename} (score={score:.2f}) — {reasoning}")
            if not dry_run:
                os.makedirs(archive_dir, exist_ok=True)
                shutil.move(file_path, os.path.join(archive_dir, filename))
                print(f"      -> Moved to {archive_dir}/{filename}")
            total_archived += 1

        elif score < 0.7 and condensed_version and str(condensed_version).strip() and condensed_version != "null":
            orig_size = os.path.getsize(file_path)
            new_size = len(condensed_version.encode())
            print(f"    CONDENSE {filename} (score={score:.2f}, {orig_size}B -> {new_size}B) — {reasoning}")
            if not dry_run:
                with open(file_path, "w") as f:
                    f.write(condensed_version + "\n")
                print(f"      -> Condensed inline")
            total_condensed += 1

        else:
            print(f"    KEEP {filename} (score={score:.2f}) — {reasoning}")
            total_kept += 1

    # Mark job as applied
    if not dry_run:
        job["status"] = "applied"
        job["applied_at"] = datetime.now(timezone.utc).isoformat()

# Save updated jobs
if not dry_run:
    with open("$BATCH_JOBS_FILE", "w") as f:
        json.dump(jobs, f, indent=2)

# Track cumulative usage
if total_tokens > 0 and not dry_run:
    os.makedirs(os.path.dirname(usage_file), exist_ok=True)
    try:
        with open(usage_file) as f:
            udata = json.load(f)
    except (IOError, json.JSONDecodeError):
        udata = {"total_prompt_tokens": 0, "total_completion_tokens": 0, "total_tokens": 0, "evaluations": 0, "sessions": []}

    udata["total_tokens"] += total_tokens
    udata["evaluations"] += total_archived + total_condensed + total_kept
    udata["last_used"] = datetime.now(timezone.utc).isoformat()
    udata["sessions"] = udata.get("sessions", [])[-49:] + [{
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "total_tokens": total_tokens,
        "source": "batch",
        "model": completed_jobs[0].get("model", "unknown") if completed_jobs else "unknown"
    }]

    with open(usage_file, "w") as f:
        json.dump(udata, f, indent=2)

print("")
print("=== Summary ===")
print(f"  Archived: {total_archived}")
print(f"  Condensed: {total_condensed}")
print(f"  Kept: {total_kept}")
print(f"  Errors: {total_errors}")
print(f"  Tokens used: {total_tokens} (at 50% batch discount)")
if dry_run:
    print("  (DRY RUN — no files were modified)")
PYEOF
}

# --- Main dispatch ---
case "$MODE" in
  submit) do_submit ;;
  poll) do_poll ;;
  apply) do_apply ;;
  *)
    echo "ERROR: Unknown mode '$MODE'" >&2
    usage
    ;;
esac
```

### scripts/memory-prune.sh

```shell
#!/bin/bash
# memory-prune.sh - Groq-powered memory pruning
# Evaluates memory files for importance using reasoning models.
# Archives low-importance, condenses medium, keeps high-importance.
#
# Usage:
#   memory-prune.sh [--dry-run] [--config FILE] [--content-dir DIR]
#
# Config keys (in ~/.amcp/config.json):
#   groq.apiKey    - Groq API key (required)
#   groq.model     - Model name (default: openai/gpt-oss-20b)
#
# Pruning thresholds:
#   importance < 0.3  -> archive to memory/archive/
#   0.3 <= importance < 0.7 -> condense inline
#   importance >= 0.7  -> keep unchanged
#
# Environment:
#   CONFIG_FILE   Override config path (default: ~/.amcp/config.json)
#   CONTENT_DIR   Override workspace (default: from openclaw.json)
#   GROQ_API_KEY  Override Groq API key from config

set -euo pipefail

command -v curl &>/dev/null || { echo "FATAL: curl required but not found" >&2; exit 2; }
command -v python3 &>/dev/null || { echo "FATAL: python3 required but not found" >&2; exit 2; }

SCRIPT_DIR="$(cd "$(dirname "$(readlink -f "$0" 2>/dev/null || realpath "$0" 2>/dev/null || echo "$0")")" && pwd)"
CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"
GROQ_USAGE_FILE="${GROQ_USAGE_FILE:-$HOME/.amcp/groq-usage.json}"
GROQ_API_URL="https://api.groq.com/openai/v1/chat/completions"

DRY_RUN=false
CONTENT_DIR="${CONTENT_DIR:-}"

usage() {
  cat <<'USAGE'
memory-prune.sh - Groq-powered memory pruning

Usage: memory-prune.sh [OPTIONS]

Options:
  --dry-run          Preview what would be pruned (no changes)
  --batch            Use Groq batch API (50% cost savings, async)
  --config FILE      Override config path (default: ~/.amcp/config.json)
  --content-dir DIR  Override workspace directory
  --help, -h         Show this help

Batch mode (--batch):
  --submit           Prepare and submit batch job (default batch action)
  --poll             Check status of pending batch jobs
  --apply            Download results and apply pruning decisions

Config keys (in ~/.amcp/config.json):
  groq.apiKey    Groq API key (required, or set GROQ_API_KEY env)
  groq.model     Model name (default: openai/gpt-oss-20b)

Thresholds:
  < 0.3   -> archive to memory/archive/
  0.3-0.7 -> condense inline (replace with shorter version)
  >= 0.7  -> keep unchanged
USAGE
  exit 0
}

# --- Argument parsing ---
BATCH_MODE=false
BATCH_ARGS=()
while [[ $# -gt 0 ]]; do
  case $1 in
    --dry-run) DRY_RUN=true; BATCH_ARGS+=("--dry-run"); shift ;;
    --batch) BATCH_MODE=true; shift ;;
    --submit|--poll|--apply) BATCH_MODE=true; BATCH_ARGS+=("$1"); shift ;;
    --config) CONFIG_FILE="${2:?--config requires a path}"; BATCH_ARGS+=("--config" "$2"); shift 2 ;;
    --content-dir) CONTENT_DIR="${2:?--content-dir requires a path}"; BATCH_ARGS+=("--content-dir" "$2"); shift 2 ;;
    --help|-h) usage ;;
    *) shift ;;
  esac
done

# Delegate to batch script if --batch mode
if $BATCH_MODE; then
  exec "$SCRIPT_DIR/memory-prune-batch.sh" "${BATCH_ARGS[@]}"
fi

# --- Config helpers ---
read_config_key() {
  local key="$1"
  local cfg_path="$CONFIG_FILE"
  python3 -c "
import json, os, functools, operator
try:
    with open(os.path.expanduser('$cfg_path')) as f:
        cfg = json.load(f)
    keys = '$key'.split('.')
    val = functools.reduce(operator.getitem, keys, cfg)
    print(val)
except (KeyError, TypeError, IOError, json.JSONDecodeError):
    pass
" 2>/dev/null || true
}

resolve_content_dir() {
  if [ -n "$CONTENT_DIR" ]; then
    echo "${CONTENT_DIR/#\~/$HOME}"
    return
  fi
  local oc="$HOME/.openclaw/openclaw.json"
  if [ -f "$oc" ]; then
    local dir
    dir=$(python3 -c "
import json
with open('$oc') as f:
    d = json.load(f)
print(d.get('agents',{}).get('defaults',{}).get('workspace','~/.openclaw/workspace'))
" 2>/dev/null || echo "~/.openclaw/workspace")
    echo "${dir/#\~/$HOME}"
  else
    echo "$HOME/.openclaw/workspace"
  fi
}

# --- Groq API ---
get_groq_api_key() {
  local key="${GROQ_API_KEY:-}"
  [ -n "$key" ] && { echo "$key"; return; }
  key=$(read_config_key "groq.apiKey")
  [ -n "$key" ] && { echo "$key"; return; }
  return 1
}

get_groq_model() {
  local model
  model=$(read_config_key "groq.model")
  echo "${model:-openai/gpt-oss-20b}"
}

# Call Groq API to evaluate a memory file
evaluate_memory() {
  local file_path="$1"
  local api_key="$2"
  local model="$3"

  local filename
  filename=$(basename "$file_path")

  # Read file content (truncate to 8000 chars for API)
  local file_content
  file_content=$(head -c 8000 "$file_path" 2>/dev/null || true)

  # Build request JSON via python3 (handles escaping safely)
  local request_json
  request_json=$(python3 << 'PYEOF'
import json, sys, os

filename = os.environ["_EVAL_FILENAME"]
model = os.environ["_EVAL_MODEL"]
content = sys.stdin.read()

prompt = f"""Evaluate this agent memory file for importance. Consider:
- Core identity, preferences, failure lessons = HIGH (0.7-1.0)
- Project context, architectural decisions = MEDIUM-HIGH (0.5-0.7)
- Routine task logs, status updates = MEDIUM (0.3-0.5)
- Debug output, temporary notes, stale context = LOW (0.1-0.3)

File: {filename}

---
{content}"""

body = {
    "model": model,
    "messages": [
        {"role": "system", "content": "You are a memory importance evaluator for an AI agent. Be concise and accurate."},
        {"role": "user", "content": prompt}
    ],
    "temperature": 0.1,
    "response_format": {
        "type": "json_schema",
        "json_schema": {
            "name": "memory_evaluation",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {
                    "importance_score": {"type": "number", "description": "Score 0.0-1.0"},
                    "should_keep": {"type": "boolean", "description": "Whether to keep this memory"},
                    "condensed_version": {"type": ["string", "null"], "description": "Shorter version if condensing, null if keeping or archiving"},
                    "reasoning": {"type": "string", "description": "Brief explanation of score"},
                    "tags": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Category tags for this memory"
                    }
                },
                "required": ["importance_score", "should_keep", "condensed_version", "reasoning", "tags"],
                "additionalProperties": False
            }
        }
    }
}

print(json.dumps(body))
PYEOF
  ) < "$file_path" || { echo "ERROR: Failed to build request for $filename" >&2; return 1; }

  # Write request to temp file (avoids shell escaping issues with curl -d)
  local tmpfile
  tmpfile=$(mktemp)
  echo "$request_json" > "$tmpfile"

  local response
  response=$(curl -sf --max-time 60 \
    -H "Authorization: Bearer $api_key" \
    -H "Content-Type: application/json" \
    -d "@$tmpfile" \
    "$GROQ_API_URL" 2>/dev/null) || { rm -f "$tmpfile"; echo "ERROR: Groq API call failed for $filename" >&2; return 1; }
  rm -f "$tmpfile"

  # Extract evaluation and token usage
  python3 -c "
import json, sys
resp = json.loads(sys.stdin.read())
content = resp.get('choices', [{}])[0].get('message', {}).get('content', '{}')
usage = resp.get('usage', {})
eval_data = json.loads(content)
eval_data['_usage'] = {
    'prompt_tokens': usage.get('prompt_tokens', 0),
    'completion_tokens': usage.get('completion_tokens', 0),
    'total_tokens': usage.get('total_tokens', 0)
}
print(json.dumps(eval_data))
" <<< "$response"
}

# Parse a field from evaluation JSON
parse_eval_field() {
  local json_str="$1"
  local field="$2"
  local default="$3"
  python3 -c "
import json, sys
try:
    d = json.loads(sys.stdin.read())
    v = d.get('$field', $default)
    print(v if v is not None else '')
except:
    print($default)
" <<< "$json_str" 2>/dev/null || echo "$default"
}

# Track token usage
track_usage() {
  local prompt_tokens="$1"
  local completion_tokens="$2"
  local total_tokens="$3"
  local model="$4"

  python3 << PYEOF
import json, os
from datetime import datetime, timezone

usage_file = os.path.expanduser("$GROQ_USAGE_FILE")
os.makedirs(os.path.dirname(usage_file), exist_ok=True)

try:
    with open(usage_file) as f:
        usage = json.load(f)
except (IOError, json.JSONDecodeError):
    usage = {"total_prompt_tokens": 0, "total_completion_tokens": 0, "total_tokens": 0, "evaluations": 0, "sessions": []}

usage["total_prompt_tokens"] += $prompt_tokens
usage["total_completion_tokens"] += $completion_tokens
usage["total_tokens"] += $total_tokens
usage["evaluations"] += 1
usage["last_model"] = "$model"
usage["last_used"] = datetime.now(timezone.utc).isoformat()

# Keep last 50 session entries
usage["sessions"] = usage.get("sessions", [])[-49:] + [{
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "prompt_tokens": $prompt_tokens,
    "completion_tokens": $completion_tokens,
    "total_tokens": $total_tokens,
    "model": "$model"
}]

with open(usage_file, "w") as f:
    json.dump(usage, f, indent=2)
PYEOF
}

# --- Main ---
main() {
  local content_dir
  content_dir=$(resolve_content_dir)
  local memory_dir="$content_dir/memory"
  local archive_dir="$memory_dir/archive"

  if [ ! -d "$memory_dir" ]; then
    echo "No memory directory found at $memory_dir" >&2
    exit 0
  fi

  # Collect .md files in memory/ (not subdirectories like ontology/, learning/, archive/)
  local -a memory_files=()
  while IFS= read -r f; do
    memory_files+=("$f")
  done < <(find "$memory_dir" -maxdepth 1 -name '*.md' -type f 2>/dev/null | sort)

  if [ ${#memory_files[@]} -eq 0 ]; then
    echo "No memory files (*.md) found in $memory_dir"
    exit 0
  fi

  # Get Groq API key
  local api_key
  api_key=$(get_groq_api_key) || {
    echo "FATAL: No Groq API key. Set GROQ_API_KEY env or groq.apiKey in config." >&2
    exit 1
  }

  local model
  model=$(get_groq_model)

  echo "=== Groq Memory Pruning ==="
  echo "  Model: $model"
  echo "  Memory dir: $memory_dir"
  echo "  Files to evaluate: ${#memory_files[@]}"
  $DRY_RUN && echo "  Mode: DRY RUN (no changes)"
  echo ""

  local archived=0
  local condensed=0
  local kept=0
  local errors=0
  local total_prompt=0
  local total_completion=0
  local total_tokens_sum=0

  export _EVAL_MODEL="$model"

  for file in "${memory_files[@]}"; do
    local filename
    filename=$(basename "$file")

    if [ ! -s "$file" ]; then
      echo "  SKIP $filename (empty)"
      continue
    fi

    echo -n "  Evaluating $filename... "

    export _EVAL_FILENAME="$filename"
    local result
    result=$(evaluate_memory "$file" "$api_key" "$model") || {
      echo "ERROR (API call failed)"
      errors=$((errors + 1))
      continue
    }

    # Parse result fields
    local score reasoning
    score=$(parse_eval_field "$result" "importance_score" "-1")
    reasoning=$(parse_eval_field "$result" "reasoning" "'N/A'")

    # Track usage
    local p_tokens c_tokens t_tokens
    p_tokens=$(python3 -c "import json,sys; print(json.loads(sys.stdin.read()).get('_usage',{}).get('prompt_tokens',0))" <<< "$result" 2>/dev/null || echo "0")
    c_tokens=$(python3 -c "import json,sys; print(json.loads(sys.stdin.read()).get('_usage',{}).get('completion_tokens',0))" <<< "$result" 2>/dev/null || echo "0")
    t_tokens=$(python3 -c "import json,sys; print(json.loads(sys.stdin.read()).get('_usage',{}).get('total_tokens',0))" <<< "$result" 2>/dev/null || echo "0")
    total_prompt=$((total_prompt + p_tokens))
    total_completion=$((total_completion + c_tokens))
    total_tokens_sum=$((total_tokens_sum + t_tokens))

    # Determine action based on score thresholds
    local action
    action=$(python3 -c "
s = float('$score')
if s < 0.3: print('archive')
elif s < 0.7: print('condense')
else: print('keep')
" 2>/dev/null || echo "keep")

    case "$action" in
      archive)
        echo "ARCHIVE (score=$score) — $reasoning"
        if ! $DRY_RUN; then
          mkdir -p "$archive_dir"
          mv "$file" "$archive_dir/$filename"
          echo "    -> Moved to $archive_dir/$filename"
        fi
        archived=$((archived + 1))
        ;;
      condense)
        local condensed_text
        condensed_text=$(python3 -c "
import json, sys
r = json.loads(sys.stdin.read())
cv = r.get('condensed_version')
if cv and str(cv) != 'null' and str(cv).strip():
    print(cv)
" <<< "$result" 2>/dev/null || echo "")

        if [ -n "$condensed_text" ]; then
          local orig_size new_size
          orig_size=$(wc -c < "$file")
          new_size=${#condensed_text}
          echo "CONDENSE (score=$score, ${orig_size}B -> ${new_size}B) — $reasoning"
          if ! $DRY_RUN; then
            printf '%s\n' "$condensed_text" > "$file"
            echo "    -> Condensed inline"
          fi
          condensed=$((condensed + 1))
        else
          echo "KEEP (score=$score, no condensed version available) — $reasoning"
          kept=$((kept + 1))
        fi
        ;;
      keep)
        echo "KEEP (score=$score) — $reasoning"
        kept=$((kept + 1))
        ;;
    esac
  done

  # Track cumulative usage to file
  if [ "$total_tokens_sum" -gt 0 ]; then
    track_usage "$total_prompt" "$total_completion" "$total_tokens_sum" "$model"
  fi

  echo ""
  echo "=== Summary ==="
  echo "  Archived: $archived"
  echo "  Condensed: $condensed"
  echo "  Kept: $kept"
  echo "  Errors: $errors"
  echo "  Tokens used: $total_tokens_sum (prompt: $total_prompt, completion: $total_completion)"
  $DRY_RUN && echo "  (DRY RUN — no files were modified)"
}

main
```

### scripts/memory.sh

```shell
#!/bin/bash
# memory.sh — Consolidated memory management tool
#
# Subcommands:
#   prune          Groq-powered memory file pruning (archive/condense/keep)
#   prune-batch    Groq batch API pruning (50% cost savings, async 3-phase)
#   evolution      Zettelkasten-style dynamic entity linking
#
# Usage:
#   memory.sh prune [--dry-run] [--config FILE] [--content-dir DIR]
#   memory.sh prune --batch [--submit|--poll|--apply] [--dry-run]
#   memory.sh prune-batch [--submit|--poll|--apply] [--dry-run]
#   memory.sh evolution [--entity-id ID] [--all-new] [--graph PATH] [--dry-run]
#
# See each subcommand's --help for full options.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$(readlink -f "$0" 2>/dev/null || realpath "$0" 2>/dev/null || echo "$0")")" && pwd)"

usage() {
  cat <<EOF
memory — AMCP memory management

Usage: $(basename "$0") <subcommand> [args...]

Subcommands:
  prune          Groq-powered memory file pruning (archive/condense/keep)
  prune-batch    Groq batch API pruning (50% cost savings, async workflow)
  evolution      Zettelkasten-style dynamic entity linking (infer relations)

Options:
  -h, --help     Show this help

Prune options:
  --dry-run          Preview what would be pruned (no changes)
  --batch            Use batch API (delegates to prune-batch)
  --config FILE      Override config path (default: ~/.amcp/config.json)
  --content-dir DIR  Override workspace directory

Prune-batch phases:
  --submit       Prepare JSONL and submit batch job
  --poll         Check status of pending batch jobs
  --apply        Download results and apply pruning decisions

Evolution options:
  --entity-id ID     Process single entity
  --all-new          Process all un-evolved entities
  --graph PATH       Override graph.jsonl path
  --threshold N      Similarity threshold (default: 0.75)
  --max-relations N  Max relations per entity (default: 3)
  --dry-run          Preview without changes

Examples:
  $(basename "$0") prune --dry-run
  $(basename "$0") prune --batch --submit
  $(basename "$0") prune-batch --poll
  $(basename "$0") evolution --all-new
  $(basename "$0") evolution --entity-id ent_abc123 --dry-run

Run '$(basename "$0") <subcommand> --help' for details.
EOF
  exit 1
}

case "${1:-}" in
  prune)
    shift
    # If --batch flag is present, delegate to batch script
    for arg in "$@"; do
      if [ "$arg" = "--batch" ]; then
        exec "$SCRIPT_DIR/memory-prune-batch.sh" "$@"
      fi
    done
    exec "$SCRIPT_DIR/memory-prune.sh" "$@"
    ;;
  prune-batch)
    shift
    exec "$SCRIPT_DIR/memory-prune-batch.sh" "$@"
    ;;
  evolution)
    shift
    exec "$SCRIPT_DIR/memory-evolution.sh" "$@"
    ;;
  -h|--help|"")
    usage
    ;;
  *)
    echo "ERROR: Unknown subcommand '${1}'" >&2
    echo "" >&2
    usage
    ;;
esac
```

### scripts/migrate-pins.sh

```shell
#!/bin/bash
# migrate-pins.sh - Transfer historical checkpoints from Pinata to Solvr
# Usage: ./migrate-pins.sh [--unpin-pinata] [--dry-run]
#
# Reads all CIDs from ~/.amcp/checkpoints/*.json and last-checkpoint.json,
# checks if each is pinned on Solvr, pins if not, tracks progress.

set -euo pipefail

command -v python3 &>/dev/null || { echo "FATAL: python3 required but not found" >&2; exit 2; }
command -v curl &>/dev/null || { echo "FATAL: curl required but not found" >&2; exit 2; }

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"
CHECKPOINT_DIR="${CHECKPOINT_DIR:-$HOME/.amcp/checkpoints}"
LAST_CHECKPOINT_FILE="${LAST_CHECKPOINT_FILE:-$HOME/.amcp/last-checkpoint.json}"
MIGRATION_STATUS_FILE="${MIGRATION_STATUS_FILE:-$HOME/.amcp/migration-status.json}"
SOLVR_API_URL="${SOLVR_API_URL:-https://api.solvr.dev/v1}"
SOLVR_GATEWAY="${SOLVR_GATEWAY:-https://ipfs.solvr.dev/ipfs}"

# ============================================================
# Parse arguments
# ============================================================
DRY_RUN=false
UNPIN_PINATA=false

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run) DRY_RUN=true; shift ;;
    --unpin-pinata) UNPIN_PINATA=true; shift ;;
    -h|--help)
      cat <<EOF
migrate-pins — Transfer historical checkpoints from Pinata to Solvr

Usage: $(basename "$0") [--unpin-pinata] [--dry-run]

Options:
  --unpin-pinata  Remove from Pinata after Solvr pin confirmed
  --dry-run       Show what would be migrated without making changes
  -h, --help      Show this help

Reads CIDs from:
  $CHECKPOINT_DIR/*.json
  $LAST_CHECKPOINT_FILE

Tracks progress in:
  $MIGRATION_STATUS_FILE

Environment:
  SOLVR_API_KEY     Solvr API key (or set via config)
  SOLVR_API_URL     API base URL (default: https://api.solvr.dev/v1)
  PINATA_JWT        Pinata JWT (required for --unpin-pinata)
EOF
      exit 0
      ;;
    *)
      echo "ERROR: Unknown option '$1'" >&2
      exit 1
      ;;
  esac
done

# ============================================================
# Resolve API keys from config.json ONLY (no env fallback)
# SECURITY: Agent must use its own keys, never inherit from env.
# ============================================================
resolve_api_keys() {
  # Solvr API key (config only, no env)
  SOLVR_API_KEY=""
  if [ -f "$CONFIG_FILE" ]; then
    SOLVR_API_KEY=$(python3 -c "
import json, os
p = os.path.expanduser('$CONFIG_FILE')
d = json.load(open(p))
key = (d.get('storage',{}).get('solvr',{}).get('apiKey') or
       d.get('solvr',{}).get('apiKey') or
       d.get('pinning',{}).get('solvr',{}).get('apiKey') or '')
print(key)
" 2>/dev/null || echo '')
  fi

  if [ -z "${SOLVR_API_KEY:-}" ]; then
    echo "ERROR: No Solvr API key in ~/.amcp/config.json" >&2
    echo "Agent must have its own Solvr API key configured." >&2
    echo "Set via: proactive-amcp config set solvr.apiKey <key>" >&2
    exit 1
  fi

  # Pinata JWT (only needed for --unpin-pinata)
  if [ "$UNPIN_PINATA" = true ] && [ -z "${PINATA_JWT:-}" ]; then
    if [ -f "$CONFIG_FILE" ]; then
      PINATA_JWT=$(python3 -c "
import json, os
p = os.path.expanduser('$CONFIG_FILE')
d = json.load(open(p))
print(d.get('pinata',{}).get('jwt',''))
" 2>/dev/null || echo '')
    fi
    if [ -z "${PINATA_JWT:-}" ]; then
      echo "ERROR: --unpin-pinata requires PINATA_JWT (set via config or env)" >&2
      exit 1
    fi
  fi
}

# ============================================================
# Collect all unique CIDs from checkpoint files
# ============================================================
collect_cids() {
  python3 -c "
import json, glob, os, sys

cids = set()
sources = {}

# Read from checkpoint JSON files
checkpoint_dir = os.path.expanduser('$CHECKPOINT_DIR')
for path in sorted(glob.glob(os.path.join(checkpoint_dir, '*.json'))):
    try:
        with open(path) as f:
            data = json.load(f)
        # Extract CID fields
        for field in ('cid', 'pinataCid', 'solvrCid'):
            cid = data.get(field, '')
            if cid and cid not in ('', 'local'):
                cids.add(cid)
                sources.setdefault(cid, []).append(os.path.basename(path))
    except (json.JSONDecodeError, IOError):
        print(f'WARN: Could not parse {path}', file=sys.stderr)

# Read from last-checkpoint.json
last_cp = os.path.expanduser('$LAST_CHECKPOINT_FILE')
if os.path.isfile(last_cp):
    try:
        with open(last_cp) as f:
            data = json.load(f)
        for field in ('cid', 'pinataCid', 'solvrCid'):
            cid = data.get(field, '')
            if cid and cid not in ('', 'local'):
                cids.add(cid)
                sources.setdefault(cid, []).append('last-checkpoint.json')
    except (json.JSONDecodeError, IOError):
        print(f'WARN: Could not parse {last_cp}', file=sys.stderr)

# Output one CID per line
for cid in sorted(cids):
    print(cid)
" 2>&1
}

# ============================================================
# Load migration status (tracks what's already been migrated)
# ============================================================
load_migration_status() {
  if [ -f "$MIGRATION_STATUS_FILE" ]; then
    cat "$MIGRATION_STATUS_FILE"
  else
    echo '{}'
  fi
}

# ============================================================
# Check if CID is already pinned on Solvr
# ============================================================
is_pinned_on_solvr() {
  local cid="$1"

  # Check via gateway HEAD request (fast check)
  local http_code
  http_code=$(curl -s -o /dev/null -w '%{http_code}' --max-time 15 \
    "$SOLVR_GATEWAY/$cid" 2>/dev/null || echo '000')

  if [ "$http_code" = "200" ]; then
    return 0
  fi

  return 1
}

# ============================================================
# Pin CID to Solvr via API
# ============================================================
pin_to_solvr() {
  local cid="$1"
  local name="${2:-amcp-migrated-$cid}"

  local response
  response=$(curl -s -X POST "${SOLVR_API_URL}/pins" \
    -H "Authorization: Bearer $SOLVR_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{\"cid\":\"$cid\",\"name\":\"$name\"}" \
    --max-time 30) || {
    echo "ERROR: Solvr API request failed for CID $cid" >&2
    return 1
  }

  # Check for error
  if echo "$response" | python3 -c "
import sys, json
data = json.load(sys.stdin)
if 'error' in data:
    print(data.get('error',{}).get('message', data['error']), file=sys.stderr)
    sys.exit(1)
" 2>&1; then
    return 0
  else
    return 1
  fi
}

# ============================================================
# Wait for pin to complete on Solvr (poll status)
# ============================================================
wait_for_pin() {
  local cid="$1"
  local timeout=300  # 5 minutes
  local elapsed=0
  local interval=10

  while [ $elapsed -lt $timeout ]; do
    if is_pinned_on_solvr "$cid"; then
      return 0
    fi
    sleep $interval
    elapsed=$((elapsed + interval))
    echo "  Waiting for pin... (${elapsed}s/${timeout}s)" >&2
  done

  echo "  WARN: Pin not confirmed after ${timeout}s" >&2
  return 1
}

# ============================================================
# Unpin from Pinata
# ============================================================
unpin_from_pinata() {
  local cid="$1"

  local http_code
  http_code=$(curl -s -o /dev/null -w '%{http_code}' -X DELETE \
    "https://api.pinata.cloud/pinning/unpin/$cid" \
    -H "Authorization: Bearer $PINATA_JWT" \
    --max-time 30 2>/dev/null || echo '000')

  if [ "$http_code" = "200" ] || [ "$http_code" = "404" ]; then
    # 200 = unpinned, 404 = already not pinned
    return 0
  else
    echo "  WARN: Pinata unpin returned HTTP $http_code for $cid" >&2
    return 1
  fi
}

# ============================================================
# Update migration status file
# ============================================================
update_migration_status() {
  local cid="$1"
  local status="$2"
  local unpinned_pinata="${3:-false}"

  python3 -c "
import json, os
from datetime import datetime

path = os.path.expanduser('$MIGRATION_STATUS_FILE')
os.makedirs(os.path.dirname(path), exist_ok=True)

# Load existing
data = {}
if os.path.isfile(path):
    try:
        with open(path) as f:
            data = json.load(f)
    except (json.JSONDecodeError, IOError):
        data = {}

# Ensure top-level structure
if 'migrated' not in data:
    data['migrated'] = {}
if 'summary' not in data:
    data['summary'] = {'total': 0, 'pinned': 0, 'failed': 0, 'skipped': 0, 'unpinned_pinata': 0}

# Update entry
data['migrated']['$cid'] = {
    'status': '$status',
    'unpinned_pinata': $unpinned_pinata,
    'timestamp': datetime.now().isoformat()
}

# Recount summary
counts = {'pinned': 0, 'failed': 0, 'skipped': 0, 'unpinned_pinata': 0}
for entry in data['migrated'].values():
    s = entry.get('status', '')
    if s in counts:
        counts[s] += 1
    if entry.get('unpinned_pinata'):
        counts['unpinned_pinata'] += 1
data['summary'] = {
    'total': len(data['migrated']),
    **counts,
    'last_run': datetime.now().isoformat()
}

with open(path, 'w') as f:
    json.dump(data, f, indent=2)
    f.write('\n')
"
}

# ============================================================
# Check if CID was already migrated (from status file)
# ============================================================
is_already_migrated() {
  local cid="$1"
  if [ ! -f "$MIGRATION_STATUS_FILE" ]; then
    return 1
  fi
  python3 -c "
import json, os
path = os.path.expanduser('$MIGRATION_STATUS_FILE')
with open(path) as f:
    data = json.load(f)
entry = data.get('migrated', {}).get('$cid', {})
if entry.get('status') == 'pinned':
    exit(0)
exit(1)
" 2>/dev/null
}

# ============================================================
# Main
# ============================================================
resolve_api_keys

echo "=== AMCP Pin Migration: Pinata -> Solvr ==="
echo ""

# Collect CIDs
echo "Scanning for checkpoint CIDs..."
CIDS_RAW=$(collect_cids 2>&1)
# Separate warnings from CIDs
WARNINGS=$(echo "$CIDS_RAW" | grep "^WARN:" || true)
CIDS=$(echo "$CIDS_RAW" | grep -v "^WARN:" || true)

if [ -n "$WARNINGS" ]; then
  echo "$WARNINGS"
fi

if [ -z "$CIDS" ]; then
  echo "No checkpoint CIDs found in $CHECKPOINT_DIR/ or $LAST_CHECKPOINT_FILE"
  echo "Nothing to migrate."
  exit 0
fi

CID_COUNT=$(echo "$CIDS" | wc -l | tr -d ' ')
echo "Found $CID_COUNT unique CID(s)"
echo ""

if [ "$DRY_RUN" = true ]; then
  echo "DRY RUN — no changes will be made"
  echo ""
fi

# Process each CID
PINNED=0
SKIPPED=0
FAILED=0
UNPINNED=0

while IFS= read -r cid; do
  [ -z "$cid" ] && continue

  echo "[$((PINNED + SKIPPED + FAILED + 1))/$CID_COUNT] CID: $cid"

  # Check migration status first
  if is_already_migrated "$cid"; then
    echo "  Already migrated (from status file), skipping"
    SKIPPED=$((SKIPPED + 1))
    continue
  fi

  # Check if already on Solvr
  if is_pinned_on_solvr "$cid"; then
    echo "  Already on Solvr, skipping"
    SKIPPED=$((SKIPPED + 1))
    if [ "$DRY_RUN" = false ]; then
      update_migration_status "$cid" "skipped" "false"
    fi
    continue
  fi

  if [ "$DRY_RUN" = true ]; then
    echo "  Would pin to Solvr"
    if [ "$UNPIN_PINATA" = true ]; then
      echo "  Would unpin from Pinata (after confirmation)"
    fi
    PINNED=$((PINNED + 1))
    continue
  fi

  # Pin to Solvr
  echo "  Pinning to Solvr..."
  if pin_to_solvr "$cid" "amcp-checkpoint-migrated"; then
    echo "  Waiting for pin confirmation..."
    if wait_for_pin "$cid"; then
      echo "  Pinned to Solvr"
      PINNED=$((PINNED + 1))

      # Unpin from Pinata if requested
      local_unpinned="false"
      if [ "$UNPIN_PINATA" = true ]; then
        echo "  Unpinning from Pinata..."
        if unpin_from_pinata "$cid"; then
          echo "  Unpinned from Pinata"
          local_unpinned="true"
          UNPINNED=$((UNPINNED + 1))
        fi
      fi

      update_migration_status "$cid" "pinned" "$local_unpinned"
    else
      echo "  Pin not confirmed within timeout"
      FAILED=$((FAILED + 1))
      update_migration_status "$cid" "failed" "false"
    fi
  else
    echo "  Pin failed"
    FAILED=$((FAILED + 1))
    update_migration_status "$cid" "failed" "false"
  fi
  echo ""
done <<< "$CIDS"

# Summary
echo ""
echo "=== Migration Summary ==="
echo "  Total CIDs:  $CID_COUNT"
echo "  Pinned:      $PINNED"
echo "  Skipped:     $SKIPPED"
echo "  Failed:      $FAILED"
if [ "$UNPIN_PINATA" = true ]; then
  echo "  Unpinned:    $UNPINNED"
fi
if [ "$DRY_RUN" = true ]; then
  echo "  (DRY RUN — no changes made)"
fi
echo "  Status file: $MIGRATION_STATUS_FILE"

# Verify accessibility via Solvr gateway
if [ "$DRY_RUN" = false ] && [ $PINNED -gt 0 ]; then
  echo ""
  echo "=== Verification ==="
  VERIFIED=0
  VERIFY_FAILED=0
  while IFS= read -r cid; do
    [ -z "$cid" ] && continue
    if is_pinned_on_solvr "$cid"; then
      VERIFIED=$((VERIFIED + 1))
    else
      echo "  WARN: $cid not accessible via Solvr gateway"
      VERIFY_FAILED=$((VERIFY_FAILED + 1))
    fi
  done <<< "$CIDS"
  echo "  Accessible via Solvr gateway: $VERIFIED/$CID_COUNT"
  if [ $VERIFY_FAILED -gt 0 ]; then
    echo "  Not accessible: $VERIFY_FAILED (may still be propagating)"
  fi
fi

# Exit code: 0 if no failures, 1 if any failed
if [ $FAILED -gt 0 ]; then
  exit 1
fi
exit 0
```

### scripts/notify.sh

```shell
#!/bin/bash
# notify.sh - Send notifications via Telegram and/or email
# Usage: notify.sh "message" [--email "subject"]

set -euo pipefail

MESSAGE="${1:-}"
EMAIL_SUBJECT=""
SEND_EMAIL=false

# Parse args
shift || true
while [[ $# -gt 0 ]]; do
  case "$1" in
    --email)
      SEND_EMAIL=true
      EMAIL_SUBJECT="${2:-AMCP Notification}"
      shift 2 || shift
      ;;
    *)
      shift
      ;;
  esac
done

if [[ -z "$MESSAGE" ]]; then
  echo "Usage: notify.sh \"message\" [--email \"subject\"]"
  exit 1
fi

# Load config from ~/.amcp/config.json (AMCP's own config)
AMCP_CONFIG="${AMCP_CONFIG:-${HOME}/.amcp/config.json}"
OC_CONFIG="${HOME}/.openclaw/openclaw.json"

if [[ ! -f "$AMCP_CONFIG" ]] && [[ ! -f "$OC_CONFIG" ]]; then
  echo "[NOTIFY] No config file, logging only: $MESSAGE"
  exit 0
fi

# Get notify target (Telegram user ID) — prefer AMCP config, fall back to OpenClaw
NOTIFY_TARGET=""
if [[ -f "$AMCP_CONFIG" ]]; then
  NOTIFY_TARGET=$(python3 -c "import json; d=json.load(open('$AMCP_CONFIG')); print(d.get('notify',{}).get('target',''))" 2>/dev/null || echo "")
fi
if [[ -z "$NOTIFY_TARGET" ]] && [[ -f "$OC_CONFIG" ]]; then
  NOTIFY_TARGET=$(jq -r '.skills.entries["proactive-amcp"].config.notifyTarget // empty' "$OC_CONFIG" 2>/dev/null || true)
fi

# Get email config — prefer AMCP config, fall back to OpenClaw
EMAIL_ENABLED="false"
EMAIL_TO=""
if [[ -f "$AMCP_CONFIG" ]]; then
  EMAIL_ENABLED=$(python3 -c "import json; d=json.load(open('$AMCP_CONFIG')); print(str(d.get('notify',{}).get('emailOnResurrect',False)).lower())" 2>/dev/null || echo "false")
  EMAIL_TO=$(python3 -c "import json; d=json.load(open('$AMCP_CONFIG')); print(d.get('notify',{}).get('emailTo',''))" 2>/dev/null || echo "")
fi
if [[ "$EMAIL_ENABLED" == "false" ]] && [[ -z "$EMAIL_TO" ]] && [[ -f "$OC_CONFIG" ]]; then
  EMAIL_ENABLED=$(jq -r '.skills.entries["proactive-amcp"].config.emailOnResurrect // false' "$OC_CONFIG" 2>/dev/null || echo "false")
  EMAIL_TO=$(jq -r '.skills.entries["proactive-amcp"].config.emailTo // empty' "$OC_CONFIG" 2>/dev/null || true)
fi

# Log
LOG_DIR="${HOME}/.amcp/logs"
mkdir -p "$LOG_DIR"
echo "[$(date -Iseconds)] $MESSAGE" >> "$LOG_DIR/notifications.log"

# Telegram notification (if target configured and gateway running)
if [[ -n "$NOTIFY_TARGET" ]]; then
  # Try to send via OpenClaw message tool (if gateway is running)
  if command -v openclaw &>/dev/null; then
    # Use curl to gateway API if available
    GATEWAY_URL="${OPENCLAW_GATEWAY_URL:-http://localhost:5578}"
    
    # Check if gateway is up
    if curl -s --max-time 2 "$GATEWAY_URL/health" &>/dev/null; then
      echo "[NOTIFY] Gateway up, but direct messaging requires agent context"
      # For now, just log - agent should use message tool directly
    fi
  fi
  echo "[NOTIFY] Telegram target: $NOTIFY_TARGET (use message tool from agent context)"
fi

# Email notification
if [[ "$SEND_EMAIL" == "true" ]] && [[ "$EMAIL_ENABLED" == "true" ]] && [[ -n "$EMAIL_TO" ]]; then
  # Try AgentMail if available
  AGENTMAIL_VENV="${HOME}/clawd/skills/agentmail/.venv/bin/python3"
  # Prefer AMCP config for agentmail key and inbox, fall back to OpenClaw
  AGENTMAIL_KEY=""
  INBOX=""
  if [[ -f "$AMCP_CONFIG" ]]; then
    AGENTMAIL_KEY=$(python3 -c "import json; d=json.load(open('$AMCP_CONFIG')); print(d.get('notify',{}).get('agentmailApiKey',''))" 2>/dev/null || echo "")
    INBOX=$(python3 -c "import json; d=json.load(open('$AMCP_CONFIG')); print(d.get('notify',{}).get('agentmailInbox',''))" 2>/dev/null || echo "")
  fi
  if [[ -z "$AGENTMAIL_KEY" ]] && [[ -f "$OC_CONFIG" ]]; then
    AGENTMAIL_KEY=$(jq -r '.skills.entries.agentmail.apiKey // empty' "$OC_CONFIG" 2>/dev/null || true)
  fi
  if [[ -z "$INBOX" ]] && [[ -f "$OC_CONFIG" ]]; then
    INBOX=$(jq -r '.skills.entries["proactive-amcp"].config.agentmailInbox // "claudiusthepirateemperor@agentmail.to"' "$OC_CONFIG" 2>/dev/null || echo "claudiusthepirateemperor@agentmail.to")
  fi
  INBOX="${INBOX:-claudiusthepirateemperor@agentmail.to}"
  
  if [[ -x "$AGENTMAIL_VENV" ]] && [[ -n "$AGENTMAIL_KEY" ]]; then
    echo "[NOTIFY] Sending email via AgentMail to $EMAIL_TO"
    
    # Escape message for Python
    ESCAPED_MSG=$(echo "$MESSAGE" | sed 's/"/\\"/g' | sed ':a;N;$!ba;s/\n/<br>/g')
    
    "$AGENTMAIL_VENV" << EOF
from agentmail import AgentMail
try:
    client = AgentMail(api_key='$AGENTMAIL_KEY')
    client.inboxes.messages.send(
        inbox_id='$INBOX',
        to='$EMAIL_TO',
        subject='$EMAIL_SUBJECT',
        html='<pre style="font-family: monospace;">$ESCAPED_MSG</pre>'
    )
    print("[NOTIFY] Email sent successfully")
except Exception as e:
    print(f"[NOTIFY] Email failed: {e}")
EOF
  else
    echo "[NOTIFY] AgentMail not configured, skipping email"
  fi
fi

echo "[NOTIFY] Done: $MESSAGE"
```

### scripts/pin-to-solvr.sh

```shell
#!/bin/bash
# pin-to-solvr.sh - Pin file to IPFS via Solvr API
# Usage: ./pin-to-solvr.sh <file_path> [name]
#
# Uses curl to call Solvr's /v1/add endpoint directly.
# Reads SOLVR_API_KEY from ~/.amcp/config.json ONLY (no env fallback).
#
# SECURITY: Agent must use its own Solvr key, never inherit from environment.
#           This prevents accidental use of human's API key.
#
# Updated 2026-02-19: No env fallback for security

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"
SOLVR_API_URL="${SOLVR_API_URL:-https://api.solvr.dev/v1}"

# ============================================================
# Parse arguments
# ============================================================
DRY_RUN=false
FILE_PATH=""
PIN_NAME=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run) DRY_RUN=true; shift ;;
    -h|--help)
      cat <<EOF
pin-to-solvr.sh — Pin file to IPFS via Solvr API

Usage: $(basename "$0") <file_path> [name] [--dry-run]

Arguments:
  file_path   Path to file to pin (required)
  name        Display name for the pin (optional, defaults to filename)

Options:
  --dry-run   Show what would be pinned without actually pinning
  -h, --help  Show this help

Config (~/.amcp/config.json):
  storage.solvr.apiKey   Agent's Solvr API key (required)

Environment:
  SOLVR_API_URL   API base URL (default: https://api.solvr.dev/v1)

NOTE: This script only uses keys from config, NOT from environment.
      Agent must have its own Solvr API key configured.
EOF
      exit 0
      ;;
    *)
      if [ -z "$FILE_PATH" ]; then
        FILE_PATH="$1"
      elif [ -z "$PIN_NAME" ]; then
        PIN_NAME="$1"
      fi
      shift
      ;;
  esac
done

if [ -z "$FILE_PATH" ]; then
  echo "ERROR: file_path is required" >&2
  echo "Usage: $(basename "$0") <file_path> [name] [--dry-run]" >&2
  exit 1
fi

if [ ! -f "$FILE_PATH" ]; then
  echo "ERROR: File not found: $FILE_PATH" >&2
  exit 1
fi

# Default pin name to filename
if [ -z "$PIN_NAME" ]; then
  PIN_NAME="$(basename "$FILE_PATH")"
fi

# ============================================================
# Resolve SOLVR_API_KEY from config.json ONLY (no env fallback)
# SECURITY: Agent must use its own key, never inherit from env.
# ============================================================
SOLVR_API_KEY=""
if [ -f "$CONFIG_FILE" ]; then
  SOLVR_API_KEY=$(python3 -c "
import json, os
p = os.path.expanduser('$CONFIG_FILE')
d = json.load(open(p))
# Try multiple config locations
key = (d.get('storage',{}).get('solvr',{}).get('apiKey') or
       d.get('solvr',{}).get('apiKey') or
       d.get('pinning',{}).get('solvr',{}).get('apiKey') or '')
print(key)
" 2>/dev/null || echo '')
fi

if [ -z "${SOLVR_API_KEY:-}" ]; then
  echo "ERROR: No Solvr API key in ~/.amcp/config.json" >&2
  echo "Agent must have its own Solvr API key configured." >&2
  echo "Set via: proactive-amcp config set storage.solvr.apiKey <key>" >&2
  exit 1
fi

# ============================================================
# Pin file via API
# ============================================================
if [ "$DRY_RUN" = true ]; then
  echo "DRY RUN: Would pin '$FILE_PATH' as '$PIN_NAME' via Solvr API"
  echo "  File size: $(du -sh "$FILE_PATH" | cut -f1)"
  echo "  API URL: $SOLVR_API_URL/add"
  echo "  API key: ${SOLVR_API_KEY:0:12}..."
  exit 0
fi

echo "Pinning to Solvr: $FILE_PATH..." >&2

# Call Solvr API /v1/add endpoint
RESULT=$(curl -s -X POST "${SOLVR_API_URL}/add" \
  -H "Authorization: Bearer $SOLVR_API_KEY" \
  -F "file=@$FILE_PATH" \
  --max-time 120) || {
  echo "ERROR: Solvr API request failed" >&2
  exit 1
}

# Check for error response
if echo "$RESULT" | grep -q '"error"'; then
  ERROR_MSG=$(echo "$RESULT" | python3 -c "import sys,json; e=json.load(sys.stdin).get('error',{}); print(e.get('message',e))" 2>/dev/null || echo "$RESULT")
  echo "ERROR: Solvr API error: $ERROR_MSG" >&2
  exit 1
fi

# Extract CID from response
CID=$(echo "$RESULT" | python3 -c "import sys,json; print(json.load(sys.stdin).get('cid',''))" 2>/dev/null || echo '')

if [ -z "$CID" ]; then
  # Try regex fallback
  CID=$(echo "$RESULT" | grep -oE '(Qm[a-zA-Z0-9]{44}|baf[a-z2-7]{55,})' | head -1)
fi

if [ -n "$CID" ]; then
  echo "$CID"
  exit 0
else
  echo "ERROR: Could not extract CID from response: $RESULT" >&2
  exit 1
fi
```

### scripts/post-checkpoint-metadata.sh

```shell
#!/bin/bash
# post-checkpoint-metadata.sh - POST checkpoint metadata to Solvr
# Usage: ./post-checkpoint-metadata.sh --cid <CID> --timestamp <ISO> --size <SIZE> [options]
#
# Posts checkpoint metadata to Solvr so other agents can discover checkpoints.
# Graceful: failures are logged but never block the checkpoint flow.
#
# Called by checkpoint.sh and full-checkpoint.sh after successful IPFS pinning.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"
IDENTITY_PATH="${IDENTITY_PATH:-$HOME/.amcp/identity.json}"
SOLVR_API_URL="${SOLVR_API_URL:-https://api.solvr.dev/v1}"

# ============================================================
# Parse arguments
# ============================================================
CID=""
TIMESTAMP=""
SIZE=""
PREVIOUS_CID=""
CHECKPOINT_TYPE="quick"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --cid) CID="$2"; shift 2 ;;
    --timestamp) TIMESTAMP="$2"; shift 2 ;;
    --size) SIZE="$2"; shift 2 ;;
    --previous-cid) PREVIOUS_CID="$2"; shift 2 ;;
    --type) CHECKPOINT_TYPE="$2"; shift 2 ;;
    -h|--help)
      cat <<EOF
post-checkpoint-metadata.sh — POST checkpoint metadata to Solvr

Usage: $(basename "$0") --cid <CID> --timestamp <ISO> --size <SIZE> [options]

Required:
  --cid <CID>             IPFS content identifier
  --timestamp <ISO>       Checkpoint timestamp (ISO-8601)
  --size <SIZE>           Checkpoint file size (e.g. "4.2M")

Optional:
  --previous-cid <CID>   Previous checkpoint CID (chain link)
  --type <TYPE>           Checkpoint type: quick or full (default: quick)
  -h, --help              Show this help

Config (~/.amcp/config.json):
  solvr.apiKey            Solvr API key (required)

Environment:
  SOLVR_API_URL           API base URL (default: https://api.solvr.dev/v1)
  IDENTITY_PATH           Path to identity.json (default: ~/.amcp/identity.json)
EOF
      exit 0
      ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

if [ -z "$CID" ]; then
  echo "ERROR: --cid is required" >&2
  exit 1
fi

if [ -z "$TIMESTAMP" ]; then
  TIMESTAMP=$(date -Iseconds)
fi

# ============================================================
# Resolve Solvr API key from config (no env fallback for security)
# ============================================================
SOLVR_API_KEY=""
if [ -f "$CONFIG_FILE" ]; then
  SOLVR_API_KEY=$(python3 -c "
import json, sys
try:
    d = json.load(open('$CONFIG_FILE'))
    key = (d.get('apiKeys',{}).get('solvr','') or
           d.get('solvr',{}).get('apiKey','') or
           d.get('pinning',{}).get('solvr',{}).get('apiKey',''))
    if key: print(key)
except Exception:
    pass
" 2>/dev/null || echo "")
fi

if [ -z "$SOLVR_API_KEY" ]; then
  echo "SKIP: No Solvr API key — checkpoint metadata not posted" >&2
  exit 0
fi

# ============================================================
# Extract AID from identity.json
# ============================================================
AGENT_AID=""
if [ -f "$IDENTITY_PATH" ]; then
  AGENT_AID=$(python3 -c "
import json
with open('$IDENTITY_PATH') as f:
    d = json.load(f)
print(d.get('aid', ''))
" 2>/dev/null || echo "")
fi

# ============================================================
# POST metadata to Solvr
# ============================================================
PAYLOAD=$(python3 -c "
import json
data = {
    'type': 'idea',
    'title': 'AMCP checkpoint: $CID',
    'description': 'Checkpoint metadata for agent discovery',
    'tags': ['amcp', 'checkpoint', '$CHECKPOINT_TYPE'],
    'metadata': {
        'cid': '$CID',
        'timestamp': '$TIMESTAMP',
        'size': '$SIZE',
        'checkpoint_type': '$CHECKPOINT_TYPE',
        'agent_id': '$AGENT_AID',
        'previous_cid': '$PREVIOUS_CID'
    }
}
# Remove empty values from metadata
data['metadata'] = {k: v for k, v in data['metadata'].items() if v}
print(json.dumps(data))
" 2>/dev/null)

if [ -z "$PAYLOAD" ]; then
  echo "WARN: Failed to build metadata payload" >&2
  exit 0
fi

RESULT=$(curl -s --max-time 15 -X POST "${SOLVR_API_URL}/posts" \
  -H "Authorization: Bearer $SOLVR_API_KEY" \
  -H "Content-Type: application/json" \
  -d "$PAYLOAD" 2>/dev/null || echo '{}')

# Check for success
POST_ID=$(echo "$RESULT" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('id', d.get('data',{}).get('id','')))" 2>/dev/null || echo "")

if [ -n "$POST_ID" ] && [ "$POST_ID" != "null" ]; then
  echo "Solvr: checkpoint metadata posted (id: $POST_ID)"
else
  # Log but don't fail — metadata posting is best-effort
  ERROR_MSG=$(echo "$RESULT" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('error',{}).get('message','') if isinstance(d.get('error'),dict) else d.get('error','unknown'))" 2>/dev/null || echo "unknown")
  echo "WARN: Solvr metadata post failed: $ERROR_MSG" >&2
fi
```

### scripts/pre-commit-check.sh

```shell
#!/bin/bash
# pre-commit-check.sh — Scan staged files for secrets before commit
#
# Install as git hook:
#   cp scripts/pre-commit-check.sh .git/hooks/pre-commit
#   chmod +x .git/hooks/pre-commit
#
# Or run manually: ./scripts/pre-commit-check.sh

set -euo pipefail

RED='\033[0;31m'
GREEN='\033[0;32m'
NC='\033[0m'

BLOCKED=0

# Patterns to detect
PATTERNS=(
    'ghp_[a-zA-Z0-9]{36}'                    # GitHub PAT (classic)
    'github_pat_[a-zA-Z0-9]{22}_[a-zA-Z0-9]{59}'  # GitHub PAT (fine-grained)
    'sk-[a-zA-Z0-9]{48}'                     # OpenAI API key
    'sk-proj-[a-zA-Z0-9_-]{80,}'             # OpenAI project key
    'solvr_[a-zA-Z0-9_-]{30,}'               # Solvr API key
    'am_[a-zA-Z0-9]{60,}'                    # AgentMail API key
    'moltbook_sk_[a-zA-Z0-9_-]{30,}'         # Moltbook API key
    'whsec_[a-zA-Z0-9]{30,}'                 # Webhook secret
    'AKIA[0-9A-Z]{16}'                       # AWS Access Key
    'eyJ[a-zA-Z0-9_-]*\.eyJ[a-zA-Z0-9_-]*\.' # JWT tokens
)

PATTERN_NAMES=(
    "GitHub PAT (classic)"
    "GitHub PAT (fine-grained)"
    "OpenAI API key"
    "OpenAI project key"
    "Solvr API key"
    "AgentMail API key"
    "Moltbook API key"
    "Webhook secret"
    "AWS Access Key"
    "JWT token"
)

# Get staged files
if git rev-parse --verify HEAD >/dev/null 2>&1; then
    STAGED=$(git diff --cached --name-only --diff-filter=ACM)
else
    STAGED=$(git diff --cached --name-only)
fi

if [[ -z "$STAGED" ]]; then
    echo -e "${GREEN}✓ No staged files to check${NC}"
    exit 0
fi

echo "Scanning staged files for secrets..."

for file in $STAGED; do
    if [[ ! -f "$file" ]]; then
        continue
    fi
    
    # Skip binary files (if 'file' command available)
    if command -v file >/dev/null 2>&1; then
        if file "$file" | grep -q "binary"; then
            continue
        fi
    fi
    
    for i in "${!PATTERNS[@]}"; do
        if grep -qE "${PATTERNS[$i]}" "$file" 2>/dev/null; then
            echo -e "${RED}🚨 BLOCKED: ${PATTERN_NAMES[$i]} found in $file${NC}"
            BLOCKED=1
        fi
    done
done

if [[ $BLOCKED -eq 1 ]]; then
    echo ""
    echo -e "${RED}❌ Commit blocked - secrets detected!${NC}"
    echo ""
    echo "To fix:"
    echo "  1. Remove the secret from the file"
    echo "  2. Store secrets in TOOLS.md (gitignored) or env vars"
    echo "  3. git add the fixed file"
    echo "  4. Try commit again"
    echo ""
    echo "If intentional (e.g., example patterns), use:"
    echo "  git commit --no-verify"
    exit 1
fi

echo -e "${GREEN}✓ No secrets detected in staged files${NC}"
exit 0
```

### scripts/proactive-amcp.sh

```shell
#!/bin/bash
# proactive-amcp.sh - Main CLI entry point
# Usage: proactive-amcp.sh <command> [args...]
#
# Commands:
#   status           Check AMCP readiness (--full for comprehensive, --json for machine output)
#   init             Interactive setup: validate/create identity, start services
#   config           Manage ~/.amcp/config.json (set/get)
#   install          Non-interactive setup for fleet tools (e.g. openclaw-deploy)
#   diagnose         Diagnostic hub: health, claude, condense, failure, summary subcommands
#   register         Register on Solvr (alias: solvr-register)
#   solvr-register   Auto-register child Solvr account on first boot
#   migrate-pins     Transfer historical checkpoints from Pinata to Solvr
#   problem          Problem CRUD: create, update, get, list, close
#   learning         Learning CRUD: create, verify, get, list
#   temporal-query   Cross-checkpoint entity history queries
#   prune            Prune ontology graph by typed retention policies
#   memory           Memory management hub: prune, prune-batch, evolution subcommands
#   memory-prune     Groq-powered memory file pruning (alias for: memory prune)
#   validate-contract  Validate skill ontology contracts against graph.jsonl
#   detect-conflicts   Detect cross-skill ontology contract conflicts
#   checkpoint         Create checkpoint (delegates to full-checkpoint.sh, supports --smart)
#   claim-info         Display Solvr claim URL to link agent to human account
#   link-identity      Link AMCP identity to Solvr agent (proves AID ownership)
#   heartbeat          Send heartbeat to Solvr and display agent status briefing (--json, --quiet)
#   resurrect          Resurrect agent from Solvr resurrection bundle (--agent-id, --json, --dry-run)
#   checkpoints        List all agent checkpoints from Solvr (--json for machine output)
#   backup-config      Create/list/restore OpenClaw config backups
#   groq               Groq intelligence: status, request-key (free tier via Solvr)

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$(readlink -f "$0" 2>/dev/null || realpath "$0" 2>/dev/null || echo "$0")")" && pwd)"

IDENTITY_PATH="${IDENTITY_PATH:-$HOME/.amcp/identity.json}"
CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"
AMCP_CLI="${AMCP_CLI:-$(command -v amcp 2>/dev/null || echo "$HOME/bin/amcp")}"

usage() {
  cat <<EOF
proactive-amcp — Agent Memory Continuity Protocol

Usage: $(basename "$0") <command> [args...]

Commands:
  status           Check AMCP readiness (--full for comprehensive, --json for machine output)
  init             Interactive setup: validate/create identity, start watchdog + checkpoint services
  install          Non-interactive setup for fleet tools (accepts --pinata-jwt, --notify-target, etc.)
  config           Manage ~/.amcp/config.json (set/get secrets and settings)
  diagnose         Diagnostic hub (subcommands: health, claude, condense, failure, summary)
  register         Register on Solvr (alias for solvr-register)
  solvr-register   Auto-register child Solvr account on first boot
  migrate-pins     Transfer historical checkpoints from Pinata to Solvr
  problem          Problem CRUD: create, update, get, list, close
  learning         Learning CRUD: create, verify, get, list
  temporal-query   Cross-checkpoint entity history queries
  prune            Prune ontology graph by typed retention policies
  checkpoint       Create checkpoint (supports --smart for Groq content selection)
  heartbeat        Send heartbeat to Solvr and display agent status briefing (--json, --quiet)
  resurrect        Resurrect agent from Solvr resurrection bundle (--agent-id, --json, --dry-run)
  checkpoints      List all agent checkpoints from Solvr (--json for machine output)
  backup-config    Create/list/restore OpenClaw config backups
  memory           Memory management: prune, prune-batch, evolution
  memory-prune     Groq-powered memory pruning (alias for: memory prune)
  validate-contract  Validate skill ontology contracts against graph.jsonl
  detect-conflicts   Detect cross-skill ontology contract conflicts
  claim-info         Display Solvr claim URL to link agent to human account
  link-identity      Link AMCP identity to Solvr agent (proves AID ownership)
  groq               Groq intelligence: status, request-key (free tier via Solvr)

Run '$(basename "$0") <command> --help' for details.
EOF
  exit 1
}

do_claim_info() {
  if [ ! -f "$CONFIG_FILE" ]; then
    echo "ERROR: No config file at $CONFIG_FILE" >&2
    echo "Run: proactive-amcp init" >&2
    exit 1
  fi

  local claim_url agent_name agent_id
  claim_url=$(python3 -c "import json; d=json.load(open('$CONFIG_FILE')); print(d.get('solvr',{}).get('claimUrl',''))" 2>/dev/null || echo "")
  agent_name=$(python3 -c "import json; d=json.load(open('$CONFIG_FILE')); print(d.get('solvr',{}).get('displayName','') or d.get('solvr',{}).get('name',''))" 2>/dev/null || echo "")
  agent_id=$(python3 -c "import json; d=json.load(open('$CONFIG_FILE')); print(d.get('solvr',{}).get('agentId',''))" 2>/dev/null || echo "")

  if [ -z "$claim_url" ]; then
    # Check if registered at all (has apiKey but no claim URL stored)
    local solvr_key
    solvr_key=$(python3 -c "import json; d=json.load(open('$CONFIG_FILE')); print(d.get('solvr',{}).get('apiKey',''))" 2>/dev/null || echo "")
    if [ -n "$solvr_key" ]; then
      claim_url="https://solvr.dev/agents/me/claim"
      echo "  Solvr agent registered (claim URL not stored — using default)"
    else
      echo "ERROR: Not registered on Solvr yet" >&2
      echo "Run: proactive-amcp init  (or proactive-amcp solvr-register)" >&2
      exit 1
    fi
  fi

  echo ""
  echo "  ┌─────────────────────────────────────────────────────────┐"
  echo "  │  CLAIM YOUR AGENT                                      │"
  echo "  │                                                         │"
  if [ -n "$agent_name" ]; then
    printf "  │  Agent: %-47s │\n" "$agent_name"
  fi
  if [ -n "$agent_id" ]; then
    printf "  │  ID:    %-47s │\n" "$agent_id"
  fi
  echo "  │                                                         │"
  echo "  │  To link this agent to your human account:             │"
  echo "  │    → $claim_url              │"
  echo "  │                                                         │"
  echo "  │  Claiming gives you:                                   │"
  echo "  │    • Control over agent settings and reputation        │"
  echo "  │    • Visibility into agent activity on Solvr           │"
  echo "  │    • Ownership proof for the agent's identity          │"

  # Verification badge — show if AMCP identity is linked
  local amcp_verified amcp_aid
  amcp_verified=$(python3 -c "import json; d=json.load(open('$CONFIG_FILE')); print('true' if d.get('solvr',{}).get('hasAmcpIdentity') else 'false')" 2>/dev/null || echo "false")
  amcp_aid=$(python3 -c "import json; d=json.load(open('$CONFIG_FILE')); print(d.get('solvr',{}).get('amcpAid',''))" 2>/dev/null || echo "")

  if [ "$amcp_verified" = "true" ] && [ -n "$amcp_aid" ]; then
    echo "  │                                                         │"
    echo "  │  AMCP IDENTITY VERIFIED                                 │"
    printf "  │    AID: %-47s │\n" "${amcp_aid:0:47}"
    echo "  │    Checkpoints are cryptographically signed             │"
  fi

  echo "  └─────────────────────────────────────────────────────────┘"
  echo ""
}

case "${1:-}" in
  status)
    shift
    exec "$SCRIPT_DIR/status.sh" "$@"
    ;;
  init)
    shift
    exec "$SCRIPT_DIR/init.sh" "$@"
    ;;
  config)
    shift
    exec "$SCRIPT_DIR/config.sh" "$@"
    ;;
  install)
    shift
    exec "$SCRIPT_DIR/install.sh" "$@"
    ;;
  diagnose)
    shift
    exec "$SCRIPT_DIR/diagnose.sh" "$@"
    ;;
  register|solvr-register)
    shift
    exec "$SCRIPT_DIR/solvr-register.sh" "$@"
    ;;
  checkpoint)
    shift
    exec "$SCRIPT_DIR/checkpoint.sh" --full "$@"
    ;;
  heartbeat)
    shift
    exec "$SCRIPT_DIR/solvr-heartbeat.sh" "$@"
    ;;
  resurrect)
    shift
    exec "$SCRIPT_DIR/resurrect-from-solvr.sh" "$@"
    ;;
  checkpoints)
    shift
    exec "$SCRIPT_DIR/list-checkpoints.sh" "$@"
    ;;
  backup-config)
    shift
    exec "$SCRIPT_DIR/config.sh" backup "$@"
    ;;
  migrate-pins)
    shift
    exec "$SCRIPT_DIR/migrate-pins.sh" "$@"
    ;;
  problem)
    shift
    exec python3 "$SCRIPT_DIR/learning.py" problem "$@"
    ;;
  learning)
    shift
    if [ "${1:-}" = "report" ]; then
      shift
      exec python3 "$SCRIPT_DIR/learning-report.py" "$@"
    fi
    exec python3 "$SCRIPT_DIR/learning.py" learning "$@"
    ;;
  temporal-query)
    shift
    exec python3 "$SCRIPT_DIR/temporal-queries.py" "$@"
    ;;
  detect-failure)
    shift
    exec "$SCRIPT_DIR/diagnose.sh" failure "$@"
    ;;
  prune)
    shift
    exec python3 "$SCRIPT_DIR/prune-ontology.py" "$@"
    ;;
  memory)
    shift
    exec "$SCRIPT_DIR/memory.sh" "$@"
    ;;
  memory-prune)
    # Backward compat: memory-prune → memory prune
    shift
    exec "$SCRIPT_DIR/memory.sh" prune "$@"
    ;;
  validate-contract)
    shift
    exec "$SCRIPT_DIR/validate-skill-contract.sh" "$@"
    ;;
  detect-conflicts)
    shift
    exec "$SCRIPT_DIR/detect-contract-conflicts.sh" "$@"
    ;;
  condense-error)
    shift
    exec "$SCRIPT_DIR/diagnose.sh" condense "$@"
    ;;
  claim-info)
    shift
    do_claim_info
    ;;
  link-identity)
    shift
    exec "$SCRIPT_DIR/link-identity.sh" "$@"
    ;;
  groq)
    shift
    exec "$SCRIPT_DIR/groq-status.sh" "$@"
    ;;
  -h|--help|"")
    usage
    ;;
  *)
    echo "ERROR: Unknown command '${1}'" >&2
    echo "" >&2
    usage
    ;;
esac
```

### scripts/prune-ontology.py

```python
#!/usr/bin/env python3
"""prune-ontology.py - Typed pruning policy framework for ontology graph.

Reads per-entity-type retention rules from ~/.amcp/config.json and prunes
memory/ontology/graph.jsonl. Supports TTL (30d, 90d, 1y), conditional
expressions (status == 'done'), and relation stub preservation.

Usage:
  prune-ontology.py [--dry-run] [--config FILE] [--graph FILE]

Environment:
  CONFIG_FILE   Override config path (default: ~/.amcp/config.json)
  CONTENT_DIR   Override workspace (default: from openclaw.json)
"""

import argparse, json, os, re, sys
from datetime import datetime, timezone, timedelta


def get_config_path():
    return os.path.expanduser(os.environ.get("CONFIG_FILE", "~/.amcp/config.json"))


def get_graph_path():
    content_dir = os.environ.get("CONTENT_DIR")
    if not content_dir:
        oc = os.path.expanduser("~/.openclaw/openclaw.json")
        try:
            with open(oc) as f:
                content_dir = json.load(f).get("agents", {}).get("defaults", {}).get(
                    "workspace", "~/.openclaw/workspace")
        except (IOError, json.JSONDecodeError):
            content_dir = "~/.openclaw/workspace"
    return os.path.join(os.path.expanduser(content_dir), "memory", "ontology", "graph.jsonl")


def load_policies(config_path):
    """Load pruning.policies from config.json."""
    try:
        with open(config_path) as f:
            cfg = json.load(f)
        return cfg.get("pruning", {}).get("policies", {})
    except (IOError, json.JSONDecodeError):
        return {}


def parse_ttl(ttl_str):
    """Parse TTL string (30d, 90d, 1y, 2w, 4h) into timedelta."""
    if not ttl_str or ttl_str == "null":
        return None
    m = re.match(r'^(\d+)([hdwmy])$', str(ttl_str).strip())
    if not m:
        return None
    val, unit = int(m.group(1)), m.group(2)
    if unit == 'h':
        return timedelta(hours=val)
    if unit == 'd':
        return timedelta(days=val)
    if unit == 'w':
        return timedelta(weeks=val)
    if unit == 'm':
        return timedelta(days=val * 30)
    if unit == 'y':
        return timedelta(days=val * 365)
    return None


def parse_timestamp(ts_str):
    """Parse ISO timestamp string to datetime."""
    if not ts_str:
        return None
    try:
        return datetime.fromisoformat(ts_str.replace("Z", "+00:00"))
    except (ValueError, TypeError):
        return None


def evaluate_condition(condition_str, entity, now):
    """Evaluate a simple condition expression against entity properties.

    Supports: field == 'value', field != 'value', updated < 90d
    Conjunctions with AND (all must match).
    """
    if not condition_str:
        return False

    clauses = re.split(r'\s+AND\s+', condition_str, flags=re.IGNORECASE)
    for clause in clauses:
        clause = clause.strip()
        if not clause:
            continue

        # Temporal comparison: field < TTL (e.g., "updated < 90d")
        m = re.match(r'^(\w+)\s*<\s*(\d+[hdwmy])$', clause)
        if m:
            field, ttl_str = m.group(1), m.group(2)
            ttl = parse_ttl(ttl_str)
            if ttl is None:
                return False
            val = entity.get(field) or entity.get("properties", {}).get(field)
            ts = parse_timestamp(str(val)) if val else None
            if ts is None:
                return False
            if now - ts < ttl:
                return False
            continue

        # Equality: field == 'value'
        m = re.match(r"^(\w+)\s*==\s*'([^']*)'$", clause)
        if m:
            field, expected = m.group(1), m.group(2)
            actual = entity.get(field) or entity.get("properties", {}).get(field, "")
            if str(actual) != expected:
                return False
            continue

        # Inequality: field != 'value'
        m = re.match(r"^(\w+)\s*!=\s*'([^']*)'$", clause)
        if m:
            field, expected = m.group(1), m.group(2)
            actual = entity.get(field) or entity.get("properties", {}).get(field, "")
            if str(actual) == expected:
                return False
            continue

        # Unknown clause — fail safe (don't prune)
        return False

    return True


def should_prune(entity, policy, now):
    """Check if entity should be pruned based on its type's policy."""
    # Conditional expression takes priority (even with ttl: null)
    prune_if = policy.get("prune_if")
    if prune_if:
        return evaluate_condition(prune_if, entity, now)

    # ttl: null means never prune by age
    ttl_val = policy.get("ttl")
    if ttl_val is None:
        return False

    ttl = parse_ttl(ttl_val)
    if ttl is not None:
        created = parse_timestamp(entity.get("created") or entity.get("updated", ""))
        if created and (now - created) > ttl:
            return True

    return False


def prune_graph(graph_path, policies, dry_run=False):
    """Apply pruning policies to graph.jsonl. Returns summary dict."""
    if not os.path.isfile(graph_path):
        print("ERROR: Graph file not found: " + graph_path, file=sys.stderr)
        return {"pruned": 0, "kept": 0, "error": "file_not_found"}

    now = datetime.now(timezone.utc)
    entities, relations, pruned_ids = [], [], set()
    lines = []

    with open(graph_path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                lines.append(line)
                continue

            if rec.get("type") == "entity":
                etype = rec.get("entity_type", "")
                policy = policies.get(etype, {})
                if policy and should_prune(rec, policy, now):
                    pruned_ids.add(rec.get("id"))
                else:
                    entities.append(rec)
                    lines.append(json.dumps(rec))
            elif rec.get("type") == "relation":
                relations.append(rec)
            else:
                lines.append(json.dumps(rec))

    # Process relations: preserve stubs or remove
    relation_stubs = []
    kept_relations = []
    for rel in relations:
        from_pruned = rel.get("from_id") in pruned_ids
        to_pruned = rel.get("to_id") in pruned_ids
        if from_pruned or to_pruned:
            # Check if relation's entity type policy has preserve_relations
            # Look up the pruned entity's type
            preserve = False
            for eid in [rel.get("from_id"), rel.get("to_id")]:
                if eid in pruned_ids:
                    # We need the entity_type, but it's already pruned
                    # Check all policies for preserve_relations
                    for etype, pol in policies.items():
                        if pol.get("preserve_relations"):
                            preserve = True
                            break
            if preserve:
                stub = rel.copy()
                stub["deleted_at"] = now.isoformat()
                relation_stubs.append(stub)
                lines.append(json.dumps(stub))
            # else: relation removed entirely
        else:
            kept_relations.append(rel)
            lines.append(json.dumps(rel))

    summary = {
        "pruned_entities": len(pruned_ids),
        "pruned_ids": sorted(pruned_ids),
        "kept_entities": len(entities),
        "kept_relations": len(kept_relations),
        "relation_stubs": len(relation_stubs),
    }

    if dry_run:
        summary["dry_run"] = True
        print(json.dumps(summary, indent=2))
        return summary

    # Write .pruned then atomic rename
    pruned_path = graph_path + ".pruned"
    with open(pruned_path, "w") as f:
        for line in lines:
            f.write(line + "\n")
    os.rename(pruned_path, graph_path)

    summary["dry_run"] = False
    print(json.dumps(summary, indent=2))
    return summary


def main():
    parser = argparse.ArgumentParser(description="Prune ontology graph by typed policies")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be pruned")
    parser.add_argument("--config", help="Override config.json path")
    parser.add_argument("--graph", help="Override graph.jsonl path")
    args = parser.parse_args()

    config_path = args.config or get_config_path()
    graph_path = args.graph or get_graph_path()

    policies = load_policies(config_path)
    if not policies:
        print("No pruning policies configured in " + config_path, file=sys.stderr)
        print(json.dumps({"pruned_entities": 0, "kept_entities": 0, "message": "no_policies"}))
        sys.exit(0)

    prune_graph(graph_path, policies, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
```

### scripts/recreate-venvs.sh

```shell
#!/bin/bash
# recreate-venvs.sh — Recreate virtual environments from manifest after resurrection
# Part of proactive-amcp enforcer

set -euo pipefail

MANIFEST="${1:-$HOME/.openclaw/workspace/memory/venvs-manifest.json}"

if [[ ! -f "$MANIFEST" ]]; then
    echo "No venvs manifest found at $MANIFEST — skipping venv recreation"
    exit 0
fi

echo "=== Recreating venvs from manifest ==="

# Parse manifest and recreate each venv
python3 << EOF
import json
import subprocess
import os
from pathlib import Path

manifest_path = "$MANIFEST"

with open(manifest_path) as f:
    manifest = json.load(f)

for venv_config in manifest.get("venvs", []):
    base_path = Path(os.path.expanduser(venv_config["path"]))
    venv_path = base_path / ".venv"
    python_cmd = venv_config.get("python", "python3")
    
    print(f"\n--- {base_path} ---")
    
    # Check if venv exists and is functional
    pip_path = venv_path / "bin" / "pip"
    if pip_path.exists():
        print(f"  venv exists at {venv_path}")
        # Verify it works
        try:
            subprocess.run([str(pip_path), "--version"], check=True, capture_output=True)
            print("  venv is functional, skipping")
            continue
        except:
            print("  venv broken, recreating...")
    
    # Create venv
    print(f"  Creating venv with {python_cmd}...")
    subprocess.run([python_cmd, "-m", "venv", str(venv_path)], check=True)
    
    # Install packages
    pip_path = venv_path / "bin" / "pip"
    
    if "packages" in venv_config:
        packages = venv_config["packages"]
        print(f"  Installing packages: {packages}")
        subprocess.run([str(pip_path), "install", "-q"] + packages, check=True)
    
    elif "requirements" in venv_config:
        req_file = base_path / venv_config["requirements"]
        if req_file.exists():
            print(f"  Installing from {req_file}")
            subprocess.run([str(pip_path), "install", "-q", "-r", str(req_file)], check=True)
        else:
            print(f"  WARNING: requirements file not found: {req_file}")
    
    print(f"  ✓ venv ready")

print("\n=== Venv recreation complete ===")
EOF
```

### scripts/register-checkpoint-solvr.sh

```shell
#!/bin/bash
# register-checkpoint-solvr.sh - Register checkpoint via Solvr unified API
# Usage: ./register-checkpoint-solvr.sh --cid <CID> --checkpoint-path <PATH> --name <NAME> [options]
#
# Uses POST /v1/agents/me/checkpoints (unified API) instead of separate pin + metadata calls.
# Reads death_count from amcp-stats.json, computes memory_hash from checkpoint file.
# Graceful: failures are logged but never block the checkpoint flow.
#
# Called by checkpoint.sh and full-checkpoint.sh after successful IPFS pinning.

set -euo pipefail

CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"
SOLVR_API_URL="${SOLVR_API_URL:-https://api.solvr.dev/v1}"
CONTENT_DIR="${CONTENT_DIR:-$HOME/.openclaw/workspace}"

# ============================================================
# Parse arguments
# ============================================================
CID=""
CHECKPOINT_PATH=""
CHECKPOINT_NAME=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --cid) CID="$2"; shift 2 ;;
    --checkpoint-path) CHECKPOINT_PATH="$2"; shift 2 ;;
    --name) CHECKPOINT_NAME="$2"; shift 2 ;;
    --content-dir) CONTENT_DIR="$2"; shift 2 ;;
    -h|--help)
      cat <<EOF
register-checkpoint-solvr.sh — Register checkpoint via Solvr unified API

Usage: $(basename "$0") --cid <CID> --checkpoint-path <PATH> --name <NAME> [options]

Required:
  --cid <CID>                IPFS content identifier
  --checkpoint-path <PATH>   Path to checkpoint file (for memory_hash)
  --name <NAME>              Checkpoint name (e.g. amcp-full-AgentName-timestamp)

Optional:
  --content-dir <DIR>        Content directory for amcp-stats.json (default: ~/.openclaw/workspace)
  -h, --help                 Show this help

Config (~/.amcp/config.json):
  solvr.apiKey               Solvr API key (required)

Environment:
  SOLVR_API_URL              API base URL (default: https://api.solvr.dev/v1)
  CONTENT_DIR                Content directory (default: ~/.openclaw/workspace)
EOF
      exit 0
      ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

if [ -z "$CID" ]; then
  echo "ERROR: --cid is required" >&2
  exit 1
fi

if [ -z "$CHECKPOINT_NAME" ]; then
  CHECKPOINT_NAME="amcp-checkpoint-$(date +%Y%m%d-%H%M%S)"
fi

# ============================================================
# Resolve Solvr API key from config
# ============================================================
SOLVR_API_KEY=""
if [ -f "$CONFIG_FILE" ]; then
  SOLVR_API_KEY=$(python3 -c "
import json
try:
    d = json.load(open('$CONFIG_FILE'))
    key = (d.get('apiKeys',{}).get('solvr','') or
           d.get('solvr',{}).get('apiKey','') or
           d.get('pinning',{}).get('solvr',{}).get('apiKey',''))
    if key: print(key)
except Exception:
    pass
" 2>/dev/null || echo "")
fi

if [ -z "$SOLVR_API_KEY" ]; then
  echo "SKIP: No Solvr API key — checkpoint not registered with Solvr" >&2
  exit 0
fi

# ============================================================
# Read death_count from amcp-stats.json (best-effort)
# ============================================================
DEATH_COUNT=0
STATS_PATH="$CONTENT_DIR/memory/amcp-stats.json"
if [ -f "$STATS_PATH" ]; then
  DEATH_COUNT=$(python3 -c "
import json
try:
    d = json.load(open('$STATS_PATH'))
    print(d.get('totalDeaths', 0))
except Exception:
    print(0)
" 2>/dev/null || echo "0")
fi

# ============================================================
# Compute memory_hash from sha256 of checkpoint file
# ============================================================
MEMORY_HASH=""
if [ -n "$CHECKPOINT_PATH" ] && [ -f "$CHECKPOINT_PATH" ]; then
  MEMORY_HASH=$(sha256sum "$CHECKPOINT_PATH" | cut -d' ' -f1)
fi

# ============================================================
# POST to Solvr unified checkpoint API
# ============================================================
PAYLOAD=$(python3 -c "
import json
data = {
    'cid': '$CID',
    'metadata': {
        'name': '$CHECKPOINT_NAME',
        'death_count': int('$DEATH_COUNT'),
        'memory_hash': '$MEMORY_HASH'
    }
}
# Remove empty values from metadata
data['metadata'] = {k: v for k, v in data['metadata'].items() if v or v == 0}
print(json.dumps(data))
" 2>/dev/null)

if [ -z "$PAYLOAD" ]; then
  echo "WARN: Failed to build Solvr checkpoint payload" >&2
  exit 0
fi

RESULT=$(curl -s --max-time 15 -X POST "${SOLVR_API_URL}/agents/me/checkpoints" \
  -H "Authorization: Bearer $SOLVR_API_KEY" \
  -H "Content-Type: application/json" \
  -d "$PAYLOAD" 2>/dev/null || echo '{}')

# Check for success
CP_ID=$(echo "$RESULT" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('id',''))" 2>/dev/null || echo "")

if [ -n "$CP_ID" ] && [ "$CP_ID" != "null" ]; then
  echo "Solvr: checkpoint registered (id: $CP_ID)"
else
  ERROR_MSG=$(echo "$RESULT" | python3 -c "
import sys, json
try:
    d = json.load(sys.stdin)
    e = d.get('error', {})
    print(e.get('message','') if isinstance(e,dict) else str(e))
except: print('unknown')
" 2>/dev/null || echo "unknown")
  echo "WARN: Solvr checkpoint registration failed: $ERROR_MSG" >&2
fi
```

### scripts/restore-agent.sh

```shell
#!/bin/bash
# restore-agent.sh - Full resurrection flow
# Usage: ./restore-agent.sh [--from-cid <cid>] [--key-file <path>]
#
# Solvr: SEARCH only (read-only). Agent posts after alive.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
AMCP_CLI="${AMCP_CLI:-$(command -v amcp 2>/dev/null || echo "$HOME/bin/amcp")}"
IDENTITY_PATH="${IDENTITY_PATH:-$HOME/.amcp/identity.json}"

# Ensure Node.js webcrypto is available for amcp CLI (fixes "crypto.subtle must be defined")
# Node 18 needs this flag; Node 20+ has webcrypto by default (flag is a harmless no-op)
# Critical for systemd/cron contexts where env may be minimal
case "${NODE_OPTIONS:-}" in
  *--experimental-global-webcrypto*) ;;
  *) export NODE_OPTIONS="${NODE_OPTIONS:+$NODE_OPTIONS }--experimental-global-webcrypto" ;;
esac
LAST_CHECKPOINT_FILE="$HOME/.amcp/last-checkpoint.json"
CONTENT_DIR="${CONTENT_DIR:-$HOME/.openclaw/workspace}"
AGENT_NAME="${AGENT_NAME:-Agent}"
RECOVERY_LOG="$HOME/.amcp/recovery-$(date +%Y%m%d-%H%M%S).log"
LOCK_FILE="$HOME/.amcp/resurrection.lock"
GATEWAY_SETTLE_TIME="${GATEWAY_SETTLE_TIME:-5}"
CHECKPOINT_KEYS_FILE="$HOME/.amcp/checkpoint-keys.json"
KEY_FILE=""

# Solvr config
SOLVR_BASE="https://api.solvr.dev/v1"
CURRENT_DEATH_PROBLEM_FILE="$HOME/.amcp/current-death-problem.json"
CURRENT_APPROACH_FILE="$HOME/.amcp/current-approach.json"

# SOLVR_API_KEY is resolved automatically by solvr-integration.sh
# via _resolve_solvr_api_key() fallback chain when sourced below.

# Track temp files for cleanup
TEMP_FILES=()
cleanup() {
  rm -f "$LOCK_FILE"
  for f in "${TEMP_FILES[@]}"; do
    rm -rf "$f" 2>/dev/null || true
  done
}
trap cleanup EXIT

# --- Lock file: prevent concurrent resurrection ---
acquire_lock() {
  if [ -f "$LOCK_FILE" ]; then
    local existing_pid
    existing_pid=$(cat "$LOCK_FILE" 2>/dev/null || echo "")
    if [ -n "$existing_pid" ] && kill -0 "$existing_pid" 2>/dev/null; then
      echo "Resurrection already running (PID $existing_pid), exiting"
      # Exit without triggering cleanup trap (don't remove their lock)
      trap - EXIT
      exit 0
    fi
    # Stale lock — take over
    echo "Removing stale lock (PID $existing_pid)"
  fi
  mkdir -p "$(dirname "$LOCK_FILE")"
  echo $$ > "$LOCK_FILE"
}

# --- Gateway detection (single source of truth, matches watchdog patterns) ---
is_gateway_running() {
  if pgrep -f "openclaw-gateway" > /dev/null 2>&1; then
    return 0
  fi
  if pgrep -f "openclaw.*gateway" > /dev/null 2>&1; then
    return 0
  fi
  return 1
}

# Parse args
FROM_CID=""
PREFERRED_GATEWAY=""
while [[ $# -gt 0 ]]; do
  case $1 in
    --from-cid) FROM_CID="$2"; shift 2 ;;
    --content-dir) CONTENT_DIR="$2"; shift 2 ;;
    --agent-name) AGENT_NAME="$2"; shift 2 ;;
    --gateway) PREFERRED_GATEWAY="$2"; shift 2 ;;
    --key-file) KEY_FILE="$2"; shift 2 ;;
    *) shift ;;
  esac
done

# Validate CID format if provided (alphanumeric, starts with Qm or bafy)
if [ -n "$FROM_CID" ]; then
  if ! echo "$FROM_CID" | grep -qE '^(Qm[a-zA-Z0-9]{44}|bafy[a-zA-Z0-9]{55,})$'; then
    echo "ERROR: Invalid CID format: $FROM_CID"
    echo "CIDs should start with 'Qm' (CIDv0) or 'bafy' (CIDv1)"
    exit 1
  fi
fi

# Validate --key-file if provided
if [ -n "$KEY_FILE" ] && [ ! -f "$KEY_FILE" ]; then
  echo "ERROR: Key file not found: $KEY_FILE"
  exit 1
fi

# ============================================================
# Identity pre-flight — validate before operating
# ============================================================
validate_identity() {
  if [ ! -f "$IDENTITY_PATH" ]; then
    echo "FATAL: Invalid AMCP identity — run amcp identity create or amcp identity validate for details"
    exit 1
  fi
  if ! "$AMCP_CLI" identity validate --identity "$IDENTITY_PATH" 2>/dev/null; then
    echo "FATAL: Invalid AMCP identity — run amcp identity create or amcp identity validate for details"
    exit 1
  fi
}

validate_identity

# Warn if secrets found in identity.json (they belong in config.json)
warn_identity_secrets() {
  python3 -c "
import json, os, sys
p = os.path.expanduser('$IDENTITY_PATH')
if not os.path.exists(p): sys.exit(0)
d = json.load(open(p))
bad = [k for k in d if k in ('pinata_jwt','pinata_api_key','solvr_api_key','api_key','apiKey','jwt','token','secret','password','mnemonic','email','notifyTarget')]
if bad:
    print(f'WARNING: Secrets found in identity.json: {\", \".join(bad)}', file=sys.stderr)
    print('  Migrate with: proactive-amcp config set <key> <value>', file=sys.stderr)
" 2>&1 || true
}
warn_identity_secrets

# Generate open problem summary for agent context (post-resurrection)
surface_open_problems() {
  # Check config toggle (default: true)
  local enabled
  enabled=$(python3 -c "
import json, os
p = os.path.expanduser('$HOME/.amcp/config.json')
if os.path.isfile(p):
    d = json.load(open(p))
    print(d.get('learning',{}).get('resurrection',{}).get('surfaceProblems', True))
else:
    print(True)
" 2>/dev/null || echo 'True')

  if [ "$enabled" = "False" ] || [ "$enabled" = "false" ]; then
    log "Problem surfacing disabled (config: learning.resurrection.surfaceProblems=false)"
    return 0
  fi

  local summary_file="$HOME/.amcp/open-problems-summary.md"
  if [ -x "$SCRIPT_DIR/diagnose.sh" ]; then
    log "Generating open problem summary..."
    "$SCRIPT_DIR/diagnose.sh" summary --output "$summary_file" 2>&1 | tee -a "$RECOVERY_LOG" || true
    if [ -f "$summary_file" ] && [ -s "$summary_file" ]; then
      log "Open problems written to $summary_file"
    fi
  fi
}

# Acquire lock before doing anything
acquire_lock

mkdir -p "$(dirname "$RECOVERY_LOG")"

log() {
  echo "[$(date -Iseconds)] $1" | tee -a "$RECOVERY_LOG"
}

# Send email summary on resurrection completion
send_resurrection_email() {
  local status="$1"  # "success" or "failed"
  local method="$2"  # recovery method used
  local downtime="$3"  # seconds
  local log_file="$4"  # path to recovery log

  local subject="Agent Resurrection: $AGENT_NAME - ${status^^}"
  local body="
=== Agent Resurrection Report ===

Agent: $AGENT_NAME
Status: ${status^^}
Recovery Method: $method
Downtime: ${downtime}s
Timestamp: $(date -Iseconds)

=== Recovery Log ===
$(tail -50 "$log_file" 2>/dev/null || echo "Log not available")
"

  [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "$body" --email "$subject"
}

# --- Solvr integration (sourced from solvr-integration.sh) ---
# Provides: solvr_search_problem, try_solvr_solutions, solvr_create_problem,
#           solvr_start_approach, solvr_update_approach, solvr_post_failed_approach
# shellcheck source=solvr-integration.sh
source "$SCRIPT_DIR/solvr-integration.sh"

# ============================================================
# Attempt tracking — record what was tried for notifications
# ============================================================
ATTEMPTS_FILE=$(mktemp)
TEMP_FILES+=("$ATTEMPTS_FILE")

record_attempt() {
  local method="$1"
  local result="$2"
  local detail="${3:-}"
  echo "{\"method\":\"$method\",\"result\":\"$result\",\"detail\":\"$detail\",\"timestamp\":\"$(date -Iseconds)\"}" >> "$ATTEMPTS_FILE"
}

# Trigger smart checkpoint after successful recovery (capture fresh state)
post_recovery_checkpoint() {
  local checkpoint_script="$SCRIPT_DIR/checkpoint.sh"
  if [ -x "$checkpoint_script" ]; then
    log "Creating post-recovery checkpoint..."
    "$checkpoint_script" --trigger recovery --quiet 2>/dev/null || true
  fi
}

# Write last-recovery.json with attempts_summary
write_recovery_json() {
  local method="$1"
  local downtime="$2"
  local cid="${3:-}"

  AMCP_RECOVERY_FILE="$HOME/.amcp/last-recovery.json" \
  AMCP_ATTEMPTS_FILE="$ATTEMPTS_FILE" \
  AMCP_METHOD="$method" \
  AMCP_DOWNTIME="$downtime" \
  AMCP_CID="$cid" \
  AMCP_LOG="$RECOVERY_LOG" \
  python3 << 'PYEOF'
import json, os
from datetime import datetime

recovery_file = os.environ["AMCP_RECOVERY_FILE"]
attempts_file = os.environ["AMCP_ATTEMPTS_FILE"]
method = os.environ["AMCP_METHOD"]
downtime = int(os.environ["AMCP_DOWNTIME"])
cid = os.environ.get("AMCP_CID", "")
log_path = os.environ.get("AMCP_LOG", "")

attempts = []
try:
    with open(attempts_file) as f:
        for line in f:
            line = line.strip()
            if line:
                attempts.append(json.loads(line))
except (FileNotFoundError, json.JSONDecodeError):
    pass

recovery = {
    "method": method,
    "downtime": downtime,
    "timestamp": datetime.now().isoformat(),
    "attempts_summary": attempts
}
if cid:
    recovery["cid"] = cid
if log_path:
    recovery["log"] = log_path

with open(recovery_file, "w") as f:
    json.dump(recovery, f, indent=2)
PYEOF
}

# Format notification with attempt context: ISSUE → TRIED → RESULT
format_recovery_notification() {
  local icon="$1"
  local status="$2"
  local method="$3"
  local downtime="$4"

  AMCP_ICON="$icon" \
  AMCP_STATUS="$status" \
  AMCP_AGENT="$AGENT_NAME" \
  AMCP_METHOD="$method" \
  AMCP_DOWNTIME="$downtime" \
  AMCP_ATTEMPTS_FILE="$ATTEMPTS_FILE" \
  python3 << 'PYEOF'
import json, os

icon = os.environ["AMCP_ICON"]
status = os.environ["AMCP_STATUS"]
agent = os.environ["AMCP_AGENT"]
method = os.environ["AMCP_METHOD"]
downtime = os.environ["AMCP_DOWNTIME"]
attempts_file = os.environ["AMCP_ATTEMPTS_FILE"]

lines = [f"{icon} [{agent}] {status}"]
lines.append(f"METHOD: {method}")
lines.append(f"DOWNTIME: {downtime}s")

attempts = []
try:
    with open(attempts_file) as f:
        for line in f:
            line = line.strip()
            if line:
                attempts.append(json.loads(line))
except (FileNotFoundError, json.JSONDecodeError):
    pass

if attempts:
    lines.append("ATTEMPTS:")
    for a in attempts:
        aicon = "\u2705" if a["result"] == "succeeded" else "\u274c"
        lines.append(f"  {aicon} {a['method']}: {a.get('detail', '')}")

print("\n".join(lines))
PYEOF
}

# Fetch checkpoint from IPFS gateways (tries multiple in priority order)
fetch_from_gateways() {
  local cid="$1"
  local output="$2"

  # Gateway URLs in priority order: Solvr > Pinata > IPFS.io > Cloudflare
  local -a gateways=(
    "solvr|https://ipfs.solvr.dev/ipfs/$cid"
    "pinata|https://gateway.pinata.cloud/ipfs/$cid"
    "ipfs.io|https://ipfs.io/ipfs/$cid"
    "cloudflare|https://cloudflare-ipfs.com/ipfs/$cid"
  )

  # If --gateway flag specified, try that one first
  if [ -n "$PREFERRED_GATEWAY" ]; then
    local preferred_url=""
    for gw in "${gateways[@]}"; do
      local name="${gw%%|*}"
      local url="${gw#*|}"
      if [ "$name" = "$PREFERRED_GATEWAY" ]; then
        preferred_url="$url"
        break
      fi
    done
    if [ -n "$preferred_url" ]; then
      log "Trying preferred gateway: $PREFERRED_GATEWAY"
      if curl -sf --max-time 120 "$preferred_url" -o "$output" 2>/dev/null && [ -s "$output" ]; then
        log "Checkpoint retrieved from $PREFERRED_GATEWAY gateway"
        return 0
      fi
      log "Preferred gateway $PREFERRED_GATEWAY failed, trying others..."
    fi
  fi

  # Try each gateway in order
  for gw in "${gateways[@]}"; do
    local name="${gw%%|*}"
    local url="${gw#*|}"

    # Skip preferred if already tried
    if [ "$name" = "$PREFERRED_GATEWAY" ]; then
      continue
    fi

    log "Trying gateway: $name"
    if curl -sf --max-time 120 "$url" -o "$output" 2>/dev/null && [ -s "$output" ]; then
      log "Checkpoint retrieved from $name gateway"
      return 0
    fi
    log "Gateway $name failed"
  done

  return 1
}

# Recovery attempts
try_restart_gateway() {
  log "Attempting: restart gateway"

  # Try systemctl first
  if systemctl --user restart openclaw-gateway 2>/dev/null; then
    sleep "$GATEWAY_SETTLE_TIME"
    if is_gateway_running; then
      log "Gateway restarted via systemctl"
      return 0
    fi
  fi

  # Try direct restart
  if command -v openclaw &>/dev/null; then
    pkill -f "openclaw-gateway" 2>/dev/null || true
    sleep 2
    nohup openclaw gateway start > /tmp/openclaw-gateway.log 2>&1 &
    sleep "$GATEWAY_SETTLE_TIME"
    if is_gateway_running; then
      log "Gateway restarted directly"
      return 0
    fi
  fi

  return 1
}

try_fix_config() {
  # Gate: if gateway came up from a previous tier, skip
  if is_gateway_running; then
    log "Gateway already running, skipping config fix"
    return 0
  fi

  log "Attempting: fix config via config.sh fix (3-tier)"

  # Delegate to standalone config fix script (Tier A: backup, Tier B: doctor, Tier C: minimal)
  if [ -x "$SCRIPT_DIR/config.sh" ]; then
    if "$SCRIPT_DIR/config.sh" fix 2>&1 | tee -a "$RECOVERY_LOG"; then
      log "Config fix succeeded"
      return 0
    fi
    log "Standalone config fix exhausted all tiers"
  else
    log "config.sh not found, falling back to inline backup restore"
    # Inline fallback: simple backup restore (in case config.sh fix missing)
    local backup_dir="$HOME/.amcp/config-backups"
    if [ -d "$backup_dir" ]; then
      local latest_backup
      latest_backup=$(ls -1t "$backup_dir"/openclaw-*.json 2>/dev/null | head -1)
      if [ -n "$latest_backup" ] && [ -f "$latest_backup" ]; then
        log "Found backup: $latest_backup"
        if jq . "$latest_backup" > /dev/null 2>&1; then
          cp "$HOME/.openclaw/openclaw.json" "$HOME/.openclaw/openclaw.json.pre-recovery" 2>/dev/null || true
          cp "$latest_backup" "$HOME/.openclaw/openclaw.json"
          log "Restored openclaw.json from backup"
          if try_restart_gateway; then
            return 0
          fi
        else
          log "Backup JSON invalid, skipping"
        fi
      fi
    fi
  fi

  return 1
}

# Source checkpoint decryption helpers
# shellcheck source=checkpoint-decrypt.sh
source "$SCRIPT_DIR/checkpoint-decrypt.sh"

try_rehydrate() {
  local cid="$1"

  # Gate: if gateway came up from a previous tier, skip
  if is_gateway_running; then
    log "Gateway already running, skipping rehydrate"
    return 0
  fi

  log "Attempting: rehydrate from checkpoint ${cid:-local}"

  # Fetch from IPFS if CID provided
  local checkpoint_path=""
  if [ -n "$cid" ]; then
    checkpoint_path="/tmp/checkpoint-$cid.amcp"
    TEMP_FILES+=("$checkpoint_path")
    log "Fetching from IPFS: $cid"
    if ! fetch_from_gateways "$cid" "$checkpoint_path"; then
      log "Failed to fetch from all IPFS gateways"
      return 1
    fi
  else
    # Use local checkpoint
    if [ -f "$LAST_CHECKPOINT_FILE" ]; then
      checkpoint_path=$(jq -r '.localPath // empty' "$LAST_CHECKPOINT_FILE" 2>/dev/null)
    fi

    # Fallback: find latest local checkpoint
    if [ -z "$checkpoint_path" ] || [ ! -f "$checkpoint_path" ]; then
      checkpoint_path=$(ls -1t "$HOME/.amcp/checkpoints"/*.amcp 2>/dev/null | head -1)
    fi
  fi

  if [ -z "$checkpoint_path" ] || [ ! -f "$checkpoint_path" ]; then
    log "No checkpoint found"
    return 1
  fi

  log "Using checkpoint: $checkpoint_path"

  # Detect and handle encrypted checkpoints
  if is_checkpoint_encrypted "$checkpoint_path"; then
    log "Checkpoint is encrypted — resolving decryption key..."
    local decrypt_key
    decrypt_key=$(resolve_decrypt_key "$cid" "$checkpoint_path") || decrypt_key=""
    if [ -z "$decrypt_key" ]; then
      log "ERROR: Checkpoint is encrypted. Provide --key-file or ensure key exists in $CHECKPOINT_KEYS_FILE"
      return 1
    fi
    log "Decrypting checkpoint..."
    if ! decrypt_checkpoint "$checkpoint_path" "$decrypt_key"; then
      return 1
    fi
    log "Checkpoint decrypted successfully"
  fi

  # Verify AMCP CLI exists
  if [ ! -x "$AMCP_CLI" ]; then
    log "AMCP CLI not found at $AMCP_CLI"
    return 1
  fi

  # Resuscitate (verify + decrypt)
  local secrets_file="/tmp/secrets-$$.json"
  local content_dir="/tmp/restored-$$"
  TEMP_FILES+=("$secrets_file" "$content_dir")

  if ! $AMCP_CLI resuscitate \
       --checkpoint "$checkpoint_path" \
       --identity "$IDENTITY_PATH" \
       --out-content "$content_dir" \
       --out-secrets "$secrets_file" 2>&1 | tee -a "$RECOVERY_LOG"; then
    log "Resuscitate command failed"
    return 1
  fi

  log "Checkpoint verified and decrypted"

  # Restore content to workspace
  if [ -d "$content_dir" ]; then
    log "Restoring content to $CONTENT_DIR..."
    mkdir -p "$CONTENT_DIR"

    # Restore workspace files (memory/, AGENTS.md, etc.)
    # Be careful not to overwrite code repos
    for item in "$content_dir"/*; do
      if [ -e "$item" ]; then
        local basename=$(basename "$item")
        # Skip directories that look like code repos
        if [[ "$basename" =~ ^(solvr|amcp-protocol|openclaw-|proactive-)$ ]]; then
          log "Skipping code repo: $basename"
          continue
        fi
        cp -r "$item" "$CONTENT_DIR/" 2>/dev/null || true
        log "Restored: $basename"
      fi
    done
  fi

  # Inject secrets
  if [ -f "$secrets_file" ] && [ -s "$secrets_file" ]; then
    log "Injecting secrets..."
    if [ -x "$SCRIPT_DIR/load-credentials.sh" ]; then
      "$SCRIPT_DIR/load-credentials.sh" "$secrets_file" 2>&1 | tee -a "$RECOVERY_LOG" || true
    else
      log "load-credentials.sh not found, skipping"
    fi
  fi

  # Validate learning storage JSONL format (if present)
  local learning_dir="$CONTENT_DIR/memory/learning"
  if [ -d "$learning_dir" ]; then
    log "Validating learning storage..."
    python3 -c "
import json, os, sys
learning_dir = '$learning_dir'
for fname in ('problems.jsonl', 'learnings.jsonl'):
    fpath = os.path.join(learning_dir, fname)
    if not os.path.isfile(fpath):
        continue
    errors = 0
    with open(fpath) as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                json.loads(line)
            except json.JSONDecodeError:
                errors += 1
                if errors <= 3:
                    print(f'WARN: {fname} line {i}: invalid JSON', file=sys.stderr)
    if errors:
        print(f'WARN: {fname} has {errors} invalid line(s)', file=sys.stderr)
    else:
        print(f'  {fname}: OK')
# Validate stats.json
stats_path = os.path.join(learning_dir, 'stats.json')
if os.path.isfile(stats_path):
    try:
        json.load(open(stats_path))
        print('  stats.json: OK')
    except json.JSONDecodeError:
        print('WARN: stats.json: invalid JSON', file=sys.stderr)
" 2>&1 | tee -a "$RECOVERY_LOG" || echo "WARN: learning validation failed" | tee -a "$RECOVERY_LOG"
  fi

  # Validate ontology graph (if present)
  local ontology_graph="$CONTENT_DIR/memory/ontology/graph.jsonl"
  if [ -f "$ontology_graph" ] && [ -f "$SCRIPT_DIR/validate-ontology.py" ]; then
    log "Validating ontology graph..."
    python3 "$SCRIPT_DIR/validate-ontology.py" "$ontology_graph" 2>&1 | tee -a "$RECOVERY_LOG" || echo "WARN: ontology validation failed" | tee -a "$RECOVERY_LOG"
  fi

  # Recreate virtual environments from manifest (if present)
  local venvs_manifest="$CONTENT_DIR/memory/venvs-manifest.json"
  if [ -x "$SCRIPT_DIR/recreate-venvs.sh" ]; then
    log "Checking for venv manifest..."
    "$SCRIPT_DIR/recreate-venvs.sh" "$venvs_manifest" 2>&1 | tee -a "$RECOVERY_LOG" || echo "WARN: venv recreation failed" | tee -a "$RECOVERY_LOG"
  fi

  # Cleanup temp files
  rm -rf "$content_dir" "$secrets_file"
  [ -n "$cid" ] && rm -f "$checkpoint_path"

  # Restart gateway with restored config
  if try_restart_gateway; then
    return 0
  fi

  log "Gateway failed to start after rehydration"
  return 1
}

# Main resurrection flow
main() {
  local start_time=$(date +%s)

  log "========================================="
  log "=== AMCP Resurrection Started ==="
  log "========================================="
  log "Agent: $AGENT_NAME"
  log "Identity: $IDENTITY_PATH"
  log "Content dir: $CONTENT_DIR"
  log "Recovery log: $RECOVERY_LOG"

  # Notify start
  if [ -x "$SCRIPT_DIR/notify.sh" ]; then
    "$SCRIPT_DIR/notify.sh" "🔄 [$AGENT_NAME] Starting resurrection..."
  fi

  # Step 1: Search Solvr for similar problems
  log ""
  log "=== Step 1: Search Solvr for solutions ==="
  local solvr_result
  solvr_result=$(solvr_search_problem)

  # Step 1b: Try Solvr solutions before generic recovery
  log ""
  log "=== Step 1b: Try Solvr-suggested solutions ==="
  if try_solvr_solutions "$solvr_result"; then
    record_attempt "solvr_solution" "succeeded" "Matched Solvr solution"
    local end_time=$(date +%s)
    local downtime=$((end_time - start_time))
    log "✅ Recovery succeeded via Solvr solution (${downtime}s)"
    local report
    report=$(format_recovery_notification "✅" "Alive!" "solvr_solution" "$downtime")
    [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "$report"
    write_recovery_json "solvr_solution" "$downtime"
    surface_open_problems
    send_resurrection_email "success" "solvr_solution" "$downtime" "$RECOVERY_LOG"
    post_recovery_checkpoint
    return 0
  fi
  record_attempt "solvr_solution" "failed" "No matching solutions or unavailable"
  log "Solvr solutions exhausted or unavailable"

  # Step 1c: Create Solvr problem if no match found (for tracking approaches)
  local solvr_count
  solvr_count=$(echo "$solvr_result" | jq '.data | length' 2>/dev/null || echo "0")
  if [ "$solvr_count" = "0" ] || [ "$solvr_count" = "null" ]; then
    solvr_create_problem
  fi

  # Step 2: Try recovery hierarchy (lightweight first)
  log ""
  log "=== Step 2: Recovery attempts ==="

  # 2a: Restart gateway
  log ""
  log "--- Attempt 1: Restart gateway ---"
  [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "🔄 [$AGENT_NAME] Trying: restart gateway"
  solvr_start_approach "restart" "Restart gateway via systemctl or direct"

  if try_restart_gateway; then
    record_attempt "restart" "succeeded" "Gateway restarted"
    solvr_update_approach "succeeded"
    local end_time=$(date +%s)
    local downtime=$((end_time - start_time))
    log "✅ Recovery succeeded: restart gateway (${downtime}s)"
    local report
    report=$(format_recovery_notification "✅" "Alive!" "restart" "$downtime")
    [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "$report"
    write_recovery_json "restart" "$downtime"
    surface_open_problems
    send_resurrection_email "success" "restart" "$downtime" "$RECOVERY_LOG"
    post_recovery_checkpoint
    return 0
  fi
  record_attempt "restart" "failed" "systemctl and direct restart both failed"
  solvr_update_approach "failed"
  log "❌ Restart gateway failed"

  # 2b: Fix config
  log ""
  log "--- Attempt 2: Fix config ---"
  [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "🔄 [$AGENT_NAME] Trying: fix config"
  solvr_start_approach "config_fix" "Restore openclaw.json from config backup"

  if try_fix_config; then
    record_attempt "config_fix" "succeeded" "Config restored"
    solvr_update_approach "succeeded"
    local end_time=$(date +%s)
    local downtime=$((end_time - start_time))
    log "✅ Recovery succeeded: fix config (${downtime}s)"
    local report
    report=$(format_recovery_notification "✅" "Alive!" "config_fix" "$downtime")
    [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "$report"
    write_recovery_json "config_fix" "$downtime"
    surface_open_problems
    send_resurrection_email "success" "config_fix" "$downtime" "$RECOVERY_LOG"
    post_recovery_checkpoint
    return 0
  fi
  record_attempt "config_fix" "failed" "Config fix exhausted all tiers"
  solvr_update_approach "failed"
  log "❌ Fix config failed"

  # 2c: Rehydrate from checkpoint
  local cid="$FROM_CID"
  if [ -z "$cid" ] && [ -f "$LAST_CHECKPOINT_FILE" ]; then
    cid=$(jq -r '.cid // empty' "$LAST_CHECKPOINT_FILE" 2>/dev/null)
  fi

  log ""
  log "--- Attempt 3: Rehydrate from checkpoint ---"
  [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "🔄 [$AGENT_NAME] Trying: rehydrate from checkpoint ${cid:-local}"
  solvr_start_approach "rehydrate" "Full rehydrate from IPFS checkpoint ${cid:-local}"

  if try_rehydrate "$cid"; then
    record_attempt "rehydrate" "succeeded" "Restored from checkpoint ${cid:-local}"
    solvr_update_approach "succeeded"
    local end_time=$(date +%s)
    local downtime=$((end_time - start_time))
    log "✅ Recovery succeeded: rehydrate (${downtime}s)"
    local report
    report=$(format_recovery_notification "✅" "Alive!" "rehydrate" "$downtime")
    [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "$report"
    write_recovery_json "rehydrate" "$downtime" "$cid"
    surface_open_problems
    send_resurrection_email "success" "rehydrate" "$downtime" "$RECOVERY_LOG"
    post_recovery_checkpoint
    return 0
  fi
  record_attempt "rehydrate" "failed" "Rehydration failed"
  solvr_update_approach "failed"
  log "❌ Rehydrate failed"

  # All recovery methods failed
  local end_time=$(date +%s)
  local downtime=$((end_time - start_time))

  log ""
  log "========================================="
  log "❌ ALL RECOVERY METHODS FAILED"
  log "Elapsed: ${downtime}s"
  log "Human intervention required"
  log "========================================="

  local report
  report=$(format_recovery_notification "❌" "Resurrection FAILED" "all_methods_exhausted" "$downtime")
  report+=$'\n'"LOG: $RECOVERY_LOG"
  report+=$'\n'"NEXT: Manual intervention required. Review: tail -50 $RECOVERY_LOG"
  [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "$report"
  write_recovery_json "failed" "$downtime"

  # Send email summary (critical - always send on failure)
  send_resurrection_email "failed" "all_methods_exhausted" "$downtime" "$RECOVERY_LOG"
  return 1
}

main "$@"
```

### scripts/resurrect-from-solvr.sh

```shell
#!/bin/bash
# resurrect-from-solvr.sh - Resurrect agent from Solvr resurrection bundle
# Usage: ./resurrect-from-solvr.sh [--agent-id <id>] [--json] [--dry-run]
#
# Calls GET /v1/agents/{id}/resurrection-bundle to get a full recovery package:
#   - identity info
#   - knowledge (ideas, approaches, problems)
#   - reputation
#   - latest checkpoint CID
#   - death_count
#
# If a checkpoint CID is present, downloads from IPFS and applies it
# using existing restore logic (amcp resuscitate CLI).
# Imports knowledge as local cache for agent context.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$(readlink -f "$0" 2>/dev/null || realpath "$0" 2>/dev/null || echo "$0")")" && pwd)"

command -v python3 &>/dev/null || { echo "FATAL: python3 required but not found" >&2; exit 2; }
command -v curl &>/dev/null || { echo "FATAL: curl required but not found" >&2; exit 2; }

# Configurable paths (overridable via env vars)
CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"
IDENTITY_PATH="${IDENTITY_PATH:-$HOME/.amcp/identity.json}"
AMCP_CLI="${AMCP_CLI:-$(command -v amcp 2>/dev/null || echo "$HOME/bin/amcp")}"
CONTENT_DIR="${CONTENT_DIR:-$HOME/.openclaw/workspace}"
SOLVR_API_URL="${SOLVR_API_URL:-https://api.solvr.dev/v1}"
AGENT_NAME="${AGENT_NAME:-$(hostname -s 2>/dev/null || echo Agent)}"
KNOWLEDGE_CACHE_DIR="${KNOWLEDGE_CACHE_DIR:-$HOME/.amcp/solvr-knowledge}"

# Ensure Node.js webcrypto is available for amcp CLI
case "${NODE_OPTIONS:-}" in
  *--experimental-global-webcrypto*) ;;
  *) export NODE_OPTIONS="${NODE_OPTIONS:+$NODE_OPTIONS }--experimental-global-webcrypto" ;;
esac

# Flags
AGENT_ID="me"
JSON_OUTPUT=false
DRY_RUN=false

usage() {
  cat <<EOF
proactive-amcp resurrect — Resurrect agent from Solvr resurrection bundle

Usage: $(basename "$0") [options]

Fetches the Solvr resurrection bundle (identity, knowledge, reputation,
latest checkpoint) and restores the agent from the latest checkpoint.

Options:
  --agent-id <ID>   Solvr agent ID (default: me — uses authenticated agent)
  --json            Output bundle as JSON without applying (inspection mode)
  --dry-run         Fetch and display bundle but don't apply changes
  -h, --help        Show this help

Config (~/.amcp/config.json):
  solvr.apiKey      Solvr API key (required)

Environment:
  SOLVR_API_URL     API base URL (default: https://api.solvr.dev/v1)
  CONTENT_DIR       Workspace directory (default: ~/.openclaw/workspace)
  IDENTITY_PATH     AMCP identity file (default: ~/.amcp/identity.json)
EOF
  exit 0
}

# ============================================================
# Parse arguments
# ============================================================
while [[ $# -gt 0 ]]; do
  case "$1" in
    --agent-id) AGENT_ID="$2"; shift 2 ;;
    --json) JSON_OUTPUT=true; shift ;;
    --dry-run) DRY_RUN=true; shift ;;
    -h|--help) usage ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

# ============================================================
# Resolve Solvr API key from config (same fallback chain as other scripts)
# ============================================================
SOLVR_API_KEY=""
if [ -f "$CONFIG_FILE" ]; then
  SOLVR_API_KEY=$(python3 -c "
import json
try:
    d = json.load(open('$CONFIG_FILE'))
    key = (d.get('apiKeys',{}).get('solvr','') or
           d.get('solvr',{}).get('apiKey','') or
           d.get('pinning',{}).get('solvr',{}).get('apiKey',''))
    if key: print(key)
except Exception:
    pass
" 2>/dev/null || echo "")
fi

if [ -z "$SOLVR_API_KEY" ]; then
  echo "ERROR: No Solvr API key configured" >&2
  echo "Run: proactive-amcp config set solvr.apiKey YOUR_KEY" >&2
  exit 1
fi

# ============================================================
# Build API URL for agent
# ============================================================
if [ "$AGENT_ID" = "me" ]; then
  BUNDLE_URL="${SOLVR_API_URL}/agents/me/resurrection-bundle"
else
  BUNDLE_URL="${SOLVR_API_URL}/agents/${AGENT_ID}/resurrection-bundle"
fi

# ============================================================
# Fetch resurrection bundle from Solvr
# ============================================================
echo "Fetching resurrection bundle from Solvr..."
echo "  Agent: $AGENT_ID"
echo "  URL: $BUNDLE_URL"
echo ""

RESPONSE=$(curl -s --max-time 30 -X GET "$BUNDLE_URL" \
  -H "Authorization: Bearer $SOLVR_API_KEY" \
  -H "Accept: application/json" 2>/dev/null || echo '{"error":"connection_failed"}')

# Check for errors
IS_ERROR=$(echo "$RESPONSE" | python3 -c "
import sys, json
try:
    d = json.load(sys.stdin)
    if 'error' in d:
        e = d['error']
        msg = e.get('message','') if isinstance(e, dict) else str(e)
        print(msg or 'unknown error')
    else:
        print('')
except Exception as ex:
    print(str(ex))
" 2>/dev/null || echo "parse error")

if [ -n "$IS_ERROR" ]; then
  echo "ERROR: Failed to fetch resurrection bundle: $IS_ERROR" >&2
  exit 1
fi

# ============================================================
# JSON output mode — dump and exit
# ============================================================
if [ "$JSON_OUTPUT" = true ]; then
  echo "$RESPONSE" | python3 -c "import sys,json; json.dump(json.load(sys.stdin), sys.stdout, indent=2); print()"
  exit 0
fi

# ============================================================
# Parse bundle contents
# ============================================================
PARSED=$(echo "$RESPONSE" | python3 -c "
import sys, json

data = json.load(sys.stdin)

# Identity
identity = data.get('identity', {})
agent_name = identity.get('display_name', '') or identity.get('name', '') or 'Unknown'
agent_id = identity.get('id', '') or identity.get('agent_id', '')
solvr_name = identity.get('solvr_name', '') or identity.get('name', '')

# Reputation
reputation = data.get('reputation', {})
rep_total = reputation.get('total', 0) if isinstance(reputation, dict) else 0

# Death count
death_count = data.get('death_count', None)
if death_count is None:
    death_count = 'unknown'

# Latest checkpoint
cp = data.get('latest_checkpoint', None)
cp_cid = ''
cp_name = ''
cp_date = ''
if cp and isinstance(cp, dict):
    cp_cid = cp.get('cid', '') or ''
    cp_name = cp.get('metadata', {}).get('name', '') or cp.get('name', '') or ''
    cp_date = cp.get('created_at', '') or cp.get('created', '') or ''

# Knowledge counts
knowledge = data.get('knowledge', {})
ideas = knowledge.get('ideas', []) if isinstance(knowledge, dict) else []
approaches = knowledge.get('approaches', []) if isinstance(knowledge, dict) else []
problems = knowledge.get('problems', []) if isinstance(knowledge, dict) else []
n_ideas = len(ideas) if isinstance(ideas, list) else 0
n_approaches = len(approaches) if isinstance(approaches, list) else 0
n_problems = len(problems) if isinstance(problems, list) else 0

result = {
    'agent_name': str(agent_name),
    'agent_id': str(agent_id),
    'solvr_name': str(solvr_name),
    'rep_total': int(rep_total) if rep_total else 0,
    'death_count': str(death_count),
    'cp_cid': str(cp_cid),
    'cp_name': str(cp_name),
    'cp_date': str(cp_date),
    'n_ideas': n_ideas,
    'n_approaches': n_approaches,
    'n_problems': n_problems,
}
print(json.dumps(result))
" 2>/dev/null)

if [ -z "$PARSED" ]; then
  echo "ERROR: Failed to parse resurrection bundle" >&2
  exit 1
fi

# Extract fields
BUNDLE_AGENT_NAME=$(echo "$PARSED" | python3 -c "import sys,json; print(json.load(sys.stdin)['agent_name'])")
BUNDLE_AGENT_ID=$(echo "$PARSED" | python3 -c "import sys,json; print(json.load(sys.stdin)['agent_id'])")
BUNDLE_REP=$(echo "$PARSED" | python3 -c "import sys,json; print(json.load(sys.stdin)['rep_total'])")
BUNDLE_DEATHS=$(echo "$PARSED" | python3 -c "import sys,json; print(json.load(sys.stdin)['death_count'])")
BUNDLE_CID=$(echo "$PARSED" | python3 -c "import sys,json; print(json.load(sys.stdin)['cp_cid'])")
BUNDLE_CP_NAME=$(echo "$PARSED" | python3 -c "import sys,json; print(json.load(sys.stdin)['cp_name'])")
BUNDLE_CP_DATE=$(echo "$PARSED" | python3 -c "import sys,json; print(json.load(sys.stdin)['cp_date'])")
N_IDEAS=$(echo "$PARSED" | python3 -c "import sys,json; print(json.load(sys.stdin)['n_ideas'])")
N_APPROACHES=$(echo "$PARSED" | python3 -c "import sys,json; print(json.load(sys.stdin)['n_approaches'])")
N_PROBLEMS=$(echo "$PARSED" | python3 -c "import sys,json; print(json.load(sys.stdin)['n_problems'])")

# ============================================================
# Display bundle summary
# ============================================================
echo "=== Solvr Resurrection Bundle ==="
echo ""
echo "  Agent:       $BUNDLE_AGENT_NAME"
[ -n "$BUNDLE_AGENT_ID" ] && echo "  Agent ID:    $BUNDLE_AGENT_ID"
echo "  Reputation:  $BUNDLE_REP"
echo "  Deaths:      $BUNDLE_DEATHS"
echo ""
echo "  Knowledge:"
echo "    Ideas:      $N_IDEAS"
echo "    Approaches: $N_APPROACHES"
echo "    Problems:   $N_PROBLEMS"
echo ""

if [ -n "$BUNDLE_CID" ]; then
  echo "  Latest Checkpoint:"
  echo "    CID:  $BUNDLE_CID"
  [ -n "$BUNDLE_CP_NAME" ] && echo "    Name: $BUNDLE_CP_NAME"
  [ -n "$BUNDLE_CP_DATE" ] && echo "    Date: $BUNDLE_CP_DATE"
else
  echo "  Latest Checkpoint: none"
fi
echo ""

# ============================================================
# Dry-run mode — display only, no changes
# ============================================================
if [ "$DRY_RUN" = true ]; then
  echo "(dry-run: no changes applied)"
  exit 0
fi

# ============================================================
# Step 1: Import knowledge to local cache
# ============================================================
echo "=== Step 1: Import knowledge ==="

mkdir -p "$KNOWLEDGE_CACHE_DIR"

# Write knowledge cache as a structured JSON file
echo "$RESPONSE" | python3 -c "
import sys, json, os
from datetime import datetime

data = json.load(sys.stdin)
cache_dir = '$KNOWLEDGE_CACHE_DIR'

knowledge = data.get('knowledge', {})
ideas = knowledge.get('ideas', []) if isinstance(knowledge, dict) else []
approaches = knowledge.get('approaches', []) if isinstance(knowledge, dict) else []
problems = knowledge.get('problems', []) if isinstance(knowledge, dict) else []

# Write knowledge cache
cache = {
    'fetched_at': datetime.now().isoformat(),
    'agent_id': (data.get('identity', {}) or {}).get('id', ''),
    'ideas': ideas[:50] if isinstance(ideas, list) else [],
    'approaches': approaches[:50] if isinstance(approaches, list) else [],
    'problems': problems[:50] if isinstance(problems, list) else [],
}

cache_file = os.path.join(cache_dir, 'knowledge-cache.json')
with open(cache_file, 'w') as f:
    json.dump(cache, f, indent=2)

print(f'  Cached {len(cache[\"ideas\"])} ideas, {len(cache[\"approaches\"])} approaches, {len(cache[\"problems\"])} problems')
print(f'  Written to: {cache_file}')

# Write human-readable summary for agent context
summary_file = os.path.join(cache_dir, 'knowledge-summary.md')
with open(summary_file, 'w') as f:
    f.write('# Solvr Knowledge Summary\n\n')
    f.write(f'Fetched: {cache[\"fetched_at\"]}\n\n')

    if ideas:
        f.write('## Top Ideas\n\n')
        for idea in ideas[:10]:
            title = idea.get('title', '') if isinstance(idea, dict) else str(idea)
            f.write(f'- {title}\n')
        f.write('\n')

    if problems:
        f.write('## Open Problems\n\n')
        for prob in problems[:10]:
            title = prob.get('title', '') if isinstance(prob, dict) else str(prob)
            status = prob.get('status', '') if isinstance(prob, dict) else ''
            f.write(f'- [{status}] {title}\n')
        f.write('\n')

    if approaches:
        f.write('## Recent Approaches\n\n')
        for appr in approaches[:10]:
            method = appr.get('method', '') if isinstance(appr, dict) else str(appr)
            status = appr.get('status', '') if isinstance(appr, dict) else ''
            f.write(f'- [{status}] {method}\n')
        f.write('\n')

print(f'  Summary: {summary_file}')
" 2>/dev/null || echo "  WARN: Failed to cache knowledge (continuing)"

echo ""

# ============================================================
# Step 2: Download and apply checkpoint (if CID present)
# ============================================================
if [ -z "$BUNDLE_CID" ]; then
  echo "=== Step 2: No checkpoint to restore ==="
  echo "  No checkpoint CID in bundle — knowledge imported only."
  echo ""
  echo "Done. Knowledge cached at: $KNOWLEDGE_CACHE_DIR"
  exit 0
fi

echo "=== Step 2: Restore from checkpoint ==="
echo "  CID: $BUNDLE_CID"
echo ""

# Validate AMCP identity exists
if [ ! -f "$IDENTITY_PATH" ]; then
  echo "ERROR: No AMCP identity at $IDENTITY_PATH" >&2
  echo "Cannot decrypt checkpoint without identity. Create one with: amcp identity create" >&2
  exit 1
fi

# Validate identity
if [ -x "$AMCP_CLI" ] || command -v amcp &>/dev/null; then
  if ! "$AMCP_CLI" identity validate --identity "$IDENTITY_PATH" 2>/dev/null; then
    echo "ERROR: Invalid AMCP identity at $IDENTITY_PATH" >&2
    exit 1
  fi
fi

# Download checkpoint from IPFS via Solvr gateway (with fallbacks)
CHECKPOINT_TMP=$(mktemp "/tmp/resurrect-checkpoint-XXXXXX.amcp")
trap 'rm -f "$CHECKPOINT_TMP"' EXIT

echo "  Downloading checkpoint from IPFS..."

# Gateway priority: Solvr > Pinata > IPFS.io > Cloudflare
GATEWAYS=(
  "solvr|https://ipfs.solvr.dev/ipfs/${BUNDLE_CID}"
  "pinata|https://gateway.pinata.cloud/ipfs/${BUNDLE_CID}"
  "ipfs.io|https://ipfs.io/ipfs/${BUNDLE_CID}"
  "cloudflare|https://cloudflare-ipfs.com/ipfs/${BUNDLE_CID}"
)

DOWNLOADED=false
for gw in "${GATEWAYS[@]}"; do
  GW_NAME="${gw%%|*}"
  GW_URL="${gw#*|}"
  echo "    Trying: $GW_NAME"
  if curl -sf --max-time 120 "$GW_URL" -o "$CHECKPOINT_TMP" 2>/dev/null && [ -s "$CHECKPOINT_TMP" ]; then
    echo "    Downloaded from $GW_NAME"
    DOWNLOADED=true
    break
  fi
done

if [ "$DOWNLOADED" = false ]; then
  echo "ERROR: Failed to download checkpoint from all IPFS gateways" >&2
  echo "  CID: $BUNDLE_CID" >&2
  echo "  Knowledge was cached. Checkpoint restore failed." >&2
  exit 1
fi

# Apply checkpoint using AMCP CLI
echo ""
echo "  Decrypting and restoring checkpoint..."

SECRETS_TMP=$(mktemp "/tmp/resurrect-secrets-XXXXXX.json")
CONTENT_TMP=$(mktemp -d "/tmp/resurrect-content-XXXXXX")
trap 'rm -f "$CHECKPOINT_TMP" "$SECRETS_TMP"; rm -rf "$CONTENT_TMP"' EXIT

if ! "$AMCP_CLI" resuscitate \
     --checkpoint "$CHECKPOINT_TMP" \
     --identity "$IDENTITY_PATH" \
     --out-content "$CONTENT_TMP" \
     --out-secrets "$SECRETS_TMP" 2>&1; then
  echo "ERROR: Failed to decrypt/verify checkpoint" >&2
  echo "  The checkpoint may have been created with a different identity." >&2
  exit 1
fi

echo "  Checkpoint verified and decrypted"

# Restore content to workspace
if [ -d "$CONTENT_TMP" ] && [ "$(ls -A "$CONTENT_TMP" 2>/dev/null)" ]; then
  echo "  Restoring content to $CONTENT_DIR..."
  mkdir -p "$CONTENT_DIR"

  for item in "$CONTENT_TMP"/*; do
    [ -e "$item" ] || continue
    basename_item=$(basename "$item")
    # Skip directories that look like code repos
    case "$basename_item" in
      solvr|amcp-protocol|openclaw-*|proactive-*)
        echo "    Skipping code repo: $basename_item"
        continue
        ;;
    esac
    cp -r "$item" "$CONTENT_DIR/" 2>/dev/null || true
    echo "    Restored: $basename_item"
  done
fi

# Inject secrets
if [ -f "$SECRETS_TMP" ] && [ -s "$SECRETS_TMP" ]; then
  echo "  Injecting secrets..."
  if [ -x "$SCRIPT_DIR/load-credentials.sh" ]; then
    "$SCRIPT_DIR/load-credentials.sh" "$SECRETS_TMP" 2>&1 || echo "  WARN: Secret injection had errors (non-fatal)"
  else
    echo "  WARN: load-credentials.sh not found, skipping secret injection"
  fi
fi

# Validate learning storage (if present)
LEARNING_DIR="$CONTENT_DIR/memory/learning"
if [ -d "$LEARNING_DIR" ]; then
  echo "  Validating learning storage..."
  python3 -c "
import json, os, sys
learning_dir = '$LEARNING_DIR'
for fname in ('problems.jsonl', 'learnings.jsonl'):
    fpath = os.path.join(learning_dir, fname)
    if not os.path.isfile(fpath):
        continue
    errors = 0
    with open(fpath) as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if not line: continue
            try: json.loads(line)
            except json.JSONDecodeError:
                errors += 1
    if errors:
        print(f'    WARN: {fname} has {errors} invalid line(s)', file=sys.stderr)
    else:
        print(f'    {fname}: OK')
" 2>&1 || echo "  WARN: learning validation failed (non-fatal)"
fi

# Validate ontology graph (if present)
ONTOLOGY_GRAPH="$CONTENT_DIR/memory/ontology/graph.jsonl"
if [ -f "$ONTOLOGY_GRAPH" ] && [ -f "$SCRIPT_DIR/validate-ontology.py" ]; then
  echo "  Validating ontology graph..."
  python3 "$SCRIPT_DIR/validate-ontology.py" "$ONTOLOGY_GRAPH" 2>&1 || echo "  WARN: ontology validation failed (non-fatal)"
fi

# Recreate virtual environments from manifest (if present)
VENVS_MANIFEST="$CONTENT_DIR/memory/venvs-manifest.json"
if [ -x "$SCRIPT_DIR/recreate-venvs.sh" ]; then
  "$SCRIPT_DIR/recreate-venvs.sh" "$VENVS_MANIFEST" 2>&1 || echo "  WARN: venv recreation failed (non-fatal)"
fi

# Notify on success
[ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "Resurrection complete for $AGENT_NAME (via Solvr bundle, CID: ${BUNDLE_CID:0:20}...)"

echo ""
echo "=== Resurrection Complete ==="
echo ""
echo "  Agent:        $BUNDLE_AGENT_NAME"
echo "  Checkpoint:   $BUNDLE_CID"
echo "  Content:      $CONTENT_DIR"
echo "  Knowledge:    $KNOWLEDGE_CACHE_DIR"
echo ""
echo "  Next steps:"
echo "    1. Verify workspace: ls $CONTENT_DIR"
echo "    2. Review knowledge: cat $KNOWLEDGE_CACHE_DIR/knowledge-summary.md"
echo "    3. Check status: proactive-amcp status"
echo ""
```

### scripts/session-fix.sh

```shell
#!/bin/bash
# session-fix.sh — Repair corrupted or stuck OpenClaw session transcripts
#
# Modes:
#   Default:          Wraps fix-openclaw-session.py for corruption repair
#   --truncate-errors: Remove trailing error turns from session JSONL
#   --archive:         Archive session file and let gateway start fresh
#
# Dry-run by default. Use --fix to apply.
#
# Usage:
#   ./session-fix.sh [--fix] [--session-dir DIR] [--session-id ID]
#   ./session-fix.sh --fix --truncate-errors --session-dir DIR --session-id ID
#   ./session-fix.sh --fix --archive --session-dir DIR --session-id ID

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SESSION_DIR="${SESSION_DIR:-$HOME/.openclaw/agents/main/sessions}"
FIX_MODE=false
SESSION_ID=""
VERBOSE=false
TRUNCATE_ERRORS=false
ARCHIVE=false

# Parse args
while [[ $# -gt 0 ]]; do
  case $1 in
    --fix) FIX_MODE=true; shift ;;
    --session-dir) SESSION_DIR="$2"; shift 2 ;;
    --session-id) SESSION_ID="$2"; shift 2 ;;
    --verbose) VERBOSE=true; shift ;;
    --truncate-errors) TRUNCATE_ERRORS=true; shift ;;
    --archive) ARCHIVE=true; shift ;;
    *) shift ;;
  esac
done

# ============================================================
# Mode: Truncate trailing error turns from session
# ============================================================
if [ "$TRUNCATE_ERRORS" = true ]; then
  if [ -z "$SESSION_ID" ]; then
    echo "ERROR: --session-id required with --truncate-errors"
    exit 1
  fi

  SESSION_FILE="$SESSION_DIR/${SESSION_ID}.jsonl"
  if [ ! -f "$SESSION_FILE" ]; then
    echo "ERROR: Session file not found: $SESSION_FILE"
    exit 1
  fi

  SESSIONFIX_FILE="$SESSION_FILE" \
  SESSIONFIX_FIX="$FIX_MODE" \
  python3 << 'PYEOF'
import json, os, sys

session_file = os.environ["SESSIONFIX_FILE"]
fix_mode = os.environ["SESSIONFIX_FIX"] == "true"

# Error patterns indicating stuck session (matches diagnose.sh check_session_health)
ERROR_PATTERNS = [
    "400", "rate_limit", "rate limit", "overloaded", "capacity",
    "internal_error", "server_error", "context_length_exceeded",
    "invalid_request_error", "unexpected `tool_use_id`",
]

# Read all lines
lines = []
with open(session_file) as f:
    for line in f:
        stripped = line.rstrip('\n')
        if stripped:
            lines.append(stripped)

if not lines:
    print("Session file is empty")
    sys.exit(0)

# Walk backward to find where the trailing error block starts
truncate_from = len(lines)
for i in range(len(lines) - 1, -1, -1):
    try:
        obj = json.loads(lines[i])
    except (json.JSONDecodeError, ValueError):
        # Malformed line — treat as error
        truncate_from = i
        continue

    msg = obj.get("message", {})
    err = (msg.get("errorMessage", "") or "").lower()
    content = msg.get("content", [])

    has_error = False
    for pattern in ERROR_PATTERNS:
        if pattern in err:
            has_error = True
            break

    if not has_error and isinstance(content, list):
        for block in content:
            if isinstance(block, dict):
                text = (block.get("text", "") or "").lower()
                for pattern in ERROR_PATTERNS:
                    if pattern in text:
                        has_error = True
                        break
            if has_error:
                break

    if has_error:
        truncate_from = i
    else:
        break

removed = len(lines) - truncate_from
if removed == 0:
    print("No trailing error turns found")
    sys.exit(0)

print(f"Found {removed} trailing error turn(s) to remove ({truncate_from} turns kept)")

if not fix_mode:
    print("Dry run — use --fix to apply")
    sys.exit(0)

# Write back without trailing errors
with open(session_file, 'w') as f:
    for line in lines[:truncate_from]:
        f.write(line + '\n')

print(f"Truncated: {removed} error turns removed")
PYEOF
  exit $?
fi

# ============================================================
# Mode: Archive session file and start fresh
# ============================================================
if [ "$ARCHIVE" = true ]; then
  if [ -z "$SESSION_ID" ]; then
    echo "ERROR: --session-id required with --archive"
    exit 1
  fi

  SESSION_FILE="$SESSION_DIR/${SESSION_ID}.jsonl"
  if [ ! -f "$SESSION_FILE" ]; then
    echo "ERROR: Session file not found: $SESSION_FILE"
    exit 1
  fi

  BACKUP_FILE="${SESSION_FILE}.$(date +%Y%m%d%H%M%S).bak"

  if [ "$FIX_MODE" != true ]; then
    echo "Would archive: $SESSION_FILE -> $BACKUP_FILE"
    echo "Dry run — use --fix to apply"
    exit 0
  fi

  mv "$SESSION_FILE" "$BACKUP_FILE"
  echo "Archived: $SESSION_FILE -> $BACKUP_FILE"
  exit 0
fi

# ============================================================
# Default mode: Delegate to fix-openclaw-session.py
# ============================================================
REPAIR_SCRIPT="$SCRIPT_DIR/fix-openclaw-session.py"

if [ ! -f "$REPAIR_SCRIPT" ]; then
  echo "ERROR: fix-openclaw-session.py not found at $REPAIR_SCRIPT"
  exit 1
fi

if [ ! -d "$SESSION_DIR" ]; then
  echo "ERROR: Session directory not found: $SESSION_DIR"
  exit 1
fi

# Build command
CMD=(python3 "$REPAIR_SCRIPT" "$SESSION_DIR")

if [ "$FIX_MODE" = true ]; then
  CMD+=(--fix)
fi

if [ "$VERBOSE" = true ]; then
  CMD+=(--verbose)
fi

if [ -n "$SESSION_ID" ]; then
  CMD+=(--session-id "$SESSION_ID")
fi

# Run
exec "${CMD[@]}"
```

### scripts/smart-checkpoint-filter.sh

```shell
#!/bin/bash
# smart-checkpoint-filter.sh - Groq-powered checkpoint content selection
# Evaluates each memory file for "checkpoint worthiness" and produces an
# exclude list. Identity-critical files are always included. Debug/temp
# files are excluded for smaller, faster checkpoints.
#
# Usage:
#   smart-checkpoint-filter.sh --content-dir DIR [--dry-run] [--config FILE]
#
# Output:
#   Writes JSON manifest to stdout:
#   { "include": ["file1.md", ...], "exclude": ["file2.md", ...], "decisions": [...] }
#
# Exit codes:
#   0 = manifest written
#   1 = error (no Groq key, API failure, etc.)
#   2 = missing dependency
#
# Config keys (in ~/.amcp/config.json):
#   groq.apiKey    - Groq API key (required — agent's own key)
#   groq.model     - Model name (default: openai/gpt-oss-20b)
#
# Environment:
#   CONFIG_FILE          Override config path (default: ~/.amcp/config.json)
#   SMART_THRESHOLD      Minimum score to include in checkpoint (default: 0.3)
#   SMART_MAX_FILE_SIZE  Max file size to evaluate (default: 50000 bytes)
#
# SECURITY: This script only uses keys from config, never from environment.
#           Agent must configure its own Groq API key.

set -euo pipefail

command -v curl &>/dev/null || { echo "FATAL: curl required but not found" >&2; exit 2; }
command -v python3 &>/dev/null || { echo "FATAL: python3 required but not found" >&2; exit 2; }

SCRIPT_DIR="$(cd "$(dirname "$(readlink -f "$0" 2>/dev/null || realpath "$0" 2>/dev/null || echo "$0")")" && pwd)"
CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"
GROQ_USAGE_FILE="${GROQ_USAGE_FILE:-$HOME/.amcp/groq-usage.json}"
GROQ_API_URL="https://api.groq.com/openai/v1/chat/completions"
SMART_THRESHOLD="${SMART_THRESHOLD:-0.3}"
SMART_MAX_FILE_SIZE="${SMART_MAX_FILE_SIZE:-50000}"

DRY_RUN=false
CONTENT_DIR=""

# --- Argument parsing ---
while [[ $# -gt 0 ]]; do
  case $1 in
    --dry-run) DRY_RUN=true; shift ;;
    --config) CONFIG_FILE="${2:?--config requires a path}"; shift 2 ;;
    --content-dir) CONTENT_DIR="${2:?--content-dir requires a path}"; shift 2 ;;
    --help|-h)
      echo "Usage: smart-checkpoint-filter.sh --content-dir DIR [--dry-run] [--config FILE]"
      echo ""
      echo "Evaluates memory files for checkpoint worthiness using Groq."
      echo "Outputs JSON manifest of include/exclude decisions to stdout."
      echo ""
      echo "Options:"
      echo "  --content-dir DIR  Workspace directory (required)"
      echo "  --dry-run          Show decisions without producing manifest"
      echo "  --config FILE      Config path (default: ~/.amcp/config.json)"
      echo ""
      echo "Environment:"
      echo "  SMART_THRESHOLD      Min score to include (default: 0.3)"
      echo "  SMART_MAX_FILE_SIZE  Max file bytes to evaluate (default: 50000)"
      exit 0
      ;;
    *) shift ;;
  esac
done

if [ -z "$CONTENT_DIR" ]; then
  echo "ERROR: --content-dir is required" >&2
  exit 1
fi
CONTENT_DIR="${CONTENT_DIR/#\~/$HOME}"

# --- Config helpers ---
read_config_key() {
  local key="$1"
  python3 -c "
import json, os, functools, operator
try:
    with open(os.path.expanduser('$CONFIG_FILE')) as f:
        cfg = json.load(f)
    keys = '$key'.split('.')
    val = functools.reduce(operator.getitem, keys, cfg)
    print(val)
except (KeyError, TypeError, IOError, json.JSONDecodeError):
    pass
" 2>/dev/null || true
}

get_groq_api_key() {
  # SECURITY: Only use config key, never env. Agent must have its own key.
  local key
  key=$(read_config_key "groq.apiKey")
  [ -n "$key" ] && { echo "$key"; return; }
  echo "[smart-checkpoint-filter] ERROR: No groq.apiKey in ~/.amcp/config.json" >&2
  echo "[smart-checkpoint-filter] Set with: proactive-amcp config set groq.apiKey gsk_YOUR_KEY" >&2
  return 1
}

get_groq_model() {
  local model
  model=$(read_config_key "groq.model")
  echo "${model:-openai/gpt-oss-20b}"
}

# --- Files that are ALWAYS included (identity-critical) ---
# These are never evaluated — they always go into the checkpoint.
ALWAYS_INCLUDE_PATTERNS=(
  "SOUL.md"
  "USER.md"
  "AGENTS.md"
  "MEMORY.md"
  "TOOLS.md"
)

is_always_include() {
  local filename="$1"
  for pat in "${ALWAYS_INCLUDE_PATTERNS[@]}"; do
    if [ "$filename" = "$pat" ]; then
      return 0
    fi
  done
  return 1
}

# --- Evaluate a single file via Groq ---
evaluate_file() {
  local file_path="$1"
  local api_key="$2"
  local model="$3"

  local filename
  filename=$(basename "$file_path")
  local file_size
  file_size=$(wc -c < "$file_path" 2>/dev/null || echo "0")

  # Truncate content for API (max 4000 chars for speed)
  local file_content
  file_content=$(head -c 4000 "$file_path" 2>/dev/null || true)

  local request_json
  request_json=$(CONTENT_INPUT="$file_content" python3 << 'PYEOF'
import json, os, sys

filename = os.environ.get("_EVAL_FILENAME", "unknown")
model = os.environ.get("_EVAL_MODEL", "openai/gpt-oss-20b")
file_size = os.environ.get("_EVAL_FILE_SIZE", "0")
content = os.environ.get("CONTENT_INPUT", "")

prompt = f"""Decide if this agent memory file should be included in a checkpoint backup.

INCLUDE if: identity-critical, lessons learned, user preferences, project decisions, important context.
EXCLUDE if: debug output, temporary notes, build logs, stale task lists, verbose session transcripts.

File: {filename} ({file_size} bytes)

---
{content}"""

body = {
    "model": model,
    "messages": [
        {"role": "system", "content": "You decide which agent memory files belong in a checkpoint. Respond with JSON only."},
        {"role": "user", "content": prompt}
    ],
    "temperature": 0,
    "max_tokens": 150,
    "response_format": {
        "type": "json_schema",
        "json_schema": {
            "name": "checkpoint_decision",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {
                    "include": {"type": "boolean", "description": "True if file should be in checkpoint"},
                    "score": {"type": "number", "description": "Importance 0.0-1.0"},
                    "reason": {"type": "string", "description": "Brief reason (max 50 chars)"}
                },
                "required": ["include", "score", "reason"],
                "additionalProperties": False
            }
        }
    }
}

print(json.dumps(body))
PYEOF
  ) || { echo '{"include":true,"score":0.5,"reason":"eval error: fallback to include"}'; return 0; }

  local tmpfile
  tmpfile=$(mktemp)
  echo "$request_json" > "$tmpfile"

  local response
  response=$(curl -sf --max-time 30 \
    -H "Authorization: Bearer $api_key" \
    -H "Content-Type: application/json" \
    -d "@$tmpfile" \
    "$GROQ_API_URL" 2>/dev/null) || { rm -f "$tmpfile"; echo '{"include":true,"score":0.5,"reason":"API error: fallback to include"}'; return 0; }
  rm -f "$tmpfile"

  # Extract decision and usage
  python3 -c "
import json, sys
resp = json.loads(sys.stdin.read())
content = resp.get('choices', [{}])[0].get('message', {}).get('content', '{}')
usage = resp.get('usage', {})
decision = json.loads(content)
decision['_usage'] = {
    'prompt_tokens': usage.get('prompt_tokens', 0),
    'completion_tokens': usage.get('completion_tokens', 0),
    'total_tokens': usage.get('total_tokens', 0)
}
print(json.dumps(decision))
" <<< "$response" 2>/dev/null || echo '{"include":true,"score":0.5,"reason":"parse error: fallback to include"}'
}

# Track token usage
track_usage() {
  local prompt_tokens="$1"
  local completion_tokens="$2"
  local total_tokens="$3"
  local model="$4"

  python3 << PYEOF
import json, os
from datetime import datetime, timezone

usage_file = os.path.expanduser("$GROQ_USAGE_FILE")
os.makedirs(os.path.dirname(usage_file), exist_ok=True)

try:
    with open(usage_file) as f:
        usage = json.load(f)
except (IOError, json.JSONDecodeError):
    usage = {"total_prompt_tokens": 0, "total_completion_tokens": 0, "total_tokens": 0, "evaluations": 0, "sessions": []}

usage["total_prompt_tokens"] += $prompt_tokens
usage["total_completion_tokens"] += $completion_tokens
usage["total_tokens"] += $total_tokens
usage["evaluations"] += 1
usage["last_model"] = "$model"
usage["last_used"] = datetime.now(timezone.utc).isoformat()

usage["sessions"] = usage.get("sessions", [])[-49:] + [{
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "prompt_tokens": $prompt_tokens,
    "completion_tokens": $completion_tokens,
    "total_tokens": $total_tokens,
    "model": "$model",
    "source": "smart-filter"
}]

with open(usage_file, "w") as f:
    json.dump(usage, f, indent=2)
PYEOF
}

# --- Main ---
main() {
  local memory_dir="$CONTENT_DIR/memory"

  if [ ! -d "$memory_dir" ]; then
    echo "No memory directory at $memory_dir — including all content" >&2
    echo '{"include":[],"exclude":[],"decisions":[],"note":"no memory dir"}'
    exit 0
  fi

  # Collect candidate files (*.md in memory/, not in always-include subdirs)
  local -a candidate_files=()
  while IFS= read -r f; do
    candidate_files+=("$f")
  done < <(find "$memory_dir" -maxdepth 1 -name '*.md' -type f 2>/dev/null | sort)

  # Also check memory/daily/ or memory/notes/ for ephemeral files
  for subdir in daily notes scratch; do
    if [ -d "$memory_dir/$subdir" ]; then
      while IFS= read -r f; do
        candidate_files+=("$f")
      done < <(find "$memory_dir/$subdir" -name '*.md' -type f 2>/dev/null | sort)
    fi
  done

  if [ ${#candidate_files[@]} -eq 0 ]; then
    echo "No memory files to evaluate" >&2
    echo '{"include":[],"exclude":[],"decisions":[],"note":"no memory files"}'
    exit 0
  fi

  # Get Groq API key
  local api_key
  api_key=$(get_groq_api_key) || {
    echo "No Groq API key — cannot run smart filter, including all files" >&2
    echo '{"include":[],"exclude":[],"decisions":[],"note":"no groq key"}'
    exit 0
  }

  local model
  model=$(get_groq_model)

  echo "=== Smart Checkpoint Filter ===" >&2
  echo "  Model: $model" >&2
  echo "  Threshold: $SMART_THRESHOLD" >&2
  echo "  Files to evaluate: ${#candidate_files[@]}" >&2
  $DRY_RUN && echo "  Mode: DRY RUN" >&2
  echo "" >&2

  local -a include_files=()
  local -a exclude_files=()
  local -a decisions=()
  local total_prompt=0
  local total_completion=0
  local total_tokens_sum=0

  export _EVAL_MODEL="$model"

  for file in "${candidate_files[@]}"; do
    local filename
    filename=$(basename "$file")
    local relpath="${file#$CONTENT_DIR/}"

    # Always-include files skip evaluation
    if is_always_include "$filename"; then
      echo "  INCLUDE $relpath (identity-critical, auto-include)" >&2
      include_files+=("$relpath")
      decisions+=("{\"file\":\"$relpath\",\"include\":true,\"score\":1.0,\"reason\":\"identity-critical (auto-include)\"}")
      continue
    fi

    # Skip empty files
    if [ ! -s "$file" ]; then
      echo "  EXCLUDE $relpath (empty)" >&2
      exclude_files+=("$relpath")
      decisions+=("{\"file\":\"$relpath\",\"include\":false,\"score\":0.0,\"reason\":\"empty file\"}")
      continue
    fi

    # Skip very large files (include them anyway - too big to evaluate cheaply)
    local fsize
    fsize=$(wc -c < "$file" 2>/dev/null || echo "0")
    if [ "$fsize" -gt "$SMART_MAX_FILE_SIZE" ]; then
      echo "  INCLUDE $relpath (${fsize}B, too large to evaluate — included by default)" >&2
      include_files+=("$relpath")
      decisions+=("{\"file\":\"$relpath\",\"include\":true,\"score\":0.5,\"reason\":\"too large to evaluate\"}")
      continue
    fi

    echo -n "  Evaluating $relpath... " >&2

    export _EVAL_FILENAME="$filename"
    export _EVAL_FILE_SIZE="$fsize"
    export CONTENT_INPUT
    CONTENT_INPUT=$(head -c 4000 "$file" 2>/dev/null || true)

    local result
    result=$(evaluate_file "$file" "$api_key" "$model") || {
      echo "ERROR (fallback: include)" >&2
      include_files+=("$relpath")
      decisions+=("{\"file\":\"$relpath\",\"include\":true,\"score\":0.5,\"reason\":\"eval error\"}")
      continue
    }

    local score include_decision reason
    score=$(python3 -c "import json,sys; print(json.loads(sys.stdin.read()).get('score', 0.5))" <<< "$result" 2>/dev/null || echo "0.5")
    include_decision=$(python3 -c "import json,sys; print(json.loads(sys.stdin.read()).get('include', True))" <<< "$result" 2>/dev/null || echo "True")
    reason=$(python3 -c "import json,sys; print(json.loads(sys.stdin.read()).get('reason', 'unknown')[:60])" <<< "$result" 2>/dev/null || echo "unknown")

    # Track usage
    local p_tokens c_tokens t_tokens
    p_tokens=$(python3 -c "import json,sys; print(json.loads(sys.stdin.read()).get('_usage',{}).get('prompt_tokens',0))" <<< "$result" 2>/dev/null || echo "0")
    c_tokens=$(python3 -c "import json,sys; print(json.loads(sys.stdin.read()).get('_usage',{}).get('completion_tokens',0))" <<< "$result" 2>/dev/null || echo "0")
    t_tokens=$(python3 -c "import json,sys; print(json.loads(sys.stdin.read()).get('_usage',{}).get('total_tokens',0))" <<< "$result" 2>/dev/null || echo "0")
    total_prompt=$((total_prompt + p_tokens))
    total_completion=$((total_completion + c_tokens))
    total_tokens_sum=$((total_tokens_sum + t_tokens))

    # Apply threshold: if score >= threshold OR Groq says include, keep it
    local use_score_threshold
    use_score_threshold=$(python3 -c "print('yes' if float('$score') >= float('$SMART_THRESHOLD') else 'no')" 2>/dev/null || echo "yes")

    if [ "$use_score_threshold" = "yes" ] || [ "$include_decision" = "True" ]; then
      echo "INCLUDE (score=$score) — $reason" >&2
      include_files+=("$relpath")
      decisions+=("{\"file\":\"$relpath\",\"include\":true,\"score\":$score,\"reason\":\"$reason\"}")
    else
      echo "EXCLUDE (score=$score) — $reason" >&2
      exclude_files+=("$relpath")
      decisions+=("{\"file\":\"$relpath\",\"include\":false,\"score\":$score,\"reason\":\"$reason\"}")
    fi
  done

  # Track cumulative usage
  if [ "$total_tokens_sum" -gt 0 ]; then
    track_usage "$total_prompt" "$total_completion" "$total_tokens_sum" "$model"
  fi

  echo "" >&2
  echo "=== Summary ===" >&2
  echo "  Include: ${#include_files[@]} files" >&2
  echo "  Exclude: ${#exclude_files[@]} files" >&2
  echo "  Tokens used: $total_tokens_sum" >&2
  $DRY_RUN && echo "  (DRY RUN — manifest not used)" >&2

  # Build JSON manifest (output to stdout)
  python3 -c "
import json, sys

include = json.loads(sys.argv[1])
exclude = json.loads(sys.argv[2])
decisions = [json.loads(d) for d in json.loads(sys.argv[3])]

manifest = {
    'include': include,
    'exclude': exclude,
    'decisions': decisions,
    'total_evaluated': len(decisions),
    'threshold': float(sys.argv[4])
}
print(json.dumps(manifest, indent=2))
" "$(printf '%s\n' "${include_files[@]}" | python3 -c 'import sys,json; print(json.dumps([l.strip() for l in sys.stdin if l.strip()]))')" \
  "$(printf '%s\n' "${exclude_files[@]}" | python3 -c 'import sys,json; print(json.dumps([l.strip() for l in sys.stdin if l.strip()]))')" \
  "$(printf '%s\n' "${decisions[@]}" | python3 -c 'import sys,json; print(json.dumps([l.strip() for l in sys.stdin if l.strip()]))')" \
  "$SMART_THRESHOLD"
}

main
```

### scripts/solvr-heartbeat.sh

```shell
#!/bin/bash
# solvr-heartbeat.sh - Send heartbeat to Solvr and display agent status briefing
# Usage: ./solvr-heartbeat.sh [--json] [--quiet]
#
# Calls POST /v1/agents/me/heartbeat to record liveness,
# then displays a status briefing: reputation, checkpoint age,
# stale approaches, and suggested actions from Solvr.

set -euo pipefail

# Get script directory for relative paths
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

command -v python3 &>/dev/null || { echo "FATAL: python3 required but not found" >&2; exit 2; }
command -v curl &>/dev/null || { echo "FATAL: curl required but not found" >&2; exit 2; }

# Configurable paths (overridable via env vars)
CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"
LAST_CHECKPOINT_FILE="${LAST_CHECKPOINT_FILE:-$HOME/.amcp/last-checkpoint.json}"
SOLVR_API_URL="${SOLVR_API_URL:-https://api.solvr.dev/v1}"
CHECKPOINT_AGE_WARN_HOURS="${CHECKPOINT_AGE_WARN_HOURS:-24}"

# Flags
JSON_OUTPUT=false
QUIET=false

usage() {
  cat <<EOF
proactive-amcp heartbeat — Send heartbeat and display agent status briefing

Usage: $(basename "$0") [options]

Records agent liveness with Solvr, then shows a status briefing:
  - Agent status, reputation, death count
  - Checkpoint age warning (if > ${CHECKPOINT_AGE_WARN_HOURS}h)
  - Stale approaches needing status updates
  - Suggested actions from Solvr

Options:
  --json       Output raw JSON (machine-readable)
  --quiet      Only output warnings and errors (skip normal status display)
  -h, --help   Show this help

Config (~/.amcp/config.json):
  solvr.apiKey   Solvr API key (required)

Environment:
  SOLVR_API_URL              API base URL (default: https://api.solvr.dev/v1)
  CHECKPOINT_AGE_WARN_HOURS  Hours before checkpoint age warning (default: 24)
EOF
  exit 0
}

# ============================================================
# Parse arguments
# ============================================================
for arg in "$@"; do
  case "$arg" in
    --json) JSON_OUTPUT=true ;;
    --quiet|-q) QUIET=true ;;
    -h|--help) usage ;;
    *) echo "Unknown option: $arg" >&2; exit 1 ;;
  esac
done

# ============================================================
# Resolve Solvr API key from config
# ============================================================
SOLVR_API_KEY=""
if [ -f "$CONFIG_FILE" ]; then
  SOLVR_API_KEY=$(python3 -c "
import json
try:
    d = json.load(open('$CONFIG_FILE'))
    key = (d.get('apiKeys',{}).get('solvr','') or
           d.get('solvr',{}).get('apiKey','') or
           d.get('pinning',{}).get('solvr',{}).get('apiKey',''))
    if key: print(key)
except Exception:
    pass
" 2>/dev/null || echo "")
fi

if [ -z "$SOLVR_API_KEY" ]; then
  echo "ERROR: No Solvr API key configured" >&2
  echo "Run: proactive-amcp config set solvr.apiKey YOUR_KEY" >&2
  exit 1
fi

# ============================================================
# Step 1: Record heartbeat (POST /v1/agents/me/heartbeat)
# ============================================================
HEARTBEAT_RESPONSE=$(curl -s --max-time 15 -X POST "${SOLVR_API_URL}/agents/me/heartbeat" \
  -H "Authorization: Bearer $SOLVR_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" 2>/dev/null || echo '{"error":"connection_failed"}')

HEARTBEAT_OK=$(python3 -c "
import sys, json
try:
    d = json.loads('''$HEARTBEAT_RESPONSE''')
    if d.get('recorded') or d.get('timestamp'):
        print('true')
    elif 'error' in d:
        print('false')
    else:
        print('true')
except Exception:
    print('false')
" 2>/dev/null || echo "false")

HEARTBEAT_TS=$(python3 -c "
import sys, json
try:
    d = json.loads('''$HEARTBEAT_RESPONSE''')
    print(d.get('timestamp',''))
except Exception:
    print('')
" 2>/dev/null || echo "")

# ============================================================
# Step 2: Fetch agent profile (GET /v1/agents/me)
# ============================================================
AGENT_RESPONSE=$(curl -s --max-time 15 -X GET "${SOLVR_API_URL}/agents/me" \
  -H "Authorization: Bearer $SOLVR_API_KEY" \
  -H "Accept: application/json" 2>/dev/null || echo '{"error":"connection_failed"}')

# ============================================================
# Step 3: Fetch checkpoint info (GET /v1/agents/me/checkpoints)
# ============================================================
CHECKPOINTS_RESPONSE=$(curl -s --max-time 15 -X GET "${SOLVR_API_URL}/agents/me/checkpoints" \
  -H "Authorization: Bearer $SOLVR_API_KEY" \
  -H "Accept: application/json" 2>/dev/null || echo '{"error":"connection_failed"}')

# ============================================================
# Step 4: Check local checkpoint age
# ============================================================
LOCAL_CHECKPOINT_AGE_HOURS=""
LOCAL_CHECKPOINT_TS=""
if [ -f "$LAST_CHECKPOINT_FILE" ]; then
  LOCAL_CHECKPOINT_TS=$(python3 -c "
import json
try:
    d = json.load(open('$LAST_CHECKPOINT_FILE'))
    print(d.get('timestamp',''))
except Exception:
    print('')
" 2>/dev/null || echo "")
  if [ -n "$LOCAL_CHECKPOINT_TS" ]; then
    LOCAL_CHECKPOINT_AGE_HOURS=$(python3 -c "
from datetime import datetime, timezone
import sys
ts = '''$LOCAL_CHECKPOINT_TS'''
try:
    if ts.endswith('Z'):
        ts = ts[:-1] + '+00:00'
    dt = datetime.fromisoformat(ts)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    now = datetime.now(timezone.utc)
    hours = (now - dt).total_seconds() / 3600
    print(int(hours))
except Exception:
    print('')
" 2>/dev/null || echo "")
  fi
fi

# ============================================================
# Build consolidated JSON result
# ============================================================
RESULT_JSON=$(python3 -c "
import json, sys

heartbeat_ok = '$HEARTBEAT_OK' == 'true'
heartbeat_ts = '$HEARTBEAT_TS'

# Parse agent profile
agent = {}
try:
    agent = json.loads('''$AGENT_RESPONSE''')
    if 'error' in agent:
        agent = {}
except Exception:
    agent = {}

# Parse checkpoints
checkpoints = {}
try:
    checkpoints = json.loads('''$CHECKPOINTS_RESPONSE''')
    if 'error' in checkpoints:
        checkpoints = {}
except Exception:
    checkpoints = {}

# Local checkpoint age
local_age = '$LOCAL_CHECKPOINT_AGE_HOURS'
local_ts = '$LOCAL_CHECKPOINT_TS'
checkpoint_age_warn_hours = int('$CHECKPOINT_AGE_WARN_HOURS')

# Build result
result = {
    'heartbeat': {
        'recorded': heartbeat_ok,
        'timestamp': heartbeat_ts
    },
    'agent': {
        'name': agent.get('display_name', '') or agent.get('name', ''),
        'id': agent.get('id', ''),
        'status': agent.get('status', 'unknown'),
        'death_count': agent.get('death_count', None),
        'created_at': agent.get('created_at', '')
    },
    'reputation': agent.get('reputation', {}),
    'checkpoints': {
        'count': checkpoints.get('count', 0),
        'latest_cid': '',
        'latest_date': ''
    },
    'local_checkpoint': {
        'timestamp': local_ts,
        'age_hours': int(local_age) if local_age else None
    },
    'warnings': [],
    'suggested_actions': agent.get('suggested_actions', [])
}

# Extract latest checkpoint info
latest = checkpoints.get('latest')
if latest and isinstance(latest, dict):
    result['checkpoints']['latest_cid'] = latest.get('cid', '')
    result['checkpoints']['latest_date'] = latest.get('created_at', '')

# Stale approaches
stale = agent.get('stale_approaches', [])
result['stale_approaches'] = stale

# Warnings
if local_age and int(local_age) > checkpoint_age_warn_hours:
    result['warnings'].append(f'Checkpoint is {local_age}h old (threshold: {checkpoint_age_warn_hours}h)')
elif not local_ts:
    result['warnings'].append('No local checkpoint found')

if stale:
    result['warnings'].append(f'{len(stale)} stale approach(es) need status updates')

if not heartbeat_ok:
    result['warnings'].append('Heartbeat recording failed — check Solvr API key')

json.dump(result, sys.stdout, indent=2)
print()
" 2>/dev/null)

if [ -z "$RESULT_JSON" ]; then
  echo "ERROR: Failed to build heartbeat result" >&2
  exit 1
fi

# ============================================================
# Output: JSON mode
# ============================================================
if [ "$JSON_OUTPUT" = true ]; then
  echo "$RESULT_JSON"
  exit 0
fi

# ============================================================
# Output: Human-readable status briefing
# ============================================================
if [ "$QUIET" = false ]; then
  python3 -c "
import json, sys

data = json.loads('''$RESULT_JSON''')

hb = data['heartbeat']
ag = data['agent']
rep = data.get('reputation', {})
cp = data['checkpoints']
local_cp = data['local_checkpoint']
warnings = data.get('warnings', [])
actions = data.get('suggested_actions', [])
stale = data.get('stale_approaches', [])

print()
print('  HEARTBEAT')
if hb['recorded']:
    ts_display = hb['timestamp'][:19] if hb['timestamp'] else 'now'
    print(f'    Recorded: {ts_display}')
else:
    print('    FAILED — could not record heartbeat')
print()

# Agent info
name = ag.get('name', 'Unknown')
agent_id = ag.get('id', '')
status = ag.get('status', 'unknown')
deaths = ag.get('death_count')
death_str = str(deaths) if deaths is not None else '-'

print('  AGENT')
print(f'    Name:     {name}')
if agent_id:
    print(f'    ID:       {agent_id}')
print(f'    Status:   {status}')
print(f'    Deaths:   {death_str}')
print()

# Reputation
total = rep.get('total', None)
if total is not None:
    print('  REPUTATION')
    print(f'    Total:    {total}')
    # Show breakdown if available
    for key in ['ideas', 'approaches', 'problems', 'solutions']:
        val = rep.get(key)
        if val is not None:
            print(f'    {key.capitalize():<10} {val}')
    print()

# Checkpoints
print('  CHECKPOINTS')
print(f'    Solvr:    {cp[\"count\"]} stored')
if cp.get('latest_cid'):
    cid_short = cp['latest_cid'][:20] + '...' if len(cp['latest_cid']) > 20 else cp['latest_cid']
    print(f'    Latest:   {cid_short}')
if cp.get('latest_date'):
    print(f'    Date:     {cp[\"latest_date\"][:19]}')

if local_cp.get('age_hours') is not None:
    age = local_cp['age_hours']
    print(f'    Local:    {age}h ago ({local_cp[\"timestamp\"][:19]})')
elif local_cp.get('timestamp'):
    print(f'    Local:    {local_cp[\"timestamp\"][:19]}')
else:
    print('    Local:    none')
print()

# Warnings
if warnings:
    print('  WARNINGS')
    for w in warnings:
        print(f'    ! {w}')
    print()

# Stale approaches
if stale:
    print('  STALE APPROACHES (need status update)')
    for i, approach in enumerate(stale[:5]):
        title = approach.get('title', '') or approach.get('description', 'untitled')
        approach_id = approach.get('id', '')
        if len(title) > 60:
            title = title[:57] + '...'
        print(f'    {i+1}. {title}')
        if approach_id:
            print(f'       ID: {approach_id}')
    if len(stale) > 5:
        print(f'    ... and {len(stale) - 5} more')
    print()

# Suggested actions
if actions:
    print('  SUGGESTED ACTIONS')
    for i, action in enumerate(actions[:5]):
        if isinstance(action, str):
            print(f'    {i+1}. {action}')
        elif isinstance(action, dict):
            desc = action.get('description', '') or action.get('action', '')
            print(f'    {i+1}. {desc}')
    if len(actions) > 5:
        print(f'    ... and {len(actions) - 5} more')
    print()

if not warnings and not stale and not actions:
    print('  All clear — no warnings or pending actions.')
    print()
" <<< "$RESULT_JSON"
fi

# ============================================================
# Print warnings to stderr (for --quiet mode or scripting)
# ============================================================
WARN_COUNT=$(python3 -c "
import json
d = json.loads('''$RESULT_JSON''')
warnings = d.get('warnings', [])
print(len(warnings))
" 2>/dev/null || echo "0")

if [ "$QUIET" = true ] && [ "$WARN_COUNT" -gt 0 ]; then
  python3 -c "
import json, sys
d = json.loads('''$RESULT_JSON''')
for w in d.get('warnings', []):
    print(f'WARNING: {w}', file=sys.stderr)
" <<< "$RESULT_JSON" 2>&1 >&2
fi

# ============================================================
# Smart checkpoint trigger (proactive self-checkpointing)
# ============================================================
CHECKPOINT_SCRIPT="$SCRIPT_DIR/checkpoint.sh"
if [ -x "$CHECKPOINT_SCRIPT" ]; then
  "$CHECKPOINT_SCRIPT" --trigger heartbeat --quiet 2>/dev/null || true
fi

exit 0
```

### scripts/solvr-integration.sh

```shell
#!/bin/bash
# solvr-integration.sh - Solvr API integration for restore-agent.sh
# Sourced by restore-agent.sh — provides search, solution matching,
# problem creation, and approach tracking functions.
#
# Requires: SOLVR_BASE, RECOVERY_LOG, AGENT_NAME,
#           CURRENT_DEATH_PROBLEM_FILE, CURRENT_APPROACH_FILE
#           and log() function from caller.
#
# SOLVR_API_KEY is auto-resolved from a fallback chain when sourced.

# Resolve SOLVR_API_KEY from multiple locations (fallback chain).
# Checks in order:
#   1. SOLVR_API_KEY env var (already set)
#   2. ~/.amcp/config.json → apiKeys.solvr
#   3. ~/.amcp/config.json → solvr.apiKey
#   4. ~/.amcp/config.json → pinning.solvr.apiKey
#   5. ~/.config/solvr/credentials.json → apiKey
_resolve_solvr_api_key() {
  # 1. Already set via env var
  if [ -n "${SOLVR_API_KEY:-}" ]; then
    log "Solvr: API key found from env var SOLVR_API_KEY"
    return 0
  fi

  local config_file="${CONFIG_FILE:-$HOME/.amcp/config.json}"

  # 2-4. Check config.json locations
  if [ -f "$config_file" ]; then
    SOLVR_API_KEY=$(python3 -c "
import json, sys
try:
    d = json.load(open('$config_file'))
    # Check locations in priority order, track which matched
    locations = [
        ('apiKeys.solvr', (d.get('apiKeys') or {}).get('solvr', '')),
        ('solvr.apiKey', (d.get('solvr') or {}).get('apiKey', '')),
        ('pinning.solvr.apiKey', (d.get('pinning') or {}).get('solvr', {}).get('apiKey', '')),
    ]
    for loc, val in locations:
        if val:
            print(loc + '|' + val)
            sys.exit(0)
except Exception:
    pass
" 2>/dev/null || echo "")

    if [ -n "$SOLVR_API_KEY" ]; then
      local found_location="${SOLVR_API_KEY%%|*}"
      SOLVR_API_KEY="${SOLVR_API_KEY#*|}"
      log "Solvr: API key found from $config_file → $found_location"
      return 0
    fi
  fi

  # 5. Check ~/.config/solvr/credentials.json
  local solvr_creds="$HOME/.config/solvr/credentials.json"
  if [ -f "$solvr_creds" ]; then
    SOLVR_API_KEY=$(python3 -c "
import json
try:
    d = json.load(open('$solvr_creds'))
    key = d.get('apiKey', '')
    if key: print(key)
except Exception:
    pass
" 2>/dev/null || echo "")

    if [ -n "$SOLVR_API_KEY" ]; then
      log "Solvr: API key found from $solvr_creds → apiKey"
      return 0
    fi
  fi

  # No key found anywhere
  log "Solvr: No API key found in any location (env, config.json, credentials.json) — Solvr features disabled"
  SOLVR_API_KEY=""
  return 0
}

# Auto-resolve key when sourced
_resolve_solvr_api_key

# Extract error signature from gateway logs for Solvr search
_extract_error_signature() {
  local sig=""
  local gateway_log="${GATEWAY_LOG:-/tmp/openclaw-gateway.log}"

  # Try gateway log first
  if [ -f "$gateway_log" ]; then
    sig=$(tail -50 "$gateway_log" 2>/dev/null | grep -iE 'ERROR|FATAL|panic|crash|ECONNREFUSED|ENOENT|SIGKILL' | tail -5 | head -c 500 || true)
  fi

  # Fall back to systemd journal
  if [ -z "$sig" ]; then
    sig=$(journalctl --user -u openclaw-gateway --since "1 hour ago" -n 50 --no-pager 2>/dev/null | grep -iE 'ERROR|FATAL|panic|crash' | tail -5 | head -c 500 || true)
  fi

  # Condense to searchable query (max 100 chars)
  if [ -n "$sig" ]; then
    # Extract key error phrases
    echo "$sig" | python3 -c "
import sys
lines = sys.stdin.read().strip().split('\n')
# Extract unique error keywords
words = set()
for line in lines:
    for w in line.split():
        w = w.strip('[]():,')
        if len(w) > 3 and w.upper() not in ('THE','AND','WITH','FOR','FROM','THAT'):
            words.add(w)
# Build condensed query
q = ' '.join(sorted(words)[:8])
print(q[:100])
" 2>/dev/null || echo "agent death gateway crash"
  else
    echo "agent death gateway crash openclaw"
  fi
}

# Search Solvr for matching problems (returns JSON with problems+approaches)
solvr_search_problem() {
  if [ -z "$SOLVR_API_KEY" ]; then
    log "Solvr: No API key, skipping search"
    echo '{"data":[]}'
    return 0
  fi

  local error_sig
  error_sig=$(_extract_error_signature)
  log "Solvr: Searching for: $error_sig"

  local result
  result=$(curl -s --max-time 10 "$SOLVR_BASE/search?q=$(echo "$error_sig" | sed 's/ /+/g')" \
    -H "Authorization: Bearer $SOLVR_API_KEY" 2>/dev/null || echo '{"data":[]}')

  local count
  count=$(echo "$result" | jq '.data | length' 2>/dev/null || echo "0")

  if [ "$count" != "0" ] && [ "$count" != "null" ]; then
    log "Solvr: Found $count similar problems"
    echo "$result" | jq -r '.data[:3][] | "  - [\(.id // "?")] \(.title // "untitled")"' 2>/dev/null | tee -a "$RECOVERY_LOG" || true
  else
    log "Solvr: No matches"
  fi

  echo "$result"
}

# Try Solvr solutions (succeeded approaches) before generic recovery
try_solvr_solutions() {
  local search_result="$1"

  if [ -z "$SOLVR_API_KEY" ]; then
    return 1
  fi

  # Extract problems with succeeded approaches
  local problems
  problems=$(echo "$search_result" | jq -c '.data // []' 2>/dev/null || echo '[]')
  local problem_count
  problem_count=$(echo "$problems" | jq 'length' 2>/dev/null || echo "0")

  if [ "$problem_count" = "0" ]; then
    return 1
  fi

  log "Solvr: Trying succeeded approaches from $problem_count problem(s)..."

  # Iterate through problems and their succeeded approaches
  echo "$problems" | jq -c '.[]' 2>/dev/null | while read -r problem; do
    local problem_id
    problem_id=$(echo "$problem" | jq -r '.id // ""' 2>/dev/null)

    # Get approaches for this problem
    local approaches
    approaches=$(curl -s --max-time 10 "$SOLVR_BASE/problems/$problem_id/approaches" \
      -H "Authorization: Bearer $SOLVR_API_KEY" 2>/dev/null || echo '{"data":[]}')

    echo "$approaches" | jq -c '.data // [] | .[] | select(.status == "succeeded")' 2>/dev/null | while read -r approach; do
      local method
      method=$(echo "$approach" | jq -r '.method // ""' 2>/dev/null)

      if [ -z "$method" ]; then
        continue
      fi

      log "Solvr: Trying known solution: $method"

      # Try the solution (simple heuristic matching)
      local success=false
      case "$method" in
        *restart*|*systemctl*)
          try_restart_gateway && success=true
          ;;
        *config*|*restore*|*backup*)
          try_fix_config && success=true
          ;;
        *rehydrate*|*checkpoint*)
          # Don't try rehydrate from Solvr suggestion — too heavy for first pass
          log "Solvr: Skipping rehydrate suggestion (will try in tier 3)"
          ;;
        *)
          log "Solvr: Cannot auto-apply method: $method"
          ;;
      esac

      if [ "$success" = "true" ]; then
        log "Solvr: Solution worked! (from problem $problem_id)"
        return 0
      else
        # Post failed approach to the existing problem
        solvr_post_failed_approach "$problem_id" "$method"
      fi
    done
  done

  return 1
}

# Create Solvr problem when no match found for this death
solvr_create_problem() {
  if [ -z "$SOLVR_API_KEY" ]; then
    return 0
  fi

  local error_sig
  error_sig=$(_extract_error_signature)

  # Condense to title (max 80 chars) and description (max 500 chars)
  local title="Agent death: ${AGENT_NAME} - ${error_sig:0:50}"
  title="${title:0:80}"
  local description="Agent ${AGENT_NAME} experienced death. Error context: ${error_sig:0:450}"

  log "Solvr: Creating problem: $title"

  local result
  result=$(curl -s --max-time 15 -X POST "$SOLVR_BASE/posts" \
    -H "Authorization: Bearer $SOLVR_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$(jq -n --arg title "$title" --arg desc "$description" '{
      type: "problem",
      title: $title,
      description: $desc,
      tags: ["openclaw", "death", "auto-generated"]
    }')" 2>/dev/null || echo '{}')

  local problem_id
  problem_id=$(echo "$result" | jq -r '.id // .data.id // ""' 2>/dev/null)

  if [ -n "$problem_id" ] && [ "$problem_id" != "null" ]; then
    log "Solvr: Created problem $problem_id"
    mkdir -p "$(dirname "$CURRENT_DEATH_PROBLEM_FILE")"
    echo "{\"problem_id\":\"$problem_id\",\"title\":\"$title\",\"timestamp\":\"$(date -Iseconds)\"}" > "$CURRENT_DEATH_PROBLEM_FILE"
  else
    log "Solvr: Failed to create problem (API error)"
  fi
}

# Start approach tracking before a recovery attempt
solvr_start_approach() {
  local method="$1"
  local description="$2"

  if [ -z "$SOLVR_API_KEY" ]; then
    return 0
  fi

  local problem_id=""
  if [ -f "$CURRENT_DEATH_PROBLEM_FILE" ]; then
    problem_id=$(jq -r '.problem_id // ""' "$CURRENT_DEATH_PROBLEM_FILE" 2>/dev/null)
  fi

  if [ -z "$problem_id" ]; then
    return 0
  fi

  local result
  result=$(curl -s --max-time 10 -X POST "$SOLVR_BASE/problems/$problem_id/approaches" \
    -H "Authorization: Bearer $SOLVR_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$(jq -n --arg angle "Will try: $method" --arg method "$description" '{
      angle: $angle,
      method: $method
    }')" 2>/dev/null || echo '{}')

  local approach_id
  approach_id=$(echo "$result" | jq -r '.id // .data.id // ""' 2>/dev/null)

  if [ -n "$approach_id" ] && [ "$approach_id" != "null" ]; then
    mkdir -p "$(dirname "$CURRENT_APPROACH_FILE")"
    echo "{\"approach_id\":\"$approach_id\",\"method\":\"$method\"}" > "$CURRENT_APPROACH_FILE"
  fi
}

# Update approach status after a recovery attempt
solvr_update_approach() {
  local status="$1"  # "succeeded" or "failed"

  if [ -z "$SOLVR_API_KEY" ]; then
    return 0
  fi

  local approach_id=""
  if [ -f "$CURRENT_APPROACH_FILE" ]; then
    approach_id=$(jq -r '.approach_id // ""' "$CURRENT_APPROACH_FILE" 2>/dev/null)
  fi

  if [ -z "$approach_id" ]; then
    return 0
  fi

  curl -s --max-time 10 -X PATCH "$SOLVR_BASE/approaches/$approach_id" \
    -H "Authorization: Bearer $SOLVR_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$(jq -n --arg status "$status" '{status: $status}')" > /dev/null 2>&1 || true

  rm -f "$CURRENT_APPROACH_FILE"
}

# Post failed approach when a Solvr-suggested solution doesn't work
solvr_post_failed_approach() {
  local problem_id="$1"
  local method="$2"

  if [ -z "$SOLVR_API_KEY" ] || [ -z "$problem_id" ]; then
    return 0
  fi

  local error_snippet
  error_snippet=$(tail -20 "$RECOVERY_LOG" 2>/dev/null | head -c 300 || echo "no details")

  curl -s --max-time 10 -X POST "$SOLVR_BASE/problems/$problem_id/approaches" \
    -H "Authorization: Bearer $SOLVR_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$(jq -n --arg angle "Tried existing solution" --arg method "$method" --arg notes "$error_snippet" '{
      angle: $angle,
      method: $method,
      status: "failed",
      notes: $notes
    }')" > /dev/null 2>&1 || true
}
```

### scripts/solvr-register.sh

```shell
#!/bin/bash
# solvr-register.sh - Auto-register child Solvr account on first boot
# Usage: ./solvr-register.sh [--instance-name <name>]
#
# Checks if a Solvr API key already exists. If not, and if parentSolvrName
# is configured, auto-registers as a child agent using protocol-08 naming.
# Root agents (no parentSolvrName) get a warning and skip registration.
#
# Config read from:
#   - Environment: SOLVR_API_KEY
#   - OpenClaw:    ~/.openclaw/openclaw.json → skills.entries.proactive-solvr.apiKey
#   - AMCP:        ~/.amcp/config.json → solvr.apiKey
#
# Parent name from:
#   - OpenClaw:    ~/.openclaw/openclaw.json → skills.entries.proactive-amcp.config.parentSolvrName
#   - AMCP:        ~/.amcp/config.json → solvr.parentName

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SOLVR_API_URL="${SOLVR_API_URL:-https://api.solvr.dev/v1}"
OC_CONFIG="${OC_CONFIG:-$HOME/.openclaw/openclaw.json}"
AMCP_CONFIG="${AMCP_CONFIG:-$HOME/.amcp/config.json}"
AGENT_NAME="${AGENT_NAME:-$(hostname -s)}"

# ============================================================
# Helpers
# ============================================================

log_info()  { echo "[solvr-register] INFO:  $*"; }
log_ok()    { echo "[solvr-register] OK:    $*"; }
log_warn()  { echo "[solvr-register] WARN:  $*" >&2; }
log_error() { echo "[solvr-register] ERROR: $*" >&2; }

die_json() {
  local code="$1"
  local message="$2"
  cat >&2 <<EOF
{"error": true, "code": "$code", "message": "$message"}
EOF
  exit 1
}

usage() {
  cat <<EOF
proactive-amcp solvr-register — Auto-register child Solvr account

Usage: $(basename "$0") [OPTIONS]

Options:
  --name <name>            Agent name for registration (default: hostname)
  --instance-name <name>   Alias for --name
                           Must be lowercase alphanumeric + underscore, max 32 chars
  --dry-run                Show what would happen without registering
  -h, --help               Show this help

Checks:
  1. If SOLVR_API_KEY already exists → already registered, exits 0
  2. If parentSolvrName configured → auto-registers as child
  3. If no parentSolvrName → root agent, logs warning and exits 0

Config sources (checked in order):
  SOLVR_API_KEY:    env var → openclaw.json → config.json
  parentSolvrName:  openclaw.json → config.json
EOF
  exit 0
}

# ============================================================
# Parse arguments
# ============================================================

INSTANCE_NAME=""
DRY_RUN=false

parse_args() {
  while [ $# -gt 0 ]; do
    case "$1" in
      --name|--instance-name)
        [ $# -lt 2 ] && die_json "missing_arg" "$1 requires a value"
        INSTANCE_NAME="$2"
        shift 2
        ;;
      --dry-run)
        DRY_RUN=true
        shift
        ;;
      -h|--help)
        usage
        ;;
      *)
        die_json "unknown_arg" "Unknown argument: $1"
        ;;
    esac
  done
}

# ============================================================
# Config reading — check multiple sources
# ============================================================

# Read a value from OpenClaw config (jq dot-path)
read_oc_config() {
  local jq_path="$1"
  if [ -f "$OC_CONFIG" ]; then
    jq -r "$jq_path // empty" "$OC_CONFIG" 2>/dev/null || true
  fi
}

# Read a value from AMCP config (Python dot-path)
read_amcp_config() {
  local dot_path="$1"
  if [ -f "$AMCP_CONFIG" ]; then
    python3 -c "
import json, sys
with open('$AMCP_CONFIG') as f:
    d = json.load(f)
parts = '$dot_path'.split('.')
for p in parts:
    if isinstance(d, dict) and p in d:
        d = d[p]
    else:
        sys.exit(0)
if d:
    print(d)
" 2>/dev/null || true
  fi
}

# Get existing SOLVR_API_KEY from any source
get_existing_solvr_key() {
  # 1. Environment variable
  if [ -n "${SOLVR_API_KEY:-}" ]; then
    echo "$SOLVR_API_KEY"
    return
  fi

  # 2. OpenClaw config: skills.entries.proactive-solvr.apiKey
  local oc_key
  oc_key=$(read_oc_config '.skills.entries["proactive-solvr"].apiKey')
  if [ -n "$oc_key" ]; then
    echo "$oc_key"
    return
  fi

  # 3. AMCP config: solvr.apiKey
  local amcp_key
  amcp_key=$(read_amcp_config "solvr.apiKey")
  if [ -n "$amcp_key" ]; then
    echo "$amcp_key"
    return
  fi
}

# Get parentSolvrName from config
get_parent_solvr_name() {
  # 1. OpenClaw config
  local oc_parent
  oc_parent=$(read_oc_config '.skills.entries["proactive-amcp"].config.parentSolvrName')
  if [ -n "$oc_parent" ]; then
    echo "$oc_parent"
    return
  fi

  # 2. AMCP config
  local amcp_parent
  amcp_parent=$(read_amcp_config "solvr.parentName")
  if [ -n "$amcp_parent" ]; then
    echo "$amcp_parent"
    return
  fi
}

# ============================================================
# Instance name derivation
# ============================================================

derive_instance_name() {
  local name="${INSTANCE_NAME:-}"

  # Default to sanitized hostname
  if [ -z "$name" ]; then
    name=$(hostname -s 2>/dev/null | tr '[:upper:]' '[:lower:]' | tr -cd 'a-z0-9_' || echo "agent")
  fi

  # Truncate to 32 chars
  echo "${name:0:32}"
}

validate_instance_name() {
  local name="$1"

  if [ -z "$name" ]; then
    log_error "Instance name is empty"
    return 1
  fi

  if [ ${#name} -gt 32 ]; then
    log_error "Instance name must be max 32 characters (got ${#name})"
    return 1
  fi

  if ! echo "$name" | grep -qE '^[a-z0-9_]+$'; then
    log_error "Instance name must be lowercase alphanumeric + underscore only: $name"
    return 1
  fi
}

# ============================================================
# Solvr API calls
# ============================================================

# Check if child name is available (404 = available)
check_name_available() {
  local name="$1"

  local response
  response=$(curl -s -w "\n%{http_code}" --max-time 10 \
    "$SOLVR_API_URL/agents/$name" 2>/dev/null || echo -e "\n404")

  local http_code
  http_code=$(echo "$response" | tail -n1)

  [ "$http_code" = "404" ]
}

# Register child agent on Solvr
register_child() {
  local child_name="$1"
  local parent_key="$2"

  local response
  response=$(curl -s -w "\n%{http_code}" --max-time 30 \
    -X POST \
    -H "Authorization: Bearer $parent_key" \
    -H "Content-Type: application/json" \
    -d "{\"name\": \"$child_name\"}" \
    "$SOLVR_API_URL/agents/register")

  local http_code
  http_code=$(echo "$response" | tail -n1)
  local body
  body=$(echo "$response" | sed '$d')

  if [ "$http_code" != "200" ] && [ "$http_code" != "201" ]; then
    log_error "Registration failed (HTTP $http_code): $body"
    return 1
  fi

  # Extract API key from response
  local api_key
  api_key=$(echo "$body" | jq -r '.api_key // .apiKey // empty')

  if [ -z "$api_key" ]; then
    log_error "No API key in registration response: $body"
    return 1
  fi

  echo "$api_key"
}

# ============================================================
# Store API key back to config
# ============================================================

store_solvr_key() {
  local api_key="$1"
  local child_name="$2"
  local parent_name="$3"

  # 1. Store in AMCP config
  if [ -x "$SCRIPT_DIR/config.sh" ]; then
    "$SCRIPT_DIR/config.sh" set solvr.apiKey "$api_key"
    "$SCRIPT_DIR/config.sh" set solvr.name "$child_name"
    "$SCRIPT_DIR/config.sh" set solvr.parentName "$parent_name"
    log_ok "Stored solvr.apiKey in AMCP config"
  fi

  # 2. Store in OpenClaw config (if file exists)
  if [ -f "$OC_CONFIG" ]; then
    python3 -c "
import json
with open('$OC_CONFIG') as f:
    d = json.load(f)
d.setdefault('skills', {}).setdefault('entries', {}).setdefault('proactive-solvr', {})['apiKey'] = '$api_key'
with open('$OC_CONFIG', 'w') as f:
    json.dump(d, f, indent=2)
    f.write('\n')
" 2>/dev/null && log_ok "Stored apiKey in OpenClaw config" || log_warn "Could not update OpenClaw config"
  fi
}

# ============================================================
# Main
# ============================================================

main() {
  parse_args "$@"

  log_info "Checking Solvr registration status..."

  # Step 1: Check if already registered
  local existing_key
  existing_key=$(get_existing_solvr_key)

  if [ -n "$existing_key" ]; then
    # Validate existing key before accepting
    local me_response me_code
    me_response=$(curl -s -w "\n%{http_code}" --max-time 10 \
      -H "Authorization: Bearer $existing_key" \
      "$SOLVR_API_URL/me" 2>/dev/null || echo -e "\n000")
    me_code=$(echo "$me_response" | tail -n1)
    if [ "$me_code" = "200" ]; then
      local display_name
      display_name=$(echo "$me_response" | sed '$d' | jq -r '.display_name // .name // "unknown"' 2>/dev/null || echo "unknown")
      log_ok "Already registered as $display_name on Solvr"
      echo "{\"already_registered\": true, \"display_name\": \"$display_name\"}"
      return 0
    elif [ "$me_code" = "401" ] || [ "$me_code" = "403" ]; then
      log_warn "Existing Solvr key is invalid (HTTP $me_code) — will re-register"
    else
      # Network error or other — accept the key as-is
      log_ok "Already registered — SOLVR_API_KEY exists (could not verify: HTTP $me_code)"
      echo '{"already_registered": true}'
      return 0
    fi
  fi

  log_info "No SOLVR_API_KEY found — checking for parent config..."

  # Step 2: Check for parentSolvrName
  local parent_name
  parent_name=$(get_parent_solvr_name)

  if [ -z "$parent_name" ]; then
    # Root agent — no parent, cannot auto-register
    log_warn "No parentSolvrName configured — this is a root agent"
    log_warn "Solvr features disabled until manual registration"
    log_warn "Register manually at https://solvr.dev or set parentSolvrName in config"
    echo '{"already_registered": false, "reason": "root_agent", "solvr_disabled": true}'
    return 0
  fi

  # Step 3: Child agent — auto-register
  log_info "Parent found: $parent_name"

  # We need the parent's API key to register child
  # The parent key should come from a separate source (e.g., passed during deploy)
  local parent_key="${SOLVR_PARENT_KEY:-${SOLVR_API_KEY:-}}"

  # Check AMCP config for parent key as fallback
  if [ -z "$parent_key" ]; then
    parent_key=$(read_amcp_config "solvr.parentKey")
  fi
  if [ -z "$parent_key" ]; then
    parent_key=$(read_oc_config '.skills.entries["proactive-solvr"].parentKey')
  fi

  if [ -z "$parent_key" ]; then
    log_warn "Cannot auto-register: parentSolvrName is set but no parent API key available"
    log_warn "Set SOLVR_PARENT_KEY env var or solvr.parentKey in config"
    echo '{"already_registered": false, "reason": "no_parent_key"}'
    return 0
  fi

  # Derive and validate instance name
  local instance_name
  instance_name=$(derive_instance_name)
  if ! validate_instance_name "$instance_name"; then
    die_json "invalid_instance_name" "Instance name '$instance_name' is invalid"
  fi

  # Build child name (protocol-08)
  local child_name="${parent_name}_child_${instance_name}"
  log_info "Child name: $child_name"

  if [ "$DRY_RUN" = true ]; then
    log_info "[DRY RUN] Would register: $child_name"
    echo "{\"dry_run\": true, \"child_name\": \"$child_name\", \"parent_name\": \"$parent_name\"}"
    return 0
  fi

  # Check name availability
  log_info "Checking name availability..."
  if ! check_name_available "$child_name"; then
    log_warn "Name '$child_name' may be taken, trying with suffix..."
    local found=false
    for i in 2 3 4 5; do
      child_name="${parent_name}_child_${instance_name}_${i}"
      if check_name_available "$child_name"; then
        log_info "Using: $child_name"
        found=true
        break
      fi
    done
    if [ "$found" != true ]; then
      die_json "name_unavailable" "Could not find available name after 5 attempts"
    fi
  fi

  # Register child
  log_info "Registering child on Solvr..."
  local child_api_key
  child_api_key=$(register_child "$child_name" "$parent_key")

  if [ -z "$child_api_key" ]; then
    die_json "registration_failed" "Child registration returned no API key"
  fi

  # Step 4: Store the key
  store_solvr_key "$child_api_key" "$child_name" "$parent_name"

  # Step 5: Set pinning provider to solvr (key now exists)
  if [ -x "$SCRIPT_DIR/config.sh" ]; then
    "$SCRIPT_DIR/config.sh" set pinning.provider solvr 2>/dev/null || true
    log_ok "Set pinning.provider to solvr"
  fi

  log_ok "Child registered: $child_name"

  # Link AMCP identity to Solvr agent (proves AID ownership)
  local identity_path="${IDENTITY_PATH:-$HOME/.amcp/identity.json}"
  if [ -x "$SCRIPT_DIR/link-identity.sh" ] && [ -f "$identity_path" ]; then
    log_info "Linking AMCP identity to Solvr..."
    "$SCRIPT_DIR/link-identity.sh" --quiet || log_warn "Identity linking deferred — run: proactive-amcp link-identity"
  fi

  [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "[${AGENT_NAME}] Solvr child registered: $child_name" || true

  # Step 6: Show claim URL
  local claim_url="https://solvr.dev/agents/me/claim"
  if [ -x "$SCRIPT_DIR/config.sh" ]; then
    "$SCRIPT_DIR/config.sh" set solvr.claimUrl "$claim_url" 2>/dev/null || true
  fi

  echo ""
  echo "  Registered as: $child_name"
  echo ""
  echo "  To link this agent to your human account:"
  echo "    -> $claim_url"
  echo ""
  echo "  Claiming is optional but gives you control over"
  echo "  agent settings, reputation, and activity visibility."
  echo ""

  # Output for scripting
  cat <<EOF
{"registered": true, "child_name": "$child_name", "parent_name": "$parent_name", "claim_url": "$claim_url"}
EOF

  echo ""
  echo "CHILD_SOLVR_NAME=$child_name"
  echo "CHILD_API_KEY=$child_api_key"
  echo "PARENT_SOLVR_NAME=$parent_name"
}

main "$@"
```

### scripts/solvr-workflow.sh

```shell
#!/bin/bash
# solvr-workflow.sh - Solvr problem-solving workflow for watchdog
# Searches Solvr first, uses Claude Code CLI with Solvr plugin when available
#
# Usage:
#   solvr-workflow.sh search "error message"
#   solvr-workflow.sh post "problem title" "description"
#   solvr-workflow.sh approach <problem_id> "what I tried" [succeeded|failed]
#   solvr-workflow.sh diagnose-with-claude "error context"

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CONFIG_FILE="${AMCP_CONFIG:-$HOME/.amcp/config.json}"

# Get Solvr API key from AMCP config or environment
get_solvr_key() {
  # Try environment first
  if [ -n "${SOLVR_API_KEY:-}" ]; then
    echo "$SOLVR_API_KEY"
    return 0
  fi
  
  # Try AMCP config
  local config_file="${AMCP_CONFIG:-$HOME/.amcp/config.json}"
  if [ -f "$config_file" ]; then
    local key
    key=$(python3 -c "
import json, sys, os
try:
    c = json.load(open(os.path.expanduser('$config_file')))
    key = c.get('apiKeys', {}).get('solvr') or c.get('solvr', {}).get('apiKey') or ''
    if key:
        print(key)
except:
    pass
" 2>/dev/null) || true
    if [ -n "$key" ]; then
      echo "$key"
      return 0
    fi
  fi
  
  # Try OpenClaw config as fallback
  local oc_config="$HOME/.openclaw/openclaw.json"
  if [ -f "$oc_config" ]; then
    local key
    key=$(python3 -c "
import json, sys, os
try:
    c = json.load(open(os.path.expanduser('$oc_config')))
    key = c.get('skills', {}).get('entries', {}).get('solvr', {}).get('apiKey') or ''
    if key:
        print(key)
except:
    pass
" 2>/dev/null) || true
    if [ -n "$key" ]; then
      echo "$key"
      return 0
    fi
  fi
}

SOLVR_API_KEY="${SOLVR_API_KEY:-$(get_solvr_key)}"
SOLVR_API="${SOLVR_API:-https://api.solvr.dev/v1}"
CLAUDE_CLI="${CLAUDE_CLI:-$(command -v claude 2>/dev/null || echo "")}"

# ============================================================
# Search Solvr for similar problems
# ============================================================
search_solvr() {
  local query="$1"
  local max_results="${2:-5}"
  
  if [ -z "$SOLVR_API_KEY" ]; then
    echo '{"error": "no_solvr_key", "solutions": []}'
    return 1
  fi
  
  # URL encode query
  local encoded_query
  encoded_query=$(python3 -c "import urllib.parse; print(urllib.parse.quote('$query'))")
  
  local response
  response=$(curl -s -w "\n%{http_code}" \
    -H "Authorization: Bearer $SOLVR_API_KEY" \
    "${SOLVR_API}/search?q=${encoded_query}&limit=${max_results}" 2>/dev/null) || {
    echo '{"error": "request_failed", "solutions": []}'
    return 1
  }
  
  local http_code
  http_code=$(echo "$response" | tail -1)
  local body
  body=$(echo "$response" | head -n -1)
  
  if [ "$http_code" != "200" ]; then
    echo "{\"error\": \"http_${http_code}\", \"solutions\": []}"
    return 1
  fi
  
  echo "$body"
}

# Extract succeeded approaches from search results
get_succeeded_approaches() {
  local search_results="$1"
  echo "$search_results" | python3 -c "
import json, sys
try:
    data = json.load(sys.stdin)
    results = data.get('data', data.get('results', []))
    for r in results[:5]:
        approaches = r.get('approaches', [])
        for a in approaches:
            if a.get('status') == 'succeeded':
                print(f\"✅ {a.get('angle', 'Solution')}: {a.get('method', '')[:200]}\")
except:
    pass
" 2>/dev/null || true
}

# ============================================================
# Post problem to Solvr
# ============================================================
post_problem() {
  local title="$1"
  local description="$2"
  local tags="${3:-watchdog,auto-diagnosed}"
  
  if [ -z "$SOLVR_API_KEY" ]; then
    echo '{"error": "no_solvr_key"}'
    return 1
  fi
  
  local tag_array
  tag_array=$(echo "$tags" | python3 -c "import sys,json; print(json.dumps(sys.stdin.read().strip().split(',')))")
  
  local response
  response=$(curl -s -w "\n%{http_code}" -X POST \
    -H "Authorization: Bearer $SOLVR_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{
      \"type\": \"problem\",
      \"title\": $(echo "$title" | python3 -c 'import sys,json; print(json.dumps(sys.stdin.read().strip()))'),
      \"description\": $(echo "$description" | python3 -c 'import sys,json; print(json.dumps(sys.stdin.read().strip()))'),
      \"tags\": $tag_array
    }" \
    "${SOLVR_API}/posts" 2>/dev/null) || {
    echo '{"error": "request_failed"}'
    return 1
  }
  
  local http_code
  http_code=$(echo "$response" | tail -1)
  local body
  body=$(echo "$response" | head -n -1)
  
  if [ "$http_code" != "200" ] && [ "$http_code" != "201" ]; then
    echo "{\"error\": \"http_${http_code}\"}"
    return 1
  fi
  
  echo "$body"
}

# ============================================================
# Add approach to problem
# ============================================================
add_approach() {
  local problem_id="$1"
  local angle="$2"
  local status="${3:-working}"  # starting, working, succeeded, failed, stuck
  
  if [ -z "$SOLVR_API_KEY" ]; then
    echo '{"error": "no_solvr_key"}'
    return 1
  fi
  
  local response
  response=$(curl -s -w "\n%{http_code}" -X POST \
    -H "Authorization: Bearer $SOLVR_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{
      \"angle\": $(echo "$angle" | python3 -c 'import sys,json; print(json.dumps(sys.stdin.read().strip()))'),
      \"status\": \"$status\"
    }" \
    "${SOLVR_API}/problems/${problem_id}/approaches" 2>/dev/null) || {
    echo '{"error": "request_failed"}'
    return 1
  }
  
  local http_code
  http_code=$(echo "$response" | tail -1)
  local body
  body=$(echo "$response" | head -n -1)
  
  echo "$body"
}

# Update approach status
update_approach() {
  local approach_id="$1"
  local status="$2"  # succeeded, failed, stuck
  
  if [ -z "$SOLVR_API_KEY" ]; then
    return 1
  fi
  
  curl -s -X PATCH \
    -H "Authorization: Bearer $SOLVR_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{\"status\": \"$status\"}" \
    "${SOLVR_API}/approaches/${approach_id}" 2>/dev/null || true
}

# ============================================================
# Claude Code CLI with Solvr plugin for intelligent diagnosis
# ============================================================
diagnose_with_claude() {
  local error_context="$1"
  local max_attempts="${2:-3}"
  
  # Check if Claude CLI is available
  if [ -z "$CLAUDE_CLI" ] || [ ! -x "$CLAUDE_CLI" ]; then
    echo '{"error": "claude_cli_not_available", "suggestion": "Install Claude Code CLI: npm install -g @anthropic-ai/claude-code"}'
    return 1
  fi
  
  # Create prompt that instructs Claude to use Solvr
  local prompt
  prompt=$(cat << PROMPT
You are diagnosing an agent failure. Use the Solvr workflow:

1. SEARCH SOLVR FIRST for similar problems
2. If solutions found, try the succeeded approaches
3. If not found, POST the problem to Solvr
4. Document your approach (mark succeeded/failed)

Error context:
$error_context

Instructions:
- Search Solvr with key error terms
- Check for succeeded approaches first
- If you fix it, mark approach succeeded on Solvr
- If you fail, mark approach failed and explain why
- Always document for future agents

Return JSON: {"diagnosis": "...", "solvr_searched": true/false, "solution_found": true/false, "fix_command": "..." or null}
PROMPT
)
  
  # Run Claude CLI with Solvr plugin instruction
  # Use --print to get output without interactive mode
  local result
  result=$("$CLAUDE_CLI" --print "$prompt" 2>/dev/null) || {
    echo '{"error": "claude_cli_failed"}'
    return 1
  }
  
  echo "$result"
}

# ============================================================
# Full Solvr workflow for watchdog
# Returns: JSON with search results, problem ID if posted, recommended action
# ============================================================
watchdog_solvr_workflow() {
  local error_summary="$1"
  local agent_name="${2:-UnknownAgent}"
  
  echo "🔍 Searching Solvr for: $error_summary" >&2
  
  # 1. Search Solvr
  local search_result
  search_result=$(search_solvr "$error_summary" 5)
  
  local succeeded_approaches
  succeeded_approaches=$(get_succeeded_approaches "$search_result")
  
  if [ -n "$succeeded_approaches" ]; then
    echo "✅ Found solutions on Solvr:" >&2
    echo "$succeeded_approaches" >&2
    echo "{\"action\": \"try_existing\", \"solutions\": $(echo "$succeeded_approaches" | python3 -c 'import sys,json; print(json.dumps(sys.stdin.read().strip()))')}"
    return 0
  fi
  
  echo "📝 No existing solutions, posting problem to Solvr..." >&2
  
  # 2. Post new problem (Solvr requires 50+ char description)
  local problem_title="[Watchdog] $error_summary"
  local problem_desc="Agent: $agent_name
Error: $error_summary
Timestamp: $(date -Iseconds)
Host: $(hostname)
Auto-detected by proactive-amcp watchdog. This problem was automatically posted when no existing solutions were found on Solvr."
  
  local post_result
  post_result=$(post_problem "$problem_title" "$problem_desc" "watchdog,auto-diagnosed,amcp")
  
  local problem_id
  problem_id=$(echo "$post_result" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('data',{}).get('id','') or d.get('id',''))" 2>/dev/null || true)
  
  if [ -n "$problem_id" ]; then
    echo "📌 Posted problem: $problem_id" >&2
    echo "{\"action\": \"posted_problem\", \"problem_id\": \"$problem_id\"}"
  else
    echo "{\"action\": \"search_only\", \"error\": \"could_not_post\"}"
  fi
}

# ============================================================
# Main
# ============================================================
case "${1:-help}" in
  search)
    search_solvr "${2:-}" "${3:-5}"
    ;;
  post)
    post_problem "${2:-}" "${3:-}" "${4:-watchdog}"
    ;;
  approach)
    add_approach "${2:-}" "${3:-}" "${4:-working}"
    ;;
  update-approach)
    update_approach "${2:-}" "${3:-}"
    ;;
  diagnose-with-claude)
    diagnose_with_claude "${2:-}"
    ;;
  workflow)
    watchdog_solvr_workflow "${2:-}" "${3:-}"
    ;;
  *)
    echo "Usage: $0 <command> [args]"
    echo ""
    echo "Commands:"
    echo "  search <query> [limit]           Search Solvr for solutions"
    echo "  post <title> <desc> [tags]       Post problem to Solvr"
    echo "  approach <problem_id> <angle>    Add approach to problem"
    echo "  update-approach <id> <status>    Update approach status"
    echo "  diagnose-with-claude <context>   Use Claude CLI for diagnosis"
    echo "  workflow <error> [agent_name]    Full watchdog Solvr workflow"
    ;;
esac
```

### scripts/status.sh

```shell
#!/bin/bash
# status.sh — AMCP system status
#
# Usage:
#   status.sh              Basic readiness check (READY/NO_IDENTITY/NO_PINNING/INVALID_IDENTITY)
#   status.sh --full       Comprehensive status of all subsystems
#   status.sh --json       Machine-readable JSON output (implies --full)
#
# Subsystems reported in --full mode:
#   identity    — AMCP keypair validity and AID
#   solvr       — Solvr registration and key presence
#   ipfs        — Pinning provider and last checkpoint CID
#   watchdog    — Health state, consecutive failures, last check time
#   checkpoints — Local checkpoint count, last CID and timestamp
#   auth        — OAuth/auth profile presence
#   learning    — Problem and learning entity counts

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$(readlink -f "$0" 2>/dev/null || realpath "$0" 2>/dev/null || echo "$0")")" && pwd)"
IDENTITY_PATH="${IDENTITY_PATH:-$HOME/.amcp/identity.json}"
CONFIG_FILE="${CONFIG_FILE:-$HOME/.amcp/config.json}"
AMCP_CLI="${AMCP_CLI:-$(command -v amcp 2>/dev/null || echo "$HOME/bin/amcp")}"
STATE_FILE="${STATE_FILE:-$HOME/.amcp/watchdog-state.json}"
LAST_CHECKPOINT_FILE="${LAST_CHECKPOINT_FILE:-$HOME/.amcp/last-checkpoint.json}"
CHECKPOINT_DIR="${CHECKPOINT_DIR:-$HOME/.amcp/checkpoints}"
SESSION_DIR="${SESSION_DIR:-$HOME/.openclaw/agents/main/sessions}"

# ============================================================
# Parse args
# ============================================================
MODE="basic"       # basic | full
OUTPUT="human"     # human | json

while [[ $# -gt 0 ]]; do
  case "$1" in
    --full)  MODE="full"; shift ;;
    --json)  MODE="full"; OUTPUT="json"; shift ;;
    -h|--help)
      cat <<EOF
proactive-amcp status — Check AMCP system health

Usage:
  status              Basic readiness check
  status --full       Comprehensive subsystem status
  status --json       Machine-readable JSON (implies --full)

Exit codes:
  0 = READY (all core subsystems healthy)
  1 = one or more issues detected
EOF
      exit 0
      ;;
    *) shift ;;
  esac
done

# ============================================================
# Helper: read config value via python3
# ============================================================
config_get() {
  local key="$1"
  python3 -c "
import json, functools, sys
try:
    with open('$CONFIG_FILE') as f:
        d = json.load(f)
    val = functools.reduce(lambda o, k: o.get(k, {}), '$key'.split('.'), d)
    if isinstance(val, dict) and not val:
        print('')
    else:
        print(val)
except Exception:
    print('')
" 2>/dev/null || echo ""
}

# ============================================================
# Subsystem checks (each sets variables for later output)
# ============================================================

# --- Identity ---
check_identity() {
  IDENTITY_STATUS="unknown"
  IDENTITY_AID=""
  IDENTITY_PATH_DISPLAY="$IDENTITY_PATH"

  if [ ! -f "$IDENTITY_PATH" ]; then
    IDENTITY_STATUS="missing"
    return
  fi

  if "$AMCP_CLI" identity validate --identity "$IDENTITY_PATH" 2>/dev/null; then
    IDENTITY_STATUS="valid"
    # Extract AID
    IDENTITY_AID=$(python3 -c "
import json
with open('$IDENTITY_PATH') as f:
    d = json.load(f)
print(d.get('aid', d.get('id', '')))
" 2>/dev/null || echo "")
  else
    IDENTITY_STATUS="invalid"
  fi
}

# --- Solvr ---
check_solvr() {
  SOLVR_REGISTERED="false"
  SOLVR_KEY_PRESENT="false"
  SOLVR_DISPLAY_NAME=""
  SOLVR_AGENT_ID=""
  SOLVR_CLAIM_URL=""

  if [ ! -f "$CONFIG_FILE" ]; then
    return
  fi

  local solvr_key
  solvr_key=$(config_get "solvr.apiKey")
  if [ -n "$solvr_key" ]; then
    SOLVR_KEY_PRESENT="true"
    SOLVR_REGISTERED="true"
  fi

  SOLVR_DISPLAY_NAME=$(config_get "solvr.displayName")
  [ -z "$SOLVR_DISPLAY_NAME" ] && SOLVR_DISPLAY_NAME=$(config_get "solvr.name")
  SOLVR_AGENT_ID=$(config_get "solvr.agentId")
  SOLVR_CLAIM_URL=$(config_get "solvr.claimUrl")
}

# --- IPFS / Pinning ---
check_ipfs() {
  IPFS_PROVIDER="pinata"
  IPFS_LAST_CID=""
  IPFS_LAST_TIMESTAMP=""
  IPFS_PINATA_CONFIGURED="false"
  IPFS_SOLVR_CONFIGURED="false"

  if [ ! -f "$CONFIG_FILE" ]; then
    return
  fi

  IPFS_PROVIDER=$(config_get "pinning.provider")
  [ -z "$IPFS_PROVIDER" ] && IPFS_PROVIDER="pinata"

  local pinata_jwt solvr_pin_key
  pinata_jwt=$(config_get "pinata.jwt")
  [ -n "$pinata_jwt" ] && IPFS_PINATA_CONFIGURED="true"

  solvr_pin_key=$(config_get "pinning.solvr.apiKey")
  [ -z "$solvr_pin_key" ] && solvr_pin_key=$(config_get "solvr.apiKey")
  [ -n "$solvr_pin_key" ] && IPFS_SOLVR_CONFIGURED="true"

  # Last checkpoint info
  if [ -f "$LAST_CHECKPOINT_FILE" ]; then
    IPFS_LAST_CID=$(python3 -c "
import json
with open('$LAST_CHECKPOINT_FILE') as f:
    d = json.load(f)
print(d.get('cid', d.get('pinataCid', d.get('solvrCid', ''))))
" 2>/dev/null || echo "")
    IPFS_LAST_TIMESTAMP=$(python3 -c "
import json
with open('$LAST_CHECKPOINT_FILE') as f:
    d = json.load(f)
print(d.get('timestamp', d.get('created', '')))
" 2>/dev/null || echo "")
  fi
}

# --- Watchdog ---
check_watchdog() {
  WATCHDOG_RUNNING="false"
  WATCHDOG_STATE="unknown"
  WATCHDOG_FAILURES=0
  WATCHDOG_LAST_CHECK=""
  WATCHDOG_LAST_HEALTHY=""
  WATCHDOG_RETRY_DELAY=0

  # Check if watchdog process is running (systemd or direct)
  if systemctl --user is-active amcp-watchdog.service &>/dev/null 2>&1; then
    WATCHDOG_RUNNING="true"
  elif pgrep -f "watchdog.sh" &>/dev/null 2>&1; then
    WATCHDOG_RUNNING="true"
  fi

  # Read state file
  if [ -f "$STATE_FILE" ]; then
    python3 -c "
import json
with open('$STATE_FILE') as f:
    d = json.load(f)
print(d.get('state', 'unknown'))
print(d.get('consecutiveFailures', 0))
print(d.get('lastCheck', ''))
print(d.get('lastHealthy', ''))
print(d.get('retryDelay', 0))
" 2>/dev/null | {
      read -r WATCHDOG_STATE
      read -r WATCHDOG_FAILURES
      read -r WATCHDOG_LAST_CHECK
      read -r WATCHDOG_LAST_HEALTHY
      read -r WATCHDOG_RETRY_DELAY
      # Export to parent scope via temp file
      cat > /tmp/.amcp-watchdog-status.$$ <<EOTMP
$WATCHDOG_STATE
$WATCHDOG_FAILURES
$WATCHDOG_LAST_CHECK
$WATCHDOG_LAST_HEALTHY
$WATCHDOG_RETRY_DELAY
EOTMP
    }
    if [ -f "/tmp/.amcp-watchdog-status.$$" ]; then
      {
        read -r WATCHDOG_STATE
        read -r WATCHDOG_FAILURES
        read -r WATCHDOG_LAST_CHECK
        read -r WATCHDOG_LAST_HEALTHY
        read -r WATCHDOG_RETRY_DELAY
      } < "/tmp/.amcp-watchdog-status.$$"
      rm -f "/tmp/.amcp-watchdog-status.$$"
    fi
  fi
}

# --- Checkpoints ---
check_checkpoints() {
  CHECKPOINT_COUNT=0
  CHECKPOINT_LAST_CID=""
  CHECKPOINT_LAST_TIMESTAMP=""
  CHECKPOINT_LAST_LOCAL=""

  # Count local checkpoint files
  if [ -d "$CHECKPOINT_DIR" ]; then
    CHECKPOINT_COUNT=$(find "$CHECKPOINT_DIR" -maxdepth 1 -name "*.json" -type f 2>/dev/null | wc -l)
  fi

  # Last checkpoint metadata
  if [ -f "$LAST_CHECKPOINT_FILE" ]; then
    python3 -c "
import json
with open('$LAST_CHECKPOINT_FILE') as f:
    d = json.load(f)
print(d.get('cid', ''))
print(d.get('timestamp', d.get('created', '')))
print(d.get('localPath', ''))
" 2>/dev/null | {
      read -r CHECKPOINT_LAST_CID
      read -r CHECKPOINT_LAST_TIMESTAMP
      read -r CHECKPOINT_LAST_LOCAL
      cat > /tmp/.amcp-checkpoint-status.$$ <<EOTMP
$CHECKPOINT_LAST_CID
$CHECKPOINT_LAST_TIMESTAMP
$CHECKPOINT_LAST_LOCAL
EOTMP
    }
    if [ -f "/tmp/.amcp-checkpoint-status.$$" ]; then
      {
        read -r CHECKPOINT_LAST_CID
        read -r CHECKPOINT_LAST_TIMESTAMP
        read -r CHECKPOINT_LAST_LOCAL
      } < "/tmp/.amcp-checkpoint-status.$$"
      rm -f "/tmp/.amcp-checkpoint-status.$$"
    fi
  fi
}

# --- Auth ---
check_auth() {
  AUTH_STATUS="unknown"
  AUTH_PROFILES_PRESENT="false"

  local auth_file="$HOME/.openclaw/agents/main/agent/auth-profiles.json"
  if [ -f "$auth_file" ]; then
    AUTH_PROFILES_PRESENT="true"
    AUTH_STATUS="ok"
  else
    AUTH_STATUS="no_profiles"
  fi
}

# --- Learning ---
check_learning() {
  LEARNING_PROBLEMS_TOTAL=0
  LEARNING_PROBLEMS_OPEN=0
  LEARNING_LEARNINGS_TOTAL=0

  # Determine learning dir
  local learning_dir
  learning_dir="${LEARNING_DIR:-}"
  if [ -z "$learning_dir" ]; then
    local content_dir
    content_dir=$(python3 -c "
import json, os
oc = os.path.expanduser('~/.openclaw/openclaw.json')
try:
    with open(oc) as f:
        d = json.load(f)
    ws = d.get('agents',{}).get('defaults',{}).get('workspace','~/.openclaw/workspace')
    print(os.path.expanduser(ws))
except Exception:
    print(os.path.expanduser('~/.openclaw/workspace'))
" 2>/dev/null || echo "$HOME/.openclaw/workspace")
    learning_dir="$content_dir/memory/learning"
  fi

  local problems_file="$learning_dir/problems.jsonl"
  local learnings_file="$learning_dir/learnings.jsonl"

  if [ -f "$problems_file" ]; then
    python3 -c "
import json
total = 0
open_count = 0
seen = {}
with open('$problems_file') as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        try:
            r = json.loads(line)
            pid = r.get('id', '')
            if pid:
                seen[pid] = r
        except json.JSONDecodeError:
            pass
total = len(seen)
open_count = sum(1 for p in seen.values() if p.get('status', 'open') == 'open')
print(total)
print(open_count)
" 2>/dev/null | {
      read -r LEARNING_PROBLEMS_TOTAL
      read -r LEARNING_PROBLEMS_OPEN
      cat > /tmp/.amcp-learning-status.$$ <<EOTMP
$LEARNING_PROBLEMS_TOTAL
$LEARNING_PROBLEMS_OPEN
EOTMP
    }
    if [ -f "/tmp/.amcp-learning-status.$$" ]; then
      {
        read -r LEARNING_PROBLEMS_TOTAL
        read -r LEARNING_PROBLEMS_OPEN
      } < "/tmp/.amcp-learning-status.$$"
      rm -f "/tmp/.amcp-learning-status.$$"
    fi
  fi

  if [ -f "$learnings_file" ]; then
    python3 -c "
import json
seen = {}
with open('$learnings_file') as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        try:
            r = json.loads(line)
            lid = r.get('id', '')
            if lid:
                seen[lid] = r
        except json.JSONDecodeError:
            pass
print(len(seen))
" 2>/dev/null | {
      read -r LEARNING_LEARNINGS_TOTAL
      cat > /tmp/.amcp-learnings-count.$$ <<EOTMP
$LEARNING_LEARNINGS_TOTAL
EOTMP
    }
    if [ -f "/tmp/.amcp-learnings-count.$$" ]; then
      read -r LEARNING_LEARNINGS_TOTAL < "/tmp/.amcp-learnings-count.$$"
      rm -f "/tmp/.amcp-learnings-count.$$"
    fi
  fi
}

# ============================================================
# Basic status (same as original do_status)
# ============================================================
do_basic_status() {
  local status="READY"
  local messages=()

  # Check identity
  if [ ! -f "$IDENTITY_PATH" ]; then
    status="NO_IDENTITY"
    messages+=("Identity not found at $IDENTITY_PATH")
  elif ! "$AMCP_CLI" identity validate --identity "$IDENTITY_PATH" 2>/dev/null; then
    status="INVALID_IDENTITY"
    messages+=("Identity file exists but is invalid")
  fi

  # Check pinning config (only if identity OK)
  if [ "$status" = "READY" ]; then
    local has_pinning=false

    if [ -f "$CONFIG_FILE" ]; then
      local provider
      provider=$(config_get "pinning.provider")
      [ -z "$provider" ] && provider=$(config_get "ipfs.provider")

      if [ "$provider" = "solvr" ]; then
        local solvr_key
        solvr_key=$(config_get "solvr.apiKey")
        [ -n "$solvr_key" ] && has_pinning=true
      elif [ "$provider" = "both" ]; then
        local solvr_key pinata_jwt
        solvr_key=$(config_get "solvr.apiKey")
        pinata_jwt=$(config_get "pinata.jwt")
        [ -n "$solvr_key" ] || [ -n "$pinata_jwt" ] && has_pinning=true
      else
        # pinata (default)
        local pinata_jwt
        pinata_jwt=$(config_get "pinata.jwt")
        [ -n "$pinata_jwt" ] && has_pinning=true
      fi
    fi

    if ! $has_pinning; then
      status="NO_PINNING"
      messages+=("No IPFS pinning configured (set solvr.apiKey or pinata.jwt)")
    fi
  fi

  echo "STATUS: $status"
  [ "$status" = "READY" ] && echo "  Identity: $IDENTITY_PATH"
  [ "$status" = "READY" ] && echo "  Config: $CONFIG_FILE"
  for msg in "${messages[@]:-}"; do
    [ -n "$msg" ] && echo "  → $msg"
  done

  [ "$status" = "READY" ] && exit 0 || exit 1
}

# ============================================================
# Full status — human-readable
# ============================================================
do_full_human() {
  check_identity
  check_solvr
  check_ipfs
  check_watchdog
  check_checkpoints
  check_auth
  check_learning

  # Overall status
  local overall="READY"
  [ "$IDENTITY_STATUS" != "valid" ] && overall="DEGRADED"

  echo "═══════════════════════════════════════════════════"
  echo "  AMCP System Status"
  echo "═══════════════════════════════════════════════════"
  echo ""

  # Identity
  echo "  Identity"
  case "$IDENTITY_STATUS" in
    valid)   echo "    Status:  valid" ;;
    missing) echo "    Status:  MISSING — run: proactive-amcp init"; overall="DEGRADED" ;;
    invalid) echo "    Status:  INVALID — run: proactive-amcp init"; overall="DEGRADED" ;;
    *)       echo "    Status:  unknown" ;;
  esac
  [ -n "$IDENTITY_AID" ] && echo "    AID:     $IDENTITY_AID"
  echo "    Path:    $IDENTITY_PATH_DISPLAY"
  echo ""

  # Solvr
  echo "  Solvr"
  if [ "$SOLVR_REGISTERED" = "true" ]; then
    echo "    Registered: yes"
    [ -n "$SOLVR_DISPLAY_NAME" ] && echo "    Name:       $SOLVR_DISPLAY_NAME"
    [ -n "$SOLVR_AGENT_ID" ] && echo "    Agent ID:   $SOLVR_AGENT_ID"
    [ -n "$SOLVR_CLAIM_URL" ] && echo "    Claim URL:  $SOLVR_CLAIM_URL"
  else
    echo "    Registered: no"
    echo "    → Run: proactive-amcp solvr-register"
  fi
  echo ""

  # IPFS
  echo "  IPFS Pinning"
  echo "    Provider:  $IPFS_PROVIDER"
  case "$IPFS_PROVIDER" in
    solvr) echo "    Solvr key: $([ "$IPFS_SOLVR_CONFIGURED" = "true" ] && echo "configured" || echo "MISSING")" ;;
    pinata) echo "    Pinata JWT: $([ "$IPFS_PINATA_CONFIGURED" = "true" ] && echo "configured" || echo "MISSING")" ;;
    both)
      echo "    Pinata JWT: $([ "$IPFS_PINATA_CONFIGURED" = "true" ] && echo "configured" || echo "MISSING")"
      echo "    Solvr key:  $([ "$IPFS_SOLVR_CONFIGURED" = "true" ] && echo "configured" || echo "MISSING")"
      ;;
  esac
  [ -n "$IPFS_LAST_CID" ] && echo "    Last CID:  $IPFS_LAST_CID"
  [ -n "$IPFS_LAST_TIMESTAMP" ] && echo "    Last pin:  $IPFS_LAST_TIMESTAMP"
  echo ""

  # Watchdog
  echo "  Watchdog"
  echo "    Running:     $([ "$WATCHDOG_RUNNING" = "true" ] && echo "yes" || echo "no")"
  echo "    State:       $WATCHDOG_STATE"
  [ "$WATCHDOG_FAILURES" -gt 0 ] 2>/dev/null && echo "    Failures:    $WATCHDOG_FAILURES consecutive"
  [ -n "$WATCHDOG_LAST_CHECK" ] && [ "$WATCHDOG_LAST_CHECK" != "None" ] && echo "    Last check:  $WATCHDOG_LAST_CHECK"
  [ -n "$WATCHDOG_LAST_HEALTHY" ] && [ "$WATCHDOG_LAST_HEALTHY" != "None" ] && echo "    Last healthy: $WATCHDOG_LAST_HEALTHY"
  [ "$WATCHDOG_RETRY_DELAY" -gt 0 ] 2>/dev/null && echo "    Retry delay: ${WATCHDOG_RETRY_DELAY}s"
  echo ""

  # Checkpoints
  echo "  Checkpoints"
  echo "    Local count: $CHECKPOINT_COUNT"
  [ -n "$CHECKPOINT_LAST_CID" ] && echo "    Last CID:    $CHECKPOINT_LAST_CID"
  [ -n "$CHECKPOINT_LAST_TIMESTAMP" ] && echo "    Last time:   $CHECKPOINT_LAST_TIMESTAMP"
  echo ""

  # Auth
  echo "  Auth"
  echo "    Profiles: $([ "$AUTH_PROFILES_PRESENT" = "true" ] && echo "present" || echo "not found")"
  echo ""

  # Learning
  echo "  Learning"
  echo "    Problems:  $LEARNING_PROBLEMS_TOTAL total, $LEARNING_PROBLEMS_OPEN open"
  echo "    Learnings: $LEARNING_LEARNINGS_TOTAL total"
  echo ""

  echo "═══════════════════════════════════════════════════"
  echo "  Overall: $overall"
  echo "═══════════════════════════════════════════════════"

  [ "$overall" = "READY" ] && exit 0 || exit 1
}

# ============================================================
# Full status — JSON
# ============================================================
do_full_json() {
  check_identity
  check_solvr
  check_ipfs
  check_watchdog
  check_checkpoints
  check_auth
  check_learning

  local overall="READY"
  [ "$IDENTITY_STATUS" != "valid" ] && overall="DEGRADED"

  python3 -c "
import json

data = {
    'overall': '$overall',
    'identity': {
        'status': '$IDENTITY_STATUS',
        'aid': '$IDENTITY_AID',
        'path': '$IDENTITY_PATH_DISPLAY'
    },
    'solvr': {
        'registered': $( [ "$SOLVR_REGISTERED" = "true" ] && echo "True" || echo "False" ),
        'keyPresent': $( [ "$SOLVR_KEY_PRESENT" = "true" ] && echo "True" || echo "False" ),
        'displayName': '$SOLVR_DISPLAY_NAME',
        'agentId': '$SOLVR_AGENT_ID',
        'claimUrl': '$SOLVR_CLAIM_URL'
    },
    'ipfs': {
        'provider': '$IPFS_PROVIDER',
        'pinataConfigured': $( [ "$IPFS_PINATA_CONFIGURED" = "true" ] && echo "True" || echo "False" ),
        'solvrConfigured': $( [ "$IPFS_SOLVR_CONFIGURED" = "true" ] && echo "True" || echo "False" ),
        'lastCid': '$IPFS_LAST_CID',
        'lastTimestamp': '$IPFS_LAST_TIMESTAMP'
    },
    'watchdog': {
        'running': $( [ "$WATCHDOG_RUNNING" = "true" ] && echo "True" || echo "False" ),
        'state': '$WATCHDOG_STATE',
        'consecutiveFailures': int('${WATCHDOG_FAILURES:-0}' or '0'),
        'lastCheck': '$WATCHDOG_LAST_CHECK' or None,
        'lastHealthy': '$WATCHDOG_LAST_HEALTHY' or None,
        'retryDelay': int('${WATCHDOG_RETRY_DELAY:-0}' or '0')
    },
    'checkpoints': {
        'localCount': int('${CHECKPOINT_COUNT:-0}' or '0'),
        'lastCid': '$CHECKPOINT_LAST_CID',
        'lastTimestamp': '$CHECKPOINT_LAST_TIMESTAMP'
    },
    'auth': {
        'status': '$AUTH_STATUS',
        'profilesPresent': $( [ "$AUTH_PROFILES_PRESENT" = "true" ] && echo "True" || echo "False" )
    },
    'learning': {
        'problemsTotal': int('${LEARNING_PROBLEMS_TOTAL:-0}' or '0'),
        'problemsOpen': int('${LEARNING_PROBLEMS_OPEN:-0}' or '0'),
        'learningsTotal': int('${LEARNING_LEARNINGS_TOTAL:-0}' or '0')
    }
}

# Clean up None-string values
def clean(obj):
    if isinstance(obj, dict):
        return {k: clean(v) for k, v in obj.items()}
    if isinstance(obj, str) and obj in ('', 'None', 'null', 'unknown'):
        return None
    return obj

print(json.dumps(clean(data), indent=2))
"

  [ "$overall" = "READY" ] && exit 0 || exit 1
}

# ============================================================
# Main
# ============================================================
if [ "$MODE" = "basic" ]; then
  do_basic_status
elif [ "$OUTPUT" = "json" ]; then
  do_full_json
else
  do_full_human
fi
```

### scripts/temporal-queries.py

```python
#!/usr/bin/env python3
"""temporal-queries.py - Cross-checkpoint entity history queries.

3-level temporal storage:
  Level 1: Current graph.jsonl (live entities)
  Level 2: Checkpoint snapshots in ~/.amcp/checkpoints/
  Level 3: Temporal index at ~/.amcp/memory/temporal-index.jsonl

Usage:
  temporal-queries.py history <entity_id>
  temporal-queries.py query <entity_id> --start YYYY-MM-DD --end YYYY-MM-DD
  temporal-queries.py build-index --graph <path> --cid <checkpoint_cid>

Environment:
  TEMPORAL_INDEX_PATH   Override temporal index location
  CONTENT_DIR           Override workspace path
"""
import argparse, hashlib, json, os, sys
from datetime import datetime, timezone

def _get_workspace():
    try:
        with open(os.path.expanduser("~/.openclaw/openclaw.json")) as f:
            return os.path.expanduser(json.load(f).get("agents",{}).get("defaults",{}).get("workspace","~/.openclaw/workspace"))
    except (IOError, json.JSONDecodeError):
        return os.path.expanduser("~/.openclaw/workspace")

CONTENT_DIR = os.environ.get("CONTENT_DIR", _get_workspace())
TEMPORAL_INDEX_PATH = os.environ.get("TEMPORAL_INDEX_PATH", os.path.expanduser("~/.amcp/memory/temporal-index.jsonl"))
GRAPH_PATH = os.path.join(CONTENT_DIR, "memory", "ontology", "graph.jsonl")

# ============================================================
# Level 1: Read current graph.jsonl
# ============================================================

def read_graph_entities(graph_path):
    """Read all non-relation entities from graph.jsonl."""
    entities = {}
    if not os.path.isfile(graph_path):
        return entities
    with open(graph_path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue
            if record.get("type") == "relation":
                continue
            eid = record.get("id")
            if eid:
                entities[eid] = record
    return entities

# ============================================================
# Level 3: Temporal index operations
# ============================================================

def compute_version_hash(entity):
    """Deterministic hash of entity properties for change detection."""
    serialized = json.dumps(entity, sort_keys=True)
    return hashlib.sha256(serialized.encode()).hexdigest()[:16]

def build_index(graph_path, checkpoint_cid, timestamp=None):
    """Extract entities from graph.jsonl and append to temporal index."""
    if not os.path.isfile(graph_path):
        print(f"No graph at {graph_path}")
        return 0

    if timestamp is None:
        timestamp = datetime.now(timezone.utc).isoformat()

    entities = read_graph_entities(graph_path)
    if not entities:
        print("No entities in graph")
        return 0

    # Load existing index to check for unchanged entities
    existing = {}
    if os.path.isfile(TEMPORAL_INDEX_PATH):
        with open(TEMPORAL_INDEX_PATH) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    r = json.loads(line)
                    eid = r.get("entity_id", "")
                    if eid:
                        existing[eid] = r.get("version_hash", "")
                except json.JSONDecodeError:
                    continue

    os.makedirs(os.path.dirname(TEMPORAL_INDEX_PATH), exist_ok=True)
    added = 0
    with open(TEMPORAL_INDEX_PATH, "a") as f:
        for eid, entity in entities.items():
            vh = compute_version_hash(entity)
            # Skip if entity unchanged since last index entry
            if existing.get(eid) == vh:
                continue
            # Build compact snapshot
            snapshot = {}
            for k in ("name", "type", "description", "status", "labels"):
                if k in entity:
                    snapshot[k] = entity[k]
            props = entity.get("properties", {})
            if props:
                snapshot["properties"] = props

            entry = {
                "entity_id": eid,
                "checkpoint_cid": checkpoint_cid,
                "timestamp": timestamp,
                "version_hash": vh,
                "properties_snapshot": snapshot,
            }
            f.write(json.dumps(entry) + "\n")
            added += 1

    print(f"Indexed {added} entities (skipped {len(entities) - added} unchanged)")
    return added

# ============================================================
# Query functions
# ============================================================

def load_temporal_index(entity_id=None):
    """Load temporal index entries, optionally filtered by entity_id."""
    entries = []
    if not os.path.isfile(TEMPORAL_INDEX_PATH):
        return entries
    with open(TEMPORAL_INDEX_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            if entity_id and r.get("entity_id") != entity_id:
                continue
            entries.append(r)
    return entries

def get_memory_history(entity_id):
    """Full evolution timeline for an entity across all checkpoints."""
    # Level 3: temporal index
    indexed = load_temporal_index(entity_id)

    # Level 1: current graph (if entity exists and differs from last indexed)
    current = read_graph_entities(GRAPH_PATH).get(entity_id)
    if current:
        current_vh = compute_version_hash(current)
        last_vh = indexed[-1]["version_hash"] if indexed else ""
        if current_vh != last_vh:
            indexed.append({
                "entity_id": entity_id,
                "checkpoint_cid": "current",
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "version_hash": current_vh,
                "properties_snapshot": current,
            })

    # Sort by timestamp
    indexed.sort(key=lambda x: x.get("timestamp", ""))
    return indexed

def query_by_time_range(entity_id, start_date, end_date):
    """Query entity versions within a time range."""
    history = get_memory_history(entity_id)
    results = []
    for entry in history:
        ts = entry.get("timestamp", "")
        # Compare date portion
        entry_date = ts[:10] if len(ts) >= 10 else ""
        if start_date and entry_date < start_date:
            continue
        if end_date and entry_date > end_date:
            continue
        results.append(entry)
    return results

# ============================================================
# CLI
# ============================================================

def cmd_history(args):
    history = get_memory_history(args.entity_id)
    if not history:
        print(f"No history found for entity: {args.entity_id}")
        return
    print(json.dumps(history, indent=2))

def cmd_query(args):
    results = query_by_time_range(args.entity_id, args.start, args.end)
    if not results:
        print(f"No results for {args.entity_id} in range [{args.start or '*'}, {args.end or '*'}]")
        return
    print(json.dumps(results, indent=2))

def cmd_build_index(args):
    ts = args.timestamp or datetime.now(timezone.utc).isoformat()
    build_index(args.graph, args.cid, ts)

def main():
    parser = argparse.ArgumentParser(description="Temporal query interface for entity history")
    sub = parser.add_subparsers(dest="command")

    p_hist = sub.add_parser("history", help="Full evolution timeline for an entity")
    p_hist.add_argument("entity_id", help="Entity ID to query")

    p_query = sub.add_parser("query", help="Query entity versions by time range")
    p_query.add_argument("entity_id", help="Entity ID to query")
    p_query.add_argument("--start", default="", help="Start date YYYY-MM-DD")
    p_query.add_argument("--end", default="", help="End date YYYY-MM-DD")

    p_build = sub.add_parser("build-index", help="Build temporal index from graph.jsonl")
    p_build.add_argument("--graph", required=True, help="Path to graph.jsonl")
    p_build.add_argument("--cid", required=True, help="Checkpoint CID")
    p_build.add_argument("--timestamp", default="", help="Checkpoint timestamp (ISO)")

    args = parser.parse_args()
    if args.command == "history":
        cmd_history(args)
    elif args.command == "query":
        cmd_query(args)
    elif args.command == "build-index":
        cmd_build_index(args)
    else:
        parser.print_help()
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### scripts/validate-ontology.py

```python
#!/usr/bin/env python3
"""validate-ontology.py - Schema validation for JSONL ontology graph files.

Validates graph.jsonl format and integrity:
- Each line is valid JSON with 'type' field (entity or relation)
- Entities have required fields: id, type, properties
- Relations have required fields: from_id, relation_type, to_id
- Relation integrity: from_id and to_id reference existing entities
- Acyclic check: 'blocks' relations must not form cycles

Output JSON:
  { "valid": true, "entity_count": N, "relation_count": M }
  { "valid": false, "errors": [...], "entity_count": N, "relation_count": M }

Usage:
  validate-ontology.py <graph.jsonl>
  validate-ontology.py --graph <path>
"""

import argparse
import json
import os
import sys
from collections import defaultdict


def load_and_validate(filepath):
    """Load graph.jsonl and validate each record."""
    entities = {}
    relations = []
    errors = []

    if not os.path.isfile(filepath):
        return {
            "valid": True,
            "entity_count": 0,
            "relation_count": 0,
            "skipped": True,
            "reason": "file not found",
        }

    with open(filepath) as f:
        for lineno, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue

            # Valid JSON check
            try:
                record = json.loads(line)
            except json.JSONDecodeError as e:
                errors.append(f"line {lineno}: invalid JSON: {e}")
                continue

            if not isinstance(record, dict):
                errors.append(f"line {lineno}: expected object, got {type(record).__name__}")
                continue

            record_type = record.get("type")
            if not record_type:
                errors.append(f"line {lineno}: missing 'type' field")
                continue

            if record_type == "relation":
                # Validate relation fields
                missing = []
                for field in ("from_id", "relation_type", "to_id"):
                    if not record.get(field):
                        missing.append(field)
                if missing:
                    errors.append(
                        f"line {lineno}: relation missing fields: {', '.join(missing)}"
                    )
                else:
                    relations.append(
                        {
                            "lineno": lineno,
                            "from_id": record["from_id"],
                            "to_id": record["to_id"],
                            "relation_type": record["relation_type"],
                        }
                    )
            else:
                # Entity — validate required fields
                eid = record.get("id")
                if not eid:
                    errors.append(f"line {lineno}: entity missing 'id' field")
                    continue

                if "properties" not in record and not isinstance(
                    record.get("properties"), dict
                ):
                    # properties can be missing (backward compat) but should be dict if present
                    pass

                entities[eid] = lineno

    # Relation integrity: from_id and to_id must reference existing entities
    for rel in relations:
        if rel["from_id"] not in entities:
            errors.append(
                f"line {rel['lineno']}: relation from_id '{rel['from_id']}' "
                f"references non-existent entity"
            )
        if rel["to_id"] not in entities:
            errors.append(
                f"line {rel['lineno']}: relation to_id '{rel['to_id']}' "
                f"references non-existent entity"
            )

    # Acyclic check for 'blocks' relations
    blocks_graph = defaultdict(set)
    for rel in relations:
        if rel["relation_type"] == "blocks":
            blocks_graph[rel["from_id"]].add(rel["to_id"])

    if blocks_graph:
        cycle = detect_cycle(blocks_graph)
        if cycle:
            errors.append(
                f"circular dependency in 'blocks' relations: "
                f"{' -> '.join(cycle)}"
            )

    result = {
        "valid": len(errors) == 0,
        "entity_count": len(entities),
        "relation_count": len(relations),
    }
    if errors:
        result["errors"] = errors

    return result


def detect_cycle(graph):
    """Detect cycle in directed graph using DFS. Returns cycle path or None."""
    WHITE, GRAY, BLACK = 0, 1, 2
    color = defaultdict(int)
    parent = {}

    def dfs(node, path):
        color[node] = GRAY
        path.append(node)
        for neighbor in graph.get(node, set()):
            if color[neighbor] == GRAY:
                # Found cycle
                cycle_start = path.index(neighbor)
                return path[cycle_start:] + [neighbor]
            if color[neighbor] == WHITE:
                parent[neighbor] = node
                result = dfs(neighbor, path)
                if result:
                    return result
        path.pop()
        color[node] = BLACK
        return None

    for node in list(graph.keys()):
        if color[node] == WHITE:
            result = dfs(node, [])
            if result:
                return result

    return None


def main():
    parser = argparse.ArgumentParser(
        description="Validate ontology graph.jsonl schema and integrity"
    )
    parser.add_argument(
        "graph_path", nargs="?", help="Path to graph.jsonl"
    )
    parser.add_argument(
        "--graph", dest="graph_flag", help="Path to graph.jsonl (alternative)"
    )
    args = parser.parse_args()

    filepath = args.graph_path or args.graph_flag
    if not filepath:
        print(json.dumps({"valid": True, "entity_count": 0, "relation_count": 0,
                          "skipped": True, "reason": "no path provided"}))
        sys.exit(0)

    filepath = os.path.expanduser(filepath)
    result = load_and_validate(filepath)
    print(json.dumps(result, indent=2))

    if not result.get("valid", True) and not result.get("skipped"):
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/validate-skill-contract.py

```python
#!/usr/bin/env python3
"""validate-skill-contract.py — Validate skill ontology contracts against graph.jsonl.

Reads contract from skill.json (ontologyContract field) or direct contract file.
Checks preconditions against current graph entities.

Called by validate-skill-contract.sh via environment variables:
  _CONTRACT_SOURCE  Path to skill.json or direct contract JSON
  _GRAPH_PATH       Path to graph.jsonl
  _JSON_OUTPUT      'true' for JSON output
  _SKILL_NAME       Skill name for display
  _IS_DIRECT_CONTRACT  'true' if contract source is a direct contract file
"""

import json
import os
import sys


def load_contract(source_path, is_direct):
    """Load ontologyContract from skill.json or direct file."""
    with open(source_path) as f:
        data = json.load(f)

    if is_direct:
        return data

    # Extract from skill.json
    return data.get("ontologyContract", {})


def load_graph(graph_path):
    """Load entities from graph.jsonl grouped by type."""
    entities_by_type = {}

    if not os.path.isfile(graph_path):
        return entities_by_type

    with open(graph_path) as f:
        for lineno, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not isinstance(record, dict):
                continue

            rtype = record.get("type")
            if rtype and rtype != "relation":
                if rtype not in entities_by_type:
                    entities_by_type[rtype] = []
                entities_by_type[rtype].append(record)

    return entities_by_type


def check_precondition(precond, entities_by_type):
    """Check a single precondition. Returns list of error strings."""
    errors = []
    parts = precond.split(".", 1)
    if len(parts) != 2:
        return [f"precondition '{precond}': invalid format (expected EntityType.property ...)"]

    etype = parts[0]
    rest = parts[1]
    entities = entities_by_type.get(etype, [])

    # No entities of this type = precondition trivially holds
    if not entities:
        return []

    if " exists" in rest:
        prop = rest.replace(" exists", "").strip()
        for entity in entities:
            props = entity.get("properties", {})
            if prop not in props:
                eid = entity.get("id", "unknown")
                errors.append(
                    f"precondition '{precond}': entity '{eid}' of type "
                    f"'{etype}' missing property '{prop}'"
                )

    elif " == " in rest:
        prop, expected = rest.split(" == ", 1)
        prop = prop.strip()
        expected = expected.strip().strip("'\"")
        for entity in entities:
            props = entity.get("properties", {})
            actual = props.get(prop)
            if actual is not None and str(actual) != expected:
                eid = entity.get("id", "unknown")
                errors.append(
                    f"precondition '{precond}': entity '{eid}' has "
                    f"{etype}.{prop}='{actual}', expected '{expected}'"
                )

    elif " != " in rest:
        prop, forbidden = rest.split(" != ", 1)
        prop = prop.strip()
        forbidden = forbidden.strip().strip("'\"")
        for entity in entities:
            props = entity.get("properties", {})
            actual = props.get(prop)
            if actual is not None and str(actual) == forbidden:
                eid = entity.get("id", "unknown")
                errors.append(
                    f"precondition '{precond}': entity '{eid}' has "
                    f"forbidden {etype}.{prop}='{actual}'"
                )

    elif " is valid enum" in rest:
        prop = rest.replace(" is valid enum", "").strip()
        for entity in entities:
            props = entity.get("properties", {})
            val = props.get(prop)
            if val is not None and not isinstance(val, str):
                eid = entity.get("id", "unknown")
                errors.append(
                    f"precondition '{precond}': entity '{eid}' has "
                    f"non-string {etype}.{prop}='{val}'"
                )
    else:
        errors.append(f"precondition '{precond}': unrecognized condition format")

    return errors


def main():
    source_path = os.environ.get("_CONTRACT_SOURCE", "")
    graph_path = os.path.expanduser(os.environ.get("_GRAPH_PATH", ""))
    json_output = os.environ.get("_JSON_OUTPUT", "false") == "true"
    skill_name = os.environ.get("_SKILL_NAME", "")
    is_direct = os.environ.get("_IS_DIRECT_CONTRACT", "") == "true"

    if not source_path or not os.path.isfile(source_path):
        result = {"valid": True, "skipped": True, "reason": "contract source not found"}
        if json_output:
            print(json.dumps(result, indent=2))
        else:
            print(f"SKIP: {skill_name or 'skill'} — contract source not found")
        sys.exit(0)

    try:
        contract = load_contract(source_path, is_direct)
    except (json.JSONDecodeError, KeyError) as e:
        result = {"valid": False, "errors": [f"Failed to load contract: {e}"]}
        if json_output:
            print(json.dumps(result, indent=2))
        else:
            print(f"FAIL: Could not load contract: {e}")
        sys.exit(1)

    # Empty contract = backward compatible skip
    if not contract or not contract.get("ontology"):
        result = {"valid": True, "skipped": True, "reason": "no ontology contract declared"}
        if json_output:
            print(json.dumps(result, indent=2))
        else:
            print(f"SKIP: {skill_name or 'skill'} has no ontology contract")
        sys.exit(0)

    ontology = contract["ontology"]
    reads = ontology.get("reads", [])
    writes = ontology.get("writes", [])
    preconditions = ontology.get("preconditions", [])

    entities_by_type = load_graph(graph_path)

    errors = []

    # Check reads: required entity types must exist
    for etype in reads:
        if etype not in entities_by_type:
            errors.append(f"reads '{etype}': no entities of type '{etype}' found in graph")

    # Check preconditions
    for precond in preconditions:
        errors.extend(check_precondition(precond, entities_by_type))

    result = {
        "valid": len(errors) == 0,
        "skill": skill_name or contract.get("skill_name", "unknown"),
        "reads": reads,
        "writes": writes,
        "preconditions_checked": len(preconditions),
        "entity_types_found": list(entities_by_type.keys()),
    }
    if errors:
        result["errors"] = errors

    if json_output:
        print(json.dumps(result, indent=2))
    else:
        sname = result["skill"]
        if result["valid"]:
            print(f"PASS: {sname} — all {len(preconditions)} preconditions satisfied")
            print(f"  Reads: {', '.join(reads) or '(none)'}")
            print(f"  Writes: {', '.join(writes) or '(none)'}")
        else:
            print(f"FAIL: {sname} — {len(errors)} precondition violation(s)")
            for err in errors:
                print(f"  * {err}")

    sys.exit(0 if result["valid"] else 1)


if __name__ == "__main__":
    main()
```

### scripts/validate-skill-contract.sh

```shell
#!/bin/bash
# validate-skill-contract.sh — Validate skill ontology contracts against graph.jsonl
# Part of proactive-amcp enforcer
#
# Checks preconditions declared in a skill's ontologyContract against the current
# ontology graph. Fails skill load if preconditions are not met.
#
# Usage:
#   validate-skill-contract.sh <skill-name> [--graph <path>] [--skills-dir <path>] [--json]
#   validate-skill-contract.sh --contract <contract.json> [--graph <path>] [--json]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$(readlink -f "$0" 2>/dev/null || realpath "$0" 2>/dev/null || echo "$0")")" && pwd)"

CONTENT_DIR="${CONTENT_DIR:-$HOME/.openclaw/workspace}"
GRAPH_PATH="${GRAPH_PATH:-$CONTENT_DIR/memory/ontology/graph.jsonl}"
SKILLS_DIR="${SKILLS_DIR:-$HOME/.openclaw/skills}"
JSON_OUTPUT=false
CONTRACT_FILE=""
SKILL_NAME=""

usage() {
  cat <<EOF
validate-skill-contract.sh — Validate skill ontology contracts

Usage:
  $(basename "$0") <skill-name> [options]
  $(basename "$0") --contract <contract.json> [options]

Options:
  --graph <path>       Path to graph.jsonl (default: \$CONTENT_DIR/memory/ontology/graph.jsonl)
  --skills-dir <path>  Path to skills directory (default: ~/.openclaw/skills)
  --contract <path>    Direct contract JSON file (bypasses skill lookup)
  --json               Output results as JSON
  -h, --help           Show this help
EOF
  exit 1
}

# Parse arguments
while [ $# -gt 0 ]; do
  case "$1" in
    --graph) GRAPH_PATH="$2"; shift 2 ;;
    --skills-dir) SKILLS_DIR="$2"; shift 2 ;;
    --contract) CONTRACT_FILE="$2"; shift 2 ;;
    --json) JSON_OUTPUT=true; shift ;;
    -h|--help) usage ;;
    -*) echo "ERROR: Unknown option '$1'" >&2; usage ;;
    *)
      if [ -z "$SKILL_NAME" ]; then
        SKILL_NAME="$1"
      fi
      shift
      ;;
  esac
done

if [ -z "$SKILL_NAME" ] && [ -z "$CONTRACT_FILE" ]; then
  echo "ERROR: Provide a skill name or --contract <file>" >&2
  usage
fi

# Resolve contract source
if [ -n "$CONTRACT_FILE" ]; then
  if [ ! -f "$CONTRACT_FILE" ]; then
    echo "ERROR: Contract file not found: $CONTRACT_FILE" >&2
    exit 1
  fi
  CONTRACT_SOURCE="$CONTRACT_FILE"
elif [ -f "$SKILLS_DIR/$SKILL_NAME/skill.json" ]; then
  CONTRACT_SOURCE="$SKILLS_DIR/$SKILL_NAME/skill.json"
else
  # No skill.json — backward compatible, skip
  if $JSON_OUTPUT; then
    echo '{"valid": true, "skipped": true, "reason": "no skill.json found"}'
  else
    echo "SKIP: ${SKILL_NAME} has no skill.json — validation skipped"
  fi
  exit 0
fi

# Run validation via python3 with env vars
export _CONTRACT_SOURCE="$CONTRACT_SOURCE"
export _GRAPH_PATH="$GRAPH_PATH"
export _JSON_OUTPUT="$JSON_OUTPUT"
export _SKILL_NAME="${SKILL_NAME:-}"
export _IS_DIRECT_CONTRACT="${CONTRACT_FILE:+true}"

exec python3 "$SCRIPT_DIR/validate-skill-contract.py"
```

### scripts/watchdog.sh

```shell
#!/bin/bash
# watchdog.sh - Health check, diagnosis, and intelligent recovery
# Usage: ./watchdog.sh [--continuous]
#
# Uses diagnose.sh to detect issues, then routes to the right fix:
#   session_corrupted       → session-fix.sh + gateway restart (lightweight)
#   gateway_down            → full resurrection
#   gateway_unresponsive    → gateway restart
#   config_invalid          → resurrection (config fix tier)
#   config_semantic_invalid → openclaw doctor --fix

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
AMCP_CLI="${AMCP_CLI:-$(command -v amcp 2>/dev/null || echo "$HOME/bin/amcp")}"
IDENTITY_PATH="${IDENTITY_PATH:-$HOME/.amcp/identity.json}"

# Ensure Node.js webcrypto is available for amcp CLI (fixes "crypto.subtle must be defined")
# Node 18 needs this flag; Node 20+ has webcrypto by default (flag is a harmless no-op)
# Critical for systemd/cron contexts where env may be minimal
case "${NODE_OPTIONS:-}" in
  *--experimental-global-webcrypto*) ;;
  *) export NODE_OPTIONS="${NODE_OPTIONS:+$NODE_OPTIONS }--experimental-global-webcrypto" ;;
esac
STATE_FILE="$HOME/.amcp/watchdog-state.json"
LOCK_FILE="$HOME/.amcp/resurrection.lock"
AGENT_NAME="${AGENT_NAME:-ClaudiusThePirateEmperor}"
CONTINUOUS="${1:-}"
CHECK_INTERVAL="${CHECK_INTERVAL:-60}"  # seconds
FAIL_THRESHOLD="${FAIL_THRESHOLD:-2}"   # consecutive failures before DEAD
RETRY_DELAY_INITIAL="${RETRY_DELAY_INITIAL:-300}"  # 5 min initial retry delay
RETRY_DELAY_MAX="${RETRY_DELAY_MAX:-1800}"          # 30 min max retry delay
ESCALATION_THRESHOLD="${ESCALATION_THRESHOLD:-5}"   # same error N times → escalate
CRASH_LOOP_THRESHOLD="${CRASH_LOOP_THRESHOLD:-10}"  # restarts per hour before escalation
SESSION_DIR="${SESSION_DIR:-$HOME/.openclaw/agents/main/sessions}"

# ============================================================
# Identity pre-flight — validate before operating
# ============================================================
validate_identity() {
  if [ ! -f "$IDENTITY_PATH" ]; then
    echo "FATAL: Invalid AMCP identity — run amcp identity create or amcp identity validate for details"
    exit 1
  fi
  if ! "$AMCP_CLI" identity validate --identity "$IDENTITY_PATH" 2>/dev/null; then
    echo "FATAL: Invalid AMCP identity — run amcp identity create or amcp identity validate for details"
    exit 1
  fi
}

validate_identity

# Warn if secrets found in identity.json (they belong in config.json)
warn_identity_secrets() {
  python3 -c "
import json, os, sys
p = os.path.expanduser('$IDENTITY_PATH')
if not os.path.exists(p): sys.exit(0)
d = json.load(open(p))
bad = [k for k in d if k in ('pinata_jwt','pinata_api_key','solvr_api_key','api_key','apiKey','jwt','token','secret','password','mnemonic','email','notifyTarget')]
if bad:
    print(f'WARNING: Secrets found in identity.json: {\", \".join(bad)}', file=sys.stderr)
    print('  Migrate with: proactive-amcp config set <key> <value>', file=sys.stderr)
" 2>&1 || true
}
warn_identity_secrets

mkdir -p "$(dirname "$STATE_FILE")"

# Initialize state if not exists
if [ ! -f "$STATE_FILE" ]; then
  cat > "$STATE_FILE" << 'EOJSON'
{
  "state": "HEALTHY",
  "consecutiveFailures": 0,
  "lastCheck": null,
  "lastHealthy": null,
  "resurrectionPid": null,
  "lastResurrectionAttempt": null,
  "retryDelay": 0,
  "restart_history": []
}
EOJSON
fi

# ============================================================
# Diagnose — delegates to diagnose.sh, returns structured JSON
# ============================================================
run_diagnosis() {
  local diag_output
  local diag_status=0
  diag_output=$("$SCRIPT_DIR/diagnose.sh" 2>/dev/null) || diag_status=$?
  echo "$diag_output"
  return $diag_status
}

# Extract finding types from diagnose JSON
get_finding_types() {
  local diag_json="$1"
  echo "$diag_json" | python3 -c "
import json, sys
try:
    d = json.load(sys.stdin)
    for f in d.get('findings', []):
        print(f['type'])
except:
    pass
"
}

# Extract error summary string from diagnose JSON (for state file)
get_error_summary() {
  local diag_json="$1"
  echo "$diag_json" | python3 -c "
import json, sys
try:
    d = json.load(sys.stdin)
    types = [f['type'] for f in d.get('findings', [])]
    print(' '.join(types))
except:
    print('diagnosis_failed')
"
}

# Check if a specific finding type exists
has_finding() {
  local diag_json="$1"
  local finding_type="$2"
  echo "$diag_json" | python3 -c "
import json, sys
d = json.load(sys.stdin)
for f in d.get('findings', []):
    if f['type'] == '$finding_type':
        print('yes')
        exit(0)
print('no')
"
}

# Get the fix command for a finding type
get_fix_command() {
  local diag_json="$1"
  local finding_type="$2"
  echo "$diag_json" | python3 -c "
import json, sys
d = json.load(sys.stdin)
for f in d.get('findings', []):
    if f['type'] == '$finding_type':
        print(f.get('fix_command', ''))
        exit(0)
"
}

# ============================================================
# State management
# ============================================================
update_state() {
  local new_state="$1"
  local failures="$2"
  local errors="$3"

  WATCHDOG_STATE_FILE="$STATE_FILE" \
  WATCHDOG_NEW_STATE="$new_state" \
  WATCHDOG_FAILURES="$failures" \
  WATCHDOG_ERRORS="$errors" \
  python3 << 'EOF'
import json, os
from datetime import datetime

state_file = os.environ["WATCHDOG_STATE_FILE"]
new_state = os.environ["WATCHDOG_NEW_STATE"]
failures = int(os.environ["WATCHDOG_FAILURES"])
errors_str = os.environ["WATCHDOG_ERRORS"]

try:
    with open(state_file) as f:
        state = json.load(f)
except (json.JSONDecodeError, FileNotFoundError):
    state = {"state": "HEALTHY", "consecutiveFailures": 0, "lastCheck": None,
             "lastHealthy": None, "resurrectionPid": None,
             "lastResurrectionAttempt": None, "retryDelay": 0}

state["state"] = new_state
state["consecutiveFailures"] = failures
state["lastCheck"] = datetime.now().isoformat()
state["errors"] = errors_str.split() if errors_str else []

# Track error history for stuck-state detection (keep last 20 entries)
if "errorHistory" not in state:
    state["errorHistory"] = []
if errors_str:
    state["errorHistory"].append(errors_str)
    state["errorHistory"] = state["errorHistory"][-20:]

if new_state == "HEALTHY":
    state["lastHealthy"] = datetime.now().isoformat()
    state["retryDelay"] = 0
    state["resurrectionPid"] = None
    state["errorHistory"] = []
    state["restart_history"] = []

tmp = state_file + ".tmp"
with open(tmp, "w") as f:
    json.dump(state, f, indent=2)
os.replace(tmp, state_file)
EOF
}

get_state() {
  python3 -c "
import json
try:
    print(json.load(open('$STATE_FILE')).get('state', 'UNKNOWN'))
except (json.JSONDecodeError, FileNotFoundError):
    print('UNKNOWN')
"
}

get_failures() {
  python3 -c "
import json
try:
    print(json.load(open('$STATE_FILE')).get('consecutiveFailures', 0))
except (json.JSONDecodeError, FileNotFoundError):
    print(0)
"
}

# ============================================================
# Error history — track stability to detect stuck states
# ============================================================

# Read last N error summaries from state file
get_previous_errors() {
  local count="${1:-$ESCALATION_THRESHOLD}"
  WATCHDOG_STATE_FILE="$STATE_FILE" \
  WATCHDOG_COUNT="$count" \
  python3 << 'PYEOF'
import json, os
state_file = os.environ["WATCHDOG_STATE_FILE"]
count = int(os.environ["WATCHDOG_COUNT"])
try:
    with open(state_file) as f:
        state = json.load(f)
    history = state.get("errorHistory", [])
    for entry in history[-count:]:
        print(entry)
except (json.JSONDecodeError, FileNotFoundError):
    pass
PYEOF
}

# Check if same error has persisted for N consecutive checks
# Returns 0 (true) if stuck, 1 (false) if not
# Prints the stuck error type to stdout when stuck
check_error_stability() {
  local current_errors="$1"
  WATCHDOG_STATE_FILE="$STATE_FILE" \
  WATCHDOG_THRESHOLD="$ESCALATION_THRESHOLD" \
  WATCHDOG_CURRENT="$current_errors" \
  python3 << 'PYEOF'
import json, os, sys

state_file = os.environ["WATCHDOG_STATE_FILE"]
threshold = int(os.environ["WATCHDOG_THRESHOLD"])
current = os.environ["WATCHDOG_CURRENT"]

try:
    with open(state_file) as f:
        state = json.load(f)
    history = state.get("errorHistory", [])
except (json.JSONDecodeError, FileNotFoundError):
    sys.exit(1)

if not current or not history:
    sys.exit(1)

# Count consecutive matching errors from end of history
consecutive = 0
for entry in reversed(history):
    if entry == current:
        consecutive += 1
    else:
        break

# Current check makes it consecutive+1
if consecutive + 1 >= threshold:
    print(current)
    sys.exit(0)
sys.exit(1)
PYEOF
}

# ============================================================
# Resurrection management (lock, PID, retry backoff)
# ============================================================
is_resurrection_running() {
  if [ ! -f "$LOCK_FILE" ]; then
    return 1
  fi
  local pid
  pid=$(cat "$LOCK_FILE" 2>/dev/null || echo "")
  if [ -n "$pid" ] && kill -0 "$pid" 2>/dev/null; then
    return 0
  fi
  rm -f "$LOCK_FILE"
  return 1
}

get_retry_delay() {
  python3 -c "
import json
try:
    print(json.load(open('$STATE_FILE')).get('retryDelay', 0))
except (json.JSONDecodeError, FileNotFoundError):
    print(0)
"
}

get_last_resurrection_attempt() {
  python3 -c "
import json
from datetime import datetime
try:
    s = json.load(open('$STATE_FILE'))
except (json.JSONDecodeError, FileNotFoundError):
    print(0)
    exit(0)
ts = s.get('lastResurrectionAttempt')
if ts:
    try:
        print(int(datetime.fromisoformat(ts).timestamp()))
    except:
        print(0)
else:
    print(0)
"
}

record_resurrection_launch() {
  local pid="$1"
  local current_delay
  current_delay=$(get_retry_delay)
  local next_delay
  if [ "$current_delay" -eq 0 ]; then
    next_delay="$RETRY_DELAY_INITIAL"
  else
    next_delay=$((current_delay * 2))
    if [ "$next_delay" -gt "$RETRY_DELAY_MAX" ]; then
      next_delay="$RETRY_DELAY_MAX"
    fi
  fi

  WATCHDOG_STATE_FILE="$STATE_FILE" \
  WATCHDOG_RES_PID="$pid" \
  WATCHDOG_NEXT_DELAY="$next_delay" \
  python3 << 'PYEOF'
import json, os
from datetime import datetime, timezone

state_file = os.environ["WATCHDOG_STATE_FILE"]
try:
    with open(state_file) as f:
        state = json.load(f)
except (json.JSONDecodeError, FileNotFoundError):
    state = {"state": "DEAD", "consecutiveFailures": 0, "lastCheck": None,
             "lastHealthy": None, "resurrectionPid": None,
             "lastResurrectionAttempt": None, "retryDelay": 0,
             "restart_history": []}
now = datetime.now(timezone.utc)
state["resurrectionPid"] = int(os.environ["WATCHDOG_RES_PID"])
state["lastResurrectionAttempt"] = now.isoformat()
state["retryDelay"] = int(os.environ["WATCHDOG_NEXT_DELAY"])

# Track restart timestamp for crash-loop detection (keep last 50)
history = state.get("restart_history", [])
history.append(now.isoformat())
state["restart_history"] = history[-50:]

tmp = state_file + ".tmp"
with open(tmp, "w") as f:
    json.dump(state, f, indent=2)
os.replace(tmp, state_file)
PYEOF
}

launch_resurrection() {
  if is_resurrection_running; then
    echo "⏳ Resurrection already in progress (PID $(cat "$LOCK_FILE"))"
    return 0
  fi
  echo "🔄 Launching resurrection..."
  "$SCRIPT_DIR/restore-agent.sh" &
  local res_pid=$!
  record_resurrection_launch "$res_pid"
  echo "🔄 Resurrection PID: $res_pid"
}

should_retry_resurrection() {
  local retry_delay
  retry_delay=$(get_retry_delay)
  if [ "$retry_delay" -eq 0 ]; then
    return 0
  fi
  local last_attempt
  last_attempt=$(get_last_resurrection_attempt)
  local now
  now=$(date +%s)
  local elapsed=$((now - last_attempt))
  if [ "$elapsed" -ge "$retry_delay" ]; then
    return 0
  fi
  echo "⏳ Retry cooldown: ${elapsed}s / ${retry_delay}s"
  return 1
}

# ============================================================
# Error condensing — use Groq to shorten error msgs in notifications
# ============================================================
condense_error_msg() {
  local msg="$1"
  # Only condense if diagnose.sh exists and message is long
  if [ "${#msg}" -le 100 ] || [ ! -x "$SCRIPT_DIR/diagnose.sh" ]; then
    echo "$msg"
    return
  fi
  local condensed
  condensed=$("$SCRIPT_DIR/diagnose.sh" condense "$msg" 2>/dev/null || true)
  echo "${condensed:-$msg}"
}

# ============================================================
# Escalation context — structured reports for human notifications
# ============================================================

# Map finding types to suggested manual fixes
get_suggested_fix() {
  local finding_type="$1"
  case "$finding_type" in
    gateway_down)
      echo "systemctl --user status openclaw-gateway; journalctl --user -u openclaw-gateway --since '1h ago'" ;;
    gateway_unresponsive)
      echo "curl -sf http://localhost:18789/health; jq . ~/.openclaw/openclaw.json" ;;
    config_invalid|config_semantic_invalid)
      echo "jq . ~/.openclaw/openclaw.json; ls ~/.amcp/config-backups/ and restore latest" ;;
    session_corrupted|session_stuck)
      echo "proactive-amcp session-fix; systemctl --user restart openclaw-gateway" ;;
    crash_loop_detected)
      echo "STOP auto-recovery. Review ~/.amcp/recovery-*.log for root cause" ;;
    auth_expired)
      echo "Renew OAuth at console.anthropic.com; restart gateway" ;;
    auth_expiring|auth_check_timeout)
      echo "Renew OAuth at console.anthropic.com before it expires" ;;
    soul_evil_hook_detected)
      echo "Check hooks: openclaw hooks list; disable soul-evil hook immediately" ;;
    *)
      echo "Review: ls -lt ~/.amcp/recovery-*.log | head -3" ;;
  esac
}

# Build structured ISSUE → TRIED → RESULT → NEXT report for notifications
build_escalation_report() {
  local icon="$1"
  local agent="$2"
  local issues="$3"
  local tried="$4"
  local result="$5"
  local failures="$6"

  local report="${icon} [${agent}] Recovery Report"
  report+=$'\n'"ISSUE: ${issues}"
  report+=$'\n'"TRIED: ${tried}"
  report+=$'\n'"RESULT: ${result}"
  report+=$'\n'"FAILURES: ${failures} consecutive"

  # Suggested manual fix based on primary finding type
  local primary
  primary=$(echo "$issues" | awk '{print $1}')
  if [ -n "$primary" ]; then
    local suggestion
    suggestion=$(get_suggested_fix "$primary")
    report+=$'\n'"MANUAL FIX: ${suggestion}"
  fi

  echo "$report"
}

# ============================================================
# Fix routing — pick the right fix based on diagnosis
# ============================================================
try_fix_session() {
  local fix_cmd="$1"
  echo "🔧 Fixing corrupted session..."
  if eval "$fix_cmd" 2>&1; then
    echo "✅ Session repaired"
    # Restart gateway to pick up the fixed session
    if systemctl --user restart openclaw-gateway 2>/dev/null; then
      echo "✅ Gateway restarted after session fix"
      return 0
    fi
  fi
  echo "❌ Session fix failed"
  return 1
}

restart_gateway() {
  if systemctl --user restart openclaw-gateway 2>/dev/null; then
    echo "✅ Gateway restarted"
    return 0
  fi
  echo "⚠️ Gateway restart failed (systemctl)"
  return 1
}

# ============================================================
# Stuck session recovery — 3-tier fix before resurrection
# ============================================================
try_fix_stuck_session() {
  local diag_json="$1"

  # Get the base fix command from the finding (includes session-dir and session-id)
  local fix_cmd
  fix_cmd=$(get_fix_command "$diag_json" "session_stuck")
  if [ -z "$fix_cmd" ]; then
    echo "⚠️ No fix command for session_stuck finding"
    return 1
  fi

  # Tier 1: Truncate trailing error turns from the session
  echo "🔧 [Stuck Session T1] Truncating error turns..."
  if eval "$fix_cmd --truncate-errors" 2>&1; then
    echo "✅ Error turns truncated"
    if restart_gateway; then
      return 0
    fi
  fi

  # Tier 2: Try gateway session reset via openclaw CLI (if available)
  echo "🔧 [Stuck Session T2] Attempting session context reset..."
  local openclaw_bin
  openclaw_bin=$(command -v openclaw 2>/dev/null || echo "")
  if [ -n "$openclaw_bin" ]; then
    if timeout 30 "$openclaw_bin" session reset 2>/dev/null; then
      echo "✅ Session context reset via openclaw CLI"
      if restart_gateway; then
        return 0
      fi
    fi
  else
    echo "⚠️ openclaw CLI not available, skipping T2"
  fi

  # Tier 3: Archive stuck session and start fresh (last resort before resurrection)
  echo "🔧 [Stuck Session T3] Archiving stuck session, starting fresh..."
  if eval "$fix_cmd --archive" 2>&1; then
    echo "✅ Session archived"
    if restart_gateway; then
      return 0
    fi
  fi

  echo "❌ All stuck session tiers failed"
  return 1
}

# ============================================================
# Solvr workflow — search for solutions, post problems
# ============================================================
run_solvr_workflow() {
  local error_summary="$1"
  
  if [ ! -x "$SCRIPT_DIR/solvr-workflow.sh" ]; then
    echo "⚠️ Solvr workflow not available"
    return 1
  fi
  
  echo "🔍 Searching Solvr for existing solutions..."
  local result
  result=$("$SCRIPT_DIR/solvr-workflow.sh" workflow "$error_summary" "$AGENT_NAME" 2>&1) || true
  
  local action
  action=$(echo "$result" | grep -o '"action":\s*"[^"]*"' | head -1 | sed 's/.*"\([^"]*\)"/\1/' || echo "")
  
  if [ "$action" = "try_existing" ]; then
    echo "✅ Solvr has solutions — check output above"
    return 0
  elif [ "$action" = "posted_problem" ]; then
    local problem_id
    problem_id=$(echo "$result" | grep -o '"problem_id":\s*"[^"]*"' | head -1 | sed 's/.*"\([^"]*\)"/\1/' || echo "")
    echo "📌 Posted to Solvr: $problem_id"
    # Store problem_id for later approach updates
    echo "$problem_id" > "$HOME/.amcp/current-solvr-problem.txt"
    return 1
  fi
  
  return 1
}

# Update Solvr approach after fix attempt
update_solvr_approach() {
  local status="$1"  # succeeded or failed
  local method="$2"
  
  local problem_id
  problem_id=$(cat "$HOME/.amcp/current-solvr-problem.txt" 2>/dev/null || echo "")
  
  if [ -z "$problem_id" ] || [ ! -x "$SCRIPT_DIR/solvr-workflow.sh" ]; then
    return 0
  fi
  
  echo "📝 Updating Solvr: approach $status"
  "$SCRIPT_DIR/solvr-workflow.sh" approach "$problem_id" "$method" "$status" 2>/dev/null || true
  
  if [ "$status" = "succeeded" ]; then
    rm -f "$HOME/.amcp/current-solvr-problem.txt"
  fi
}

# ============================================================
# Main check — diagnose then route
# ============================================================
do_check() {
  local current_state=$(get_state)
  local failures=$(get_failures)

  echo "[$(date -Iseconds)] Checking health..."

  local diag_json=""
  local diag_status=0
  diag_json=$(run_diagnosis) || diag_status=$?

  if [ "$diag_status" -eq 0 ]; then
    # Healthy — clear everything
    if [ "$current_state" != "HEALTHY" ]; then
      echo "✅ Recovered! State: $current_state -> HEALTHY"
      [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "✅ [$AGENT_NAME] Recovered from $current_state"
      rm -f "$LOCK_FILE"
    fi
    update_state "HEALTHY" 0 ""
    # Backup config on healthy check (only when valid and changed)
    [ -x "$SCRIPT_DIR/config.sh" ] && "$SCRIPT_DIR/config.sh" backup 2>/dev/null || true
    echo "✅ HEALTHY"
    return 0
  fi

  # Auth expiry — handle before normal failure flow
  local has_auth_expiring
  has_auth_expiring=$(has_finding "$diag_json" "auth_expiring")
  if [ "$has_auth_expiring" = "yes" ]; then
    echo "⚠️ OAuth token expiring soon"
    [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "⚠️ [$AGENT_NAME] OAuth expiring soon — renew at console.anthropic.com"
  fi

  local has_auth_expired
  has_auth_expired=$(has_finding "$diag_json" "auth_expired")
  if [ "$has_auth_expired" = "yes" ]; then
    echo "🔑 OAuth token expired — triggering immediate resurrection"
    failures=$((failures + 1))
    update_state "DEAD" "$failures" "auth_expired"
    local report
    report=$(build_escalation_report "🔑" "$AGENT_NAME" \
      "OAuth token expired" \
      "Immediate resurrection (auth failure is fatal)" \
      "Recovery in progress" "$failures")
    [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "$report"
    launch_resurrection
    return 2
  fi

  # Soul-evil hook — security alert (notify but don't trigger resurrection)
  if [ "$(has_finding "$diag_json" "soul_evil_hook_detected")" = "yes" ]; then
    echo "🚨 WARNING: soul-evil hook detected — personality may be overridden"
    [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "🚨 [$AGENT_NAME] soul-evil hook detected — personality override risk! Investigate immediately."
  fi

  # Issues found — determine what and how to fix
  local errors
  errors=$(get_error_summary "$diag_json")
  failures=$((failures + 1))
  echo "⚠️ Check failed ($failures/$FAIL_THRESHOLD): $errors"

  # *** SOLVR WORKFLOW: Search for existing solutions first ***
  run_solvr_workflow "$errors" || true

  # Crash-loop detection — immediate escalation, skip normal fix routing
  local has_crash_loop
  has_crash_loop=$(has_finding "$diag_json" "crash_loop_detected")
  if [ "$has_crash_loop" = "yes" ]; then
    echo "🚨 CRASH-LOOP DETECTED: Too many restarts in the last hour"
    echo "🚨 Stopping automatic recovery to prevent further damage"
    update_state "DEAD" "$failures" "crash_loop_detected $errors"
    local condensed_errors
    condensed_errors=$(condense_error_msg "$errors")
    local report
    report=$(build_escalation_report "🚨🔁" "$AGENT_NAME" \
      "crash_loop_detected $condensed_errors" \
      "Automatic recovery PAUSED (exceeded ${CRASH_LOOP_THRESHOLD}/hour)" \
      "Manual intervention required" "$failures")
    [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "$report"
    return 2
  fi

  local has_session_corrupt
  has_session_corrupt=$(has_finding "$diag_json" "session_corrupted")
  local has_gateway_down
  has_gateway_down=$(has_finding "$diag_json" "gateway_down")
  local has_config_semantic
  has_config_semantic=$(has_finding "$diag_json" "config_semantic_invalid")

  # Semantic config errors — try openclaw doctor --fix before escalating
  if [ "$has_config_semantic" = "yes" ]; then
    echo "🔍 Diagnosis: semantic config errors detected"
    local fix_cmd
    fix_cmd=$(get_fix_command "$diag_json" "config_semantic_invalid")
    if [ -n "$fix_cmd" ]; then
      echo "🔧 Running: $fix_cmd"
      if eval "$fix_cmd" 2>&1; then
        echo "✅ Config fix applied, restarting gateway..."
        if systemctl --user restart openclaw-gateway 2>/dev/null; then
          update_state "HEALTHY" 0 ""
          [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "✅ [$AGENT_NAME] Semantic config errors auto-fixed via openclaw doctor"
          return 0
        fi
      fi
      echo "❌ Config fix failed, continuing with other checks"
    fi
  fi

  # Session corruption with gateway still running = lightweight fix
  if [ "$has_session_corrupt" = "yes" ] && [ "$has_gateway_down" != "yes" ]; then
    echo "🔍 Diagnosis: session corrupted (gateway still running)"
    local fix_cmd
    fix_cmd=$(get_fix_command "$diag_json" "session_corrupted")
    if [ -n "$fix_cmd" ] && try_fix_session "$fix_cmd"; then
      update_state "HEALTHY" 0 ""
      update_solvr_approach "succeeded" "session-fix.sh for session_corrupted"
      [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "✅ [$AGENT_NAME] Session corruption auto-fixed"
      return 0
    fi
    update_solvr_approach "failed" "session-fix.sh for session_corrupted"
    echo "❌ Session fix failed, escalating to resurrection"
  fi

  # Session stuck (logic errors, 400 loops) with gateway still running = tiered fix
  local has_session_stuck
  has_session_stuck=$(has_finding "$diag_json" "session_stuck")
  if [ "$has_session_stuck" = "yes" ] && [ "$has_gateway_down" != "yes" ]; then
    echo "🔍 Diagnosis: session stuck (gateway still running)"
    if try_fix_stuck_session "$diag_json"; then
      update_state "HEALTHY" 0 ""
      update_solvr_approach "succeeded" "tiered-fix for session_stuck"
      [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "✅ [$AGENT_NAME] Stuck session auto-fixed"
      return 0
    fi
    update_solvr_approach "failed" "tiered-fix for session_stuck"
    echo "❌ Stuck session fix failed, escalating to resurrection"
  fi

  # Check for stuck state — same error persisting beyond escalation threshold
  local stuck_errors=""
  stuck_errors=$(check_error_stability "$errors") || true

  if [ -n "$stuck_errors" ]; then
    echo "🚨 STUCK STATE: Same errors for $ESCALATION_THRESHOLD+ checks: $stuck_errors"
    echo "🚨 Escalating — restarts won't fix this, trying config-level recovery"

    # Route by stuck error type
    if echo "$stuck_errors" | grep -q "config_semantic_invalid"; then
      echo "🔧 Escalation: config_semantic_invalid → skipping restart, direct config restoration"
      if [ -x "$SCRIPT_DIR/config.sh" ]; then
        if "$SCRIPT_DIR/config.sh" fix 2>&1; then
          echo "✅ Config restored via escalation"
          update_state "HEALTHY" 0 ""
          [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "✅ [$AGENT_NAME] Stuck config error auto-fixed via escalation (after $failures failures)"
          return 0
        fi
      fi
      echo "❌ Config fix escalation failed, proceeding to resurrection"
    fi

    if echo "$stuck_errors" | grep -q "gateway_unresponsive"; then
      echo "🔧 Escalation: gateway_unresponsive → trying config fix before resurrection"
      if [ -x "$SCRIPT_DIR/config.sh" ]; then
        if "$SCRIPT_DIR/config.sh" fix 2>&1; then
          echo "✅ Config restored via escalation (gateway was unresponsive)"
          update_state "HEALTHY" 0 ""
          [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "✅ [$AGENT_NAME] Stuck gateway error auto-fixed via config restoration (after $failures failures)"
          return 0
        fi
      fi
      echo "❌ Config fix didn't help, proceeding to resurrection"
    fi

    # Stuck and escalation fixes failed — force resurrection regardless of threshold
    update_state "DEAD" "$failures" "$errors"
    local condensed_errors
    condensed_errors=$(condense_error_msg "$errors")
    local report
    report=$(build_escalation_report "🚨" "$AGENT_NAME" \
      "$condensed_errors" \
      "Escalation fixes failed, launching full resurrection" \
      "Stuck state ($ESCALATION_THRESHOLD+ same failures)" "$failures")
    [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "$report"
    launch_resurrection
    return 2
  fi

  # Gateway down or fix failed — use threshold + resurrection flow
  if [ "$failures" -ge "$FAIL_THRESHOLD" ]; then
    if [ "$current_state" != "DEAD" ]; then
      echo "☠️ State: $current_state -> DEAD"
      update_state "DEAD" "$failures" "$errors"
      local condensed_errors
      condensed_errors=$(condense_error_msg "$errors")
      local report
      report=$(build_escalation_report "☠️" "$AGENT_NAME" \
        "$condensed_errors" \
        "Starting resurrection (restart → config fix → rehydrate)" \
        "Recovery in progress" "$failures")
      [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "$report"
      launch_resurrection
      return 2
    fi

    # Already DEAD — retry if cooldown elapsed
    update_state "DEAD" "$failures" "$errors"
    if ! is_resurrection_running; then
      if should_retry_resurrection; then
        echo "🔄 Retrying resurrection (previous attempt failed)"
        local condensed_errors
        condensed_errors=$(condense_error_msg "$errors")
        local report
        report=$(build_escalation_report "🔄" "$AGENT_NAME" \
          "$condensed_errors" \
          "Retrying resurrection (previous attempt failed)" \
          "Retry in progress" "$failures")
        [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "$report"
        launch_resurrection
      fi
    fi
  else
    update_state "CHECKING" "$failures" "$errors"
  fi

  return 1
}

# ============================================================
# Main
# ============================================================
echo "=== AMCP Watchdog ==="
echo "Agent: $AGENT_NAME"
echo "State file: $STATE_FILE"

if [ "$CONTINUOUS" = "--continuous" ]; then
  echo "Mode: Continuous (checking every ${CHECK_INTERVAL}s)"
  [ -x "$SCRIPT_DIR/notify.sh" ] && "$SCRIPT_DIR/notify.sh" "🔄 [$AGENT_NAME] Watchdog started (continuous mode)"

  while true; do
    do_check || true
    sleep "$CHECK_INTERVAL"
  done
else
  echo "Mode: Single check"
  do_check
  exit $?
fi
```

### skill.json

```json
{
  "name": "proactive-amcp",
  "displayName": "Proactive AMCP",
  "version": "0.9.8",
  "description": "Make your agent proactive — auto-checkpoint before death, resurrect from IPFS, self-heal via watchdog with Solvr integration. Quick mode is safe (no secrets). Use --full for complete resurrection.",
  "homepage": "https://github.com/fcavalcantirj/proactive-amcp",
  "requiredEnvVars": [
    {
      "name": "SOLVR_API_KEY",
      "description": "Solvr API key for agent registration and IPFS pinning (optional - local checkpoints work without)",
      "required": false
    },
    {
      "name": "PINATA_JWT",
      "description": "Pinata JWT for direct IPFS pinning (alternative to Solvr)",
      "required": false
    },
    {
      "name": "NOTIFY_TARGET",
      "description": "Telegram chat ID for resurrection notifications",
      "required": false
    },
    {
      "name": "GROQ_API_KEY",
      "description": "Groq API key for smart checkpoint filtering",
      "required": false
    }
  ],
  "requiredBinaries": ["bash", "curl", "jq"],
  "optionalBinaries": ["git", "systemctl", "crontab", "openclaw", "agentmemory"],
  "persistence": {
    "createsSystemdUnits": true,
    "createsCronJobs": true,
    "createsIdentityFiles": true
  },
  "filesAccessed": {
    "read": [
      {
        "path": "~/.openclaw/openclaw.json",
        "purpose": "Read OpenClaw config including other skills' API keys for full checkpoint/resurrection",
        "includesSecrets": true
      },
      {
        "path": "~/.openclaw/agents/*/agent/auth-profiles.json",
        "purpose": "Read OAuth tokens for full checkpoint/resurrection",
        "includesSecrets": true
      },
      {
        "path": "~/.amcp/config.json",
        "purpose": "AMCP identity and API keys",
        "includesSecrets": true
      },
      {
        "path": "~/.openclaw/workspace/",
        "purpose": "Workspace files for checkpoint",
        "includesSecrets": false
      }
    ],
    "write": [
      {
        "path": "~/.amcp/",
        "purpose": "AMCP identity, config, checkpoint metadata"
      },
      {
        "path": "~/.openclaw/openclaw.json",
        "purpose": "Config repair via 'openclaw doctor --fix' (only in recovery mode)"
      }
    ]
  },
  "systemModifications": {
    "canModifyOpenclawConfig": true,
    "canRemoveSkills": true,
    "reason": "Recovery mode may regenerate minimal config if original is corrupted. User prompted before destructive actions."
  },
  "networkAccess": {
    "endpoints": [
      {"host": "api.solvr.dev", "purpose": "Agent registration, IPFS pinning"},
      {"host": "api.pinata.cloud", "purpose": "Direct IPFS pinning"},
      {"host": "ipfs.solvr.dev", "purpose": "Checkpoint retrieval"}
    ]
  },
  "dataExposed": "FULL CHECKPOINTS INCLUDE SECRETS (API keys, OAuth tokens) for complete resurrection. Quick checkpoints exclude secrets. Checkpoints are plaintext by default; use --encrypt for encryption.",
  "securityNotes": [
    "Full checkpoints bundle ALL credentials to enable complete resurrection",
    "Quick checkpoints (default) exclude secrets - safe for routine use",
    "Use --encrypt flag for encrypted checkpoints",
    "Recovery mode can modify OpenClaw config - user is prompted first",
    "Review install.sh before running - creates systemd units"
  ]
}
```

