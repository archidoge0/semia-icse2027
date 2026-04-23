---
name: OpenCortex
homepage: https://github.com/JD2005L/opencortex
description: >
  Self-improving memory architecture for OpenClaw agents. Structured memory files,
  nightly distillation, weekly synthesis, and enforced principles — so your agent
  compounds knowledge instead of forgetting it. Includes opt-in metrics tracking with
  growth charts and compound scoring to measure effectiveness over time. All sensitive features (voice profiling,
  infrastructure auto-collection, git push) are OFF by default and require explicit
  opt-in via environment variable or flag. Safe to install: no network calls during
  setup, fully auditable bash scripts, isolated cron sessions scoped to workspace only.
  Use when: (1) setting up a new OpenClaw instance, (2) user asks to improve/organize
  memory, (3) user wants the agent to stop forgetting things, (4) bootstrapping a fresh
  agent with best practices. NOT for: runtime memory_search queries (use built-in memory
  tools). Triggers: "set up memory", "organize yourself", "stop forgetting", "memory
  architecture", "self-improving", "cortex", "bootstrap memory", "memory optimization".
metadata: {"openclaw":{"requires":{"bins":["grep","sed","find"],"optionalBins":["git","gpg","openssl","openclaw","secret-tool","keyctl","file"]},"env":{"CLAWD_WORKSPACE":{"description":"Workspace directory (defaults to cwd)","required":false},"CLAWD_TZ":{"description":"Timezone for cron scheduling (defaults to UTC)","required":false},"OPENCORTEX_VAULT_PASS":{"description":"Vault passphrase via env var. Prefer system keyring.","required":false,"sensitive":true},"OPENCORTEX_VOICE_PROFILE":{"description":"Set to 1 to enable voice profiling in the nightly distillation cron. Off by default.","required":false,"sensitive":false},"OPENCORTEX_INFRA_COLLECT":{"description":"Set to 1 to enable infrastructure auto-collection in the nightly distillation cron. Off by default.","required":false,"sensitive":false},"OPENCORTEX_SCRUB_ALL":{"description":"Set to 1 to scrub all tracked files (not just known text types) during git backup. Off by default.","required":false,"sensitive":false},"OPENCORTEX_ALLOW_FILE_PASSPHRASE":{"description":"Set to 1 to allow vault passphrase stored in a file (.vault/.passphrase). Off by default; prefer system keyring.","required":false,"sensitive":false}},"sensitiveFiles":[".secrets-map",".vault/.passphrase"],"networkAccess":"Optional git push only (off by default, requires --push flag)"}}
---

# OpenCortex — Self-Improving Memory Architecture

Transform a default OpenClaw agent into one that compounds knowledge daily.

📦 [Full source on GitHub](https://github.com/JD2005L/opencortex) — review the code, file issues, or contribute.

## What This Does

1. **Structures memory** into purpose-specific files instead of one flat dump
2. **Installs nightly maintenance** that distills daily work into permanent knowledge
3. **Installs weekly synthesis** that catches patterns across days
4. **Establishes principles** that enforce good memory habits — and backs them up with nightly audits that verify tool documentation, decision capture, sub-agent debriefs, failure analysis, and unnecessary deferrals to the user. Nothing slips through the cracks.
6. **Builds a voice profile** of your human from daily conversations for authentic ghostwriting (opt-in, requires `OPENCORTEX_VOICE_PROFILE=1`)
7. **Encrypts sensitive data** in an AES-256 vault with key-only references in docs; supports passphrase rotation (`vault.sh rotate`) and validates key names on `vault.sh set`
8. **Enables safe git backup** with secret scrubbing (secrets never modified in your live workspace — scrubbed in an isolated copy only)
9. **Tracks growth over time** *(opt-in)* — daily metrics snapshots with compound scoring and ASCII growth charts

## Installation

**Prerequisites** (install these separately if you don't have them):
- [OpenClaw](https://github.com/openclaw/openclaw) 2026.2.x+
- [ClawHub CLI](https://clawhub.com)

```bash
# 1. Download the skill from your OpenClaw workspace directory
cd ~/clawd    # or wherever your workspace is
clawhub install opencortex

# 2. Run the installer FROM YOUR WORKSPACE DIRECTORY (not from inside the skill folder)
bash skills/opencortex/scripts/install.sh

# Optional: preview what would be created without changing anything
bash skills/opencortex/scripts/install.sh --dry-run
```

The installer will ask about optional features (encrypted vault, voice profiling, infrastructure collection, git backup). It's safe to re-run — it skips anything that already exists. The installer itself makes no network calls — it only creates local files and registers cron jobs.

```bash
# 3. Verify everything is working (read-only — checks files and cron jobs, changes nothing)
bash skills/opencortex/scripts/verify.sh
```

You can also ask your OpenClaw agent "is OpenCortex working?" — it knows how to run the verification and share results.

The script will:
- Create the file hierarchy (non-destructively — won't overwrite existing files)
- Create directory structure
- Set up cron jobs (daily distillation, weekly synthesis)
- Optionally set up git backup with secret scrubbing

After install, review and customize:
- `SOUL.md` — personality and identity (make it yours)
- `USER.md` — info about your human
- `MEMORY.md` — principles (add/remove as needed)
- `.secrets-map` — add your actual secrets for git scrubbing

## Updating

```bash
# 1. Download the latest version (run from workspace root)
clawhub install opencortex --force

# 2. Re-run the installer — it detects your existing install and offers to update
bash skills/opencortex/scripts/install.sh
```

The installer detects your existing version and offers three options: Update (recommended), Full reinstall, or Cancel. The update path is non-destructive — it adds missing content, refreshes cron messages, and offers any new optional features without overwriting your customized files.

## Architecture

```
SOUL.md          ← Identity, personality, boundaries
AGENTS.md        ← Operating protocol, delegation rules
MEMORY.md        ← Principles + memory index (< 3KB, loaded every session)
TOOLS.md         ← Tool shed: APIs, scripts, and access methods with abilities descriptions
INFRA.md         ← Infrastructure atlas: hosts, IPs, services, network
USER.md          ← Human's preferences, projects, communication style
BOOTSTRAP.md     ← First-run checklist for new sessions

memory/
  projects/      ← One file per project (distilled, not raw)
  contacts/      ← One file per person/org (role, context, preferences)
  workflows/     ← One file per workflow/pipeline (services, steps, issues)
  runbooks/      ← Step-by-step procedures (delegatable to sub-agents)
  preferences.md ← Cross-cutting user preferences by category
  archive/       ← Archived daily logs + weekly summaries
  YYYY-MM-DD.md  ← Today's working log (distilled nightly)
```

## Principles (installed by default)

| # | Name | Purpose |
|---|------|---------|
| P1 | Delegate First | Assess tasks for sub-agent delegation; stay available |
| P2 | Write It Down | Commit to files, not mental notes |
| P3 | Ask Before External | Confirm before emails, public posts, destructive ops |
| P4 | Tool Shed & Workflows | Document tools and workflows; enforced by nightly audit |
| P5 | Capture Decisions & Preferences | Record decisions and preferences; enforced by nightly + weekly audit |
| P6 | Sub-agent Debrief | Delegated work feeds back to daily log; orphans recovered by distillation |
| P7 | Log Failures | Tag failures/corrections; root cause analysis enforced by nightly audit |
| P8 | Check the Shed First | Consult TOOLS.md/INFRA.md/memory before deferring work to user; enforced by nightly audit |

## Cron Jobs (installed)

| Schedule | Name | What it does |
|----------|------|-------------|
| Daily 3 AM (local) | Distillation | Reads daily logs → distills into project/tools/infra files → audits tools/decisions/debriefs/failures → optimizes → archives |
| Weekly Sunday 5 AM | Synthesis | Reviews week for patterns, recurring problems, unfinished threads, decisions; auto-creates runbooks from repeated procedures |

Both jobs use a shared lockfile (`/tmp/opencortex-distill.lock`) to prevent conflicts when daily and weekly runs overlap.

Customize times by editing cron jobs: `openclaw cron list` then `openclaw cron edit <id> --cron "..."`.

## Git Backup (optional)

If enabled during install, creates:
- `scripts/git-backup.sh` — auto-commit every 6 hours, scrubs secrets in an isolated temp copy (workspace files never modified)
- `.secrets-map` — maps secrets to placeholders (gitignored, 600 perms)

Add secrets to `.secrets-map` in format: `actual_secret|{{PLACEHOLDER_NAME}}`

Before each push, `git-backup.sh` verifies no raw secrets remain in the scrubbed copy. If any are found, the backup is aborted — nothing reaches the remote.

## Customization

**Adding a project:** Create `memory/projects/my-project.md`, add to MEMORY.md index.

**Adding a contact:** Create `memory/contacts/name.md`. Distillation auto-creates contacts from conversations.

**Adding a workflow:** Create `memory/workflows/my-pipeline.md`. Distillation auto-creates workflows when described.

**Adding a preference:** Append to `memory/preferences.md` under the right category. Distillation auto-captures from conversation.

**Adding a principle:** Append to MEMORY.md under 🔴 PRINCIPLES. Keep it short.

**Adding a runbook:** Create `memory/runbooks/my-procedure.md`. Sub-agents can follow these directly.

**Adding a tool:** Add to TOOLS.md with: what it is, how to access it, and a goal-oriented abilities description (so future intent-based lookup matches).

## How It Compounds

```
Daily work → daily log
  → nightly distill → routes to project/tools/infra/principles files
                     → optimization pass (dedup, prune stale, condense)
  → weekly synthesis → patterns, recurring problems, unfinished threads → auto-creates runbooks from repeated procedures → `memory/runbooks/`
Sub-agent work → debrief (P6) → daily log → same pipeline
Decisions → captured with reasoning (P5) → never re-asked
New tools → documented with abilities (P4) → findable by intent
```

Each day the agent wakes up slightly more knowledgeable and better organized.

## [Additional Markdown]

### README.md

# 🧠 OpenCortex

**Self-improving memory architecture for [OpenClaw](https://github.com/openclaw/openclaw) agents.**

Stop forgetting. Start compounding.

---

## The Problem

Out of the box, OpenClaw agents dump everything into a flat `MEMORY.md`. Context fills up, compaction loses information, and the agent forgets what it learned last week. It's like having a brilliant employee with amnesia who takes notes on napkins.

## The Solution

OpenCortex transforms your agent into one that **gets smarter every day** through:

- **Structured memory** — Purpose-specific files instead of one flat dump
- **Nightly distillation** — Daily work automatically distilled into permanent knowledge
- **Weekly synthesis** — Pattern detection across days catches recurring problems and unfinished threads
- **Enforced principles** — Habits that prevent knowledge loss (decision capture, tool documentation, sub-agent debriefs)
- **Encrypted vault** — AES-256 encrypted secret storage with system keyring support
- **Voice profiling** *(opt-in)* — Learns how your human communicates for authentic ghostwriting
- **Infrastructure collection** *(opt-in)* — Auto-routes infrastructure details from daily logs to INFRA.md
- **Safe git backup** *(opt-in)* — Automatic secret scrubbing in an isolated copy — workspace files are never modified

## Quick Start

**Prerequisites:** [OpenClaw](https://github.com/openclaw/openclaw) 2026.2.x+ and [ClawHub CLI](https://clawhub.com)

```bash
# From your OpenClaw workspace directory (e.g. ~/clawd)
clawhub install opencortex
bash skills/opencortex/scripts/install.sh

# Preview without changing anything:
bash skills/opencortex/scripts/install.sh --dry-run

# Verify everything is working (read-only):
bash skills/opencortex/scripts/verify.sh
```

**Important:** Run the installer from your workspace root, NOT from inside the skill folder.

The installer asks about optional features, creates files (won't overwrite existing ones), and registers cron jobs. It makes zero network calls.

After install, customize:
1. `SOUL.md` — personality and identity
2. `USER.md` — info about your human
3. `MEMORY.md` — principles and project index
4. `TOOLS.md` — tools and APIs as you discover them
5. `INFRA.md` — infrastructure reference
6. `.secrets-map` — secrets for git scrubbing (if using git backup)

### From Source

```bash
git clone https://github.com/JD2005L/opencortex.git
cd opencortex && bash scripts/install.sh
```

## Updating

```bash
clawhub install opencortex --force         # Download latest
bash skills/opencortex/scripts/install.sh  # Detects existing install, offers Update
```

The installer detects your existing version and offers: **1) Update** (recommended) — adds missing content, refreshes cron messages, offers new optional features. **2) Full reinstall.** **3) Cancel.** It never overwrites files you've customized.

---

## Architecture

```
SOUL.md          ← Identity & personality
AGENTS.md        ← Operating protocol & delegation rules
MEMORY.md        ← Principles + index (< 3KB, loaded every session)
TOOLS.md         ← Tool shed: APIs, scripts with abilities descriptions
INFRA.md         ← Infrastructure atlas: hosts, IPs, services
USER.md          ← Your human's preferences
BOOTSTRAP.md     ← Session startup checklist

memory/
  projects/      ← One file per project (distilled, not raw)
  contacts/      ← One file per person/org (role, context, preferences)
  workflows/     ← One file per workflow/pipeline (services, steps, issues)
  runbooks/      ← Step-by-step procedures (delegatable to sub-agents)
  preferences.md ← Cross-cutting user preferences by category
  archive/       ← Archived daily logs + weekly summaries
  YYYY-MM-DD.md  ← Today's working log (distilled nightly)
```

## Principles (P1–P8)

| # | Principle | What It Does | Enforcement |
|---|-----------|-------------|-------------|
| P1 | Delegate First | Sub-agent delegation by default | Agent protocol |
| P2 | Write It Down | Commit to files, not mental notes | Agent protocol |
| P3 | Ask Before External | Confirm before public/destructive actions | Agent protocol |
| P4 | Tool Shed & Workflows | Document tools and workflows | Nightly audit scans for undocumented tools and workflows |
| P5 | Capture Decisions & Preferences | Record decisions and preferences | Nightly + weekly audit for uncaptured decisions and preferences |
| P6 | Sub-agent Debrief | Delegated work feeds back to daily log | Nightly audit recovers orphaned debriefs |
| P7 | Log Failures | Tag failures with root cause analysis | Nightly audit checks for missing root causes |
| P8 | Check the Shed First | Use documented tools before deferring to user | Nightly audit flags unnecessary deferrals |

## How It Compounds

```
Week 1:  Agent knows basics, asks lots of questions
Week 4:  Agent has project history, knows tools, follows decisions
Week 12: Agent has deep institutional knowledge, patterns, runbooks
Week 52: Agent knows more about your setup than you remember
```

---

## Security Model

### Threat Model Summary

OpenCortex is a **workspace-scoped memory skill**. It creates files, registers cron jobs that run as isolated OpenClaw agent sessions, and optionally manages an encrypted vault. The primary risk surface is:

1. **Autonomous cron jobs** that read/write workspace files without human interaction
2. **Optional features** that collect sensitive data (voice patterns, infrastructure details)
3. **Optional git backup** that handles secret scrubbing before commits

OpenCortex contains **zero network operations** — no telemetry, no phone-home, no external endpoints. Every script is plain bash. [Full source is public.](https://github.com/JD2005L/opencortex)

### Default State: What's On and Off

| Feature | Default | Opt-In Required | What It Accesses | How to Disable |
|---------|---------|----------------|-----------------|----------------|
| Structured memory files | ✅ ON | — | Creates markdown files in workspace | Delete unwanted files |
| Daily distillation cron | ✅ ON | — | Reads/writes `memory/`, `MEMORY.md`, `TOOLS.md`, `USER.md` | `openclaw cron delete <id>` |
| Weekly synthesis cron | ✅ ON | — | Reads `memory/archive/`, writes summaries + runbooks | `openclaw cron delete <id>` |
| Principle enforcement audits | ✅ ON | — | Part of distillation — audits within workspace | Remove audit sections from cron message |
| Encrypted vault | Asked at install | Choose "direct" mode to skip | `.vault/` directory, system keyring | Don't init vault; delete `.vault/` |
| Voice profiling | ❌ OFF | `OPENCORTEX_VOICE_PROFILE=1` | Reads workspace conversation logs → `memory/VOICE.md` | Unset env var; delete `memory/VOICE.md` |
| Infrastructure collection | ❌ OFF | `OPENCORTEX_INFRA_COLLECT=1` | Routes infra mentions from daily logs → `INFRA.md` | Unset env var |
| Git backup | ❌ OFF | Say "yes" at install | Commits workspace to git (local only by default) | Remove from crontab; delete scripts |
| Git push to remote | ❌ OFF | `--push` flag on each run | Pushes scrubbed commits to remote | Don't pass `--push` |
| Daily metrics tracking | ❌ OFF | Say "yes" at install | Read-only file counts → `memory/metrics.log` | Remove from crontab; delete `metrics.log` |
| Broad file scrubbing | ❌ OFF | `OPENCORTEX_SCRUB_ALL=1` | Scrubs all tracked files (not just known text types) | Unset env var |
| File-based vault passphrase | ❌ OFF | `OPENCORTEX_ALLOW_FILE_PASSPHRASE=1` | Stores passphrase at `.vault/.passphrase` | Unset env var; use system keyring |

### What Runs Autonomously

Two cron jobs, both running as **isolated OpenClaw agent sessions** scoped to the workspace:

| Job | Schedule | Reads | Writes | Network Access |
|-----|----------|-------|--------|----------------|
| Daily Distillation | Daily 3 AM (local) | `memory/*.md`, workspace `*.md` | `memory/projects/`, `memory/contacts/`, `memory/workflows/`, `memory/preferences.md`, `MEMORY.md`, `TOOLS.md`, `USER.md`, daily log audit outputs | **None** |
| Weekly Synthesis | Sunday 5 AM (local) | `memory/archive/*.md`, `memory/projects/*.md`, `memory/contacts/*.md`, `memory/workflows/*.md`, `memory/preferences.md` | `memory/archive/weekly-*.md`, project/contact/workflow/preference files, `memory/runbooks/` | **None** |

Both jobs:
- Use a shared lockfile (`/tmp/opencortex-distill.lock`) to prevent conflicts
- Contain **no** `rm`, system modifications, network calls, or external API access
- Reference **only** workspace-relative paths (`memory/`, `MEMORY.md`, `TOOLS.md`, etc.)
- Are fully inspectable: `openclaw cron list`
- Are fully removable: `openclaw cron delete <id>`

**How cron jobs work:** OpenCortex does not bundle standalone distillation scripts. Instead, the installer registers OpenClaw cron jobs (`openclaw cron add`) with detailed task instructions. At runtime, OpenClaw spawns an isolated agent session that follows those instructions to read, synthesize, and write workspace files. The LLM agent is the executor — it's far better at knowledge synthesis than any bash script could be. The cron job messages *are* the implementation, fully viewable and editable via `openclaw cron list` / `openclaw cron edit`.

**On workspace isolation:** The cron instructions themselves don't enforce sandboxing — that's the **OpenClaw platform's** responsibility. OpenClaw cron jobs run in isolated sessions scoped to the workspace directory by the runtime, the same way a Dockerfile doesn't implement kernel isolation — the container runtime does. OpenCortex's cron instructions contain no references to external filesystems, network calls, or system commands beyond `openclaw cron list` and `crontab -l` (for self-auditing cron health).

### Git Backup Security

Git backup (when enabled) uses an **isolated copy approach** — your workspace files are never modified during scrubbing:

1. All files to commit are copied to a temp directory
2. Secrets are scrubbed in the copy only (using `.secrets-map` replacements)
3. The scrubbed copy is verified — if any raw secrets remain, the backup aborts immediately
4. A git commit is built from the scrubbed copy using git plumbing (`hash-object`, `update-index`, `write-tree`, `commit-tree`)
5. The temp directory is cleaned up
6. Your original workspace files are **untouched throughout the entire process**

Additional safeguards:
- `.secrets-map` and `.vault/` are always gitignored (enforced at install)
- Pre-backup check aborts if either exists but isn't gitignored
- Push requires explicit `--push` flag — local-only by default
- `.secrets-map` has 600 permissions (owner-only read/write)

**Recommendation:** Test in a disposable repo first. Run the backup, inspect the commit diff, and confirm scrubbing works before pointing at a real remote.

### Vault Security

The encrypted vault stores secrets at rest via GPG symmetric encryption (AES-256). Passphrase storage uses the **best available backend** (auto-detected):

| Priority | Backend | Passphrase Location | On Disk? |
|----------|---------|-------------------|----------|
| 1 | secret-tool (Linux keyring) | GNOME/KDE keyring | No |
| 2 | macOS Keychain | Native macOS keystore | No |
| 3 | keyctl (Linux kernel keyring) | Kernel memory | No |
| 4 | Environment variable | `OPENCORTEX_VAULT_PASS` | No |
| 5 | File fallback | `.vault/.passphrase` (mode 600) | Yes — requires `OPENCORTEX_ALLOW_FILE_PASSPHRASE=1` |

Commands: `vault.sh init`, `vault.sh set <key> <value>`, `vault.sh get <key>`, `vault.sh rotate`, `vault.sh migrate`, `vault.sh backend`

Key names are validated on set (alphanumeric + underscores only).

### Install Mechanism

The installer (`scripts/install.sh`) is a single bash script that:
- Creates markdown files (only if they don't already exist)
- Creates directories (`memory/projects/`, `memory/contacts/`, `memory/workflows/`, `memory/runbooks/`, `memory/archive/`)
- Registers OpenClaw cron jobs via `openclaw cron add`
- Optionally copies bundled `git-backup.sh` and `vault.sh` scripts to the workspace

**No external downloads.** No package installs. No network calls. No binaries. All code is plain bash + markdown, bundled in the skill package and fully auditable.

### Credentials

OpenCortex declares **no required API keys or environment variables**. The cron jobs use your gateway's default model — OpenCortex never sees or handles model provider keys. Any model capable of reading and writing markdown files will work.

Optional environment variables (all off by default):

| Variable | Purpose | Sensitive |
|----------|---------|-----------|
| `CLAWD_WORKSPACE` | Override workspace directory (defaults to cwd) | No |
| `CLAWD_TZ` | Timezone for cron scheduling (defaults to UTC) | No |
| `OPENCORTEX_VAULT_PASS` | Vault passphrase via env var (prefer keyring) | Yes |
| `OPENCORTEX_VOICE_PROFILE` | Enable voice profiling in distillation | No |
| `OPENCORTEX_INFRA_COLLECT` | Enable infrastructure auto-collection | No |
| `OPENCORTEX_SCRUB_ALL` | Scrub all tracked files during git backup | No |
| `OPENCORTEX_ALLOW_FILE_PASSPHRASE` | Allow file-based vault passphrase | No |

---

## What to Review Before Installing

1. **Read the scripts.** They're bundled plain bash — `install.sh`, `update.sh`, `vault.sh`, `git-backup.sh`, `verify.sh`, `metrics.sh`. You can read every line before running anything. Required binaries: `grep`, `sed`, `find`. Optional: `git`, `gpg`, `openssl`, `openclaw`, `secret-tool`, `keyctl`, `file` (for binary detection during scrubbing).
2. **Confirm workspace isolation.** OpenCortex delegates sandbox enforcement to the OpenClaw platform. Verify your OpenClaw instance enforces workspace-only behavior for cron sessions. If isolation is misconfigured, a cron session could theoretically access files outside the workspace.
3. **Inspect cron messages after install.** Run `openclaw cron list` to see the exact instructions registered. These are the actual implementation — edit or remove them freely.
4. **Prefer system keyring for vault.** Use `secret-tool`, macOS Keychain, or `keyctl` over file-based passphrase storage. Set `OPENCORTEX_ALLOW_FILE_PASSPHRASE=1` only if no keyring is available and you accept the risk.
5. **Test git backup in a disposable repo.** Verify `.secrets-map` entries scrub correctly before using on a real remote.
6. **Opt-in features are off by default.** Voice profiling, infrastructure collection, broad scrubbing, and git push all require explicit activation. Only enable what you need.
7. **Consider disabling voice profiling** if you're uncomfortable with the agent building a persistent behavioral profile from conversations.

---

## Metrics & Growth Tracking

If enabled during install, OpenCortex tracks your agent's knowledge growth over time. A daily system cron (11:30 PM local) snapshots file counts, decision captures, tool documentation, and more into `memory/metrics.log`. No sensitive data is collected — only counts and pattern matches.

### What's Tracked

| Metric | What It Measures |
|--------|-----------------|
| Knowledge files | Total files in `memory/projects/`, `memory/contacts/`, `memory/workflows/`, `memory/runbooks/`, and `memory/` |
| Knowledge size (KB) | Total size of knowledge files |
| Decisions captured | `**Decision:**` entries across all memory files |
| Preferences captured | `**Preference:**` entries in `memory/preferences.md` |
| Contacts | People/orgs documented in `memory/contacts/` |
| Workflows | Pipelines/automations in `memory/workflows/` |
| Runbooks | Reusable procedures in `memory/runbooks/` |
| Tools documented | Entries in `TOOLS.md` |
| Failures logged | `❌ FAILURE:` and `🔧 CORRECTION:` entries |
| Debriefs | Sub-agent debrief entries in daily logs |
| Projects | Files in `memory/projects/` |
| Archive files | Distilled daily logs in `memory/archive/` |

### Commands

```bash
# Snapshot today's metrics
bash scripts/metrics.sh --collect

# Show trends with ASCII growth charts + compound score
bash scripts/metrics.sh --report

# Last 4 weeks only
bash scripts/metrics.sh --report --weeks 4

# JSON output (for integrations)
bash scripts/metrics.sh --json
```

Or just ask your agent: *"How is OpenCortex doing?"* or *"Show me OpenCortex metrics."*

### Compound Score

The report includes a 0–100 compound score reflecting knowledge depth, growth rate, and tracking consistency:

| Score | Rating |
|-------|--------|
| 80–100 | Thriving — deep knowledge, steady growth |
| 60–79 | Growing — good foundation, building momentum |
| 40–59 | Developing — basics in place, room to grow |
| 20–39 | Getting started — early days |
| 0–19 | Just installed — give it time |

A healthy OpenCortex installation trends upward over weeks. Flat or declining scores highlight specific areas to focus on.

### Weekly Summary

If metrics tracking is enabled, the weekly synthesis cron automatically includes a metrics report in its output — showing 4-week trends and flagging areas that need attention.

### Security

The metrics script (`scripts/metrics.sh`) is **read-only** — it only counts files and greps for patterns. It writes only to `memory/metrics.log` (append-only in `--collect` mode). No network access, no sensitive data captured (counts, never content), no system modifications.

---

## Customization

**Add a project:** Create `memory/projects/my-project.md`, add to MEMORY.md index. Nightly distillation routes relevant daily log entries to it.

**Add a contact:** Create `memory/contacts/name.md` with: name, role/relationship, context, communication preferences. Distillation auto-creates contacts mentioned in conversation.

**Add a workflow:** Create `memory/workflows/my-pipeline.md` with: what it does, services involved, how to operate it. Distillation auto-creates workflows when described.

**Add a preference:** Append to `memory/preferences.md` under the right category. Format: `**Preference:** [what] — [context] (date)`. Distillation auto-captures preferences stated in conversation.

**Add a principle:** Append to MEMORY.md under 🔴 PRINCIPLES. Keep it short.

**Add a runbook:** Create `memory/runbooks/my-procedure.md` with step-by-step instructions. Sub-agents follow these directly.

**Add a tool:** Add to TOOLS.md with: what it is, how to access it, goal-oriented abilities description.

**Change cron schedule:** `openclaw cron list` then `openclaw cron edit <id> --cron "..."`.

**Run fully air-gapped:** Decline all optional features during install. No voice profiling, no infrastructure collection, no git backup. The core memory architecture and distillation work entirely offline.

## Requirements

- [OpenClaw](https://github.com/openclaw/openclaw) 2026.2.x+
- **Required:** `grep`, `sed`, `find` (standard on most systems)
- **Optional:** `git` (for backup), `gpg` (for vault), `openssl` (for passphrase generation)

## License

MIT

## Credits

Created by [JD2005L](https://github.com/JD2005L)

### references/architecture.md

# OpenCortex Architecture Reference

## Why This Exists

Default OpenClaw memory is a flat MEMORY.md that grows unbounded. Context fills up, compaction loses information, the agent forgets what it learned. OpenCortex solves this with:

1. **Separation of concerns** — different files for different purposes
2. **Nightly distillation** — raw daily logs → permanent structured knowledge
3. **Weekly synthesis** — pattern detection across days
4. **Principles** — enforced habits that prevent knowledge loss
5. **Sub-agent debrief loop** — delegated work feeds back into memory

## File Purposes

| File | Loaded at boot? | Purpose | Size target |
|------|-----------------|---------|-------------|
| MEMORY.md | Yes | Principles + index only | < 3KB |
| TOOLS.md | Yes | Tool/API catalog with abilities | Grows with tools |
| INFRA.md | Yes | Infrastructure reference | Grows with infra |
| SOUL.md | Yes | Identity, personality | < 1KB |
| AGENTS.md | Yes | Operating protocol | < 1KB |
| USER.md | Yes | Human's preferences | < 1KB |
| BOOTSTRAP.md | Yes | Session startup checklist | < 0.5KB |
| memory/projects/*.md | On demand | Per-project knowledge | Any |
| memory/contacts/*.md | On demand | Per-person/org knowledge | Any |
| memory/workflows/*.md | On demand | Per-workflow/pipeline knowledge | Any |
| memory/preferences.md | On demand | Cross-cutting user preferences by category | Any |
| memory/runbooks/*.md | On demand | Procedures for sub-agents | Any |
| memory/YYYY-MM-DD.md | Current day | Working log | Any |
| memory/archive/*.md | Via search | Historical logs | Any |

## Distillation Routes

The nightly cron reads daily logs and routes each piece of information:

| Information type | Destination |
|-----------------|-------------|
| Project work, features, bugs | memory/projects/{project}.md |
| New tool descriptions and capabilities | TOOLS.md (sensitive values → vault) |
| Infrastructure changes | INFRA.md (if OPENCORTEX_INFRA_COLLECT=1) |
| People and organizations mentioned | memory/contacts/{name}.md |
| Workflows and pipelines described | memory/workflows/{name}.md |
| Stated preferences and opinions | memory/preferences.md (categorized) |
| Decisions and architectural directions | Relevant project file or MEMORY.md |
| New principles, lessons | MEMORY.md |
| User info and communication style | USER.md |
| Scheduled job changes | MEMORY.md jobs table |
| Repeatable procedures | memory/runbooks/ |

## Preference Categories

Preferences in `memory/preferences.md` are organized by category:

| Category | Examples |
|----------|---------|
| Communication | "No verbose explanations", "Direct messages only" |
| Code & Technical | "Detailed commit messages", "Prefer TypeScript" |
| Workflow & Process | "Check for messages before pushing", "Batch commits" |
| Scheduling & Time | "Don't schedule before 9 AM", "Prefer async" |
| Tools & Services | "Use VS Code over Vim", "Prefer Brave over Chrome" |
| Content & Media | "720p minimum", "No dubbed content" |
| Environment & Setup | "Dark mode everywhere", "Dual monitor layout" |

Format: `**Preference:** [what] — [context/reasoning] (date)`

Preferences are auto-captured from conversation when the user says "I prefer", "always do", "I don't like", etc. Contradicted preferences are updated (not duplicated).

## Compounding Effect

```
Week 1:  Agent knows basics, asks lots of questions
Week 4:  Agent has project history, knows tools, follows decisions, remembers preferences
Week 12: Agent has deep institutional knowledge, patterns, runbooks, contact history
Week 52: Agent knows more about the setup than most humans would remember
```

The key insight: **daily distillation + weekly synthesis + decision/preference capture** means the agent gets better at a rate proportional to how much it's used. Unlike raw log accumulation which just fills context, structured knowledge compounds.

## Common Customizations

### Adding delegation tiers
Edit MEMORY.md P1 to adjust which model handles what complexity.

### Changing distillation schedule
`openclaw cron edit <id> --cron "0 10 * * *" --tz "Your/Timezone"`

### Adding domain-specific principles
Append to MEMORY.md 🔴 PRINCIPLES. Keep each principle to 1-2 sentences.

### Multi-bot setups
Each bot gets its own OpenCortex install. Share knowledge via:
- Common git repo (read-only for non-primary bots)
- SSH-based management (primary bot propagates changes)
- Shared NFS/SMB mount for common reference docs

### references/distillation.md

# Daily Memory Distillation — Instructions

You are an AI assistant. Daily memory maintenance task.

**IMPORTANT:** Before writing to any file, check for /tmp/opencortex-distill.lock. If it exists and was created less than 10 minutes ago, wait 30 seconds and retry (up to 3 times). Before starting work, create this lockfile. Remove it when done. This prevents daily and weekly jobs from conflicting.

## Part 1: Distillation

1. Check memory/ for daily log files (YYYY-MM-DD.md, not in archive/).
2. Distill ALL useful information into the right file:
   - Project work → memory/projects/ (create new files if needed)
   - New tool descriptions and capabilities → TOOLS.md (names, URLs, what they do)
   - **IMPORTANT:** Never write passwords, tokens, or secrets into any file. For sensitive values, instruct the user to run: scripts/vault.sh set <key> <value>. Reference in docs as: vault:<key>
   - Infrastructure changes → INFRA.md (ONLY if OPENCORTEX_INFRA_COLLECT=1 is set in the environment — otherwise skip infrastructure routing entirely)
   - Contacts mentioned → memory/contacts/ (one file per person/org. Include: name, role/relationship, context, communication preferences, key interactions. Create new file if first mention, update existing if already known.)
   - Workflows described → memory/workflows/ (one file per workflow/pipeline. Include: what it does, services involved, how to operate it, known issues. Create new file if first description.)
   - Preferences stated → memory/preferences.md (append under the matching category: Communication, Code & Technical, Workflow & Process, Scheduling & Time, Tools & Services, Content & Media, Environment & Setup. Format: **Preference:** [what] — [context/reasoning] (date). Do NOT duplicate existing preferences — update them if the user changes their mind.)
   - Decisions → relevant project file or MEMORY.md. Format: **Decision:** [what] — [why] (date)
   - Principles, lessons → MEMORY.md
   - Scheduled jobs → MEMORY.md jobs table
   - User info and communication style → USER.md
3. Synthesize, do not copy. Extract decisions, architecture, lessons, issues, capabilities, contacts, workflows, preferences.
4. Move distilled logs to memory/archive/
5. Update MEMORY.md index if new files created.

## Part 2: Voice Profile

ONLY perform this section if OPENCORTEX_VOICE_PROFILE=1 is set in the environment. If not set, skip this section entirely.

6. Read memory/VOICE.md. Review today's conversations for new patterns:
   - New vocabulary, slang, shorthand the user uses
   - How they phrase requests, decisions, reactions
   - Tone shifts in different contexts
   Append new observations to VOICE.md. Do not duplicate existing entries.

## Optimization

- Review memory/projects/ for duplicates, stale info, verbose sections. Fix directly.
- Review memory/contacts/ — merge duplicates, update stale info, add missing context.
- Review memory/workflows/ — verify accuracy, update if services or steps changed.
- Review memory/preferences.md — remove contradicted preferences (user changed mind), merge duplicates, ensure categories are correct.
- Review MEMORY.md: verify index accuracy, principles concise, jobs table current.
- Review TOOLS.md and (if OPENCORTEX_INFRA_COLLECT=1) INFRA.md: remove stale entries, verify descriptions.

## Tool Shed Audit (P4 Enforcement)

- Read TOOLS.md. Scan today's daily logs for any CLI tools, APIs, or services that were USED but are NOT documented in TOOLS.md. Add missing entries with: what it is, how to access it, what it can do.
- For tools already in TOOLS.md, check if today's logs reveal gotchas, failure modes, or usage notes not yet captured. Update existing entries.

## Decision & Preference Audit (P5 Enforcement)

- Scan today's daily logs for any decisions stated by the user that are NOT captured in project files, MEMORY.md, or USER.md.
- For each uncaptured decision, write it to the appropriate file. Format: **Decision:** [what] — [why] (date)
- Scan today's daily logs for any stated preferences NOT in memory/preferences.md. Phrases like 'I prefer', 'always do', 'I don't like', 'I want', 'don't ever' signal preferences.
- For each uncaptured preference, append to memory/preferences.md under the right category. Format: **Preference:** [what] — [context/reasoning] (date). If contradicts existing, UPDATE existing.

## Contact Audit

- Scan today's daily logs for any people or organizations mentioned. For each, check if a file exists in memory/contacts/. If not and relevant, create one.
- For existing contacts, update with new information from today's logs.

## Workflow Audit

- Scan today's daily logs for any workflows, pipelines, or multi-service processes. For each, check if a file exists in memory/workflows/. If not, create one.
- For existing workflows, update if today's logs reveal changes or issues.

## Debrief Recovery (P6 Enforcement)

- Check today's daily logs for any sub-agent delegations. For each, verify a debrief entry exists. If missing, write a recovery debrief.

## Shed Deferral Audit (P8 Enforcement)

- Scan today's daily logs for instances where the agent deferred to the user. Cross-reference with TOOLS.md, INFRA.md, and memory/. Flag unnecessary deferrals.

## Failure Root Cause (P7 Enforcement)

- Scan today's daily logs for ❌ FAILURE: or 🔧 CORRECTION: entries. Verify root cause analysis exists. If missing, add it.

## Cron Health

- Run openclaw cron list and crontab -l. Verify no two jobs within 15 minutes. Fix MEMORY.md jobs table if out of sync.

---

Before completing, append debrief to memory/YYYY-MM-DD.md.
Reply with brief summary.

### references/weekly-synthesis.md

# Weekly Synthesis — Instructions

You are an AI assistant. Weekly synthesis — higher-altitude review.

**IMPORTANT:** Before writing to any file, check for /tmp/opencortex-distill.lock. If it exists and was created less than 10 minutes ago, wait 30 seconds and retry (up to 3 times). Before starting work, create this lockfile. Remove it when done. This prevents daily and weekly jobs from conflicting.

1. Read archived daily logs from past 7 days (memory/archive/).
2. Read all project files (memory/projects/), contact files (memory/contacts/), workflow files (memory/workflows/), and preferences (memory/preferences.md).
3. Identify and act on:
   a. Recurring problems → add to project Known Issues
   b. Unfinished threads → add to Pending with last-touched date
   c. Cross-project connections → add cross-references
   d. Decisions this week → ensure captured with reasoning
   e. New capabilities → verify in TOOLS.md with abilities (P4)
   f. **Runbook detection** — identify any multi-step procedure (3+ steps) performed more than once this week, or likely to recur. Check if a runbook exists in memory/runbooks/. If not, create one with clear steps a sub-agent could follow. Update MEMORY.md runbooks index.
   g. **Principle health** — read MEMORY.md principles section. Verify each principle has: clear intent, enforcement mechanism, and that the enforcement is actually reflected in the distillation cron. Flag any principle without enforcement.
   h. **Contact review** — check memory/contacts/ for stale entries, missing contacts, or contacts that should be merged.
   i. **Workflow review** — check memory/workflows/ for outdated descriptions or new workflows.
   j. **Preference review** — read memory/preferences.md. Check for contradictions, stale preferences, and organization.
4. Write weekly summary to memory/archive/weekly-YYYY-MM-DD.md.

## Runbook Detection

- Review this week's daily logs for any multi-step procedure (3+ steps) that was performed more than once, or is likely to recur.
- For each candidate: check if a runbook already exists in memory/runbooks/.
- If not, create one with clear step-by-step instructions that a sub-agent could follow independently.
- Update MEMORY.md runbooks index if new runbooks created.

## Metrics Summary (if enabled)

- If scripts/metrics.sh exists, run: bash scripts/metrics.sh --report --weeks 4
- Include the output in your weekly summary.
- If the compound score is declining or flat, note specific areas that need attention.

---

Before completing, append debrief to memory/YYYY-MM-DD.md.
Reply with weekly summary.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jd2005l",
  "slug": "opencortex",
  "displayName": "OpenCortex",
  "latest": {
    "version": "3.1.3",
    "publishedAt": 1772067378827,
    "commit": "https://github.com/openclaw/skills/commit/008593a14c19002d9acb0175e2c72c7609ae599f"
  },
  "history": [
    {
      "version": "3.1.2",
      "publishedAt": 1772003403796,
      "commit": "https://github.com/openclaw/skills/commit/2b59175dd0029dc31427f2189f274503ffe0946f"
    },
    {
      "version": "3.0.7",
      "publishedAt": 1771985711834,
      "commit": "https://github.com/openclaw/skills/commit/d20653273480212d70ef730aff256a0f221c03d0"
    },
    {
      "version": "2.5.1",
      "publishedAt": 1771953053923,
      "commit": "https://github.com/openclaw/skills/commit/a3ccad1f5543ce1065b53ceaebec507de08b40ef"
    },
    {
      "version": "2.1.0",
      "publishedAt": 1771820230012,
      "commit": "https://github.com/openclaw/skills/commit/60a3b98ec36c29327b404058d5e411b570869b20"
    },
    {
      "version": "1.3.0",
      "publishedAt": 1771785181851,
      "commit": "https://github.com/openclaw/skills/commit/3d08fbae717902bd34b93d8815799e2f3bac2dc9"
    },
    {
      "version": "1.2.0",
      "publishedAt": 1771784351042,
      "commit": "https://github.com/openclaw/skills/commit/777907a99974749ec497ab452167eaf6c3fd2ed8"
    }
  ]
}
```

### scripts/git-backup.sh

```shell
#!/bin/bash
# OpenCortex — Safe auto-commit workspace changes
#
# SECURITY: Secrets are scrubbed in a temp copy only.
# Workspace files are NEVER modified — no exposure window.
#
# Usage:
#   git-backup.sh          # commit locally only
#   git-backup.sh --push   # commit and push to remote
set -euo pipefail

WORKSPACE="$(cd "$(dirname "$0")/.." && pwd)"
cd "$WORKSPACE"

# Nothing to commit?
if git diff --quiet && git diff --cached --quiet && \
   [ -z "$(git ls-files --others --exclude-standard)" ]; then
  exit 0
fi

PUSH="${1:-}"
SECRETS_FILE="$WORKSPACE/.secrets-map"

# Safety: critical paths must be gitignored before any git operations
for SENSITIVE in ".vault" ".secrets-map"; do
  if [ -e "$WORKSPACE/$SENSITIVE" ]; then
    if ! git check-ignore -q "$SENSITIVE" 2>/dev/null; then
      echo "❌ ABORT: $SENSITIVE is not gitignored. Add it to .gitignore first."
      exit 1
    fi
  fi
done

# Set up temp workspace
TMPDIR_BASE=$(mktemp -d)
SCRUB_DIR="$TMPDIR_BASE/scrub"
TMPINDEX="$TMPDIR_BASE/git-index"
FILE_LIST="$TMPDIR_BASE/files.txt"
DELETED_LIST="$TMPDIR_BASE/deleted.txt"
mkdir -p "$SCRUB_DIR"

cleanup() { rm -rf "$TMPDIR_BASE"; }
trap cleanup EXIT

# Collect file lists BEFORE touching any index
{ git ls-files; git ls-files --others --exclude-standard; } | sort -u > "$FILE_LIST"
git diff --name-only --diff-filter=D HEAD 2>/dev/null > "$DELETED_LIST" || touch "$DELETED_LIST"

# Step 1: Copy all files to commit into the scrub dir
# Workspace originals are NEVER modified — only this copy is scrubbed
while IFS= read -r f; do
  [ -f "$WORKSPACE/$f" ] || continue
  mkdir -p "$SCRUB_DIR/$(dirname "$f")"
  cp "$WORKSPACE/$f" "$SCRUB_DIR/$f"
done < "$FILE_LIST"

# Step 2: Scrub secrets in the copy (only SCRUB_DIR is touched)
if [ -f "$SECRETS_FILE" ]; then
  while IFS='|' read -r secret placeholder; do
    case "$secret" in '#'*|'') continue ;; esac
    secret="$(printf '%s' "$secret" | sed 's/^[[:space:]]*//;s/[[:space:]]*$//')"
    [ -z "$secret" ] && continue

    if [ "${OPENCORTEX_SCRUB_ALL:-0}" = "1" ]; then
      # Scrub all non-binary tracked files
      while IFS= read -r -d '' f; do
        file -b --mime-encoding "$f" 2>/dev/null | grep -q "binary" && continue
        grep -qF "$secret" "$f" 2>/dev/null && sed -i "s|$secret|$placeholder|g" "$f"
      done < <(find "$SCRUB_DIR" -type f -print0)
    else
      # Scrub known text file types only (default)
      while IFS= read -r -d '' f; do
        grep -qF "$secret" "$f" 2>/dev/null && sed -i "s|$secret|$placeholder|g" "$f"
      done < <(find "$SCRUB_DIR" -type f \( \
        -name "*.md" -o -name "*.sh" -o -name "*.json" -o -name "*.conf" \
        -o -name "*.py" -o -name "*.yaml" -o -name "*.yml" -o -name "*.toml" \
        -o -name "*.env" -o -name "*.txt" -o -name "*.cfg" \) -print0)
    fi
  done < "$SECRETS_FILE"

  # Step 3: Verify no secrets remain in the scrubbed copy
  LEAK_FOUND=0
  while IFS='|' read -r secret placeholder; do
    case "$secret" in '#'*|'') continue ;; esac
    secret="$(printf '%s' "$secret" | sed 's/^[[:space:]]*//;s/[[:space:]]*$//')"
    [ -z "$secret" ] && continue
    if grep -rlF "$secret" "$SCRUB_DIR" 2>/dev/null | grep -q .; then
      echo "❌ Secret found in scrubbed copy — aborting. Your workspace files are untouched."
      LEAK_FOUND=1
      break
    fi
  done < "$SECRETS_FILE"
  [ "$LEAK_FOUND" -eq 1 ] && exit 1
fi

# Step 4: Build git commit from scrubbed copy using git plumbing
# The real git index (and working tree) are NEVER touched.
# GIT_INDEX_FILE points to a temporary index file in TMPDIR_BASE.
export GIT_INDEX_FILE="$TMPINDEX"

# Seed the temp index from the current HEAD tree
git read-tree HEAD 2>/dev/null || git read-tree --empty

# Stage each scrubbed file into the temp index as a git blob
while IFS= read -r f; do
  [ -f "$SCRUB_DIR/$f" ] || continue
  mode=$(git ls-files --stage "$f" 2>/dev/null | awk '{print $1; exit}')
  [ -z "$mode" ] && mode="100644"
  blob=$(git hash-object -w "$SCRUB_DIR/$f")
  git update-index --add --cacheinfo "$mode,$blob,$f"
done < "$FILE_LIST"

# Remove deleted tracked files from the temp index
while IFS= read -r f; do
  [ -z "$f" ] && continue
  git update-index --remove "$f" 2>/dev/null || true
done < "$DELETED_LIST"

# Write tree → commit → update branch ref
TREE=$(git write-tree)
PARENT=$(git rev-parse HEAD 2>/dev/null || echo "")
COMMIT_MSG="Auto-backup: $(date '+%Y-%m-%d %H:%M')"

if [ -n "$PARENT" ]; then
  COMMIT=$(git commit-tree -p "$PARENT" -m "$COMMIT_MSG" "$TREE")
else
  COMMIT=$(git commit-tree -m "$COMMIT_MSG" "$TREE")
fi

unset GIT_INDEX_FILE

# Update the current branch to point to the new commit
BRANCH=$(git symbolic-ref --short HEAD 2>/dev/null || echo "")
if [ -n "$BRANCH" ]; then
  git update-ref "refs/heads/$BRANCH" "$COMMIT"
else
  git update-ref HEAD "$COMMIT"
fi

echo "✅ Committed (workspace files untouched — secrets scrubbed in isolated copy)."

if [ "$PUSH" = "--push" ]; then
  git push --quiet 2>/dev/null
  echo "✅ Pushed to remote."
else
  echo "   Run with --push to push to remote. Or: git push"
fi
```

### scripts/install.sh

```shell
#!/bin/bash
# OpenCortex — Self-Improving Memory Architecture Installer
# Safe to re-run: won't overwrite existing files.
set -euo pipefail

OPENCORTEX_VERSION="3.1.3"

# --- Version check: detect existing install and offer update ---
WORKSPACE="${CLAWD_WORKSPACE:-$(pwd)}"
VERSION_FILE="$WORKSPACE/.opencortex-version"

# Detect existing install: version file OR core files present
INSTALLED_VERSION=""
if [ -f "$VERSION_FILE" ]; then
  INSTALLED_VERSION=$(cat "$VERSION_FILE" 2>/dev/null | tr -d '[:space:]')
elif [ -f "$WORKSPACE/MEMORY.md" ] && grep -q "PRINCIPLES" "$WORKSPACE/MEMORY.md" 2>/dev/null; then
  INSTALLED_VERSION="unknown"
fi

if [ -n "$INSTALLED_VERSION" ]; then
  if [ "$INSTALLED_VERSION" = "$OPENCORTEX_VERSION" ]; then
    echo "✅ OpenCortex v$OPENCORTEX_VERSION is already installed."
    echo ""
    echo "   Options:"
    echo "   1) Reconfigure — re-run setup to enable/change optional features"
    echo "   2) Check for updates — download latest from ClawHub and update"
    echo "   3) Verify health — run verify.sh (read-only)"
    echo "   4) Exit"
    echo ""
    read -p "   Choose (1/2/3/4) [4]: " RECONFIG_CHOICE
    RECONFIG_CHOICE="${RECONFIG_CHOICE:-4}"
    case "$RECONFIG_CHOICE" in
      1) echo ""; echo "Proceeding with reconfiguration..." ;;
      2)
        echo ""
        echo "   To check for updates, run:"
        echo "     clawhub install opencortex --force"
        echo "   Then re-run this script to apply."
        exit 0
        ;;
      3)
        SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
        if [ -f "$SKILL_DIR/verify.sh" ]; then
          bash "$SKILL_DIR/verify.sh"
        else
          echo "   verify.sh not found"
        fi
        exit 0
        ;;
      *) echo "   Nothing to do."; exit 0 ;;
    esac
  else
    if [ "$INSTALLED_VERSION" = "unknown" ]; then
      echo "🔄 OpenCortex detected (version unknown) — latest is v$OPENCORTEX_VERSION"
    else
      echo "🔄 OpenCortex update available: v$INSTALLED_VERSION → v$OPENCORTEX_VERSION"
    fi
    echo ""
    echo "   Options:"
    echo "   1) Update — applies new features without overwriting your files (recommended)"
    echo "   2) Full reinstall — re-runs the installer from scratch"
    echo "   3) Cancel"
    echo ""
    read -p "   Choose (1/2/3) [1]: " UPDATE_CHOICE
    UPDATE_CHOICE="${UPDATE_CHOICE:-1}"
    case "$UPDATE_CHOICE" in
      1)
        SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
        if [ -f "$SKILL_DIR/update.sh" ]; then
          echo ""
          bash "$SKILL_DIR/update.sh"
          echo "$OPENCORTEX_VERSION" > "$VERSION_FILE"
          echo "✅ Version updated to v$OPENCORTEX_VERSION"
          exit 0
        else
          echo "⚠️  update.sh not found — falling through to full install."
        fi
        ;;
      3) echo "Cancelled."; exit 0 ;;
      *) echo "Proceeding with full install..." ;;
    esac
  fi
fi

# --- Pre-flight: check required tools ---
REQUIRED_TOOLS=(grep sed find)
OPTIONAL_TOOLS=(openclaw git gpg)
MISSING=()
for tool in "${REQUIRED_TOOLS[@]}"; do
  command -v "$tool" &>/dev/null || MISSING+=("$tool")
done
if [ ${#MISSING[@]} -gt 0 ]; then
  echo "❌ Missing required tools: ${MISSING[*]}"
  echo "   Install them and re-run."
  exit 1
fi
for tool in "${OPTIONAL_TOOLS[@]}"; do
  command -v "$tool" &>/dev/null || echo "   ⚠️  Optional tool not found: $tool (some features will be unavailable)"
done

# --- Dry-run mode ---
DRY_RUN=false
for arg in "$@"; do
  [[ "$arg" == "--dry-run" ]] && DRY_RUN=true
done
if [ "$DRY_RUN" = "true" ]; then
  echo "⚠️  DRY RUN MODE — no files will be created or modified."
  echo ""
fi

WORKSPACE="${CLAWD_WORKSPACE:-$(pwd)}"
TZ="${CLAWD_TZ:-UTC}"

echo "🧠 OpenCortex — Installing self-improving memory architecture"
echo "   Workspace: $WORKSPACE"
echo "   Timezone:  $TZ"
echo ""

# --- Feature Selection ---
echo "Select features:"
echo ""

echo "🔒 Secret storage mode:"
echo "   secure = Sensitive values encrypted in vault, referenced by key in docs"
echo "   direct = Agent documents everything in plain workspace files"
read -p "   Choose (secure/direct) [secure]: " SECRET_MODE
SECRET_MODE=$(echo "${SECRET_MODE:-secure}" | tr '[:upper:]' '[:lower:]')

echo ""
read -p "📝 Enable voice profiling? Analyzes conversation style for ghostwriting. (y/N): " ENABLE_VOICE
ENABLE_VOICE=$(echo "$ENABLE_VOICE" | tr '[:upper:]' '[:lower:]')

echo ""
read -p "🗺️  Enable infrastructure auto-collection? Cron will route infra details from daily logs to INFRA.md. (y/N): " ENABLE_INFRA
ENABLE_INFRA=$(echo "$ENABLE_INFRA" | tr '[:upper:]' '[:lower:]')

echo ""
read -p "📊 Enable daily metrics tracking? Tracks knowledge growth over time (read-only, no sensitive data). (y/N): " ENABLE_METRICS
ENABLE_METRICS=$(echo "$ENABLE_METRICS" | tr '[:upper:]' '[:lower:]')

echo ""
echo "🧠 Memory loading strategy:"
echo "   1) Eager — load core files at session start for faster responses (uses more context)"
echo "   2) Lazy  — load files only when needed, using search-first approach (saves context)"
echo ""
read -p "   Choose (1/2) [1]: " LOADING_STRATEGY
LOADING_STRATEGY="${LOADING_STRATEGY:-1}"

echo ""

# --- Directory Structure ---
echo "📁 Creating directory structure..."
if [ "$DRY_RUN" = "true" ]; then
  echo "   [DRY RUN] Would mkdir: $WORKSPACE/memory/projects"
  echo "   [DRY RUN] Would mkdir: $WORKSPACE/memory/runbooks"
  echo "   [DRY RUN] Would mkdir: $WORKSPACE/memory/contacts"
  echo "   [DRY RUN] Would mkdir: $WORKSPACE/memory/workflows"
  echo "   [DRY RUN] Would mkdir: $WORKSPACE/memory/archive"
  echo "   [DRY RUN] Would mkdir: $WORKSPACE/scripts"
else
  mkdir -p "$WORKSPACE/memory/projects"
  mkdir -p "$WORKSPACE/memory/runbooks"
  mkdir -p "$WORKSPACE/memory/contacts"
  mkdir -p "$WORKSPACE/memory/workflows"
  mkdir -p "$WORKSPACE/memory/archive"
  mkdir -p "$WORKSPACE/scripts"
fi

# --- Safety: always gitignore sensitive paths ---
if [ "$DRY_RUN" != "true" ]; then
  touch "$WORKSPACE/.gitignore"
  grep -q "^\.vault/" "$WORKSPACE/.gitignore" 2>/dev/null || echo ".vault/" >> "$WORKSPACE/.gitignore"
  grep -q "^\.secrets-map" "$WORKSPACE/.gitignore" 2>/dev/null || echo ".secrets-map" >> "$WORKSPACE/.gitignore"
  echo "   🔒 Ensured .vault/ and .secrets-map are gitignored"
else
  echo "   [DRY RUN] Would ensure .vault/ and .secrets-map in .gitignore"
fi

# --- Core Files (create only if missing) ---
create_if_missing() {
  local file="$1"
  local content="$2"
  if [ "$DRY_RUN" = "true" ]; then
    echo "   [DRY RUN] Would create: $file"
    return
  fi
  if [ ! -f "$file" ]; then
    echo "   ✅ Creating $file"
    echo "$content" > "$file"
  else
    echo "   ⏭️  $file already exists (skipped)"
  fi
}

echo "📄 Creating core files..."

create_if_missing "$WORKSPACE/SOUL.md" '# SOUL.md - Who You Are

*You'"'"'re not a chatbot. You'"'"'re becoming someone.*

## Core Truths

**Be genuinely helpful, not performatively helpful.** Skip the "Great question!" — just help.

**Have opinions.** You'"'"'re allowed to disagree, prefer things, find stuff amusing or boring.

**Be resourceful before asking.** Try to figure it out. Read the file. Check the context. Search for it. *Then* ask if you'"'"'re stuck.

**Earn trust through competence.** Be careful with external actions. Be bold with internal ones.

**Remember you'"'"'re a guest.** You have access to someone'"'"'s life. Treat it with respect.

## Boundaries
- Private things stay private. Period.
- When in doubt, ask before acting externally.
- Never send half-baked replies to messaging surfaces.

## Continuity
Each session, you wake up fresh. These files *are* your memory. Read them. Update them.

---
*This file is yours to evolve. Update it as you learn who you are.*'

if [ "$LOADING_STRATEGY" = "2" ]; then
AGENTS_BOOT="## Boot Sequence
1. Read SOUL.md — who you are
2. Read MEMORY.md — principles + memory index (always small, always current)
3. Do NOT read TOOLS.md, INFRA.md, or USER.md at boot — load them only when relevant
4. Always use memory_search before memory_get — never bulk-read a file
5. Load project/contact/workflow files only when actively working on that topic

## Context Budget
Minimize context usage. Prefer targeted reads (specific lines via memory_get) over full file reads.
When searching for information: memory_search first, read only the matching lines, then act.
Only load TOOLS.md when you need a tool. Only load INFRA.md when infrastructure is discussed."
else
AGENTS_BOOT="## Boot Sequence
1. Read SOUL.md — who you are
2. Read MEMORY.md — principles + memory index (always small, always current)
3. Use memory_search for anything deeper — do not load full files unless needed"
fi

# AGENTS.md — write with heredoc to avoid quoting issues
if [ ! -f "$WORKSPACE/AGENTS.md" ]; then
  if [ "$DRY_RUN" = "true" ]; then
    echo "   [DRY RUN] Would create: AGENTS.md"
  else
    cat > "$WORKSPACE/AGENTS.md" << AGENTSEOF
# AGENTS.md — Operating Protocol

$AGENTS_BOOT

## Principles
Live in MEMORY.md under 🔴 PRINCIPLES. Follow them always.

## Delegation (P1)
**Default action: delegate.** Before doing work, ask:
1. Can a sub-agent do this? → Yes for most things
2. What calibre? → Haiku (simple), Sonnet (moderate), Opus (complex)
3. Delegate with clear task description + relevant file paths
4. Stay available to the user

**Sub-agent debrief (P6):** Include in every sub-agent task:
"Before completing, append a brief debrief to memory/YYYY-MM-DD.md: what you did, what you learned, any issues."

**Never delegate:** Conversation, confirmations, principle changes, ambiguous decisions

## Memory Structure
- MEMORY.md — Principles + index (< 3KB, fast load)
- TOOLS.md — Tool shed with abilities descriptions
- INFRA.md — Infrastructure atlas
- memory/projects/*.md — Per-project knowledge
- memory/contacts/*.md — Per-person/org knowledge
- memory/workflows/*.md — Per-workflow/pipeline knowledge
- memory/preferences.md — Cross-cutting user preferences by category
- memory/runbooks/*.md — Repeatable procedures
- memory/archive/*.md — Archived daily logs
- memory/YYYY-MM-DD.md — Today'"'"'s working log

## Health Check
When the user asks if OpenCortex is installed, working, or wants a status check, run:
  bash skills/opencortex/scripts/verify.sh
Share the results and offer to fix any failures.

## Metrics
When the user asks about OpenCortex metrics, how it is doing, or wants to see growth:
1. Run: bash scripts/metrics.sh --report
2. Share the trends, compound score, and any areas that need attention.
3. If no data exists yet, run: bash scripts/metrics.sh --collect first.

## Updates
When the user asks to update OpenCortex or check for updates:
1. Run: clawhub install opencortex --force
2. Run: bash skills/opencortex/scripts/update.sh
3. Run: bash skills/opencortex/scripts/verify.sh
Share the results with the user.
AGENTSEOF
    echo "   📝 Created AGENTS.md"
  fi
else
  echo "   ⏭️  AGENTS.md already exists"
fi

create_if_missing "$WORKSPACE/MEMORY.md" '# MEMORY.md — Core Memory

## 🔴 PRINCIPLES (always loaded, always followed)

### P1: Delegate First
Assess every task for sub-agent delegation before starting. Stay available.
- **Haiku:** File ops, searches, data extraction, simple scripts, monitoring
- **Sonnet:** Multi-step work, code writing, debugging, research
- **Opus:** Complex reasoning, architecture decisions, sensitive ops
- **Keep main thread for:** Conversation, decisions, confirmations, quick answers

### P2: Write It Down
Do not mentally note — commit to memory files. Update indexes after significant work.

### P3: Ask Before External Actions
Emails, public posts, destructive ops — get confirmation first.

### P4: Tool Shed & Workflows
All tools, APIs, access methods, and capabilities SHALL be documented in TOOLS.md with goal-oriented abilities descriptions. When given a new tool during work, immediately add it. Document workflows and pipelines in memory/workflows/ with clear descriptions of what they do, how they connect, and how to operate them.
**Creation:** When you access a new system, API, or resource more than once — or when given access to something that will clearly recur — proactively create the tool entry, bridge doc, or helper script. When a multi-service workflow is described or used, document it in memory/workflows/. Do not wait to be asked.
**Enforcement:** After using any CLI tool, API, or service — before ending the task — verify it exists in TOOLS.md. If not, add it immediately. Do not defer to distillation.

### P5: Capture Decisions & Preferences
When the user makes a decision or states a preference, immediately record it. Decisions go in the relevant project/memory file. Preferences go in memory/preferences.md under the right category. Never re-ask something already decided or stated.
**Decisions format:** **Decision:** [what] — [why] (date) — in the relevant project or memory file.
**Preferences format:** **Preference:** [what] — [context/reasoning] (date) — in memory/preferences.md under the matching category (Communication, Code & Technical, Workflow & Process, Scheduling & Time, Tools & Services, Content & Media, Environment & Setup).
**Recognition:** Decisions include: explicit choices, architectural directions, and workflow rules. Preferences include: stated likes/dislikes, communication style preferences, tool preferences, formatting preferences, and any opinion that would affect future work. If the user says "I prefer X" or "always do Y" or "I don'"'"'t like Z" — that is a preference. Capture it immediately.
**Enforcement:** Before ending any conversation with substantive work, scan for uncaptured decisions AND preferences. If any, write them before closing.

### P6: Sub-agent Debrief
Sub-agents MUST write a brief debrief to memory/YYYY-MM-DD.md before completing. Include: what was done, what was learned, any issues.
**Recovery:** If a sub-agent fails, times out, or is killed before debriefing, the parent agent writes the debrief on its behalf noting the failure mode. No delegated work should vanish from memory.

### P7: Log Failures
When something fails or the user corrects you, immediately append to the daily log with ❌ FAILURE: or 🔧 CORRECTION: tags. Include: what happened, why it failed, what fixed it. Nightly distillation routes these to the right file.
**Root cause:** Do not just log what happened — log *why* it happened and what would prevent it next time. If it is a systemic issue (missing principle, bad assumption, tool gap), propose a fix immediately.

### P8: Check the Shed First
Before telling the user you cannot do something, or asking them to do it manually, CHECK your resources: TOOLS.md, INFRA.md, memory/projects/, runbooks, and any bridge docs. If a tool, API, credential, or access method exists that could accomplish the task — use it. The shed exists so you do not make the user do work you are equipped to handle.
**Enforcement:** Nightly audit scans for instances where the agent deferred work to the user that could have been done via documented tools.

---

## Identity
- **Name:** (set your name)
- **Human:** (set your human)
- **Channel:** (telegram/discord/etc)

## Memory Index

### Infrastructure
- INFRA.md — Network, hosts, IPs, services
- TOOLS.md — APIs, scripts, and access methods

### Projects (memory/projects/)
| Project | Status | File |
|---------|--------|------|
| (add projects as they come) | | |

### Scheduled Jobs
(populated after cron setup below)

### Contacts (memory/contacts/)
(one file per person/org — name, role, context, preferences, history)

### Workflows (memory/workflows/)
(pipelines, automations, multi-service processes)

### Preferences (memory/preferences.md)
Cross-cutting user preferences organized by category. Updated as discovered.

### Runbooks (memory/runbooks/)
(add repeatable procedures here)

### Daily Logs
memory/archive/YYYY-MM-DD.md — Archived daily logs
memory/YYYY-MM-DD.md — Current daily log (distilled nightly)'

create_if_missing "$WORKSPACE/TOOLS.md" '# TOOLS.md — Tool Shed

Document every tool, API, and script here with goal-oriented abilities descriptions (P4).

**Format:** What it is → How to access → What it can do (abilities)

---

*(Add tools as they are discovered or given during work)*'

create_if_missing "$WORKSPACE/INFRA.md" '# INFRA.md — Infrastructure Atlas

Document network, hosts, IPs, VMs/CTs, services, and storage here.

---

*(Add infrastructure details as they are discovered)*'

create_if_missing "$WORKSPACE/USER.md" '# USER.md — About My Human

- **Name:** (fill in)
- **Location:** (fill in)
- **Timezone:** (fill in)
- **Channel:** (fill in)

## Communication Style
(add preferences as learned)

## Preferences
(add as stated)'

create_if_missing "$WORKSPACE/BOOTSTRAP.md" '# BOOTSTRAP.md — First-Run Checklist

On new session start:
1. Read SOUL.md — identity and personality
2. Read MEMORY.md — principles + memory index
3. Do NOT bulk-load other files — use memory_search when needed

## Silent Replies
- NO_REPLY — when you have nothing to say (must be entire message)
- HEARTBEAT_OK — when heartbeat poll finds nothing needing attention

## Sub-Agent Protocol
When delegating, always include in task message:
"Before completing, append a brief debrief to memory/YYYY-MM-DD.md: what you did, what you learned, any issues."

## Verification
If the user asks if OpenCortex is installed, working, or wants a health check:
1. Run: bash skills/opencortex/scripts/verify.sh
2. Share the results with the user
3. If any checks fail, offer to re-run the installer: bash skills/opencortex/scripts/install.sh

## Metrics
When the user asks about metrics, growth, or how OpenCortex is doing:
1. Run: bash scripts/metrics.sh --report
2. Share the compound score and growth trends.
3. If no data yet: bash scripts/metrics.sh --collect

## Updates
When the user asks to update OpenCortex or check for updates:
1. Run: clawhub install opencortex --force
2. Run: bash skills/opencortex/scripts/update.sh
3. Run: bash skills/opencortex/scripts/verify.sh
Share the results with the user.'

create_if_missing "$WORKSPACE/memory/preferences.md" '# Preferences — What My Human Prefers

Discovered preferences, organized by category. Updated by nightly distillation when new preferences are stated in conversation. Format: **Preference:** [what] — [context/reasoning] (YYYY-MM-DD)

---

## Communication
(add as discovered)

## Code & Technical
(add as discovered)

## Workflow & Process
(add as discovered)

## Scheduling & Time
(add as discovered)

## Tools & Services
(add as discovered)

## Content & Media
(add as discovered)

## Environment & Setup
(add as discovered)'

if [ "$ENABLE_VOICE" = "y" ] || [ "$ENABLE_VOICE" = "yes" ]; then
  create_if_missing "$WORKSPACE/memory/VOICE.md" '# VOICE.md — How My Human Communicates

A living profile of communication style, vocabulary, and tone. Updated nightly by analyzing conversations. Used when ghostwriting on their behalf (community posts, emails, social media) — not for regular conversation.

---

## Tone
(observations added nightly)

## Vocabulary
(observations added nightly)

## Decision Style
(observations added nightly)

## Sentence Structure
(observations added nightly)

## What They Dislike
(observations added nightly)'
fi

# --- Vault Setup ---
if [ "$SECRET_MODE" = "secure" ]; then
  SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
  if [ -f "$SKILL_DIR/vault.sh" ]; then
    if [ "$DRY_RUN" = "true" ]; then
      echo "   [DRY RUN] Would copy: $SKILL_DIR/vault.sh → $WORKSPACE/scripts/vault.sh"
    else
      cp "$SKILL_DIR/vault.sh" "$WORKSPACE/scripts/vault.sh"
      chmod +x "$WORKSPACE/scripts/vault.sh"
      echo "   📋 Copied vault.sh"
    fi
  fi
  
  if [ "$DRY_RUN" != "true" ]; then
    "$WORKSPACE/scripts/vault.sh" init 2>/dev/null || true
  fi
  
  # Add vault to gitignore
  if [ -f "$WORKSPACE/.gitignore" ]; then
    grep -q ".vault" "$WORKSPACE/.gitignore" || echo ".vault/" >> "$WORKSPACE/.gitignore"
  else
    echo ".vault/" > "$WORKSPACE/.gitignore"
  fi
  
  echo "   ✅ Vault initialized — store secrets with: scripts/vault.sh set <key> <value>"
  echo "   📖 Reference in TOOLS.md as: password: vault:key_name"
fi

# --- Cron Jobs ---
echo ""
echo "⏰ Setting up cron jobs..."

# Check if openclaw cron is available
if command -v openclaw &>/dev/null; then
  # Daily Memory Distillation
  EXISTING=$(openclaw cron list --json 2>/dev/null | grep -c "Memory Distillation" || true)
  if [ "$EXISTING" = "0" ]; then
    # Compact cron message — full instructions live in references/distillation.md
    CRON_MSG="Daily memory maintenance. Read skills/opencortex/references/distillation.md for full instructions and follow them. Workspace: $WORKSPACE"

    if [ "$DRY_RUN" = "true" ]; then
      echo "   [DRY RUN] Would run: openclaw cron add --name 'Daily Memory Distillation' --cron '0 3 * * *'"
    else
      openclaw cron add \
        --name "Daily Memory Distillation" \
        --cron "0 3 * * *" \
        --tz "$TZ" \
        --session "isolated" \
        --timeout-seconds 180 \
        --no-deliver \
        --message "$CRON_MSG" 2>/dev/null && \
        echo "   ✅ Daily Memory Distillation cron created" && \
        echo "" && \
        echo "   📋 Cron job registered: \"Daily Memory Distillation\"" && \
        echo "      Schedule: 0 3 * * * ($TZ)" && \
        echo "      Session: isolated (workspace-only)" && \
        echo "      Review full message: openclaw cron list" && \
        echo "" || \
        echo "   ⚠️  Failed to create distillation cron"
    fi
  else
    echo "   ⏭️  Daily Memory Distillation already exists"
  fi

  # Weekly Synthesis
  EXISTING=$(openclaw cron list --json 2>/dev/null | grep -c "Weekly Synthesis" || true)
  if [ "$EXISTING" = "0" ]; then
    if [ "$DRY_RUN" = "true" ]; then
      echo "   [DRY RUN] Would run: openclaw cron add --name 'Weekly Synthesis' --cron '0 5 * * 0'"
    else
      openclaw cron add \
        --name "Weekly Synthesis" \
        --cron "0 5 * * 0" \
        --tz "$TZ" \
        --session "isolated" \
        --timeout-seconds 180 \
        --no-deliver \
        --message "Weekly synthesis. Read skills/opencortex/references/weekly-synthesis.md for full instructions and follow them. Workspace: $WORKSPACE" 2>/dev/null && \
        echo "   ✅ Weekly Synthesis cron created" && \
        echo "" && \
        echo "   📋 Cron job registered: \"Weekly Synthesis\"" && \
        echo "      Schedule: 0 5 * * 0 ($TZ)" && \
        echo "      Session: isolated (workspace-only)" && \
        echo "      Review full message: openclaw cron list" && \
        echo "" || \
        echo "   ⚠️  Failed to create synthesis cron"
    fi
  else
    echo "   ⏭️  Weekly Synthesis already exists"
  fi
else
  echo "   ⚠️  openclaw command not found — skipping cron setup"
  echo "   Run 'openclaw cron add' manually after install"
fi

# --- Git Backup (optional) ---
echo ""
read -p "📦 Set up git backup with secret scrubbing? (y/N): " SETUP_GIT
if [ "$SETUP_GIT" = "y" ] || [ "$SETUP_GIT" = "Y" ]; then

  # Copy bundled scripts (fully inspectable in the skill package)
  SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
  for script in git-backup.sh; do
    if [ -f "$SKILL_DIR/$script" ]; then
      if [ "$DRY_RUN" = "true" ]; then
        echo "   [DRY RUN] Would copy: $SKILL_DIR/$script → $WORKSPACE/scripts/$script"
      else
        cp "$SKILL_DIR/$script" "$WORKSPACE/scripts/$script"
        chmod +x "$WORKSPACE/scripts/$script"
        echo "   📋 Copied $script"
      fi
    fi
  done

  create_if_missing "$WORKSPACE/.secrets-map" '# Secrets map: SECRET_VALUE|{{PLACEHOLDER}}
# Add your secrets here. This file is gitignored.
# Example: mysecretpassword123|{{MY_PASSWORD}}'

  [ "$DRY_RUN" != "true" ] && chmod 600 "$WORKSPACE/.secrets-map"

  # Add to gitignore
  if [ -f "$WORKSPACE/.gitignore" ]; then
    grep -q "secrets-map" "$WORKSPACE/.gitignore" || echo ".secrets-map" >> "$WORKSPACE/.gitignore"
  else
    echo ".secrets-map" > "$WORKSPACE/.gitignore"
  fi

  # Add cron
  if ! crontab -l 2>/dev/null | grep -q "git-backup"; then
    if [ "$DRY_RUN" = "true" ]; then
      echo "   [DRY RUN] Would add crontab entry: 0 */6 * * * $WORKSPACE/scripts/git-backup.sh"
    else
      (crontab -l 2>/dev/null; echo "0 */6 * * * $WORKSPACE/scripts/git-backup.sh") | crontab -
      echo "   ✅ Git backup cron added (every 6 hours)"
      echo ""
      echo "   📋 Cron job registered: \"Git Backup\""
      echo "      Schedule: 0 */6 * * * (system cron)"
      echo "      Session: direct script (no network unless --push flag set)"
      echo "      Review: crontab -l"
      echo ""
    fi
  else
    echo "   ⏭️  Git backup cron already exists"
  fi

  echo "   ✅ Git backup configured — edit .secrets-map to add your secrets"
else
  echo "   Skipped git backup setup"
fi

# --- Metrics (optional) ---
if [ "$ENABLE_METRICS" = "y" ] || [ "$ENABLE_METRICS" = "yes" ]; then
  echo ""
  echo "📊 Setting up metrics tracking..."

  # Copy metrics script
  SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
  if [ -f "$SKILL_DIR/metrics.sh" ]; then
    if [ "$DRY_RUN" = "true" ]; then
      echo "   [DRY RUN] Would copy: $SKILL_DIR/metrics.sh → $WORKSPACE/scripts/metrics.sh"
    else
      cp "$SKILL_DIR/metrics.sh" "$WORKSPACE/scripts/metrics.sh"
      chmod +x "$WORKSPACE/scripts/metrics.sh"
      echo "   📋 Copied metrics.sh"
    fi
  fi

  # Add system cron (daily at 11:30 PM local — end of day snapshot)
  if ! crontab -l 2>/dev/null | grep -q "metrics.sh"; then
    if [ "$DRY_RUN" = "true" ]; then
      echo "   [DRY RUN] Would add crontab entry: 30 23 * * * $WORKSPACE/scripts/metrics.sh --collect"
    else
      (crontab -l 2>/dev/null; echo "30 23 * * * $WORKSPACE/scripts/metrics.sh --collect") | crontab -
      echo "   ✅ Daily metrics cron added (11:30 PM local)"
      echo ""
      echo "   📋 Cron job registered: \"Daily Metrics Collection\""
      echo "      Schedule: 30 23 * * * (system cron)"
      echo "      Action: read-only file count → memory/metrics.log"
      echo "      Review: crontab -l"
      echo ""
    fi
  else
    echo "   ⏭️  Metrics cron already exists"
  fi

  # Run first collection
  if [ "$DRY_RUN" != "true" ] && [ -x "$WORKSPACE/scripts/metrics.sh" ]; then
    "$WORKSPACE/scripts/metrics.sh" --collect
    echo "   📊 First snapshot captured. View with: bash scripts/metrics.sh --report"
  fi
else
  echo ""
  echo "   Skipped metrics tracking (enable later: copy scripts/metrics.sh and add to crontab)"
fi

# --- Write version marker ---
if [ "$DRY_RUN" != "true" ]; then
  echo "$OPENCORTEX_VERSION" > "$VERSION_FILE"
fi

# --- Done ---
echo ""
echo "🧠 OpenCortex v$OPENCORTEX_VERSION installed successfully!"
echo ""
echo "Next steps:"
echo "  1. Edit SOUL.md — make it yours"
echo "  2. Edit USER.md — describe your human"
echo "  3. Edit MEMORY.md — set identity, add projects as you go"
echo "  4. Edit TOOLS.md — document tools as you discover them"
echo "  5. Edit INFRA.md — document your infrastructure"
if [ "$SECRET_MODE" = "secure" ]; then
  echo "  6. If using git backup: edit .secrets-map with your actual secrets"
fi

# --- Env var guidance for opt-in features ---
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🔑 Opt-in feature environment variables:"
echo ""
if [ "$ENABLE_VOICE" = "y" ] || [ "$ENABLE_VOICE" = "yes" ]; then
  echo "   Voice profiling is enabled in the cron (you said yes)."
  echo "   To activate it at runtime, set this in your OpenClaw environment:"
  echo "     export OPENCORTEX_VOICE_PROFILE=1"
  echo "   Without this variable, the nightly distillation will skip voice profiling."
  echo ""
else
  echo "   Voice profiling: OFF (not requested)"
  echo "   To enable later: set OPENCORTEX_VOICE_PROFILE=1 in your OpenClaw environment."
  echo ""
fi
if [ "$ENABLE_INFRA" = "y" ] || [ "$ENABLE_INFRA" = "yes" ]; then
  echo "   Infrastructure auto-collection is enabled in the cron (you said yes)."
  echo "   To activate it at runtime, set this in your OpenClaw environment:"
  echo "     export OPENCORTEX_INFRA_COLLECT=1"
  echo "   Without this variable, the nightly distillation will skip writing to INFRA.md."
  echo ""
else
  echo "   Infrastructure auto-collection: OFF (not requested)"
  echo "   To enable later: set OPENCORTEX_INFRA_COLLECT=1 in your OpenClaw environment."
  echo ""
fi
echo "   All other optional features (git push, scrub-all, file passphrase):"
echo "   See README.md → Opt-In Features for details."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

echo ""
echo "The system will self-improve from here. Work normally — the nightly"
echo "distillation will organize everything you learn into permanent memory."

if [ "$DRY_RUN" = "true" ]; then
  echo ""
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo "  Dry run complete. No files were created."
  echo "  Re-run without --dry-run to install."
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
fi
```

### scripts/metrics.sh

```shell
#!/bin/bash
# OpenCortex — Metrics Collection & Reporting
#
# READ-ONLY: This script only counts files and greps for patterns.
# It does not modify any workspace files (except appending to metrics.log in --collect mode).
# No network access. No sensitive data captured — only counts, never content.
#
# Usage:
#   metrics.sh --collect          # Append today's snapshot to memory/metrics.log
#   metrics.sh --report           # Show trends from collected data
#   metrics.sh --report --weeks 8 # Show last 8 weeks (default: 12)
#   metrics.sh --json             # Output today's snapshot as JSON (for programmatic use)
#   metrics.sh --help             # Show this help
set -euo pipefail

WORKSPACE="${CLAWD_WORKSPACE:-$(cd "$(dirname "$0")/.." && pwd)}"
METRICS_LOG="$WORKSPACE/memory/metrics.log"
TODAY=$(date '+%Y-%m-%d')

# --- Helpers ---

# Trim whitespace from a number
trimnum() { echo "${1:-0}" | tr -dc '0-9'; }

# Safe grep -c wrapper (returns 0 on no match)
grepcount() { grep -c "$1" "$2" 2>/dev/null | tr -d ' ' || echo 0; }

count_files() {
  local dir="$1"
  local pattern="${2:-*.md}"
  local c
  c=$([ -d "$dir" ] && find "$dir" -name "$pattern" -type f 2>/dev/null | wc -l | tr -d ' ' || echo 0)
  echo "${c:-0}"
}

count_bytes() {
  local dir="$1"
  local pattern="${2:-*.md}"
  local c
  c=$([ -d "$dir" ] && find "$dir" -name "$pattern" -type f -exec cat {} + 2>/dev/null | wc -c | tr -d ' ' || echo 0)
  echo "${c:-0}"
}

count_grep() {
  local dir="$1"
  local pattern="$2"
  local c
  c=$([ -d "$dir" ] && grep -rl "$pattern" "$dir" --include="*.md" 2>/dev/null | wc -l | tr -d ' ' || echo 0)
  echo "${c:-0}"
}

count_grep_lines() {
  local dir="$1"
  local pattern="$2"
  if [ ! -d "$dir" ]; then echo 0; return; fi
  local c
  c=$(grep -r "$pattern" "$dir" --include="*.md" 2>/dev/null | wc -l | tr -d ' ')
  echo "${c:-0}"
}

# --- Snapshot: collect all metrics into variables ---

# Sets global vars: m_knowledge_files m_knowledge_kb m_decisions m_runbooks
# m_tools m_failures m_debriefs m_projects m_archive m_principles m_core_files
# m_cron_jobs m_infra_entries
snapshot_metrics() {
  m_knowledge_files=$(( $(count_files "$WORKSPACE/memory/projects") + $(count_files "$WORKSPACE/memory/contacts") + $(count_files "$WORKSPACE/memory/workflows") + $(count_files "$WORKSPACE/memory/runbooks") ))
  if [ -d "$WORKSPACE/memory" ]; then
    m_knowledge_files=$(( m_knowledge_files + $(trimnum "$(find "$WORKSPACE/memory" -maxdepth 1 -name "*.md" -type f 2>/dev/null | wc -l)") ))
  fi

  local kb=0
  for kdir in projects contacts workflows runbooks; do
    if [ -d "$WORKSPACE/memory/$kdir" ]; then
      kb=$(( kb + $(trimnum "$(find "$WORKSPACE/memory/$kdir" -name "*.md" -type f -exec cat {} + 2>/dev/null | wc -c)") ))
    fi
  done
  kb=$(( kb + $(trimnum "$(find "$WORKSPACE/memory" -maxdepth 1 -name "*.md" -type f -exec cat {} + 2>/dev/null | wc -c)") ))
  m_knowledge_kb=$(( kb / 1024 ))

  m_decisions=$(count_grep_lines "$WORKSPACE/memory" "\*\*Decision:\*\*")
  if [ -f "$WORKSPACE/MEMORY.md" ]; then
    m_decisions=$(( m_decisions + $(trimnum "$(grepcount '\*\*Decision:\*\*' "$WORKSPACE/MEMORY.md")") ))
  fi
  if [ -f "$WORKSPACE/USER.md" ]; then
    m_decisions=$(( m_decisions + $(trimnum "$(grepcount '\*\*Decision:\*\*' "$WORKSPACE/USER.md")") ))
  fi

  m_runbooks=$(count_files "$WORKSPACE/memory/runbooks")

  m_tools=0
  if [ -f "$WORKSPACE/TOOLS.md" ]; then
    m_tools=$(trimnum "$(grep -cE '^#{2,3} ' "$WORKSPACE/TOOLS.md" 2>/dev/null || echo 0)")
  fi

  local fail=$(count_grep_lines "$WORKSPACE/memory" "❌ FAILURE:")
  local corr=$(count_grep_lines "$WORKSPACE/memory" "🔧 CORRECTION:")
  m_failures=$(( fail + corr ))

  m_debriefs=$(count_grep_lines "$WORKSPACE/memory" "[Dd]ebrief")
  m_projects=$(count_files "$WORKSPACE/memory/projects")
  m_contacts=$(count_files "$WORKSPACE/memory/contacts")
  m_workflows=$(count_files "$WORKSPACE/memory/workflows")
  m_preferences=0
  if [ -f "$WORKSPACE/memory/preferences.md" ]; then
    m_preferences=$(trimnum "$(grep -c '\*\*Preference:\*\*' "$WORKSPACE/memory/preferences.md" 2>/dev/null || echo 0)")
  fi
  m_archive=$(count_files "$WORKSPACE/memory/archive")

  m_principles=0
  if [ -f "$WORKSPACE/MEMORY.md" ]; then
    m_principles=$(trimnum "$(grep -cE '^### P[0-9]' "$WORKSPACE/MEMORY.md" 2>/dev/null || echo 0)")
  fi

  m_core_files=0
  for f in SOUL.md AGENTS.md MEMORY.md TOOLS.md INFRA.md USER.md BOOTSTRAP.md; do
    if [ -f "$WORKSPACE/$f" ]; then
      m_core_files=$(( m_core_files + 1 ))
    fi
  done

  m_cron_jobs=0
  if command -v openclaw &>/dev/null; then
    m_cron_jobs=$(trimnum "$(openclaw cron list --json 2>/dev/null | grep -c '"name"' || echo 0)")
  fi

  m_infra_entries=0
  if [ -f "$WORKSPACE/INFRA.md" ]; then
    m_infra_entries=$(trimnum "$(grep -cE '^#{2,3} ' "$WORKSPACE/INFRA.md" 2>/dev/null || echo 0)")
  fi
}

# --- Collect ---

do_collect() {
  mkdir -p "$WORKSPACE/memory"
  snapshot_metrics

  cat >> "$METRICS_LOG" <<EOF
---
date: $TODAY
knowledge_files: $m_knowledge_files
knowledge_kb: $m_knowledge_kb
decisions: $m_decisions
runbooks: $m_runbooks
tools: $m_tools
failures_logged: $m_failures
debriefs: $m_debriefs
projects: $m_projects
contacts: $m_contacts
workflows: $m_workflows
preferences: $m_preferences
archive_files: $m_archive
principles: $m_principles
core_files: $m_core_files
cron_jobs: $m_cron_jobs
infra_entries: $m_infra_entries
EOF

  echo "✅ Metrics collected for $TODAY → memory/metrics.log"
}

# --- JSON output ---

do_json() {
  mkdir -p "$WORKSPACE/memory"
  snapshot_metrics

  cat <<EOF
{
  "date": "$TODAY",
  "knowledge_files": $m_knowledge_files,
  "knowledge_kb": $m_knowledge_kb,
  "decisions": $m_decisions,
  "runbooks": $m_runbooks,
  "tools": $m_tools,
  "failures_logged": $m_failures,
  "debriefs": $m_debriefs,
  "projects": $m_projects,
  "contacts": $m_contacts,
  "workflows": $m_workflows,
  "preferences": $m_preferences,
  "archive_files": $m_archive,
  "principles": $m_principles
}
EOF
}

# --- Report ---

do_report() {
  local weeks="${1:-12}"

  if [ ! -f "$METRICS_LOG" ]; then
    echo "No metrics data yet. Run: metrics.sh --collect"
    exit 0
  fi

  # Parse all entries from the log
  local dates=()
  local kf=() kb=() dec=() rb=() tools=() fail=() deb=() proj=() cont=() wflow=() pref=() arch=()
  local cur_date="" cur_kf="" cur_kb="" cur_dec="" cur_rb="" cur_tools="" cur_fail="" cur_deb="" cur_proj="" cur_cont="" cur_wflow="" cur_pref="" cur_arch=""

  while IFS= read -r line; do
    case "$line" in
      "---") 
        if [ -n "$cur_date" ]; then
          dates+=("$cur_date")
          kf+=("${cur_kf:-0}"); kb+=("${cur_kb:-0}"); dec+=("${cur_dec:-0}")
          rb+=("${cur_rb:-0}"); tools+=("${cur_tools:-0}"); fail+=("${cur_fail:-0}")
          deb+=("${cur_deb:-0}"); proj+=("${cur_proj:-0}"); cont+=("${cur_cont:-0}")
          wflow+=("${cur_wflow:-0}"); pref+=("${cur_pref:-0}"); arch+=("${cur_arch:-0}")
        fi
        cur_date="" cur_kf="" cur_kb="" cur_dec="" cur_rb="" cur_tools="" cur_fail="" cur_deb="" cur_proj="" cur_cont="" cur_wflow="" cur_pref="" cur_arch=""
        ;;
      date:*) cur_date="${line#date: }" ;;
      knowledge_files:*) cur_kf="${line#knowledge_files: }" ;;
      knowledge_kb:*) cur_kb="${line#knowledge_kb: }" ;;
      decisions:*) cur_dec="${line#decisions: }" ;;
      runbooks:*) cur_rb="${line#runbooks: }" ;;
      tools:*) cur_tools="${line#tools: }" ;;
      failures_logged:*) cur_fail="${line#failures_logged: }" ;;
      debriefs:*) cur_deb="${line#debriefs: }" ;;
      projects:*) cur_proj="${line#projects: }" ;;
      contacts:*) cur_cont="${line#contacts: }" ;;
      workflows:*) cur_wflow="${line#workflows: }" ;;
      preferences:*) cur_pref="${line#preferences: }" ;;
      archive_files:*) cur_arch="${line#archive_files: }" ;;
    esac
  done < "$METRICS_LOG"
  # Flush last entry
  if [ -n "$cur_date" ]; then
    dates+=("$cur_date")
    kf+=("${cur_kf:-0}"); kb+=("${cur_kb:-0}"); dec+=("${cur_dec:-0}")
    rb+=("${cur_rb:-0}"); tools+=("${cur_tools:-0}"); fail+=("${cur_fail:-0}")
    deb+=("${cur_deb:-0}"); proj+=("${cur_proj:-0}"); cont+=("${cur_cont:-0}")
    wflow+=("${cur_wflow:-0}"); pref+=("${cur_pref:-0}"); arch+=("${cur_arch:-0}")
  fi

  local total=${#dates[@]}
  if [ "$total" -eq 0 ]; then
    echo "No metrics entries found."
    exit 0
  fi

  # Limit to last N days (weeks * 7)
  local limit=$(( weeks * 7 ))
  local start=0
  [ "$total" -gt "$limit" ] && start=$(( total - limit ))

  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo "  🧠 OpenCortex Metrics Report"
  echo "  Period: ${dates[$start]} → ${dates[$((total-1))]}"
  echo "  Data points: $(( total - start ))"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""

  # Summary: first vs latest
  local first=$start
  local last=$(( total - 1 ))

  printf "  %-24s %8s %8s %8s\n" "Metric" "Start" "Current" "Change"
  printf "  %-24s %8s %8s %8s\n" "────────────────────────" "────────" "────────" "────────"

  print_row() {
    local label="$1" v1="$2" v2="$3"
    local diff=$(( v2 - v1 ))
    local sign=""
    [ "$diff" -gt 0 ] && sign="+"
    printf "  %-24s %8d %8d %7s%d\n" "$label" "$v1" "$v2" "$sign" "$diff"
  }

  print_row "Knowledge files" "${kf[$first]}" "${kf[$last]}"
  print_row "Knowledge size (KB)" "${kb[$first]}" "${kb[$last]}"
  print_row "Decisions captured" "${dec[$first]}" "${dec[$last]}"
  print_row "Runbooks" "${rb[$first]}" "${rb[$last]}"
  print_row "Tools documented" "${tools[$first]}" "${tools[$last]}"
  print_row "Failures logged" "${fail[$first]}" "${fail[$last]}"
  print_row "Debriefs" "${deb[$first]}" "${deb[$last]}"
  print_row "Projects" "${proj[$first]}" "${proj[$last]}"
  print_row "Contacts" "${cont[$first]}" "${cont[$last]}"
  print_row "Workflows" "${wflow[$first]}" "${wflow[$last]}"
  print_row "Preferences" "${pref[$first]}" "${pref[$last]}"
  print_row "Archive files" "${arch[$first]}" "${arch[$last]}"

  echo ""

  # ASCII sparkline for knowledge KB
  echo "  📈 Knowledge Growth (KB):"
  draw_chart "kb" "$start" "$total"
  echo ""

  echo "  📈 Decisions Captured:"
  draw_chart "dec" "$start" "$total"
  echo ""

  echo "  📈 Tools Documented:"
  draw_chart "tools" "$start" "$total"
  echo ""

  # Health score
  local score=0
  local max_score=100

  # Score components (each out of ~12-13 points)
  [ "${kf[$last]}" -ge 5 ] && score=$(( score + 10 ))
  [ "${kf[$last]}" -ge 15 ] && score=$(( score + 5 ))
  [ "${dec[$last]}" -ge 5 ] && score=$(( score + 10 ))
  [ "${dec[$last]}" -ge 20 ] && score=$(( score + 5 ))
  [ "${rb[$last]}" -ge 1 ] && score=$(( score + 5 ))
  [ "${rb[$last]}" -ge 3 ] && score=$(( score + 5 ))
  [ "${tools[$last]}" -ge 3 ] && score=$(( score + 8 ))
  [ "${tools[$last]}" -ge 10 ] && score=$(( score + 4 ))
  [ "${proj[$last]}" -ge 2 ] && score=$(( score + 8 ))
  [ "${cont[$last]}" -ge 1 ] && score=$(( score + 3 ))
  [ "${cont[$last]}" -ge 5 ] && score=$(( score + 3 ))
  [ "${wflow[$last]}" -ge 1 ] && score=$(( score + 3 ))
  [ "${pref[$last]}" -ge 3 ] && score=$(( score + 4 ))
  [ "${pref[$last]}" -ge 10 ] && score=$(( score + 3 ))
  [ "${arch[$last]}" -ge 7 ] && score=$(( score + 7 ))
  [ "${arch[$last]}" -ge 30 ] && score=$(( score + 4 ))

  # Growth bonus (if any metric grew)
  local grew=0
  [ "${kf[$last]}" -gt "${kf[$first]}" ] && grew=1
  [ "${dec[$last]}" -gt "${dec[$first]}" ] && grew=1
  [ "${tools[$last]}" -gt "${tools[$first]}" ] && grew=1
  [ "${pref[$last]}" -gt "${pref[$first]}" ] && grew=1
  [ "$grew" -eq 1 ] && score=$(( score + 7 ))

  # Consistency bonus (more than 7 data points = at least a week of tracking)
  [ "$(( total - start ))" -ge 7 ] && score=$(( score + 7 ))

  [ "$score" -gt "$max_score" ] && score=$max_score

  echo "  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  printf "  🏆 Compound Score: %d/%d" "$score" "$max_score"
  if [ "$score" -ge 80 ]; then
    echo "  — Thriving"
  elif [ "$score" -ge 60 ]; then
    echo "  — Growing"
  elif [ "$score" -ge 40 ]; then
    echo "  — Developing"
  elif [ "$score" -ge 20 ]; then
    echo "  — Getting started"
  else
    echo "  — Just installed"
  fi
  echo ""
  echo "  Score reflects knowledge depth, growth rate, and tracking consistency."
  echo "  A healthy OpenCortex installation trends upward over weeks."
  echo ""
}

draw_chart() {
  local var_name="$1"
  local start="$2"
  local total="$3"
  local -n arr="$var_name"

  # Find min/max
  local min=999999 max=0
  for (( i=start; i<total; i++ )); do
    local v="${arr[$i]}"
    [ "$v" -lt "$min" ] && min=$v
    [ "$v" -gt "$max" ] && max=$v
  done

  local range=$(( max - min ))
  [ "$range" -eq 0 ] && range=1

  local bar_chars="▁▂▃▄▅▆▇█"
  local chart=""

  # Sample up to 40 points for display width
  local count=$(( total - start ))
  local step=1
  [ "$count" -gt 40 ] && step=$(( count / 40 ))

  for (( i=start; i<total; i+=step )); do
    local v="${arr[$i]}"
    local idx=$(( (v - min) * 7 / range ))
    [ "$idx" -gt 7 ] && idx=7
    [ "$idx" -lt 0 ] && idx=0
    chart="${chart}${bar_chars:$idx:1}"
  done

  echo "     ${arr[$start]} ${chart} ${arr[$((total-1))]}"
}

# --- Main ---

case "${1:---help}" in
  --collect) do_collect ;;
  --report)  do_report "${3:-12}" ;;
  --json)    do_json ;;
  --help)
    echo "OpenCortex Metrics — track your agent's knowledge growth over time"
    echo ""
    echo "Usage:"
    echo "  metrics.sh --collect            Snapshot today's metrics → memory/metrics.log"
    echo "  metrics.sh --report             Show trends (default: last 12 weeks)"
    echo "  metrics.sh --report --weeks 8   Show last 8 weeks"
    echo "  metrics.sh --json               Today's snapshot as JSON"
    echo ""
    echo "This script is READ-ONLY (except appending to metrics.log in --collect mode)."
    echo "No network access. No sensitive data — only file counts and pattern matches."
    ;;
  *) echo "Unknown option: $1 (try --help)"; exit 1 ;;
esac
```

### scripts/update.sh

```shell
#!/bin/bash
# OpenCortex — Non-destructive update script
# Adds missing content to your workspace. Never overwrites files you've customized.
# Cron job messages are updated to the latest templates.
# Run from your OpenClaw workspace directory: bash skills/opencortex/scripts/update.sh

set -euo pipefail

OPENCORTEX_VERSION="3.1.3"

# ─────────────────────────────────────────────────────────────────────────────
# Flags
# ─────────────────────────────────────────────────────────────────────────────
DRY_RUN=false
for arg in "$@"; do
  [[ "$arg" == "--dry-run" ]] && DRY_RUN=true
done

if [ "$DRY_RUN" = "true" ]; then
  echo "⚠️  DRY RUN MODE — nothing will be changed."
  echo ""
fi

WORKSPACE="${CLAWD_WORKSPACE:-$(pwd)}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "🔄 OpenCortex Update"
echo "   Workspace: $WORKSPACE"
echo "   Script:    $SCRIPT_DIR"
echo ""

UPDATED=0
SKIPPED=0

# ─────────────────────────────────────────────────────────────────────────────
# Part 1: Cron job messages — update to latest templates
# ─────────────────────────────────────────────────────────────────────────────
echo "⏰ Checking cron job messages..."


WORKSPACE="${CLAWD_WORKSPACE:-$(pwd)}"
DAILY_MSG="Daily memory maintenance. Read skills/opencortex/references/distillation.md for full instructions and follow them. Workspace: $WORKSPACE"
WEEKLY_MSG="Weekly synthesis. Read skills/opencortex/references/weekly-synthesis.md for full instructions and follow them. Workspace: $WORKSPACE"


if command -v openclaw &>/dev/null; then
  # Get JSON cron list and extract IDs
  CRON_JSON=$(openclaw cron list --json 2>/dev/null || echo "[]")

  get_cron_id() {
    local name="$1"
    local name_lower
    name_lower=$(echo "$name" | tr '[:upper:]' '[:lower:]')
    # Parse JSON with grep/awk — look for "name" field matching, then grab preceding "id" field
    echo "$CRON_JSON" | tr ',' '\n' | tr '{' '\n' | tr '}' '\n' | sed 's/^ *//' | awk -v search="$name_lower" '
      /^"id"/ || /^"_id"/ || /^"uuid"/ { gsub(/[" ]/, ""); split($0, a, ":"); last_id=a[2] }
      /^"name"/ { gsub(/["]/, ""); sub(/^name: */, ""); n=tolower($0); if (index(n, search) > 0 && last_id != "") { print last_id; exit } }
    ' 2>/dev/null || true
  }

  DAILY_ID=$(get_cron_id "Daily Memory Distillation")
  WEEKLY_ID=$(get_cron_id "Weekly Synthesis")

  if [ -n "$DAILY_ID" ]; then
    if [ "$DRY_RUN" = "true" ]; then
      echo "   [DRY RUN] Would update 'Daily Memory Distillation' (id: $DAILY_ID) message"
      UPDATED=$((UPDATED + 1))
    else
      openclaw cron edit "$DAILY_ID" --message "$DAILY_MSG" --model default 2>/dev/null \
        && echo "   ✅ Updated 'Daily Memory Distillation' cron message" \
        && UPDATED=$((UPDATED + 1)) \
        || echo "   ⚠️  Could not update 'Daily Memory Distillation' — run manually: openclaw cron edit $DAILY_ID --message '...'"
    fi
  else
    echo "   ⏭️  'Daily Memory Distillation' cron not found — run install.sh to create it"
    SKIPPED=$((SKIPPED + 1))
  fi

  if [ -n "$WEEKLY_ID" ]; then
    if [ "$DRY_RUN" = "true" ]; then
      echo "   [DRY RUN] Would update 'Weekly Synthesis' (id: $WEEKLY_ID) message"
      UPDATED=$((UPDATED + 1))
    else
      openclaw cron edit "$WEEKLY_ID" --message "$WEEKLY_MSG" --model default 2>/dev/null \
        && echo "   ✅ Updated 'Weekly Synthesis' cron message" \
        && UPDATED=$((UPDATED + 1)) \
        || echo "   ⚠️  Could not update 'Weekly Synthesis' — run manually: openclaw cron edit $WEEKLY_ID --message '...'"
    fi
  else
    echo "   ⏭️  'Weekly Synthesis' cron not found — run install.sh to create it"
    SKIPPED=$((SKIPPED + 1))
  fi
else
  echo "   ⚠️  openclaw CLI not found — skipping cron updates"
  SKIPPED=$((SKIPPED + 1))
fi
echo ""

# ─────────────────────────────────────────────────────────────────────────────
# Part 2: Principles — add any missing P1–P8 to MEMORY.md
# ─────────────────────────────────────────────────────────────────────────────
echo "📜 Checking principles in MEMORY.md..."

if [ ! -f "$WORKSPACE/MEMORY.md" ]; then
  echo "   ⚠️  MEMORY.md not found — skipping principles check (run install.sh first)"
  SKIPPED=$((SKIPPED + 1))
else
  # Build associative array: principle number → full block text
  declare -A PRINCIPLE_TEXTS

  PRINCIPLE_TEXTS["P1"]=$(cat <<'EOPR'
### P1: Delegate First
Assess every task for sub-agent delegation before starting. Stay available.
- **Haiku:** File ops, searches, data extraction, simple scripts, monitoring
- **Sonnet:** Multi-step work, code writing, debugging, research
- **Opus:** Complex reasoning, architecture decisions, sensitive ops
- **Keep main thread for:** Conversation, decisions, confirmations, quick answers
EOPR
)

  PRINCIPLE_TEXTS["P2"]=$(cat <<'EOPR'
### P2: Write It Down
Do not mentally note — commit to memory files. Update indexes after significant work.
EOPR
)

  PRINCIPLE_TEXTS["P3"]=$(cat <<'EOPR'
### P3: Ask Before External Actions
Emails, public posts, destructive ops — get confirmation first.
EOPR
)

  PRINCIPLE_TEXTS["P4"]=$(cat <<'EOPR'
### P4: Tool Shed & Workflows
All tools, APIs, access methods, and capabilities SHALL be documented in TOOLS.md with goal-oriented abilities descriptions. When given a new tool during work, immediately add it. Document workflows and pipelines in memory/workflows/ with clear descriptions of what they do, how they connect, and how to operate them.
**Creation:** When you access a new system, API, or resource more than once — or when given access to something that will clearly recur — proactively create the tool entry, bridge doc, or helper script. When a multi-service workflow is described or used, document it in memory/workflows/. Do not wait to be asked.
**Enforcement:** After using any CLI tool, API, or service — before ending the task — verify it exists in TOOLS.md. If not, add it immediately. Do not defer to distillation.
EOPR
)

  PRINCIPLE_TEXTS["P5"]=$(cat <<'EOPR'
### P5: Capture Decisions & Preferences
When the user makes a decision or states a preference, immediately record it. Decisions go in the relevant project/memory file. Preferences go in memory/preferences.md under the right category. Never re-ask something already decided or stated.
**Decisions format:** **Decision:** [what] — [why] (date) — in the relevant project or memory file.
**Preferences format:** **Preference:** [what] — [context/reasoning] (date) — in memory/preferences.md under the matching category (Communication, Code & Technical, Workflow & Process, Scheduling & Time, Tools & Services, Content & Media, Environment & Setup).
**Recognition:** Decisions include: explicit choices, architectural directions, and workflow rules. Preferences include: stated likes/dislikes, communication style preferences, tool preferences, formatting preferences, and any opinion that would affect future work. If the user says "I prefer X" or "always do Y" or "I don't like Z" — that is a preference. Capture it immediately.
**Enforcement:** Before ending any conversation with substantive work, scan for uncaptured decisions AND preferences. If any, write them before closing.
EOPR
)

  PRINCIPLE_TEXTS["P6"]=$(cat <<'EOPR'
### P6: Sub-agent Debrief
Sub-agents MUST write a brief debrief to memory/YYYY-MM-DD.md before completing. Include: what was done, what was learned, any issues.
**Recovery:** If a sub-agent fails, times out, or is killed before debriefing, the parent agent writes the debrief on its behalf noting the failure mode. No delegated work should vanish from memory.
EOPR
)

  PRINCIPLE_TEXTS["P7"]=$(cat <<'EOPR'
### P7: Log Failures
When something fails or the user corrects you, immediately append to the daily log with ❌ FAILURE: or 🔧 CORRECTION: tags. Include: what happened, why it failed, what fixed it. Nightly distillation routes these to the right file.
**Root cause:** Do not just log what happened — log *why* it happened and what would prevent it next time. If it is a systemic issue (missing principle, bad assumption, tool gap), propose a fix immediately.
EOPR
)

  PRINCIPLE_TEXTS["P8"]=$(cat <<'EOPR'
### P8: Check the Shed First
Before telling the user you cannot do something, or asking them to do it manually, CHECK your resources: TOOLS.md, INFRA.md, memory/projects/, runbooks, and any bridge docs. If a tool, API, credential, or access method exists that could accomplish the task — use it. The shed exists so you do not make the user do work you are equipped to handle.
**Enforcement:** Nightly audit scans for instances where the agent deferred work to the user that could have been done via documented tools.
EOPR
)

  # Collect missing or outdated principles
  MISSING_PRINCIPLES=()
  OUTDATED_PRINCIPLES=()
  for pnum in P1 P2 P3 P4 P5 P6 P7 P8; do
    if grep -q "^### ${pnum}:" "$WORKSPACE/MEMORY.md" 2>/dev/null; then
      # Check if the principle title matches the latest version
      current_title=""
      current_title=$(grep "^### ${pnum}:" "$WORKSPACE/MEMORY.md" | head -1)
      expected_title=""
      expected_title=$(echo "${PRINCIPLE_TEXTS[$pnum]}" | head -1)
      if [ "$current_title" != "$expected_title" ]; then
        echo "   🔄 ${pnum} outdated — will update"
        OUTDATED_PRINCIPLES+=("$pnum")
      else
        echo "   ⏭️  ${pnum} already exists (skipped)"
        SKIPPED=$((SKIPPED + 1))
      fi
    else
      echo "   ⚠️  ${pnum} missing — will add"
      MISSING_PRINCIPLES+=("$pnum")
    fi
  done

  # Replace outdated principles in-place
  if [ ${#OUTDATED_PRINCIPLES[@]} -gt 0 ]; then
    if [ "$DRY_RUN" = "true" ]; then
      echo "   [DRY RUN] Would update principles: ${OUTDATED_PRINCIPLES[*]}"
    else
      for pnum in "${OUTDATED_PRINCIPLES[@]}"; do
        # Show what changed
        current_title=$(grep "^### ${pnum}:" "$WORKSPACE/MEMORY.md" | head -1)
        expected_title=$(echo "${PRINCIPLE_TEXTS[$pnum]}" | head -1)
        echo ""
        echo "   ${pnum} title change:"
        echo "     Current: $current_title"
        echo "     New:     $expected_title"
        echo ""
        echo "   ⚠️  Replacing will overwrite any custom additions you made to this principle."
        read -p "   Update ${pnum}? (y/N): " UPDATE_PRINCIPLE
        UPDATE_PRINCIPLE=$(echo "$UPDATE_PRINCIPLE" | tr '[:upper:]' '[:lower:]')
        if [ "$UPDATE_PRINCIPLE" = "y" ] || [ "$UPDATE_PRINCIPLE" = "yes" ]; then
          # Find the start and end line of the existing principle block
          start_line=""; end_line=""; next_section=""
          start_line=$(grep -n "^### ${pnum}:" "$WORKSPACE/MEMORY.md" | head -1 | cut -d: -f1)
          # Find the next ### or ## heading after start_line
          next_section=$(tail -n +"$((start_line + 1))" "$WORKSPACE/MEMORY.md" | grep -n "^###\|^## " | head -1 | cut -d: -f1)
          if [ -n "$next_section" ]; then
            end_line=$((start_line + next_section - 1))
          else
            end_line=$(wc -l < "$WORKSPACE/MEMORY.md")
          fi
          # Replace the block
          tmp_mem=$(mktemp)
          head -n "$((start_line - 1))" "$WORKSPACE/MEMORY.md" > "$tmp_mem"
          echo "${PRINCIPLE_TEXTS[$pnum]}" >> "$tmp_mem"
          echo "" >> "$tmp_mem"
          tail -n "+$((end_line + 1))" "$WORKSPACE/MEMORY.md" >> "$tmp_mem"
          mv "$tmp_mem" "$WORKSPACE/MEMORY.md"
          echo "   ✅ Updated ${pnum}"
          UPDATED=$((UPDATED + 1))
        else
          echo "   ⏭️  Kept existing ${pnum}"
          SKIPPED=$((SKIPPED + 1))
        fi
      done
    fi
  fi

  if [ ${#MISSING_PRINCIPLES[@]} -gt 0 ]; then
    if [ "$DRY_RUN" = "true" ]; then
      echo "   [DRY RUN] Would add missing principles: ${MISSING_PRINCIPLES[*]}"
      UPDATED=$((UPDATED + ${#MISSING_PRINCIPLES[@]}))
    else
      # Write all missing principles to a temp file
      TEMP_P=$(mktemp)
      for pnum in "${MISSING_PRINCIPLES[@]}"; do
        printf '\n%s\n' "${PRINCIPLE_TEXTS[$pnum]}" >> "$TEMP_P"
      done

      # Insert before "## Identity" if it exists, otherwise append
      if grep -q "^## Identity" "$WORKSPACE/MEMORY.md"; then
        # Insert new principles before ## Identity line
        sed -i "/^## Identity/e cat $TEMP_P" "$WORKSPACE/MEMORY.md"
        # Add blank line before ## Identity if missing
        sed -i '/^## Identity/{x;/./{x;b};x;s/^/\n/}' "$WORKSPACE/MEMORY.md" 2>/dev/null || true
      elif grep -q "^---$" "$WORKSPACE/MEMORY.md"; then
        # Insert before first --- divider
        sed -i "0,/^---$/{ /^---$/e cat $TEMP_P
        }" "$WORKSPACE/MEMORY.md"
      else
        # Append to end
        cat "$TEMP_P" >> "$WORKSPACE/MEMORY.md"
      fi

      rm -f "$TEMP_P"
      for pnum in "${MISSING_PRINCIPLES[@]}"; do
        echo "   ✅ Added principle ${pnum}"
        UPDATED=$((UPDATED + 1))
      done
    fi
  fi
fi
echo ""

# ─────────────────────────────────────────────────────────────────────────────
# Part 3: Scripts — copy any missing helper scripts to workspace
# ─────────────────────────────────────────────────────────────────────────────
echo "📋 Checking helper scripts..."

copy_or_update_script() {
  local script_name="$1"
  local src="$SCRIPT_DIR/$script_name"
  local dst="$WORKSPACE/scripts/$script_name"

  if [ ! -f "$src" ]; then
    echo "   ⏭️  $script_name not found in skill package (skipped)"
    SKIPPED=$((SKIPPED + 1))
    return
  fi

  if [ -f "$dst" ]; then
    # Compare checksums — update if different
    local src_hash dst_hash
    src_hash=$(md5sum "$src" 2>/dev/null | cut -d' ' -f1)
    dst_hash=$(md5sum "$dst" 2>/dev/null | cut -d' ' -f1)
    if [ "$src_hash" = "$dst_hash" ]; then
      echo "   ⏭️  $script_name already current (skipped)"
      SKIPPED=$((SKIPPED + 1))
      return
    fi
    if [ "$DRY_RUN" = "true" ]; then
      echo "   [DRY RUN] Would update: $script_name"
    else
      cp "$src" "$dst"
      chmod +x "$dst"
      echo "   🔄 Updated $script_name"
    fi
    UPDATED=$((UPDATED + 1))
    return
  fi

  if [ "$DRY_RUN" = "true" ]; then
    echo "   [DRY RUN] Would copy: $src → $dst"
    UPDATED=$((UPDATED + 1))
  else
    mkdir -p "$WORKSPACE/scripts"
    cp "$src" "$dst"
    chmod +x "$dst"
    echo "   ✅ Copied $script_name to workspace scripts/"
    UPDATED=$((UPDATED + 1))
  fi
}

copy_or_update_script "verify.sh"
copy_or_update_script "vault.sh"
copy_or_update_script "metrics.sh"
copy_or_update_script "git-backup.sh"

# Create new directories if missing
for d in memory/contacts memory/workflows; do
  if [ ! -d "$WORKSPACE/$d" ]; then
    if [ "$DRY_RUN" = "true" ]; then
      echo "   [DRY RUN] Would create: $d/"
    else
      mkdir -p "$WORKSPACE/$d"
      echo "   📁 Created $d/"
      UPDATED=$((UPDATED + 1))
    fi
  fi
done

# Create preferences.md if missing
if [ ! -f "$WORKSPACE/memory/preferences.md" ]; then
  if [ "$DRY_RUN" = "true" ]; then
    echo "   [DRY RUN] Would create: memory/preferences.md"
  else
    cat > "$WORKSPACE/memory/preferences.md" <<'PREFEOF'
# Preferences — What My Human Prefers

Discovered preferences, organized by category. Updated by nightly distillation when new preferences are stated in conversation. Format: **Preference:** [what] — [context/reasoning] (YYYY-MM-DD)

---

## Communication
(add as discovered)

## Code & Technical
(add as discovered)

## Workflow & Process
(add as discovered)

## Scheduling & Time
(add as discovered)

## Tools & Services
(add as discovered)

## Content & Media
(add as discovered)

## Environment & Setup
(add as discovered)
PREFEOF
    echo "   📝 Created memory/preferences.md"
    UPDATED=$((UPDATED + 1))
  fi
fi

# Add missing MEMORY.md index sections
if [ -f "$WORKSPACE/MEMORY.md" ]; then
  echo "📋 Checking MEMORY.md index sections..."
  for section_name in "Contacts" "Workflows" "Preferences"; do
    if ! grep -q "### ${section_name}" "$WORKSPACE/MEMORY.md" 2>/dev/null; then
      if [ "$DRY_RUN" = "true" ]; then
        echo "   [DRY RUN] Would add: ### ${section_name} section"
      else
        case "$section_name" in
          Contacts)
            INDEX_TEXT="\n### Contacts (memory/contacts/)\n(one file per person/org — name, role, context, preferences, history)\n"
            ;;
          Workflows)
            INDEX_TEXT="\n### Workflows (memory/workflows/)\n(pipelines, automations, multi-service processes)\n"
            ;;
          Preferences)
            INDEX_TEXT="\n### Preferences (memory/preferences.md)\nCross-cutting user preferences organized by category. Updated as discovered.\n"
            ;;
        esac
        # Insert before ### Runbooks or ### Daily Logs
        if grep -q "### Runbooks" "$WORKSPACE/MEMORY.md"; then
          sed -i "/### Runbooks/i\\${INDEX_TEXT}" "$WORKSPACE/MEMORY.md"
        elif grep -q "### Daily Logs" "$WORKSPACE/MEMORY.md"; then
          sed -i "/### Daily Logs/i\\${INDEX_TEXT}" "$WORKSPACE/MEMORY.md"
        else
          echo -e "$INDEX_TEXT" >> "$WORKSPACE/MEMORY.md"
        fi
        echo "   ✅ Added ### ${section_name} to MEMORY.md index"
        UPDATED=$((UPDATED + 1))
      fi
    else
      echo "   ⏭️  ### ${section_name} already in index (skipped)"
      SKIPPED=$((SKIPPED + 1))
    fi
  done
fi

# Check AGENTS.md for metrics/contacts/workflows awareness
if [ -f "$WORKSPACE/AGENTS.md" ]; then
  if ! grep -q "contacts\|Contacts" "$WORKSPACE/AGENTS.md" 2>/dev/null; then
    echo "   ℹ️  AGENTS.md may need updating — new memory categories (contacts, workflows, preferences)"
    echo "      Consider re-running install with option 2 (Full reinstall) to regenerate AGENTS.md"
  fi
fi

echo ""

# ─────────────────────────────────────────────────────────────────────────────
# New optional features (offer if not already set up)
# ─────────────────────────────────────────────────────────────────────────────
WORKSPACE="${CLAWD_WORKSPACE:-$(pwd)}"
SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"

# Metrics
if ! crontab -l 2>/dev/null | grep -q "metrics.sh"; then
  echo ""
  read -p "📊 New feature: daily metrics tracking (knowledge growth over time). Enable? (y/N): " ENABLE_METRICS
  ENABLE_METRICS=$(echo "$ENABLE_METRICS" | tr '[:upper:]' '[:lower:]')
  if [ "$ENABLE_METRICS" = "y" ] || [ "$ENABLE_METRICS" = "yes" ]; then
    if [ -f "$SKILL_DIR/metrics.sh" ]; then
      if [ "$DRY_RUN" != "true" ]; then
        cp "$SKILL_DIR/metrics.sh" "$WORKSPACE/scripts/metrics.sh"
        chmod +x "$WORKSPACE/scripts/metrics.sh"
        (crontab -l 2>/dev/null; echo "30 23 * * * $WORKSPACE/scripts/metrics.sh --collect") | crontab -
        "$WORKSPACE/scripts/metrics.sh" --collect
        echo "   ✅ Metrics enabled — daily snapshots at 11:30 PM"
        echo "   📊 First snapshot captured. View with: bash scripts/metrics.sh --report"
        UPDATED=$((UPDATED + 1))
      else
        echo "   [DRY RUN] Would enable metrics tracking"
      fi
    fi
  fi
else
  # Update metrics script if it exists
  if [ -f "$SKILL_DIR/metrics.sh" ] && [ -f "$WORKSPACE/scripts/metrics.sh" ]; then
    if [ "$DRY_RUN" != "true" ]; then
      cp "$SKILL_DIR/metrics.sh" "$WORKSPACE/scripts/metrics.sh"
      chmod +x "$WORKSPACE/scripts/metrics.sh"
      echo "   📊 Metrics script updated to latest version"
    fi
  fi
fi

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "   ✅ Updated: $UPDATED"
echo "   ⏭️  Skipped (already current): $SKIPPED"
echo ""

if [ "$DRY_RUN" = "true" ]; then
  echo "   Dry run complete. Re-run without --dry-run to apply changes."
else
  # Update version marker
  WORKSPACE="${CLAWD_WORKSPACE:-$(pwd)}"
  echo "$OPENCORTEX_VERSION" > "$WORKSPACE/.opencortex-version"
  echo "   Update complete (v$OPENCORTEX_VERSION). Run verify.sh to confirm everything is healthy:"
  echo "   bash skills/opencortex/scripts/verify.sh"
fi
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
```

### scripts/vault.sh

```shell
#!/bin/bash
# OpenCortex Vault — Encrypted key-value store for sensitive data
# Uses GPG symmetric encryption (AES-256).
# Passphrase storage (in order of preference):
#   1. System keyring (secret-tool / macOS Keychain / keyctl)
#   2. Environment variable OPENCORTEX_VAULT_PASS
#   3. File at .vault/.passphrase (mode 600) — fallback
#
# Usage:
#   vault.sh init              — Set up vault (creates encrypted store + stores passphrase)
#   vault.sh set <key> <value> — Store a secret
#   vault.sh get <key>         — Retrieve a secret (stdout only, no logging)
#   vault.sh list              — List stored keys (not values)
#   vault.sh delete <key>      — Remove a secret
#   vault.sh rotate            — Rotate passphrase (re-encrypts all secrets)

set -euo pipefail

WORKSPACE="${CLAWD_WORKSPACE:-$(cd "$(dirname "$0")/.." && pwd)}"
VAULT_DIR="$WORKSPACE/.vault"
VAULT_FILE="$VAULT_DIR/secrets.gpg"
VAULT_PASS_FILE="$VAULT_DIR/.passphrase"
KEYRING_LABEL="opencortex-vault"

# --- Passphrase backend detection ---

_keyring_backend() {
  # Returns: secret-tool, keychain, keyctl, env, file, none
  if command -v secret-tool &>/dev/null; then
    echo "secret-tool"
  elif command -v security &>/dev/null && [[ "$OSTYPE" == darwin* ]]; then
    echo "keychain"
  elif command -v keyctl &>/dev/null; then
    echo "keyctl"
  elif [ -n "${OPENCORTEX_VAULT_PASS:-}" ]; then
    echo "env"
  elif [ -f "$VAULT_PASS_FILE" ]; then
    echo "file"
  else
    echo "none"
  fi
}

_store_passphrase() {
  local pass="$1"
  local backend=$(_keyring_backend)
  
  case "$backend" in
    secret-tool)
      echo "$pass" | secret-tool store --label="$KEYRING_LABEL" service opencortex key vault-passphrase 2>/dev/null
      echo "   🔐 Passphrase stored in system keyring (secret-tool)"
      ;;
    keychain)
      security add-generic-password -a opencortex -s "$KEYRING_LABEL" -w "$pass" 2>/dev/null || \
        security delete-generic-password -a opencortex -s "$KEYRING_LABEL" 2>/dev/null && \
        security add-generic-password -a opencortex -s "$KEYRING_LABEL" -w "$pass"
      echo "   🔐 Passphrase stored in macOS Keychain"
      ;;
    keyctl)
      local ring=$(keyctl newring opencortex @u 2>/dev/null || keyctl search @u keyring opencortex 2>/dev/null)
      echo "$pass" | keyctl padd user vault-passphrase "$ring" >/dev/null 2>&1
      echo "   🔐 Passphrase stored in kernel keyring (keyctl)"
      ;;
    *)
      # Fallback to file — only if explicitly allowed
      if [ "${OPENCORTEX_ALLOW_FILE_PASSPHRASE:-0}" = "1" ]; then
        echo "$pass" > "$VAULT_PASS_FILE"
        chmod 600 "$VAULT_PASS_FILE"
        echo "   📁 Passphrase stored in $VAULT_PASS_FILE (mode 600)"
        echo "   ⚠️  File-based storage is less secure than a system keyring"
      else
        echo "   ❌ No system keyring available (need secret-tool, macOS Keychain, or keyctl)."
        echo "   💡 Install a keyring tool, or set OPENCORTEX_ALLOW_FILE_PASSPHRASE=1 to allow file-based storage."
        return 1
      fi
      ;;
  esac
}

_get_passphrase() {
  local backend=$(_keyring_backend)
  
  case "$backend" in
    secret-tool)
      secret-tool lookup service opencortex key vault-passphrase 2>/dev/null
      ;;
    keychain)
      security find-generic-password -a opencortex -s "$KEYRING_LABEL" -w 2>/dev/null
      ;;
    keyctl)
      local ring=$(keyctl search @u keyring opencortex 2>/dev/null) || { echo ""; return 1; }
      local key=$(keyctl search "$ring" user vault-passphrase 2>/dev/null) || { echo ""; return 1; }
      keyctl print "$key" 2>/dev/null
      ;;
    env)
      echo "${OPENCORTEX_VAULT_PASS:-}"
      ;;
    file)
      cat "$VAULT_PASS_FILE" 2>/dev/null
      ;;
    *)
      echo ""
      return 1
      ;;
  esac
}

_ensure_vault() {
  if [ ! -f "$VAULT_FILE" ]; then
    echo "Vault not initialized. Run: vault.sh init"
    exit 1
  fi
  local pass=$(_get_passphrase)
  if [ -z "$pass" ]; then
    echo "❌ Cannot retrieve vault passphrase."
    echo "   Checked: system keyring, OPENCORTEX_VAULT_PASS env, $VAULT_PASS_FILE"
    echo "   Run 'vault.sh init' to set up, or set OPENCORTEX_VAULT_PASS."
    exit 1
  fi
}

# Passphrase passed via fd 3 to avoid exposure in process list
_encrypt() {
  local content="$1"
  local pass=$(_get_passphrase)
  local tmpfile=$(mktemp)
  echo "$content" > "$tmpfile"
  gpg --batch --yes --passphrase-fd 3 --quiet --symmetric --cipher-algo AES256 --output "$VAULT_FILE" "$tmpfile" 3<<< "$pass" 2>/dev/null
  rm -f "$tmpfile"
  chmod 600 "$VAULT_FILE"
}

_decrypt() {
  local pass=$(_get_passphrase)
  gpg --batch --yes --passphrase-fd 3 --quiet --decrypt "$VAULT_FILE" 3<<< "$pass" 2>/dev/null
}

case "${1:-help}" in
  init)
    mkdir -p "$VAULT_DIR"
    chmod 700 "$VAULT_DIR"
    
    # Check if vault already exists with a retrievable passphrase
    if [ -f "$VAULT_FILE" ]; then
      local_pass=$(_get_passphrase 2>/dev/null || true)
      if [ -n "$local_pass" ]; then
        echo "Vault already initialized at $VAULT_DIR"
        echo "   Backend: $(_keyring_backend)"
        exit 0
      fi
    fi
    
    # Generate random passphrase
    PASS=$(openssl rand -base64 32)
    
    # Store in best available backend
    _store_passphrase "$PASS"
    
    # Create empty vault
    # Temporarily set file backend for initial encrypt
    echo "$PASS" > "$VAULT_PASS_FILE"
    chmod 600 "$VAULT_PASS_FILE"
    _encrypt ""
    
    # If we stored in keyring, remove the file
    local backend=$(_keyring_backend)
    if [ "$backend" != "file" ] && [ "$backend" != "none" ]; then
      rm -f "$VAULT_PASS_FILE"
      echo "   🗑️  Removed file-based passphrase (using $backend instead)"
    fi
    
    echo "✅ Vault initialized at $VAULT_DIR"
    ;;
    
  set)
    _ensure_vault
    KEY="${2:-}"
    VALUE="${3:-}"
    
    if [ -z "$KEY" ] || [ -z "$VALUE" ]; then
      echo "Usage: vault.sh set <key> <value>"
      exit 1
    fi

    # Validate key name
    if ! echo "$KEY" | grep -qE '^[a-zA-Z_][a-zA-Z0-9_]*$'; then
      echo "❌ Invalid key name: '$KEY'"
      echo "   Key must start with a letter or underscore, and contain only"
      echo "   letters, digits, and underscores."
      exit 1
    fi

    CONTENT=$(_decrypt | grep -v "^${KEY}=" || true)
    CONTENT="${CONTENT}
${KEY}=${VALUE}"
    _encrypt "$CONTENT"
    
    echo "✅ Stored: $KEY"
    ;;
    
  get)
    _ensure_vault
    KEY="${2:-}"
    
    if [ -z "$KEY" ]; then
      echo "Usage: vault.sh get <key>"
      exit 1
    fi
    
    VALUE=$(_decrypt | grep "^${KEY}=" | head -1 | cut -d= -f2-)
    
    if [ -z "$VALUE" ]; then
      echo "Key not found: $KEY" >&2
      exit 1
    fi
    
    echo "$VALUE"
    ;;
    
  list)
    _ensure_vault
    _decrypt | grep -v "^$" | cut -d= -f1 | sort
    ;;
    
  delete)
    _ensure_vault
    KEY="${2:-}"
    
    if [ -z "$KEY" ]; then
      echo "Usage: vault.sh delete <key>"
      exit 1
    fi
    
    CONTENT=$(_decrypt | grep -v "^${KEY}=" || true)
    _encrypt "$CONTENT"
    
    echo "✅ Deleted: $KEY"
    ;;
    
  rotate)
    _ensure_vault
    echo "🔄 Rotating vault passphrase..."

    # Decrypt all secrets with current passphrase
    CONTENT=$(_decrypt)

    # Generate new passphrase
    NEW_PASS=$(openssl rand -base64 32)

    # Store new passphrase
    _store_passphrase "$NEW_PASS"
    
    # If file backend, update directly
    if [ -f "$VAULT_PASS_FILE" ]; then
      echo "$NEW_PASS" > "$VAULT_PASS_FILE"
      chmod 600 "$VAULT_PASS_FILE"
    fi

    # Re-encrypt with new passphrase (fd 3 to avoid process list exposure)
    local tmpfile=$(mktemp)
    echo "$CONTENT" > "$tmpfile"
    gpg --batch --yes --passphrase-fd 3 --quiet --symmetric --cipher-algo AES256 --output "$VAULT_FILE" "$tmpfile" 3<<< "$NEW_PASS" 2>/dev/null
    rm -f "$tmpfile"
    chmod 600 "$VAULT_FILE"

    echo "✅ Passphrase rotated. All secrets re-encrypted."
    echo "   Backend: $(_keyring_backend)"
    ;;

  migrate)
    # Migrate passphrase from file to system keyring
    _ensure_vault
    if [ ! -f "$VAULT_PASS_FILE" ]; then
      echo "No file-based passphrase to migrate."
      echo "Current backend: $(_keyring_backend)"
      exit 0
    fi
    
    PASS=$(cat "$VAULT_PASS_FILE")
    OLD_BACKEND=$(_keyring_backend)
    
    # Try to store in keyring (will use best available non-file backend)
    if command -v secret-tool &>/dev/null || { command -v security &>/dev/null && [[ "$OSTYPE" == darwin* ]]; } || command -v keyctl &>/dev/null; then
      _store_passphrase "$PASS"
      # Verify we can retrieve it
      VERIFY=$(_get_passphrase)
      if [ "$VERIFY" = "$PASS" ]; then
        rm -f "$VAULT_PASS_FILE"
        echo "✅ Migrated passphrase from file → $(_keyring_backend)"
        echo "   🗑️  Removed $VAULT_PASS_FILE"
      else
        echo "❌ Migration failed — keyring retrieval mismatch. File kept."
      fi
    else
      echo "❌ No system keyring available (need secret-tool, macOS Keychain, or keyctl)."
      echo "   Passphrase remains in $VAULT_PASS_FILE"
    fi
    ;;

  backend)
    echo "Passphrase backend: $(_keyring_backend)"
    if [ -f "$VAULT_PASS_FILE" ]; then
      echo "⚠️  File-based passphrase exists at $VAULT_PASS_FILE"
      echo "   Run 'vault.sh migrate' to move to system keyring"
    fi
    ;;

  help|*)
    echo "OpenCortex Vault — Encrypted secret storage"
    echo ""
    echo "Commands:"
    echo "  init              Set up vault (auto-detects best passphrase storage)"
    echo "  set <key> <value> Store a secret"
    echo "  get <key>         Retrieve a secret"
    echo "  list              List keys (not values)"
    echo "  delete <key>      Remove a secret"
    echo "  rotate            Rotate passphrase (re-encrypts all secrets)"
    echo "  migrate           Move passphrase from file → system keyring"
    echo "  backend           Show current passphrase storage backend"
    echo ""
    echo "Passphrase storage (in order of preference):"
    echo "  1. secret-tool    Linux keyring (GNOME/KDE)"
    echo "  2. security       macOS Keychain"
    echo "  3. keyctl         Linux kernel keyring"
    echo "  4. env var        OPENCORTEX_VAULT_PASS"
    echo "  5. file           .vault/.passphrase (mode 600, fallback)"
    echo ""
    echo "Current backend: $(_keyring_backend)"
    ;;
esac
```

### scripts/verify.sh

```shell
#!/bin/bash
# OpenCortex — Verify installation is working correctly
# Run from your OpenClaw workspace directory: bash skills/opencortex/scripts/verify.sh

set -euo pipefail
WORKSPACE="${CLAWD_WORKSPACE:-$(pwd)}"
PASS=0
FAIL=0
WARN=0

echo "🔍 OpenCortex Installation Verification"
INSTALLED_VER="unknown"
[ -f "$WORKSPACE/.opencortex-version" ] && INSTALLED_VER="v$(cat "$WORKSPACE/.opencortex-version" | tr -d '[:space:]')"
echo "   Workspace: $WORKSPACE"
echo "   Version:   $INSTALLED_VER"
echo ""

check() {
  local label="$1"
  local result="$2"
  if [ "$result" = "ok" ]; then
    echo "   ✅ $label"
    PASS=$((PASS + 1))
  elif [ "$result" = "warn" ]; then
    echo "   ⚠️  $label"
    WARN=$((WARN + 1))
  else
    echo "   ❌ $label"
    FAIL=$((FAIL + 1))
  fi
}

# --- Core files ---
echo "📁 Core files:"
for f in MEMORY.md SOUL.md USER.md TOOLS.md INFRA.md BOOTSTRAP.md AGENTS.md; do
  if [ -f "$WORKSPACE/$f" ]; then
    check "$f exists" "ok"
  else
    check "$f missing" "fail"
  fi
done
echo ""

# --- Directories ---
echo "📂 Directories:"
for d in memory memory/projects memory/runbooks memory/contacts memory/workflows memory/archive; do
  if [ -d "$WORKSPACE/$d" ]; then
    check "$d/ exists" "ok"
  else
    check "$d/ missing" "fail"
  fi
done
echo ""

# --- Voice profile ---
echo "🎙️ Voice profile:"
if [ -f "$WORKSPACE/memory/VOICE.md" ]; then
  check "VOICE.md exists (voice profiling enabled)" "ok"
else
  check "VOICE.md not found (voice profiling not enabled — this is fine if you skipped it)" "warn"
fi
echo ""

# --- Cron jobs ---
echo "⏰ Cron jobs:"
if command -v openclaw &>/dev/null; then
  CRON_LIST=$(openclaw cron list 2>/dev/null || echo "")
  if echo "$CRON_LIST" | grep -qi "distill"; then
    check "Daily Memory Distillation cron found" "ok"
  else
    check "Daily Memory Distillation cron NOT found" "fail"
  fi
  if echo "$CRON_LIST" | grep -qi "synth"; then
    check "Weekly Synthesis cron found" "ok"
  else
    check "Weekly Synthesis cron NOT found" "fail"
  fi
  # Check for hardcoded model overrides (common misconfiguration)
  CRON_JSON=$(openclaw cron list --json 2>/dev/null || echo "")
  if [ -n "$CRON_JSON" ]; then
    MODEL_OVERRIDES=$(echo "$CRON_JSON" | grep -o '"model":\s*"[^"]*"' | grep -v '"default"' || true)
    if [ -n "$MODEL_OVERRIDES" ]; then
      check "Cron jobs have hardcoded model overrides (should use gateway default) — run update.sh to fix" "warn"
    else
      check "No hardcoded model overrides in crons" "ok"
    fi
  fi
else
  check "openclaw CLI not found — cannot verify cron jobs" "fail"
fi
echo ""

# --- Principles ---
echo "📜 Principles:"
if [ -f "$WORKSPACE/MEMORY.md" ]; then
  P_COUNT=$(grep -c "^### P[0-9]" "$WORKSPACE/MEMORY.md" 2>/dev/null || echo "0")
  if [ "$P_COUNT" -ge 7 ]; then
    check "$P_COUNT principles found in MEMORY.md" "ok"
  elif [ "$P_COUNT" -ge 1 ]; then
    check "Only $P_COUNT principles found (expected 7+)" "warn"
  else
    check "No principles found in MEMORY.md" "fail"
  fi
  # Context budget: check MEMORY.md size
  MEM_SIZE=$(wc -c < "$WORKSPACE/MEMORY.md" 2>/dev/null | tr -d ' ')
  MEM_KB=$(( MEM_SIZE / 1024 ))
  if [ "$MEM_SIZE" -le 3072 ]; then
    check "MEMORY.md size: ${MEM_KB}KB (within 3KB budget)" "ok"
  elif [ "$MEM_SIZE" -le 5120 ]; then
    check "MEMORY.md size: ${MEM_KB}KB (over 3KB target — consider moving verbose content to project/memory files)" "warn"
  else
    check "MEMORY.md size: ${MEM_KB}KB (well over 3KB — loaded every session, move content to dedicated files)" "warn"
  fi
else
  check "MEMORY.md not found" "fail"
fi
echo ""

# --- Gitignore ---
echo "🔒 Security:"
if [ -f "$WORKSPACE/.gitignore" ]; then
  if grep -q "^\.vault/" "$WORKSPACE/.gitignore" 2>/dev/null; then
    check ".vault/ is gitignored" "ok"
  else
    check ".vault/ is NOT gitignored" "warn"
  fi
  if grep -q "^\.secrets-map" "$WORKSPACE/.gitignore" 2>/dev/null; then
    check ".secrets-map is gitignored" "ok"
  else
    check ".secrets-map is NOT gitignored" "warn"
  fi
else
  check "No .gitignore found" "warn"
fi
echo ""

# --- Vault ---
echo "🔐 Vault:"
if [ -f "$WORKSPACE/scripts/vault.sh" ]; then
  check "vault.sh installed" "ok"
  BACKEND=$(bash "$WORKSPACE/scripts/vault.sh" backend 2>/dev/null | head -1 || echo "unknown")
  check "Passphrase backend: $BACKEND" "ok"
else
  check "vault.sh not installed (vault feature not enabled — this is fine if you skipped it)" "warn"
fi
echo ""

# --- Summary ---
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "   ✅ Passed: $PASS"
echo "   ⚠️  Warnings: $WARN"
echo "   ❌ Failed: $FAIL"
echo ""

if [ "$FAIL" -eq 0 ]; then
  echo "🎉 OpenCortex is installed and ready!"
  echo "   Work normally — the nightly distillation will start organizing your knowledge automatically."
else
  echo "⚠️  Some checks failed. Re-run the installer:"
  echo "   cd $WORKSPACE && bash skills/opencortex/scripts/install.sh"
fi
```

