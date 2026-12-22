---
name: mission-control
description: Kanban-style task management dashboard for AI assistants. Manage tasks via CLI or dashboard UI. Use when user mentions tasks, kanban, task board, mission control, or wants to track work items with status columns (backlog, in progress, review, done).
homepage: https://github.com/rdsthomas/mission-control
metadata: {"clawdbot": {"emoji": "🎛️"}}
---

# Mission Control — Task Management for AI Assistants

A Kanban-style task board that you (the AI assistant) manage. Your human creates and prioritizes tasks via the web dashboard; you execute them automatically when they're moved to "In Progress".

## 🚀 Quick Start

**Just say:** *"Set up Mission Control for my workspace"*

The agent will:
1. Check prerequisites (Tailscale, gh CLI)
2. Copy dashboard files to your workspace
3. Create the config file (`~/.clawdbot/mission-control.json`)
4. Install the webhook transform
5. Set up GitHub webhook
6. Push to GitHub and enable Pages

**That's it.** The agent handles everything.

---

## Prerequisites

Before setup, you need:

| Requirement | Check | Install |
|-------------|-------|---------|
| **Tailscale** | `tailscale status` | `brew install tailscale` or [tailscale.com/download](https://tailscale.com/download) |
| **Tailscale Funnel** | `tailscale funnel status` | `tailscale funnel 18789` (one-time) |
| **GitHub CLI** | `gh auth status` | `brew install gh && gh auth login` |

If any are missing, tell the agent — it will guide you through installation.

---

## How It Works

1. **Dashboard** — Web UI hosted on GitHub Pages where humans manage tasks
2. **Webhook** — GitHub sends push events to Clawdbot when tasks change
3. **Transform** — Compares old vs new tasks.json, detects status changes
4. **Auto-Processing** — When a task moves to "In Progress", the agent starts working

### The Flow

```
Human moves task → GitHub push → Webhook → Transform → Agent receives work order
      ↓                                                         ↓
   Dashboard                                              Executes task
      ↓                                                         ↓
Agent updates status ← Commits changes ← Marks subtasks done ←─┘
```

---

## Task Structure

Tasks live in `<workspace>/data/tasks.json`:

```json
{
  "id": "task_001",
  "title": "Implement feature X",
  "description": "Detailed context for the agent",
  "status": "backlog",
  "subtasks": [
    { "id": "sub_001", "title": "Research approach", "done": false },
    { "id": "sub_002", "title": "Write code", "done": false }
  ],
  "priority": "high",
  "dod": "Definition of Done - what success looks like",
  "comments": []
}
```

### Status Values

| Status | Meaning |
|--------|---------|
| `permanent` | Recurring tasks (daily checks, etc.) |
| `backlog` | Waiting to be worked on |
| `in_progress` | **Agent is working on this** |
| `review` | Done, awaiting human approval |
| `done` | Completed and approved |

---

## CLI Commands

Use `<skill>/scripts/mc-update.sh` for task updates:

```bash
# Status changes
mc-update.sh status <task_id> review
mc-update.sh status <task_id> done

# Comments
mc-update.sh comment <task_id> "Progress update..."

# Subtasks
mc-update.sh subtask <task_id> sub_1 done

# Complete (moves to review + adds summary)
mc-update.sh complete <task_id> "Summary of what was done"

# Push to GitHub
mc-update.sh push "Commit message"
```

---

## Agent Workflow

When you receive a task (moved to "In Progress"):

1. **Read** — Check title, description, subtasks, dod
2. **Mark started** — `mc-update.sh start <task_id>`
3. **Execute** — Work through subtasks, mark each done
4. **Document** — Add progress comments
5. **Complete** — `mc-update.sh complete <task_id> "Summary"`

### Handling Rework

If a completed task is moved back to "In Progress" with a new comment:
1. Read the feedback comment
2. Address the issues
3. Add a comment explaining your changes
4. Move back to Review

---

## EPICs

EPICs are parent tasks with multiple child tickets. When you receive an EPIC:

1. Child tickets are listed in the subtasks (format: `MC-XXX-001: Title`)
2. Work through them sequentially (1 → 2 → 3...)
3. After each child: comment result, set to "review", mark EPIC subtask done
4. After last child: set EPIC to "review"

---

## Heartbeat Integration

Add to your `HEARTBEAT.md`:

```markdown
## Task Check

1. Check `data/tasks.json` for tasks in "in_progress"
2. Flag tasks with `processingStartedAt` but no recent activity
3. Check "review" tasks for new feedback comments
```

---

## Configuration

Config lives in `~/.clawdbot/mission-control.json`. See `assets/examples/CONFIG-REFERENCE.md` for all options.

Minimal config (set by agent during setup):

```json
{
  "gateway": { "hookToken": "your-token" },
  "workspace": { "path": "/path/to/workspace" },
  "slack": { "botToken": "xoxb-...", "channel": "C0123456789" }
}
```

---

## Troubleshooting

See `docs/TROUBLESHOOTING.md` for common issues:

- Dashboard shows sample data → Connect GitHub token
- Webhook not triggering → Check Tailscale Funnel
- Changes not appearing → GitHub Pages cache (wait 1-2 min)

---

## Security

Mission Control is a task management system **for** AI agents — its core purpose is to pass human-authored task descriptions to an agent for execution. This is by design, not a vulnerability.

### Trust Model

- **Single-user / trusted-user setup:** Task authors are the same people who control the agent. The trust boundary is identical to typing a message directly to your assistant.
- **Multi-user setups:** If multiple users can create tasks on the dashboard, treat task content as untrusted input. Use Clawdbot's agent sandbox and permission model to limit what the agent can do.

### Mitigations

- **Input sanitization:** `mc-update.sh` validates all inputs against injection patterns before passing them to Python or git.
- **No credential storage:** The dashboard stores no tokens or secrets — all auth is handled by Clawdbot's config.
- **Webhook HMAC verification:** The transform module validates webhook signatures using `timingSafeEqual` to prevent tampering.
- **Security scan on sync:** The `sync-to-opensource.sh` script scans for leaked credentials before publishing.

### Recommendations

- Keep your dashboard repository **private** if you don't want others to see your task data.
- Review task descriptions before moving them to "In Progress" if the task was created by someone else.
- Use Clawdbot's `groupPolicy` and `allowFrom` settings to restrict who can interact with the agent.

---

## Files

| File | Purpose |
|------|---------|
| `<workspace>/index.html` | Dashboard UI |
| `<workspace>/data/tasks.json` | Task data |
| `<skill>/scripts/mc-update.sh` | CLI tool |
| `~/.clawdbot/mission-control.json` | Config |
| `~/.clawdbot/hooks-transforms/github-mission-control.mjs` | Webhook transform |

## [Additional Markdown]

### ARCHITECTURE.md

# Mission Control Architecture

## How Dashboard and MoltBot Communicate

Mission Control uses an **asymmetric bidirectional architecture** with GitHub as the central hub:

```
┌─────────────────┐         ┌─────────────────┐         ┌─────────────────┐
│    Dashboard    │         │     GitHub      │         │     MoltBot     │
│   (Browser)     │         │   (Hub + Host)  │         │   (Local AI)    │
└────────┬────────┘         └────────┬────────┘         └────────┬────────┘
         │                           │                           │
         │  1. User moves task       │                           │
         │     to "In Progress"      │                           │
         │ ────────────────────────► │                           │
         │   (GitHub API commit)     │                           │
         │                           │                           │
         │                           │  2. GitHub Webhook        │
         │                           │     notifies MoltBot      │
         │                           │ ────────────────────────► │
         │                           │   (HTTPS via Tailscale)   │
         │                           │                           │
         │                           │                           │  3. MoltBot
         │                           │                           │     works on task
         │                           │                           │
         │                           │  4. MoltBot pushes        │
         │                           │     updates via Git       │
         │                           │ ◄──────────────────────── │
         │                           │   (git commit + push)     │
         │                           │                           │
         │  5. Dashboard auto-       │                           │
         │     refreshes from GitHub │                           │
         │ ◄──────────────────────── │                           │
         │   (GitHub API fetch)      │                           │
         │                           │                           │
```

## Communication Channels

### Channel 1: Dashboard → MoltBot (GitHub Webhook)

**Trigger:** Any push to the repository (including task changes)

**Flow:**
1. Dashboard saves change to GitHub via API (`data/tasks.json`)
2. GitHub detects push event
3. GitHub sends webhook directly to MoltBot's endpoint

**Transport:** HTTPS via Tailscale Funnel

**Setup:**
1. Go to repo Settings → Webhooks → Add webhook
2. Payload URL: `https://your-machine.tail1234.ts.net/hooks/github?token=YOUR_TOKEN`
3. Content type: `application/json`
4. Events: "Just the push event"

**Payload:** Standard GitHub push event containing:
- Commit information
- Changed files list
- Repository metadata

MoltBot processes the webhook and checks if `data/tasks.json` was modified to determine if action is needed.

### Channel 2: MoltBot → Dashboard (Git)

**Trigger:** MoltBot completes work, updates subtasks, or adds comments

**Flow:**
1. MoltBot modifies `data/tasks.json` (via CLI or direct edit)
2. MoltBot commits and pushes to GitHub
3. GitHub Pages automatically redeploys
4. Dashboard fetches latest data on next refresh/poll

**Transport:** Git over HTTPS (standard `git push`)

**CLI Example:**
```bash
# Mark subtask as done
mc-update.sh done task_001 sub_001

# Add progress comment
mc-update.sh comment task_001 "Color variables defined. Working on toggle."

# Complete task (moves to Review)
mc-update.sh complete task_001 "Dark mode implemented with system preference detection"

# Push all changes
mc-update.sh push "Complete dark mode implementation"
```

## Why This Architecture?

### Direct Webhook (Dashboard → MoltBot)

Using GitHub's native webhook system provides:

- **Speed** — No intermediate Action runner (saves 5-15 seconds)
- **Simplicity** — Fewer moving parts, less maintenance
- **Cost** — No GitHub Actions minutes consumed
- **Reliability** — GitHub's webhook infrastructure is battle-tested

### Git as Sync Layer (MoltBot → Dashboard)

Using Git for MoltBot's updates provides:

- **Built-in history** — Every change is a commit with timestamp and message
- **Conflict resolution** — Git handles concurrent edits
- **Offline resilience** — Changes queue locally until push succeeds
- **Auditability** — Complete log of who changed what and when

### GitHub as Hub

GitHub serves three roles:

1. **Data store** — `tasks.json` is the source of truth
2. **Webhook sender** — Notifies MoltBot on every push
3. **Static hosting** — GitHub Pages serves the dashboard

## Tailscale Setup

Tailscale creates a secure private network, allowing GitHub webhooks to reach your local MoltBot.

### Install Tailscale

```bash
# macOS
brew install tailscale
sudo tailscaled install-system-daemon
tailscale up

# Linux
curl -fsSL https://tailscale.com/install.sh | sh
sudo tailscale up
```

### Enable Funnel

Funnel exposes your MoltBot to the internet securely:

```bash
# Enable HTTPS funnel for MoltBot gateway port
tailscale funnel 18789
```

### Get Your Funnel URL

```bash
tailscale funnel status
# Output: https://your-machine.tail1234.ts.net:443 -> http://127.0.0.1:18789
```

Use this URL (with your webhook path) as the GitHub webhook Payload URL.

## Security Considerations

### Webhook Authentication

The webhook URL includes a token parameter:
```
https://your-machine.tail1234.ts.net/hooks/github?token=YOUR_SECRET_TOKEN
```

Generate a secure token:
```bash
openssl rand -hex 32
```

### Network Security

**Tailscale Funnel:**
- Traffic encrypted end-to-end
- No ports exposed on local network
- Authenticated via Tailscale identity

### GitHub Token Scope

The dashboard uses a Personal Access Token with `repo` scope:
- Can read/write repository contents
- Cannot access other repositories (unless explicitly granted)
- Stored only in browser localStorage

## Latency Characteristics

| Path | Typical Latency |
|------|-----------------|
| Dashboard → GitHub | 200-500ms |
| GitHub → MoltBot webhook | 1-3 seconds |
| MoltBot → GitHub push | 1-3 seconds |
| GitHub Pages deploy | 30-90 seconds |
| **Total round-trip** | **~1-2 minutes** |

## Summary

Mission Control uses a **hub-and-spoke model** with GitHub at the center:

- **Direct webhook** notifies MoltBot of changes (fast, simple)
- **Git push** syncs MoltBot's progress back to the dashboard
- **No GitHub Actions** required for the notification flow
- **Tailscale Funnel** provides secure access without port forwarding

This architecture is simple, fast, and leverages existing infrastructure without complex server setups.

### CHANGELOG.md

# Changelog

All notable changes to Mission Control will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.3.0] - 2026-02-12

### Added

- **OpenClaw Gateway Integration** — All cron operations now use the `/tools/invoke` API endpoint instead of legacy REST calls
  - `gatewayInvoke()` — Universal gateway adapter with timeout, auth, and error handling
  - `probeGateway()` — Gateway reachability check via `/tools/invoke`
  - `extractInvokeData()` — Response mapper for tools/invoke format
  - `loadCronsFromGateway()` — Load crons directly from gateway (maps gateway format to dashboard format)
  - `autoProbeGateway()` — Auto-detect gateway from known URLs on startup
- **Gateway Token UI** — New "Gateway Token" field in Settings modal with show/hide toggle and save button
- **Gateway URL UI** — New "Gateway URL" field in Settings modal with connection test
- **CORS Proxy** — `scripts/cors-proxy.js` for cross-origin access when dashboard and gateway are on different origins
- **Gateway Setup Documentation** — `docs/gateway-setup.md` with full setup instructions

### Changed

- **Default port updated** — `18789` (OpenClaw default) replaces `3033`
- **Gateway-first cron loading** — Dashboard tries gateway first, falls back to GitHub if unavailable
- **Improved error messages** — Catch blocks now show actual error details instead of generic messages
- **URL query parameter support** — Pass `?gateway=http://...` to auto-configure gateway URL
- **CLI references updated** — All `clawdbot` references replaced with `openclaw`

### Migrated

- `POST /api/crons/:id/run` → `gatewayInvoke('cron', { action: 'run', jobId })`
- `PATCH /api/crons/:id` → `gatewayInvoke('cron', { action: 'update', jobId, patch })`
- `DELETE /api/crons/:id` → `gatewayInvoke('cron', { action: 'remove', jobId })`
- `POST /api/crons` → `gatewayInvoke('cron', { action: 'add', job })`

---

## [2.2.2] - 2026-02-10

### Security

- **User data excluded from version control** — `data/tasks.json` and `data/crons.json` added to `.gitignore` to prevent personal task data from being committed to the public repo
- **Demo data templates** — Renamed to `demo-tasks.json` and `demo-crons.json` as safe templates for new installations
- **Branch protection enabled** — Direct pushes to `main` blocked; PRs with review required

---

## [2.2.1] - 2026-02-07

### Security

- **Input sanitization in `mc-update.sh`** — Replaced heredoc-based Python interpolation with environment variable passing to prevent shell injection
- **`sanitize_input()` function** — Blocks backticks and `$` characters in all script arguments
- **Security documentation** — Added Security section to SKILL.md and README.md documenting the trust model, mitigations, and recommendations

---

## [2.2.0] - 2026-01-30

### Added

- **Version Update Banner** — Dashboard now shows a notification banner when a new version is available
  - Checks `data/version.json` every 5 minutes
  - Also checks when tab becomes visible again
  - Stylish gradient banner with refresh button
  - Dismissable (stops checking for current session)
- **`scripts/update-version.sh`** — Helper script to update version.json with current git hash
- **`data/version.json`** — Version tracking file with buildHash and buildTime

### Technical

- CSS styles for `.version-banner` with pulse animation
- `checkForUpdates()`, `showVersionBanner()`, `dismissVersionBanner()` JavaScript functions
- Cache-busting on version check requests
- Version check also triggers on `visibilitychange` event

---

## [2.1.0] - 2026-01-30

### Added

- **Recurring Column** — New "Recurring" column (leftmost) displays automated cronjobs from Clawdbot Gateway
- **Cron Cards** — Visual representation of cronjobs with:
  - Status indicator (🟢 active / ⚪ disabled / 🔴 error)
  - Human-readable schedule ("Täglich um 08:00", "Montags 08:00")
  - Last run and next run timestamps (relative time)
- **`data/crons.json`** — JSON data source for recurring jobs
- **`scripts/sync-to-opensource.sh`** — Exports sanitized crons for open source distribution

### Technical

- CSS styles for `.cron-card`, `.cron-status`, `.recurring-column`
- `loadCrons()` and `renderCrons()` JavaScript functions
- `formatCronExpression()` converts cron syntax to German-readable text

---

## [2.0.0] - 2026-01-30

### ⚠️ Breaking Changes

- **Config Location Changed** — Config now lives in `~/.clawdbot/mission-control.json` instead of being hardcoded
- **Transform Module Renamed** — Now uses `github-mission-control.mjs` (copy to `~/.clawdbot/hooks-transforms/`)
- **Setup Script Removed** — `scripts/mc-setup.sh` is deprecated; use agent-guided setup instead

### Added

- **Dynamic Configuration** — All settings loaded from `~/.clawdbot/mission-control.json`
- **Environment Variable Fallbacks** — Override config via `CLAWDBOT_GATEWAY`, `MC_WORKSPACE`, etc.
- **Agent-Guided Setup** — Say "Set up Mission Control" and the agent handles everything
- **EPIC Support** — Parent tasks can contain child tickets for sequential execution
- **Extended Timeouts for EPICs** — Automatically calculated based on number of children
- **Repo Info from Payload** — No more hardcoded GitHub URLs; extracted from webhook
- **New Documentation**:
  - `docs/PREREQUISITES.md` — Installation requirements
  - `docs/HOW-IT-WORKS.md` — Technical architecture
  - `docs/TROUBLESHOOTING.md` — 10 common issues with solutions
- **Example Configurations**:
  - `assets/examples/mission-control.json`
  - `assets/examples/CONFIG-REFERENCE.md`
  - `assets/examples/clawdbot-hooks-config.json`
  - `assets/examples/HOOKS-CONFIG.md`

### Changed

- **SKILL.md Rewritten** — Focus on agent-guided setup, removed manual steps
- **README.md Simplified** — Quick start section, badges, links to docs
- **Transform Location** — Moved to `assets/transforms/` for distribution

### Removed

- `scripts/mc-setup.sh` — Replaced by agent-guided setup
- Hardcoded paths, tokens, and URLs in transform module
- Manual webhook setup instructions (agent handles this now)

### Fixed

- GitHub API caching issues resolved via Git Blob API
- Snapshot desync on concurrent updates
- HMAC timing attacks prevented with `timingSafeEqual`

## [1.0.0] - 2026-01-28

Initial release.

### Added

- Kanban dashboard (single-page HTML app)
- GitHub Pages deployment
- `mc-update.sh` CLI tool
- Webhook integration with Clawdbot
- Diff-based change detection
- Auto-processing for "In Progress" tasks
- Subtask management
- Comment system
- Activity feed
- Search functionality
- Archive feature for completed tasks

### CONTRIBUTING.md

# Contributing to Mission Control

Thank you for your interest in contributing! 🎉

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in [Issues](../../issues)
2. If not, create a new issue with:
   - Clear title
   - Steps to reproduce
   - Expected vs actual behavior
   - Screenshots if applicable

### Suggesting Features

1. Check existing issues for similar suggestions
2. Create a new issue with the "enhancement" label
3. Describe the feature and its use case

### Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Make your changes
4. Test thoroughly
5. Commit with clear messages: `git commit -m "feat: Add cool feature"`
6. Push to your fork: `git push origin feature/my-feature`
7. Open a Pull Request

### Commit Messages

We follow [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `style:` Code style (formatting, etc.)
- `refactor:` Code refactoring
- `test:` Adding tests
- `chore:` Maintenance tasks

## Code Style

- Use clear, descriptive variable names
- Comment complex logic
- Keep functions small and focused

## Questions?

Feel free to open an issue for any questions!

---

*Thank you for helping make Mission Control better!*

### README.md

# Mission Control

[![Agent-Powered Setup](https://img.shields.io/badge/Setup-Agent--Powered-brightgreen)](https://github.com/rdsthomas/mission-control)
[![Clawdbot Skill](https://img.shields.io/badge/Clawdbot-Skill-blue)](https://clawdhub.com)

A Kanban-style task management system for AI assistants. Your human creates and prioritizes tasks via a web dashboard; the agent executes them automatically when moved to "In Progress".

## Quick Start

**Just say:** *"Set up Mission Control for my workspace"*

The agent handles everything automatically:
- Checks prerequisites (Tailscale, gh CLI)
- Copies dashboard files
- Creates config
- Installs webhook transform
- Sets up GitHub webhook
- Deploys to GitHub Pages

## Features

- 📋 **Kanban Board** — Backlog, In Progress, Review, Done columns
- 🔄 **Auto-Execution** — Agent starts working when tasks are moved to "In Progress"
- 🎯 **EPIC Support** — Parent tasks with multiple child tickets
- 💬 **Comments** — Track progress and feedback
- 📊 **Subtasks** — Break complex tasks into steps
- 🔔 **Slack Notifications** — Optional status updates

## Documentation

- [SKILL.md](SKILL.md) — Full skill reference
- [docs/PREREQUISITES.md](docs/PREREQUISITES.md) — Installation requirements
- [docs/HOW-IT-WORKS.md](docs/HOW-IT-WORKS.md) — Technical architecture
- [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) — Common issues & solutions

## Requirements

| Tool | Check | Purpose |
|------|-------|---------|
| Tailscale | `tailscale status` | Secure tunnel for webhooks |
| Tailscale Funnel | `tailscale funnel status` | Expose Clawdbot to internet |
| GitHub CLI | `gh auth status` | Repository operations |

## Configuration

Config lives in `~/.clawdbot/mission-control.json`. See [CONFIG-REFERENCE.md](assets/examples/CONFIG-REFERENCE.md) for all options.

## CLI Usage

```bash
# Update task status
mc-update.sh status <task_id> review

# Add comment
mc-update.sh comment <task_id> "Progress update..."

# Complete task
mc-update.sh complete <task_id> "Summary of what was done"
```

## How It Works

1. Human moves task to "In Progress" in dashboard
2. GitHub sends webhook to Clawdbot
3. Transform detects status change
4. Agent receives work order
5. Agent executes task, updates status
6. Human reviews and approves

## Security

Mission Control passes human-authored task descriptions to an AI agent for execution. This is the product's core function — not a vulnerability.

**Trust model:** Designed for single-user / trusted-user setups where the task author is the same person who controls the agent. For multi-user scenarios, use Clawdbot's agent sandbox and permission settings.

**Mitigations included:**
- Input sanitization in `mc-update.sh` (blocks shell injection patterns)
- Webhook HMAC verification with `timingSafeEqual`
- Credential scanning before open-source sync
- No tokens or secrets stored in the dashboard

See [SKILL.md](SKILL.md#security) for full details.

## License

MIT

### assets/examples/CONFIG-REFERENCE.md

# Mission Control Configuration Reference

Die Konfigurationsdatei wird unter `~/.clawdbot/mission-control.json` erwartet.

## Felder

### `gateway`

| Feld | Typ | Default | Env Variable | Beschreibung |
|------|-----|---------|--------------|--------------|
| `url` | string | `http://127.0.0.1:18789` | `CLAWDBOT_GATEWAY` | Clawdbot Gateway URL |
| `hookToken` | string | `""` | `CLAWDBOT_HOOK_TOKEN` | Hook Token für authentifizierte Webhook-Aufrufe. Finde in `~/.clawdbot/clawdbot.json` unter `hooks.token` |

### `workspace`

| Feld | Typ | Default | Env Variable | Beschreibung |
|------|-----|---------|--------------|--------------|
| `path` | string | `~/clawd` | `MC_WORKSPACE` | Absoluter Pfad zum Workspace-Verzeichnis |
| `tasksFile` | string | `data/tasks.json` | - | Relativer Pfad zur tasks.json (vom workspace aus) |
| `snapshotFile` | string | `data/.tasks-snapshot.json` | - | Relativer Pfad zum Snapshot für Diff-Berechnung |
| `debugLog` | string | `data/.webhook-debug.log` | - | Relativer Pfad zum Debug-Log |

### `slack`

| Feld | Typ | Default | Env Variable | Beschreibung |
|------|-----|---------|--------------|--------------|
| `botToken` | string | `""` | `SLACK_BOT_TOKEN` | Slack Bot Token (beginnt mit `xoxb-`) |
| `channel` | string | `""` | `SLACK_CHANNEL` | Slack Channel ID (Format: `C0123456789`, ohne #) |

### `secrets`

| Feld | Typ | Default | Beschreibung |
|------|-----|---------|--------------|
| `webhookSecretFile` | string | `~/.clawdbot/secrets/github-webhook-secret` | Pfad zur Datei mit dem GitHub Webhook Secret |
| `githubTokenFile` | string | `~/.config/gh/hosts.yml` | Pfad zur gh CLI Token-Datei |

### `agent`

| Feld | Typ | Default | Beschreibung |
|------|-----|---------|--------------|
| `sessionPrefix` | string | `hook:mission-control` | Session-Prefix für Hook-Agents |
| `defaultTimeout` | number | `300` | Default Timeout für einzelne Tasks (Sekunden) |
| `epicTimeoutBase` | number | `600` | Basis-Timeout für EPICs (Sekunden) |
| `epicTimeoutPerChild` | number | `300` | Zusätzlicher Timeout pro Child-Task bei EPICs |

## Hinweise

- **Alle Felder sind optional** — nicht gesetzte Felder nutzen ihre Defaults
- **Environment Variables überschreiben Defaults**, aber die Config-Datei überschreibt Environment Variables
- **Secrets sollten nie in der Config-Datei stehen** — nutze `secrets.webhookSecretFile` um auf eine separate Datei zu verweisen

## Minimale Config

Wenn du nur die Defaults ändern willst, reicht eine minimale Config:

```json
{
  "gateway": {
    "hookToken": "dein-hook-token"
  },
  "workspace": {
    "path": "/path/to/your/workspace"
  },
  "slack": {
    "botToken": "xoxb-...",
    "channel": "C0123456789"
  }
}
```

### assets/examples/HOOKS-CONFIG.md

# Clawdbot Hooks Configuration

This documents the hook-related settings in `~/.clawdbot/clawdbot.json`.

## Example Snippet

Add this to your main Clawdbot config:

```json
{
  "hooks": {
    "enabled": true,
    "token": "your-secure-token",
    "mappings": {
      "github": "github-mission-control.mjs"
    }
  }
}
```

## Fields

### `hooks.enabled`
- **Type:** boolean
- **Default:** `true`
- **Description:** Enable/disable webhook processing globally

### `hooks.token`
- **Type:** string
- **Required:** Yes
- **Description:** Token for authenticating incoming webhooks
- **Usage:** Append `?token=YOUR_TOKEN` to webhook URLs

### `hooks.mappings`
- **Type:** object (key → filename)
- **Description:** Maps webhook paths to transform modules

The key becomes the URL path. Example:
- Key: `"github"`
- URL: `https://your-machine.ts.net/hooks/github?token=...`
- Transform: `~/.clawdbot/hooks-transforms/github-mission-control.mjs`

## Multiple Hooks

You can have multiple webhook endpoints:

```json
{
  "hooks": {
    "mappings": {
      "github": "github-mission-control.mjs",
      "stripe": "stripe-payments.mjs",
      "custom": "my-custom-transform.mjs"
    }
  }
}
```

Each mapping creates:
- URL: `/hooks/{key}?token=...`
- Transform: `~/.clawdbot/hooks-transforms/{filename}`

## Security

1. **Token Required** — All webhook requests must include `?token=` 
2. **HMAC Optional** — Transforms can implement their own signature validation
3. **HTTPS via Funnel** — Tailscale Funnel provides TLS encryption

## Transform Location

Transforms must be placed in:
```
~/.clawdbot/hooks-transforms/
```

The Mission Control transform should be copied here during setup:
```bash
cp <skill>/assets/transforms/github-mission-control.mjs \
   ~/.clawdbot/hooks-transforms/
```

### docs/HOW-IT-WORKS.md

# How Mission Control Works

A technical overview for those who want to understand the architecture.

## System Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                           GitHub                                     │
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐  │
│  │   Repository    │───▶│  GitHub Pages   │    │    Webhooks     │  │
│  │ (data/tasks.json)    │   (Dashboard)   │    │ (push events)   │  │
│  └────────┬────────┘    └─────────────────┘    └────────┬────────┘  │
└───────────┼────────────────────────────────────────────┼────────────┘
            │                                             │
            │ git push                                    │ HTTPS POST
            │                                             ▼
┌───────────┼─────────────────────────────────────────────────────────┐
│           │              Local Machine                              │
│           │                                                          │
│  ┌────────┴────────┐    ┌─────────────────┐    ┌─────────────────┐  │
│  │   Workspace     │    │ Tailscale Funnel│◀───│ GitHub Webhook  │  │
│  │ (local clone)   │    │ (HTTPS tunnel)  │    │                 │  │
│  └────────┬────────┘    └────────┬────────┘    └─────────────────┘  │
│           │                      │                                   │
│           │                      ▼                                   │
│           │             ┌─────────────────┐                          │
│           │             │    Clawdbot     │                          │
│           │             │    Gateway      │                          │
│           │             │  (port 18789)   │                          │
│           │             └────────┬────────┘                          │
│           │                      │                                   │
│           │                      ▼                                   │
│           │             ┌─────────────────┐                          │
│           │             │   Transform     │                          │
│  ┌────────┴────────┐    │  (diff logic)   │                          │
│  │   mc-update.sh  │◀───│                 │                          │
│  │   (CLI tool)    │    └────────┬────────┘                          │
│  └─────────────────┘             │                                   │
│                                  ▼                                   │
│                         ┌─────────────────┐                          │
│                         │      Agent      │                          │
│                         │ (executes task) │                          │
│                         └─────────────────┘                          │
└──────────────────────────────────────────────────────────────────────┘
```

---

## Component Details

### 1. Dashboard (GitHub Pages)

A single-page HTML app that:
- Loads tasks.json via GitHub API
- Displays Kanban board with drag-and-drop
- Commits changes back to the repository

**Authentication:** Uses GitHub Personal Access Token stored in browser localStorage.

**Deployment:** Automatic via GitHub Actions on every push.

### 2. Webhook Transform

Located at `~/.clawdbot/hooks-transforms/github-mission-control.mjs`.

When GitHub sends a push webhook:

1. **Validates HMAC** — Ensures request is from GitHub (using shared secret)
2. **Checks branch** — Only processes main/master
3. **Checks files** — Only processes if tasks.json was modified
4. **Loads snapshot** — Reads previous tasks.json state from `.tasks-snapshot.json`
5. **Fetches new state** — Uses GitHub Git Blob API to get exact file at commit SHA
6. **Calculates diff** — Compares old vs new to detect:
   - New tasks
   - Deleted tasks
   - Status changes
   - New comments
7. **Triggers agent** — If any task moved to `in_progress`, wakes the agent with a work order

### 3. Git Blob API (Cache-Busting)

Why not just `git pull`? Because:
- GitHub's content API caches responses
- Even with `?ref=<sha>`, caching can return stale data

The solution uses **Git Blob API**:
```
GET /repos/{owner}/{repo}/git/commits/{sha}    → Get commit's tree SHA
GET /repos/{owner}/{repo}/git/trees/{tree_sha} → Find blob SHA for tasks.json
GET /repos/{owner}/{repo}/git/blobs/{blob_sha} → Get raw file content (base64)
```

This guarantees we get the exact file at the exact commit — no caching issues.

### 4. Snapshot System

File: `<workspace>/data/.tasks-snapshot.json`

Purpose: Remember the previous state to calculate diffs.

Flow:
1. **Before processing:** Load snapshot as "old state"
2. **Fetch from GitHub:** Get "new state" via Blob API
3. **Calculate diff:** Compare old vs new
4. **After processing:** Save new state as snapshot

The snapshot file is gitignored to avoid conflicts.

### 5. HMAC Validation

GitHub signs webhooks with HMAC-SHA256.

Verification:
```javascript
const hmac = createHmac('sha256', secret);
hmac.update(rawBody);
const expected = 'sha256=' + hmac.digest('hex');

// Timing-safe comparison to prevent timing attacks
timingSafeEqual(Buffer.from(signature), Buffer.from(expected));
```

The secret is stored in `~/.clawdbot/secrets/github-webhook-secret`.

---

## Data Flow: Task Execution

1. **Human** moves task to "In Progress" in dashboard
2. **Dashboard** commits + pushes to GitHub
3. **GitHub** sends webhook to Tailscale Funnel URL
4. **Clawdbot Gateway** receives POST at `/hooks/github`
5. **Transform** validates HMAC, fetches new tasks.json, calculates diff
6. **Transform** detects status change → generates work order message
7. **Transform** calls `/hooks/agent` to wake agent with work order
8. **Agent** receives message, reads task details
9. **Agent** executes task (coding, searching, API calls, etc.)
10. **Agent** uses `mc-update.sh` to update task status and add comments
11. **mc-update.sh** commits and pushes changes
12. **GitHub Pages** updates dashboard
13. **Human** sees result, reviews, moves to Done

---

## Configuration

All settings in `~/.clawdbot/mission-control.json`:

```json
{
  "gateway": {
    "url": "http://127.0.0.1:18789",
    "hookToken": "from hooks.token in clawdbot.json"
  },
  "workspace": {
    "path": "/absolute/path/to/workspace",
    "tasksFile": "data/tasks.json",
    "snapshotFile": "data/.tasks-snapshot.json"
  },
  "slack": {
    "botToken": "xoxb-...",
    "channel": "C0123456789"
  },
  "agent": {
    "defaultTimeout": 300,
    "epicTimeoutBase": 600,
    "epicTimeoutPerChild": 300
  }
}
```

Environment variables can override any setting (useful for CI/testing):
- `CLAWDBOT_GATEWAY`
- `CLAWDBOT_HOOK_TOKEN`
- `MC_WORKSPACE`
- `SLACK_BOT_TOKEN`
- `SLACK_CHANNEL`

---

## Security Considerations

1. **Webhook Secret** — Random 32+ byte secret, shared between GitHub and Clawdbot
2. **HMAC Validation** — Every webhook is verified before processing
3. **Tailscale Funnel** — Traffic goes through Tailscale's infrastructure, not open internet
4. **GitHub Token** — Stored in gh CLI config, used for API authentication
5. **No Credentials in Code** — All secrets loaded from config files

---

## EPIC Handling

EPICs are parent tasks containing multiple child tickets.

Detection:
- Tag contains `epic`, or
- Title contains `EPIC:` or `🎯`

Child Task Discovery:
1. EPIC subtasks have format `MC-XXX-001: Title`
2. Transform extracts prefix, converts to ID (`mc_xxx_001`)
3. Finds matching task in tasks.json

Processing:
- All children are included in work order
- Agent works through them sequentially
- Timeout is extended: `base + (children × perChild)`

### docs/PREREQUISITES.md

# Prerequisites

Before setting up Mission Control, ensure these tools are installed and configured.

## 1. Tailscale

Tailscale creates a secure mesh network that allows GitHub webhooks to reach your local Clawdbot instance.

### Install

**macOS:**
```bash
brew install tailscale
```

**Linux:**
```bash
curl -fsSL https://tailscale.com/install.sh | sh
```

**Windows:**
Download from [tailscale.com/download](https://tailscale.com/download)

### Setup

```bash
# Start Tailscale and authenticate
tailscale up

# Check status
tailscale status
```

You'll be prompted to authenticate via browser. Once connected, your machine gets a stable hostname like `your-machine.tail1234.ts.net`.

---

## 2. Tailscale Funnel

Funnel exposes your local Clawdbot port to the internet via Tailscale's infrastructure.

### Enable (one-time)

```bash
# Expose Clawdbot's default port
tailscale funnel 18789
```

### Verify

```bash
tailscale funnel status
# Output: https://your-machine.tail1234.ts.net -> http://127.0.0.1:18789
```

**Note:** Funnel must remain enabled for webhooks to work. It survives reboots if Tailscale is running.

### Troubleshooting

If funnel fails:
```bash
# Check if Funnel is enabled for your tailnet
tailscale status

# Re-enable if needed
tailscale funnel 18789
```

---

## 3. GitHub CLI (gh)

The GitHub CLI is used for authentication and API operations.

### Install

**macOS:**
```bash
brew install gh
```

**Linux:**
```bash
# Debian/Ubuntu
sudo apt install gh

# Or via official repo
curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
sudo apt update && sudo apt install gh
```

### Authenticate

```bash
gh auth login
```

Choose:
- **GitHub.com** (or your enterprise instance)
- **HTTPS**
- **Login with a web browser**

### Verify

```bash
gh auth status
# ✓ Logged in to github.com as your-username
```

---

## Quick Check

Run these commands to verify everything is ready:

```bash
# 1. Tailscale connected
tailscale status | head -3

# 2. Funnel active
tailscale funnel status

# 3. GitHub CLI authenticated
gh auth status
```

If any fail, follow the setup steps above before proceeding with Mission Control setup.

---

## Optional: Create GitHub Repository

If you don't have a workspace repo yet:

```bash
# Create new private repo
gh repo create my-workspace --private --clone

# Or use existing local folder
cd /path/to/workspace
git init
gh repo create my-workspace --private --source=. --push
```

The agent can also help you create this during setup.

### docs/TROUBLESHOOTING.md

# Troubleshooting

Common issues and their solutions.

---

## 1. Dashboard Shows Sample Data

**Symptom:** Dashboard displays example tasks instead of your actual data.

**Cause:** Not authenticated with GitHub.

**Solution:**
1. Click "Connect GitHub" in the dashboard
2. Generate a Personal Access Token (PAT) at [github.com/settings/tokens](https://github.com/settings/tokens)
3. Required scopes: `repo` (full access to private repos)
4. Paste the token and click "Save"

**Verify:** After connecting, you should see your actual tasks or an empty board.

---

## 2. Webhook Not Triggering

**Symptom:** Moving tasks doesn't notify the agent.

### Check 1: Tailscale Funnel

```bash
tailscale funnel status
```

Expected output:
```
https://your-machine.tail1234.ts.net -> http://127.0.0.1:18789
```

If not running:
```bash
tailscale funnel 18789
```

### Check 2: GitHub Webhook Configuration

1. Go to repo → Settings → Webhooks
2. Click on the webhook
3. Check "Recent Deliveries"
4. Look for green checkmarks (success) or red X (failure)

**Common issues:**
- Wrong Payload URL → Update to your Tailscale Funnel URL
- Wrong Content Type → Must be `application/json`
- Missing token → Add `?token=YOUR_TOKEN` to URL

### Check 3: Clawdbot Gateway

```bash
# Check if Clawdbot is running
clawdbot gateway status

# Check logs for webhook errors
tail -50 ~/.clawdbot/logs/gateway.log | grep -i webhook
```

### Check 4: Transform Errors

Check the debug log:
```bash
cat <workspace>/data/.webhook-debug.log | tail -100
```

Look for:
- "HMAC validation failed" → Secret mismatch
- "Fetch failed" → GitHub API issue
- "No changes detected" → Snapshot out of sync

---

## 3. Changes Not Appearing in Dashboard

**Symptom:** You pushed changes but dashboard shows old data.

**Cause:** GitHub Pages caching.

**Solutions:**

1. **Hard refresh:**
   - Mac: `Cmd + Shift + R`
   - Windows/Linux: `Ctrl + Shift + R`

2. **Wait 1-2 minutes** — GitHub Pages deploy takes time

3. **Check Actions tab:**
   - Go to repo → Actions
   - Look for "pages-build-deployment" workflow
   - Check if it's running or failed

4. **Check deploy status:**
   - Go to repo → Settings → Pages
   - Look for "Your site is live at..."

---

## 4. HMAC Validation Fails

**Symptom:** Webhooks arrive but are rejected with "invalid HMAC".

**Cause:** Secret mismatch between GitHub and local config.

**Solution:**

1. Generate new secret:
```bash
openssl rand -hex 32
```

2. Update GitHub webhook:
   - Repo → Settings → Webhooks → Edit
   - Paste new secret

3. Update local secret:
```bash
echo "YOUR_NEW_SECRET" > ~/.clawdbot/secrets/github-webhook-secret
```

4. Test by making a small change and pushing.

---

## 5. Agent Doesn't Start Working

**Symptom:** Webhook arrives, transform runs, but no agent action.

### Check 1: Hook Token

Verify token in config matches `~/.clawdbot/clawdbot.json`:

```bash
# Get token from main config
grep -A2 '"hooks"' ~/.clawdbot/clawdbot.json

# Check mission-control config
cat ~/.clawdbot/mission-control.json | jq '.gateway.hookToken'
```

### Check 2: Agent Wake Call

Check debug log for agent wake results:
```bash
grep "Hook-Agent" <workspace>/data/.webhook-debug.log
```

Look for:
- "SUCCESS" → Agent was woken
- "FAILED" → Check gateway logs

### Check 3: Slack Configuration

If using Slack notifications, verify:
```bash
# Check config
cat ~/.clawdbot/mission-control.json | jq '.slack'

# Verify bot token works
curl -H "Authorization: Bearer xoxb-YOUR-TOKEN" \
     https://slack.com/api/auth.test
```

---

## 6. Git Push Fails from mc-update.sh

**Symptom:** Script updates tasks.json but can't push.

### Cause 1: Uncommitted Changes

```bash
cd <workspace>
git status
```

If there are conflicts:
```bash
git stash
git pull --rebase
git stash pop
# Resolve conflicts manually
```

### Cause 2: Authentication Issue

```bash
gh auth status
```

If not authenticated:
```bash
gh auth login
```

### Cause 3: Remote Out of Sync

```bash
git pull --rebase
git push
```

---

## 7. Snapshot Desync

**Symptom:** Webhook processes same changes repeatedly, or misses changes.

**Cause:** Local snapshot doesn't match actual state.

**Solution:**

Reset snapshot to current state:
```bash
cp <workspace>/data/tasks.json <workspace>/data/.tasks-snapshot.json
```

Or delete it (will be recreated on next webhook):
```bash
rm <workspace>/data/.tasks-snapshot.json
```

---

## 8. Transform Module Not Found

**Symptom:** Gateway logs show "transform not found" or similar.

**Cause:** Transform not installed in hooks-transforms.

**Solution:**

Copy transform to the right location:
```bash
cp <skill>/assets/transforms/github-mission-control.mjs \
   ~/.clawdbot/hooks-transforms/
```

Check hook mapping in `~/.clawdbot/clawdbot.json`:
```json
{
  "hooks": {
    "mappings": {
      "github": "github-mission-control.mjs"
    }
  }
}
```

---

## 9. GitHub API Rate Limiting

**Symptom:** Fetches fail with HTTP 403 or 429.

**Cause:** Too many API requests without authentication.

**Solution:**

Ensure gh CLI is authenticated (provides token for API calls):
```bash
gh auth status
```

The transform reads the token from `~/.config/gh/hosts.yml`.

---

## 10. Dashboard Drag-and-Drop Broken

**Symptom:** Can't drag tasks between columns.

**Causes:**
- JavaScript error → Check browser console (F12)
- Not logged in → Connect GitHub token
- Read-only token → Need `repo` scope for writes

**Debug:**
1. Open browser DevTools (F12)
2. Go to Console tab
3. Try dragging a task
4. Check for errors

---

## Still Stuck?

1. **Check all logs:**
   ```bash
   cat <workspace>/data/.webhook-debug.log
   tail -100 ~/.clawdbot/logs/gateway.log
   ```

2. **Test webhook manually:**
   ```bash
   curl -X POST "https://your-machine.ts.net/hooks/github?token=YOUR_TOKEN" \
        -H "Content-Type: application/json" \
        -d '{"zen": "test ping"}'
   ```

3. **Reset everything:**
   - Delete `~/.clawdbot/mission-control.json`
   - Delete `<workspace>/data/.tasks-snapshot.json`
   - Re-run agent setup

4. **Ask for help:**
   - GitHub Issues: [github.com/rdsthomas/mission-control/issues](https://github.com/rdsthomas/mission-control/issues)
   - Clawdbot Discord: [discord.com/invite/clawd](https://discord.com/invite/clawd)

### docs/gateway-setup.md

# Gateway Setup Guide

Mission Control connects to an OpenClaw Gateway to manage cron jobs in real-time. This guide explains how to configure the connection.

## 1. Gateway URL

The Gateway URL is the address where your OpenClaw instance is running.

### Where to find it

| Setup | URL | Notes |
|-------|-----|-------|
| **Local** | `http://localhost:18789` | Default OpenClaw port, auto-detected |
| **Remote (ngrok)** | `https://your-subdomain.ngrok.app` | Via `ngrok http 18789` |
| **Remote (Tailscale)** | `http://your-machine:18789` | Via Tailscale network |
| **Reverse proxy** | `https://gateway.yourdomain.com` | Via nginx, Caddy, etc. |

### How to set it

1. Open Mission Control dashboard
2. Click **⚙️ Settings** (top-right)
3. Enter your Gateway URL in the **OpenClaw Gateway** section
4. Click **Connect** — the status will show ✅ if reachable

**Quick setup via URL parameter:**
```
https://your-dashboard.github.io/mission-control/?gateway=http://localhost:18789
```
The gateway URL is saved to localStorage and the parameter is removed from the URL.

## 2. Gateway Token

The Gateway Token authenticates your dashboard requests to the gateway.

### Where to find it

**Option A:** Check your OpenClaw config file:
```bash
cat ~/.openclaw/config.json | jq '.gateway.auth.token'
```

**Option B:** Use the CLI:
```bash
openclaw gateway config
```

The token is typically a random string generated during OpenClaw setup.

### How to set it

1. Open **⚙️ Settings** in Mission Control
2. Paste your token in the **Gateway Token** field
3. Click **Save**

The token is stored per-gateway-URL in your browser's localStorage (never sent to GitHub).

### When is it required?

- **Always** when the gateway has authentication enabled (default)
- Without a valid token, cron operations will fail with `401 Unauthorized`

## 3. CORS Proxy (Optional)

A CORS proxy is only needed when the dashboard and gateway are on **different origins** (e.g., GitHub Pages accessing a remote gateway).

### When you need it

| Dashboard | Gateway | CORS Proxy? |
|-----------|---------|-------------|
| `localhost:8080` | `localhost:18789` | ❌ No (same origin) |
| `file:///index.html` | `localhost:18789` | ❌ No (file protocol OK) |
| `your-site.github.io` | `localhost:18789` | ❌ No (localhost only) |
| `your-site.github.io` | `https://remote.ngrok.app` | ✅ **Yes** |

### How to set it up

1. Copy the proxy script:
   ```bash
   cp scripts/cors-proxy.js /path/to/your/setup/
   ```

2. Run it alongside your gateway:
   ```bash
   node scripts/cors-proxy.js
   # CORS proxy on :18790 → http://localhost:18789
   ```

3. Point your tunnel at the proxy port (18790) instead of the gateway port (18789):
   ```bash
   ngrok http 18790
   ```

4. Use the tunnel URL as your Gateway URL in Settings.

### How it works

The proxy:
- Listens on port **18790**
- Forwards all requests to `localhost:18789` (the gateway)
- Adds `Access-Control-Allow-Origin: *` headers
- Handles `OPTIONS` preflight requests

## Troubleshooting

### "No gateway URL configured"
- Set the Gateway URL in Settings → OpenClaw Gateway

### "Gateway error 401"
- Set a valid Gateway Token in Settings

### "Gateway error 502" or connection refused
- Ensure the OpenClaw gateway is running: `openclaw gateway status`
- Check the port matches your URL

### CORS errors in browser console
- Use the CORS proxy (see section 3 above)
- Or access the dashboard from localhost


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rdsthomas",
  "slug": "mission-control",
  "displayName": "Mission Control",
  "latest": {
    "version": "2.3.1",
    "publishedAt": 1771603328123,
    "commit": "https://github.com/openclaw/skills/commit/fabb6345d6ae6f1c265a0bdbf78570b40a659f0c"
  },
  "history": [
    {
      "version": "2.3.0",
      "publishedAt": 1771434742738,
      "commit": "https://github.com/openclaw/skills/commit/0814b51ca9a6fc9d3125bb0e9c244d03773538e9"
    },
    {
      "version": "2.2.2",
      "publishedAt": 1770739336241,
      "commit": "https://github.com/openclaw/skills/commit/531c24ac623e654289b588f54b85aa4cf6558fb1"
    },
    {
      "version": "2.2.1",
      "publishedAt": 1770474638746,
      "commit": "https://github.com/openclaw/skills/commit/da85906afd9ac2fcd6069faa62fd87eb4f0f5208"
    },
    {
      "version": "2.0.0",
      "publishedAt": 1769995152297,
      "commit": "https://github.com/clawdbot/skills/commit/223b182aaf668727ae8282872eb6e8f3f5c40e1d"
    }
  ]
}
```

### assets/data/crons.json

```json
{
  "lastUpdated": "2026-02-20T12:00:00+00:00",
  "crons": [
    {
      "id": "demo-morning-check",
      "name": "Morning Status Check",
      "emoji": "☀️",
      "schedule": "0 8 * * *",
      "enabled": true,
      "lastStatus": "ok",
      "lastRunAt": null,
      "nextRunAt": null
    },
    {
      "id": "demo-daily-task-check",
      "name": "Daily Task Check",
      "emoji": "✅",
      "schedule": "0 9 * * *",
      "enabled": true,
      "lastStatus": "ok",
      "lastRunAt": null,
      "nextRunAt": null
    },
    {
      "id": "demo-weekly-review",
      "name": "Weekly Review",
      "emoji": "📋",
      "schedule": "0 10 * * 1",
      "enabled": true,
      "lastStatus": null,
      "lastRunAt": null,
      "nextRunAt": null
    }
  ]
}
```

### assets/data/tasks.json

```json
{
  "tasks": [
    {
      "id": "guide_onboarding",
      "title": "🚀 Onboarding Guide — Set Up Mission Control",
      "description": "Welcome to Mission Control! Follow these steps to complete your setup. Work through each subtask in order.\n\n**Tip:** Click on a subtask to see detailed instructions. Check it off when done.",
      "status": "permanent",
      "project": "guides",
      "tags": ["guide", "setup"],
      "subtasks": [
        { "id": "sub_001", "title": "1. Enable GitHub Pages: Settings → Pages → Branch: main → Save", "done": false },
        { "id": "sub_002", "title": "2. Create GitHub Token: github.com/settings/tokens → Generate (classic) → Scope: repo", "done": false },
        { "id": "sub_003", "title": "3. Connect Dashboard: Open your GitHub Pages URL → Click 'Connect GitHub' → Paste token", "done": false },
        { "id": "sub_004", "title": "4. Install Tailscale: brew install tailscale && tailscale up", "done": false },
        { "id": "sub_005", "title": "5. Enable Funnel: tailscale funnel 18789 → Copy your URL", "done": false },
        { "id": "sub_006", "title": "6. Generate Webhook Token: openssl rand -hex 32 → Save it", "done": false },
        { "id": "sub_007", "title": "7. Add GitHub Webhook: Settings → Webhooks → Add → URL: https://YOUR-TAILSCALE-URL/hooks/github?token=YOUR-TOKEN", "done": false },
        { "id": "sub_008", "title": "8. Test: Create a task, move to In Progress, verify MoltBot receives notification", "done": false }
      ],
      "priority": "high",
      "comments": [
        {
          "author": "Mission Control",
          "text": "Once all steps are complete, you can archive this guide or keep it as reference. Your setup is done when MoltBot responds to task changes!",
          "timestamp": "2026-01-01T00:00:00Z"
        }
      ],
      "createdAt": "2026-01-01T00:00:00Z"
    },
    {
      "id": "guide_user",
      "title": "📖 User Guide — How to Use Mission Control",
      "description": "Learn how to use Mission Control effectively. Both you AND MoltBot can manage tasks!\n\n**Two ways to manage tasks:**\n• 👤 **You** — Use the Dashboard UI (drag & drop, buttons, forms)\n• 🤖 **MoltBot** — Uses CLI scripts or edits tasks.json directly",
      "status": "permanent",
      "project": "guides",
      "tags": ["guide", "help"],
      "subtasks": [
        { "id": "sub_001", "title": "— THE BOARD —", "done": false },
        { "id": "sub_002", "title": "Columns: Permanent (recurring) → Backlog → In Progress → Review → Done", "done": false },
        { "id": "sub_003", "title": "Drag & Drop: Move tasks between columns to change status", "done": false },
        { "id": "sub_004", "title": "Click task card to open details and edit", "done": false },
        { "id": "sub_005", "title": "— CREATING TASKS —", "done": false },
        { "id": "sub_006", "title": "👤 You: Click '+' button in any column header", "done": false },
        { "id": "sub_007", "title": "🤖 MoltBot: Edits data/tasks.json or uses CLI", "done": false },
        { "id": "sub_008", "title": "— TASK DETAILS —", "done": false },
        { "id": "sub_009", "title": "Title: Short, clear name for the task", "done": false },
        { "id": "sub_010", "title": "Description: Detailed instructions (Markdown supported)", "done": false },
        { "id": "sub_011", "title": "Subtasks: Break work into smaller steps (checkable)", "done": false },
        { "id": "sub_012", "title": "Comments: Add notes, feedback, or progress updates", "done": false },
        { "id": "sub_013", "title": "Priority: High (🔴) / Medium (🟡) / Low (🟢)", "done": false },
        { "id": "sub_014", "title": "Project: Organize tasks by project/category", "done": false },
        { "id": "sub_015", "title": "— WORKFLOW WITH MOLTBOT —", "done": false },
        { "id": "sub_016", "title": "1. Create task in Backlog with clear description", "done": false },
        { "id": "sub_017", "title": "2. Move to 'In Progress' → MoltBot gets notified via webhook", "done": false },
        { "id": "sub_018", "title": "3. MoltBot works on task, updates subtasks & adds comments", "done": false },
        { "id": "sub_019", "title": "4. MoltBot moves to 'Review' when done", "done": false },
        { "id": "sub_020", "title": "5. You review: Approve → Done, or add feedback → back to In Progress", "done": false },
        { "id": "sub_021", "title": "— DASHBOARD FEATURES —", "done": false },
        { "id": "sub_022", "title": "🔍 Search: Filter tasks by text", "done": false },
        { "id": "sub_023", "title": "📁 Project filter: Click project buttons to filter", "done": false },
        { "id": "sub_024", "title": "⚙️ Settings: Add/edit projects", "done": false },
        { "id": "sub_025", "title": "📦 Archive: Store completed tasks out of sight", "done": false },
        { "id": "sub_026", "title": "👥 Team: See repo collaborators (if public)", "done": false },
        { "id": "sub_027", "title": "📚 Docs: Built-in documentation", "done": false },
        { "id": "sub_028", "title": "— MOLTBOT CAPABILITIES —", "done": false },
        { "id": "sub_029", "title": "🤖 Can CREATE tasks (via CLI or JSON)", "done": false },
        { "id": "sub_030", "title": "🤖 Can UPDATE task status, subtasks, comments", "done": false },
        { "id": "sub_031", "title": "🤖 Can MOVE tasks between columns", "done": false },
        { "id": "sub_032", "title": "🤖 Can DELETE/archive tasks", "done": false },
        { "id": "sub_033", "title": "🤖 Receives WEBHOOK when you move tasks to In Progress", "done": false }
      ],
      "priority": "medium",
      "comments": [
        {
          "author": "Mission Control",
          "text": "This guide stays in Permanent so you can always reference it. The subtasks aren't meant to be 'completed' — they're documentation!",
          "timestamp": "2026-01-01T00:00:00Z"
        }
      ],
      "createdAt": "2026-01-01T00:00:01Z"
    },
    {
      "id": "task_example",
      "title": "Example Task — Delete me when ready!",
      "description": "This is an example of what a real task looks like. Feel free to edit or delete it.\n\n**Good task descriptions include:**\n- What needs to be done\n- Why it matters\n- Any constraints or requirements\n- Links to relevant resources",
      "status": "backlog",
      "project": "default",
      "tags": ["example"],
      "subtasks": [
        { "id": "sub_001", "title": "First step of the task", "done": false },
        { "id": "sub_002", "title": "Second step", "done": false },
        { "id": "sub_003", "title": "Final step", "done": false }
      ],
      "priority": "low",
      "comments": [],
      "createdAt": "2026-01-01T00:00:02Z"
    }
  ],
  "projects": [
    { "id": "guides", "name": "Guides", "color": "#10b981", "icon": "📚" },
    { "id": "default", "name": "My Project", "color": "#3b82f6", "icon": "📁" }
  ],
  "activities": [
    { "type": "created", "actor": "Mission Control", "task": "Onboarding Guide", "time": "just now" },
    { "type": "created", "actor": "Mission Control", "task": "User Guide", "time": "just now" }
  ],
  "lastUpdated": "2026-01-01T00:00:00Z"
}
```

### assets/data/version.json

```json
{
  "version": "2.3.1",
  "buildHash": "",
  "buildTime": "2026-02-20T16:00:00Z"
}
```

### assets/examples/clawdbot-hooks-config.json

```json
{
  "hooks": {
    "enabled": true,
    "token": "YOUR_HOOK_TOKEN_HERE",
    "mappings": {
      "github": "github-mission-control.mjs"
    }
  }
}
```

### assets/examples/mission-control.json

```json
{
  "gateway": {
    "url": "http://127.0.0.1:18789",
    "hookToken": "YOUR_HOOK_TOKEN_HERE"
  },
  "workspace": {
    "path": "/Users/your-username/your-workspace",
    "tasksFile": "data/tasks.json",
    "snapshotFile": "data/.tasks-snapshot.json",
    "debugLog": "data/.webhook-debug.log"
  },
  "slack": {
    "botToken": "xoxb-YOUR-BOT-TOKEN",
    "channel": "C0123456789"
  },
  "secrets": {
    "webhookSecretFile": "~/.clawdbot/secrets/github-webhook-secret",
    "githubTokenFile": "~/.config/gh/hosts.yml"
  },
  "agent": {
    "sessionPrefix": "hook:mission-control",
    "defaultTimeout": 300,
    "epicTimeoutBase": 600,
    "epicTimeoutPerChild": 300
  }
}
```

### assets/index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mission Control - MoltBot</title>
    <style>
        :root {
            --bg-primary: #0d0d0d;
            --bg-secondary: #1a1a1a;
            --bg-card: #262626;
            --bg-modal: #1f1f1f;
            --text-primary: #ffffff;
            --text-secondary: #a0a0a0;
            --accent-blue: #3b82f6;
            --accent-green: #10b981;
            --accent-yellow: #f59e0b;
            --accent-red: #ef4444;
            --accent-purple: #8b5cf6;
            --border: #333333;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: var(--bg-primary);
            color: var(--text-primary);
            min-height: 100vh;
        }

        /* Header */
        .header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 1rem 2rem;
            background: var(--bg-secondary);
            border-bottom: 1px solid var(--border);
            position: sticky;
            top: 0;
            z-index: 100;
        }

        .header-left {
            display: flex;
            align-items: center;
            gap: 2rem;
        }

        .logo {
            font-size: 1.25rem;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }

        .nav-tabs {
            display: flex;
            gap: 0.5rem;
        }

        .nav-tab {
            padding: 0.5rem 1rem;
            border-radius: 6px;
            cursor: pointer;
            color: var(--text-secondary);
            transition: all 0.2s;
        }

        .nav-tab.active {
            background: var(--bg-card);
            color: var(--text-primary);
        }

        .header-right {
            display: flex;
            align-items: center;
            gap: 1rem;
        }

        .btn {
            padding: 0.5rem 1rem;
            border-radius: 6px;
            border: none;
            cursor: pointer;
            font-size: 0.875rem;
            transition: all 0.2s;
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
        }

        .btn-primary {
            background: var(--accent-blue);
            color: white;
        }

        .btn-primary:hover {
            background: #2563eb;
        }

        .btn-secondary {
            background: var(--bg-card);
            color: var(--text-primary);
            border: 1px solid var(--border);
        }

        .btn-secondary:hover {
            background: var(--border);
        }

        .btn-github {
            background: #24292e;
            color: white;
        }

        .btn-github:hover {
            background: #1b1f23;
        }

        .btn-danger {
            background: var(--accent-red);
            color: white;
        }

        .btn-small {
            padding: 0.375rem 0.75rem;
            font-size: 0.75rem;
        }

        .live-indicator {
            display: inline-flex;
            align-items: center;
            gap: 0.375rem;
            padding: 0.375rem 0.75rem;
            border-radius: 9999px;
            font-size: 0.75rem;
            font-weight: 500;
        }

        .live-indicator::before {
            content: '';
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: currentColor;
        }

        .live-indicator.live {
            background: rgba(16, 185, 129, 0.2);
            color: var(--accent-green);
        }

        .live-indicator.stale {
            background: rgba(245, 158, 11, 0.2);
            color: var(--accent-yellow);
        }

        /* User Profile */
        .user-profile {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            padding: 0.375rem 0.75rem;
            background: var(--bg-card);
            border-radius: 6px;
            border: 1px solid var(--border);
        }

        .user-avatar {
            width: 28px;
            height: 28px;
            border-radius: 50%;
        }

        .user-name {
            font-size: 0.875rem;
            font-weight: 500;
        }

        .user-logout {
            color: var(--text-secondary);
            cursor: pointer;
            font-size: 0.75rem;
            padding: 0.25rem 0.5rem;
            border-radius: 4px;
            transition: all 0.2s;
        }

        .user-logout:hover {
            color: var(--accent-red);
            background: rgba(239, 68, 68, 0.1);
        }

        /* Stats Bar */
        .stats-bar {
            display: flex;
            gap: 2rem;
            padding: 1rem 2rem;
            background: var(--bg-secondary);
            border-bottom: 1px solid var(--border);
        }

        .stat {
            display: flex;
            align-items: baseline;
            gap: 0.5rem;
        }

        .stat-value {
            font-size: 1.5rem;
            font-weight: 600;
        }

        .stat-label {
            color: var(--text-secondary);
            font-size: 0.875rem;
        }

        .stat-highlight {
            color: var(--accent-green);
        }

        /* Unsaved Changes Banner */
        .unsaved-banner {
            display: none;
            justify-content: space-between;
            align-items: center;
            padding: 0.75rem 2rem;
            background: var(--accent-yellow);
            color: #000;
        }

        .unsaved-banner.visible {
            display: flex;
        }

        .unsaved-text {
            font-weight: 500;
        }

        /* Version Update Banner */
        .version-banner {
            display: none;
            justify-content: space-between;
            align-items: center;
            padding: 0.75rem 2rem;
            background: linear-gradient(90deg, var(--accent-blue), var(--accent-purple));
            color: white;
            animation: versionPulse 2s ease-in-out infinite;
        }

        @keyframes versionPulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.85; }
        }

        .version-banner.visible {
            display: flex;
        }

        .version-banner-text {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-weight: 500;
        }

        .version-banner-text .update-icon {
            font-size: 1.1rem;
        }

        .version-banner .btn-refresh {
            background: rgba(255, 255, 255, 0.2);
            border: 1px solid rgba(255, 255, 255, 0.3);
            color: white;
            padding: 0.375rem 1rem;
            border-radius: 6px;
            cursor: pointer;
            font-size: 0.875rem;
            font-weight: 500;
            transition: all 0.2s;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }

        .version-banner .btn-refresh:hover {
            background: rgba(255, 255, 255, 0.3);
            transform: scale(1.02);
        }

        .version-banner .btn-dismiss {
            background: transparent;
            border: none;
            color: rgba(255, 255, 255, 0.7);
            cursor: pointer;
            padding: 0.25rem;
            margin-left: 0.5rem;
            font-size: 1.1rem;
            line-height: 1;
            transition: color 0.2s;
        }

        .version-banner .btn-dismiss:hover {
            color: white;
        }

        /* Filters */
        .filters {
            display: flex;
            gap: 0.5rem;
            padding: 1rem 2rem;
            flex-wrap: wrap;
        }

        .filter-btn {
            padding: 0.375rem 0.75rem;
            border-radius: 20px;
            background: var(--bg-card);
            border: 1px solid var(--border);
            color: var(--text-secondary);
            font-size: 0.875rem;
            cursor: pointer;
            transition: all 0.2s;
        }

        .filter-btn:hover {
            border-color: var(--accent-blue);
        }

        .filter-btn.active {
            background: var(--accent-blue);
            border-color: var(--accent-blue);
            color: white;
        }

        /* Main Layout */
        .main {
            display: flex;
            height: calc(100vh - 180px);
        }

        /* Kanban Board */
        .kanban {
            flex: 1;
            display: flex;
            gap: 1rem;
            padding: 1rem 2rem;
            overflow-x: auto;
            align-items: stretch;
        }

        .column {
            min-width: 300px;
            max-width: 350px;
            flex-shrink: 0;
            display: flex;
            flex-direction: column;
        }

        .column-header {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.75rem;
            margin-bottom: 0.75rem;
        }

        .column-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
        }

        .column-dot.recurring { background: #06b6d4; } /* Cyan/Teal for recurring */
        .column-dot.permanent { background: var(--accent-purple); }
        .column-dot.scheduled { background: #f97316; } /* Orange for scheduled */
        .column-dot.templates { background: #8B5CF6; } /* Purple for templates */
        .column-dot.backlog { background: var(--accent-yellow); }
        .column-dot.in-progress { background: var(--accent-blue); }
        .column-dot.review { background: var(--accent-green); }
        .column-dot.done { background: #6b7280; }

        .column-title {
            font-weight: 500;
        }

        .column-count {
            color: var(--text-secondary);
            font-size: 0.875rem;
        }

        .column-add {
            margin-left: auto;
            color: var(--text-secondary);
            cursor: pointer;
            font-size: 1.25rem;
            width: 24px;
            height: 24px;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 4px;
            transition: all 0.2s;
        }

        .column-add:hover {
            background: var(--bg-card);
            color: var(--accent-blue);
        }

        .column-add.disabled {
            opacity: 0.3;
            cursor: not-allowed;
        }

        .archive-all-btn {
            margin-left: auto;
            background: transparent;
            border: 1px solid var(--border);
            color: var(--text-secondary);
            padding: 0.25rem 0.5rem;
            border-radius: 4px;
            font-size: 0.7rem;
            cursor: pointer;
            transition: all 0.2s;
        }

        .archive-all-btn:hover {
            background: var(--accent-purple);
            border-color: var(--accent-purple);
            color: white;
        }

        .task-card.archived {
            opacity: 0.6;
            border-left: 3px solid var(--accent-purple);
        }

        .task-card.archived .task-title::before {
            content: '📦 ';
        }

        .archived-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.25rem;
            background: rgba(139, 92, 246, 0.2);
            color: var(--accent-purple);
            padding: 0.125rem 0.375rem;
            border-radius: 4px;
            font-size: 0.65rem;
            font-weight: 500;
        }

        .column-tasks {
            display: flex;
            flex-direction: column;
            gap: 0.75rem;
            flex: 1;
            padding-bottom: 1rem;
            align-items: stretch; /* Cards take full width but not full height */
        }

        /* Task Card */
        .task-card {
            background: var(--bg-card);
            border-radius: 8px;
            padding: 1rem;
            cursor: pointer;
            border: 1px solid transparent;
            /* No automatic animation - FLIP handles movement */
            transition: opacity 0.3s, filter 0.3s;
            /* Prevent stretching */
            display: block;
            height: auto;
        }
        
        .task-card.search-dimmed {
            opacity: 0.25;
            filter: grayscale(0.5);
            pointer-events: none;
        }

        /* Cron Cards */
        .cron-card {
            background: var(--bg-card);
            border-radius: 8px;
            padding: 0.875rem;
            border-left: 3px solid #06b6d4;
            margin-bottom: 0.5rem;
            cursor: pointer;
            transition: transform 0.2s, border-color 0.2s;
        }
        
        .cron-card:hover {
            transform: translateY(-2px);
            border-color: #22d3ee;
        }
        
        .cron-card[draggable="true"] {
            cursor: grab;
        }
        
        .cron-card.dragging {
            opacity: 0.4;
            cursor: grabbing;
        }
        
        /* Template Cards */
        .template-card {
            background: var(--bg-card);
            border-radius: 8px;
            padding: 0.875rem;
            border-left: 3px solid #8B5CF6;
            margin-bottom: 0.5rem;
            cursor: pointer;
            transition: transform 0.2s, border-color 0.2s;
        }
        
        .template-card:hover {
            transform: translateY(-2px);
            border-color: #a78bfa;
        }
        
        .template-card .template-name {
            font-weight: 500;
            font-size: 0.9rem;
            margin-bottom: 0.25rem;
        }
        
        .template-card .template-description {
            color: var(--text-secondary);
            font-size: 0.8rem;
            margin-bottom: 0.5rem;
            display: -webkit-box;
            -webkit-line-clamp: 2;
            -webkit-box-orient: vertical;
            overflow: hidden;
        }
        
        .template-card .template-meta {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.75rem;
            color: var(--text-secondary);
        }
        
        .template-card .execution-count {
            display: inline-flex;
            align-items: center;
            gap: 0.25rem;
            background: rgba(139, 92, 246, 0.15);
            color: #a78bfa;
            padding: 0.125rem 0.5rem;
            border-radius: 4px;
        }
        
        .template-card .template-actions {
            display: flex;
            gap: 0.25rem;
            margin-top: 0.5rem;
        }
        
        .template-card .template-action-btn {
            flex: 1;
            padding: 0.25rem 0.5rem;
            border: none;
            border-radius: 4px;
            font-size: 0.7rem;
            cursor: pointer;
            transition: all 0.2s;
            background: rgba(139, 92, 246, 0.15);
            color: #a78bfa;
        }
        
        .template-card .template-action-btn:hover {
            background: rgba(139, 92, 246, 0.3);
        }
        
        .template-card .template-action-btn.run {
            background: rgba(16, 185, 129, 0.15);
            color: var(--accent-green);
        }
        
        .template-card .template-action-btn.run:hover {
            background: rgba(16, 185, 129, 0.3);
        }
        
        /* Scheduled Task Cards */
        .scheduled-card {
            background: var(--bg-card);
            border-radius: 8px;
            padding: 0.875rem;
            border-left: 3px solid #f97316;
            margin-bottom: 0.5rem;
            cursor: pointer;
            transition: transform 0.2s, border-color 0.2s;
        }
        
        .scheduled-card:hover {
            transform: translateY(-2px);
            border-color: #fb923c;
        }
        
        .scheduled-card .scheduled-name {
            font-weight: 500;
            font-size: 0.9rem;
            margin-bottom: 0.25rem;
        }
        
        .scheduled-card .scheduled-time {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.75rem;
            margin-bottom: 0.5rem;
        }
        
        .scheduled-card .countdown {
            display: inline-flex;
            align-items: center;
            gap: 0.25rem;
            background: rgba(249, 115, 22, 0.15);
            color: #fb923c;
            padding: 0.125rem 0.5rem;
            border-radius: 4px;
        }
        
        .scheduled-card .countdown.overdue {
            background: rgba(239, 68, 68, 0.15);
            color: var(--accent-red);
            animation: pulse 1s infinite;
        }
        
        .cron-card .cron-name {
            font-weight: 500;
            font-size: 0.9rem;
            margin-bottom: 0.25rem;
        }
        
        .cron-card .cron-schedule {
            color: var(--text-secondary);
            font-size: 0.8rem;
            margin-bottom: 0.5rem;
        }
        
        .cron-card .cron-status {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.75rem;
        }
        
        .cron-card .cron-status-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
        }
        
        .cron-card .cron-status-dot.ok { background: var(--accent-green); }
        .cron-card .cron-status-dot.error { background: var(--accent-red); }
        .cron-card .cron-status-dot.disabled { background: var(--text-secondary); }
        .cron-card .cron-status-dot.pending { background: var(--accent-yellow, #f59e0b); animation: pulse 2s infinite; }
        .cron-card .cron-status-dot.running { 
            background: var(--accent-blue);
            animation: pulse 1s infinite;
        }
        
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.4; }
        }
        
        .cron-card .cron-next {
            color: var(--text-secondary);
            font-size: 0.75rem;
            margin-top: 0.25rem;
        }
        
        /* Search Input */
        .search-container {
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        .search-input-wrapper {
            position: relative;
            display: inline-block;
        }
        
        .search-input {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 6px;
            padding: 0.5rem 2rem 0.5rem 2.25rem;
            color: var(--text-primary);
            font-size: 0.875rem;
            width: 200px;
            transition: all 0.2s;
        }
        
        .search-input:focus,
        .search-input.expanded {
            outline: none;
            border-color: var(--accent-blue);
            width: 280px;
        }
        
        .search-input::placeholder {
            color: var(--text-secondary);
        }
        
        .search-icon {
            position: absolute;
            left: 0.75rem;
            top: 50%;
            transform: translateY(-50%);
            color: var(--text-secondary);
            pointer-events: none;
        }
        
        .search-clear {
            position: absolute;
            right: 0.5rem;
            top: 50%;
            transform: translateY(-50%);
            background: none;
            border: none;
            color: var(--text-secondary);
            cursor: pointer;
            padding: 0.25rem;
            display: none;
            font-size: 1rem;
            line-height: 1;
        }
        
        .search-clear:hover {
            color: var(--text-primary);
        }
        
        .search-input:not(:placeholder-shown) ~ .search-clear {
            display: block;
        }
        
        .search-info {
            font-size: 0.75rem;
            color: var(--text-secondary);
            white-space: nowrap;
        }

        .archive-search-toggle {
            display: flex;
            align-items: center;
            gap: 0.25rem;
            font-size: 0.7rem;
            color: var(--text-secondary);
            cursor: pointer;
            padding: 0.25rem 0.5rem;
            border-radius: 4px;
            transition: all 0.2s;
            user-select: none;
        }

        .archive-search-toggle:hover {
            background: var(--bg-card);
        }

        .archive-search-toggle input {
            cursor: pointer;
        }

        .archive-search-toggle input:checked + span {
            color: var(--accent-purple);
        }

        .task-card.priority-changed {
            animation: priorityPulse 0.5s ease-out;
        }

        /* Old dragging styles moved to Drag & Drop section below */

        @keyframes priorityPulse {
            0% { transform: scale(1); }
            50% { transform: scale(1.02); box-shadow: 0 0 20px rgba(99, 102, 241, 0.4); }
            100% { transform: scale(1); }
        }

        .task-card:hover {
            border-color: var(--border);
            transform: translateY(-2px);
        }

        .task-card.priority-high {
            border-left: 3px solid var(--accent-red);
        }

        .task-card.priority-medium {
            border-left: 3px solid var(--accent-yellow);
        }

        .task-title {
            font-weight: 500;
            margin-bottom: 0.5rem;
            display: flex;
            align-items: flex-start;
            gap: 0.5rem;
        }

        .task-title-text {
            flex: 1;
        }

        .task-description {
            color: var(--text-secondary);
            font-size: 0.875rem;
            margin-bottom: 0.75rem;
            display: -webkit-box;
            -webkit-line-clamp: 2;
            -webkit-box-orient: vertical;
            overflow: hidden;
            max-height: 2.8em; /* Fallback: ~2 lines at 0.875rem */
            line-height: 1.4;
            white-space: pre-line; /* Respect newlines but wrap */
        }

        .task-meta {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 0.5rem;
        }

        .task-comment-indicator {
            display: flex;
            align-items: center;
            gap: 4px;
            color: var(--text-muted);
            font-size: 0.75rem;
            flex-shrink: 0;
        }

        .task-comment-indicator svg {
            opacity: 0.7;
        }
        
        /* Processing indicator (agent working on task) */
        .task-processing {
            display: flex;
            align-items: center;
            gap: 8px;
            padding: 6px 10px;
            margin: 8px 0;
            background: linear-gradient(90deg, rgba(99, 102, 241, 0.15), rgba(59, 130, 246, 0.15));
            border-radius: 6px;
            font-size: 0.75rem;
            color: var(--accent-blue);
            animation: processingPulse 2s ease-in-out infinite;
        }
        
        /* Pulsing border effect on processing task cards */
        .task-card.processing-active {
            border-color: var(--accent-blue) !important;
            box-shadow: 0 0 0 0 rgba(59, 130, 246, 0.4);
            animation: processingBorderPulse 2s ease-in-out infinite;
        }
        
        @keyframes processingBorderPulse {
            0%, 100% { 
                box-shadow: 0 0 0 0 rgba(59, 130, 246, 0.4);
            }
            50% { 
                box-shadow: 0 0 0 8px rgba(59, 130, 246, 0);
            }
        }
        
        /* Timeout warning (30+ minutes) */
        .task-processing.timeout-warning {
            background: linear-gradient(90deg, rgba(245, 158, 11, 0.2), rgba(239, 68, 68, 0.15));
            color: var(--accent-yellow);
        }
        
        .task-card.processing-timeout {
            border-color: var(--accent-red) !important;
            box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.4);
            animation: timeoutBorderPulse 2s ease-in-out infinite;
        }
        
        @keyframes timeoutBorderPulse {
            0%, 100% { 
                box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.3);
            }
            50% { 
                box-shadow: 0 0 0 6px rgba(239, 68, 68, 0);
            }
        }
        
        .processing-time {
            font-size: 0.7rem;
            opacity: 0.8;
        }
        
        @keyframes processingPulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.7; }
        }
        
        .processing-spinner {
            width: 14px;
            height: 14px;
            border: 2px solid rgba(99, 102, 241, 0.3);
            border-top-color: var(--accent);
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }
        
        @keyframes spin {
            to { transform: rotate(360deg); }
        }

        .task-tags {
            display: flex;
            gap: 0.375rem;
            flex-wrap: wrap;
        }

        .task-tag {
            padding: 0.125rem 0.5rem;
            border-radius: 4px;
            font-size: 0.75rem;
            background: var(--bg-secondary);
            /* Prevent other class rules from affecting tag size */
            min-height: auto !important;
            height: auto !important;
            display: inline-block;
        }

        .task-tag.linkedin { background: #0077b520; color: #0077b5; }
        .task-tag.project-a { background: #10b98120; color: #10b981; }
        .task-tag.project-b { background: #8b5cf620; color: #8b5cf6; }
        .task-tag.system { background: #6b728020; color: #9ca3af; }

        .tag-chip {
            display: inline-flex;
            align-items: center;
            gap: 4px;
            padding: 4px 8px;
            background: var(--bg-secondary);
            border: 1px solid var(--border-color);
            border-radius: 16px;
            font-size: 0.8rem;
        }
        .tag-chip .tag-remove {
            cursor: pointer;
            opacity: 0.6;
            font-size: 0.9rem;
        }
        .tag-chip .tag-remove:hover {
            opacity: 1;
            color: #ef4444;
        }

        .btn-icon {
            background: none;
            border: none;
            font-size: 1.2rem;
            cursor: pointer;
            padding: 4px 8px;
            border-radius: 4px;
            transition: background 0.2s;
        }
        .btn-icon:hover {
            background: var(--bg-secondary);
        }

        .project-item {
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 10px 12px;
            background: var(--bg-secondary);
            border-radius: 8px;
            margin-bottom: 8px;
        }
        .project-item .project-icon {
            font-size: 1.2rem;
        }
        .project-item .project-color {
            width: 16px;
            height: 16px;
            border-radius: 50%;
        }
        .project-item .project-name {
            flex: 1;
            font-weight: 500;
        }
        .project-item .project-id {
            color: var(--text-secondary);
            font-size: 0.8rem;
        }
        .project-item .project-actions {
            display: flex;
            gap: 4px;
        }
        .project-item .project-actions button {
            background: none;
            border: none;
            cursor: pointer;
            padding: 4px;
            border-radius: 4px;
            opacity: 0.6;
        }
        .project-item .project-actions button:hover {
            opacity: 1;
            background: var(--bg-primary);
        }

        .emoji-btn {
            width: 36px;
            height: 36px;
            font-size: 1.2rem;
            border: 1px solid var(--border-color);
            background: var(--bg-secondary);
            border-radius: 6px;
            cursor: pointer;
            transition: all 0.15s;
        }
        .emoji-btn:hover {
            background: var(--bg-primary);
            transform: scale(1.1);
        }
        .emoji-btn.selected {
            border-color: var(--accent);
            background: var(--accent);
        }

        .view {
            display: none;
        }
        .view.active {
            display: block;
        }

        .docs-container h2 {
            border-bottom: 1px solid var(--border-color);
            padding-bottom: 0.5rem;
        }
        .docs-container code {
            background: var(--bg-secondary);
            padding: 2px 6px;
            border-radius: 4px;
            font-family: monospace;
        }
        .docs-container details {
            background: var(--bg-secondary);
            padding: 1rem;
            border-radius: 8px;
        }
        .docs-container details summary {
            outline: none;
        }

        .task-date {
            color: var(--text-secondary);
            font-size: 0.75rem;
        }

        .task-subtasks {
            margin-top: 0.75rem;
            padding-top: 0.75rem;
            border-top: 1px solid var(--border);
        }

        .subtask-progress {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.75rem;
            color: var(--text-secondary);
        }

        .progress-bar {
            flex: 1;
            height: 4px;
            background: var(--bg-secondary);
            border-radius: 2px;
            overflow: hidden;
        }

        .progress-fill {
            height: 100%;
            background: var(--accent-green);
            transition: width 0.3s;
        }

        /* Subtasks in Modal */
        .subtasks-list {
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
            margin-bottom: 0.75rem;
            max-height: 200px;
            overflow-y: auto;
        }

        .subtask-item {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.5rem;
            background: var(--bg-secondary);
            border-radius: 4px;
        }

        .subtask-item input[type="checkbox"] {
            width: 18px;
            height: 18px;
            cursor: pointer;
        }

        .subtask-item .subtask-title {
            flex: 1;
            font-size: 0.875rem;
        }

        .subtask-item .subtask-title.done {
            text-decoration: line-through;
            color: var(--text-secondary);
        }

        .subtask-item .subtask-delete {
            background: none;
            border: none;
            color: var(--text-secondary);
            cursor: pointer;
            padding: 0.25rem;
            font-size: 1rem;
            opacity: 0;
            transition: opacity 0.2s;
        }

        .subtask-item:hover .subtask-delete {
            opacity: 1;
        }

        .subtask-item .subtask-delete:hover {
            color: var(--accent-red);
        }

        .subtask-add, .comment-add {
            display: flex;
            gap: 0.5rem;
            align-items: flex-start;
        }

        .subtask-add input, .comment-add textarea {
            flex: 1;
        }

        /* Comments in Modal */
        .comments-list {
            display: flex;
            flex-direction: column;
            gap: 0.75rem;
            margin-bottom: 0.75rem;
            max-height: 200px;
            overflow-y: auto;
        }

        .comment-item {
            padding: 0.75rem;
            background: var(--bg-secondary);
            border-radius: 4px;
        }

        .comment-header {
            display: flex;
            justify-content: space-between;
            margin-bottom: 0.25rem;
        }

        .comment-author {
            font-weight: 500;
            font-size: 0.875rem;
        }

        .comment-time {
            font-size: 0.75rem;
            color: var(--text-secondary);
        }

        .comment-text {
            font-size: 0.875rem;
            color: var(--text-secondary);
        }

        /* Task Actions (Review buttons) */
        .task-actions {
            display: flex;
            gap: 0.5rem;
            margin-top: 0.75rem;
            padding-top: 0.75rem;
            border-top: 1px solid var(--border);
        }

        .task-action-btn {
            flex: 1;
            padding: 0.375rem 0.5rem;
            border: none;
            border-radius: 4px;
            font-size: 0.75rem;
            cursor: pointer;
            transition: all 0.2s;
        }

        .task-action-btn.done {
            background: rgba(16, 185, 129, 0.2);
            color: var(--accent-green);
        }

        .task-action-btn.done:hover {
            background: rgba(16, 185, 129, 0.4);
        }

        .task-action-btn.backlog {
            background: rgba(245, 158, 11, 0.2);
            color: var(--accent-yellow);
        }

        .task-action-btn.backlog:hover {
            background: rgba(245, 158, 11, 0.4);
        }

        .task-action-btn.archive {
            background: rgba(139, 92, 246, 0.2);
            color: var(--accent-purple);
        }

        .task-action-btn.archive:hover {
            background: rgba(139, 92, 246, 0.4);
        }

        .task-action-btn.unarchive {
            background: rgba(59, 130, 246, 0.2);
            color: var(--accent-blue);
        }

        .task-action-btn.unarchive:hover {
            background: rgba(59, 130, 246, 0.4);
        }

        /* Drag & Drop - Trello-style smooth animations */
        .task-card[draggable="true"] {
            cursor: grab;
            transition: transform 0.2s cubic-bezier(0.2, 0, 0.2, 1),
                        opacity 0.2s ease,
                        margin 0.2s cubic-bezier(0.2, 0, 0.2, 1);
        }

        .task-card.dragging {
            opacity: 0.4;
            cursor: grabbing;
            transform: scale(0.95) rotate(2deg);
            z-index: 1000;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        }

        .column-tasks.drag-over {
            background: rgba(59, 130, 246, 0.05);
            border-radius: 8px;
        }

        /* Smooth gap opening for drop target */
        .task-card.make-space-above {
            margin-top: 60px;
        }

        .task-card.make-space-below {
            margin-bottom: 60px;
        }

        /* Visual drop indicator line */
        .drop-indicator {
            height: 3px;
            background: linear-gradient(90deg, var(--accent), var(--accent-blue));
            border-radius: 2px;
            margin: 2px 0;
            opacity: 0;
            transition: opacity 0.15s ease;
            pointer-events: none;
        }

        .drop-indicator.visible {
            opacity: 1;
        }

        /* Empty column drop zone */
        .column-tasks.drag-over:empty::after {
            content: 'Drop here';
            display: block;
            padding: 40px 20px;
            text-align: center;
            color: var(--accent-blue);
            font-size: 0.875rem;
            border: 2px dashed var(--accent-blue);
            border-radius: 8px;
            opacity: 0.7;
        }

        /* Prevent janky transitions during render */
        .column-tasks.no-transition .task-card {
            transition: none !important;
            animation: none !important;
        }

        /* Activity Feed */
        .activity {
            width: 320px;
            background: var(--bg-secondary);
            border-left: 1px solid var(--border);
            padding: 1rem;
            overflow-y: auto;
            transition: all 0.3s ease;
            position: relative;
        }

        .activity.collapsed {
            width: 0;
            padding: 0;
            border-left: none;
            overflow: hidden;
        }

        .activity-toggle {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 24px;
            height: 24px;
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 4px;
            cursor: pointer;
            color: var(--text-secondary);
            font-size: 0.875rem;
            transition: all 0.2s;
            margin-left: auto;
        }

        .activity-toggle:hover {
            background: var(--border);
            color: var(--text-primary);
        }

        /* Reopen button when collapsed */
        .activity-reopen {
            position: fixed;
            right: 0;
            top: 50%;
            transform: translateY(-50%);
            width: 32px;
            height: 80px;
            background: var(--bg-secondary);
            border: 1px solid var(--border);
            border-right: none;
            border-radius: 8px 0 0 8px;
            cursor: pointer;
            display: none;
            align-items: center;
            justify-content: center;
            color: var(--text-secondary);
            font-size: 0.75rem;
            writing-mode: vertical-rl;
            text-orientation: mixed;
            z-index: 100;
        }

        .activity-reopen:hover {
            background: var(--bg-card);
            color: var(--text-primary);
        }

        .activity.collapsed ~ .activity-reopen,
        body:has(.activity.collapsed) .activity-reopen {
            display: flex;
        }

        .activity-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-weight: 600;
            margin-bottom: 1rem;
            color: var(--text-secondary);
            font-size: 0.875rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        .activity-list {
            display: flex;
            flex-direction: column;
            gap: 1rem;
        }

        .activity-item {
            display: flex;
            gap: 0.75rem;
            font-size: 0.875rem;
        }

        .activity-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            margin-top: 0.375rem;
            flex-shrink: 0;
        }

        .activity-dot.created { background: var(--accent-green); }
        .activity-dot.moved { background: var(--accent-blue); }
        .activity-dot.completed { background: var(--accent-purple); }
        .activity-dot.deleted { background: var(--accent-red); }
        .activity-dot.archive { background: var(--accent-purple); }
        .activity-dot.unarchive { background: var(--accent-blue); }

        .activity-content {
            flex: 1;
        }

        .activity-actor {
            font-weight: 500;
        }

        .activity-action {
            color: var(--text-secondary);
        }

        .activity-task {
            color: var(--accent-blue);
        }

        .activity-time {
            color: var(--text-secondary);
            font-size: 0.75rem;
            margin-top: 0.25rem;
        }

        /* Empty State */
        .empty-state {
            color: var(--text-secondary);
            text-align: center;
            padding: 2rem;
            font-size: 0.875rem;
        }

        /* Modal */
        .modal-overlay {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(0, 0, 0, 0.7);
            display: none;
            justify-content: center;
            align-items: center;
            z-index: 1000;
        }

        .modal-overlay.visible {
            display: flex;
        }

        .modal {
            background: var(--bg-modal);
            border-radius: 12px;
            padding: 2rem;
            max-width: 500px;
            width: 90%;
            max-height: 90vh;
            overflow-y: auto;
            border: 1px solid var(--border);
        }

        .modal-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 1.5rem;
        }

        .modal-title {
            font-size: 1.25rem;
            font-weight: 600;
        }

        .modal-close {
            background: none;
            border: none;
            color: var(--text-secondary);
            font-size: 1.5rem;
            cursor: pointer;
            padding: 0.25rem;
            line-height: 1;
        }

        .modal-close:hover {
            color: var(--text-primary);
        }

        .modal-body {
            margin-bottom: 1.5rem;
        }

        .modal-footer {
            display: flex;
            justify-content: flex-end;
            gap: 0.75rem;
        }

        /* Form Elements */
        .form-group {
            margin-bottom: 1.25rem;
        }

        .form-label {
            display: block;
            margin-bottom: 0.5rem;
            font-weight: 500;
            font-size: 0.875rem;
        }

        .form-input {
            width: 100%;
            padding: 0.75rem;
            border-radius: 6px;
            border: 1px solid var(--border);
            background: var(--bg-card);
            color: var(--text-primary);
            font-size: 0.875rem;
        }

        .form-input:focus {
            outline: none;
            border-color: var(--accent-blue);
        }

        .form-hint {
            margin-top: 0.5rem;
            font-size: 0.75rem;
            color: var(--text-secondary);
        }

        .form-hint a {
            color: var(--accent-blue);
        }

        /* Steps */
        .steps {
            display: flex;
            flex-direction: column;
            gap: 1rem;
            margin-bottom: 1.5rem;
        }

        .step {
            display: flex;
            gap: 1rem;
            align-items: flex-start;
        }

        .step-number {
            width: 28px;
            height: 28px;
            border-radius: 50%;
            background: var(--accent-blue);
            color: white;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.875rem;
            font-weight: 600;
            flex-shrink: 0;
        }

        .step-content {
            flex: 1;
        }

        .step-title {
            font-weight: 500;
            margin-bottom: 0.25rem;
        }

        .step-description {
            font-size: 0.875rem;
            color: var(--text-secondary);
        }

        /* Validation States */
        .validation-loading {
            display: none;
            align-items: center;
            gap: 0.5rem;
            margin-top: 0.5rem;
            font-size: 0.875rem;
            color: var(--text-secondary);
        }

        .validation-loading.visible {
            display: flex;
        }

        .validation-success {
            display: none;
            align-items: center;
            gap: 0.5rem;
            margin-top: 0.5rem;
            font-size: 0.875rem;
            color: var(--accent-green);
        }

        .validation-success.visible {
            display: flex;
        }

        .validation-error {
            display: none;
            align-items: center;
            gap: 0.5rem;
            margin-top: 0.5rem;
            font-size: 0.875rem;
            color: var(--accent-red);
        }

        .validation-error.visible {
            display: flex;
        }

        /* Spinner */
        .spinner {
            width: 16px;
            height: 16px;
            border: 2px solid var(--border);
            border-top-color: var(--accent-blue);
            border-radius: 50%;
            animation: spin 0.8s linear infinite;
        }

        @keyframes spin {
            to { transform: rotate(360deg); }
        }

        /* Toast */
        .toast-container {
            position: fixed;
            bottom: 2rem;
            right: 2rem;
            z-index: 2000;
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
        }

        .toast {
            padding: 1rem 1.5rem;
            border-radius: 8px;
            background: var(--bg-card);
            border: 1px solid var(--border);
            display: flex;
            align-items: center;
            gap: 0.75rem;
            animation: slideIn 0.3s ease;
        }

        .toast.success {
            border-color: var(--accent-green);
        }

        .toast.error {
            border-color: var(--accent-red);
        }

        @keyframes slideIn {
            from {
                transform: translateX(100%);
                opacity: 0;
            }
            to {
                transform: translateX(0);
                opacity: 1;
            }
        }

        /* Mobile Responsive */
        @media (max-width: 768px) {
            .header {
                flex-direction: column;
                gap: 1rem;
                padding: 1rem;
            }

            .header-left {
                flex-direction: column;
                gap: 1rem;
                width: 100%;
            }

            .stats-bar {
                flex-wrap: wrap;
                gap: 1rem;
                padding: 1rem;
            }

            .main {
                flex-direction: column;
                height: auto;
            }

            .kanban {
                padding: 1rem;
                flex-direction: column;
            }

            .column {
                min-width: 100%;
                max-width: 100%;
            }

            .activity {
                width: 100%;
                border-left: none;
                border-top: 1px solid var(--border);
            }
        }

        /* === LOGIN SCREEN === */
        .login-screen {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: linear-gradient(135deg, var(--bg-primary) 0%, #1a1a2e 100%);
            display: flex;
            justify-content: center;
            align-items: center;
            z-index: 9999;
        }

        .login-container {
            text-align: center;
            max-width: 480px;
            width: 90%;
        }

        .login-logo {
            font-size: 4rem;
            margin-bottom: 1rem;
            animation: float 3s ease-in-out infinite;
        }

        @keyframes float {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-10px); }
        }

        .login-title {
            font-size: 2.5rem;
            font-weight: 700;
            color: var(--text-primary);
            margin-bottom: 0.5rem;
        }

        .login-subtitle {
            color: var(--text-secondary);
            margin-bottom: 2rem;
            font-size: 1.1rem;
        }

        .login-card {
            background: var(--bg-secondary);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 2rem;
            text-align: left;
        }

        .login-card h2 {
            color: var(--text-primary);
            margin-bottom: 0.5rem;
            font-size: 1.3rem;
        }

        .login-card > p {
            color: var(--text-secondary);
            margin-bottom: 1.5rem;
        }

        .login-steps {
            margin-bottom: 1.5rem;
        }

        .login-step {
            display: flex;
            gap: 1rem;
            margin-bottom: 1rem;
            align-items: flex-start;
        }

        .login-step-num {
            background: var(--accent);
            color: white;
            width: 24px;
            height: 24px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.8rem;
            font-weight: 600;
            flex-shrink: 0;
        }

        .login-step strong {
            display: block;
            color: var(--text-primary);
            margin-bottom: 2px;
        }

        .login-link {
            color: var(--accent);
            text-decoration: none;
            font-size: 0.9rem;
        }

        .login-link:hover {
            text-decoration: underline;
        }

        .login-hint {
            color: var(--text-muted);
            font-size: 0.85rem;
        }

        .login-form {
            margin-top: 1.5rem;
        }

        .login-input {
            width: 100%;
            padding: 0.875rem 1rem;
            background: var(--bg-tertiary);
            border: 1px solid var(--border);
            border-radius: 8px;
            color: var(--text-primary);
            font-size: 1rem;
            margin-bottom: 1rem;
            box-sizing: border-box;
        }

        .login-input:focus {
            outline: none;
            border-color: var(--accent);
        }

        .login-btn {
            width: 100%;
            padding: 0.875rem 1.5rem;
            background: #238636;
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 0.5rem;
            transition: background 0.2s;
        }

        .login-btn:hover {
            background: #2ea043;
        }

        .login-btn:disabled {
            opacity: 0.6;
            cursor: not-allowed;
        }

        .login-error {
            display: none;
            color: var(--accent-red);
            margin-top: 1rem;
            padding: 0.75rem;
            background: rgba(239, 68, 68, 0.1);
            border-radius: 8px;
            font-size: 0.9rem;
        }

        .login-loading {
            display: none;
            align-items: center;
            justify-content: center;
            gap: 0.5rem;
            margin-top: 1rem;
            color: var(--text-secondary);
        }

        .login-security {
            margin-top: 1.5rem;
            text-align: center;
            color: var(--text-muted);
            font-size: 0.85rem;
        }

        #dashboard {
            min-height: 100vh;
        }

        /* === PEOPLE / COLLABORATORS === */
        .people-container {
            max-width: 1000px;
            margin: 0 auto;
            padding: 2rem;
        }

        .people-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 2rem;
        }

        .people-header h1 {
            font-size: 1.75rem;
            font-weight: 600;
        }

        .people-stats {
            display: flex;
            gap: 1rem;
        }

        .people-stat {
            background: var(--bg-card);
            padding: 0.5rem 1rem;
            border-radius: 8px;
            font-size: 0.875rem;
            color: var(--text-secondary);
        }

        .people-stat strong {
            color: var(--text-primary);
        }

        .collaborators-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
            gap: 1rem;
        }

        .collaborator-card {
            background: var(--bg-card);
            border-radius: 12px;
            padding: 1.25rem;
            display: flex;
            align-items: center;
            gap: 1rem;
            transition: all 0.2s;
            border: 1px solid var(--border);
        }

        .collaborator-card:hover {
            border-color: var(--accent-blue);
            transform: translateY(-2px);
        }

        .collaborator-avatar {
            width: 56px;
            height: 56px;
            border-radius: 50%;
            object-fit: cover;
            border: 2px solid var(--border);
        }

        .collaborator-info {
            flex: 1;
            min-width: 0;
        }

        .collaborator-name {
            font-weight: 600;
            font-size: 1rem;
            margin-bottom: 0.25rem;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }

        .collaborator-username {
            color: var(--text-secondary);
            font-size: 0.875rem;
            margin-bottom: 0.5rem;
        }

        .collaborator-username a {
            color: var(--text-secondary);
            text-decoration: none;
        }

        .collaborator-username a:hover {
            color: var(--accent-blue);
        }

        .collaborator-role {
            display: inline-flex;
            align-items: center;
            gap: 0.35rem;
            padding: 0.25rem 0.6rem;
            border-radius: 12px;
            font-size: 0.75rem;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.02em;
        }

        .role-admin {
            background: rgba(239, 68, 68, 0.15);
            color: #f87171;
        }

        .role-maintain {
            background: rgba(139, 92, 246, 0.15);
            color: #a78bfa;
        }

        .role-write {
            background: rgba(59, 130, 246, 0.15);
            color: #60a5fa;
        }

        .role-triage {
            background: rgba(245, 158, 11, 0.15);
            color: #fbbf24;
        }

        .role-read {
            background: rgba(107, 114, 128, 0.15);
            color: #9ca3af;
        }

        .people-loading {
            text-align: center;
            padding: 4rem 2rem;
            color: var(--text-secondary);
        }

        .people-loading .spinner {
            width: 40px;
            height: 40px;
            border: 3px solid var(--border);
            border-top-color: var(--accent-blue);
            border-radius: 50%;
            animation: spin 1s linear infinite;
            margin: 0 auto 1rem;
        }

        .people-empty {
            text-align: center;
            padding: 4rem 2rem;
            color: var(--text-secondary);
        }

        .people-empty-icon {
            font-size: 3rem;
            margin-bottom: 1rem;
        }

        @keyframes spin {
            to { transform: rotate(360deg); }
        }
    </style>
</head>
<body>
    <!-- Login Required Screen (shown when not authenticated) -->
    <div id="login-screen" class="login-screen">
        <div class="login-container">
            <div class="login-logo">🎯</div>
            <h1 class="login-title">Mission Control</h1>
            <p class="login-subtitle">Task & Project Management Dashboard</p>

            <div class="login-card">
                <h2>🔐 Login Required</h2>
                <p>Connect your GitHub account to access the dashboard.</p>

                <div class="login-steps">
                    <div class="login-step">
                        <span class="login-step-num">1</span>
                        <div>
                            <strong>Create a Personal Access Token</strong>
                            <a href="https://github.com/settings/tokens/new?scopes=repo&description=Mission%20Control%20Dashboard" target="_blank" class="login-link">
                                Create token on GitHub →
                            </a>
                        </div>
                    </div>
                    <div class="login-step">
                        <span class="login-step-num">2</span>
                        <div>
                            <strong>Select "repo" scope</strong>
                            <span class="login-hint">Allows read/write access to repositories</span>
                        </div>
                    </div>
                    <div class="login-step">
                        <span class="login-step-num">3</span>
                        <div>
                            <strong>Paste your token below</strong>
                            <span class="login-hint">Starts with "ghp_"</span>
                        </div>
                    </div>
                </div>

                <div class="login-form">
                    <input type="password" id="login-token-input" class="login-input" placeholder="ghp_xxxxxxxxxxxxxxxxxxxx" autocomplete="off">
                    <button id="login-btn" class="login-btn" onclick="handleLogin()">
                        <svg width="20" height="20" viewBox="0 0 16 16" fill="currentColor">
                            <path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/>
                        </svg>
                        Connect with GitHub
                    </button>
                    <div id="login-error" class="login-error"></div>
                    <div id="login-loading" class="login-loading">
                        <div class="spinner"></div>
                        <span>Validating...</span>
                    </div>
                </div>

                <p class="login-security">🔒 Your token is stored locally and never sent anywhere except GitHub.</p>
            </div>
        </div>
    </div>

    <!-- Main Dashboard (hidden until authenticated) -->
    <div id="dashboard" class="dashboard" style="display: none;">

    <header class="header">
        <div class="header-left">
            <div class="logo">
                <span>🎯</span>
                <span>Mission Control</span>
            </div>
            <nav class="nav-tabs">
                <div class="nav-tab active" data-view="tasks" onclick="switchView('tasks')">Tasks</div>
                <div class="nav-tab" data-view="docs" onclick="switchView('docs')">Docs</div>
                <div class="nav-tab" data-view="people" onclick="switchView('people')">People</div>
            </nav>
            
            <!-- Search -->
            <div class="search-container">
                <div class="search-input-wrapper">
                    <input type="text" 
                           id="search-input" 
                           class="search-input" 
                           placeholder="Search tasks..." 
                           oninput="handleSearch(this.value)"
                           onkeydown="if(event.key==='Escape'){clearSearch()}">
                    <svg class="search-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <circle cx="11" cy="11" r="8"></circle>
                        <path d="M21 21l-4.35-4.35"></path>
                    </svg>
                    <button class="search-clear" onmousedown="event.preventDefault()" onclick="clearSearch()" title="Clear search">×</button>
                </div>
                <span class="search-info" id="search-info"></span>
                <label class="archive-search-toggle" title="Include archived tasks in search">
                    <input type="checkbox" id="search-include-archived" onchange="toggleArchiveSearch(this.checked)">
                    <span>📦 Archive</span>
                </label>
            </div>
        </div>
        <div class="header-right">
            <span class="live-indicator live" id="live-indicator">Live</span>
            <button class="btn btn-secondary" onclick="pollForUpdates(); window.location.reload()">↻ Refresh</button>

            <!-- Not Logged In -->
            <button class="btn btn-github" id="btn-connect" onclick="showAuthModal()">
                <svg width="16" height="16" viewBox="0 0 16 16" fill="currentColor">
                    <path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/>
                </svg>
                Connect GitHub
            </button>

            <!-- Logged In (hidden by default) -->
            <div class="user-profile" id="user-profile" style="display: none;">
                <img class="user-avatar" id="user-avatar" src="" alt="Avatar">
                <span class="user-name" id="user-name"></span>
                <button class="btn-icon" onclick="showSettingsModal()" title="Settings">⚙️</button>
                <span class="user-logout" onclick="logout()">Logout</span>
            </div>
        </div>
    </header>

    <!-- Version Update Banner -->
    <div class="version-banner" id="version-banner">
        <div class="version-banner-text">
            <span class="update-icon">🔄</span>
            Neue Version verfügbar!
        </div>
        <div>
            <button class="btn-refresh" onclick="reloadPage()">↻ Aktualisieren</button>
            <button class="btn-dismiss" onclick="dismissVersionBanner()">✕</button>
        </div>
    </div>

    <!-- Unsaved Changes Banner -->
    <div class="unsaved-banner" id="unsaved-banner">
        <span class="unsaved-text">⚠️ You have unsaved changes</span>
        <div>
            <button class="btn btn-secondary btn-small" onclick="discardChanges()">Discard</button>
            <button class="btn btn-primary btn-small" onclick="showCommitModal()">Save & Commit</button>
        </div>
    </div>

    <!-- TASKS VIEW -->
    <div id="view-tasks" class="view active">

    <div class="stats-bar">
        <div class="stat">
            <span class="stat-value" id="stat-week">0</span>
            <span class="stat-label">This week</span>
        </div>
        <div class="stat">
            <span class="stat-value" id="stat-progress">0</span>
            <span class="stat-label">In progress</span>
        </div>
        <div class="stat">
            <span class="stat-value" id="stat-total">0</span>
            <span class="stat-label">Total</span>
        </div>
        <div class="stat">
            <span class="stat-value stat-highlight" id="stat-completion">0%</span>
            <span class="stat-label">Completion</span>
        </div>
    </div>

    <div class="filters" id="filters">
        <button class="filter-btn active" data-filter="all">All projects</button>
    </div>

    <main class="main">
        <div class="kanban">
            <div class="column column-recurring">
                <div class="column-header">
                    <div class="column-dot recurring"></div>
                    <span class="column-title">Recurring</span>
                    <span class="column-count" id="count-recurring">0</span>
                </div>
                <div class="column-tasks" id="tasks-recurring" ondragover="handleCronDragOver(event)" ondragleave="handleCronDragLeave(event)" ondrop="handleCronDrop(event)"></div>
            </div>

            <div class="column column-scheduled">
                <div class="column-header">
                    <div class="column-dot scheduled"></div>
                    <span class="column-title">📅 Scheduled</span>
                    <span class="column-count" id="count-scheduled">0</span>
                    <span class="column-add" onclick="openScheduledTaskModal()" title="Schedule a task">+</span>
                </div>
                <div class="column-tasks" id="tasks-scheduled" ondragover="handleDragOver(event)" ondragleave="handleDragLeave(event)" ondrop="handleDrop(event, 'scheduled')"></div>
            </div>

            <div class="column column-templates">
                <div class="column-header">
                    <div class="column-dot templates"></div>
                    <span class="column-title">📑 Templates</span>
                    <span class="column-count" id="count-templates">0</span>
                    <span class="column-add" onclick="openNewTemplate()" title="Add new template">+</span>
                </div>
                <div class="column-tasks" id="tasks-templates"></div>
            </div>

            <div class="column">
                <div class="column-header">
                    <div class="column-dot permanent"></div>
                    <span class="column-title">Permanent</span>
                    <span class="column-count" id="count-permanent">0</span>
                    <span class="column-add" onclick="openNewTask('permanent')" title="Add new task">+</span>
                </div>
                <div class="column-tasks" id="tasks-permanent" ondragover="handleDragOver(event)" ondragleave="handleDragLeave(event)" ondrop="handleDrop(event, 'permanent')"></div>
            </div>

            <div class="column">
                <div class="column-header">
                    <div class="column-dot backlog"></div>
                    <span class="column-title">Backlog</span>
                    <span class="column-count" id="count-backlog">0</span>
                    <span class="column-add" onclick="openNewTask('backlog')" title="Add new task">+</span>
                </div>
                <div class="column-tasks" id="tasks-backlog" ondragover="handleDragOver(event)" ondragleave="handleDragLeave(event)" ondrop="handleDrop(event, 'backlog')"></div>
            </div>

            <div class="column">
                <div class="column-header">
                    <div class="column-dot in-progress"></div>
                    <span class="column-title">In Progress</span>
                    <span class="column-count" id="count-in_progress">0</span>
                    <span class="column-add" onclick="openNewTask('in_progress')" title="Add new task">+</span>
                </div>
                <div class="column-tasks" id="tasks-in_progress" ondragover="handleDragOver(event)" ondragleave="handleDragLeave(event)" ondrop="handleDrop(event, 'in_progress')"></div>
            </div>

            <div class="column">
                <div class="column-header">
                    <div class="column-dot review"></div>
                    <span class="column-title">Review</span>
                    <span class="column-count" id="count-review">0</span>
                    <span class="column-add" onclick="openNewTask('review')" title="Add new task">+</span>
                </div>
                <div class="column-tasks" id="tasks-review" ondragover="handleDragOver(event)" ondragleave="handleDragLeave(event)" ondrop="handleDrop(event, 'review')"></div>
            </div>

            <div class="column">
                <div class="column-header">
                    <div class="column-dot done"></div>
                    <span class="column-title">Done</span>
                    <span class="column-count" id="count-done">0</span>
                    <button class="archive-all-btn" onclick="showArchiveView()" title="View archived tasks" style="background: transparent;">📂 View</button>
                    <button class="archive-all-btn" onclick="archiveAllDone()" title="Archive all done tasks">📦 Archive All</button>
                </div>
                <div class="column-tasks" id="tasks-done" ondragover="handleDragOver(event)" ondragleave="handleDragLeave(event)" ondrop="handleDrop(event, 'done')"></div>
            </div>
        </div>

        <aside class="activity" id="activity-sidebar">
            <div class="activity-header">
                <span>ACTIVITY</span>
                <button class="activity-toggle" onclick="toggleActivity()" title="Hide Activity">
                    <span id="activity-toggle-icon">✕</span>
                </button>
            </div>
            <div class="activity-list" id="activity-list"></div>
        </aside>
        <button class="activity-reopen" id="activity-reopen" onclick="toggleActivity()" title="Show Activity">
            ACTIVITY
        </button>
    </main>

    </div><!-- END view-tasks -->

    <!-- DOCS VIEW -->
    <div id="view-docs" class="view" style="display: none;">
        <div class="docs-container" style="max-width: 900px; margin: 0 auto; padding: 2rem;">
            <h1 style="margin-bottom: 1.5rem;">📚 Mission Control Documentation</h1>

            <div class="docs-section" style="margin-bottom: 2rem; background: var(--bg-secondary); padding: 1.5rem; border-radius: 12px; border-left: 4px solid var(--accent);">
                <h2 style="color: var(--accent); margin-bottom: 0.5rem;">📌 Demo Mode</h2>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    You're currently viewing <strong>sample data</strong>. To manage your own tasks, click <strong>"Connect GitHub"</strong> in the top right corner to link your repository.
                </p>
            </div>

            <div class="docs-section" style="margin-bottom: 2rem;">
                <h2 style="color: var(--accent); margin-bottom: 1rem;">🚀 Getting Started</h2>

                <h3 style="margin: 1rem 0 0.5rem;">Installation</h3>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    Add Mission Control to your existing MoltBot workspace:
                </p>
                <ol style="color: var(--text-secondary); line-height: 1.8; margin-left: 1.5rem;">
                    <li><strong>Fork</strong> this repository to your GitHub account</li>
                    <li><strong>Copy dashboard files</strong> to your workspace: <code>index.html</code>, <code>data/</code>, <code>canvas/</code>, <code>scripts/</code>, <code>.github/</code></li>
                    <li>Enable <strong>GitHub Pages</strong> in your repo settings (Settings → Pages → Branch: main)</li>
                    <li>Visit <code>https://[username].github.io/mission-control/</code></li>
                </ol>

                <h3 style="margin: 1.5rem 0 0.5rem;">Connect to GitHub</h3>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    Click <strong>"Connect GitHub"</strong> in the top right corner. You'll need a GitHub Personal Access Token with <code>repo</code> permissions.
                </p>
                <ol style="color: var(--text-secondary); line-height: 1.8; margin-left: 1.5rem;">
                    <li>Go to <a href="https://github.com/settings/tokens" target="_blank" style="color: var(--accent);">GitHub Settings → Tokens</a></li>
                    <li>Click "Generate new token (classic)"</li>
                    <li>Select scope: <code>repo</code> (Full control of private repositories)</li>
                    <li>Copy the token and paste it in Mission Control</li>
                </ol>

                <h3 style="margin: 1.5rem 0 0.5rem;">Understanding the Board</h3>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    Mission Control uses a Kanban-style board with 5 columns:
                </p>
                <ul style="color: var(--text-secondary); line-height: 1.8; margin-left: 1.5rem;">
                    <li><strong>🔄 Permanent</strong> - Repeating tasks (daily, weekly checks)</li>
                    <li><strong>📋 Backlog</strong> - Tasks waiting to be started</li>
                    <li><strong>🚀 In Progress</strong> - Currently being worked on</li>
                    <li><strong>👀 Review</strong> - Done, awaiting approval</li>
                    <li><strong>✅ Done</strong> - Completed tasks</li>
                </ul>
            </div>

            <div class="docs-section" style="margin-bottom: 2rem;">
                <h2 style="color: var(--accent); margin-bottom: 1rem;">✨ Features</h2>

                <h3 style="margin: 1rem 0 0.5rem;">Auto-Save</h3>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    All changes are <strong>automatically saved</strong> to GitHub. No manual "Save" button needed!
                </p>
                <ul style="color: var(--text-secondary); line-height: 1.8; margin-left: 1.5rem;">
                    <li>Drag & drop tasks between columns → instant save</li>
                    <li>Edit task details → instant save</li>
                    <li>Add/remove subtasks → instant save</li>
                    <li>Add comments → instant save</li>
                </ul>

                <h3 style="margin: 1.5rem 0 0.5rem;">Drag & Drop</h3>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    Click and drag any task card to move it between columns. The status updates automatically.
                </p>

                <h3 style="margin: 1.5rem 0 0.5rem;">Subtasks</h3>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    Break down tasks into smaller steps. Click on a subtask to edit it inline.
                </p>

                <h3 style="margin: 1.5rem 0 0.5rem;">Comments</h3>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    Add comments to tasks for context or feedback. Comments on <strong>Review</strong> tasks trigger notifications to MoltBot.
                </p>

                <h3 style="margin: 1.5rem 0 0.5rem;">Projects & Tags</h3>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    Organize tasks by project. Use the ⚙️ Settings to add new projects. Filter tasks using the project buttons.
                </p>
            </div>

            <div class="docs-section" style="margin-bottom: 2rem;">
                <h2 style="color: var(--accent); margin-bottom: 1rem;">🤖 MoltBot Integration</h2>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    Mission Control is connected to MoltBot via webhooks. When you make changes:
                </p>
                <ul style="color: var(--text-secondary); line-height: 1.8; margin-left: 1.5rem;">
                    <li><strong>Move task to "In Progress"</strong> → MoltBot receives a work order and starts processing</li>
                    <li><strong>Add comment on Review task</strong> → MoltBot sees your feedback</li>
                    <li><strong>MoltBot completes work</strong> → Task moves to "Review" automatically</li>
                </ul>

                <div style="background: var(--bg-secondary); padding: 1rem; border-radius: 8px; margin-top: 1rem;">
                    <strong>💡 Pro Tip:</strong> Write clear task descriptions and subtasks. The more detail you provide, the better MoltBot can execute the task.
                </div>
            </div>

            <div class="docs-section" style="margin-bottom: 2rem;">
                <h2 style="color: var(--accent); margin-bottom: 1rem;">⌨️ Keyboard Shortcuts</h2>
                <table style="width: 100%; border-collapse: collapse;">
                    <tr style="border-bottom: 1px solid var(--border-color);">
                        <td style="padding: 0.5rem; color: var(--text-secondary);"><code>Cmd/Ctrl + Shift + R</code></td>
                        <td style="padding: 0.5rem;">Hard refresh (clear cache)</td>
                    </tr>
                    <tr style="border-bottom: 1px solid var(--border-color);">
                        <td style="padding: 0.5rem; color: var(--text-secondary);"><code>Escape</code></td>
                        <td style="padding: 0.5rem;">Close modals</td>
                    </tr>
                    <tr style="border-bottom: 1px solid var(--border-color);">
                        <td style="padding: 0.5rem; color: var(--text-secondary);"><code>Enter</code></td>
                        <td style="padding: 0.5rem;">Save inline edits</td>
                    </tr>
                </table>
            </div>

            <div class="docs-section">
                <h2 style="color: var(--accent); margin-bottom: 1rem;">❓ FAQ</h2>

                <details style="margin-bottom: 1rem;">
                    <summary style="cursor: pointer; font-weight: 500;">Why don't I see my changes?</summary>
                    <p style="color: var(--text-secondary); padding: 0.5rem 0 0 1rem;">
                        GitHub Pages can cache content. Try a hard refresh (Cmd+Shift+R) or open in an incognito window.
                    </p>
                </details>

                <details style="margin-bottom: 1rem;">
                    <summary style="cursor: pointer; font-weight: 500;">How do I create a new project?</summary>
                    <p style="color: var(--text-secondary); padding: 0.5rem 0 0 1rem;">
                        Click the ⚙️ Settings button (when logged in) → Add a new project with ID, name, icon, and color.
                    </p>
                </details>

                <details style="margin-bottom: 1rem;">
                    <summary style="cursor: pointer; font-weight: 500;">Can multiple people use this?</summary>
                    <p style="color: var(--text-secondary); padding: 0.5rem 0 0 1rem;">
                        Yes! Anyone with repo access can connect their GitHub token. Changes from all users sync automatically.
                    </p>
                </details>
            </div>
        </div>
    </div><!-- END view-docs -->

    <!-- PEOPLE VIEW -->
    <div id="view-people" class="view" style="display: none;">
        <div class="people-container">
            <div class="people-header">
                <h1>👥 Team</h1>
                <div class="people-stats" id="people-stats">
                    <!-- Stats filled by JS -->
                </div>
            </div>
            <div id="collaborators-container">
                <div class="people-loading">
                    <div class="spinner"></div>
                    <p>Loading collaborators...</p>
                </div>
            </div>
        </div>
    </div><!-- END view-people -->

    <!-- Auth Modal -->
    <div class="modal-overlay" id="auth-modal" onclick="if(event.target===this)hideAuthModal()">
        <div class="modal">
            <div class="modal-header">
                <h2 class="modal-title">🔐 Connect to GitHub</h2>
                <button class="modal-close" onclick="hideAuthModal()">&times;</button>
            </div>
            <div class="modal-body">
                <p style="color: var(--text-secondary); margin-bottom: 1.5rem;">
                    Connect your GitHub account to create, edit, and save tasks directly to the repository.
                </p>

                <div class="steps">
                    <div class="step">
                        <span class="step-number">1</span>
                        <div class="step-content">
                            <div class="step-title">Create a Personal Access Token</div>
                            <div class="step-description">
                                <a href="https://github.com/settings/tokens/new?scopes=repo&description=Mission%20Control%20Dashboard" target="_blank">
                                    Click here to create a token →
                                </a>
                            </div>
                        </div>
                    </div>
                    <div class="step">
                        <span class="step-number">2</span>
                        <div class="step-content">
                            <div class="step-title">Select "repo" scope</div>
                            <div class="step-description">This allows read/write access to repositories</div>
                        </div>
                    </div>
                    <div class="step">
                        <span class="step-number">3</span>
                        <div class="step-content">
                            <div class="step-title">Paste your token below</div>
                            <div class="step-description">The token starts with "ghp_"</div>
                        </div>
                    </div>
                </div>

                <div class="form-group">
                    <label class="form-label">GitHub Personal Access Token</label>
                    <input type="password" class="form-input" id="token-input" placeholder="ghp_xxxxxxxxxxxxxxxxxxxx" autocomplete="off">
                    <div class="form-hint">
                        🔒 Your token is stored locally and never sent anywhere except GitHub.
                    </div>
                    <div class="validation-loading" id="validation-loading">
                        <div class="spinner"></div>
                        <span>Validating token...</span>
                    </div>
                    <div class="validation-success" id="validation-success">
                        <span>✓</span>
                        <span>Connected as <strong id="validated-user"></strong></span>
                    </div>
                    <div class="validation-error" id="validation-error">
                        <span>✗</span>
                        <span id="error-message">Invalid token</span>
                    </div>
                </div>
            </div>
            <div class="modal-footer">
                <button class="btn btn-secondary" onclick="hideAuthModal()">Cancel</button>
                <button class="btn btn-primary" id="btn-save-token" onclick="validateAndSaveToken()" disabled>Connect</button>
            </div>
        </div>
    </div>

    <!-- Settings Modal -->
    <div class="modal-overlay" id="settings-modal" onclick="if(event.target===this)hideSettingsModal()">
        <div class="modal" style="max-width: 500px;">
            <div class="modal-header">
                <h2 class="modal-title">⚙️ Settings</h2>
                <button class="modal-close" onclick="hideSettingsModal()">&times;</button>
            </div>
            <div class="modal-body">
                <h3 style="margin-bottom: 12px; font-size: 1rem;">🌐 OpenClaw Gateway</h3>
                <div style="margin-bottom: 16px; padding-bottom: 16px; border-bottom: 1px solid var(--border-color);">
                    <p style="font-size: 0.85rem; color: var(--text-secondary); margin-bottom: 8px;">Connect to your OpenClaw Gateway for live cron management.</p>
                    <div style="display: flex; gap: 8px;">
                        <input type="text" class="form-input" id="gateway-url-input" placeholder="http://localhost:18789" style="flex: 1;">
                        <button class="btn btn-primary" onclick="saveGatewayUrl()">Connect</button>
                    </div>
                    <div id="gateway-status" style="font-size: 0.8rem; margin-top: 6px; color: var(--text-secondary);"></div>
                    <div style="margin-top: 10px;">
                        <p style="font-size: 0.85rem; color: var(--text-secondary); margin-bottom: 8px;">Gateway Token (from gateway.auth.token in config)</p>
                        <div style="display: flex; gap: 8px;">
                            <input type="password" class="form-input" id="gateway-token-input" placeholder="Gateway Auth Token" style="flex: 1;">
                            <button class="btn btn-secondary" onclick="toggleGatewayTokenVisibility()" title="Show/Hide">👁️</button>
                            <button class="btn btn-primary" onclick="saveGatewayToken()">Save</button>
                        </div>
                        <div id="gateway-token-status" style="font-size: 0.8rem; margin-top: 6px; color: var(--text-secondary);"></div>
                    </div>
                </div>

                <h3 style="margin-bottom: 12px; font-size: 1rem;">Projects</h3>
                <div id="projects-list" class="projects-list"></div>

                <div class="add-project-form" style="margin-top: 16px; padding-top: 16px; border-top: 1px solid var(--border-color);">
                    <h4 style="margin-bottom: 8px; font-size: 0.9rem;" id="project-form-title">Add New Project</h4>
                    <div style="display: grid; gap: 8px;">
                        <input type="text" class="form-input" id="new-project-id" placeholder="ID (z.B. marketing)">
                        <input type="text" class="form-input" id="new-project-name" placeholder="Name (z.B. Marketing)">
                        <div style="margin-bottom: 8px;">
                            <label style="font-size: 0.8rem; color: var(--text-secondary);">Icon</label>
                            <div class="emoji-picker" style="display: flex; flex-wrap: wrap; gap: 4px; margin-top: 4px;">
                                <button type="button" class="emoji-btn" onclick="selectEmoji('📁')">📁</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('📊')">📊</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('💼')">💼</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('🚀')">🚀</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('💡')">💡</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('🎯')">🎯</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('📣')">📣</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('🛠️')">🛠️</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('📱')">📱</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('🌐')">🌐</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('💰')">💰</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('📝')">📝</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('🏠')">🏠</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('❤️')">❤️</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('⭐')">⭐</button>
                                <input type="text" class="form-input" id="new-project-icon" placeholder="or custom..." style="width: 100px; font-size: 1.1rem;">
                            </div>
                        </div>
                        <div style="display: flex; gap: 8px; align-items: center;">
                            <label style="font-size: 0.8rem; color: var(--text-secondary);">Farbe:</label>
                            <input type="color" id="new-project-color" value="#6366f1" style="width: 50px; height: 32px; border: none; cursor: pointer; border-radius: 4px;">
                            <button class="btn btn-secondary" id="btn-cancel-project" onclick="cancelEditProject()" style="display: none;">Cancel</button>
                            <button class="btn btn-primary" id="btn-save-project" onclick="saveProject()" style="flex: 1;">+ Add Project</button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Commit Modal -->
    <div class="modal-overlay" id="commit-modal" onclick="if(event.target===this)hideCommitModal()">
        <div class="modal">
            <div class="modal-header">
                <h2 class="modal-title">💾 Save Changes to GitHub</h2>
                <button class="modal-close" onclick="hideCommitModal()">&times;</button>
            </div>
            <div class="modal-body">
                <div class="form-group">
                    <label class="form-label">Commit Message</label>
                    <input type="text" class="form-input" id="commit-message" placeholder="Update tasks" autocomplete="off">
                    <div class="form-hint">
                        Describe what you changed (optional - will use default if empty)
                    </div>
                </div>
                <div id="changes-summary" style="margin-top: 1rem; padding: 1rem; background: var(--bg-card); border-radius: 6px; font-size: 0.875rem;">
                    <!-- Changes will be listed here -->
                </div>
            </div>
            <div class="modal-footer">
                <button class="btn btn-secondary" onclick="hideCommitModal()">Cancel</button>
                <button class="btn btn-primary" id="btn-commit" onclick="commitChanges()">
                    <span id="commit-btn-text">Commit & Push</span>
                    <div class="spinner" id="commit-spinner" style="display: none;"></div>
                </button>
            </div>
        </div>
    </div>

    <!-- Task Edit Modal -->
    <div class="modal-overlay" id="task-modal" onclick="if(event.target===this)hideTaskModal()">
        <div class="modal" style="max-width: 600px;">
            <div class="modal-header">
                <h2 class="modal-title" id="task-modal-title">Edit Task</h2>
                <button class="modal-close" onclick="hideTaskModal()">&times;</button>
            </div>
            <div class="modal-body">
                <div class="form-group">
                    <label class="form-label">Title</label>
                    <input type="text" class="form-input" id="task-title" placeholder="Task title">
                </div>
                <div class="form-group">
                    <label class="form-label">Description</label>
                    <textarea class="form-input" id="task-description" rows="3" placeholder="Task description" style="resize: vertical;"></textarea>
                </div>
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
                    <div class="form-group">
                        <label class="form-label">Status</label>
                        <select class="form-input" id="task-status">
                            <option value="permanent">Permanent</option>
                            <option value="scheduled">Scheduled</option>
                            <option value="backlog">Backlog</option>
                            <option value="in_progress">In Progress</option>
                            <option value="review">Review</option>
                            <option value="done">Done</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <label class="form-label">Priority</label>
                        <select class="form-input" id="task-priority">
                            <option value="low">Low</option>
                            <option value="medium">Medium</option>
                            <option value="high">High</option>
                        </select>
                    </div>
                </div>
                <div class="form-group">
                    <label class="form-label">Project</label>
                    <select class="form-input" id="task-project">
                        <!-- Populated dynamically from STATE.data.projects -->
                    </select>
                </div>
                <div class="form-group">
                    <label class="form-label">Tags</label>
                    <div id="tags-chips" class="tags-chips-container" style="display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 8px;"></div>
                    <div style="display: flex; gap: 8px;">
                        <input type="text" class="form-input" id="new-tag-input" placeholder="Add tag..." style="flex: 1;" onkeydown="if(event.key==='Enter'){event.preventDefault();addTag();}">
                        <button class="btn btn-secondary btn-small" onclick="addTag()">+ Add</button>
                    </div>
                    <input type="hidden" id="task-tags">
                </div>

                <!-- Subtasks Section -->
                <div class="form-group" id="subtasks-section">
                    <label class="form-label">Subtasks</label>
                    <div class="subtasks-list" id="subtasks-list"></div>
                    <div class="subtask-add">
                        <input type="text" class="form-input" id="new-subtask-input" placeholder="Add new subtask...">
                        <button class="btn btn-secondary btn-small" onclick="addSubtask()">+ Add</button>
                    </div>
                </div>

                <!-- Comments Section -->
                <div class="form-group" id="comments-section">
                    <label class="form-label">Comments</label>
                    <div class="comments-list" id="comments-list"></div>
                    <div class="comment-add">
                        <textarea class="form-input" id="new-comment-input" rows="2" placeholder="Add a comment..."></textarea>
                        <button class="btn btn-secondary btn-small" onclick="addComment()">Post Comment</button>
                    </div>
                </div>
            </div>
            <div class="modal-footer">
                <button class="btn btn-danger" id="btn-delete-task" onclick="deleteTask()" style="margin-right: auto;">Delete</button>
                <button class="btn btn-secondary" id="btn-task-to-cron" onclick="openTaskToCronWizard(currentEditingTaskId)" title="Convert to recurring cron job">⏰ As Cron</button>
                <button class="btn btn-secondary" onclick="hideTaskModal()">Cancel</button>
                <button class="btn btn-primary" onclick="saveTask()">Save Task</button>
            </div>
        </div>
    </div>

    <!-- Toast Container -->
    <div class="toast-container" id="toast-container"></div>

    <script>
        // === CONFIG ===
        const CONFIG = {
            owner: 'rdsthomas',
            repo: 'mission-control',
            branch: 'main',
            tasksFile: 'data/tasks.json'
        };

        // === STATE ===
        let STATE = {
            user: null,
            token: null,
            data: null,  // Loaded from GitHub or fallback
            originalData: null,  // For detecting changes
            hasUnsavedChanges: false,
            isLoading: false,
            gatewayUrl: null  // Set via config or auto-detected
        };

        // === VERSION CHECK ===
        const VERSION_FILE = 'data/version.json';
        const VERSION_CHECK_INTERVAL = 5 * 60 * 1000; // 5 minutes
        let currentVersion = null;
        let versionCheckInterval = null;
        
        // Known Gateway URLs to auto-probe
        const KNOWN_GATEWAY_URLS = [
            'http://localhost:18789',
            'http://localhost:3033'
        ];

        // Gateway URL detection
        function getGatewayUrl() {
            // 1. Check URL query parameter (highest priority)
            const urlParams = new URLSearchParams(window.location.search);
            const queryGateway = urlParams.get('gateway');
            if (queryGateway) {
                localStorage.setItem('mc_gateway_url', queryGateway);
                STATE.gatewayUrl = queryGateway;
                if (window.history.replaceState) {
                    const cleanUrl = window.location.pathname + window.location.hash;
                    window.history.replaceState({}, document.title, cleanUrl);
                }
                return queryGateway;
            }

            // 2. Check if manually configured in state
            if (STATE.gatewayUrl) return STATE.gatewayUrl;
            
            // 3. Check localStorage
            const stored = localStorage.getItem('mc_gateway_url');
            if (stored) return stored;
            
            // 4. Auto-detect for local development
            const isLocal = location.hostname === 'localhost' || 
                           location.hostname === '127.0.0.1' ||
                           location.protocol === 'file:';
            if (isLocal) return 'http://localhost:18789';
            
            // 5. Return null - will trigger auto-probe
            return null;
        }
        
        function setGatewayUrl(url) {
            STATE.gatewayUrl = url;
            if (url) {
                localStorage.setItem('mc_gateway_url', url);
            } else {
                localStorage.removeItem('mc_gateway_url');
            }
        }

        // === GATEWAY ADAPTER (OpenClaw /tools/invoke) ===

        /**
         * Invoke an OpenClaw tool via /tools/invoke.
         * @param {string} tool - Tool name (e.g. 'cron')
         * @param {object} args - Tool arguments
         * @param {object} [opts] - { gatewayUrl, token, timeout }
         * @returns {Promise<object>} - result from data.result
         * @throws on network/HTTP/invoke errors
         */
        async function gatewayInvoke(tool, args, opts = {}) {
            const url = opts.gatewayUrl || getGatewayUrl();
            if (!url) throw new Error('No gateway URL configured');
            
            const token = opts.token !== undefined ? opts.token 
                : (localStorage.getItem(`gateway_token_${btoa(url)}`) || '');
            
            const headers = {
                'Content-Type': 'application/json',
                'ngrok-skip-browser-warning': 'true'
            };
            if (token) headers['Authorization'] = `Bearer ${token}`;
            
            const controller = new AbortController();
            const timeoutMs = opts.timeout || 30000;
            const timeoutId = setTimeout(() => controller.abort(), timeoutMs);
            
            let response;
            try {
                response = await fetch(`${url}/tools/invoke`, {
                    method: 'POST',
                    headers,
                    body: JSON.stringify({ tool, args }),
                    signal: controller.signal
                });
            } finally {
                clearTimeout(timeoutId);
            }
            
            if (!response.ok) {
                const text = await response.text().catch(() => '');
                const err = new Error(`Gateway error ${response.status}: ${text.substring(0, 200)}`);
                err.status = response.status;
                throw err;
            }
            
            const data = await response.json();
            if (!data.ok) throw new Error(data.error || 'Gateway invoke failed');
            return data.result;
        }

        /**
         * Probe whether a gateway URL is reachable.
         * Returns true if the gateway responds (even with 401).
         */
        async function probeGateway(url) {
            try {
                const token = localStorage.getItem(`gateway_token_${btoa(url)}`) || '';
                await gatewayInvoke('cron', { action: 'list' }, { gatewayUrl: url, token, timeout: 3000 });
                return true;
            } catch (e) {
                if (e.status === 401) return true;
                return false;
            }
        }

        // Extract structured data from tools/invoke response
        function extractInvokeData(result) {
            if (result.details) return result.details;
            if (result.content && result.content[0] && result.content[0].text) {
                try { return JSON.parse(result.content[0].text); } catch(e) {}
            }
            return result;
        }

        // Auto-probe known Gateway URLs
        async function autoProbeGateway() {
            if (STATE.gatewayUrl || localStorage.getItem('mc_gateway_url')) {
                return getGatewayUrl();
            }
            
            for (const url of KNOWN_GATEWAY_URLS) {
                try {
                    const found = await probeGateway(url);
                    if (found) {
                        setGatewayUrl(url);
                        return url;
                    }
                } catch (e) { /* skip */ }
            }
            return null;
        }
// === EMBEDDED DATA (fallback when not logged in) ===
        const FALLBACK_DATA = {
            tasks: [
                // === PERMANENT (recurring tasks) ===
                {
                    id: "task_p01",
                    title: "Weekly backup check",
                    description: "Verify all automated backups completed successfully",
                    status: "permanent",
                    project: "devops",
                    tags: ["devops", "maintenance"],
                    subtasks: [
                        { id: "sub_001", title: "Check database backups", done: false },
                        { id: "sub_002", title: "Verify file storage sync", done: false },
                        { id: "sub_003", title: "Test restore procedure", done: false }
                    ],
                    priority: "high",
                    createdAt: "2026-01-15T09:00:00Z"
                },
                {
                    id: "task_p02",
                    title: "Review analytics dashboard",
                    description: "Check KPIs and identify trends or anomalies",
                    status: "permanent",
                    project: "growth",
                    tags: ["growth", "analytics"],
                    subtasks: [],
                    priority: "medium",
                    createdAt: "2026-01-15T09:00:00Z"
                },
                // === BACKLOG ===
                {
                    id: "task_001",
                    title: "Redesign landing page",
                    description: "Modern refresh with improved conversion focus and mobile-first approach",
                    status: "backlog",
                    project: "design",
                    tags: ["design", "growth"],
                    subtasks: [
                        { id: "sub_001", title: "Competitor analysis", done: false },
                        { id: "sub_002", title: "Wireframe concepts", done: false },
                        { id: "sub_003", title: "Design mockups", done: false },
                        { id: "sub_004", title: "Get stakeholder feedback", done: false }
                    ],
                    priority: "high",
                    createdAt: "2026-01-20T10:00:00Z"
                },
                {
                    id: "task_002",
                    title: "Plan weekend hiking trip",
                    description: "Research trails, check weather, prepare gear for Saturday adventure",
                    status: "backlog",
                    project: "personal",
                    tags: ["personal", "wellness"],
                    subtasks: [
                        { id: "sub_001", title: "Choose trail (moderate difficulty)", done: false },
                        { id: "sub_002", title: "Check weather forecast", done: false },
                        { id: "sub_003", title: "Pack essentials", done: false }
                    ],
                    priority: "low",
                    createdAt: "2026-01-25T18:00:00Z"
                },
                {
                    id: "task_003",
                    title: "Set up CI/CD pipeline",
                    description: "Automate testing and deployment for the main project repository",
                    status: "backlog",
                    project: "devops",
                    tags: ["devops", "automation"],
                    subtasks: [
                        { id: "sub_001", title: "Configure GitHub Actions", done: false },
                        { id: "sub_002", title: "Add test coverage reports", done: false },
                        { id: "sub_003", title: "Set up staging environment", done: false },
                        { id: "sub_004", title: "Document deployment process", done: false }
                    ],
                    priority: "high",
                    createdAt: "2026-01-22T14:00:00Z"
                },
                {
                    id: "task_004",
                    title: "Research email automation tools",
                    description: "Compare options for newsletter and drip campaigns",
                    status: "backlog",
                    project: "growth",
                    tags: ["growth", "research"],
                    subtasks: [],
                    priority: "medium",
                    createdAt: "2026-01-24T11:00:00Z"
                },
                // === IN PROGRESS ===
                {
                    id: "task_005",
                    title: "Implement dark mode",
                    description: "Add theme toggle with system preference detection and persistence",
                    status: "in_progress",
                    project: "devops",
                    tags: ["devops", "design"],
                    subtasks: [
                        { id: "sub_001", title: "Define color variables", done: true },
                        { id: "sub_002", title: "Create theme toggle component", done: true },
                        { id: "sub_003", title: "Persist preference in localStorage", done: false },
                        { id: "sub_004", title: "Test across browsers", done: false }
                    ],
                    priority: "medium",
                    createdAt: "2026-01-23T09:00:00Z"
                },
                {
                    id: "task_006",
                    title: "Write Q1 blog post",
                    description: "Industry trends article for company blog, target 1500 words",
                    status: "in_progress",
                    project: "growth",
                    tags: ["growth", "content"],
                    subtasks: [
                        { id: "sub_001", title: "Outline key points", done: true },
                        { id: "sub_002", title: "Write first draft", done: true },
                        { id: "sub_003", title: "Add visuals and examples", done: false },
                        { id: "sub_004", title: "SEO optimization", done: false }
                    ],
                    priority: "medium",
                    createdAt: "2026-01-21T10:00:00Z"
                },
                {
                    id: "task_007",
                    title: "Organize home office",
                    description: "Declutter desk, improve cable management, add plants",
                    status: "in_progress",
                    project: "personal",
                    tags: ["personal", "wellness"],
                    subtasks: [
                        { id: "sub_001", title: "Sort through papers", done: true },
                        { id: "sub_002", title: "Order cable organizers", done: true },
                        { id: "sub_003", title: "Buy desk plant", done: false }
                    ],
                    priority: "low",
                    createdAt: "2026-01-26T15:00:00Z"
                },
                // === REVIEW ===
                {
                    id: "task_008",
                    title: "API documentation update",
                    description: "Complete overhaul of REST API docs with examples and error codes",
                    status: "review",
                    project: "devops",
                    tags: ["devops", "documentation"],
                    subtasks: [
                        { id: "sub_001", title: "Document all endpoints", done: true },
                        { id: "sub_002", title: "Add request/response examples", done: true },
                        { id: "sub_003", title: "Include authentication guide", done: true },
                        { id: "sub_004", title: "Peer review", done: false }
                    ],
                    priority: "high",
                    createdAt: "2026-01-18T09:00:00Z"
                },
                {
                    id: "task_009",
                    title: "New logo concepts",
                    description: "Three variations for brand refresh, awaiting team vote",
                    status: "review",
                    project: "design",
                    tags: ["design", "branding"],
                    subtasks: [
                        { id: "sub_001", title: "Minimalist version", done: true },
                        { id: "sub_002", title: "Bold/modern version", done: true },
                        { id: "sub_003", title: "Classic refined version", done: true }
                    ],
                    priority: "medium",
                    createdAt: "2026-01-19T11:00:00Z"
                },
                // === DONE ===
                {
                    id: "task_010",
                    title: "Fix login redirect bug",
                    description: "Users were redirected to wrong page after OAuth login",
                    status: "done",
                    project: "devops",
                    tags: ["devops", "bugfix"],
                    subtasks: [
                        { id: "sub_001", title: "Reproduce issue", done: true },
                        { id: "sub_002", title: "Identify root cause", done: true },
                        { id: "sub_003", title: "Implement fix", done: true },
                        { id: "sub_004", title: "Write regression test", done: true }
                    ],
                    priority: "high",
                    createdAt: "2026-01-17T08:00:00Z"
                },
                {
                    id: "task_011",
                    title: "Quarterly tax prep",
                    description: "Gather documents and submit to accountant",
                    status: "done",
                    project: "personal",
                    tags: ["personal", "finance"],
                    subtasks: [
                        { id: "sub_001", title: "Export bank statements", done: true },
                        { id: "sub_002", title: "Organize receipts", done: true },
                        { id: "sub_003", title: "Send to accountant", done: true }
                    ],
                    priority: "high",
                    createdAt: "2026-01-10T09:00:00Z"
                },
                {
                    id: "task_012",
                    title: "Social media content calendar",
                    description: "Plan posts for February across all platforms",
                    status: "done",
                    project: "growth",
                    tags: ["growth", "content"],
                    subtasks: [
                        { id: "sub_001", title: "Identify key dates/events", done: true },
                        { id: "sub_002", title: "Draft post ideas", done: true },
                        { id: "sub_003", title: "Schedule in buffer", done: true }
                    ],
                    priority: "medium",
                    createdAt: "2026-01-12T14:00:00Z"
                }
            ],
            projects: [
                { id: "devops", name: "DevOps", color: "#3b82f6", icon: "💻" },
                { id: "growth", name: "Growth", color: "#10b981", icon: "📈" },
                { id: "design", name: "Design", color: "#f59e0b", icon: "🎨" },
                { id: "personal", name: "Personal", color: "#8b5cf6", icon: "🏠" },
                { id: "wellness", name: "Wellness", color: "#ec4899", icon: "🧘" }
            ],
            activities: [
                { type: "completed", actor: "You", task: "Social media content calendar", time: "2 hours ago" },
                { type: "moved", actor: "AI Assistant", task: "API documentation update", from: "in_progress", to: "review", time: "4 hours ago" },
                { type: "created", actor: "You", task: "Plan weekend hiking trip", time: "yesterday" },
                { type: "completed", actor: "You", task: "Fix login redirect bug", time: "2 days ago" },
                { type: "moved", actor: "AI Assistant", task: "Implement dark mode", from: "backlog", to: "in_progress", time: "3 days ago" }
            ],
            lastUpdated: new Date().toISOString()
        };
        async function loadTasksFromGitHub() {
            if (!STATE.token) {
                console.log('No token, using fallback data');
                STATE.data = JSON.parse(JSON.stringify(FALLBACK_DATA));
                return;
            }

            STATE.isLoading = true;
            showToast('success', '📥 Loading tasks from GitHub...');

            try {
                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/${CONFIG.tasksFile}`,
                    {
                        headers: {
                            'Authorization': `token ${STATE.token}`,
                            'Accept': 'application/vnd.github.v3+json'
                        }
                    }
                );

                if (!response.ok) {
                    throw new Error('Could not load tasks file');
                }

                const fileData = await response.json();
                // UTF-8 safe base64 decode
                const bytes = Uint8Array.from(atob(fileData.content), c => c.charCodeAt(0));
                const content = new TextDecoder().decode(bytes);
                const data = JSON.parse(content);

                STATE.data = data;
                STATE.originalData = JSON.parse(JSON.stringify(data));
                STATE.fileSha = fileData.sha;  // Needed for updates

                console.log('Loaded tasks from GitHub:', data.tasks.length, 'tasks');
                showToast('success', `✓ Loaded ${data.tasks.length} tasks from GitHub`);

            } catch (error) {
                console.error('Error loading from GitHub:', error);
                showToast('error', 'Could not load from GitHub, using cached data');
                STATE.data = JSON.parse(JSON.stringify(FALLBACK_DATA));
            }

            STATE.isLoading = false;
            renderAll();
        }

        async function saveTasksToGitHub(commitMessage) {
            if (!STATE.token || !STATE.data) {
                showToast('error', 'Not logged in');
                return false;
            }

            try {
                const content = btoa(unescape(encodeURIComponent(JSON.stringify(STATE.data, null, 2))));

                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/${CONFIG.tasksFile}`,
                    {
                        method: 'PUT',
                        headers: {
                            'Authorization': `token ${STATE.token}`,
                            'Accept': 'application/vnd.github.v3+json',
                            'Content-Type': 'application/json'
                        },
                        body: JSON.stringify({
                            message: commitMessage || 'Update tasks via Mission Control',
                            content: content,
                            sha: STATE.fileSha,
                            branch: CONFIG.branch
                        })
                    }
                );

                if (!response.ok) {
                    const error = await response.json();
                    throw new Error(error.message || 'Failed to save');
                }

                const result = await response.json();
                STATE.fileSha = result.content.sha;
                STATE.originalData = JSON.parse(JSON.stringify(STATE.data));
                STATE.hasUnsavedChanges = false;
                document.getElementById('unsaved-banner').classList.remove('visible');

                showToast('success', '✓ Saved to GitHub!');
                return true;

            } catch (error) {
                console.error('Error saving to GitHub:', error);
                showToast('error', `Failed to save: ${error.message}`);
                return false;
            }
        }

        function renderAll() {
            renderFilters();
            renderTasks();
            renderCrons();
            renderTemplates();
            renderScheduledTasks();
            renderActivity();
            updateStats();
            updateProjectDropdown();
        }

        // === CRON RENDERING ===
        async function loadCronsFromGitHub() {
            try {
                const token = STATE.token || localStorage.getItem('gh_token');
                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/data/crons.json`,
                    { headers: { 'Authorization': `token ${token}` } }
                );
                
                if (response.ok) {
                    const data = await response.json();
                    const content = JSON.parse(decodeURIComponent(escape(atob(data.content))));
                    STATE.crons = content.crons || [];
                    STATE.cronsSha = data.sha; // Save SHA for later updates
                    renderCrons();
                }
            } catch (e) {
                console.log('No crons.json found or error loading:', e);
                STATE.crons = [];
            }
        }

        // Load crons from Gateway via /tools/invoke
        async function loadCronsFromGateway() {
            const gatewayUrl = getGatewayUrl();
            if (!gatewayUrl) return false;
            
            try {
                const result = await gatewayInvoke('cron', { action: 'list', includeDisabled: true });
                const data = extractInvokeData(result);
                const jobs = data.jobs || [];
                
                // Map gateway format → dashboard format
                STATE.crons = jobs.map(function(job) { return {
                    id: job.id,
                    name: job.name || '(unnamed)',
                    prompt: job.payload && job.payload.text ? job.payload.text : '',
                    schedule: job.schedule && job.schedule.expr ? job.schedule.expr : (job.schedule && job.schedule.everyMs ? job.schedule.everyMs : ''),
                    scheduleKind: job.schedule && job.schedule.kind ? job.schedule.kind : 'cron',
                    scheduleHuman: cronToHuman(job.schedule && job.schedule.expr ? job.schedule.expr : ''),
                    timezone: job.schedule && job.schedule.tz ? job.schedule.tz : 'UTC',
                    enabled: job.enabled !== false,
                    sessionTarget: job.sessionTarget || 'main',
                    payload: job.payload,
                    tags: job.tags || [],
                    project: job.project || '',
                    lastRunAt: job.state && job.state.lastRunAtMs ? new Date(job.state.lastRunAtMs).toISOString() : null,
                    nextRunAt: job.state && job.state.nextRunAtMs ? new Date(job.state.nextRunAtMs).toISOString() : null,
                    lastStatus: job.state && job.state.lastStatus ? job.state.lastStatus : null,
                    lastDurationMs: job.state && job.state.lastDurationMs ? job.state.lastDurationMs : 0,
                    consecutiveErrors: job.state && job.state.consecutiveErrors ? job.state.consecutiveErrors : 0,
                    _source: 'gateway'
                }; });
                
                renderCrons();
                return true;
            } catch (e) {
                return false;
            }
        }
        
        // Save crons to GitHub (for fallback when Gateway unavailable)
        async function saveCronsToGitHub(commitMessage) {
            if (!STATE.token) {
                showToast('error', 'Not logged in - cannot save crons');
                return false;
            }
            
            try {
                const content = btoa(unescape(encodeURIComponent(JSON.stringify({ crons: STATE.crons }, null, 2))));
                
                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/data/crons.json`,
                    {
                        method: 'PUT',
                        headers: {
                            'Authorization': `token ${STATE.token}`,
                            'Accept': 'application/vnd.github.v3+json',
                            'Content-Type': 'application/json'
                        },
                        body: JSON.stringify({
                            message: commitMessage || 'Update crons via Mission Control',
                            content: content,
                            sha: STATE.cronsSha,
                            branch: CONFIG.branch
                        })
                    }
                );
                
                if (!response.ok) {
                    const error = await response.json();
                    throw new Error(error.message || 'Failed to save crons');
                }
                
                const result = await response.json();
                STATE.cronsSha = result.content.sha;
                return true;
                
            } catch (error) {
                console.error('Error saving crons to GitHub:', error);
                showToast('error', `Failed to save crons: ${error.message}`);
                return false;
            }
        }

        function renderCrons() {
            const container = document.getElementById('tasks-recurring');
            const countEl = document.getElementById('count-recurring');
            const crons = STATE.crons || [];
            
            countEl.textContent = crons.filter(c => c.enabled).length;
            
            if (crons.length === 0) {
                container.innerHTML = '<div class="empty-state">No recurring jobs</div>';
                return;
            }
            
            container.innerHTML = crons.map(cron => {
                const statusClass = cron.pending ? 'pending' :
                                   !cron.enabled ? 'disabled' : 
                                   cron.lastStatus === 'error' ? 'error' : 
                                   isRunning(cron) ? 'running' : 'ok';
                const statusText = cron.pending ? 'Pending sync' :
                                  !cron.enabled ? 'Disabled' :
                                  isRunning(cron) ? 'Running...' :
                                  cron.lastStatus === 'error' ? 'Error' : 'Active';
                const nextRun = cron.pending ? '⏳' : (cron.nextRunAt ? formatRelativeTime(new Date(cron.nextRunAt)) : 'N/A');
                
                return `
                    <div class="cron-card" 
                         data-cron-id="${cron.id}"
                         draggable="true"
                         ondragstart="handleCronDragStart(event, '${cron.id}')"
                         ondragend="handleCronDragEnd(event)"
                         onclick="openCronDetail('${cron.id}')">
                        <div class="cron-name">${cron.name}</div>
                        <div class="cron-schedule">${cron.scheduleHuman || cron.schedule}</div>
                        <div class="cron-status">
                            <span class="cron-status-dot ${statusClass}"></span>
                            <span>${statusText}</span>
                        </div>
                        <div class="cron-next">Next: ${nextRun}</div>
                    </div>
                `;
            }).join('');
        }

        function isRunning(cron) {
            if (!cron.nextRunAt) return false;
            const nextRun = new Date(cron.nextRunAt).getTime();
            const now = Date.now();
            // Smart running detection:
            // 1. nextRunAt is in the past (job should have started)
            // 2. Within expected duration window (avgDurationMs or fallback to 5 min)
            const expectedDuration = cron.avgDurationMs || 300000; // Default 5 minutes
            const maxRunTime = Math.max(expectedDuration, 60000); // At least 1 minute window
            return nextRun <= now && (now - nextRun) < maxRunTime;
        }

        function formatRelativeTime(date) {
            const now = new Date();
            const diff = date - now;
            const minutes = Math.floor(diff / 60000);
            const hours = Math.floor(diff / 3600000);
            const days = Math.floor(diff / 86400000);
            
            if (diff < 0) return 'overdue';
            if (minutes < 60) return `in ${minutes}m`;
            if (hours < 24) return `in ${hours}h`;
            return `in ${days}d`;
        }

        // === AUTH FUNCTIONS ===
        function showAuthModal() {
            document.getElementById('auth-modal').classList.add('visible');
            document.getElementById('token-input').focus();
        }

        function hideAuthModal() {
            document.getElementById('auth-modal').classList.remove('visible');
            document.getElementById('token-input').value = '';
            hideValidationStates();
        }

        function hideValidationStates() {
            document.getElementById('validation-loading').classList.remove('visible');
            document.getElementById('validation-success').classList.remove('visible');
            document.getElementById('validation-error').classList.remove('visible');
        }

        async function validateAndSaveToken() {
            const token = document.getElementById('token-input').value.trim();

            if (!token) {
                showValidationError('Please enter a token');
                return;
            }

            hideValidationStates();
            document.getElementById('validation-loading').classList.add('visible');
            document.getElementById('btn-save-token').disabled = true;

            try {
                // Validate token by fetching user info
                const response = await fetch('https://api.github.com/user', {
                    headers: {
                        'Authorization': `token ${token}`,
                        'Accept': 'application/vnd.github.v3+json'
                    }
                });

                if (!response.ok) {
                    throw new Error('Invalid token');
                }

                const user = await response.json();

                // Check repo access
                const repoResponse = await fetch(`https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}`, {
                    headers: {
                        'Authorization': `token ${token}`,
                        'Accept': 'application/vnd.github.v3+json'
                    }
                });

                if (!repoResponse.ok) {
                    throw new Error('No access to repository. Make sure you have "repo" scope.');
                }

                // Success!
                document.getElementById('validation-loading').classList.remove('visible');
                document.getElementById('validation-success').classList.add('visible');
                document.getElementById('validated-user').textContent = user.login;

                // Save to localStorage
                localStorage.setItem('github_token', token);
                localStorage.setItem('github_user', JSON.stringify({
                    login: user.login,
                    avatar_url: user.avatar_url,
                    name: user.name || user.login
                }));

                STATE.token = token;
                STATE.user = user;

                // Update UI and load data
                setTimeout(async () => {
                    hideAuthModal();
                    updateAuthUI();
                    await loadTasksFromGitHub();
                    if (!(await loadCronsFromGateway())) await loadCronsFromGitHub();
                }, 1000);

            } catch (error) {
                showValidationError(error.message);
            }
        }

        function showValidationError(message) {
            document.getElementById('validation-loading').classList.remove('visible');
            document.getElementById('validation-error').classList.add('visible');
            document.getElementById('error-message').textContent = message;
            document.getElementById('btn-save-token').disabled = false;
        }

        function logout() {
            localStorage.removeItem('github_token');
            localStorage.removeItem('github_user');
            STATE.token = null;
            STATE.user = null;
            STATE.data = JSON.parse(JSON.stringify(FALLBACK_DATA));
            STATE.hasUnsavedChanges = false;
            document.getElementById('unsaved-banner').classList.remove('visible');
            updateAuthUI();
            renderAll();
            showToast('success', 'Logged out');
        }

        function updateAuthUI() {
            const connectBtn = document.getElementById('btn-connect');
            const userProfile = document.getElementById('user-profile');

            if (STATE.user) {
                connectBtn.style.display = 'none';
                userProfile.style.display = 'flex';
                document.getElementById('user-avatar').src = STATE.user.avatar_url;
                document.getElementById('user-name').textContent = STATE.user.name || STATE.user.login;
            } else {
                connectBtn.style.display = 'inline-flex';
                userProfile.style.display = 'none';
            }
        }

        function checkSavedAuth() {
            const token = localStorage.getItem('github_token');
            const userJson = localStorage.getItem('github_user');

            if (token && userJson) {
                STATE.token = token;
                STATE.user = JSON.parse(userJson);
                updateAuthUI();
            }
        }

        // === TOKEN INPUT HANDLING ===
        document.getElementById('token-input').addEventListener('input', function() {
            const value = this.value.trim();
            document.getElementById('btn-save-token').disabled = !value;
            hideValidationStates();
        });

        document.getElementById('token-input').addEventListener('keypress', function(e) {
            if (e.key === 'Enter' && this.value.trim()) {
                validateAndSaveToken();
            }
        });

        // === TOAST NOTIFICATIONS ===
        function showToast(type, message) {
            const container = document.getElementById('toast-container');
            const toast = document.createElement('div');
            toast.className = `toast ${type}`;
            toast.innerHTML = `
                <span>${type === 'success' ? '✓' : '✗'}</span>
                <span>${message}</span>
            `;
            container.appendChild(toast);

            setTimeout(() => {
                toast.remove();
            }, 3000);
        }

        // === MARKDOWN RENDERER ===
        function renderMarkdown(text) {
            if (!text) return '';
            
            // Escape HTML first to prevent XSS
            let html = text
                .replace(/&/g, '&amp;')
                .replace(/</g, '&lt;')
                .replace(/>/g, '&gt;');
            
            // Bold: **text** or __text__
            html = html.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
            html = html.replace(/__(.+?)__/g, '<strong>$1</strong>');
            
            // Italic: *text* or _text_ (but not inside words)
            html = html.replace(/(?<!\w)\*(?!\*)(.+?)(?<!\*)\*(?!\w)/g, '<em>$1</em>');
            html = html.replace(/(?<!\w)_(?!_)(.+?)(?<!_)_(?!\w)/g, '<em>$1</em>');
            
            // Inline code: `code`
            html = html.replace(/`([^`]+)`/g, '<code style="background: var(--bg-secondary); padding: 2px 6px; border-radius: 3px; font-family: monospace; font-size: 0.9em;">$1</code>');
            
            // Links: [text](url)
            html = html.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank" style="color: var(--accent-blue);">$1</a>');
            
            // URLs without markdown (auto-link)
            html = html.replace(/(^|[^"=])(https?:\/\/[^\s<]+)/g, '$1<a href="$2" target="_blank" style="color: var(--accent-blue);">$2</a>');
            
            // Checkboxes: ✅ and ☑️ (already rendered, just style them)
            // Keep emojis as-is
            
            // Tables: | col | col |
            if (html.includes('|') && html.split('\n').some(line => line.trim().startsWith('|'))) {
                const lines = html.split('\n');
                let inTable = false;
                let tableHtml = '';
                const result = [];
                
                for (const line of lines) {
                    const trimmed = line.trim();
                    if (trimmed.startsWith('|') && trimmed.endsWith('|')) {
                        if (!inTable) {
                            inTable = true;
                            tableHtml = '<table style="border-collapse: collapse; margin: 8px 0; font-size: 0.85em; width: 100%;">';
                        }
                        // Skip separator rows (|---|---|)
                        if (trimmed.match(/^\|[\s\-:]+\|$/)) continue;
                        
                        const cells = trimmed.slice(1, -1).split('|').map(c => c.trim());
                        const isHeader = !tableHtml.includes('<tr>');
                        const cellTag = isHeader ? 'th' : 'td';
                        const cellStyle = isHeader 
                            ? 'style="border: 1px solid var(--border); padding: 6px 10px; background: var(--bg-secondary); text-align: left;"'
                            : 'style="border: 1px solid var(--border); padding: 6px 10px;"';
                        tableHtml += `<tr>${cells.map(c => `<${cellTag} ${cellStyle}>${c}</${cellTag}>`).join('')}</tr>`;
                    } else {
                        if (inTable) {
                            inTable = false;
                            tableHtml += '</table>';
                            result.push(tableHtml);
                            tableHtml = '';
                        }
                        result.push(line);
                    }
                }
                if (inTable) {
                    tableHtml += '</table>';
                    result.push(tableHtml);
                }
                html = result.join('\n');
            }
            
            // Line breaks
            html = html.replace(/\n/g, '<br>');
            
            return html;
        }

        // === RENDER FUNCTIONS ===
        function renderTasks(animate = false) {
            const columns = ['permanent', 'backlog', 'in_progress', 'review', 'done'];
            const data = STATE.data || FALLBACK_DATA;
            const priorityOrder = { high: 0, medium: 1, low: 2 };

            // FLIP Animation: Capture old positions
            const oldPositions = {};
            if (animate) {
                document.querySelectorAll('.task-card').forEach(card => {
                    const taskId = card.getAttribute('data-task-id');
                    if (taskId) {
                        oldPositions[taskId] = card.getBoundingClientRect();
                    }
                });
            }

            columns.forEach(status => {
                const container = document.getElementById(`tasks-${status}`);
                let tasks = data.tasks.filter(t => t.status === status && !t.isTemplate && t.status !== 'scheduled');

                // Filter out archived tasks (unless searching with archive enabled)
                if (!(showArchivedInSearch && searchQuery)) {
                    tasks = tasks.filter(t => !t.archived);
                }

                // Apply project filter
                if (currentFilter !== 'all') {
                    tasks = tasks.filter(t => t.project === currentFilter || (t.tags && t.tags.includes(currentFilter)));
                }

                // Sort: Done column by completedAt (newest first), others by priority + sortOrder
                if (status === 'done') {
                    // Done: newest completed tasks first
                    tasks.sort((a, b) => {
                        const dateA = a.completedAt ? new Date(a.completedAt).getTime() : 0;
                        const dateB = b.completedAt ? new Date(b.completedAt).getTime() : 0;
                        return dateB - dateA; // Descending (newest first)
                    });
                } else {
                    // Other columns: priority first, then sortOrder
                    tasks.sort((a, b) => {
                        const prioA = priorityOrder[a.priority] ?? 1;
                        const prioB = priorityOrder[b.priority] ?? 1;
                        if (prioA !== prioB) return prioA - prioB;
                        const orderA = a.sortOrder ?? 999999;
                        const orderB = b.sortOrder ?? 999999;
                        return orderA - orderB;
                    });
                }

                const count = document.getElementById(`count-${status}`);
                count.textContent = tasks.length;
                container.innerHTML = tasks.length === 0
                    ? '<div class="empty-state">No tasks</div>'
                    : tasks.map(renderTaskCard).join('');
            });

            // FLIP Animation: Animate from old to new positions
            if (animate && Object.keys(oldPositions).length > 0) {
                document.querySelectorAll('.task-card').forEach(card => {
                    const taskId = card.getAttribute('data-task-id');
                    if (taskId && oldPositions[taskId]) {
                        const oldPos = oldPositions[taskId];
                        const newPos = card.getBoundingClientRect();
                        const deltaY = oldPos.top - newPos.top;

                        if (Math.abs(deltaY) > 5) {
                            card.style.transform = `translateY(${deltaY}px)`;
                            card.style.transition = 'none';

                            requestAnimationFrame(() => {
                                card.style.transition = 'transform 0.4s cubic-bezier(0.2, 0, 0.2, 1)';
                                card.style.transform = 'translateY(0)';
                            });
                        }
                    }
                });
            }

            updateStats();
            
            // Re-apply search filter after rendering
            if (searchQuery) {
                applySearchFilter();
            }
        }

        function renderTaskCard(task) {
            const subtasksDone = task.subtasks.filter(s => s.done).length;
            const subtasksTotal = task.subtasks.length;
            const progress = subtasksTotal > 0 ? Math.round((subtasksDone / subtasksTotal) * 100) : 0;
            const commentsCount = (task.comments || []).length;
            const isArchived = task.archived === true;

            // Review actions
            const reviewActions = task.status === 'review' ? `
                <div class="task-actions" onclick="event.stopPropagation()">
                    <button class="task-action-btn done" onclick="quickMoveTask('${task.id}', 'done')" title="Mark as Done">✓ Done</button>
                    <button class="task-action-btn backlog" onclick="quickMoveTask('${task.id}', 'backlog')" title="Move to Backlog">↩ Backlog</button>
                </div>
            ` : '';

            // Archive/Unarchive actions for done tasks
            const archiveActions = task.status === 'done' && !isArchived ? `
                <div class="task-actions" onclick="event.stopPropagation()">
                    <button class="task-action-btn archive" onclick="archiveTask('${task.id}')" title="Archive this task">📦 Archive</button>
                </div>
            ` : '';

            // Unarchive button for archived tasks
            const unarchiveActions = isArchived ? `
                <div class="task-actions" onclick="event.stopPropagation()">
                    <button class="task-action-btn unarchive" onclick="unarchiveTask('${task.id}')" title="Restore from archive">📤 Unarchive</button>
                </div>
            ` : '';

            // Archived badge
            const archivedBadge = isArchived ? `
                <span class="archived-badge">📦 Archived</span>
            ` : '';

            // Comment indicator
            const commentIndicator = commentsCount > 0 ? `
                <div class="task-comment-indicator" title="${commentsCount} comment${commentsCount > 1 ? 's' : ''}">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path>
                    </svg>
                    <span>${commentsCount}</span>
                </div>
            ` : '';
            
            // Processing spinner (shown when agent is working on this task)
            const isProcessing = (task.processingStartedAt || task.processing) && task.status === 'in_progress';
            let processingIndicator = '';
            let processingCardClass = '';
            
            if (isProcessing) {
                const startTime = new Date(task.processingStartedAt || Date.now());
                const now = new Date();
                const minutesElapsed = Math.floor((now - startTime) / 60000);
                const isTimeout = minutesElapsed >= 30;
                
                // Format time display
                let timeDisplay = '';
                if (minutesElapsed < 1) {
                    timeDisplay = 'just started';
                } else if (minutesElapsed < 60) {
                    timeDisplay = `${minutesElapsed} min`;
                } else {
                    const hours = Math.floor(minutesElapsed / 60);
                    const mins = minutesElapsed % 60;
                    timeDisplay = `${hours}h ${mins}m`;
                }
                
                // Set card class for border effect
                processingCardClass = isTimeout ? 'processing-timeout' : 'processing-active';
                
                // Different text for cron execution tasks
                const spinnerText = task.isCronExecution ? 'Executing...' : 'Processing...';
                
                processingIndicator = `
                    <div class="task-processing${isTimeout ? ' timeout-warning' : ''}" title="${isTimeout ? '⚠️ Processing for over 30 minutes!' : 'Agent is working on this task...'}">
                        <div class="processing-spinner"></div>
                        <span>${spinnerText}</span>
                        <span class="processing-time">(${timeDisplay})</span>
                    </div>
                `;
            }

            return `
                <div class="task-card priority-${task.priority}${isArchived ? ' archived' : ''}${processingCardClass ? ' ' + processingCardClass : ''}" data-task-id="${task.id}"
                     draggable="${!isArchived}"
                     ondragstart="handleDragStart(event, '${task.id}')"
                     ondragend="handleDragEnd(event)"
                     onclick="openTaskDetail('${task.id}')">
                    <div class="task-title">
                        <span class="task-title-text">${task.title}</span>
                        ${archivedBadge}
                    </div>
                    ${processingIndicator}
                    <div class="task-description">${task.description}</div>
                    <div class="task-meta">
                        <div class="task-tags">
                            ${task.tags.map(tag => `<span class="task-tag ${tag}">${tag}</span>`).join('')}
                        </div>
                        ${commentIndicator}
                    </div>
                    ${subtasksTotal > 0 ? `
                        <div class="task-subtasks">
                            <div class="subtask-progress">
                                <span>${subtasksDone}/${subtasksTotal}</span>
                                <div class="progress-bar">
                                    <div class="progress-fill" style="width: ${progress}%"></div>
                                </div>
                                <span>${progress}%</span>
                            </div>
                        </div>
                    ` : ''}
                    ${reviewActions}
                    ${archiveActions}
                    ${unarchiveActions}
                </div>
            `;
        }

        function quickMoveTask(taskId, newStatus) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (task) {
                const oldStatus = task.status;
                task.status = newStatus;
                // Set completedAt when moving to done
                if (newStatus === 'done') {
                    task.completedAt = new Date().toISOString();
                } else if (oldStatus === 'done') {
                    delete task.completedAt; // Remove if moving out of done
                }
                STATE.data.lastUpdated = new Date().toISOString();
                renderTasks();

                // AUTO-SAVE
                autoSave(`Move "${task.title}" → ${newStatus}`);
            }
        }

        // === DRAG & DROP (Trello-style smooth) ===
        let draggedTaskId = null;
        let draggedElement = null;
        let dropTargetInfo = null;
        let lastDropTargetInfo = null;
        let dragOverThrottle = null;

        function handleDragStart(event, taskId) {
            draggedTaskId = taskId;
            draggedElement = event.target;

            // Small delay before adding dragging class for smoother pickup
            requestAnimationFrame(() => {
                event.target.classList.add('dragging');
            });

            event.dataTransfer.effectAllowed = 'move';
            event.dataTransfer.setData('text/plain', taskId);
        }

        function handleDragEnd(event) {
            event.target.classList.remove('dragging');

            // Clear all space indicators
            document.querySelectorAll('.task-card').forEach(card => {
                card.classList.remove('make-space-above', 'make-space-below');
            });
            document.querySelectorAll('.column-tasks').forEach(col => {
                col.classList.remove('drag-over');
            });
            document.querySelectorAll('.drop-indicator').forEach(el => {
                el.classList.remove('visible');
            });

            draggedTaskId = null;
            draggedElement = null;
            dropTargetInfo = null;
            lastDropTargetInfo = null;
        }

        function handleDragOver(event) {
            event.preventDefault();
            event.dataTransfer.dropEffect = 'move';

            // Throttle to reduce jank
            if (dragOverThrottle) return;
            dragOverThrottle = setTimeout(() => { dragOverThrottle = null; }, 50);

            const container = event.currentTarget;

            // Only add drag-over to the hovered container
            document.querySelectorAll('.column-tasks').forEach(col => {
                if (col !== container) col.classList.remove('drag-over');
            });
            container.classList.add('drag-over');

            // Find insert position based on mouse Y
            const cards = [...container.querySelectorAll('.task-card:not(.dragging)')];
            const mouseY = event.clientY;

            // Clear space classes from cards not in this container
            document.querySelectorAll('.column-tasks').forEach(col => {
                if (col !== container) {
                    col.querySelectorAll('.task-card').forEach(card => {
                        card.classList.remove('make-space-above', 'make-space-below');
                    });
                }
            });

            // Find which card we're hovering over/between
            let insertBeforeId = null;
            let insertIndex = cards.length;
            let targetCard = null;

            for (let i = 0; i < cards.length; i++) {
                const card = cards[i];
                const rect = card.getBoundingClientRect();
                const cardMiddle = rect.top + rect.height / 2;

                if (mouseY < cardMiddle) {
                    insertBeforeId = card.getAttribute('data-task-id');
                    insertIndex = i;
                    targetCard = card;
                    break;
                }
            }

            // Check if position changed
            const newDropInfo = JSON.stringify({ insertBeforeId, insertIndex, containerId: container.id });
            if (newDropInfo === JSON.stringify(lastDropTargetInfo)) return;
            lastDropTargetInfo = { insertBeforeId, insertIndex, containerId: container.id };

            // Clear all space classes in this container first
            cards.forEach(card => {
                card.classList.remove('make-space-above', 'make-space-below');
            });

            // Add space above the target card (Trello-style gap opening)
            if (targetCard) {
                targetCard.classList.add('make-space-above');
            }

            dropTargetInfo = { insertBeforeId, insertIndex };
        }

        function handleDragLeave(event) {
            // Only remove if actually leaving the container (not entering a child)
            const rect = event.currentTarget.getBoundingClientRect();
            const x = event.clientX;
            const y = event.clientY;

            if (x < rect.left || x > rect.right || y < rect.top || y > rect.bottom) {
                event.currentTarget.classList.remove('drag-over');
                event.currentTarget.querySelectorAll('.task-card').forEach(card => {
                    card.classList.remove('make-space-above', 'make-space-below');
                });
            }
        }

        function handleDrop(event, newStatus) {
            event.preventDefault();

            const container = event.currentTarget;
            container.classList.remove('drag-over');

            // Clear all spacing classes
            document.querySelectorAll('.task-card').forEach(card => {
                card.classList.remove('make-space-above', 'make-space-below');
            });

            if (!draggedTaskId || !STATE.user) return;

            const task = STATE.data.tasks.find(t => t.id === draggedTaskId);
            if (!task) return;

            const oldStatus = task.status;
            const statusChanged = task.status !== newStatus;
            task.status = newStatus;

            // Set completedAt when moving to done
            if (newStatus === 'done') {
                task.completedAt = new Date().toISOString();
            } else if (oldStatus === 'done') {
                delete task.completedAt;
            }

            // Calculate new sortOrder based on drop position
            const priorityOrder = { high: 0, medium: 1, low: 2 };
            let tasksInColumn = STATE.data.tasks
                .filter(t => t.status === newStatus && t.id !== task.id)
                .sort((a, b) => {
                    const prioA = priorityOrder[a.priority] ?? 1;
                    const prioB = priorityOrder[b.priority] ?? 1;
                    if (prioA !== prioB) return prioA - prioB;
                    return (a.sortOrder ?? 999999) - (b.sortOrder ?? 999999);
                });

            // Find insert position
            let insertIdx = tasksInColumn.length;
            if (dropTargetInfo?.insertBeforeId) {
                const targetIdx = tasksInColumn.findIndex(t => t.id === dropTargetInfo.insertBeforeId);
                if (targetIdx >= 0) insertIdx = targetIdx;
            }

            // Insert task at position
            tasksInColumn.splice(insertIdx, 0, task);

            // Recalculate sortOrder for all tasks in this column (within same priority groups)
            let currentPriority = null;
            let orderCounter = 0;
            tasksInColumn.forEach(t => {
                if (t.priority !== currentPriority) {
                    currentPriority = t.priority;
                    orderCounter = 0;
                }
                t.sortOrder = orderCounter++;
            });

            STATE.data.lastUpdated = new Date().toISOString();

            // Add activity if status changed
            if (statusChanged) {
                STATE.data.activities = STATE.data.activities || [];
                STATE.data.activities.unshift({
                    type: 'moved',
                    actor: STATE.user?.login || 'User',
                    task: task.title,
                    from: oldStatus,
                    to: newStatus,
                    time: 'just now'
                });
                renderActivity();
            }

            // Smooth re-render without full board animation
            renderTasksSmooth(oldStatus, newStatus, task.id);

            // AUTO-SAVE
            const action = statusChanged
                ? `Move "${task.title}" → ${newStatus}`
                : `Reorder "${task.title}"`;
            autoSave(action);

            dropTargetInfo = null;
            lastDropTargetInfo = null;
        }

        // Smooth render that only animates affected columns
        function renderTasksSmooth(oldStatus, newStatus, movedTaskId) {
            const affectedColumns = oldStatus === newStatus
                ? [newStatus]
                : [oldStatus, newStatus];

            const priorityOrder = { high: 0, medium: 1, low: 2 };
            const data = STATE.data || FALLBACK_DATA;

            // Capture old positions for FLIP animation
            const oldPositions = {};
            affectedColumns.forEach(status => {
                const container = document.getElementById(`tasks-${status}`);
                container.querySelectorAll('.task-card').forEach(card => {
                    const taskId = card.getAttribute('data-task-id');
                    if (taskId) {
                        oldPositions[taskId] = card.getBoundingClientRect();
                    }
                });
            });

            // Re-render only affected columns
            affectedColumns.forEach(status => {
                const container = document.getElementById(`tasks-${status}`);
                let tasks = data.tasks.filter(t => t.status === status);

                // Apply project filter
                if (currentFilter !== 'all') {
                    tasks = tasks.filter(t => t.project === currentFilter || (t.tags && t.tags.includes(currentFilter)));
                }

                // Sort: Done column by completedAt (newest first), others by priority + sortOrder
                if (status === 'done') {
                    tasks.sort((a, b) => {
                        const dateA = a.completedAt ? new Date(a.completedAt).getTime() : 0;
                        const dateB = b.completedAt ? new Date(b.completedAt).getTime() : 0;
                        return dateB - dateA;
                    });
                } else {
                    tasks.sort((a, b) => {
                        const prioA = priorityOrder[a.priority] ?? 1;
                        const prioB = priorityOrder[b.priority] ?? 1;
                        if (prioA !== prioB) return prioA - prioB;
                        return (a.sortOrder ?? 999999) - (b.sortOrder ?? 999999);
                    });
                }

                // Update count
                const count = document.getElementById(`count-${status}`);
                count.textContent = tasks.length;

                // Disable transitions during DOM update
                container.classList.add('no-transition');
                container.innerHTML = tasks.length === 0
                    ? '<div class="empty-state">No tasks</div>'
                    : tasks.map(renderTaskCard).join('');

                // Force reflow
                container.offsetHeight;
                container.classList.remove('no-transition');
            });

            // FLIP animation for smooth movement
            requestAnimationFrame(() => {
                affectedColumns.forEach(status => {
                    const container = document.getElementById(`tasks-${status}`);
                    container.querySelectorAll('.task-card').forEach(card => {
                        const taskId = card.getAttribute('data-task-id');
                        if (taskId && oldPositions[taskId]) {
                            const oldPos = oldPositions[taskId];
                            const newPos = card.getBoundingClientRect();
                            // Only animate Y-axis (vertical) - no horizontal movement
                            const deltaY = oldPos.top - newPos.top;

                            if (Math.abs(deltaY) > 5) {
                                card.style.transform = `translateY(${deltaY}px)`;
                                card.style.transition = 'none';

                                requestAnimationFrame(() => {
                                    card.style.transition = 'transform 0.25s cubic-bezier(0.2, 0, 0.2, 1)';
                                    card.style.transform = 'translateY(0)';
                                });
                            }
                        } else if (taskId === movedTaskId) {
                            // New card entering - just fade in, no scale
                            card.style.opacity = '0';
                            requestAnimationFrame(() => {
                                card.style.transition = 'opacity 0.2s ease';
                                card.style.opacity = '1';
                            });
                        }
                    });
                });
            });

            updateStats();
        }

        // === AUTO-SAVE FUNKTION ===
        async function autoSave(action) {
            if (!STATE.token || !STATE.user) {
                showToast('warning', 'Not logged in - changes not saved');
                markAsChanged();
                return;
            }

            const commitMessage = `${action} (via Mission Control)`;
            showToast('info', '💾 Saving...');

            const success = await saveTasksToGitHub(commitMessage);
            if (!success) {
                markAsChanged(); // Show "unsaved changes" if failed
            }
        }

        function renderActivity() {
            const container = document.getElementById('activity-list');
            const data = STATE.data || FALLBACK_DATA;
            const activities = data.activities || FALLBACK_DATA.activities;
            container.innerHTML = activities.map(a => `
                <div class="activity-item">
                    <div class="activity-dot ${a.type}"></div>
                    <div class="activity-content">
                        <span class="activity-actor">${a.actor}</span>
                        <span class="activity-action">${getActionText(a)}</span>
                        <span class="activity-task">${a.task}</span>
                        <div class="activity-time">${a.time}</div>
                    </div>
                </div>
            `).join('');
        }

        function getActionText(activity) {
            switch(activity.type) {
                case 'created': return ' created ';
                case 'moved': return ` moved to ${activity.to} `;
                case 'completed': return ' completed ';
                case 'deleted': return ' deleted ';
                case 'archive': return ' archived ';
                case 'unarchive': return ' unarchived ';
                default: return ' updated ';
            }
        }

        // Add activity to the activity feed
        function addActivity(text, type = 'updated') {
            STATE.data.activities = STATE.data.activities || [];
            
            // Parse the text to extract task name (format: "📦 Archived: Task Name" or similar)
            const taskMatch = text.match(/:\s*(.+)$/) || text.match(/Archived\s+\d+\s+tasks?/);
            const taskName = taskMatch ? taskMatch[1] || taskMatch[0] : text;
            
            STATE.data.activities.unshift({
                type: type,
                actor: STATE.user?.login || 'User',
                task: taskName,
                time: 'just now'
            });
            
            renderActivity();
        }

        function renderFilters() {
            const container = document.getElementById('filters');
            const data = STATE.data || FALLBACK_DATA;
            const projects = data.projects || FALLBACK_DATA.projects;
            const projectButtons = projects.map(p =>
                `<button class="filter-btn" data-filter="${p.id}" onclick="filterByProject('${p.id}')">${p.icon} ${p.name}</button>`
            ).join('');
            container.innerHTML = `
                <button class="filter-btn active" data-filter="all" onclick="filterByProject('all')">All projects</button>
                ${projectButtons}
            `;
        }

        let currentFilter = 'all';
        let searchQuery = '';
        let showArchivedInSearch = false;

        // === ARCHIVE FUNCTIONS ===
        function archiveTask(taskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (task) {
                task.archived = true;
                task.archivedAt = new Date().toISOString();
                addActivity(`📦 Archived: ${task.title}`, 'archive');
                renderTasks();
                saveToGitHub();
            }
        }

        function unarchiveTask(taskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (task) {
                delete task.archived;
                delete task.archivedAt;
                // Move back to done or backlog
                task.status = 'done';
                addActivity(`📤 Unarchived: ${task.title}`, 'unarchive');
                renderTasks();
                saveToGitHub();
            }
        }

        function archiveAllDone() {
            const doneTasks = STATE.data.tasks.filter(t => t.status === 'done' && !t.archived);
            if (doneTasks.length === 0) {
                showToast('No tasks to archive', 'info');
                return;
            }
            
            const count = doneTasks.length;
            doneTasks.forEach(task => {
                task.archived = true;
                task.archivedAt = new Date().toISOString();
            });
            
            addActivity(`📦 Archived ${count} task${count > 1 ? 's' : ''} from Done`, 'archive');
            renderTasks();
            autoSave(`Archive ${count} task${count > 1 ? 's' : ''}`);
            showToast(`Archived ${count} task${count > 1 ? 's' : ''}`, 'success');
            
            // Check if we need to move old tasks to archive files
            checkAndMoveOldArchivedTasks();
        }
        
        // === TASK 6: ARCHIV-STRATEGIE ===
        let archivedTasksLoaded = false;
        let archiveIndex = null;
        
        async function checkAndMoveOldArchivedTasks() {
            const now = new Date();
            const cutoffDate = new Date(now.getTime() - (90 * 24 * 60 * 60 * 1000)); // 90 days ago
            
            const oldArchivedTasks = STATE.data.tasks.filter(t => 
                t.archived && 
                t.archivedAt && 
                new Date(t.archivedAt) < cutoffDate
            );
            
            if (oldArchivedTasks.length === 0) return;
            
            // Group by month
            const byMonth = {};
            oldArchivedTasks.forEach(task => {
                const date = new Date(task.archivedAt);
                const key = `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}`;
                if (!byMonth[key]) byMonth[key] = [];
                byMonth[key].push(task);
            });
            
            console.log(`Moving ${oldArchivedTasks.length} old archived tasks to archive files`);
            
            // For now, just mark them as offloaded (actual file operations would need backend)
            oldArchivedTasks.forEach(task => {
                task.offloadedToArchive = true;
            });
            
            // Update archive index
            await updateArchiveIndex(byMonth);
        }
        
        async function updateArchiveIndex(byMonth) {
            if (!archiveIndex) {
                archiveIndex = { archives: {}, lastUpdated: null };
            }
            
            Object.keys(byMonth).forEach(monthKey => {
                if (!archiveIndex.archives[monthKey]) {
                    archiveIndex.archives[monthKey] = { count: 0, tasks: [] };
                }
                archiveIndex.archives[monthKey].count += byMonth[monthKey].length;
                archiveIndex.archives[monthKey].tasks.push(...byMonth[monthKey].map(t => ({
                    id: t.id,
                    title: t.title,
                    archivedAt: t.archivedAt
                })));
            });
            
            archiveIndex.lastUpdated = new Date().toISOString();
        }
        
        async function loadArchivedTasks() {
            if (archivedTasksLoaded) return;
            
            showToast('info', 'Loading archived tasks...');
            
            try {
                // Load archive index from GitHub
                const token = STATE.token || localStorage.getItem('gh_token');
                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/archive/archive-index.json`,
                    { headers: { 'Authorization': `token ${token}` } }
                );
                
                if (response.ok) {
                    const data = await response.json();
                    archiveIndex = JSON.parse(atob(data.content));
                    archivedTasksLoaded = true;
                    showToast('success', `Loaded archive index`);
                }
            } catch (e) {
                console.log('No archive index found or error:', e);
            }
        }
        
        function exportArchivedTasksCSV() {
            const archivedTasks = STATE.data.tasks.filter(t => t.archived);
            
            if (archivedTasks.length === 0) {
                showToast('info', 'No archived tasks to export');
                return;
            }
            
            // CSV Header
            const headers = ['ID', 'Title', 'Description', 'Status', 'Priority', 'Project', 'Tags', 'Created', 'Completed', 'Archived'];
            
            // CSV Rows
            const rows = archivedTasks.map(task => [
                task.id,
                `"${(task.title || '').replace(/"/g, '""')}"`,
                `"${(task.description || '').replace(/"/g, '""').replace(/\n/g, ' ')}"`,
                task.status,
                task.priority,
                task.project || '',
                (task.tags || []).join(';'),
                task.createdAt || '',
                task.completedAt || '',
                task.archivedAt || ''
            ]);
            
            const csv = [headers.join(','), ...rows.map(r => r.join(','))].join('\n');
            
            // Download
            const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
            const link = document.createElement('a');
            link.href = URL.createObjectURL(blob);
            link.download = `archived-tasks-${new Date().toISOString().slice(0, 10)}.csv`;
            link.click();
            
            showToast('success', `Exported ${archivedTasks.length} archived tasks to CSV`);
        }
        
        function showArchiveView() {
            // Load archived tasks if not already loaded
            loadArchivedTasks();
            
            const archivedTasks = STATE.data.tasks.filter(t => t.archived);
            
            const dialog = document.createElement('div');
            dialog.className = 'modal-overlay visible';
            dialog.id = 'archive-view-dialog';
            dialog.innerHTML = `
                <div class="modal" style="max-width: 700px; max-height: 80vh;">
                    <div class="modal-header">
                        <h2 class="modal-title">📦 Archive (${archivedTasks.length} tasks)</h2>
                        <button class="modal-close" onclick="closeArchiveView()">&times;</button>
                    </div>
                    <div class="modal-body" style="overflow-y: auto; max-height: 50vh;">
                        ${archivedTasks.length === 0 ? '<div class="empty-state">No archived tasks</div>' : 
                          archivedTasks.map(task => `
                            <div style="padding: 0.75rem; background: var(--bg-secondary); border-radius: 6px; margin-bottom: 0.5rem; display: flex; justify-content: space-between; align-items: center;">
                                <div>
                                    <strong>${task.title}</strong>
                                    <div style="font-size: 0.8rem; color: var(--text-secondary);">
                                        Archived: ${new Date(task.archivedAt).toLocaleDateString()}
                                    </div>
                                </div>
                                <button class="btn btn-secondary btn-small" onclick="unarchiveTask('${task.id}'); closeArchiveView();">
                                    📤 Restore
                                </button>
                            </div>
                          `).join('')
                        }
                    </div>
                    <div class="modal-footer">
                        <button class="btn btn-secondary" onclick="exportArchivedTasksCSV()">📥 Export CSV</button>
                        <button class="btn btn-primary" onclick="closeArchiveView()">Close</button>
                    </div>
                </div>
            `;
            document.body.appendChild(dialog);
        }
        
        function closeArchiveView() {
            const dialog = document.getElementById('archive-view-dialog');
            if (dialog) dialog.remove();
        }

        function toggleArchiveSearch(enabled) {
            showArchivedInSearch = enabled;
            renderTasks();
            if (searchQuery) {
                applySearchFilter();
            }
        }

        function handleSearch(query) {
            searchQuery = query.toLowerCase().trim();
            
            // Re-render tasks if archive search is enabled (to show/hide archived tasks)
            if (showArchivedInSearch) {
                renderTasks();
            }
            
            applySearchFilter();
            
            const searchInput = document.getElementById('search-input');
            const clearBtn = document.querySelector('.search-clear');
            
            // Keep expanded when has content
            if (searchInput) {
                searchInput.classList.toggle('expanded', query.length > 0);
            }
            
            // Toggle clear button visibility
            if (clearBtn) {
                clearBtn.style.display = query.length > 0 ? 'block' : 'none';
            }
        }

        function applySearchFilter() {
            const cards = document.querySelectorAll('.task-card');
            const data = STATE.data || FALLBACK_DATA;
            
            cards.forEach(card => {
                const taskId = card.getAttribute('data-task-id');
                const task = data.tasks.find(t => t.id === taskId);
                
                if (!task || !searchQuery) {
                    card.classList.remove('search-dimmed');
                    return;
                }
                
                // Search in title, description, tags, and comments
                const titleMatch = task.title.toLowerCase().includes(searchQuery);
                const descMatch = task.description.toLowerCase().includes(searchQuery);
                const tagMatch = task.tags.some(tag => tag.toLowerCase().includes(searchQuery));
                const commentMatch = task.comments && task.comments.some(c => 
                    c.text.toLowerCase().includes(searchQuery) || 
                    c.author.toLowerCase().includes(searchQuery)
                );
                
                if (titleMatch || descMatch || tagMatch || commentMatch) {
                    card.classList.remove('search-dimmed');
                } else {
                    card.classList.add('search-dimmed');
                }
            });
            
            // Update search result count
            const matchCount = document.querySelectorAll('.task-card:not(.search-dimmed)').length;
            const totalCount = cards.length;
            const searchInfo = document.getElementById('search-info');
            if (searchInfo) {
                if (searchQuery) {
                    searchInfo.textContent = `${matchCount}/${totalCount}`;
                    searchInfo.style.display = 'inline';
                } else {
                    searchInfo.style.display = 'none';
                }
            }
        }

        function clearSearch() {
            const searchInput = document.getElementById('search-input');
            if (searchInput) {
                searchInput.value = '';
                searchInput.classList.remove('expanded');
                searchInput.blur();
            }
            searchQuery = '';
            
            // Re-render to hide archived tasks when search is cleared
            if (showArchivedInSearch) {
                renderTasks();
            }
            
            applySearchFilter();
        }

        function filterByProject(projectId) {
            currentFilter = projectId;

            // Update active state
            document.querySelectorAll('.filter-btn').forEach(btn => {
                btn.classList.toggle('active', btn.dataset.filter === projectId);
            });

            renderTasks();
        }

        function updateStats() {
            const data = STATE.data || FALLBACK_DATA;
            // Exclude archived tasks from stats
            const activeTasks = data.tasks.filter(t => !t.archived);
            const total = activeTasks.filter(t => t.status !== 'permanent').length;
            const inProgress = activeTasks.filter(t => t.status === 'in_progress').length;
            const review = activeTasks.filter(t => t.status === 'review').length;
            const completion = total > 0 ? Math.round((review / total) * 100) : 0;

            document.getElementById('stat-total').textContent = total;
            document.getElementById('stat-progress').textContent = inProgress;
            document.getElementById('stat-week').textContent = review;
            document.getElementById('stat-completion').textContent = completion + '%';
        }

        // === TASK EDITING ===
        let currentEditingTaskId = null;
        let currentTaskTags = [];

        // === TAG FUNCTIONS ===
        function renderTagChips() {
            const container = document.getElementById('tags-chips');
            if (!container) return;

            if (currentTaskTags.length === 0) {
                container.innerHTML = '<span style="color: var(--text-secondary); font-size: 0.875rem;">No tags</span>';
                return;
            }

            container.innerHTML = currentTaskTags.map(tag => `
                <span class="tag-chip">
                    ${tag}
                    <span class="tag-remove" onclick="removeTag('${tag}')" title="Remove">✕</span>
                </span>
            `).join('');
        }

        function addTag() {
            const input = document.getElementById('new-tag-input');
            const tag = input.value.trim().toLowerCase();
            if (!tag) return;

            if (!currentTaskTags.includes(tag)) {
                currentTaskTags.push(tag);
                renderTagChips();
            }
            input.value = '';
        }

        function removeTag(tag) {
            currentTaskTags = currentTaskTags.filter(t => t !== tag);
            renderTagChips();
        }

        function openTaskDetail(taskId) {
            if (!STATE.user) {
                showToast('error', 'Login to edit tasks');
                return;
            }

            const data = STATE.data || FALLBACK_DATA;
            const task = data.tasks.find(t => t.id === taskId);

            if (!task) {
                showToast('error', 'Task not found');
                return;
            }

            currentEditingTaskId = taskId;
            isEditingTemplate = task.isTemplate === true;

            // Populate modal
            document.getElementById('task-modal-title').textContent = task.isTemplate ? '📑 Edit Template' : 'Edit Task';
            document.getElementById('task-title').value = task.title;
            document.getElementById('task-description').value = task.description;
            document.getElementById('task-status').value = task.isTemplate ? (task.baseStatus || 'backlog') : task.status;
            document.getElementById('task-priority').value = task.priority;
            document.getElementById('task-project').value = task.project;
            document.getElementById('btn-delete-task').style.display = 'block';
            
            // Show/hide "As Cron" button based on task type
            const asCronBtn = document.getElementById('btn-task-to-cron');
            if (asCronBtn) {
                asCronBtn.style.display = task.isTemplate ? 'none' : 'inline-flex';
            }

            // Render tags as chips
            currentTaskTags = [...(task.tags || [])];
            renderTagChips();

            // Render subtasks
            renderSubtasks(task);

            // Render comments
            renderComments(task);

            document.getElementById('task-modal').classList.add('visible');
        }

        function renderSubtasks(task) {
            const container = document.getElementById('subtasks-list');
            if (!task.subtasks || task.subtasks.length === 0) {
                container.innerHTML = '<div style="color: var(--text-secondary); font-size: 0.875rem;">No subtasks yet</div>';
                return;
            }
            container.innerHTML = task.subtasks.map(sub => `
                <div class="subtask-item">
                    <input type="checkbox" ${sub.done ? 'checked' : ''} onchange="toggleSubtask('${task.id}', '${sub.id}')">
                    <span class="subtask-title ${sub.done ? 'done' : ''}"
                          onclick="startEditSubtask('${task.id}', '${sub.id}')"
                          title="Click to edit"
                          style="cursor: pointer;">${sub.title}</span>
                    <button class="subtask-delete" onclick="deleteSubtask('${task.id}', '${sub.id}')" title="Delete">✕</button>
                </div>
            `).join('');
        }

        function startEditSubtask(taskId, subtaskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task) return;
            const subtask = task.subtasks.find(s => s.id === subtaskId);
            if (!subtask) return;

            // Replace span with input
            const container = document.getElementById('subtasks-list');
            const items = container.querySelectorAll('.subtask-item');
            items.forEach(item => {
                const span = item.querySelector('.subtask-title');
                if (span && span.textContent === subtask.title) {
                    const input = document.createElement('input');
                    input.type = 'text';
                    input.value = subtask.title;
                    input.className = 'subtask-edit-input';
                    input.style.cssText = 'flex: 1; padding: 4px 8px; border: 1px solid var(--accent); border-radius: 4px; background: var(--bg-secondary); color: var(--text-primary);';

                    input.onblur = () => saveSubtaskEdit(taskId, subtaskId, input.value);
                    input.onkeydown = (e) => {
                        if (e.key === 'Enter') {
                            e.preventDefault();
                            saveSubtaskEdit(taskId, subtaskId, input.value);
                        }
                        if (e.key === 'Escape') {
                            renderSubtasks(task);
                        }
                    };

                    span.replaceWith(input);
                    input.focus();
                    input.select();
                }
            });
        }

        function saveSubtaskEdit(taskId, subtaskId, newTitle) {
            newTitle = newTitle.trim();
            if (!newTitle) return;

            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task) return;
            const subtask = task.subtasks.find(s => s.id === subtaskId);
            if (!subtask) return;

            if (subtask.title !== newTitle) {
                const oldTitle = subtask.title;
                subtask.title = newTitle;
                renderSubtasks(task);
                // AUTO-SAVE
                autoSave(`Rename subtask "${oldTitle}" → "${newTitle}"`);
            } else {
                renderSubtasks(task);
            }
        }

        function renderComments(task) {
            const container = document.getElementById('comments-list');
            const comments = task.comments || [];
            if (comments.length === 0) {
                container.innerHTML = '<div style="color: var(--text-secondary); font-size: 0.875rem;">No comments yet</div>';
                return;
            }
            container.innerHTML = comments.map((c, idx) => `
                <div class="comment-item" data-comment-idx="${idx}">
                    <div class="comment-header">
                        <span class="comment-author">${c.author}</span>
                        <span class="comment-time">${formatTimeAgo(c.createdAt)}</span>
                        <span class="comment-actions">
                            <button class="comment-action-btn" onclick="editComment('${task.id}', ${idx})" title="Edit">✏️</button>
                            <button class="comment-action-btn" onclick="deleteComment('${task.id}', ${idx})" title="Delete">🗑️</button>
                        </span>
                    </div>
                    <div class="comment-text" id="comment-text-${idx}">${renderMarkdown(c.text)}</div>
                </div>
            `).join('');
        }

        function editComment(taskId, commentIdx) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task || !task.comments || !task.comments[commentIdx]) return;

            const comment = task.comments[commentIdx];
            const textEl = document.getElementById(`comment-text-${commentIdx}`);
            if (!textEl) return;

            const textarea = document.createElement('textarea');
            textarea.value = comment.text;
            textarea.className = 'comment-edit-textarea';
            textarea.style.cssText = 'width: 100%; min-height: 60px; padding: 8px; border: 1px solid var(--accent); border-radius: 4px; background: var(--bg-secondary); color: var(--text-primary); resize: vertical;';

            const saveBtn = document.createElement('button');
            saveBtn.textContent = 'Save';
            saveBtn.className = 'btn btn-primary btn-small';
            saveBtn.style.marginTop = '8px';
            saveBtn.onclick = () => saveCommentEdit(taskId, commentIdx, textarea.value);

            const cancelBtn = document.createElement('button');
            cancelBtn.textContent = 'Cancel';
            cancelBtn.className = 'btn btn-secondary btn-small';
            cancelBtn.style.cssText = 'margin-top: 8px; margin-left: 8px;';
            cancelBtn.onclick = () => renderComments(task);

            textEl.innerHTML = '';
            textEl.appendChild(textarea);
            textEl.appendChild(saveBtn);
            textEl.appendChild(cancelBtn);
            textarea.focus();
        }

        function saveCommentEdit(taskId, commentIdx, newText) {
            newText = newText.trim();
            if (!newText) return;

            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task || !task.comments || !task.comments[commentIdx]) return;

            const oldText = task.comments[commentIdx].text;
            if (oldText !== newText) {
                task.comments[commentIdx].text = newText;
                task.comments[commentIdx].editedAt = new Date().toISOString();
                renderComments(task);
                autoSave(`Edit comment on "${task.title}"`);
            } else {
                renderComments(task);
            }
        }

        function deleteComment(taskId, commentIdx) {
            if (!confirm('Delete this comment?')) return;

            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task || !task.comments) return;

            task.comments.splice(commentIdx, 1);
            renderComments(task);
            autoSave(`Delete comment from "${task.title}"`);
        }

        function formatTimeAgo(dateString) {
            const date = new Date(dateString);
            const now = new Date();
            const diffMs = now - date;
            const diffMin = Math.floor(diffMs / 60000);
            const diffHour = Math.floor(diffMs / 3600000);
            const diffDay = Math.floor(diffMs / 86400000);

            if (diffMin < 1) return 'just now';
            if (diffMin < 60) return diffMin + ' min ago';
            if (diffHour < 24) return diffHour + ' hours ago';
            return diffDay + ' days ago';
        }

        function toggleSubtask(taskId, subtaskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (task) {
                const subtask = task.subtasks.find(s => s.id === subtaskId);
                if (subtask) {
                    subtask.done = !subtask.done;
                    renderSubtasks(task);
                    renderTasks();
                    // AUTO-SAVE mit Debounce
                    debouncedAutoSave(`${subtask.done ? '✓' : '○'} "${subtask.title}" in "${task.title}"`);
                }
            }
        }

        function deleteSubtask(taskId, subtaskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (task) {
                const subtask = task.subtasks.find(s => s.id === subtaskId);
                const subtaskTitle = subtask?.title || 'Subtask';
                task.subtasks = task.subtasks.filter(s => s.id !== subtaskId);
                renderSubtasks(task);
                renderTasks();
                // AUTO-SAVE
                autoSave(`Remove subtask "${subtaskTitle}" from "${task.title}"`);
            }
        }

        function addSubtask() {
            if (!currentEditingTaskId) return;
            const input = document.getElementById('new-subtask-input');
            const title = input.value.trim();
            if (!title) return;

            const task = STATE.data.tasks.find(t => t.id === currentEditingTaskId);
            if (task) {
                const newId = 'sub_' + Date.now();
                task.subtasks.push({ id: newId, title: title, done: false });
                renderSubtasks(task);
                renderTasks();
                input.value = '';
                // AUTO-SAVE
                autoSave(`Add subtask "${title}" to "${task.title}"`);
            }
        }

        // === DEBOUNCED AUTO-SAVE (for rapid changes) ===
        let autoSaveTimeout = null;
        function debouncedAutoSave(action) {
            if (autoSaveTimeout) clearTimeout(autoSaveTimeout);
            autoSaveTimeout = setTimeout(() => {
                autoSave(action);
            }, 1000); // 1 Sekunde warten
        }

        function addComment() {
            if (!currentEditingTaskId) return;
            const input = document.getElementById('new-comment-input');
            const text = input.value.trim();
            if (!text) return;

            const task = STATE.data.tasks.find(t => t.id === currentEditingTaskId);
            if (task) {
                if (!task.comments) task.comments = [];
                task.comments.push({
                    id: 'c_' + Date.now(),
                    author: STATE.user?.login || 'User',
                    text: text,
                    createdAt: new Date().toISOString()
                });
                renderComments(task);
                input.value = '';

                // AUTO-SAVE mit speziellem Hinweis bei Review-Tasks
                let commitMsg = `Comment on "${task.title}": ${text.substring(0, 50)}${text.length > 50 ? '...' : ''}`;
                if (task.status === 'review') {
                    commitMsg = `💬 FEEDBACK on "${task.title}": ${text.substring(0, 50)}${text.length > 50 ? '...' : ''}`;
                }
                autoSave(commitMsg);
            }
        }

        function openNewTask(status = 'backlog') {
            if (!STATE.user) {
                showToast('error', 'Login to add tasks');
                return;
            }

            currentEditingTaskId = null;

            // Reset modal
            document.getElementById('task-modal-title').textContent = 'New Task';
            document.getElementById('task-title').value = '';
            document.getElementById('task-description').value = '';
            document.getElementById('task-status').value = status;
            document.getElementById('task-priority').value = 'medium';
            document.getElementById('task-project').value = 'system';
            document.getElementById('btn-delete-task').style.display = 'none';

            // Reset tags
            currentTaskTags = [];
            renderTagChips();

            // Clear subtasks and comments for new task
            document.getElementById('subtasks-list').innerHTML = '<div style="color: var(--text-secondary); font-size: 0.875rem;">No subtasks yet</div>';
            document.getElementById('comments-list').innerHTML = '<div style="color: var(--text-secondary); font-size: 0.875rem;">No comments yet</div>';

            document.getElementById('task-modal').classList.add('visible');
        }

        function hideTaskModal() {
            document.getElementById('task-modal').classList.remove('visible');
            currentEditingTaskId = null;
            isEditingTemplate = false;
        }

        function saveTask() {
            const title = document.getElementById('task-title').value.trim();
            const description = document.getElementById('task-description').value.trim();
            const status = document.getElementById('task-status').value;
            const priority = document.getElementById('task-priority').value;
            const project = document.getElementById('task-project').value;
            const tags = currentTaskTags.length > 0 ? [...currentTaskTags] : [project];

            if (!title) {
                showToast('error', 'Title is required');
                return;
            }

            if (currentEditingTaskId) {
                // Update existing task or template
                const task = STATE.data.tasks.find(t => t.id === currentEditingTaskId);
                if (task) {
                    task.title = title;
                    task.description = description;
                    task.priority = priority;
                    task.project = project;
                    task.tags = tags.length > 0 ? tags : [project];
                    
                    if (isEditingTemplate) {
                        task.baseStatus = status; // Store the status to use when executing
                    } else {
                        task.status = status;
                    }
                }
            } else {
                // Create new task or template
                const newItem = {
                    id: (isEditingTemplate ? 'template_' : 'task_') + Date.now(),
                    title: title,
                    description: description,
                    project: project,
                    tags: tags.length > 0 ? tags : [project],
                    subtasks: [],
                    priority: priority,
                    createdAt: new Date().toISOString()
                };
                
                if (isEditingTemplate) {
                    newItem.isTemplate = true;
                    newItem.baseStatus = status;
                    newItem.executionCount = 0;
                } else {
                    newItem.status = status;
                }
                
                STATE.data.tasks.push(newItem);
            }

            STATE.data.lastUpdated = new Date().toISOString();
            hideTaskModal();
            
            if (isEditingTemplate) {
                renderTemplates();
            } else {
                renderTasks(true); // Animate reorder
            }
            
            isEditingTemplate = false;

            // AUTO-SAVE
            const itemType = isEditingTemplate ? 'template' : 'task';
            const action = currentEditingTaskId ? `Update ${itemType} "${title}"` : `Create ${itemType} "${title}"`;
            autoSave(action);
        }

        function deleteTask() {
            if (!currentEditingTaskId) return;

            if (!confirm('Are you sure you want to delete this task?')) return;

            const task = STATE.data.tasks.find(t => t.id === currentEditingTaskId);
            const taskTitle = task?.title || 'Task';

            STATE.data.tasks = STATE.data.tasks.filter(t => t.id !== currentEditingTaskId);
            STATE.data.lastUpdated = new Date().toISOString();
            hideTaskModal();
            renderTasks();

            // AUTO-SAVE
            autoSave(`Delete "${taskTitle}"`);
        }

        function markAsChanged() {
            STATE.hasUnsavedChanges = true;
            document.getElementById('unsaved-banner').classList.add('visible');
        }

        function discardChanges() {
            if (STATE.originalData) {
                STATE.data = JSON.parse(JSON.stringify(STATE.originalData));
            }
            STATE.hasUnsavedChanges = false;
            document.getElementById('unsaved-banner').classList.remove('visible');
            renderTasks();
            showToast('success', 'Changes discarded');
        }

        // === COMMIT MODAL ===
        function showCommitModal() {
            if (!STATE.hasUnsavedChanges) {
                showToast('error', 'No changes to save');
                return;
            }

            document.getElementById('commit-message').value = '';
            document.getElementById('changes-summary').innerHTML = generateChangesSummary();
            document.getElementById('commit-modal').classList.add('visible');
        }

        function hideCommitModal() {
            document.getElementById('commit-modal').classList.remove('visible');
        }

        // === SETTINGS MODAL ===
        function showSettingsModal() {
            renderProjectsList();
            // Show current gateway URL
            var gatewayInput = document.getElementById('gateway-url-input');
            var gatewayStatus = document.getElementById('gateway-status');
            var currentUrl = getGatewayUrl();
            if (gatewayInput) {
                gatewayInput.value = currentUrl || '';
            }
            if (gatewayStatus) {
                gatewayStatus.textContent = currentUrl ? '✅ Connected' : '⚠️ Not connected';
                gatewayStatus.style.color = currentUrl ? 'var(--accent-green)' : 'var(--text-secondary)';
            }
            // Show current gateway token
            var gwTokenInput = document.getElementById('gateway-token-input');
            var gwTokenStatus = document.getElementById('gateway-token-status');
            var currentGwToken = currentUrl ? (localStorage.getItem('gateway_token_' + btoa(currentUrl)) || '') : '';
            if (gwTokenInput) {
                gwTokenInput.value = currentGwToken;
            }
            if (gwTokenStatus) {
                gwTokenStatus.textContent = currentGwToken ? '✅ Token configured' : '⚠️ Not set (cron operations may fail)';
                gwTokenStatus.style.color = currentGwToken ? 'var(--accent-green)' : 'var(--accent-yellow)';
            }
            document.getElementById('settings-modal').classList.add('visible');
        }

        function hideSettingsModal() {
            document.getElementById('settings-modal').classList.remove('visible');
        }

        // === GATEWAY URL SAVE ===
        async function saveGatewayUrl() {
            var input = document.getElementById('gateway-url-input');
            var status = document.getElementById('gateway-status');
            var url = input.value.trim().replace(/\/+$/, '');
            
            if (!url) {
                setGatewayUrl(null);
                status.textContent = '⚠️ Gateway disconnected';
                status.style.color = 'var(--text-secondary)';
                showToast('info', 'Gateway URL cleared');
                return;
            }
            
            status.textContent = '🔄 Testing connection...';
            status.style.color = 'var(--text-secondary)';
            
            try {
                var reachable = await probeGateway(url);
                if (reachable) {
                    setGatewayUrl(url);
                    status.textContent = '✅ Connected';
                    status.style.color = 'var(--accent-green)';
                    showToast('success', 'Gateway connected');
                } else {
                    setGatewayUrl(url);
                    status.textContent = '⚠️ Saved (could not verify)';
                    status.style.color = 'var(--accent-yellow)';
                    showToast('info', 'Gateway URL saved');
                }
            } catch (e) {
                setGatewayUrl(url);
                status.textContent = '⚠️ Saved (could not verify)';
                status.style.color = 'var(--accent-yellow)';
                showToast('info', 'Gateway URL saved');
            }
        }

        // === GATEWAY AUTH TOKEN ===
        function toggleGatewayTokenVisibility() {
            var input = document.getElementById('gateway-token-input');
            input.type = input.type === 'password' ? 'text' : 'password';
        }

        function saveGatewayToken() {
            var input = document.getElementById('gateway-token-input');
            var status = document.getElementById('gateway-token-status');
            var token = input.value.trim();
            var url = getGatewayUrl();
            
            if (!token) {
                if (url) localStorage.removeItem('gateway_token_' + btoa(url));
                status.textContent = '⚠️ Token removed';
                status.style.color = 'var(--accent-yellow)';
                return;
            }
            
            if (!url) {
                status.textContent = '❌ Set Gateway URL first';
                status.style.color = 'var(--accent-red)';
                return;
            }
            
            localStorage.setItem('gateway_token_' + btoa(url), token);
            status.textContent = '✅ Token saved';
            status.style.color = 'var(--accent-green)';
            showToast('success', 'Gateway token saved');
        }

        function renderProjectsList() {
            const container = document.getElementById('projects-list');
            const projects = STATE.data?.projects || [];

            if (projects.length === 0) {
                container.innerHTML = '<div style="color: var(--text-secondary);">No projects yet</div>';
                return;
            }

            container.innerHTML = projects.map(p => `
                <div class="project-item">
                    <span class="project-icon">${p.icon}</span>
                    <span class="project-color" style="background: ${p.color}"></span>
                    <span class="project-name">${p.name}</span>
                    <span class="project-id">${p.id}</span>
                    <div class="project-actions">
                        <button onclick="editProject('${p.id}')" title="Edit">✏️</button>
                        <button onclick="deleteProject('${p.id}')" title="Delete">🗑️</button>
                    </div>
                </div>
            `).join('');

            // Update project dropdown in task modal
            updateProjectDropdown();
        }

        let editingProjectId = null;

        function saveProject() {
            const id = document.getElementById('new-project-id').value.trim().toLowerCase().replace(/\s+/g, '-');
            const name = document.getElementById('new-project-name').value.trim();
            const icon = document.getElementById('new-project-icon').value.trim() || '📁';
            const color = document.getElementById('new-project-color').value;

            if (!id || !name) {
                showToast('error', 'ID and Name are required');
                return;
            }

            if (editingProjectId) {
                // UPDATE existing project
                const project = STATE.data.projects.find(p => p.id === editingProjectId);
                if (project) {
                    // If ID changed, update all tasks using this project
                    if (editingProjectId !== id) {
                        STATE.data.tasks.forEach(t => {
                            if (t.project === editingProjectId) t.project = id;
                        });
                    }
                    project.id = id;
                    project.name = name;
                    project.icon = icon;
                    project.color = color;
                    autoSave(`Update project "${name}"`);
                }
            } else {
                // ADD new project
                if (STATE.data.projects.some(p => p.id === id)) {
                    showToast('error', 'Project ID already exists');
                    return;
                }
                STATE.data.projects.push({ id, name, icon, color });
                autoSave(`Add project "${name}"`);
            }

            // Reset form
            clearProjectForm();
            renderProjectsList();
            renderFilters();
        }

        function editProject(projectId) {
            const project = STATE.data.projects.find(p => p.id === projectId);
            if (!project) return;

            // Load data into form
            editingProjectId = projectId;
            document.getElementById('new-project-id').value = project.id;
            document.getElementById('new-project-name').value = project.name;
            document.getElementById('new-project-icon').value = project.icon;
            document.getElementById('new-project-color').value = project.color;

            // Update UI
            document.getElementById('project-form-title').textContent = `Edit Project: ${project.name}`;
            document.getElementById('btn-save-project').textContent = '💾 Save Changes';
            document.getElementById('btn-cancel-project').style.display = 'block';

            // Clear emoji selection
            document.querySelectorAll('.emoji-btn').forEach(btn => {
                btn.classList.toggle('selected', btn.textContent.trim() === project.icon);
            });

            // Scroll to form
            document.querySelector('.add-project-form').scrollIntoView({ behavior: 'smooth' });
        }

        function cancelEditProject() {
            clearProjectForm();
        }

        function clearProjectForm() {
            editingProjectId = null;
            document.getElementById('new-project-id').value = '';
            document.getElementById('new-project-name').value = '';
            document.getElementById('new-project-icon').value = '';
            document.getElementById('new-project-color').value = '#6366f1';
            document.getElementById('project-form-title').textContent = 'Add New Project';
            document.getElementById('btn-save-project').textContent = '+ Add Project';
            document.getElementById('btn-cancel-project').style.display = 'none';
            document.querySelectorAll('.emoji-btn').forEach(btn => btn.classList.remove('selected'));
        }

        function deleteProject(projectId) {
            const project = STATE.data.projects.find(p => p.id === projectId);
            if (!project) return;

            // Check if any tasks use this project
            const tasksUsingProject = STATE.data.tasks.filter(t => t.project === projectId);
            if (tasksUsingProject.length > 0) {
                if (!confirm(`${tasksUsingProject.length} task(s) use this project. Delete anyway? Tasks will be moved to "system".`)) {
                    return;
                }
                // Move tasks to system
                tasksUsingProject.forEach(t => t.project = 'system');
            }

            STATE.data.projects = STATE.data.projects.filter(p => p.id !== projectId);

            renderProjectsList();
            renderFilters();
            autoSave(`Delete project "${project.name}"`);
        }

        function updateProjectDropdown() {
            const select = document.getElementById('task-project');
            if (!select) return;

            const projects = STATE.data?.projects || [];
            select.innerHTML = projects.map(p =>
                `<option value="${p.id}">${p.icon} ${p.name}</option>`
            ).join('');
        }

        function selectEmoji(emoji) {
            document.getElementById('new-project-icon').value = emoji;
            // Visual feedback
            document.querySelectorAll('.emoji-btn').forEach(btn => btn.classList.remove('selected'));
            event.target.classList.add('selected');
        }

        // === VIEW SWITCHING ===
        function switchView(viewName) {
            // Hide all views
            document.querySelectorAll('.view').forEach(v => v.classList.remove('active'));
            document.querySelectorAll('.view').forEach(v => v.style.display = 'none');

            // Show selected view
            const view = document.getElementById('view-' + viewName);
            if (view) {
                view.classList.add('active');
                view.style.display = 'block';
            }

            // Update nav tabs
            document.querySelectorAll('.nav-tab').forEach(tab => {
                tab.classList.toggle('active', tab.dataset.view === viewName);
            });
        }

        function generateChangesSummary() {
            const current = STATE.data.tasks.length;
            const original = STATE.originalData ? STATE.originalData.tasks.length : current;
            const diff = current - original;

            let html = '<strong>Changes to commit:</strong><br>';
            if (diff > 0) {
                html += `• Added ${diff} new task(s)<br>`;
            } else if (diff < 0) {
                html += `• Deleted ${Math.abs(diff)} task(s)<br>`;
            }
            html += `• Total tasks: ${current}`;

            return html;
        }

        async function commitChanges() {
            const message = document.getElementById('commit-message').value.trim() || 'Update tasks via Mission Control';

            document.getElementById('commit-btn-text').textContent = 'Saving...';
            document.getElementById('commit-spinner').style.display = 'inline-block';
            document.getElementById('btn-commit').disabled = true;

            const success = await saveTasksToGitHub(message);

            document.getElementById('commit-btn-text').textContent = 'Commit & Push';
            document.getElementById('commit-spinner').style.display = 'none';
            document.getElementById('btn-commit').disabled = false;

            if (success) {
                hideCommitModal();
            }
        }

        // === ACTIVITY TOGGLE ===
        function toggleActivity() {
            const sidebar = document.getElementById('activity-sidebar');
            const icon = document.getElementById('activity-toggle-icon');
            const reopen = document.getElementById('activity-reopen');
            const isCollapsed = sidebar.classList.toggle('collapsed');
            icon.textContent = isCollapsed ? '☰' : '✕';
            reopen.style.display = isCollapsed ? 'flex' : 'none';
            localStorage.setItem('activity-collapsed', isCollapsed);
        }

        // === AUTO-POLLING ===
        let lastDataHash = null;
        let lastPollTime = Date.now();
        const POLL_INTERVAL = 30000; // 30 seconds

        function hashData(data) {
            return JSON.stringify(data);
        }

        async function pollForUpdates() {
            if (!STATE.token || STATE.hasUnsavedChanges || document.hidden) return;

            try {
                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/${CONFIG.tasksFile}`,
                    {
                        headers: {
                            'Authorization': `token ${STATE.token}`,
                            'Accept': 'application/vnd.github.v3+json',
                            'If-None-Match': ''  // Bypass cache
                        }
                    }
                );

                if (!response.ok) return;

                const fileData = await response.json();
                const bytes = Uint8Array.from(atob(fileData.content), c => c.charCodeAt(0));
                const content = new TextDecoder().decode(bytes);
                const newData = JSON.parse(content);

                const newHash = hashData(newData);
                if (lastDataHash && newHash !== lastDataHash) {
                    STATE.data = newData;
                    STATE.originalData = JSON.parse(JSON.stringify(newData));
                    STATE.fileSha = fileData.sha;
                    renderAll();
                    showToast('success', '🔄 Dashboard updated');
                }
                lastDataHash = newHash;
                lastPollTime = Date.now();
                updateLiveIndicator();

            } catch (error) {
                console.log('Poll error:', error);
            }
        }

        function updateLiveIndicator() {
            const indicator = document.getElementById('live-indicator');
            if (indicator) {
                const seconds = Math.round((Date.now() - lastPollTime) / 1000);
                indicator.textContent = seconds < 5 ? 'Live' : `${seconds}s ago`;
                indicator.className = 'live-indicator ' + (seconds < 35 ? 'live' : 'stale');
            }
        }

        // Start polling
        setInterval(pollForUpdates, POLL_INTERVAL);
        setInterval(updateLiveIndicator, 1000);

        // === TEMPLATES FUNCTIONS ===
        function renderTemplates() {
            const container = document.getElementById('tasks-templates');
            const countEl = document.getElementById('count-templates');
            const data = STATE.data || FALLBACK_DATA;
            const templates = data.tasks.filter(t => t.isTemplate === true);
            
            countEl.textContent = templates.length;
            
            if (templates.length === 0) {
                container.innerHTML = '<div class="empty-state">No templates yet</div>';
                return;
            }
            
            container.innerHTML = templates.map(template => {
                const execCount = template.executionCount || 0;
                return `
                    <div class="template-card" data-template-id="${template.id}" onclick="openTemplateDetail('${template.id}')">
                        <div class="template-name">${template.title}</div>
                        <div class="template-description">${template.description || ''}</div>
                        <div class="template-meta">
                            <span class="execution-count" title="Times executed">
                                ▶ ${execCount}x
                            </span>
                            ${template.tags ? template.tags.map(t => `<span class="task-tag ${t}">${t}</span>`).join('') : ''}
                        </div>
                        <div class="template-actions" onclick="event.stopPropagation()">
                            <button class="template-action-btn run" onclick="executeTemplate('${template.id}')" title="Run template">▶ Run</button>
                            <button class="template-action-btn" onclick="duplicateTemplate('${template.id}')" title="Duplicate">📋 Copy</button>
                        </div>
                    </div>
                `;
            }).join('');
        }

        function openNewTemplate() {
            if (!STATE.user) {
                showToast('error', 'Login to create templates');
                return;
            }
            
            currentEditingTaskId = null;
            isEditingTemplate = true;
            
            document.getElementById('task-modal-title').textContent = '📑 New Template';
            document.getElementById('task-title').value = '';
            document.getElementById('task-description').value = '';
            document.getElementById('task-status').value = 'backlog';
            document.getElementById('task-priority').value = 'medium';
            document.getElementById('task-project').value = 'system';
            document.getElementById('btn-delete-task').style.display = 'none';
            
            currentTaskTags = [];
            renderTagChips();
            
            document.getElementById('subtasks-list').innerHTML = '<div style="color: var(--text-secondary); font-size: 0.875rem;">No subtasks yet</div>';
            document.getElementById('comments-list').innerHTML = '<div style="color: var(--text-secondary); font-size: 0.875rem;">No comments yet</div>';
            
            document.getElementById('task-modal').classList.add('visible');
        }

        let isEditingTemplate = false;

        function openTemplateDetail(templateId) {
            if (!STATE.user) {
                showToast('error', 'Login to edit templates');
                return;
            }
            
            const data = STATE.data || FALLBACK_DATA;
            const template = data.tasks.find(t => t.id === templateId);
            
            if (!template) {
                showToast('error', 'Template not found');
                return;
            }
            
            currentEditingTaskId = templateId;
            isEditingTemplate = true;
            
            document.getElementById('task-modal-title').textContent = '📑 Edit Template';
            document.getElementById('task-title').value = template.title;
            document.getElementById('task-description').value = template.description;
            document.getElementById('task-status').value = template.baseStatus || 'backlog';
            document.getElementById('task-priority').value = template.priority;
            document.getElementById('task-project').value = template.project;
            document.getElementById('btn-delete-task').style.display = 'block';
            
            currentTaskTags = [...(template.tags || [])];
            renderTagChips();
            
            renderSubtasks(template);
            renderComments(template);
            
            document.getElementById('task-modal').classList.add('visible');
        }

        function executeTemplate(templateId) {
            const data = STATE.data || FALLBACK_DATA;
            const template = data.tasks.find(t => t.id === templateId);
            
            if (!template) {
                showToast('error', 'Template not found');
                return;
            }
            
            // Create task from template
            const newTask = structuredClone(template);
            newTask.id = 'task_' + Date.now();
            newTask.isTemplate = false;
            newTask.status = template.baseStatus || 'backlog';
            newTask.createdAt = new Date().toISOString();
            newTask.createdFromTemplate = templateId;
            delete newTask.executionCount;
            delete newTask.baseStatus;
            
            // Clear subtask completion status
            if (newTask.subtasks) {
                newTask.subtasks = newTask.subtasks.map(s => ({
                    ...s,
                    id: 'sub_' + Date.now() + '_' + Math.random().toString(36).substr(2, 9),
                    done: false
                }));
            }
            
            STATE.data.tasks.push(newTask);
            
            // Increment execution counter
            template.executionCount = (template.executionCount || 0) + 1;
            
            renderTemplates();
            renderTasks();
            autoSave(`Execute template "${template.title}"`);
            showToast('success', `Created task from template: ${newTask.title}`);
        }

        // Task 8: Template-Duplikat
        function duplicateTemplate(templateId) {
            const data = STATE.data || FALLBACK_DATA;
            const template = data.tasks.find(t => t.id === templateId);
            
            if (!template) {
                showToast('error', 'Template not found');
                return;
            }
            
            // Deep copy
            const newTemplate = structuredClone(template);
            newTemplate.id = 'template_' + Date.now();
            newTemplate.createdAt = new Date().toISOString();
            newTemplate.executionCount = 0;
            
            // Generate suffix
            const baseName = template.title.replace(/ \(Kopie( \d+)?\)$/, '');
            const existingCopies = data.tasks.filter(t => 
                t.isTemplate && 
                (t.title === baseName + ' (Kopie)' || t.title.match(new RegExp(`^${baseName.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')} \\(Kopie \\d+\\)$`)))
            );
            
            if (existingCopies.length === 0) {
                newTemplate.title = baseName + ' (Kopie)';
            } else {
                newTemplate.title = baseName + ' (Kopie ' + (existingCopies.length + 1) + ')';
            }
            
            // Reset subtask IDs
            if (newTemplate.subtasks) {
                newTemplate.subtasks = newTemplate.subtasks.map(s => ({
                    ...s,
                    id: 'sub_' + Date.now() + '_' + Math.random().toString(36).substr(2, 9)
                }));
            }
            
            STATE.data.tasks.push(newTemplate);
            renderTemplates();
            autoSave(`Duplicate template "${template.title}"`);
            
            // Open edit modal with focus on title
            setTimeout(() => {
                openTemplateDetail(newTemplate.id);
                setTimeout(() => {
                    const titleInput = document.getElementById('task-title');
                    if (titleInput) {
                        titleInput.focus();
                        titleInput.select();
                    }
                }, 100);
            }, 200);
        }

        // Template Done Confirmation Dialog
        function showTemplateExecutionDialog(taskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task || !task.createdFromTemplate) {
                quickMoveTask(taskId, 'done');
                return;
            }
            
            const dialog = document.createElement('div');
            dialog.className = 'modal-overlay visible';
            dialog.id = 'template-execution-dialog';
            dialog.innerHTML = `
                <div class="modal" style="max-width: 400px;">
                    <div class="modal-header">
                        <h2 class="modal-title">✅ Task Completed</h2>
                        <button class="modal-close" onclick="closeTemplateDialog()">&times;</button>
                    </div>
                    <div class="modal-body">
                        <p style="margin-bottom: 1rem;">This task was created from a template. What would you like to do?</p>
                    </div>
                    <div class="modal-footer" style="flex-direction: column; gap: 0.5rem;">
                        <button class="btn btn-primary" style="width: 100%;" onclick="executeOnlyFromDialog('${taskId}')">
                            ▶ Just Execute (stays available)
                        </button>
                        <button class="btn btn-secondary" style="width: 100%;" onclick="archiveFromDialog('${taskId}')">
                            📦 Archive Task
                        </button>
                    </div>
                </div>
            `;
            document.body.appendChild(dialog);
        }

        function closeTemplateDialog() {
            const dialog = document.getElementById('template-execution-dialog');
            if (dialog) dialog.remove();
        }

        function executeOnlyFromDialog(taskId) {
            closeTemplateDialog();
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (task) {
                // Move to done but don't archive - will auto-return
                task.status = 'done';
                task.completedAt = new Date().toISOString();
                
                // Auto-return to backlog after marking done
                setTimeout(() => {
                    if (task.status === 'done' && !task.archived) {
                        task.status = task.baseStatus || 'backlog';
                        delete task.completedAt;
                        // Reset subtasks
                        if (task.subtasks) {
                            task.subtasks.forEach(s => s.done = false);
                        }
                        renderTasks();
                        showToast('success', `Task "${task.title}" returned to backlog`);
                    }
                }, 2000);
                
                renderTasks();
                autoSave(`Complete "${task.title}" (auto-return)`);
            }
        }

        function archiveFromDialog(taskId) {
            closeTemplateDialog();
            quickMoveTask(taskId, 'done');
        }

        // === SCHEDULED TASKS FUNCTIONS (Task 7) ===
        function renderScheduledTasks() {
            const container = document.getElementById('tasks-scheduled');
            const countEl = document.getElementById('count-scheduled');
            const data = STATE.data || FALLBACK_DATA;
            const scheduled = data.tasks.filter(t => t.scheduledAt && t.status === 'scheduled');
            
            countEl.textContent = scheduled.length;
            
            if (scheduled.length === 0) {
                container.innerHTML = '<div class="empty-state">No scheduled tasks</div>';
                return;
            }
            
            // Sort by scheduledAt
            scheduled.sort((a, b) => new Date(a.scheduledAt) - new Date(b.scheduledAt));
            
            container.innerHTML = scheduled.map(task => {
                const scheduledDate = new Date(task.scheduledAt);
                const now = new Date();
                const isOverdue = scheduledDate < now;
                const countdown = formatScheduledCountdown(scheduledDate);
                
                return `
                    <div class="scheduled-card ${isOverdue ? 'overdue' : ''}" data-task-id="${task.id}" onclick="openTaskDetail('${task.id}')">
                        <div class="scheduled-name">${task.title}</div>
                        <div class="scheduled-time">
                            <span class="countdown ${isOverdue ? 'overdue' : ''}">
                                ${isOverdue ? '⚠️ Overdue' : '⏰ ' + countdown}
                            </span>
                        </div>
                        <div class="task-description">${task.description || ''}</div>
                    </div>
                `;
            }).join('');
            
            // Check for overdue tasks
            checkScheduledTasks();
        }

        function formatScheduledCountdown(date) {
            const now = new Date();
            const diff = date - now;
            
            if (diff < 0) return 'Overdue';
            
            const minutes = Math.floor(diff / 60000);
            const hours = Math.floor(diff / 3600000);
            const days = Math.floor(diff / 86400000);
            
            if (days > 0) return `in ${days}d ${hours % 24}h`;
            if (hours > 0) return `in ${hours}h ${minutes % 60}m`;
            return `in ${minutes}m`;
        }

        function checkScheduledTasks() {
            const data = STATE.data || FALLBACK_DATA;
            const scheduled = data.tasks.filter(t => t.scheduledAt && t.status === 'scheduled');
            const now = new Date();
            
            scheduled.forEach(task => {
                const scheduledDate = new Date(task.scheduledAt);
                if (scheduledDate <= now) {
                    // Auto-execute overdue task
                    executeScheduledTask(task.id);
                }
            });
        }

        function executeScheduledTask(taskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task) return;
            
            task.status = 'in_progress';
            delete task.scheduledAt;
            
            renderScheduledTasks();
            renderTasks();
            autoSave(`Auto-execute scheduled task "${task.title}"`);
            showToast('success', `Scheduled task "${task.title}" is now in progress!`);
        }

        function openScheduledTaskModal() {
            if (!STATE.user) {
                showToast('error', 'Login to schedule tasks');
                return;
            }
            
            const dialog = document.createElement('div');
            dialog.className = 'modal-overlay visible';
            dialog.id = 'scheduled-task-dialog';
            
            const now = new Date();
            const defaultDate = new Date(now.getTime() + 24 * 60 * 60 * 1000); // Tomorrow
            const dateStr = defaultDate.toISOString().slice(0, 16);
            
            dialog.innerHTML = `
                <div class="modal" style="max-width: 500px;">
                    <div class="modal-header">
                        <h2 class="modal-title">📅 Schedule Task</h2>
                        <button class="modal-close" onclick="closeScheduledTaskDialog()">&times;</button>
                    </div>
                    <div class="modal-body">
                        <div class="form-group">
                            <label class="form-label">Title</label>
                            <input type="text" class="form-input" id="scheduled-title" placeholder="Task title">
                        </div>
                        <div class="form-group">
                            <label class="form-label">Description</label>
                            <textarea class="form-input" id="scheduled-description" rows="2" placeholder="Task description"></textarea>
                        </div>
                        <div class="form-group">
                            <label class="form-label">Scheduled For</label>
                            <input type="datetime-local" class="form-input" id="scheduled-datetime" value="${dateStr}">
                        </div>
                        <div class="form-group">
                            <label class="form-label">Priority</label>
                            <select class="form-input" id="scheduled-priority">
                                <option value="low">Low</option>
                                <option value="medium" selected>Medium</option>
                                <option value="high">High</option>
                            </select>
                        </div>
                    </div>
                    <div class="modal-footer">
                        <button class="btn btn-secondary" onclick="closeScheduledTaskDialog()">Cancel</button>
                        <button class="btn btn-primary" onclick="saveScheduledTask()">Schedule Task</button>
                    </div>
                </div>
            `;
            document.body.appendChild(dialog);
            document.getElementById('scheduled-title').focus();
        }

        function closeScheduledTaskDialog() {
            const dialog = document.getElementById('scheduled-task-dialog');
            if (dialog) dialog.remove();
        }

        function saveScheduledTask() {
            const title = document.getElementById('scheduled-title').value.trim();
            const description = document.getElementById('scheduled-description').value.trim();
            const datetime = document.getElementById('scheduled-datetime').value;
            const priority = document.getElementById('scheduled-priority').value;
            
            if (!title) {
                showToast('error', 'Title is required');
                return;
            }
            
            if (!datetime) {
                showToast('error', 'Please select a date and time');
                return;
            }
            
            const scheduledAt = new Date(datetime).toISOString();
            
            const newTask = {
                id: 'task_' + Date.now(),
                title,
                description,
                status: 'scheduled',
                scheduledAt,
                priority,
                project: 'system',
                tags: ['scheduled'],
                subtasks: [],
                createdAt: new Date().toISOString()
            };
            
            STATE.data.tasks.push(newTask);
            closeScheduledTaskDialog();
            renderScheduledTasks();
            autoSave(`Schedule task "${title}"`);
            showToast('success', `Task scheduled for ${new Date(scheduledAt).toLocaleString()}`);
        }

        // Check scheduled tasks every minute
        setInterval(() => {
            if (STATE.data) checkScheduledTasks();
        }, 60000);
        
        // Update scheduled task countdowns every 30 seconds
        setInterval(() => {
            if (STATE.data) renderScheduledTasks();
        }, 30000);
        
        // Update processing task timers every 30 seconds (for elapsed time display)
        setInterval(() => {
            if (STATE.data) {
                const processingTasks = STATE.data.tasks.filter(t => 
                    (t.processingStartedAt || t.processing) && t.status === 'in_progress'
                );
                if (processingTasks.length > 0) {
                    renderTasks();
                }
            }
        }, 30000);

        // === TASK 1: CRON DRAG & DROP ===
        let draggedCronId = null;
        
        function handleCronDragStart(event, cronId) {
            draggedCronId = cronId;
            event.target.classList.add('dragging');
            event.dataTransfer.effectAllowed = 'move';
            event.dataTransfer.setData('text/plain', 'cron:' + cronId);
        }
        
        function handleCronDragEnd(event) {
            event.target.classList.remove('dragging');
            draggedCronId = null;
            document.querySelectorAll('.column-tasks').forEach(col => {
                col.classList.remove('drag-over');
            });
        }
        
        function handleCronDragOver(event) {
            event.preventDefault();
            event.dataTransfer.dropEffect = 'move';
        }
        
        function handleCronDragLeave(event) {
            const rect = event.currentTarget.getBoundingClientRect();
            const x = event.clientX;
            const y = event.clientY;
            if (x < rect.left || x > rect.right || y < rect.top || y > rect.bottom) {
                event.currentTarget.classList.remove('drag-over');
            }
        }
        
        function handleCronDrop(event) {
            event.preventDefault();
            event.currentTarget.classList.remove('drag-over');
            // Crons dropped back on Recurring - do nothing
        }
        
        // Extended handleDrop for Cron drops
        const originalHandleDrop = handleDrop;
        handleDrop = function(event, newStatus) {
            event.preventDefault();
            const container = event.currentTarget;
            container.classList.remove('drag-over');
            
            const data = event.dataTransfer.getData('text/plain');
            
            // Check if it's a cron being dropped
            if (data.startsWith('cron:')) {
                const cronId = data.replace('cron:', '');
                const cron = STATE.crons?.find(c => c.id === cronId);
                
                if (!cron) return;
                
                if (newStatus === 'in_progress') {
                    // Execute cron via Gateway API
                    executeCronJob(cronId);
                } else if (newStatus === 'done') {
                    // Disable the cron
                    disableCronJob(cronId);
                } else {
                    showToast('info', 'Drop on "In Progress" to execute, "Done" to disable');
                }
                return;
            }
            
            // Regular task drop
            document.querySelectorAll('.task-card').forEach(card => {
                card.classList.remove('make-space-above', 'make-space-below');
            });

            if (!draggedTaskId || !STATE.user) return;

            const task = STATE.data.tasks.find(t => t.id === draggedTaskId);
            if (!task) return;

            const oldStatus = task.status;
            const statusChanged = task.status !== newStatus;
            
            // Check if this is a template-created task being moved to Done
            if (newStatus === 'done' && task.createdFromTemplate) {
                showTemplateExecutionDialog(draggedTaskId);
                draggedTaskId = null;
                return;
            }
            
            task.status = newStatus;

            // Set completedAt when moving to done
            if (newStatus === 'done') {
                task.completedAt = new Date().toISOString();
            } else if (oldStatus === 'done') {
                delete task.completedAt;
            }

            // Calculate new sortOrder based on drop position
            const priorityOrder = { high: 0, medium: 1, low: 2 };
            let tasksInColumn = STATE.data.tasks
                .filter(t => t.status === newStatus && t.id !== task.id)
                .sort((a, b) => {
                    const prioA = priorityOrder[a.priority] ?? 1;
                    const prioB = priorityOrder[b.priority] ?? 1;
                    if (prioA !== prioB) return prioA - prioB;
                    return (a.sortOrder ?? 999999) - (b.sortOrder ?? 999999);
                });

            // Find insert position
            let insertIdx = tasksInColumn.length;
            if (dropTargetInfo?.insertBeforeId) {
                const targetIdx = tasksInColumn.findIndex(t => t.id === dropTargetInfo.insertBeforeId);
                if (targetIdx >= 0) insertIdx = targetIdx;
            }

            // Insert task at position
            tasksInColumn.splice(insertIdx, 0, task);

            // Recalculate sortOrder for all tasks in this column
            let currentPriority = null;
            let orderCounter = 0;
            tasksInColumn.forEach(t => {
                if (t.priority !== currentPriority) {
                    currentPriority = t.priority;
                    orderCounter = 0;
                }
                t.sortOrder = orderCounter++;
            });

            STATE.data.lastUpdated = new Date().toISOString();

            if (statusChanged) {
                STATE.data.activities = STATE.data.activities || [];
                STATE.data.activities.unshift({
                    type: 'moved',
                    actor: STATE.user?.login || 'User',
                    task: task.title,
                    from: oldStatus,
                    to: newStatus,
                    time: 'just now'
                });
                renderActivity();
            }

            renderTasksSmooth(oldStatus, newStatus, task.id);

            const action = statusChanged
                ? `Move "${task.title}" → ${newStatus}`
                : `Reorder "${task.title}"`;
            autoSave(action);

            dropTargetInfo = null;
            lastDropTargetInfo = null;
        };
        
        async function executeCronJob(cronId) {
            const cron = STATE.crons?.find(c => c.id === cronId);
            if (!cron) return;
            
            const gatewayUrl = getGatewayUrl();
            
            if (!gatewayUrl) {
                // No gateway available - show CLI command
                showToast('info', `🚀 To execute "${cron.name}":`);
                setTimeout(() => {
                    showToast('info', `Run: openclaw cron run ${cronId}`, 8000);
                }, 500);
                // Copy command to clipboard
                navigator.clipboard?.writeText(`openclaw cron run ${cronId}`);
                return;
            }
            
            showToast('info', `🚀 Executing "${cron.name}"...`);
            
            try {
                await gatewayInvoke('cron', { action: 'run', jobId: cronId });
                showToast('success', `✓ Cron "${cron.name}" started`);
                pollCronStatus(cronId);
            } catch (e) {
                showToast('info', `Gateway error: ${e.message}. Run: openclaw cron run ${cronId}`, 8000);
                navigator.clipboard?.writeText(`openclaw cron run ${cronId}`);
            }
        }
        
        let cronPollingIntervals = {};
        
        function pollCronStatus(cronId) {
            // Poll every 2 seconds
            if (cronPollingIntervals[cronId]) {
                clearInterval(cronPollingIntervals[cronId]);
            }
            
            cronPollingIntervals[cronId] = setInterval(async () => {
                try {
                    if (!(await loadCronsFromGateway())) await loadCronsFromGitHub();
                    const cron = STATE.crons?.find(c => c.id === cronId);
                    
                    if (cron && cron.lastStatus === 'ok') {
                        clearInterval(cronPollingIntervals[cronId]);
                        delete cronPollingIntervals[cronId];
                        showToast('success', `✅ Cron "${cron.name}" completed`);
                        renderCrons();
                    }
                } catch (e) {
                    console.log('Polling error:', e);
                }
            }, 2000);
            
            // Stop polling after 5 minutes
            setTimeout(() => {
                if (cronPollingIntervals[cronId]) {
                    clearInterval(cronPollingIntervals[cronId]);
                    delete cronPollingIntervals[cronId];
                }
            }, 5 * 60 * 1000);
        }
        
        async function disableCronJob(cronId) {
            const cron = STATE.crons?.find(c => c.id === cronId);
            if (!cron) return;
            
            const gatewayUrl = getGatewayUrl();
            if (!gatewayUrl) {
                showToast('info', `Run: openclaw cron update ${cronId} --disabled`, 8000);
                navigator.clipboard?.writeText(`openclaw cron update ${cronId} --disabled`);
                return;
            }
            
            try {
                await gatewayInvoke('cron', { action: 'update', jobId: cronId, patch: { enabled: false } });
                cron.enabled = false;
                renderCrons();
                showToast('success', `Disabled cron "${cron.name}"`);
            } catch (e) {
                showToast('info', `Error: ${e.message}. Run: openclaw cron update ${cronId} --disabled`, 8000);
            }
        }

        // === TASK 2: CRON EDITOR ===
        function openCronDetail(cronId) {
            const cron = STATE.crons?.find(c => c.id === cronId);
            if (!cron) {
                showToast('error', 'Cron not found');
                return;
            }
            
            const dialog = document.createElement('div');
            dialog.className = 'modal-overlay visible';
            dialog.id = 'cron-editor-dialog';
            dialog.innerHTML = `
                <div class="modal" style="max-width: 550px;">
                    <div class="modal-header">
                        <h2 class="modal-title">🔄 Edit Cron Job</h2>
                        <button class="modal-close" onclick="closeCronEditor()">&times;</button>
                    </div>
                    <div class="modal-body">
                        <div class="form-group">
                            <label class="form-label">Name</label>
                            <input type="text" class="form-input" id="cron-name" value="${escapeHtml(cron.name)}">
                        </div>
                        <div class="form-group">
                            <label class="form-label">Prompt / Command</label>
                            <textarea class="form-input" id="cron-prompt" rows="4" placeholder="What should this cron do?">${escapeHtml(cron.prompt || '')}</textarea>
                        </div>
                        <div class="form-group">
                            <label class="form-label">Schedule (Cron Expression)</label>
                            <input type="text" class="form-input" id="cron-schedule" value="${cron.schedule}" placeholder="0 8 * * *">
                            <div class="form-hint" id="cron-schedule-hint">
                                Human readable: <strong>${cron.scheduleHuman || 'Unknown'}</strong>
                            </div>
                            <div id="cron-validation-error" style="color: var(--accent-red); font-size: 0.8rem; margin-top: 0.25rem; display: none;"></div>
                        </div>
                        <div class="form-group">
                            <label class="form-label">Timezone</label>
                            <select class="form-input" id="cron-timezone">
                                <option value="Europe/Berlin" ${cron.timezone === 'Europe/Berlin' ? 'selected' : ''}>Europe/Berlin</option>
                                <option value="UTC" ${cron.timezone === 'UTC' ? 'selected' : ''}>UTC</option>
                                <option value="America/New_York" ${cron.timezone === 'America/New_York' ? 'selected' : ''}>America/New_York</option>
                                <option value="America/Los_Angeles" ${cron.timezone === 'America/Los_Angeles' ? 'selected' : ''}>America/Los_Angeles</option>
                                <option value="Asia/Tokyo" ${cron.timezone === 'Asia/Tokyo' ? 'selected' : ''}>Asia/Tokyo</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label style="display: flex; align-items: center; gap: 0.5rem; cursor: pointer;">
                                <input type="checkbox" id="cron-enabled" ${cron.enabled ? 'checked' : ''}>
                                <span>Enabled</span>
                            </label>
                        </div>
                        <div class="form-group" style="background: var(--bg-secondary); padding: 1rem; border-radius: 8px;">
                            <label class="form-label" style="margin-bottom: 0.5rem;">📅 Next 5 Runs</label>
                            <div id="cron-next-runs" style="font-size: 0.85rem; color: var(--text-secondary);">
                                ${generateNextRuns(cron.schedule, cron.timezone)}
                            </div>
                        </div>
                    </div>
                    <div class="modal-footer">
                        <button class="btn btn-secondary" style="margin-right: auto;" onclick="convertCronToTask('${cronId}')">📋 As Task</button>
                        <button class="btn btn-secondary" onclick="closeCronEditor()">Cancel</button>
                        <button class="btn btn-primary" onclick="saveCronChanges('${cronId}')">Save Changes</button>
                    </div>
                </div>
            `;
            document.body.appendChild(dialog);
            
            // Add schedule validation on input
            document.getElementById('cron-schedule').addEventListener('input', function() {
                validateCronSchedule(this.value);
            });
        }
        
        function escapeHtml(text) {
            if (!text) return '';
            return text.replace(/&/g, '&amp;')
                       .replace(/</g, '&lt;')
                       .replace(/>/g, '&gt;')
                       .replace(/"/g, '&quot;');
        }
        
        function validateCronSchedule(schedule) {
            const errorEl = document.getElementById('cron-validation-error');
            const hintEl = document.getElementById('cron-schedule-hint');
            const nextRunsEl = document.getElementById('cron-next-runs');
            
            // Simple cron validation (5 fields)
            const parts = schedule.trim().split(/\s+/);
            if (parts.length !== 5) {
                errorEl.textContent = 'Cron expression must have 5 fields (minute hour day month weekday)';
                errorEl.style.display = 'block';
                return false;
            }
            
            // Validate each field
            const ranges = [
                { min: 0, max: 59, name: 'minute' },
                { min: 0, max: 23, name: 'hour' },
                { min: 1, max: 31, name: 'day' },
                { min: 1, max: 12, name: 'month' },
                { min: 0, max: 7, name: 'weekday' }
            ];
            
            for (let i = 0; i < 5; i++) {
                if (!isValidCronField(parts[i], ranges[i])) {
                    errorEl.textContent = `Invalid ${ranges[i].name} field: ${parts[i]}`;
                    errorEl.style.display = 'block';
                    return false;
                }
            }
            
            errorEl.style.display = 'none';
            const humanReadable = cronToHuman(schedule);
            hintEl.innerHTML = `Human readable: <strong>${humanReadable}</strong>`;
            nextRunsEl.innerHTML = generateNextRuns(schedule, document.getElementById('cron-timezone')?.value || 'Europe/Berlin');
            return true;
        }
        
        function isValidCronField(field, range) {
            if (field === '*') return true;
            if (field.includes('/')) {
                const [base, step] = field.split('/');
                if (base !== '*' && !isValidCronField(base, range)) return false;
                const stepNum = parseInt(step);
                return !isNaN(stepNum) && stepNum > 0;
            }
            if (field.includes('-')) {
                const [start, end] = field.split('-').map(Number);
                return !isNaN(start) && !isNaN(end) && start >= range.min && end <= range.max && start <= end;
            }
            if (field.includes(',')) {
                return field.split(',').every(f => isValidCronField(f.trim(), range));
            }
            const num = parseInt(field);
            return !isNaN(num) && num >= range.min && num <= range.max;
        }
        
        function cronToHuman(schedule) {
            const parts = schedule.trim().split(/\s+/);
            if (parts.length !== 5) return schedule;
            
            const [minute, hour, day, month, weekday] = parts;
            
            // Simple patterns
            if (minute !== '*' && hour !== '*' && day === '*' && month === '*' && weekday === '*') {
                return `Daily at ${hour.padStart(2, '0')}:${minute.padStart(2, '0')}`;
            }
            if (minute !== '*' && hour !== '*' && day === '*' && month === '*' && weekday !== '*') {
                const days = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
                const dayName = days[parseInt(weekday)] || weekday;
                return `${dayName} at ${hour.padStart(2, '0')}:${minute.padStart(2, '0')}`;
            }
            if (minute === '0' && hour === '*' && day === '*' && month === '*' && weekday === '*') {
                return 'Every hour';
            }
            if (minute.includes('/')) {
                const interval = minute.split('/')[1];
                return `Every ${interval} minutes`;
            }
            
            return schedule;
        }
        
        function generateNextRuns(schedule, timezone) {
            try {
                // Simple next run calculation (approximate)
                const runs = [];
                const now = new Date();
                let checkDate = new Date(now);
                
                const parts = schedule.trim().split(/\s+/);
                if (parts.length !== 5) return 'Invalid schedule';
                
                const [cronMin, cronHour, cronDay, cronMonth, cronWeekday] = parts;
                
                for (let i = 0; i < 100 && runs.length < 5; i++) {
                    checkDate = new Date(checkDate.getTime() + (i === 0 ? 60000 : 60000));
                    
                    const min = checkDate.getMinutes();
                    const hour = checkDate.getHours();
                    const day = checkDate.getDate();
                    const month = checkDate.getMonth() + 1;
                    const weekday = checkDate.getDay();
                    
                    if (matchesCronField(cronMin, min) &&
                        matchesCronField(cronHour, hour) &&
                        matchesCronField(cronDay, day) &&
                        matchesCronField(cronMonth, month) &&
                        matchesCronField(cronWeekday, weekday)) {
                        runs.push(checkDate.toLocaleString('de-DE', { 
                            weekday: 'short', 
                            day: '2-digit', 
                            month: '2-digit', 
                            hour: '2-digit', 
                            minute: '2-digit' 
                        }));
                        // Skip to next minute
                        checkDate = new Date(checkDate.getTime() + 60000);
                    }
                    
                    // Skip forward more aggressively for daily/weekly jobs
                    if (cronMin !== '*' && cronHour !== '*') {
                        checkDate = new Date(checkDate.getTime() + 3600000); // Skip 1 hour
                    }
                }
                
                return runs.length > 0 ? runs.map(r => `• ${r}`).join('<br>') : 'Could not calculate next runs';
            } catch (e) {
                return 'Error calculating runs';
            }
        }
        
        function matchesCronField(field, value) {
            if (field === '*') return true;
            if (field.includes('/')) {
                const [base, step] = field.split('/');
                const stepNum = parseInt(step);
                if (base === '*') return value % stepNum === 0;
                return false; // Simplified
            }
            if (field.includes(',')) {
                return field.split(',').some(f => matchesCronField(f.trim(), value));
            }
            if (field.includes('-')) {
                const [start, end] = field.split('-').map(Number);
                return value >= start && value <= end;
            }
            return parseInt(field) === value;
        }
        
        function closeCronEditor() {
            const dialog = document.getElementById('cron-editor-dialog');
            if (dialog) dialog.remove();
        }
        
        async function saveCronChanges(cronId) {
            const name = document.getElementById('cron-name').value.trim();
            const prompt = document.getElementById('cron-prompt').value.trim();
            const schedule = document.getElementById('cron-schedule').value.trim();
            const timezone = document.getElementById('cron-timezone').value;
            const enabled = document.getElementById('cron-enabled').checked;
            
            if (!name) {
                showToast('error', 'Name is required');
                return;
            }
            
            if (!validateCronSchedule(schedule)) {
                showToast('error', 'Invalid cron schedule');
                return;
            }
            
            const gatewayUrl = getGatewayUrl();
            if (!gatewayUrl) {
                // Save locally and show CLI command
                const cron = STATE.crons?.find(c => c.id === cronId);
                if (cron) {
                    cron.name = name;
                    cron.prompt = prompt;
                    cron.schedule = schedule;
                    cron.scheduleHuman = cronToHuman(schedule);
                    cron.timezone = timezone;
                    cron.enabled = enabled;
                }
                closeCronEditor();
                renderCrons();
                showToast('info', 'Gateway not available. Changes saved locally only.');
                return;
            }
            
            try {
                await gatewayInvoke('cron', { 
                    action: 'update', 
                    jobId: cronId, 
                    patch: { name, schedule: { kind: 'cron', expr: schedule, tz: timezone }, enabled } 
                });
                const cron = STATE.crons?.find(c => c.id === cronId);
                if (cron) {
                    cron.name = name;
                    cron.prompt = prompt;
                    cron.schedule = schedule;
                    cron.scheduleHuman = cronToHuman(schedule);
                    cron.timezone = timezone;
                    cron.enabled = enabled;
                }
                closeCronEditor();
                renderCrons();
                showToast('success', `Cron "${name}" updated`);
            } catch (e) {
                showToast('info', `Error: ${e.message}. Changes saved locally only.`);
                const cron = STATE.crons?.find(c => c.id === cronId);
                if (cron) {
                    cron.name = name;
                    cron.prompt = prompt;
                    cron.schedule = schedule;
                    cron.scheduleHuman = cronToHuman(schedule);
                    cron.timezone = timezone;
                    cron.enabled = enabled;
                }
                closeCronEditor();
                renderCrons();
            }
        }

        // === TASK 3: TASK → CRON ===
        function openTaskToCronWizard(taskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task) return;
            
            const dialog = document.createElement('div');
            dialog.className = 'modal-overlay visible';
            dialog.id = 'task-to-cron-wizard';
            dialog.innerHTML = `
                <div class="modal" style="max-width: 500px;">
                    <div class="modal-header">
                        <h2 class="modal-title">⏰ Convert to Cron</h2>
                        <button class="modal-close" onclick="closeTaskToCronWizard()">&times;</button>
                    </div>
                    <div class="modal-body">
                        <div class="steps" style="margin-bottom: 1rem;">
                            <div class="step">
                                <span class="step-number">1</span>
                                <div class="step-content">
                                    <div class="step-title">Choose Schedule Type</div>
                                </div>
                            </div>
                        </div>
                        
                        <div id="wizard-step-1">
                            <div style="display: grid; gap: 0.5rem;">
                                <button class="btn btn-secondary" style="justify-content: flex-start;" onclick="setScheduleType('daily')">
                                    📅 Daily
                                </button>
                                <button class="btn btn-secondary" style="justify-content: flex-start;" onclick="setScheduleType('weekly')">
                                    📆 Weekly
                                </button>
                                <button class="btn btn-secondary" style="justify-content: flex-start;" onclick="setScheduleType('monthly')">
                                    🗓️ Monthly
                                </button>
                                <button class="btn btn-secondary" style="justify-content: flex-start;" onclick="setScheduleType('custom')">
                                    ⚙️ Custom Cron Expression
                                </button>
                            </div>
                        </div>
                        
                        <div id="wizard-step-2" style="display: none;">
                            <div class="form-group">
                                <label class="form-label">Time</label>
                                <input type="time" class="form-input" id="wizard-time" value="08:00">
                            </div>
                            <div class="form-group" id="wizard-weekday-group" style="display: none;">
                                <label class="form-label">Day of Week</label>
                                <select class="form-input" id="wizard-weekday">
                                    <option value="1">Monday</option>
                                    <option value="2">Tuesday</option>
                                    <option value="3">Wednesday</option>
                                    <option value="4">Thursday</option>
                                    <option value="5">Friday</option>
                                    <option value="6">Saturday</option>
                                    <option value="0">Sunday</option>
                                </select>
                            </div>
                            <div class="form-group" id="wizard-monthday-group" style="display: none;">
                                <label class="form-label">Day of Month</label>
                                <input type="number" class="form-input" id="wizard-monthday" min="1" max="31" value="1">
                            </div>
                            <div class="form-group" id="wizard-custom-group" style="display: none;">
                                <label class="form-label">Cron Expression</label>
                                <input type="text" class="form-input" id="wizard-custom-cron" placeholder="0 8 * * *">
                            </div>
                        </div>
                        
                        <div id="wizard-step-3" style="display: none;">
                            <div class="form-group">
                                <label class="form-label">Cron Name</label>
                                <input type="text" class="form-input" id="cron-wizard-title" value="${task.title}">
                            </div>
                            <div style="background: var(--bg-secondary); padding: 1rem; border-radius: 8px;">
                                <strong>Summary:</strong>
                                <div id="wizard-summary" style="margin-top: 0.5rem; color: var(--text-secondary);"></div>
                            </div>
                        </div>
                    </div>
                    <div class="modal-footer">
                        <button class="btn btn-secondary" id="wizard-back" onclick="wizardBack()" style="display: none;">Back</button>
                        <button class="btn btn-secondary" onclick="closeTaskToCronWizard()">Cancel</button>
                        <button class="btn btn-primary" id="wizard-next" onclick="wizardNext('${taskId}')" style="display: none;">Next</button>
                        <button class="btn btn-primary" id="wizard-create" onclick="createCronFromTask('${taskId}')" style="display: none;">Create Cron</button>
                    </div>
                </div>
            `;
            document.body.appendChild(dialog);
            
            window.wizardState = { step: 1, type: null, taskId };
        }
        
        function setScheduleType(type) {
            window.wizardState.type = type;
            document.getElementById('wizard-step-1').style.display = 'none';
            document.getElementById('wizard-step-2').style.display = 'block';
            document.getElementById('wizard-back').style.display = 'inline-flex';
            document.getElementById('wizard-next').style.display = 'inline-flex';
            
            // Show relevant fields
            document.getElementById('wizard-weekday-group').style.display = type === 'weekly' ? 'block' : 'none';
            document.getElementById('wizard-monthday-group').style.display = type === 'monthly' ? 'block' : 'none';
            document.getElementById('wizard-custom-group').style.display = type === 'custom' ? 'block' : 'none';
            
            window.wizardState.step = 2;
        }
        
        function wizardBack() {
            if (window.wizardState.step === 2) {
                document.getElementById('wizard-step-2').style.display = 'none';
                document.getElementById('wizard-step-1').style.display = 'block';
                document.getElementById('wizard-back').style.display = 'none';
                document.getElementById('wizard-next').style.display = 'none';
                window.wizardState.step = 1;
            } else if (window.wizardState.step === 3) {
                document.getElementById('wizard-step-3').style.display = 'none';
                document.getElementById('wizard-step-2').style.display = 'block';
                document.getElementById('wizard-next').style.display = 'inline-flex';
                document.getElementById('wizard-create').style.display = 'none';
                window.wizardState.step = 2;
            }
        }
        
        function wizardNext(taskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            const type = window.wizardState.type;
            const time = document.getElementById('wizard-time').value;
            const [hour, minute] = time.split(':');
            
            let schedule;
            let scheduleDesc;
            
            if (type === 'daily') {
                schedule = `${minute} ${hour} * * *`;
                scheduleDesc = `Daily at ${time}`;
            } else if (type === 'weekly') {
                const weekday = document.getElementById('wizard-weekday').value;
                const dayNames = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
                schedule = `${minute} ${hour} * * ${weekday}`;
                scheduleDesc = `Every ${dayNames[parseInt(weekday)]} at ${time}`;
            } else if (type === 'monthly') {
                const monthday = document.getElementById('wizard-monthday').value;
                schedule = `${minute} ${hour} ${monthday} * *`;
                scheduleDesc = `Monthly on day ${monthday} at ${time}`;
            } else {
                schedule = document.getElementById('wizard-custom-cron').value;
                scheduleDesc = schedule;
            }
            
            window.wizardState.schedule = schedule;
            window.wizardState.scheduleDesc = scheduleDesc;
            
            // Build prompt from task
            let prompt = task.description || task.title;
            if (task.subtasks && task.subtasks.length > 0) {
                prompt += '\n\nSubtasks:\n' + task.subtasks.map(s => `- ${s.title}`).join('\n');
            }
            window.wizardState.prompt = prompt;
            
            // Show summary
            document.getElementById('wizard-step-2').style.display = 'none';
            document.getElementById('wizard-step-3').style.display = 'block';
            document.getElementById('wizard-next').style.display = 'none';
            document.getElementById('wizard-create').style.display = 'inline-flex';
            
            document.getElementById('wizard-summary').innerHTML = `
                <strong>Name:</strong> ${task.title}<br>
                <strong>Schedule:</strong> ${scheduleDesc}<br>
                <strong>Cron:</strong> <code>${schedule}</code><br>
                <strong>Original task will be archived.</strong>
            `;
            
            window.wizardState.step = 3;
        }
        
        async function createCronFromTask(taskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task) return;
            
            // Read current values from wizard inputs (not stored state)
            const titleInput = document.getElementById('cron-wizard-title');
            const cronTitle = titleInput ? titleInput.value.trim() : task.title;
            const { schedule, scheduleDesc, prompt } = window.wizardState;
            const gatewayUrl = getGatewayUrl();
            
            // Helper to create cron locally and save to GitHub
            async function createLocalCron() {
                const newCron = {
                    id: crypto.randomUUID ? crypto.randomUUID() : 'cron_' + Date.now(),
                    name: cronTitle,
                    prompt: prompt,
                    schedule: schedule,
                    scheduleHuman: scheduleDesc,
                    timezone: 'Europe/Berlin',
                    enabled: true,
                    pending: true, // Mark as pending - needs Gateway sync
                    createdAt: new Date().toISOString()
                };
                
                STATE.crons = STATE.crons || [];
                STATE.crons.push(newCron);
                
                // Archive original task
                task.archived = true;
                task.archivedAt = new Date().toISOString();
                task.archivedReason = 'Converted to cron: ' + newCron.id;
                
                // Save crons to GitHub
                const cronsSaved = await saveCronsToGitHub(`Add cron "${cronTitle}" (pending Gateway sync)`);
                
                closeTaskToCronWizard();
                renderCrons();
                renderTasks();
                autoSave(`Convert task "${task.title}" to cron`);
                
                if (cronsSaved) {
                    showToast('success', `✓ Cron "${cronTitle}" saved (will activate on next sync)`);
                } else {
                    showToast('warning', `Cron created locally but failed to save to GitHub`);
                }
                return true;
            }
            
            if (!gatewayUrl) {
                // No Gateway available - save locally to GitHub
                await createLocalCron();
                return;
            }
            
            try {
                const result = await gatewayInvoke('cron', {
                    action: 'add',
                    job: {
                        name: cronTitle,
                        schedule: { kind: 'cron', expr: schedule, tz: 'Europe/Berlin' },
                        sessionTarget: 'main',
                        payload: { kind: 'systemEvent', text: prompt },
                        enabled: true
                    }
                });
                const newCron = extractInvokeData(result);
                STATE.crons = STATE.crons || [];
                STATE.crons.push(newCron.job || newCron);
                
                // Archive original task
                task.archived = true;
                task.archivedAt = new Date().toISOString();
                task.archivedReason = 'Converted to cron: ' + (newCron.id || newCron.job?.id);
                
                closeTaskToCronWizard();
                renderCrons();
                renderTasks();
                autoSave(`Convert task "${task.title}" to cron`);
                showToast('success', `Created cron "${cronTitle}"`);
            } catch (e) {
                // Gateway not reachable - fallback to local save
                await createLocalCron();
            }
        }
        
        function closeTaskToCronWizard() {
            const dialog = document.getElementById('task-to-cron-wizard');
            if (dialog) dialog.remove();
            delete window.wizardState;
        }

        // === TASK 4: CRON → TASK ===
        function convertCronToTask(cronId) {
            const cron = STATE.crons?.find(c => c.id === cronId);
            if (!cron) return;
            
            const dialog = document.createElement('div');
            dialog.className = 'modal-overlay visible';
            dialog.id = 'cron-to-task-dialog';
            dialog.innerHTML = `
                <div class="modal" style="max-width: 400px;">
                    <div class="modal-header">
                        <h2 class="modal-title">📋 Convert to Task</h2>
                        <button class="modal-close" onclick="closeCronToTaskDialog()">&times;</button>
                    </div>
                    <div class="modal-body">
                        <p style="margin-bottom: 1rem;">Create a task from cron "${cron.name}"?</p>
                        <div style="background: var(--bg-secondary); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
                            <strong>Task will include:</strong>
                            <div style="color: var(--text-secondary); margin-top: 0.5rem;">
                                Schedule: ${cron.scheduleHuman || cron.schedule}<br>
                                ${cron.prompt ? `Prompt: ${cron.prompt.substring(0, 100)}${cron.prompt.length > 100 ? '...' : ''}` : ''}
                            </div>
                        </div>
                        <div class="form-group">
                            <label class="form-label">What to do with the cron?</label>
                            <select class="form-input" id="cron-action-select">
                                <option value="disable">Disable cron</option>
                                <option value="delete">Delete cron</option>
                                <option value="keep">Keep cron active</option>
                            </select>
                        </div>
                    </div>
                    <div class="modal-footer">
                        <button class="btn btn-secondary" onclick="closeCronToTaskDialog()">Cancel</button>
                        <button class="btn btn-primary" onclick="executeConvertCronToTask('${cronId}')">Create Task</button>
                    </div>
                </div>
            `;
            document.body.appendChild(dialog);
        }
        
        function closeCronToTaskDialog() {
            const dialog = document.getElementById('cron-to-task-dialog');
            if (dialog) dialog.remove();
        }
        
        async function executeConvertCronToTask(cronId) {
            const cron = STATE.crons?.find(c => c.id === cronId);
            if (!cron) return;
            
            const action = document.getElementById('cron-action-select').value;
            
            // Create task
            const newTask = {
                id: 'task_' + Date.now(),
                title: cron.name,
                description: `Schedule: ${cron.scheduleHuman || cron.schedule}\n\n${cron.prompt || ''}`,
                status: 'backlog',
                project: 'system',
                tags: ['from-cron'],
                subtasks: [],
                priority: 'medium',
                createdAt: new Date().toISOString(),
                createdFromCron: cronId
            };
            
            STATE.data.tasks.push(newTask);
            
            // Handle cron action
            if (action === 'disable') {
                await disableCronJob(cronId);
            } else if (action === 'delete') {
                const gatewayUrl = getGatewayUrl();
                if (gatewayUrl) {
                    try {
                        await gatewayInvoke('cron', { action: 'remove', jobId: cronId });
                        STATE.crons = STATE.crons.filter(c => c.id !== cronId);
                    } catch (e) {
                        showToast('info', `Run: openclaw cron remove ${cronId}`, 8000);
                    }
                } else {
                    showToast('info', `Run: openclaw cron remove ${cronId}`, 8000);
                    navigator.clipboard?.writeText(`openclaw cron remove ${cronId}`);
                }
            }
            
            closeCronToTaskDialog();
            closeCronEditor();
            renderCrons();
            renderTasks();
            autoSave(`Create task from cron "${cron.name}"`);
            showToast('success', `Created task "${cron.name}"`);
        }

        // === COLLABORATORS / PEOPLE ===
        let collaboratorsLoaded = false;

        async function loadCollaborators() {
            if (collaboratorsLoaded) return;

            const container = document.getElementById('collaborators-container');
            const statsContainer = document.getElementById('people-stats');

            // Show loading
            container.innerHTML = `
                <div class="people-loading">
                    <div class="spinner"></div>
                    <p>Loading collaborators...</p>
                </div>
            `;

            const token = STATE.token || localStorage.getItem('github_token');

            if (!token) {
                container.innerHTML = `
                    <div class="people-empty">
                        <div class="people-empty-icon">🔒</div>
                        <p>Connect to GitHub to see team members</p>
                    </div>
                `;
                return;
            }

            try {
                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/collaborators`,
                    {
                        headers: {
                            'Authorization': `token ${token}`,
                            'Accept': 'application/vnd.github.v3+json'
                        }
                    }
                );

                if (!response.ok) {
                    throw new Error(`GitHub API error: ${response.status}`);
                }

                const collaborators = await response.json();
                collaboratorsLoaded = true;

                if (collaborators.length === 0) {
                    container.innerHTML = `
                        <div class="people-empty">
                            <div class="people-empty-icon">👤</div>
                            <p>No collaborators found</p>
                        </div>
                    `;
                    return;
                }

                // Count by role
                const roleCounts = { admin: 0, maintain: 0, write: 0, triage: 0, read: 0 };
                collaborators.forEach(c => {
                    const role = c.role_name?.toLowerCase() || 'read';
                    if (roleCounts[role] !== undefined) roleCounts[role]++;
                });

                // Render stats
                statsContainer.innerHTML = `
                    <div class="people-stat"><strong>${collaborators.length}</strong> members</div>
                    ${roleCounts.admin > 0 ? `<div class="people-stat"><strong>${roleCounts.admin}</strong> admins</div>` : ''}
                `;

                // Render collaborator cards
                const cardsHtml = collaborators.map(c => {
                    const role = c.role_name?.toLowerCase() || 'read';
                    const roleLabel = role.charAt(0).toUpperCase() + role.slice(1);
                    const roleIcon = {
                        admin: '👑',
                        maintain: '🔧',
                        write: '✏️',
                        triage: '📋',
                        read: '👁️'
                    }[role] || '👤';

                    return `
                        <div class="collaborator-card">
                            <img class="collaborator-avatar" src="${c.avatar_url}" alt="${c.login}" loading="lazy">
                            <div class="collaborator-info">
                                <div class="collaborator-name">${c.login}</div>
                                <div class="collaborator-username">
                                    <a href="${c.html_url}" target="_blank" rel="noopener">@${c.login}</a>
                                </div>
                                <span class="collaborator-role role-${role}">${roleIcon} ${roleLabel}</span>
                            </div>
                        </div>
                    `;
                }).join('');

                container.innerHTML = `<div class="collaborators-grid">${cardsHtml}</div>`;

            } catch (error) {
                console.error('Failed to load collaborators:', error);
                container.innerHTML = `
                    <div class="people-empty">
                        <div class="people-empty-icon">⚠️</div>
                        <p>Failed to load collaborators</p>
                        <p style="font-size: 0.875rem; margin-top: 0.5rem;">${error.message}</p>
                    </div>
                `;
            }
        }

        // Extend switchView to load collaborators when People tab is selected
        const originalSwitchView = switchView;
        switchView = function(viewName) {
            originalSwitchView(viewName);
            if (viewName === 'people') {
                loadCollaborators();
            }
        };

        // === INIT ===
        document.addEventListener('DOMContentLoaded', async () => {
            // Restore activity sidebar state
            if (localStorage.getItem('activity-collapsed') === 'true') {
                const sidebar = document.getElementById('activity-sidebar');
                const icon = document.getElementById('activity-toggle-icon');
                const reopen = document.getElementById('activity-reopen');
                if (sidebar) sidebar.classList.add('collapsed');
                if (icon) icon.textContent = '☰';
                if (reopen) reopen.style.display = 'flex';
            }
            // Auth is now handled by checkAuth() in the login script below
        });

        // Pause polling when tab not visible
        document.addEventListener('visibilitychange', () => {
            if (!document.hidden && STATE.token) {
                pollForUpdates();
            }
        });

        // Auto-refresh crons data every 5 minutes for live status updates
        let cronRefreshInterval = null;
        let cronRenderInterval = null;
        
        function startCronAutoRefresh() {
            if (cronRefreshInterval) clearInterval(cronRefreshInterval);
            if (cronRenderInterval) clearInterval(cronRenderInterval);
            
            // Re-render crons every 30 seconds to update running status
            cronRenderInterval = setInterval(() => {
                if (!document.hidden && STATE.crons && STATE.crons.length > 0) {
                    renderCrons();
                }
            }, 30 * 1000); // 30 seconds
            
            // Fetch fresh data from GitHub every 5 minutes
            cronRefreshInterval = setInterval(async () => {
                if (!document.hidden && STATE.token) {
                    try {
                        if (!(await loadCronsFromGateway())) await loadCronsFromGitHub();
                        renderCrons();
                    } catch (e) {
                        console.warn('Auto-refresh crons failed:', e);
                    }
                }
            }, 5 * 60 * 1000); // 5 minutes
        }
        
        // Start auto-refresh after page loads
        setTimeout(startCronAutoRefresh, 10000); // Start 10s after load

        // === VERSION CHECK FUNCTIONS ===
        async function checkForUpdates() {
            try {
                // Add cache-busting to force fresh fetch
                const response = await fetch(`${VERSION_FILE}?t=${Date.now()}`, {
                    cache: 'no-store'
                });
                
                if (!response.ok) return;
                
                const versionData = await response.json();
                
                // First load - store current version
                if (currentVersion === null) {
                    currentVersion = versionData.buildHash;
                    console.log('[Version] Current build:', currentVersion);
                    return;
                }
                
                // Check if version changed
                if (versionData.buildHash !== currentVersion) {
                    console.log('[Version] New version detected:', versionData.buildHash);
                    showVersionBanner();
                }
            } catch (error) {
                console.log('[Version] Check failed:', error.message);
            }
        }

        function showVersionBanner() {
            const banner = document.getElementById('version-banner');
            if (banner) {
                banner.classList.add('visible');
            }
        }

        function dismissVersionBanner() {
            const banner = document.getElementById('version-banner');
            if (banner) {
                banner.classList.remove('visible');
            }
            // Stop checking for this session (user dismissed)
            if (versionCheckInterval) {
                clearInterval(versionCheckInterval);
                versionCheckInterval = null;
            }
        }

        function reloadPage() {
            // Force hard reload to get new version
            window.location.reload(true);
        }

        function startVersionCheck() {
            // Initial check
            checkForUpdates();
            
            // Periodic check
            versionCheckInterval = setInterval(checkForUpdates, VERSION_CHECK_INTERVAL);
            
            // Also check when tab becomes visible again
            document.addEventListener('visibilitychange', () => {
                if (document.visibilityState === 'visible') {
                    checkForUpdates();
                }
            });
        }

        // Start version check after page loads
        setTimeout(startVersionCheck, 5000);

        // Warn before leaving with unsaved changes
        window.addEventListener('beforeunload', (e) => {
            if (STATE.hasUnsavedChanges) {
                e.preventDefault();
                e.returnValue = '';
            }
        });
    </script>

    </div><!-- End Dashboard -->

    <script>
        // === LOGIN/AUTH GATE ===
        async function checkAuth() {
            // Check both old and new token keys, migrate if needed
            let token = localStorage.getItem('gh_token');
            if (!token) {
                const oldToken = localStorage.getItem('github_token');
                if (oldToken) {
                    // Migrate old token to new key
                    localStorage.setItem('gh_token', oldToken);
                    localStorage.removeItem('github_token');
                    localStorage.removeItem('github_user'); // Clean up old user data
                    token = oldToken;
                    console.log('Migrated token from github_token to gh_token');
                }
            }

            if (!token) {
                showLoginScreen();
                return;
            }

            // Validate token
            try {
                const response = await fetch('https://api.github.com/user', {
                    headers: { 'Authorization': `token ${token}` }
                });

                if (response.ok) {
                    const user = await response.json();
                    STATE.token = token;
                    STATE.user = user;
                    showDashboard();
                    await loadTasksFromGitHub();
                    if (!(await loadCronsFromGateway())) await loadCronsFromGitHub();
                } else {
                    localStorage.removeItem('gh_token');
                    showLoginScreen();
                }
            } catch (e) {
                console.error('Auth check failed:', e);
                showLoginScreen();
            }
        }

        function showLoginScreen() {
            document.getElementById('login-screen').style.display = 'flex';
            document.getElementById('dashboard').style.display = 'none';
        }

        function showDashboard() {
            document.getElementById('login-screen').style.display = 'none';
            document.getElementById('dashboard').style.display = 'block';

            // Update UI with user info
            if (STATE.user) {
                document.getElementById('btn-connect').style.display = 'none';
                document.getElementById('user-profile').style.display = 'flex';
                document.getElementById('user-avatar').src = STATE.user.avatar_url;
                document.getElementById('user-name').textContent = STATE.user.login;
            }
        }

        async function handleLogin() {
            const tokenInput = document.getElementById('login-token-input');
            const token = tokenInput.value.trim();
            const errorDiv = document.getElementById('login-error');
            const loadingDiv = document.getElementById('login-loading');
            const btn = document.getElementById('login-btn');

            if (!token) {
                errorDiv.textContent = 'Please enter a token';
                errorDiv.style.display = 'block';
                return;
            }

            // Show loading
            errorDiv.style.display = 'none';
            loadingDiv.style.display = 'flex';
            btn.disabled = true;

            try {
                const response = await fetch('https://api.github.com/user', {
                    headers: { 'Authorization': `token ${token}` }
                });

                if (response.ok) {
                    const user = await response.json();
                    localStorage.setItem('gh_token', token);
                    STATE.token = token;
                    STATE.user = user;
                    showDashboard();
                    await loadTasksFromGitHub();
                    if (!(await loadCronsFromGateway())) await loadCronsFromGitHub();
                } else {
                    errorDiv.textContent = 'Invalid token. Please check and try again.';
                    errorDiv.style.display = 'block';
                }
            } catch (e) {
                errorDiv.textContent = 'Connection error. Please try again.';
                errorDiv.style.display = 'block';
            } finally {
                loadingDiv.style.display = 'none';
                btn.disabled = false;
            }
        }

        // Handle Enter key on login input
        document.getElementById('login-token-input').addEventListener('keydown', (e) => {
            if (e.key === 'Enter') handleLogin();
        });

        // Check auth on page load
        checkAuth();
    </script>
</body>
</html>
<!-- test Wed Jan 28 19:46:49 CET 2026 -->
<!-- webhook test 19:54:54 -->
<!-- test 19:55:37 -->
<!-- final test 19:56:16 -->
<!-- ctx debug 19:56:50 -->
<!-- real push test 20:18:59 -->
<!-- FINAL TEST 20:20:41 -->
```

### assets/scripts/mc-update.sh

```shell
#!/bin/bash
# Mission Control Task Update Script
# Usage: mc-update.sh <command> <task_id> [args...]
#
# Commands:
#   status <task_id> <new_status>       - Update task status (backlog, in_progress, review, done)
#   subtask <task_id> <subtask_id> done - Mark subtask as done
#   comment <task_id> "comment text"    - Add comment to task
#   add-subtask <task_id> "title"       - Add new subtask
#   complete <task_id> "summary"        - Move to review + add completion comment
#   start <task_id>                     - Mark task as being processed (prevents duplicate processing)

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(dirname "$SCRIPT_DIR")"
export TASKS_FILE="$REPO_DIR/data/tasks.json"

cd "$REPO_DIR"

# Sanitize input: reject arguments containing characters that could break
# Python string literals or shell commands.
sanitize_input() {
    local val="$1"
    local name="$2"
    # Block backticks and $ to prevent shell/string injection
    if [[ "$val" =~ [\`\$] ]]; then
        echo "✗ Invalid characters in $name" >&2
        exit 1
    fi
}

case "$1" in
    status)
        TASK_ID="$2"
        NEW_STATUS="$3"
        
        if [[ -z "$TASK_ID" || -z "$NEW_STATUS" ]]; then
            echo "Usage: mc-update.sh status <task_id> <new_status>"
            exit 1
        fi
        
        sanitize_input "$TASK_ID" "task_id"
        sanitize_input "$NEW_STATUS" "status"
        
        MC_TASK_ID="$TASK_ID" MC_NEW_STATUS="$NEW_STATUS" python3 -c "
import json, sys, os
tasks_file = os.environ['TASKS_FILE']
task_id = os.environ['MC_TASK_ID']
new_status = os.environ['MC_NEW_STATUS']
with open(tasks_file, 'r', encoding='utf-8') as f:
    data = json.load(f)
found = False
for t in data['tasks']:
    if t['id'] == task_id:
        old_status = t['status']
        t['status'] = new_status
        found = True
        print(f'✓ {t[\"title\"]}: {old_status} → {new_status}')
        break
if not found:
    print(f'✗ Task \"{task_id}\" not found')
    sys.exit(1)
with open(tasks_file, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
" <<< "" 
        ;;
        
    subtask)
        TASK_ID="$2"
        SUBTASK_ID="$3"
        ACTION="$4"
        
        if [[ -z "$TASK_ID" || -z "$SUBTASK_ID" || "$ACTION" != "done" ]]; then
            echo "Usage: mc-update.sh subtask <task_id> <subtask_id> done"
            exit 1
        fi
        
        sanitize_input "$TASK_ID" "task_id"
        sanitize_input "$SUBTASK_ID" "subtask_id"
        
        MC_TASK_ID="$TASK_ID" MC_SUBTASK_ID="$SUBTASK_ID" python3 -c "
import json, sys, os
tasks_file = os.environ['TASKS_FILE']
task_id = os.environ['MC_TASK_ID']
subtask_id = os.environ['MC_SUBTASK_ID']
with open(tasks_file, 'r', encoding='utf-8') as f:
    data = json.load(f)
found = False
for t in data['tasks']:
    if t['id'] == task_id:
        for s in t['subtasks']:
            if s['id'] == subtask_id:
                s['done'] = True
                found = True
                print(f'✓ Subtask \"{s[\"title\"]}\" marked as done')
                break
        break
if not found:
    print('✗ Task or subtask not found')
    sys.exit(1)
with open(tasks_file, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
" <<< ""
        ;;
        
    comment)
        TASK_ID="$2"
        COMMENT_TEXT="$3"
        
        if [[ -z "$TASK_ID" || -z "$COMMENT_TEXT" ]]; then
            echo "Usage: mc-update.sh comment <task_id> \"comment text\""
            exit 1
        fi
        
        sanitize_input "$TASK_ID" "task_id"
        
        MC_TASK_ID="$TASK_ID" MC_COMMENT_TEXT="$COMMENT_TEXT" python3 -c "
import json, sys, os
from datetime import datetime
tasks_file = os.environ['TASKS_FILE']
task_id = os.environ['MC_TASK_ID']
comment_text = os.environ['MC_COMMENT_TEXT']
with open(tasks_file, 'r', encoding='utf-8') as f:
    data = json.load(f)
found = False
for t in data['tasks']:
    if t['id'] == task_id:
        if 'comments' not in t:
            t['comments'] = []
        comment = {
            'id': f'c{len(t[\"comments\"])+1}',
            'author': 'MoltBot',
            'text': comment_text,
            'createdAt': datetime.now().isoformat() + 'Z'
        }
        t['comments'].append(comment)
        found = True
        print(f'✓ Comment added to \"{t[\"title\"]}\"')
        break
if not found:
    print(f'✗ Task \"{task_id}\" not found')
    sys.exit(1)
with open(tasks_file, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
" <<< ""
        ;;
        
    add-subtask)
        TASK_ID="$2"
        SUBTASK_TITLE="$3"
        
        if [[ -z "$TASK_ID" || -z "$SUBTASK_TITLE" ]]; then
            echo "Usage: mc-update.sh add-subtask <task_id> \"subtask title\""
            exit 1
        fi
        
        sanitize_input "$TASK_ID" "task_id"
        
        MC_TASK_ID="$TASK_ID" MC_SUBTASK_TITLE="$SUBTASK_TITLE" python3 -c "
import json, sys, os
tasks_file = os.environ['TASKS_FILE']
task_id = os.environ['MC_TASK_ID']
subtask_title = os.environ['MC_SUBTASK_TITLE']
with open(tasks_file, 'r', encoding='utf-8') as f:
    data = json.load(f)
found = False
for t in data['tasks']:
    if t['id'] == task_id:
        subtask_id = f'sub_{len(t[\"subtasks\"])+1}'
        t['subtasks'].append({
            'id': subtask_id,
            'title': subtask_title,
            'done': False
        })
        found = True
        print(f'✓ Subtask \"{subtask_id}\" added to \"{t[\"title\"]}\"')
        break
if not found:
    print(f'✗ Task \"{task_id}\" not found')
    sys.exit(1)
with open(tasks_file, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
" <<< ""
        ;;
        
    complete)
        TASK_ID="$2"
        SUMMARY="$3"
        
        if [[ -z "$TASK_ID" || -z "$SUMMARY" ]]; then
            echo "Usage: mc-update.sh complete <task_id> \"summary of what was done\""
            exit 1
        fi
        
        sanitize_input "$TASK_ID" "task_id"
        
        MC_TASK_ID="$TASK_ID" MC_SUMMARY="$SUMMARY" python3 -c "
import json, sys, os
from datetime import datetime
tasks_file = os.environ['TASKS_FILE']
task_id = os.environ['MC_TASK_ID']
summary = os.environ['MC_SUMMARY']
with open(tasks_file, 'r', encoding='utf-8') as f:
    data = json.load(f)
found = False
for t in data['tasks']:
    if t['id'] == task_id:
        old_status = t['status']
        t['status'] = 'review'
        # Clear processing flag (stops spinner)
        if 'processingStartedAt' in t:
            del t['processingStartedAt']
        if 'comments' not in t:
            t['comments'] = []
        comment = {
            'id': f'c{len(t[\"comments\"])+1}',
            'author': 'MoltBot',
            'text': summary,
            'createdAt': datetime.now().isoformat() + 'Z'
        }
        t['comments'].append(comment)
        found = True
        print(f'✓ {t[\"title\"]}: {old_status} → review')
        print('✓ Added completion comment')
        break
if not found:
    print(f'✗ Task \"{task_id}\" not found')
    sys.exit(1)
with open(tasks_file, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
" <<< ""
        ;;
        
    start)
        TASK_ID="$2"
        
        if [[ -z "$TASK_ID" ]]; then
            echo "Usage: mc-update.sh start <task_id>"
            exit 1
        fi
        
        sanitize_input "$TASK_ID" "task_id"
        
        MC_TASK_ID="$TASK_ID" python3 -c "
import json, sys, os
from datetime import datetime
tasks_file = os.environ['TASKS_FILE']
task_id = os.environ['MC_TASK_ID']
with open(tasks_file, 'r', encoding='utf-8') as f:
    data = json.load(f)
found = False
for t in data['tasks']:
    if t['id'] == task_id:
        # Check if already being processed
        if t.get('processingStartedAt'):
            print(f'⚠ Task \"{t[\"title\"]}\" is already being processed since {t[\"processingStartedAt\"]}')
            sys.exit(1)
        
        # Set processing timestamp
        now = datetime.now().isoformat() + 'Z'
        t['processingStartedAt'] = now
        
        # Add comment
        if 'comments' not in t:
            t['comments'] = []
        comment = {
            'id': f'c_{int(datetime.now().timestamp()*1000)}',
            'author': 'MoltBot',
            'text': '🤖 Processing started',
            'createdAt': now
        }
        t['comments'].append(comment)
        
        found = True
        print(f'✓ Processing started for \"{t[\"title\"]}\"')
        print(f'✓ processingStartedAt: {now}')
        break
if not found:
    print(f'✗ Task \"{task_id}\" not found')
    sys.exit(1)
with open(tasks_file, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
" <<< ""
        ;;
        
    *)
        echo "Mission Control Task Update Script"
        echo ""
        echo "Usage: mc-update.sh <command> <task_id> [args...]"
        echo ""
        echo "Commands:"
        echo "  status <task_id> <new_status>       - Update task status"
        echo "  subtask <task_id> <subtask_id> done - Mark subtask as done"
        echo "  comment <task_id> \"text\"            - Add comment to task"
        echo "  add-subtask <task_id> \"title\"       - Add new subtask"
        echo "  complete <task_id> \"summary\"        - Move to review + add comment"
        echo "  start <task_id>                     - Mark as being processed (prevents duplicates)"
        exit 1
        ;;
esac

# Auto commit and push if changes were made
if [[ -n "$(git status --porcelain data/tasks.json)" ]]; then
    git add data/tasks.json
    git commit -m "Task update via mc-update.sh: ${1} ${2}"
    git push
    echo "✓ Changes pushed to GitHub"
fi
```

### assets/transforms/github-mission-control.mjs

```
/**
 * GitHub Webhook Transform - Mission Control (Dynamic Config)
 * 
 * Vergleicht tasks.json vor/nach Push und generiert detaillierte Events.
 * Bei Tasks die nach "in_progress" verschoben werden: Arbeitsanweisung generieren.
 * 
 * DYNAMISCH: Lädt Config aus ~/.clawdbot/mission-control.json
 * Extrahiert Repo-Info aus Webhook-Payload statt hardcoded.
 * 
 * v2.0.0 - Config-driven, kein Hardcoding mehr
 */

import { readFileSync, existsSync, writeFileSync, appendFileSync, mkdirSync } from 'fs';
import { createHmac, timingSafeEqual } from 'crypto';
import { homedir } from 'os';
import { join, dirname } from 'path';

// ============================================================================
// CONFIG LOADING
// ============================================================================

const CONFIG_FILE = join(homedir(), '.clawdbot', 'mission-control.json');
const DEFAULT_CONFIG = {
  // Clawdbot Gateway
  gateway: {
    url: process.env.CLAWDBOT_GATEWAY || 'http://127.0.0.1:18789',
    hookToken: process.env.CLAWDBOT_HOOK_TOKEN || ''
  },
  // Workspace (wo tasks.json liegt)
  workspace: {
    path: process.env.MC_WORKSPACE || join(homedir(), 'clawd'),
    tasksFile: 'data/tasks.json',
    snapshotFile: 'data/.tasks-snapshot.json',
    debugLog: 'data/.webhook-debug.log'
  },
  // Slack (optional)
  slack: {
    botToken: process.env.SLACK_BOT_TOKEN || '',
    channel: process.env.SLACK_CHANNEL || ''
  },
  // Secrets
  secrets: {
    webhookSecretFile: join(homedir(), '.clawdbot', 'secrets', 'github-webhook-secret'),
    githubTokenFile: join(homedir(), '.config', 'gh', 'hosts.yml')
  },
  // Hook-Agent Settings
  agent: {
    sessionPrefix: 'hook:mission-control',
    defaultTimeout: 300,
    epicTimeoutBase: 600,
    epicTimeoutPerChild: 300
  }
};

let _config = null;

/**
 * Lädt Config aus ~/.clawdbot/mission-control.json
 * Fallback auf Environment Variables und Defaults
 */
function loadConfig() {
  if (_config) return _config;
  
  let fileConfig = {};
  
  if (existsSync(CONFIG_FILE)) {
    try {
      const raw = readFileSync(CONFIG_FILE, 'utf8');
      fileConfig = JSON.parse(raw);
    } catch (e) {
      console.error(`Failed to parse ${CONFIG_FILE}:`, e.message);
    }
  }
  
  // Deep merge: fileConfig > env > defaults
  _config = {
    gateway: {
      ...DEFAULT_CONFIG.gateway,
      ...fileConfig.gateway
    },
    workspace: {
      ...DEFAULT_CONFIG.workspace,
      ...fileConfig.workspace
    },
    slack: {
      ...DEFAULT_CONFIG.slack,
      ...fileConfig.slack
    },
    secrets: {
      ...DEFAULT_CONFIG.secrets,
      ...fileConfig.secrets
    },
    agent: {
      ...DEFAULT_CONFIG.agent,
      ...fileConfig.agent
    }
  };
  
  return _config;
}

/**
 * Berechnet absolute Pfade basierend auf Config
 */
function getPaths(config) {
  const wsPath = config.workspace.path;
  return {
    tasksFile: join(wsPath, config.workspace.tasksFile),
    snapshotFile: join(wsPath, config.workspace.snapshotFile),
    debugLog: join(wsPath, config.workspace.debugLog)
  };
}

// ============================================================================
// LOGGING
// ============================================================================

function log(msg, config) {
  const timestamp = new Date().toISOString();
  const line = `[${timestamp}] ${msg}\n`;
  try {
    const paths = getPaths(config);
    // Stelle sicher, dass das Verzeichnis existiert
    const logDir = dirname(paths.debugLog);
    if (!existsSync(logDir)) {
      mkdirSync(logDir, { recursive: true });
    }
    appendFileSync(paths.debugLog, line);
  } catch (e) {
    console.error(line);
  }
}

// ============================================================================
// REPO INFO FROM WEBHOOK
// ============================================================================

/**
 * Extrahiert Repository-Info aus dem Webhook-Payload
 */
function extractRepoInfo(payload) {
  const repo = payload.repository || {};
  return {
    owner: repo.owner?.login || repo.owner?.name || '',
    name: repo.name || '',
    fullName: repo.full_name || '',
    isPrivate: repo.private || false,
    defaultBranch: repo.default_branch || 'main',
    // Konstruiert API-URLs
    apiBase: `https://api.github.com/repos/${repo.full_name || ''}`
  };
}

// ============================================================================
// GITHUB API
// ============================================================================

/**
 * Liest GitHub Token aus gh CLI Config
 */
function getGitHubToken(config) {
  try {
    const tokenFile = config.secrets.githubTokenFile;
    if (!existsSync(tokenFile)) return '';
    
    const ghConfig = readFileSync(tokenFile, 'utf8');
    const match = ghConfig.match(/oauth_token:\s*(\S+)/);
    return match ? match[1] : '';
  } catch (e) {
    return '';
  }
}

/**
 * Fetcht tasks.json über GitHub Git Blob API (cache-busting)
 */
async function fetchTasksFromGitHub(repoInfo, commitSha, config) {
  const token = getGitHubToken(config);
  const headers = {
    'Accept': 'application/json',
    'X-GitHub-Api-Version': '2022-11-28'
  };
  if (token) headers['Authorization'] = `Bearer ${token}`;
  
  // 1. Commit holen
  const commitResp = await fetch(`${repoInfo.apiBase}/git/commits/${commitSha}`, { headers });
  if (!commitResp.ok) throw new Error(`Commit fetch failed: ${commitResp.status}`);
  const commitData = await commitResp.json();
  
  // 2. Tree holen
  const treeResp = await fetch(`${repoInfo.apiBase}/git/trees/${commitData.tree.sha}?recursive=1`, { headers });
  if (!treeResp.ok) throw new Error(`Tree fetch failed: ${treeResp.status}`);
  const treeData = await treeResp.json();
  
  // 3. tasks.json Blob finden
  const tasksPath = config.workspace.tasksFile;
  const tasksBlob = treeData.tree.find(f => f.path === tasksPath);
  if (!tasksBlob) throw new Error(`${tasksPath} not found in tree`);
  
  // 4. Blob Content holen
  const blobResp = await fetch(`${repoInfo.apiBase}/git/blobs/${tasksBlob.sha}`, { headers });
  if (!blobResp.ok) throw new Error(`Blob fetch failed: ${blobResp.status}`);
  const blobData = await blobResp.json();
  
  // 5. Base64 dekodieren
  const content = Buffer.from(blobData.content, 'base64').toString('utf8');
  return JSON.parse(content);
}

// ============================================================================
// HMAC VERIFICATION
// ============================================================================

function verifyHmac(rawBody, signature, config) {
  try {
    const secretFile = config.secrets.webhookSecretFile;
    if (!existsSync(secretFile)) return true; // Kein Secret = skip validation
    
    const secret = readFileSync(secretFile, 'utf8').trim();
    const hmac = createHmac('sha256', secret);
    hmac.update(rawBody);
    const expectedSignature = 'sha256=' + hmac.digest('hex');
    
    const sigBuffer = Buffer.from(signature);
    const expectedBuffer = Buffer.from(expectedSignature);
    
    if (sigBuffer.length !== expectedBuffer.length) return false;
    return timingSafeEqual(sigBuffer, expectedBuffer);
  } catch (e) {
    console.error('HMAC verification error:', e);
    return false;
  }
}

// ============================================================================
// AGENT WAKE
// ============================================================================

async function wakeAgent(message, taskId, config, timeoutSeconds) {
  const timeout = timeoutSeconds || config.agent.defaultTimeout;
  
  try {
    const response = await fetch(`${config.gateway.url}/hooks/agent`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${config.gateway.hookToken}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        message: message,
        name: 'MissionControl',
        sessionKey: `${config.agent.sessionPrefix}:${taskId}`,
        wakeMode: 'now',
        deliver: true,
        channel: 'slack',
        to: config.slack.channel ? `channel:${config.slack.channel}` : undefined,
        timeoutSeconds: timeout
      })
    });
    
    const result = await response.json();
    return response.ok;
  } catch (e) {
    return false;
  }
}

// ============================================================================
// SLACK MESSAGING
// ============================================================================

async function sendSlackMessage(text, config) {
  if (!config.slack.botToken || !config.slack.channel) {
    return false;
  }
  
  try {
    const response = await fetch('https://slack.com/api/chat.postMessage', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${config.slack.botToken}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        channel: config.slack.channel,
        text: text,
        mrkdwn: true
      })
    });
    const result = await response.json();
    return result.ok;
  } catch (e) {
    return false;
  }
}

// ============================================================================
// EPIC HANDLING
// ============================================================================

function isEpic(task) {
  if (task.tags && task.tags.includes('epic')) return true;
  if (task.title && (task.title.includes('EPIC:') || task.title.includes('🎯'))) return true;
  return false;
}

function findChildTasks(epicTask, allTasks) {
  const childTasks = [];
  const subtasks = epicTask.subtasks || [];
  
  for (const subtask of subtasks) {
    const match = subtask.title.match(/^([A-Z0-9-]+):/);
    if (match) {
      const prefix = match[1].toLowerCase().replace(/-/g, '_');
      const childTask = allTasks.find(t => t.id === prefix || t.id.startsWith(prefix));
      if (childTask) childTasks.push(childTask);
    }
  }
  
  return childTasks;
}

// ============================================================================
// DIFF CALCULATION
// ============================================================================

function calculateDiff(oldTasks, newTasks) {
  const events = [];
  const oldMap = new Map(oldTasks.map(t => [t.id, t]));
  const newMap = new Map(newTasks.map(t => [t.id, t]));
  
  // Neue Tasks
  for (const [id, task] of newMap) {
    if (!oldMap.has(id)) {
      events.push({ type: 'created', task: { id: task.id, title: task.title, status: task.status } });
    }
  }
  
  // Gelöschte Tasks
  for (const [id, task] of oldMap) {
    if (!newMap.has(id)) {
      events.push({ type: 'deleted', task: { id: task.id, title: task.title } });
    }
  }
  
  // Geänderte Tasks
  for (const [id, newTask] of newMap) {
    const oldTask = oldMap.get(id);
    if (!oldTask) continue;
    
    if (oldTask.status !== newTask.status) {
      events.push({
        type: 'moved',
        task: { id: newTask.id, title: newTask.title },
        from: oldTask.status,
        to: newTask.status
      });
      continue;
    }
    
    const oldComments = oldTask.comments || [];
    const newComments = newTask.comments || [];
    if (newComments.length > oldComments.length) {
      events.push({
        type: 'commented',
        task: { id: newTask.id, title: newTask.title, status: newTask.status },
        comment: newComments[newComments.length - 1]
      });
    }
  }
  
  return events;
}

// ============================================================================
// MESSAGE FORMATTING
// ============================================================================

function formatWorkOrder(inProgressTasks, newTasks) {
  const lines = [];
  lines.push('🤖 **ARBEITSAUFTRAG - Bitte ausführen:**\n');
  
  for (const task of inProgressTasks) {
    const fullTask = (newTasks.tasks || []).find(t => t.id === task.id) || task;
    
    lines.push(`**Task-ID:** ${fullTask.id}`);
    lines.push(`**Titel:** ${fullTask.title}`);
    
    if (fullTask.description) lines.push(`**Aufgabe:** ${fullTask.description}`);
    if (fullTask.dod) lines.push(`**Definition of Done:** ${fullTask.dod}`);
    
    if (fullTask.subtasks && fullTask.subtasks.length > 0) {
      lines.push(`**Subtasks:**`);
      for (const sub of fullTask.subtasks) {
        const check = sub.done ? '✅' : '⬜';
        lines.push(`${check} ${sub.title}`);
      }
    }
    
    if (fullTask.comments && fullTask.comments.length > 0) {
      const lastComment = fullTask.comments[fullTask.comments.length - 1];
      lines.push(`**Letzter Kommentar** (${lastComment.author}):`);
      lines.push(`> ${lastComment.text}`);
    }
    
    lines.push('');
  }
  
  lines.push('---');
  lines.push('Führe diese Aufgabe jetzt aus. Nach Abschluss: Ticket auf "Review" setzen und Ergebnis als Kommentar dokumentieren.');
  
  return lines.join('\n');
}

function formatEpicWorkOrder(epicTask, childTasks) {
  const lines = [];
  
  lines.push('🎯 **EPIC ARBEITSAUFTRAG**\n');
  lines.push(`**EPIC:** ${epicTask.title}`);
  if (epicTask.description) lines.push(`**Beschreibung:** ${epicTask.description}`);
  lines.push('');
  lines.push(`**Dieses EPIC enthält ${childTasks.length} Tickets die nacheinander abgearbeitet werden sollen:**`);
  lines.push('');
  
  for (let i = 0; i < childTasks.length; i++) {
    const child = childTasks[i];
    lines.push(`---`);
    lines.push(`### ${i + 1}. ${child.title}`);
    lines.push(`**Task-ID:** ${child.id}`);
    
    if (child.description) lines.push(`**Aufgabe:** ${child.description}`);
    if (child.dod) lines.push(`**Definition of Done:** ${child.dod}`);
    
    if (child.subtasks && child.subtasks.length > 0) {
      lines.push(`**Subtasks:**`);
      for (const sub of child.subtasks) {
        const check = sub.done ? '✅' : '⬜';
        lines.push(`${check} ${sub.title}`);
      }
    }
    lines.push('');
  }
  
  lines.push('---');
  lines.push('');
  lines.push('**ANWEISUNGEN:**');
  lines.push('1. Arbeite die Tickets in der Reihenfolge 1 bis ' + childTasks.length + ' ab');
  lines.push('2. Nach jedem Ticket:');
  lines.push('   - Füge einen Kommentar mit dem Ergebnis hinzu');
  lines.push('   - Setze das Ticket auf "review"');
  lines.push('   - Markiere die entsprechende Subtask im EPIC als done');
  lines.push('3. Nach dem letzten Ticket: Setze das EPIC auf "review"');
  lines.push('');
  lines.push('**Starte jetzt mit Ticket 1:** ' + childTasks[0].title);
  
  return lines.join('\n');
}

function formatStartNotification(actor, inProgressTasks, epicInfo) {
  const lines = [];
  lines.push(`📋 **Mission Control Update** (von ${actor})`);
  lines.push('');
  
  for (const task of inProgressTasks) {
    if (epicInfo && epicInfo.epicTask.id === task.id) {
      lines.push(`🎯 **EPIC: ${task.title}** → In Progress`);
      lines.push(`   _${epicInfo.childTasks.length} Child-Tickets werden sequentiell abgearbeitet_`);
    } else {
      lines.push(`🚀 **${task.title}** → In Progress`);
    }
  }
  
  lines.push('');
  lines.push('🤖 _Hintergrund-Agent startet Bearbeitung..._');
  
  return lines.join('\n');
}

function formatNotification(events, actor) {
  const lines = [];
  lines.push(`📋 **Mission Control Update** (von ${actor})`);
  lines.push('');
  
  for (const event of events.slice(0, 5)) {
    switch (event.type) {
      case 'moved':
        const emoji = event.to === 'done' ? '✅' : event.to === 'review' ? '👀' : '📌';
        lines.push(`${emoji} **${event.task.title}**: ${event.from} → ${event.to}`);
        break;
      case 'created':
        lines.push(`✨ **Neu:** ${event.task.title}`);
        break;
      case 'commented':
        lines.push(`💬 **Kommentar** auf "${event.task.title}"`);
        break;
    }
  }
  
  if (events.length > 5) {
    lines.push(`_...und ${events.length - 5} weitere Änderungen_`);
  }
  
  return lines.join('\n');
}

// ============================================================================
// MAIN TRANSFORM
// ============================================================================

export default async function transform(ctx) {
  const config = loadConfig();
  const paths = getPaths(config);
  const payload = ctx?.payload || {};
  const headers = ctx?.headers || {};
  
  log('=== WEBHOOK RECEIVED (Dynamic Config v2.0) ===', config);
  
  // === HMAC VALIDIERUNG ===
  const signature = headers['x-hub-signature-256'] || headers['X-Hub-Signature-256'];
  if (signature && ctx.rawBody) {
    const isValid = verifyHmac(ctx.rawBody, signature, config);
    if (!isValid) {
      log('HMAC validation failed', config);
      return { deliver: false, message: '[skip: invalid HMAC]' };
    }
  }
  
  // === PING EVENT ===
  if (payload.zen) {
    log('Ping event received', config);
    return {
      message: `🏓 **GitHub Webhook verbunden!**\n_"${payload.zen}"_`,
      deliver: true
    };
  }
  
  // === REPO INFO AUS PAYLOAD ===
  const repoInfo = extractRepoInfo(payload);
  log(`Repo: ${repoInfo.fullName}`, config);
  
  // === NUR PUSH AUF MAIN/MASTER ===
  const ref = payload.ref || '';
  if (!ref.includes('main') && !ref.includes('master')) {
    log(`Skip: not main branch (ref=${ref})`, config);
    return { deliver: false, message: '[skip: not main branch]' };
  }
  
  // === NUR WENN TASKS.JSON GEÄNDERT ===
  const commits = payload.commits || [];
  const touchedFiles = commits.flatMap(c => [
    ...(c.added || []), 
    ...(c.modified || []), 
    ...(c.removed || [])
  ]);
  
  const tasksPath = config.workspace.tasksFile;
  if (!touchedFiles.some(f => f.includes('tasks.json'))) {
    log(`Skip: tasks.json not modified (files=${touchedFiles.join(',')})`, config);
    return { deliver: false, message: '[skip: tasks.json not modified]' };
  }
  
  log('tasks.json was modified, processing...', config);
  
  // === SNAPSHOT LADEN (VOR FETCH) ===
  let oldTasks = { tasks: [] };
  
  if (existsSync(paths.snapshotFile)) {
    try {
      oldTasks = JSON.parse(readFileSync(paths.snapshotFile, 'utf8'));
      log(`Loaded snapshot: ${oldTasks.tasks?.length || 0} tasks`, config);
    } catch (e) {
      log(`Snapshot read error: ${e.message}`, config);
    }
  } else if (existsSync(paths.tasksFile)) {
    try {
      oldTasks = JSON.parse(readFileSync(paths.tasksFile, 'utf8'));
      log(`Using current file as baseline: ${oldTasks.tasks?.length || 0} tasks`, config);
    } catch (e) {
      log(`Current file read error: ${e.message}`, config);
    }
  }
  
  // === FETCH VON GITHUB GIT BLOB API ===
  let newTasks = { tasks: [] };
  try {
    const latestCommit = commits[commits.length - 1];
    const commitSha = latestCommit?.id || payload.after || payload.head_commit?.id || '';
    
    if (!commitSha) {
      log('No commit SHA found - skipping (non-push event?)', config);
      return { deliver: false, message: '[skip: no commit SHA]' };
    }
    
    log(`Fetching from GitHub API for commit ${commitSha.substring(0, 7)}`, config);
    
    newTasks = await fetchTasksFromGitHub(repoInfo, commitSha, config);
    log(`Fetched: ${newTasks.tasks?.length || 0} tasks`, config);
    
    // Lokal speichern
    try {
      const tasksDir = dirname(paths.tasksFile);
      if (!existsSync(tasksDir)) mkdirSync(tasksDir, { recursive: true });
      writeFileSync(paths.tasksFile, JSON.stringify(newTasks, null, 2));
    } catch (e) {
      log(`Local file write error: ${e.message}`, config);
    }
  } catch (e) {
    log(`Fetch failed: ${e.message}`, config);
    return {
      message: `⚠️ **GitHub Fetch fehlgeschlagen**\n\`\`\`${e.message}\`\`\``,
      deliver: true
    };
  }
  
  // === DIFF BERECHNEN ===
  const events = calculateDiff(oldTasks.tasks || [], newTasks.tasks || []);
  log(`Diff result: ${events.length} events`, config);
  
  if (events.length === 0) {
    log('No changes detected', config);
    return { deliver: false, message: '[skip: no task changes detected]' };
  }
  
  // === SNAPSHOT AKTUALISIEREN ===
  try {
    const snapshotDir = dirname(paths.snapshotFile);
    if (!existsSync(snapshotDir)) mkdirSync(snapshotDir, { recursive: true });
    writeFileSync(paths.snapshotFile, JSON.stringify(newTasks, null, 2));
    log('Snapshot updated', config);
  } catch (e) {
    log(`Snapshot update error: ${e.message}`, config);
  }
  
  // === IN_PROGRESS TASKS ===
  const inProgressTasks = events
    .filter(e => e.type === 'moved' && e.to === 'in_progress')
    .map(e => (newTasks.tasks || []).find(t => t.id === e.task.id) || e.task);
  
  const actor = payload.pusher?.name || payload.sender?.login || 'Unbekannt';
  
  if (inProgressTasks.length > 0) {
    // === EPIC-ERKENNUNG ===
    let epicInfo = null;
    
    for (const task of inProgressTasks) {
      if (isEpic(task)) {
        const childTasks = findChildTasks(task, newTasks.tasks || []);
        if (childTasks.length > 0) {
          epicInfo = { epicTask: task, childTasks };
          log(`EPIC detected: ${task.id} with ${childTasks.length} child tasks`, config);
          break;
        }
      }
    }
    
    // 1. START-BENACHRICHTIGUNG
    const startMsg = formatStartNotification(actor, inProgressTasks, epicInfo);
    await sendSlackMessage(startMsg, config);
    log('Start notification sent', config);
    
    // 2. AGENT STARTEN
    if (epicInfo) {
      const workOrder = formatEpicWorkOrder(epicInfo.epicTask, epicInfo.childTasks);
      const timeout = config.agent.epicTimeoutBase + (epicInfo.childTasks.length * config.agent.epicTimeoutPerChild);
      log(`Waking agent for EPIC, timeout=${timeout}s`, config);
      await wakeAgent(workOrder, epicInfo.epicTask.id, config, timeout);
    } else {
      const workOrder = formatWorkOrder(inProgressTasks, newTasks);
      log(`Waking agent for ${inProgressTasks.length} tasks`, config);
      await wakeAgent(workOrder, inProgressTasks[0].id, config);
    }
  } else {
    // Nur Benachrichtigung
    const notifyMsg = formatNotification(events, actor);
    await sendSlackMessage(notifyMsg, config);
  }
  
  log('=== WEBHOOK COMPLETE ===\n', config);
  
  return {
    deliver: false,
    metadata: { events, inProgressTasks, processed: true, repo: repoInfo.fullName }
  };
}
```

### css/styles.css

```css
        :root {
            --bg-primary: #0d0d0d;
            --bg-secondary: #1a1a1a;
            --bg-card: #262626;
            --bg-modal: #1f1f1f;
            --text-primary: #ffffff;
            --text-secondary: #a0a0a0;
            --accent-blue: #3b82f6;
            --accent-green: #10b981;
            --accent-yellow: #f59e0b;
            --accent-red: #ef4444;
            --accent-purple: #8b5cf6;
            --border: #333333;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: var(--bg-primary);
            color: var(--text-primary);
            min-height: 100vh;
        }

        /* Header */
        .header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 1rem 2rem;
            background: var(--bg-secondary);
            border-bottom: 1px solid var(--border);
            position: sticky;
            top: 0;
            z-index: 100;
        }

        .header-left {
            display: flex;
            align-items: center;
            gap: 2rem;
        }

        .logo {
            font-size: 1.25rem;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }

        .nav-tabs {
            display: flex;
            gap: 0.5rem;
        }

        .nav-tab {
            padding: 0.5rem 1rem;
            border-radius: 6px;
            cursor: pointer;
            color: var(--text-secondary);
            transition: all 0.2s;
        }

        .nav-tab.active {
            background: var(--bg-card);
            color: var(--text-primary);
        }

        .header-right {
            display: flex;
            align-items: center;
            gap: 1rem;
        }

        .btn {
            padding: 0.5rem 1rem;
            border-radius: 6px;
            border: none;
            cursor: pointer;
            font-size: 0.875rem;
            transition: all 0.2s;
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
        }

        .btn-primary {
            background: var(--accent-blue);
            color: white;
        }

        .btn-primary:hover {
            background: #2563eb;
        }

        .btn-secondary {
            background: var(--bg-card);
            color: var(--text-primary);
            border: 1px solid var(--border);
        }

        .btn-secondary:hover {
            background: var(--border);
        }

        .btn-github {
            background: #24292e;
            color: white;
        }

        .btn-github:hover {
            background: #1b1f23;
        }

        .btn-danger {
            background: var(--accent-red);
            color: white;
        }

        .btn-small {
            padding: 0.375rem 0.75rem;
            font-size: 0.75rem;
        }

        .live-indicator {
            display: inline-flex;
            align-items: center;
            gap: 0.375rem;
            padding: 0.375rem 0.75rem;
            border-radius: 9999px;
            font-size: 0.75rem;
            font-weight: 500;
        }

        .live-indicator::before {
            content: '';
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: currentColor;
        }

        .live-indicator.live {
            background: rgba(16, 185, 129, 0.2);
            color: var(--accent-green);
        }

        .live-indicator.stale {
            background: rgba(245, 158, 11, 0.2);
            color: var(--accent-yellow);
        }

        /* User Profile */
        .user-profile {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            padding: 0.375rem 0.75rem;
            background: var(--bg-card);
            border-radius: 6px;
            border: 1px solid var(--border);
        }

        .user-avatar {
            width: 28px;
            height: 28px;
            border-radius: 50%;
        }

        .user-name {
            font-size: 0.875rem;
            font-weight: 500;
        }

        .user-logout {
            color: var(--text-secondary);
            cursor: pointer;
            font-size: 0.75rem;
            padding: 0.25rem 0.5rem;
            border-radius: 4px;
            transition: all 0.2s;
        }

        .user-logout:hover {
            color: var(--accent-red);
            background: rgba(239, 68, 68, 0.1);
        }

        /* Stats Bar */
        .stats-bar {
            display: flex;
            gap: 2rem;
            padding: 1rem 2rem;
            background: var(--bg-secondary);
            border-bottom: 1px solid var(--border);
        }

        .stat {
            display: flex;
            align-items: baseline;
            gap: 0.5rem;
        }

        .stat-value {
            font-size: 1.5rem;
            font-weight: 600;
        }

        .stat-label {
            color: var(--text-secondary);
            font-size: 0.875rem;
        }

        .stat-highlight {
            color: var(--accent-green);
        }

        /* Unsaved Changes Banner */
        .unsaved-banner {
            display: none;
            justify-content: space-between;
            align-items: center;
            padding: 0.75rem 2rem;
            background: var(--accent-yellow);
            color: #000;
        }

        .unsaved-banner.visible {
            display: flex;
        }

        .unsaved-text {
            font-weight: 500;
        }

        /* Filters */
        .filters {
            display: flex;
            gap: 0.5rem;
            padding: 1rem 2rem;
            flex-wrap: wrap;
            position: sticky;
            top: 57px; /* Below header */
            z-index: 90;
            background: var(--bg-primary);
        }

        .filter-btn {
            padding: 0.375rem 0.75rem;
            border-radius: 20px;
            background: var(--bg-card);
            border: 1px solid var(--border);
            color: var(--text-secondary);
            font-size: 0.875rem;
            cursor: pointer;
            transition: all 0.2s;
        }

        .filter-btn:hover {
            border-color: var(--accent-blue);
        }

        .filter-btn.active {
            background: var(--accent-blue);
            border-color: var(--accent-blue);
            color: white;
        }

        /* Main Layout */
        .main {
            display: flex;
            height: calc(100vh - 180px);
        }

        /* Kanban Board */
        .kanban {
            flex: 1;
            display: flex;
            gap: 1rem;
            padding: 1rem 2rem;
            overflow-x: auto;
            align-items: stretch;
        }

        .column {
            min-width: 300px;
            max-width: 350px;
            flex-shrink: 0;
            display: flex;
            flex-direction: column;
            align-self: stretch; /* Match height of tallest column */
        }

        /* In Progress column is 50% wider for better task visibility */
        .column.column-wide {
            min-width: 450px;
            max-width: 525px;
        }

        .column-header {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.75rem;
            margin-bottom: 0.75rem;
            position: sticky;
            top: 0;
            z-index: 10;
            background: var(--bg-primary);
        }

        .column-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
        }

        .column-dot.recurring { background: #06b6d4; } /* Cyan/Teal for recurring */
        .column-dot.scheduled { background: #f97316; } /* Orange for scheduled */
        .column-dot.templates { background: #8B5CF6; } /* Purple for templates */
        .column-dot.backlog { background: var(--accent-yellow); }
        .column-dot.in-progress { background: var(--accent-blue); }
        .column-dot.review { background: var(--accent-green); }
        .column-dot.done { background: #6b7280; }
        /* Skills source badge & shared styles */
        .skill-detail-text {
            color: var(--text-secondary);
            line-height: 1.5;
        }
        
        .skill-detail-meta {
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
            font-size: 0.9rem;
        }
        
        .skill-detail-meta a {
            color: var(--accent-blue);
        }
        
        .skill-source-badge {
            display: inline-block;
            padding: 0.125rem 0.5rem;
            border-radius: 4px;
            font-size: 0.8rem;
        }
        
        .skill-source-badge.builtin {
            background: rgba(139, 92, 246, 0.2);
            color: #a78bfa;
        }
        
        .skill-source-badge.workspace {
            background: rgba(34, 197, 94, 0.2);
            color: #4ade80;
        }
        
        .config-status-display {
            font-size: 0.9rem;
            margin-bottom: 0.25rem;
        }
        
        .config-hint-display {
            font-size: 0.8rem;
            color: var(--text-secondary);
            margin-top: 0.25rem;
        }
        
        /* Skill Config Status Badges */
        .skill-config-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.25rem;
            padding: 0.125rem 0.375rem;
            border-radius: 4px;
            font-size: 0.65rem;
            font-weight: 500;
            margin-left: auto;
        }
        
        .skill-config-badge.ready {
            background: rgba(16, 185, 129, 0.2);
            color: #34d399;
        }
        
        .skill-config-badge.needs-config {
            background: rgba(245, 158, 11, 0.2);
            color: #fbbf24;
        }
        
        .skill-config-badge.missing-deps {
            background: rgba(239, 68, 68, 0.2);
            color: #f87171;
        }
        
        .skill-deps-section {
            background: var(--bg-secondary);
            border-radius: 8px;
            padding: 1rem;
            margin-top: 0.5rem;
        }
        
        .skill-deps-title {
            font-weight: 500;
            margin-bottom: 0.5rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        .skill-deps-list {
            display: flex;
            flex-direction: column;
            gap: 0.25rem;
        }
        
        .skill-dep-item {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.85rem;
            padding: 0.25rem 0;
        }
        
        .skill-dep-item.found {
            color: #34d399;
        }
        
        .skill-dep-item.missing {
            color: #f87171;
        }
        
        .skill-dep-icon {
            font-size: 0.9rem;
        }
        
        /* Skill Editor Tabs */
        .skill-tab {
            background: transparent;
            border: none;
            padding: 0.5rem 1rem;
            cursor: pointer;
            color: var(--text-secondary);
            font-size: 0.9rem;
            border-bottom: 2px solid transparent;
            transition: all 0.2s;
        }
        
        .skill-tab:hover {
            color: var(--text-primary);
        }
        
        .skill-tab.active {
            color: var(--accent-blue);
            border-bottom-color: var(--accent-blue);
        }
        
        .skill-md-textarea {
            width: 100%;
            min-height: 300px;
            resize: vertical;
            background: var(--bg-secondary);
            border: 1px solid var(--border-color);
            border-radius: 8px;
            padding: 1rem;
            color: var(--text-primary);
        }
        
        .skill-md-textarea:focus {
            outline: none;
            border-color: var(--accent-blue);
        }

        .column-title {
            font-weight: 500;
        }

        .column-count {
            color: var(--text-secondary);
            font-size: 0.875rem;
        }

        .column-add {
            margin-left: auto;
            color: var(--text-secondary);
            cursor: pointer;
            font-size: 1.25rem;
            width: 24px;
            height: 24px;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 4px;
            transition: all 0.2s;
        }

        .column-add:hover {
            background: var(--bg-card);
            color: var(--accent-blue);
        }

        .column-add.disabled {
            opacity: 0.3;
            cursor: not-allowed;
        }

        .archive-all-btn {
            margin-left: auto;
            background: transparent;
            border: 1px solid var(--border);
            color: var(--text-secondary);
            padding: 0.25rem 0.5rem;
            border-radius: 4px;
            font-size: 0.7rem;
            cursor: pointer;
            transition: all 0.2s;
        }

        .archive-all-btn:hover {
            background: var(--accent-purple);
            border-color: var(--accent-purple);
            color: white;
        }

        .task-card.archived {
            opacity: 0.6;
            border-left: 3px solid var(--accent-purple);
        }

        .task-card.archived .task-title::before {
            content: '📦 ';
        }

        .archived-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.25rem;
            background: rgba(139, 92, 246, 0.2);
            color: var(--accent-purple);
            padding: 0.125rem 0.375rem;
            border-radius: 4px;
            font-size: 0.65rem;
            font-weight: 500;
        }

        .column-tasks {
            display: flex;
            flex-direction: column;
            gap: 0.75rem;
            flex: 1;
            padding-bottom: 1rem;
            align-items: stretch; /* Cards take full width but not full height */
            min-height: 100%; /* Ensure drop zone extends to bottom of tallest column */
            max-height: calc(100vh - 200px); /* Scrollable columns */
            overflow-y: auto;
        }

        /* Thinking Panel */
        .thinking-panel {
            background: var(--bg-secondary);
            border-radius: 8px;
            padding: 0.75rem;
            margin-top: 0.75rem;
            max-height: 400px;
            overflow-y: auto;
            font-family: 'Monaco', 'Menlo', 'Ubuntu Mono', monospace;
            font-size: 0.8rem;
            line-height: 1.5;
            border: 1px solid var(--border);
        }
        
        .thinking-panel-header {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            margin-bottom: 0.5rem;
            padding-bottom: 0.5rem;
            border-bottom: 1px solid var(--border);
            font-weight: 500;
            color: var(--accent-purple);
        }
        
        .thinking-block {
            margin-bottom: 0.5rem;
            padding: 0.25rem 0;
            /* No animation - chat-style flow */
        }
        
        .thinking-block.new {
            /* Subtle highlight for new messages, no slide */
            background: rgba(139, 92, 246, 0.1);
            transition: background 1s ease-out;
        }
        
        @keyframes highlight {
            0% { background: rgba(139, 92, 246, 0.2); }
            100% { background: transparent; }
        }
        
        .thinking-time {
            color: var(--text-secondary);
            margin-right: 0.5rem;
            font-size: 0.75rem;
        }
        
        .thinking-text {
            color: var(--text-primary);
            white-space: pre-wrap;
            word-break: break-word;
        }
        
        .thinking-author {
            color: var(--accent-blue);
            font-weight: 500;
            margin-right: 0.25rem;
        }
        
        .thinking-block.is-thinking {
            background: rgba(139, 92, 246, 0.1);
            border-left: 2px solid var(--accent-purple);
            padding-left: 0.5rem;
            margin-left: -0.5rem;
        }
        
        .thinking-toggle {
            background: var(--bg-tertiary);
            border: 1px solid var(--border);
            border-radius: 4px;
            padding: 0.25rem 0.5rem;
            font-size: 0.75rem;
            cursor: pointer;
            color: var(--text-secondary);
            display: inline-flex;
            align-items: center;
            gap: 0.25rem;
        }
        
        .thinking-toggle:hover {
            background: var(--bg-hover);
            color: var(--text-primary);
        }
        
        .thinking-badge {
            background: var(--accent-purple);
            color: white;
            padding: 0.125rem 0.5rem;
            border-radius: 12px;
            font-size: 0.7rem;
            font-weight: 500;
            animation: pulse 2s infinite;
        }
        
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.6; }
        }

        /* Task Card */
        .task-card {
            background: var(--bg-card);
            border-radius: 8px;
            padding: 1rem;
            cursor: pointer;
            border: 1px solid transparent;
            /* No automatic animation - FLIP handles movement */
            transition: opacity 0.3s, filter 0.3s;
            /* Prevent stretching */
            display: block;
            height: auto;
        }
        
        .task-card.search-dimmed {
            opacity: 0.25;
            filter: grayscale(0.5);
            pointer-events: none;
        }

        /* Progress Indicator - Active Processing */
        .task-card.processing {
            border-color: var(--accent-blue);
            animation: pulse-border 2s infinite;
        }
        
        .task-card.processing-timeout {
            border-color: var(--accent-red);
            animation: pulse-border-warning 1.5s infinite;
        }
        
        @keyframes pulse-border {
            0%, 100% { box-shadow: 0 0 0 0 rgba(59, 130, 246, 0.4); }
            50% { box-shadow: 0 0 0 6px rgba(59, 130, 246, 0); }
        }
        
        @keyframes pulse-border-warning {
            0%, 100% { box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.5); }
            50% { box-shadow: 0 0 0 6px rgba(239, 68, 68, 0); }
        }
        
        .processing-indicator {
            display: flex;
            align-items: center;
            gap: 0.375rem;
            font-size: 0.75rem;
            color: var(--accent-blue);
            margin-top: 0.5rem;
        }
        
        .processing-indicator.timeout {
            color: var(--accent-red);
        }
        
        /* Waiting state - no recent activity */
        .task-card.processing-waiting {
            border-color: var(--accent-yellow);
            border-left-width: 3px;
        }
        
        /* Live Status Banner - shows latest comment preview */
        .live-status-banner {
            background: linear-gradient(135deg, var(--bg-secondary) 0%, rgba(139, 92, 246, 0.1) 100%);
            border: 1px solid var(--accent-purple);
            border-left: 3px solid var(--accent-purple);
            border-radius: 6px;
            padding: 0.5rem 0.75rem;
            margin: 0.5rem 0;
            font-size: 0.8rem;
            line-height: 1.4;
            animation: statusPulse 3s ease-in-out infinite;
        }
        
        .live-status-author {
            color: var(--accent-purple);
            font-weight: 600;
            margin-right: 0.25rem;
        }
        
        .live-status-text {
            color: var(--text-secondary);
            font-style: italic;
        }
        
        @keyframes statusPulse {
            0%, 100% { border-color: var(--accent-purple); }
            50% { border-color: rgba(139, 92, 246, 0.5); }
        }
        
        .spinner {
            width: 14px;
            height: 14px;
            border: 2px solid transparent;
            border-top-color: currentColor;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }
        
        @keyframes spin {
            to { transform: rotate(360deg); }
        }

        /* Cron Cards */
        .cron-card {
            background: var(--bg-card);
            border-radius: 8px;
            padding: 0.875rem;
            border-left: 3px solid #06b6d4;
            margin-bottom: 0.5rem;
            cursor: pointer;
            transition: transform 0.2s, border-color 0.2s;
        }
        
        .cron-card:hover {
            transform: translateY(-2px);
            border-color: #22d3ee;
        }
        
        .cron-card[draggable="true"] {
            cursor: grab;
        }
        
        .cron-card.dragging {
            opacity: 0.4;
            cursor: grabbing;
        }
        
        /* Template Cards */
        .template-card {
            background: var(--bg-card);
            border-radius: 8px;
            padding: 0.875rem;
            border-left: 3px solid #8B5CF6;
            margin-bottom: 0.5rem;
            cursor: pointer;
            transition: transform 0.2s, border-color 0.2s;
        }
        
        .template-card:hover {
            transform: translateY(-2px);
            border-color: #a78bfa;
        }
        
        .template-card .template-name {
            font-weight: 500;
            font-size: 0.9rem;
            margin-bottom: 0.25rem;
        }
        
        .template-card .template-description {
            color: var(--text-secondary);
            font-size: 0.8rem;
            margin-bottom: 0.5rem;
            display: -webkit-box;
            -webkit-line-clamp: 2;
            -webkit-box-orient: vertical;
            overflow: hidden;
        }
        
        .template-card .template-meta {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.75rem;
            color: var(--text-secondary);
        }
        
        .template-card .execution-count {
            display: inline-flex;
            align-items: center;
            gap: 0.25rem;
            background: rgba(139, 92, 246, 0.15);
            color: #a78bfa;
            padding: 0.125rem 0.5rem;
            border-radius: 4px;
        }
        
        .template-card .template-actions {
            display: flex;
            gap: 0.25rem;
            margin-top: 0.5rem;
        }
        
        .template-card .template-action-btn {
            flex: 1;
            padding: 0.25rem 0.5rem;
            border: none;
            border-radius: 4px;
            font-size: 0.7rem;
            cursor: pointer;
            transition: all 0.2s;
            background: rgba(139, 92, 246, 0.15);
            color: #a78bfa;
        }
        
        .template-card .template-action-btn:hover {
            background: rgba(139, 92, 246, 0.3);
        }
        
        .template-card .template-action-btn.run {
            background: rgba(16, 185, 129, 0.15);
            color: var(--accent-green);
        }
        
        .template-card .template-action-btn.run:hover {
            background: rgba(16, 185, 129, 0.3);
        }
        
        /* Scheduled Task Cards */
        .scheduled-card {
            background: var(--bg-card);
            border-radius: 8px;
            padding: 0.875rem;
            border-left: 3px solid #f97316;
            margin-bottom: 0.5rem;
            cursor: pointer;
            transition: transform 0.2s, border-color 0.2s;
        }
        
        .scheduled-card:hover {
            transform: translateY(-2px);
            border-color: #fb923c;
        }
        
        .scheduled-card .scheduled-name {
            font-weight: 500;
            font-size: 0.9rem;
            margin-bottom: 0.25rem;
        }
        
        .scheduled-card .scheduled-time {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.75rem;
            margin-bottom: 0.5rem;
        }
        
        .scheduled-card .countdown {
            display: inline-flex;
            align-items: center;
            gap: 0.25rem;
            background: rgba(249, 115, 22, 0.15);
            color: #fb923c;
            padding: 0.125rem 0.5rem;
            border-radius: 4px;
        }
        
        .scheduled-card .countdown.overdue {
            background: rgba(239, 68, 68, 0.15);
            color: var(--accent-red);
            animation: pulse 1s infinite;
        }
        
        .cron-card .cron-name {
            font-weight: 500;
            font-size: 0.9rem;
            margin-bottom: 0.25rem;
        }
        
        .cron-card .cron-schedule {
            color: var(--text-secondary);
            font-size: 0.8rem;
            margin-bottom: 0.5rem;
        }
        
        .cron-card .cron-status {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.75rem;
        }
        
        .cron-card .cron-status-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
        }
        
        .cron-card .cron-status-dot.ok { background: var(--accent-green); }
        .cron-card .cron-status-dot.error { background: var(--accent-red); }
        .cron-card .cron-status-dot.disabled { background: var(--text-secondary); }
        .cron-card .cron-status-dot.pending { background: var(--accent-yellow, #f59e0b); animation: pulse 2s infinite; }
        .cron-card .cron-status-dot.running { 
            background: var(--accent-blue);
            animation: pulse 1s infinite;
        }
        
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.4; }
        }
        
        .cron-card .cron-next {
            color: var(--text-secondary);
            font-size: 0.75rem;
            margin-top: 0.25rem;
        }
        
        /* Search Input */
        .search-container {
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        .search-input-wrapper {
            position: relative;
            display: inline-block;
        }
        
        .search-input {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 6px;
            padding: 0.5rem 2rem 0.5rem 2.25rem;
            color: var(--text-primary);
            font-size: 0.875rem;
            width: 200px;
            transition: all 0.2s;
        }
        
        .search-input:focus,
        .search-input.expanded {
            outline: none;
            border-color: var(--accent-blue);
            width: 280px;
        }
        
        .search-input::placeholder {
            color: var(--text-secondary);
        }
        
        .search-icon {
            position: absolute;
            left: 0.75rem;
            top: 50%;
            transform: translateY(-50%);
            color: var(--text-secondary);
            pointer-events: none;
        }
        
        .search-clear {
            position: absolute;
            right: 0.5rem;
            top: 50%;
            transform: translateY(-50%);
            background: none;
            border: none;
            color: var(--text-secondary);
            cursor: pointer;
            padding: 0.25rem;
            display: none;
            font-size: 1rem;
            line-height: 1;
        }
        
        .search-clear:hover {
            color: var(--text-primary);
        }
        
        .search-input:not(:placeholder-shown) ~ .search-clear {
            display: block;
        }
        
        .search-info {
            font-size: 0.75rem;
            color: var(--text-secondary);
            white-space: nowrap;
        }

        .archive-search-toggle {
            display: flex;
            align-items: center;
            gap: 0.25rem;
            font-size: 0.7rem;
            color: var(--text-secondary);
            cursor: pointer;
            padding: 0.25rem 0.5rem;
            border-radius: 4px;
            transition: all 0.2s;
            user-select: none;
        }

        .archive-search-toggle:hover {
            background: var(--bg-card);
        }

        .archive-search-toggle input {
            cursor: pointer;
        }

        .archive-search-toggle input:checked + span {
            color: var(--accent-purple);
        }

        .task-card.priority-changed {
            animation: priorityPulse 0.5s ease-out;
        }

        /* Old dragging styles moved to Drag & Drop section below */

        @keyframes priorityPulse {
            0% { transform: scale(1); }
            50% { transform: scale(1.02); box-shadow: 0 0 20px rgba(99, 102, 241, 0.4); }
            100% { transform: scale(1); }
        }

        .task-card:hover {
            border-color: var(--border);
            transform: translateY(-2px);
        }

        .task-card.priority-high {
            border-left: 3px solid var(--accent-red);
        }

        .task-card.priority-medium {
            border-left: 3px solid var(--accent-yellow);
        }

        .task-title {
            font-weight: 500;
            margin-bottom: 0.5rem;
            display: flex;
            align-items: flex-start;
            gap: 0.5rem;
        }

        .task-title-text {
            flex: 1;
        }

        .task-description {
            color: var(--text-secondary);
            font-size: 0.875rem;
            margin-bottom: 0.75rem;
            display: -webkit-box;
            -webkit-line-clamp: 2;
            -webkit-box-orient: vertical;
            overflow: hidden;
            max-height: 2.8em; /* Fallback: ~2 lines at 0.875rem */
            line-height: 1.4;
            white-space: pre-line; /* Respect newlines but wrap */
        }

        .task-meta {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 0.5rem;
        }

        .task-comment-indicator {
            display: flex;
            align-items: center;
            gap: 4px;
            color: var(--text-muted);
            font-size: 0.75rem;
            flex-shrink: 0;
        }

        .task-comment-indicator svg {
            opacity: 0.7;
        }
        
        /* Processing indicator (agent working on task) */
        .task-processing {
            display: flex;
            align-items: center;
            gap: 8px;
            padding: 6px 10px;
            margin: 8px 0;
            background: linear-gradient(90deg, rgba(99, 102, 241, 0.15), rgba(59, 130, 246, 0.15));
            border-radius: 6px;
            font-size: 0.75rem;
            color: var(--accent-blue);
            animation: processingPulse 2s ease-in-out infinite;
        }
        
        @keyframes processingPulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.7; }
        }
        
        .processing-spinner {
            width: 14px;
            height: 14px;
            border: 2px solid rgba(99, 102, 241, 0.3);
            border-top-color: var(--accent);
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }
        
        @keyframes spin {
            to { transform: rotate(360deg); }
        }

        .task-tags {
            display: flex;
            gap: 0.375rem;
            flex-wrap: wrap;
        }

        .task-tag {
            padding: 0.125rem 0.5rem;
            border-radius: 4px;
            font-size: 0.75rem;
            background: var(--bg-secondary);
            /* Prevent other class rules from affecting tag size */
            min-height: auto !important;
            height: auto !important;
            display: inline-block;
        }

        .task-tag.linkedin { background: #0077b520; color: #0077b5; }
        .task-tag.project-a { background: #10b98120; color: #10b981; }
        .task-tag.project-b { background: #8b5cf620; color: #8b5cf6; }
        .task-tag.system { background: #6b728020; color: #9ca3af; }

        .tag-chip {
            display: inline-flex;
            align-items: center;
            gap: 4px;
            padding: 4px 8px;
            background: var(--bg-secondary);
            border: 1px solid var(--border-color);
            border-radius: 16px;
            font-size: 0.8rem;
        }
        .tag-chip .tag-remove {
            cursor: pointer;
            opacity: 0.6;
            font-size: 0.9rem;
        }
        .tag-chip .tag-remove:hover {
            opacity: 1;
            color: #ef4444;
        }

        .btn-icon {
            background: none;
            border: none;
            font-size: 1.2rem;
            cursor: pointer;
            padding: 4px 8px;
            border-radius: 4px;
            transition: background 0.2s;
        }
        .btn-icon:hover {
            background: var(--bg-secondary);
        }

        .project-item {
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 10px 12px;
            background: var(--bg-secondary);
            border-radius: 8px;
            margin-bottom: 8px;
        }
        .project-item .project-icon {
            font-size: 1.2rem;
        }
        .project-item .project-color {
            width: 16px;
            height: 16px;
            border-radius: 50%;
        }
        .project-item .project-name {
            flex: 1;
            font-weight: 500;
        }
        .project-item .project-id {
            color: var(--text-secondary);
            font-size: 0.8rem;
        }
        .project-item .project-actions {
            display: flex;
            gap: 4px;
        }
        .project-item .project-actions button {
            background: none;
            border: none;
            cursor: pointer;
            padding: 4px;
            border-radius: 4px;
            opacity: 0.6;
        }
        .project-item .project-actions button:hover {
            opacity: 1;
            background: var(--bg-primary);
        }

        .emoji-btn {
            width: 36px;
            height: 36px;
            font-size: 1.2rem;
            border: 1px solid var(--border-color);
            background: var(--bg-secondary);
            border-radius: 6px;
            cursor: pointer;
            transition: all 0.15s;
        }
        .emoji-btn:hover {
            background: var(--bg-primary);
            transform: scale(1.1);
        }
        .emoji-btn.selected {
            border-color: var(--accent);
            background: var(--accent);
        }

        .view {
            display: none;
        }
        .view.active {
            display: block;
        }

        .docs-container h2 {
            border-bottom: 1px solid var(--border-color);
            padding-bottom: 0.5rem;
        }
        .docs-container code {
            background: var(--bg-secondary);
            padding: 2px 6px;
            border-radius: 4px;
            font-family: monospace;
        }
        .docs-container details {
            background: var(--bg-secondary);
            padding: 1rem;
            border-radius: 8px;
        }
        .docs-container details summary {
            outline: none;
        }

        .task-date {
            color: var(--text-secondary);
            font-size: 0.75rem;
        }

        .task-subtasks {
            margin-top: 0.75rem;
            padding-top: 0.75rem;
            border-top: 1px solid var(--border);
        }

        .subtask-progress {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.75rem;
            color: var(--text-secondary);
        }

        .progress-bar {
            flex: 1;
            height: 4px;
            background: var(--bg-secondary);
            border-radius: 2px;
            overflow: hidden;
        }

        .progress-fill {
            height: 100%;
            background: var(--accent-green);
            transition: width 0.3s;
        }

        /* Subtasks in Modal */
        .subtasks-list {
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
            margin-bottom: 0.75rem;
            max-height: 200px;
            overflow-y: auto;
        }

        .subtask-item {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.5rem;
            background: var(--bg-secondary);
            border-radius: 4px;
        }

        .subtask-item input[type="checkbox"] {
            width: 18px;
            height: 18px;
            cursor: pointer;
        }

        .subtask-item .subtask-title {
            flex: 1;
            font-size: 0.875rem;
        }

        .subtask-item .subtask-title.done {
            text-decoration: line-through;
            color: var(--text-secondary);
        }

        .subtask-item .subtask-delete {
            background: none;
            border: none;
            color: var(--text-secondary);
            cursor: pointer;
            padding: 0.25rem;
            font-size: 1rem;
            opacity: 0;
            transition: opacity 0.2s;
        }

        .subtask-item:hover .subtask-delete {
            opacity: 1;
        }

        .subtask-item .subtask-delete:hover {
            color: var(--accent-red);
        }

        .subtask-add, .comment-add {
            display: flex;
            gap: 0.5rem;
            align-items: flex-start;
        }

        .subtask-add input, .comment-add textarea {
            flex: 1;
        }

        /* Comments in Modal */
        .comments-list {
            display: flex;
            flex-direction: column;
            gap: 0.75rem;
            margin-bottom: 0.75rem;
            max-height: 200px;
            overflow-y: auto;
        }

        .comment-item {
            padding: 0.75rem;
            background: var(--bg-secondary);
            border-radius: 4px;
        }

        .comment-header {
            display: flex;
            justify-content: space-between;
            margin-bottom: 0.25rem;
        }

        .comment-author {
            font-weight: 500;
            font-size: 0.875rem;
        }

        .comment-time {
            font-size: 0.75rem;
            color: var(--text-secondary);
        }

        .comment-text {
            font-size: 0.875rem;
            color: var(--text-secondary);
        }
        
        /* Learnings Section */
        .learnings-hint {
            font-size: 0.75rem;
            font-weight: 400;
            color: var(--text-secondary);
            margin-left: 0.5rem;
        }
        
        .learnings-list {
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
            margin-bottom: 0.75rem;
            max-height: 200px;
            overflow-y: auto;
        }
        
        .learning-item {
            display: flex;
            flex-direction: column;
            padding: 0.75rem;
            background: var(--bg-secondary);
            border-radius: 6px;
            border-left: 3px solid var(--accent-purple);
        }
        
        .learning-item.pending {
            border-left-color: var(--accent-yellow);
        }
        
        .learning-item.accepted {
            border-left-color: var(--accent-green);
        }
        
        .learning-item.rejected {
            border-left-color: var(--accent-red);
            opacity: 0.6;
        }
        
        .learning-category {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            margin-bottom: 0.5rem;
        }
        
        .learning-category-badge {
            font-size: 0.7rem;
            padding: 0.125rem 0.5rem;
            border-radius: 10px;
            background: rgba(139, 92, 246, 0.2);
            color: var(--accent-purple);
            text-transform: uppercase;
            font-weight: 600;
        }
        
        .learning-category-badge.technical {
            background: rgba(59, 130, 246, 0.2);
            color: var(--accent-blue);
        }
        
        .learning-category-badge.process {
            background: rgba(16, 185, 129, 0.2);
            color: var(--accent-green);
        }
        
        .learning-category-badge.preference {
            background: rgba(245, 158, 11, 0.2);
            color: var(--accent-yellow);
        }
        
        .learning-category-badge.fact {
            background: rgba(139, 92, 246, 0.2);
            color: var(--accent-purple);
        }
        
        .learning-text {
            font-size: 0.875rem;
            margin-bottom: 0.5rem;
            line-height: 1.4;
        }
        
        .learning-tags {
            display: flex;
            flex-wrap: wrap;
            gap: 0.25rem;
            margin-bottom: 0.5rem;
        }
        
        .learning-tag {
            font-size: 0.7rem;
            padding: 0.125rem 0.375rem;
            background: var(--bg-card);
            border-radius: 4px;
            color: var(--text-secondary);
        }
        
        .learning-actions {
            display: flex;
            gap: 0.5rem;
            margin-top: 0.25rem;
        }
        
        .learning-action-btn {
            padding: 0.25rem 0.5rem;
            font-size: 0.75rem;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            transition: all 0.15s;
        }
        
        .learning-action-btn.accept {
            background: rgba(16, 185, 129, 0.2);
            color: var(--accent-green);
        }
        
        .learning-action-btn.accept:hover {
            background: rgba(16, 185, 129, 0.4);
        }
        
        .learning-action-btn.edit {
            background: rgba(59, 130, 246, 0.2);
            color: var(--accent-blue);
        }
        
        .learning-action-btn.edit:hover {
            background: rgba(59, 130, 246, 0.4);
        }
        
        .learning-action-btn.reject {
            background: rgba(239, 68, 68, 0.2);
            color: var(--accent-red);
        }
        
        .learning-action-btn.reject:hover {
            background: rgba(239, 68, 68, 0.4);
        }
        
        .learnings-actions {
            display: flex;
            gap: 0.5rem;
        }
        
        .learnings-empty {
            padding: 1rem;
            text-align: center;
            color: var(--text-secondary);
            font-size: 0.875rem;
            background: var(--bg-secondary);
            border-radius: 6px;
        }

        /* Task Actions (Review buttons) */
        .task-actions {
            display: flex;
            gap: 0.5rem;
            margin-top: 0.75rem;
            padding-top: 0.75rem;
            border-top: 1px solid var(--border);
        }

        .task-action-btn {
            flex: 1;
            padding: 0.375rem 0.5rem;
            border: none;
            border-radius: 4px;
            font-size: 0.75rem;
            cursor: pointer;
            transition: all 0.2s;
        }

        .task-action-btn.done {
            background: rgba(16, 185, 129, 0.2);
            color: var(--accent-green);
        }

        .task-action-btn.done:hover {
            background: rgba(16, 185, 129, 0.4);
        }

        .task-action-btn.backlog {
            background: rgba(245, 158, 11, 0.2);
            color: var(--accent-yellow);
        }

        .task-action-btn.backlog:hover {
            background: rgba(245, 158, 11, 0.4);
        }

        .task-action-btn.archive {
            background: rgba(139, 92, 246, 0.2);
            color: var(--accent-purple);
        }

        .task-action-btn.archive:hover {
            background: rgba(139, 92, 246, 0.4);
        }

        .task-action-btn.unarchive {
            background: rgba(59, 130, 246, 0.2);
            color: var(--accent-blue);
        }

        .task-action-btn.unarchive:hover {
            background: rgba(59, 130, 246, 0.4);
        }

        /* Drag & Drop - Trello-style smooth animations */
        .task-card[draggable="true"] {
            cursor: grab;
            transition: transform 0.2s cubic-bezier(0.2, 0, 0.2, 1),
                        opacity 0.2s ease,
                        margin 0.2s cubic-bezier(0.2, 0, 0.2, 1);
        }

        .task-card.dragging {
            opacity: 0.4;
            cursor: grabbing;
            transform: scale(0.95) rotate(2deg);
            z-index: 1000;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        }

        .column-tasks.drag-over {
            background: rgba(59, 130, 246, 0.05);
            border-radius: 8px;
        }

        /* Smooth gap opening for drop target */
        .task-card.make-space-above {
            margin-top: 60px;
        }

        .task-card.make-space-below {
            margin-bottom: 60px;
        }

        /* Visual drop indicator line */
        .drop-indicator {
            height: 3px;
            background: linear-gradient(90deg, var(--accent), var(--accent-blue));
            border-radius: 2px;
            margin: 2px 0;
            opacity: 0;
            transition: opacity 0.15s ease;
            pointer-events: none;
        }

        .drop-indicator.visible {
            opacity: 1;
        }

        /* Empty column drop zone */
        .column-tasks.drag-over:empty::after {
            content: 'Drop here';
            display: block;
            padding: 40px 20px;
            text-align: center;
            color: var(--accent-blue);
            font-size: 0.875rem;
            border: 2px dashed var(--accent-blue);
            border-radius: 8px;
            opacity: 0.7;
        }

        /* Prevent janky transitions during render */
        .column-tasks.no-transition .task-card {
            transition: none !important;
            animation: none !important;
        }

        /* Activity Feed */
        .activity {
            width: 320px;
            background: var(--bg-secondary);
            border-left: 1px solid var(--border);
            padding: 1rem;
            overflow-y: auto;
            transition: all 0.3s ease;
            position: relative;
        }

        .activity.collapsed {
            width: 0;
            padding: 0;
            border-left: none;
            overflow: hidden;
        }

        .activity-toggle {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 24px;
            height: 24px;
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 4px;
            cursor: pointer;
            color: var(--text-secondary);
            font-size: 0.875rem;
            transition: all 0.2s;
            margin-left: auto;
        }

        .activity-toggle:hover {
            background: var(--border);
            color: var(--text-primary);
        }

        /* Reopen button when collapsed */
        .activity-reopen {
            position: fixed;
            right: 0;
            top: 50%;
            transform: translateY(-50%);
            width: 32px;
            height: 80px;
            background: var(--bg-secondary);
            border: 1px solid var(--border);
            border-right: none;
            border-radius: 8px 0 0 8px;
            cursor: pointer;
            display: none;
            align-items: center;
            justify-content: center;
            color: var(--text-secondary);
            font-size: 0.75rem;
            writing-mode: vertical-rl;
            text-orientation: mixed;
            z-index: 100;
        }

        .activity-reopen:hover {
            background: var(--bg-card);
            color: var(--text-primary);
        }

        .activity.collapsed ~ .activity-reopen,
        body:has(.activity.collapsed) .activity-reopen {
            display: flex;
        }

        .activity-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-weight: 600;
            margin-bottom: 1rem;
            color: var(--text-secondary);
            font-size: 0.875rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        .activity-list {
            display: flex;
            flex-direction: column;
            gap: 1rem;
        }

        .activity-item {
            display: flex;
            gap: 0.75rem;
            font-size: 0.875rem;
        }

        .activity-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            margin-top: 0.375rem;
            flex-shrink: 0;
        }

        .activity-dot.created { background: var(--accent-green); }
        .activity-dot.moved { background: var(--accent-blue); }
        .activity-dot.completed { background: var(--accent-purple); }
        .activity-dot.deleted { background: var(--accent-red); }
        .activity-dot.archive { background: var(--accent-purple); }
        .activity-dot.unarchive { background: var(--accent-blue); }

        .activity-content {
            flex: 1;
        }

        .activity-actor {
            font-weight: 500;
        }

        .activity-action {
            color: var(--text-secondary);
        }

        .activity-task {
            color: var(--accent-blue);
        }

        .activity-time {
            color: var(--text-secondary);
            font-size: 0.75rem;
            margin-top: 0.25rem;
        }

        /* Empty State */
        .empty-state {
            color: var(--text-secondary);
            text-align: center;
            padding: 2rem;
            font-size: 0.875rem;
        }

        /* Modal */
        .modal-overlay {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(0, 0, 0, 0.7);
            display: none;
            justify-content: center;
            align-items: center;
            z-index: 1000;
        }

        .modal-overlay.visible {
            display: flex;
        }

        .modal {
            background: var(--bg-modal);
            border-radius: 12px;
            padding: 2rem;
            max-width: 500px;
            width: 90%;
            max-height: 90vh;
            overflow-y: auto;
            border: 1px solid var(--border);
        }

        .modal-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 1.5rem;
        }

        .modal-title {
            font-size: 1.25rem;
            font-weight: 600;
        }

        .modal-close {
            background: none;
            border: none;
            color: var(--text-secondary);
            font-size: 1.5rem;
            cursor: pointer;
            padding: 0.25rem;
            line-height: 1;
        }

        .modal-close:hover {
            color: var(--text-primary);
        }

        .modal-body {
            margin-bottom: 1.5rem;
        }

        .modal-footer {
            display: flex;
            justify-content: flex-end;
            gap: 0.75rem;
        }

        /* Form Elements */
        .form-group {
            margin-bottom: 1.25rem;
        }

        .form-label {
            display: block;
            margin-bottom: 0.5rem;
            font-weight: 500;
            font-size: 0.875rem;
        }

        .form-input {
            width: 100%;
            padding: 0.75rem;
            border-radius: 6px;
            border: 1px solid var(--border);
            background: var(--bg-card);
            color: var(--text-primary);
            font-size: 0.875rem;
        }

        .form-input:focus {
            outline: none;
            border-color: var(--accent-blue);
        }

        .form-hint {
            margin-top: 0.5rem;
            font-size: 0.75rem;
            color: var(--text-secondary);
        }

        .form-hint a {
            color: var(--accent-blue);
        }

        /* Steps */
        .steps {
            display: flex;
            flex-direction: column;
            gap: 1rem;
            margin-bottom: 1.5rem;
        }

        .step {
            display: flex;
            gap: 1rem;
            align-items: flex-start;
        }

        .step-number {
            width: 28px;
            height: 28px;
            border-radius: 50%;
            background: var(--accent-blue);
            color: white;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.875rem;
            font-weight: 600;
            flex-shrink: 0;
        }

        .step-content {
            flex: 1;
        }

        .step-title {
            font-weight: 500;
            margin-bottom: 0.25rem;
        }

        .step-description {
            font-size: 0.875rem;
            color: var(--text-secondary);
        }

        /* Validation States */
        .validation-loading {
            display: none;
            align-items: center;
            gap: 0.5rem;
            margin-top: 0.5rem;
            font-size: 0.875rem;
            color: var(--text-secondary);
        }

        .validation-loading.visible {
            display: flex;
        }

        .validation-success {
            display: none;
            align-items: center;
            gap: 0.5rem;
            margin-top: 0.5rem;
            font-size: 0.875rem;
            color: var(--accent-green);
        }

        .validation-success.visible {
            display: flex;
        }

        .validation-error {
            display: none;
            align-items: center;
            gap: 0.5rem;
            margin-top: 0.5rem;
            font-size: 0.875rem;
            color: var(--accent-red);
        }

        .validation-error.visible {
            display: flex;
        }

        /* Spinner */
        .spinner {
            width: 16px;
            height: 16px;
            border: 2px solid var(--border);
            border-top-color: var(--accent-blue);
            border-radius: 50%;
            animation: spin 0.8s linear infinite;
        }

        @keyframes spin {
            to { transform: rotate(360deg); }
        }

        /* Toast */
        .toast-container {
            position: fixed;
            bottom: 2rem;
            right: 2rem;
            z-index: 2000;
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
        }

        .toast {
            padding: 1rem 1.5rem;
            border-radius: 8px;
            background: var(--bg-card);
            border: 1px solid var(--border);
            display: flex;
            align-items: center;
            gap: 0.75rem;
            animation: slideIn 0.3s ease;
        }

        .toast.success {
            border-color: var(--accent-green);
        }

        .toast.error {
            border-color: var(--accent-red);
        }

        @keyframes slideIn {
            from {
                transform: translateX(100%);
                opacity: 0;
            }
            to {
                transform: translateX(0);
                opacity: 1;
            }
        }

        /* Mobile Responsive */
        @media (max-width: 768px) {
            .header {
                flex-direction: column;
                gap: 1rem;
                padding: 1rem;
            }

            .header-left {
                flex-direction: column;
                gap: 1rem;
                width: 100%;
            }

            .stats-bar {
                flex-wrap: wrap;
                gap: 1rem;
                padding: 1rem;
            }

            .main {
                flex-direction: column;
                height: auto;
            }

            .kanban {
                padding: 1rem;
                flex-direction: column;
            }

            .column {
                min-width: 100%;
                max-width: 100%;
            }

            .activity {
                width: 100%;
                border-left: none;
                border-top: 1px solid var(--border);
            }
        }

        /* === LOGIN SCREEN === */
        .login-screen {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: linear-gradient(135deg, var(--bg-primary) 0%, #1a1a2e 100%);
            display: flex;
            justify-content: center;
            align-items: center;
            z-index: 9999;
        }

        .login-container {
            text-align: center;
            max-width: 480px;
            width: 90%;
        }

        .login-logo {
            font-size: 4rem;
            margin-bottom: 1rem;
            animation: float 3s ease-in-out infinite;
        }

        @keyframes float {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-10px); }
        }

        .login-title {
            font-size: 2.5rem;
            font-weight: 700;
            color: var(--text-primary);
            margin-bottom: 0.5rem;
        }

        .login-subtitle {
            color: var(--text-secondary);
            margin-bottom: 2rem;
            font-size: 1.1rem;
        }

        .login-card {
            background: var(--bg-secondary);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 2rem;
            text-align: left;
        }

        .login-card h2 {
            color: var(--text-primary);
            margin-bottom: 0.5rem;
            font-size: 1.3rem;
        }

        .login-card > p {
            color: var(--text-secondary);
            margin-bottom: 1.5rem;
        }

        .login-steps {
            margin-bottom: 1.5rem;
        }

        .login-step {
            display: flex;
            gap: 1rem;
            margin-bottom: 1rem;
            align-items: flex-start;
        }

        .login-step-num {
            background: var(--accent);
            color: white;
            width: 24px;
            height: 24px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.8rem;
            font-weight: 600;
            flex-shrink: 0;
        }

        .login-step strong {
            display: block;
            color: var(--text-primary);
            margin-bottom: 2px;
        }

        .login-link {
            color: var(--accent);
            text-decoration: none;
            font-size: 0.9rem;
        }

        .login-link:hover {
            text-decoration: underline;
        }

        .login-hint {
            color: var(--text-muted);
            font-size: 0.85rem;
        }

        .login-form {
            margin-top: 1.5rem;
        }

        .login-input {
            width: 100%;
            padding: 0.875rem 1rem;
            background: var(--bg-tertiary);
            border: 1px solid var(--border);
            border-radius: 8px;
            color: var(--text-primary);
            font-size: 1rem;
            margin-bottom: 1rem;
            box-sizing: border-box;
        }

        .login-input:focus {
            outline: none;
            border-color: var(--accent);
        }

        .login-btn {
            width: 100%;
            padding: 0.875rem 1.5rem;
            background: #238636;
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 0.5rem;
            transition: background 0.2s;
        }

        .login-btn:hover {
            background: #2ea043;
        }

        .login-btn:disabled {
            opacity: 0.6;
            cursor: not-allowed;
        }

        .login-error {
            display: none;
            color: var(--accent-red);
            margin-top: 1rem;
            padding: 0.75rem;
            background: rgba(239, 68, 68, 0.1);
            border-radius: 8px;
            font-size: 0.9rem;
        }

        .login-loading {
            display: none;
            align-items: center;
            justify-content: center;
            gap: 0.5rem;
            margin-top: 1rem;
            color: var(--text-secondary);
        }

        .login-security {
            margin-top: 1.5rem;
            text-align: center;
            color: var(--text-muted);
            font-size: 0.85rem;
        }

        #dashboard {
            min-height: 100vh;
        }

        /* === PEOPLE / COLLABORATORS === */
        .people-container {
            max-width: 1000px;
            margin: 0 auto;
            padding: 2rem;
        }

        .people-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 2rem;
        }

        .people-header h1 {
            font-size: 1.75rem;
            font-weight: 600;
        }

        .people-stats {
            display: flex;
            gap: 1rem;
        }

        .people-stat {
            background: var(--bg-card);
            padding: 0.5rem 1rem;
            border-radius: 8px;
            font-size: 0.875rem;
            color: var(--text-secondary);
        }

        .people-stat strong {
            color: var(--text-primary);
        }

        .collaborators-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
            gap: 1rem;
        }

        .collaborator-card {
            background: var(--bg-card);
            border-radius: 12px;
            padding: 1.25rem;
            display: flex;
            align-items: center;
            gap: 1rem;
            transition: all 0.2s;
            border: 1px solid var(--border);
        }

        .collaborator-card:hover {
            border-color: var(--accent-blue);
            transform: translateY(-2px);
        }

        .collaborator-avatar {
            width: 56px;
            height: 56px;
            border-radius: 50%;
            object-fit: cover;
            border: 2px solid var(--border);
        }

        .collaborator-info {
            flex: 1;
            min-width: 0;
        }

        .collaborator-name {
            font-weight: 600;
            font-size: 1rem;
            margin-bottom: 0.25rem;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }

        .collaborator-username {
            color: var(--text-secondary);
            font-size: 0.875rem;
            margin-bottom: 0.5rem;
        }

        .collaborator-username a {
            color: var(--text-secondary);
            text-decoration: none;
        }

        .collaborator-username a:hover {
            color: var(--accent-blue);
        }

        .collaborator-role {
            display: inline-flex;
            align-items: center;
            gap: 0.35rem;
            padding: 0.25rem 0.6rem;
            border-radius: 12px;
            font-size: 0.75rem;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.02em;
        }

        .role-admin {
            background: rgba(239, 68, 68, 0.15);
            color: #f87171;
        }

        .role-maintain {
            background: rgba(139, 92, 246, 0.15);
            color: #a78bfa;
        }

        .role-write {
            background: rgba(59, 130, 246, 0.15);
            color: #60a5fa;
        }

        .role-triage {
            background: rgba(245, 158, 11, 0.15);
            color: #fbbf24;
        }

        .role-read {
            background: rgba(107, 114, 128, 0.15);
            color: #9ca3af;
        }

        .people-loading {
            text-align: center;
            padding: 4rem 2rem;
            color: var(--text-secondary);
        }

        .people-loading .spinner {
            width: 40px;
            height: 40px;
            border: 3px solid var(--border);
            border-top-color: var(--accent-blue);
            border-radius: 50%;
            animation: spin 1s linear infinite;
            margin: 0 auto 1rem;
        }

        .people-empty {
            text-align: center;
            padding: 4rem 2rem;
            color: var(--text-secondary);
        }

        .people-empty-icon {
            font-size: 3rem;
            margin-bottom: 1rem;
        }

        @keyframes spin {
            to { transform: rotate(360deg); }
        }

        /* =====================================================
           SKILLS TAB - Full Page Layout
           ===================================================== */
        
        /* Skills View Container */
        .skills-view {
            padding: 1.5rem 2rem;
            height: calc(100vh - 120px);
            overflow-y: auto;
        }

        /* Skills Header with Stats */
        .skills-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 1.5rem;
        }

        .skills-stats {
            display: flex;
            gap: 2rem;
        }

        .skills-stat {
            display: flex;
            align-items: baseline;
            gap: 0.5rem;
        }

        .skills-stat-value {
            font-size: 1.5rem;
            font-weight: 600;
        }

        .skills-stat-label {
            color: var(--text-secondary);
            font-size: 0.875rem;
        }

        .skills-header-actions {
            display: flex;
            gap: 0.75rem;
        }

        .btn-clawdhub {
            background: linear-gradient(135deg, #ec4899 0%, #8b5cf6 100%);
            color: white;
            border: none;
        }

        .btn-clawdhub:hover {
            background: linear-gradient(135deg, #db2777 0%, #7c3aed 100%);
        }

        /* Skills Filter Bar */
        .skills-filters {
            display: flex;
            gap: 1rem;
            margin-bottom: 1.5rem;
            flex-wrap: wrap;
            align-items: center;
        }

        .skills-search {
            flex: 1;
            min-width: 200px;
            max-width: 400px;
            position: relative;
        }

        .skills-search-input {
            width: 100%;
            padding: 0.625rem 1rem 0.625rem 2.5rem;
            border: 1px solid var(--border);
            border-radius: 8px;
            background: var(--bg-card);
            color: var(--text-primary);
            font-size: 0.875rem;
        }

        .skills-search-input:focus {
            outline: none;
            border-color: var(--accent-blue);
        }

        .skills-search-icon {
            position: absolute;
            left: 0.75rem;
            top: 50%;
            transform: translateY(-50%);
            color: var(--text-secondary);
        }

        .skills-search-clear {
            position: absolute;
            right: 0.5rem;
            top: 50%;
            transform: translateY(-50%);
            background: none;
            border: none;
            color: var(--text-secondary);
            font-size: 1.25rem;
            cursor: pointer;
            padding: 0.25rem;
            line-height: 1;
            border-radius: 50%;
            transition: all 0.15s ease;
        }

        .skills-search-clear:hover {
            color: var(--text-primary);
            background: rgba(255, 255, 255, 0.1);
        }

        .skills-filter-chips {
            display: flex;
            gap: 0.5rem;
            flex-wrap: wrap;
        }

        .skills-filter-chip {
            padding: 0.375rem 0.75rem;
            border-radius: 20px;
            background: var(--bg-card);
            border: 1px solid var(--border);
            color: var(--text-secondary);
            font-size: 0.8rem;
            cursor: pointer;
            transition: all 0.2s;
        }

        .skills-filter-chip:hover {
            border-color: var(--accent-blue);
        }

        .skills-filter-chip.active {
            background: var(--accent-blue);
            border-color: var(--accent-blue);
            color: white;
        }

        /* Skills Grid Layout */
        .skills-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
            gap: 1rem;
        }

        /* Skills Category Section */
        .skills-category {
            margin-bottom: 2rem;
        }

        .skills-category-header {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            margin-bottom: 1rem;
            padding-bottom: 0.5rem;
            border-bottom: 1px solid var(--border);
        }

        .skills-category-title {
            font-size: 1rem;
            font-weight: 600;
            color: var(--text-primary);
        }

        .skills-category-count {
            font-size: 0.8rem;
            color: var(--text-secondary);
            background: var(--bg-card);
            padding: 0.125rem 0.5rem;
            border-radius: 10px;
        }

        /* Skill Card (Full Version) */
        .skill-card-full {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 1rem;
            cursor: pointer;
            transition: all 0.2s ease;
            display: flex;
            flex-direction: column;
            gap: 0.75rem;
        }

        .skill-card-full:hover {
            border-color: #ec4899;
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(236, 72, 153, 0.15);
        }

        .skill-card-full.disabled {
            opacity: 0.5;
        }

        .skill-card-full.disabled:hover {
            border-color: var(--border);
            transform: none;
            box-shadow: none;
        }

        .skill-card-top {
            display: flex;
            align-items: flex-start;
            justify-content: space-between;
            gap: 0.75rem;
        }

        .skill-card-info {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            flex: 1;
            min-width: 0;
        }

        .skill-card-emoji {
            font-size: 1.5rem;
            flex-shrink: 0;
        }

        .skill-card-title {
            font-weight: 600;
            font-size: 0.95rem;
            color: var(--text-primary);
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }

        .skill-card-desc {
            font-size: 0.85rem;
            color: var(--text-secondary);
            line-height: 1.4;
            display: -webkit-box;
            -webkit-line-clamp: 2;
            -webkit-box-orient: vertical;
            overflow: hidden;
        }

        .skill-card-footer {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.5rem;
        }

        .skill-card-badges {
            display: flex;
            gap: 0.5rem;
            flex-wrap: wrap;
        }

        /* Toggle Switch */
        .skill-toggle {
            position: relative;
            width: 44px;
            height: 24px;
            flex-shrink: 0;
        }

        .skill-toggle input {
            opacity: 0;
            width: 0;
            height: 0;
        }

        .skill-toggle-slider {
            position: absolute;
            cursor: pointer;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background-color: var(--border);
            transition: 0.3s;
            border-radius: 24px;
        }

        .skill-toggle-slider:before {
            position: absolute;
            content: "";
            height: 18px;
            width: 18px;
            left: 3px;
            bottom: 3px;
            background-color: white;
            transition: 0.3s;
            border-radius: 50%;
        }

        .skill-toggle input:checked + .skill-toggle-slider {
            background-color: #10b981;
        }

        .skill-toggle input:checked + .skill-toggle-slider:before {
            transform: translateX(20px);
        }

        /* Install Button for missing deps */
        .skill-install-btn {
            background: linear-gradient(135deg, #6366f1, #8b5cf6);
            color: white;
            border: none;
            padding: 6px 14px;
            border-radius: 6px;
            font-size: 0.85rem;
            font-weight: 500;
            cursor: pointer;
            transition: all 0.2s ease;
            white-space: nowrap;
        }
        
        .skill-install-btn:hover {
            background: linear-gradient(135deg, #4f46e5, #7c3aed);
            transform: scale(1.02);
        }
        
        .skill-card-full.not-installed {
            opacity: 0.75;
            border-color: rgba(99, 102, 241, 0.3);
        }
        
        .skill-card-full.not-installed:hover {
            opacity: 1;
            border-color: rgba(99, 102, 241, 0.5);
        }

        /* Slide-in Panel for Skill Details */
        .skill-panel-overlay {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(0, 0, 0, 0.5);
            opacity: 0;
            visibility: hidden;
            transition: all 0.3s ease;
            z-index: 1000;
        }

        .skill-panel-overlay.visible {
            opacity: 1;
            visibility: visible;
        }

        .skill-panel {
            position: fixed;
            top: 0;
            right: 0;
            width: 480px;
            max-width: 90vw;
            height: 100vh;
            background: var(--bg-secondary);
            border-left: 1px solid var(--border);
            transform: translateX(100%);
            transition: transform 0.3s ease;
            z-index: 1001;
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }

        .skill-panel.visible {
            transform: translateX(0);
        }

        .skill-panel-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 1rem 1.5rem;
            border-bottom: 1px solid var(--border);
            background: var(--bg-card);
        }

        .skill-panel-title {
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }

        .skill-panel-title-emoji {
            font-size: 1.5rem;
        }

        .skill-panel-title-text {
            font-size: 1.1rem;
            font-weight: 600;
        }

        .skill-panel-close {
            background: none;
            border: none;
            color: var(--text-secondary);
            font-size: 1.5rem;
            cursor: pointer;
            padding: 0.25rem;
            line-height: 1;
            border-radius: 4px;
            transition: all 0.2s;
        }

        .skill-panel-close:hover {
            color: var(--text-primary);
            background: var(--bg-card);
        }

        .skill-panel-content {
            flex: 1;
            overflow-y: auto;
            padding: 1.5rem;
        }

        .skill-panel-section {
            margin-bottom: 1.5rem;
        }

        .skill-panel-section-title {
            font-size: 0.8rem;
            font-weight: 600;
            text-transform: uppercase;
            color: var(--text-secondary);
            margin-bottom: 0.75rem;
            letter-spacing: 0.5px;
        }

        .skill-panel-footer {
            padding: 1rem 1.5rem;
            border-top: 1px solid var(--border);
            background: var(--bg-card);
            display: flex;
            gap: 0.75rem;
        }

        /* Mobile: List Layout */
        @media (max-width: 768px) {
            .skills-view {
                padding: 1rem;
            }

            .skills-header {
                flex-direction: column;
                align-items: flex-start;
                gap: 1rem;
            }

            .skills-stats {
                gap: 1rem;
            }

            .skills-stat-value {
                font-size: 1.25rem;
            }

            .skills-filters {
                flex-direction: column;
                align-items: stretch;
            }

            .skills-search {
                max-width: none;
            }

            .skills-grid {
                grid-template-columns: 1fr;
                gap: 0.75rem;
            }

            .skill-card-full {
                padding: 0.875rem;
            }

            .skill-panel {
                width: 100%;
                max-width: 100%;
            }
        }

        /* Tablet: 2 columns */
        @media (min-width: 769px) and (max-width: 1024px) {
            .skills-grid {
                grid-template-columns: repeat(2, 1fr);
            }
        }

        /* Large Desktop: 4 columns */
        @media (min-width: 1400px) {
            .skills-grid {
                grid-template-columns: repeat(4, 1fr);
            }
        }

        /* Empty State for Skills */
        .skills-empty {
            text-align: center;
            padding: 4rem 2rem;
            color: var(--text-secondary);
        }

        .skills-empty-icon {
            font-size: 4rem;
            margin-bottom: 1rem;
        }

        .skills-empty-title {
            font-size: 1.25rem;
            font-weight: 600;
            color: var(--text-primary);
            margin-bottom: 0.5rem;
        }

        .skills-empty-text {
            max-width: 400px;
            margin: 0 auto;
        }

        /* ============================= */
        /* BRAIN TAB - Memory Management */
        /* ============================= */
        
        .brain-view {
            display: flex;
            height: calc(100vh - 60px);
            background: var(--bg-primary);
        }
        
        /* Brain Explorer (Left Panel) */
        .brain-explorer {
            width: 280px;
            min-width: 280px;
            background: var(--bg-secondary);
            border-right: 1px solid var(--border);
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }
        
        .brain-explorer-header {
            padding: 1rem;
            border-bottom: 1px solid var(--border);
            display: flex;
            flex-direction: column;
            gap: 0.75rem;
        }
        
        .brain-explorer-title {
            font-size: 0.875rem;
            font-weight: 600;
            text-transform: uppercase;
            color: var(--text-secondary);
            letter-spacing: 0.05em;
        }
        
        .brain-search {
            position: relative;
        }
        
        .brain-search input {
            width: 100%;
            padding: 0.5rem 0.75rem 0.5rem 2rem;
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 6px;
            color: var(--text-primary);
            font-size: 0.875rem;
        }
        
        .brain-search input:focus {
            outline: none;
            border-color: var(--accent-blue);
        }
        
        .brain-search-icon {
            position: absolute;
            left: 0.5rem;
            top: 50%;
            transform: translateY(-50%);
            color: var(--text-secondary);
            font-size: 0.875rem;
        }
        
        /* File Tree */
        .brain-file-tree {
            flex: 1;
            overflow-y: auto;
            padding: 0.5rem;
        }
        
        .brain-file-group {
            margin-bottom: 0.5rem;
        }
        
        .brain-file-group-header {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.375rem 0.5rem;
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
            color: var(--text-secondary);
            cursor: pointer;
        }
        
        .brain-file-group-header:hover {
            color: var(--text-primary);
        }
        
        .brain-file-item {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.5rem 0.75rem;
            margin: 2px 0;
            border-radius: 6px;
            cursor: pointer;
            font-size: 0.875rem;
            color: var(--text-secondary);
            transition: all 0.15s;
        }
        
        .brain-file-item:hover {
            background: var(--bg-card);
            color: var(--text-primary);
        }
        
        .brain-file-item.active {
            background: var(--accent-blue);
            color: white;
        }
        
        .brain-file-item.modified::after {
            content: '•';
            color: var(--accent-yellow);
            margin-left: auto;
        }
        
        .brain-file-icon {
            font-size: 1rem;
        }
        
        .brain-file-name {
            flex: 1;
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }
        
        .brain-file-date {
            font-size: 0.7rem;
            color: var(--text-secondary);
        }
        
        /* Tag Cloud */
        .brain-tags {
            padding: 1rem;
            border-top: 1px solid var(--border);
        }
        
        .brain-tags-title {
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
            color: var(--text-secondary);
            margin-bottom: 0.75rem;
        }
        
        .brain-tag-cloud {
            display: flex;
            flex-wrap: wrap;
            gap: 0.375rem;
        }
        
        .brain-tag {
            padding: 0.25rem 0.5rem;
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            font-size: 0.75rem;
            color: var(--text-secondary);
            cursor: pointer;
            transition: all 0.15s;
        }
        
        .brain-tag:hover {
            border-color: var(--accent-blue);
            color: var(--accent-blue);
        }
        
        .brain-tag.active {
            background: var(--accent-blue);
            border-color: var(--accent-blue);
            color: white;
        }
        
        /* Filter Status */
        .brain-filter-status {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.5rem 0.75rem;
            margin-bottom: 0.5rem;
            background: var(--bg-card);
            border-radius: 6px;
            font-size: 0.75rem;
            color: var(--text-secondary);
        }
        
        .brain-filter-tag {
            background: var(--accent-blue);
            color: white;
            padding: 0.125rem 0.375rem;
            border-radius: 4px;
        }
        
        .brain-filter-query {
            background: var(--accent-purple);
            color: white;
            padding: 0.125rem 0.375rem;
            border-radius: 4px;
        }
        
        .brain-filter-clear {
            margin-left: auto;
            padding: 0.25rem 0.5rem;
            background: transparent;
            border: 1px solid var(--border);
            border-radius: 4px;
            color: var(--text-secondary);
            cursor: pointer;
            font-size: 0.7rem;
        }
        
        .brain-filter-clear:hover {
            color: var(--text-primary);
            border-color: var(--accent-red);
        }
        
        /* File Item with search matches */
        .brain-file-item {
            flex-direction: column;
            align-items: stretch;
        }
        
        .brain-file-item-header {
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        .brain-file-item.has-match {
            border-left: 2px solid var(--accent-purple);
            padding-left: calc(0.75rem - 2px);
        }
        
        .brain-file-match-count {
            margin-left: auto;
            font-size: 0.65rem;
            background: var(--accent-purple);
            color: white;
            padding: 0.125rem 0.375rem;
            border-radius: 8px;
            min-width: 1.25rem;
            text-align: center;
        }
        
        .brain-file-matches {
            padding-left: 1.5rem;
            margin-top: 0.25rem;
        }
        
        .brain-file-match {
            display: flex;
            gap: 0.5rem;
            font-size: 0.7rem;
            color: var(--text-secondary);
            padding: 0.125rem 0;
        }
        
        .brain-file-match-line {
            color: var(--accent-purple);
            font-weight: 500;
            min-width: 2.5rem;
        }
        
        .brain-file-match-text {
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }
        
        /* Brain Editor (Center Panel) */
        .brain-editor {
            flex: 1;
            display: flex;
            flex-direction: column;
            min-width: 0;
        }
        
        .brain-editor-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0.75rem 1rem;
            background: var(--bg-secondary);
            border-bottom: 1px solid var(--border);
        }
        
        .brain-editor-tabs {
            display: flex;
            gap: 0.25rem;
        }
        
        .brain-editor-tab {
            display: flex;
            align-items: center;
            gap: 0.375rem;
            padding: 0.5rem 0.75rem;
            background: transparent;
            border: none;
            border-radius: 6px;
            color: var(--text-secondary);
            font-size: 0.875rem;
            cursor: pointer;
            transition: all 0.15s;
        }
        
        .brain-editor-tab:hover {
            background: var(--bg-card);
            color: var(--text-primary);
        }
        
        .brain-editor-tab.active {
            background: var(--bg-card);
            color: var(--text-primary);
        }
        
        .brain-editor-tab-close {
            margin-left: 0.25rem;
            opacity: 0.5;
            font-size: 0.875rem;
        }
        
        .brain-editor-tab-close:hover {
            opacity: 1;
        }
        
        .brain-editor-actions {
            display: flex;
            gap: 0.5rem;
        }
        
        .brain-editor-toolbar {
            display: flex;
            align-items: center;
            gap: 0.25rem;
            padding: 0.5rem 1rem;
            background: var(--bg-secondary);
            border-bottom: 1px solid var(--border);
        }
        
        .brain-toolbar-btn {
            padding: 0.375rem 0.5rem;
            background: transparent;
            border: none;
            border-radius: 4px;
            color: var(--text-secondary);
            cursor: pointer;
            font-size: 0.875rem;
            transition: all 0.15s;
        }
        
        .brain-toolbar-btn:hover {
            background: var(--bg-card);
            color: var(--text-primary);
        }
        
        .brain-toolbar-divider {
            width: 1px;
            height: 20px;
            background: var(--border);
            margin: 0 0.5rem;
        }
        
        .brain-editor-content {
            flex: 1;
            display: flex;
            overflow: hidden;
        }
        
        .brain-textarea {
            flex: 1;
            padding: 1rem;
            background: var(--bg-primary);
            border: none;
            color: var(--text-primary);
            font-family: 'SF Mono', 'Menlo', 'Monaco', monospace;
            font-size: 0.875rem;
            line-height: 1.6;
            resize: none;
        }
        
        .brain-textarea:focus {
            outline: none;
        }
        
        .brain-preview {
            flex: 1;
            padding: 1rem;
            overflow-y: auto;
            background: var(--bg-primary);
            border-left: 1px solid var(--border);
        }
        
        .brain-preview.hidden {
            display: none;
        }
        
        .brain-editor-footer {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0.5rem 1rem;
            background: var(--bg-secondary);
            border-top: 1px solid var(--border);
            font-size: 0.75rem;
            color: var(--text-secondary);
        }
        
        .brain-footer-left {
            display: flex;
            gap: 1rem;
        }
        
        .brain-footer-right {
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        /* Brain Changelog (Right Panel) */
        .brain-changelog {
            width: 320px;
            min-width: 320px;
            background: var(--bg-secondary);
            border-left: 1px solid var(--border);
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }
        
        .brain-changelog.collapsed {
            width: 40px;
            min-width: 40px;
        }
        
        .brain-changelog-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 1rem;
            border-bottom: 1px solid var(--border);
        }
        
        .brain-changelog-title {
            font-size: 0.875rem;
            font-weight: 600;
            text-transform: uppercase;
            color: var(--text-secondary);
            letter-spacing: 0.05em;
        }
        
        .brain-changelog-toggle {
            background: transparent;
            border: none;
            color: var(--text-secondary);
            cursor: pointer;
            padding: 0.25rem;
            border-radius: 4px;
        }
        
        .brain-changelog-toggle:hover {
            background: var(--bg-card);
            color: var(--text-primary);
        }
        
        .brain-changelog-list {
            flex: 1;
            overflow-y: auto;
            padding: 0.5rem;
        }
        
        .brain-changelog-item {
            padding: 0.75rem;
            margin-bottom: 0.5rem;
            background: var(--bg-card);
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.15s;
        }
        
        .brain-changelog-item:hover {
            background: var(--border);
        }
        
        .brain-changelog-item-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 0.375rem;
        }
        
        .brain-changelog-author {
            display: flex;
            align-items: center;
            gap: 0.375rem;
            font-size: 0.75rem;
            color: var(--text-secondary);
        }
        
        .brain-changelog-author-icon {
            width: 18px;
            height: 18px;
            border-radius: 50%;
            background: var(--accent-blue);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.625rem;
        }
        
        .brain-changelog-author.clawdbot .brain-changelog-author-icon {
            background: var(--accent-purple);
        }
        
        .brain-changelog-date {
            font-size: 0.7rem;
            color: var(--text-secondary);
        }
        
        .brain-changelog-message {
            font-size: 0.8125rem;
            color: var(--text-primary);
            line-height: 1.4;
        }
        
        .brain-changelog-files {
            margin-top: 0.375rem;
            font-size: 0.7rem;
            color: var(--text-secondary);
        }
        
        /* Knowledge Builder Modal */
        .brain-knowledge-builder {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(0, 0, 0, 0.8);
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 1000;
            opacity: 0;
            visibility: hidden;
            transition: all 0.2s;
        }
        
        .brain-knowledge-builder.visible {
            opacity: 1;
            visibility: visible;
        }
        
        .brain-kb-modal {
            width: 600px;
            max-width: 90vw;
            max-height: 80vh;
            background: var(--bg-modal);
            border-radius: 12px;
            border: 1px solid var(--border);
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }
        
        .brain-kb-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 1rem 1.25rem;
            border-bottom: 1px solid var(--border);
        }
        
        .brain-kb-title {
            font-size: 1rem;
            font-weight: 600;
        }
        
        .brain-kb-close {
            background: transparent;
            border: none;
            color: var(--text-secondary);
            font-size: 1.25rem;
            cursor: pointer;
            padding: 0.25rem;
        }
        
        .brain-kb-content {
            flex: 1;
            padding: 1.25rem;
            overflow-y: auto;
        }
        
        .brain-kb-input {
            width: 100%;
            min-height: 120px;
            padding: 0.75rem;
            background: var(--bg-secondary);
            border: 1px solid var(--border);
            border-radius: 8px;
            color: var(--text-primary);
            font-size: 0.875rem;
            resize: vertical;
            margin-bottom: 1rem;
        }
        
        .brain-kb-input:focus {
            outline: none;
            border-color: var(--accent-blue);
        }
        
        .brain-kb-result {
            background: var(--bg-secondary);
            border-radius: 8px;
            padding: 1rem;
            margin-top: 1rem;
        }
        
        .brain-kb-result-label {
            font-size: 0.75rem;
            text-transform: uppercase;
            color: var(--text-secondary);
            margin-bottom: 0.5rem;
        }
        
        .brain-kb-footer {
            display: flex;
            justify-content: flex-end;
            gap: 0.5rem;
            padding: 1rem 1.25rem;
            border-top: 1px solid var(--border);
        }
        
        .brain-kb-loading {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            color: var(--text-secondary);
        }
        
        .brain-kb-loading::before {
            content: '';
            width: 16px;
            height: 16px;
            border: 2px solid var(--border);
            border-top-color: var(--accent-blue);
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }
        
        @keyframes spin {
            to { transform: rotate(360deg); }
        }
        
        /* AI Settings Modal */
        .brain-ai-settings {
            position: fixed;
            inset: 0;
            background: rgba(0, 0, 0, 0.8);
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 2000;
            opacity: 0;
            visibility: hidden;
            transition: all 0.2s;
        }
        
        .brain-ai-settings.visible {
            opacity: 1;
            visibility: visible;
        }
        
        .brain-ai-settings-modal {
            background: var(--bg-card);
            border-radius: 12px;
            width: 100%;
            max-width: 450px;
            border: 1px solid var(--border);
        }
        
        .brain-ai-settings-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 1rem 1.25rem;
            border-bottom: 1px solid var(--border);
        }
        
        .brain-ai-settings-title {
            font-weight: 600;
        }
        
        .brain-ai-settings-content {
            padding: 1.25rem;
        }
        
        .brain-ai-settings-field {
            margin-bottom: 1rem;
        }
        
        .brain-ai-settings-field label {
            display: block;
            font-size: 0.875rem;
            color: var(--text-secondary);
            margin-bottom: 0.5rem;
        }
        
        .brain-ai-settings-field input,
        .brain-ai-settings-field select {
            width: 100%;
            padding: 0.5rem 0.75rem;
            background: var(--bg-secondary);
            border: 1px solid var(--border);
            border-radius: 6px;
            color: var(--text-primary);
            font-size: 0.875rem;
        }
        
        .brain-ai-settings-field input:focus,
        .brain-ai-settings-field select:focus {
            outline: none;
            border-color: var(--accent-blue);
        }
        
        .brain-ai-settings-hint {
            font-size: 0.75rem;
            color: var(--text-secondary);
            margin-top: 0.375rem;
        }
        
        .brain-ai-settings-footer {
            display: flex;
            justify-content: flex-end;
            gap: 0.5rem;
            padding: 1rem 1.25rem;
            border-top: 1px solid var(--border);
        }
        
        .brain-ai-status {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.5rem 0.75rem;
            background: var(--bg-secondary);
            border-radius: 6px;
            font-size: 0.75rem;
            margin-bottom: 1rem;
        }
        
        .brain-ai-status.connected {
            background: rgba(16, 185, 129, 0.15);
            color: var(--accent-green);
        }
        
        .brain-ai-status.disconnected {
            background: rgba(245, 158, 11, 0.15);
            color: var(--accent-yellow);
        }
        
        /* Diff View Modal */
        .brain-diff-modal {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(0, 0, 0, 0.85);
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 1001;
            opacity: 0;
            visibility: hidden;
            transition: all 0.2s;
        }
        
        .brain-diff-modal.visible {
            opacity: 1;
            visibility: visible;
        }
        
        .brain-diff-container {
            width: 800px;
            max-width: 95vw;
            max-height: 85vh;
            background: var(--bg-modal);
            border-radius: 12px;
            border: 1px solid var(--border);
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }
        
        .brain-diff-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 1rem 1.25rem;
            border-bottom: 1px solid var(--border);
        }
        
        .brain-diff-title {
            font-size: 1rem;
            font-weight: 600;
        }
        
        .brain-diff-meta {
            font-size: 0.75rem;
            color: var(--text-secondary);
            margin-top: 0.25rem;
        }
        
        .brain-diff-close {
            background: transparent;
            border: none;
            color: var(--text-secondary);
            font-size: 1.5rem;
            cursor: pointer;
            padding: 0.25rem 0.5rem;
            border-radius: 4px;
        }
        
        .brain-diff-close:hover {
            background: var(--bg-card);
            color: var(--text-primary);
        }
        
        .brain-diff-content {
            flex: 1;
            overflow-y: auto;
            padding: 1rem;
        }
        
        .brain-diff-file {
            margin-bottom: 1.5rem;
        }
        
        .brain-diff-file-header {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.5rem 0.75rem;
            background: var(--bg-secondary);
            border-radius: 6px 6px 0 0;
            border: 1px solid var(--border);
            border-bottom: none;
            font-size: 0.875rem;
            font-weight: 500;
        }
        
        .brain-diff-stats {
            margin-left: auto;
            display: flex;
            gap: 0.5rem;
            font-size: 0.75rem;
        }
        
        .brain-diff-stats-add {
            color: #4ade80;
        }
        
        .brain-diff-stats-del {
            color: #f87171;
        }
        
        .brain-diff-lines {
            font-family: 'SF Mono', Consolas, monospace;
            font-size: 0.8125rem;
            line-height: 1.5;
            border: 1px solid var(--border);
            border-radius: 0 0 6px 6px;
            overflow: hidden;
        }
        
        .brain-diff-line {
            display: flex;
            padding: 0 0.75rem;
            min-height: 1.5em;
        }
        
        .brain-diff-line.add {
            background: rgba(74, 222, 128, 0.1);
        }
        
        .brain-diff-line.del {
            background: rgba(248, 113, 113, 0.1);
        }
        
        .brain-diff-line.hunk {
            background: rgba(96, 165, 250, 0.1);
            color: var(--text-secondary);
            font-style: italic;
        }
        
        .brain-diff-line-num {
            width: 40px;
            text-align: right;
            padding-right: 0.75rem;
            color: var(--text-secondary);
            user-select: none;
            flex-shrink: 0;
        }
        
        .brain-diff-line-content {
            flex: 1;
            white-space: pre-wrap;
            word-break: break-all;
        }
        
        .brain-diff-line-prefix {
            width: 1.25rem;
            flex-shrink: 0;
            user-select: none;
        }
        
        .brain-diff-line.add .brain-diff-line-prefix {
            color: #4ade80;
        }
        
        .brain-diff-line.del .brain-diff-line-prefix {
            color: #f87171;
        }
        
        .brain-diff-loading {
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 3rem;
            color: var(--text-secondary);
        }
        
        /* Memory Merge Modal */
        .brain-merge-modal {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(0, 0, 0, 0.85);
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 1001;
            opacity: 0;
            visibility: hidden;
            transition: all 0.2s;
        }
        
        .brain-merge-modal.visible {
            opacity: 1;
            visibility: visible;
        }
        
        .brain-merge-container {
            width: 600px;
            max-width: 95vw;
            max-height: 85vh;
            background: var(--bg-modal);
            border-radius: 12px;
            border: 1px solid var(--border);
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }
        
        .brain-merge-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 1rem 1.25rem;
            border-bottom: 1px solid var(--border);
        }
        
        .brain-merge-title {
            font-size: 1rem;
            font-weight: 600;
        }
        
        .brain-merge-content {
            flex: 1;
            overflow-y: auto;
            padding: 1.25rem;
        }
        
        .brain-merge-files {
            max-height: 200px;
            overflow-y: auto;
            border: 1px solid var(--border);
            border-radius: 8px;
            margin-bottom: 1rem;
        }
        
        .brain-merge-file {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            padding: 0.75rem 1rem;
            border-bottom: 1px solid var(--border);
            cursor: pointer;
            transition: background 0.15s;
        }
        
        .brain-merge-file:last-child {
            border-bottom: none;
        }
        
        .brain-merge-file:hover {
            background: var(--bg-card);
        }
        
        .brain-merge-file input[type="checkbox"] {
            width: 18px;
            height: 18px;
            accent-color: var(--accent-blue);
        }
        
        .brain-merge-file-info {
            flex: 1;
        }
        
        .brain-merge-file-name {
            font-size: 0.875rem;
            font-weight: 500;
        }
        
        .brain-merge-file-meta {
            font-size: 0.75rem;
            color: var(--text-secondary);
        }
        
        .brain-merge-options {
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
            margin-bottom: 1rem;
        }
        
        .brain-merge-checkbox {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.875rem;
            color: var(--text-secondary);
            cursor: pointer;
        }
        
        .brain-merge-checkbox input {
            width: 16px;
            height: 16px;
            accent-color: var(--accent-blue);
        }
        
        .brain-merge-preview {
            background: var(--bg-secondary);
            border: 1px solid var(--border);
            border-radius: 8px;
            padding: 1rem;
        }
        
        .brain-merge-preview-label {
            font-size: 0.75rem;
            font-weight: 600;
            color: var(--text-secondary);
            margin-bottom: 0.5rem;
            text-transform: uppercase;
        }
        
        .brain-merge-preview-content {
            font-family: 'SF Mono', Consolas, monospace;
            font-size: 0.8125rem;
            white-space: pre-wrap;
            max-height: 200px;
            overflow-y: auto;
        }
        
        .brain-merge-footer {
            display: flex;
            justify-content: flex-end;
            gap: 0.5rem;
            padding: 1rem 1.25rem;
            border-top: 1px solid var(--border);
        }
        
        /* Empty State */
        .brain-empty {
            flex: 1;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            color: var(--text-secondary);
            padding: 2rem;
        }
        
        .brain-empty-icon {
            font-size: 4rem;
            margin-bottom: 1rem;
        }
        
        .brain-empty-title {
            font-size: 1.25rem;
            font-weight: 600;
            color: var(--text-primary);
            margin-bottom: 0.5rem;
        }
        
        .brain-empty-text {
            text-align: center;
            max-width: 400px;
        }
        
        /* Responsive */
        @media (max-width: 1024px) {
            .brain-changelog {
                display: none;
            }
        }
        
        @media (max-width: 768px) {
            .brain-view {
                flex-direction: column;
            }
            
            .brain-explorer {
                width: 100%;
                min-width: 100%;
                max-height: 200px;
            }
        }
```

### data/demo-crons.json

```json
{
  "crons": [
    {
      "id": "cron_test_sync_001",
      "name": "Cron Sync Test",
      "emoji": "🧪",
      "prompt": "Dies ist ein Test-Cron vom Dashboard. Bitte antworte mit: Cron Sync funktioniert!",
      "schedule": "0 9 * * 1-5",
      "enabled": true,
      "sessionTarget": "isolated",
      "deliverTo": {
        "channel": "slack",
        "to": "D0AB166NZ6X"
      }
    }
  ],
  "version": 1,
  "lastUpdated": "2026-02-09T16:50:00.000Z"
}
```

### data/demo-tasks.json

```json
{
  "tasks": [
    {
      "id": "task_api_v2",
      "title": "🚀 Launch API v2.0 with GraphQL Support",
      "description": "Major API upgrade introducing GraphQL alongside REST.\n\n**Scope:**\n- GraphQL schema design\n- Query/mutation resolvers\n- Authentication middleware\n- Rate limiting\n- Documentation\n\n**Resources:**\n- [GraphQL Spec](https://graphql.org/)\n- [Apollo Server Docs](https://apollographql.com/docs/)",
      "status": "done",
      "priority": "high",
      "project": "backend",
      "tags": [
        "api",
        "graphql",
        "v2"
      ],
      "createdAt": "2026-01-28T09:00:00.000Z",
      "updatedAt": "2026-02-01T14:30:00.000Z",
      "processingStartedAt": "2026-02-01T23:45:00.000Z",
      "subtasks": [
        {
          "id": "sub1",
          "title": "Design GraphQL schema",
          "done": true
        },
        {
          "id": "sub2",
          "title": "Implement query resolvers",
          "done": true
        },
        {
          "id": "sub3",
          "title": "Implement mutation resolvers",
          "done": false
        },
        {
          "id": "sub4",
          "title": "Add authentication layer",
          "done": false
        },
        {
          "id": "sub5",
          "title": "Write API documentation",
          "done": false
        },
        {
          "id": "sub6",
          "title": "Performance testing",
          "done": false
        }
      ],
      "comments": [
        {
          "author": "AI Assistant",
          "text": "📋 **Implementation Plan**\n\n**Phase 1: Schema Design** ✅\n- Defined types for User, Project, Task, Comment\n- Added input types for mutations\n- Implemented custom scalars (DateTime, JSON)\n\n**Phase 2: Resolvers** (in progress)\n- Query resolvers complete\n- Working on mutations now",
          "createdAt": "2026-02-01T10:15:00.000Z"
        },
        {
          "author": "AI Assistant",
          "text": "⚡ **Progress Update**\n\nMutation resolvers 70% complete:\n- `createProject` ✅\n- `updateProject` ✅\n- `deleteProject` ✅\n- `createTask` 🔄 in progress\n\nETA: ~2 hours for remaining mutations.",
          "createdAt": "2026-02-01T23:50:00.000Z"
        }
      ],
      "sortOrder": 0,
      "archived": true,
      "archivedAt": "2026-02-02T23:30:31.992Z"
    },
    {
      "id": "task_mobile_push",
      "title": "📱 Implement Push Notifications for Mobile App",
      "description": "Add push notification support for iOS and Android.\n\n**Requirements:**\n- Firebase Cloud Messaging integration\n- iOS APNs setup\n- Notification preferences UI\n- Background sync\n\n**Priority notifications:**\n- Task assignments\n- Due date reminders\n- Mentions in comments",
      "status": "done",
      "priority": "high",
      "project": "mobile",
      "tags": [
        "mobile",
        "notifications",
        "firebase"
      ],
      "createdAt": "2026-01-30T11:00:00.000Z",
      "updatedAt": "2026-02-01T16:00:00.000Z",
      "subtasks": [
        {
          "id": "sub1",
          "title": "Set up Firebase project",
          "done": true
        },
        {
          "id": "sub2",
          "title": "Configure iOS APNs certificates",
          "done": true
        },
        {
          "id": "sub3",
          "title": "Implement Android notification handler",
          "done": true
        },
        {
          "id": "sub4",
          "title": "Build notification preferences screen",
          "done": false
        },
        {
          "id": "sub5",
          "title": "Test on physical devices",
          "done": false
        }
      ],
      "comments": [
        {
          "author": "AI Assistant",
          "text": "✅ Firebase and APNs configured. Android handler working. Moving to preferences UI next.",
          "createdAt": "2026-02-01T15:30:00.000Z"
        }
      ],
      "completedAt": "2026-02-02T23:30:17.213Z",
      "sortOrder": 2,
      "archived": true,
      "archivedAt": "2026-02-02T23:30:31.992Z"
    },
    {
      "id": "task_security_audit",
      "title": "🔒 Q1 Security Audit & Penetration Testing",
      "description": "Comprehensive security review of all production systems.\n\n**Scope:**\n- OWASP Top 10 assessment\n- Dependency vulnerability scan\n- Authentication flow review\n- API endpoint security\n- Infrastructure hardening\n\n**Compliance:** SOC 2 Type II preparation",
      "status": "done",
      "priority": "critical",
      "project": "security",
      "tags": [
        "security",
        "audit",
        "compliance"
      ],
      "createdAt": "2026-01-15T08:00:00.000Z",
      "updatedAt": "2026-02-01T18:00:00.000Z",
      "subtasks": [
        {
          "id": "sub1",
          "title": "Run automated vulnerability scans",
          "done": true
        },
        {
          "id": "sub2",
          "title": "Manual penetration testing",
          "done": true
        },
        {
          "id": "sub3",
          "title": "Review authentication flows",
          "done": true
        },
        {
          "id": "sub4",
          "title": "Check API rate limiting",
          "done": true
        },
        {
          "id": "sub5",
          "title": "Document findings",
          "done": true
        },
        {
          "id": "sub6",
          "title": "Create remediation plan",
          "done": true
        }
      ],
      "comments": [
        {
          "author": "AI Assistant",
          "text": "🔍 **Audit Complete**\n\n**Findings:**\n- 0 Critical vulnerabilities\n- 2 Medium (patched)\n- 5 Low (documented)\n\n**Recommendations:**\n1. Upgrade bcrypt to v5.1\n2. Add rate limiting to /auth endpoints\n3. Enable HSTS preloading\n\nFull report attached to task.",
          "createdAt": "2026-02-01T17:45:00.000Z"
        }
      ],
      "completedAt": "2026-02-02T23:29:53.292Z",
      "archived": true,
      "archivedAt": "2026-02-02T23:29:55.475Z",
      "sortOrder": 0
    },
    {
      "id": "task_ml_recommendations",
      "title": "🤖 Build ML-Powered Recommendation Engine",
      "description": "Implement personalized content recommendations using collaborative filtering.\n\n**Algorithm:**\n- Matrix factorization (ALS)\n- Content-based filtering hybrid\n- Real-time inference via Redis\n\n**Metrics:**\n- Target CTR improvement: 15%\n- A/B test duration: 2 weeks",
      "status": "done",
      "priority": "high",
      "project": "ml",
      "tags": [
        "ml",
        "recommendations",
        "python"
      ],
      "createdAt": "2026-01-20T10:00:00.000Z",
      "updatedAt": "2026-02-01T12:00:00.000Z",
      "subtasks": [
        {
          "id": "sub1",
          "title": "Data pipeline for user interactions",
          "done": true
        },
        {
          "id": "sub2",
          "title": "Train ALS model",
          "done": true
        },
        {
          "id": "sub3",
          "title": "Build inference API",
          "done": true
        },
        {
          "id": "sub4",
          "title": "Set up A/B test framework",
          "done": true
        },
        {
          "id": "sub5",
          "title": "Deploy to staging",
          "done": true
        }
      ],
      "comments": [
        {
          "author": "AI Assistant",
          "text": "📊 **Model Performance**\n\n| Metric | Value |\n|--------|-------|\n| RMSE | 0.82 |\n| Precision@10 | 0.34 |\n| Recall@10 | 0.28 |\n\nReady for A/B testing. Staging deployment complete.",
          "createdAt": "2026-02-01T11:30:00.000Z"
        }
      ],
      "completedAt": "2026-02-02T23:29:49.008Z",
      "archived": true,
      "archivedAt": "2026-02-02T23:29:55.475Z",
      "sortOrder": 3
    },
    {
      "id": "task_dashboard_redesign",
      "title": "🎨 Dashboard UI Redesign",
      "description": "Modern redesign of the main dashboard with improved UX.\n\n**Goals:**\n- Cleaner visual hierarchy\n- Better mobile responsiveness\n- Dark mode support\n- Faster load times\n\n**Design system:** Tailwind CSS + Radix UI",
      "status": "done",
      "priority": "medium",
      "project": "frontend",
      "tags": [
        "ui",
        "design",
        "tailwind"
      ],
      "createdAt": "2026-01-25T14:00:00.000Z",
      "updatedAt": "2026-01-25T14:00:00.000Z",
      "subtasks": [
        {
          "id": "sub1",
          "title": "Create Figma mockups",
          "done": false
        },
        {
          "id": "sub2",
          "title": "Set up Tailwind config",
          "done": false
        },
        {
          "id": "sub3",
          "title": "Build component library",
          "done": false
        },
        {
          "id": "sub4",
          "title": "Implement dark mode",
          "done": false
        }
      ],
      "completedAt": "2026-02-02T23:30:22.745Z",
      "sortOrder": 1,
      "archived": true,
      "archivedAt": "2026-02-02T23:30:31.992Z"
    },
    {
      "id": "task_k8s_migration",
      "title": "☸️ Migrate to Kubernetes",
      "description": "Move from Docker Compose to Kubernetes for better scalability.\n\n**Infrastructure:**\n- GKE cluster (3 nodes)\n- Helm charts for all services\n- ArgoCD for GitOps\n- Prometheus + Grafana monitoring\n\n**Timeline:** 4 weeks",
      "status": "done",
      "priority": "high",
      "project": "devops",
      "tags": [
        "kubernetes",
        "infrastructure",
        "devops"
      ],
      "createdAt": "2026-01-22T09:00:00.000Z",
      "updatedAt": "2026-01-22T09:00:00.000Z",
      "subtasks": [
        {
          "id": "sub1",
          "title": "Set up GKE cluster",
          "done": false
        },
        {
          "id": "sub2",
          "title": "Write Helm charts",
          "done": false
        },
        {
          "id": "sub3",
          "title": "Configure ArgoCD",
          "done": false
        },
        {
          "id": "sub4",
          "title": "Set up monitoring stack",
          "done": false
        },
        {
          "id": "sub5",
          "title": "Migration runbook",
          "done": false
        }
      ],
      "completedAt": "2026-02-02T23:30:20.946Z",
      "sortOrder": 1,
      "archived": true,
      "archivedAt": "2026-02-02T23:30:31.992Z"
    },
    {
      "id": "task_analytics_pipeline",
      "title": "📊 Real-time Analytics Pipeline",
      "description": "Build streaming analytics for real-time dashboards.\n\n**Tech stack:**\n- Apache Kafka for event streaming\n- Apache Flink for processing\n- ClickHouse for storage\n- Grafana for visualization",
      "status": "done",
      "priority": "medium",
      "project": "data",
      "tags": [
        "analytics",
        "kafka",
        "streaming"
      ],
      "createdAt": "2026-01-27T11:00:00.000Z",
      "updatedAt": "2026-01-27T11:00:00.000Z",
      "subtasks": [
        {
          "id": "sub1",
          "title": "Deploy Kafka cluster",
          "done": false
        },
        {
          "id": "sub2",
          "title": "Define event schemas",
          "done": false
        },
        {
          "id": "sub3",
          "title": "Build Flink jobs",
          "done": false
        },
        {
          "id": "sub4",
          "title": "Set up ClickHouse",
          "done": false
        }
      ],
      "completedAt": "2026-02-02T23:30:26.576Z",
      "sortOrder": 0,
      "archived": true,
      "archivedAt": "2026-02-02T23:30:31.992Z"
    },
    {
      "id": "task_docs_overhaul",
      "title": "📚 Documentation Overhaul",
      "description": "Complete rewrite of developer documentation.\n\n**Sections:**\n- Getting started guide\n- API reference (OpenAPI)\n- Architecture overview\n- Deployment guides\n- Troubleshooting",
      "status": "done",
      "priority": "low",
      "project": "docs",
      "tags": [
        "documentation",
        "developer-experience"
      ],
      "createdAt": "2026-01-29T15:00:00.000Z",
      "updatedAt": "2026-01-29T15:00:00.000Z",
      "subtasks": [
        {
          "id": "sub1",
          "title": "Audit existing docs",
          "done": false
        },
        {
          "id": "sub2",
          "title": "Write getting started",
          "done": false
        },
        {
          "id": "sub3",
          "title": "Generate API reference",
          "done": false
        },
        {
          "id": "sub4",
          "title": "Add code examples",
          "done": false
        }
      ],
      "completedAt": "2026-02-02T23:30:28.533Z",
      "sortOrder": 0,
      "archived": true,
      "archivedAt": "2026-02-02T23:30:31.992Z"
    },
    {
      "id": "task_oauth_providers",
      "title": "🔐 Add OAuth Providers (Google, GitHub, Apple)",
      "description": "Expand authentication options with social login.\n\n**Providers:**\n- Google (highest priority)\n- GitHub (for developer users)\n- Apple (iOS requirement)\n\n**Requirements:**\n- Account linking\n- Profile sync\n- Token refresh handling",
      "status": "done",
      "priority": "high",
      "project": "backend",
      "tags": [
        "auth",
        "oauth",
        "security"
      ],
      "createdAt": "2026-01-10T10:00:00.000Z",
      "updatedAt": "2026-01-28T16:00:00.000Z",
      "completedAt": "2026-01-28T16:00:00.000Z",
      "subtasks": [
        {
          "id": "sub1",
          "title": "Implement Google OAuth",
          "done": true
        },
        {
          "id": "sub2",
          "title": "Implement GitHub OAuth",
          "done": true
        },
        {
          "id": "sub3",
          "title": "Implement Apple Sign In",
          "done": true
        },
        {
          "id": "sub4",
          "title": "Account linking logic",
          "done": true
        },
        {
          "id": "sub5",
          "title": "Update login UI",
          "done": true
        }
      ],
      "comments": [
        {
          "author": "AI Assistant",
          "text": "✅ All OAuth providers implemented and tested. Account linking works seamlessly.",
          "createdAt": "2026-01-28T15:45:00.000Z"
        }
      ],
      "archived": true,
      "archivedAt": "2026-02-02T23:29:45.708Z",
      "sortOrder": 4
    },
    {
      "id": "task_perf_optimization",
      "title": "⚡ Performance Optimization Sprint",
      "description": "Reduce page load time by 40%.\n\n**Optimizations:**\n- Code splitting\n- Image lazy loading\n- API response caching\n- Database query optimization",
      "status": "done",
      "priority": "high",
      "project": "frontend",
      "tags": [
        "performance",
        "optimization"
      ],
      "createdAt": "2026-01-18T09:00:00.000Z",
      "updatedAt": "2026-01-26T14:00:00.000Z",
      "completedAt": "2026-01-26T14:00:00.000Z",
      "subtasks": [
        {
          "id": "sub1",
          "title": "Implement code splitting",
          "done": true
        },
        {
          "id": "sub2",
          "title": "Add image lazy loading",
          "done": true
        },
        {
          "id": "sub3",
          "title": "Set up Redis caching",
          "done": true
        },
        {
          "id": "sub4",
          "title": "Optimize database queries",
          "done": true
        }
      ],
      "comments": [
        {
          "author": "AI Assistant",
          "text": "📈 **Results:**\n- LCP: 2.8s → 1.4s (-50%)\n- FCP: 1.2s → 0.8s (-33%)\n- Bundle size: 450KB → 280KB (-38%)",
          "createdAt": "2026-01-26T13:30:00.000Z"
        }
      ],
      "archived": true,
      "archivedAt": "2026-02-02T23:29:45.708Z",
      "sortOrder": 5
    },
    {
      "id": "task_ci_pipeline",
      "title": "🔧 CI/CD Pipeline Improvements",
      "description": "Faster and more reliable CI/CD pipeline.\n\n**Goals:**\n- Reduce build time by 50%\n- Add E2E tests\n- Implement canary deployments",
      "status": "done",
      "priority": "medium",
      "project": "devops",
      "tags": [
        "ci-cd",
        "automation",
        "github-actions"
      ],
      "createdAt": "2026-01-12T11:00:00.000Z",
      "updatedAt": "2026-01-24T10:00:00.000Z",
      "completedAt": "2026-01-24T10:00:00.000Z",
      "subtasks": [
        {
          "id": "sub1",
          "title": "Optimize Docker builds",
          "done": true
        },
        {
          "id": "sub2",
          "title": "Parallel test execution",
          "done": true
        },
        {
          "id": "sub3",
          "title": "Add Playwright E2E tests",
          "done": true
        },
        {
          "id": "sub4",
          "title": "Set up canary deployments",
          "done": true
        }
      ],
      "archived": true,
      "archivedAt": "2026-02-02T23:29:45.708Z",
      "sortOrder": 2
    },
    {
      "id": "task_user_research",
      "title": "👥 User Research: Power User Interviews",
      "description": "Interview top 20 power users to understand pain points and feature requests.",
      "status": "done",
      "priority": "medium",
      "project": "product",
      "tags": [
        "research",
        "ux",
        "interviews"
      ],
      "createdAt": "2026-01-08T10:00:00.000Z",
      "updatedAt": "2026-01-22T17:00:00.000Z",
      "completedAt": "2026-01-22T17:00:00.000Z",
      "subtasks": [
        {
          "id": "sub1",
          "title": "Create interview guide",
          "done": true
        },
        {
          "id": "sub2",
          "title": "Schedule interviews",
          "done": true
        },
        {
          "id": "sub3",
          "title": "Conduct interviews",
          "done": true
        },
        {
          "id": "sub4",
          "title": "Synthesize findings",
          "done": true
        }
      ],
      "archived": true,
      "archivedAt": "2026-02-02T23:29:45.708Z",
      "sortOrder": 3
    },
    {
      "id": "template_code_review",
      "title": "📝 Code Review Checklist",
      "description": "Standard checklist for PR reviews.\n\n**Use this template** when reviewing pull requests to ensure consistency.",
      "status": "template",
      "priority": "medium",
      "project": "engineering",
      "tags": [
        "template",
        "code-review"
      ],
      "createdAt": "2026-01-01T00:00:00.000Z",
      "updatedAt": "2026-01-01T00:00:00.000Z",
      "isTemplate": true,
      "executionCount": 12,
      "subtasks": [
        {
          "id": "sub1",
          "title": "Code follows style guide",
          "done": false
        },
        {
          "id": "sub2",
          "title": "Tests added/updated",
          "done": false
        },
        {
          "id": "sub3",
          "title": "No security vulnerabilities",
          "done": false
        },
        {
          "id": "sub4",
          "title": "Documentation updated",
          "done": false
        },
        {
          "id": "sub5",
          "title": "Performance considered",
          "done": false
        },
        {
          "id": "sub6",
          "title": "Error handling appropriate",
          "done": false
        }
      ]
    },
    {
      "id": "template_sprint_retro",
      "title": "🔄 Sprint Retrospective",
      "description": "Template for bi-weekly sprint retrospectives.\n\n**Format:** Start, Stop, Continue",
      "status": "template",
      "priority": "medium",
      "project": "engineering",
      "tags": [
        "template",
        "agile",
        "retro"
      ],
      "createdAt": "2026-01-01T00:00:00.000Z",
      "updatedAt": "2026-01-01T00:00:00.000Z",
      "isTemplate": true,
      "executionCount": 6,
      "subtasks": [
        {
          "id": "sub1",
          "title": "Gather team feedback",
          "done": false
        },
        {
          "id": "sub2",
          "title": "Review sprint metrics",
          "done": false
        },
        {
          "id": "sub3",
          "title": "Identify improvements",
          "done": false
        },
        {
          "id": "sub4",
          "title": "Create action items",
          "done": false
        },
        {
          "id": "sub5",
          "title": "Update team processes",
          "done": false
        }
      ]
    },
    {
      "id": "template_incident_response",
      "title": "🚨 Incident Response",
      "description": "Template for handling production incidents.\n\n**Severity levels:**\n- P1: Full outage\n- P2: Partial degradation\n- P3: Minor issue",
      "status": "template",
      "priority": "critical",
      "project": "devops",
      "tags": [
        "template",
        "incident",
        "sre"
      ],
      "createdAt": "2026-01-01T00:00:00.000Z",
      "updatedAt": "2026-01-01T00:00:00.000Z",
      "isTemplate": true,
      "executionCount": 3,
      "subtasks": [
        {
          "id": "sub1",
          "title": "Assess impact and severity",
          "done": false
        },
        {
          "id": "sub2",
          "title": "Notify stakeholders",
          "done": false
        },
        {
          "id": "sub3",
          "title": "Investigate root cause",
          "done": false
        },
        {
          "id": "sub4",
          "title": "Implement fix",
          "done": false
        },
        {
          "id": "sub5",
          "title": "Verify resolution",
          "done": false
        },
        {
          "id": "sub6",
          "title": "Write post-mortem",
          "done": false
        }
      ]
    },
    {
      "id": "task_1770628896975",
      "title": "Das ist ein Test",
      "description": "Sende mir eine Nachricht über Telegram. Inhaltlich soll es ein lustiger Witz sein über das bekannte deutsche Fritzchen.",
      "project": "docs",
      "tags": [
        "docs"
      ],
      "subtasks": [],
      "priority": "medium",
      "createdAt": "2026-02-09T09:21:36.975Z",
      "status": "in_progress",
      "sortOrder": 0
    }
  ],
  "projects": [
    {
      "id": "backend",
      "name": "Backend",
      "color": "#8b5cf6",
      "icon": "⚙️"
    },
    {
      "id": "frontend",
      "name": "Frontend",
      "color": "#3b82f6",
      "icon": "🎨"
    },
    {
      "id": "mobile",
      "name": "Mobile App",
      "color": "#10b981",
      "icon": "📱"
    },
    {
      "id": "devops",
      "name": "DevOps",
      "color": "#f59e0b",
      "icon": "🔧"
    },
    {
      "id": "security",
      "name": "Security",
      "color": "#ef4444",
      "icon": "🔒"
    },
    {
      "id": "ml",
      "name": "ML/AI",
      "color": "#ec4899",
      "icon": "🤖"
    },
    {
      "id": "data",
      "name": "Data",
      "color": "#06b6d4",
      "icon": "📊"
    },
    {
      "id": "docs",
      "name": "Documentation",
      "color": "#84cc16",
      "icon": "📚"
    },
    {
      "id": "product",
      "name": "Product",
      "color": "#a855f7",
      "icon": "💡"
    },
    {
      "id": "engineering",
      "name": "Engineering",
      "color": "#6366f1",
      "icon": "👨‍💻"
    }
  ],
  "version": 2,
  "lastUpdated": "2026-02-09T09:41:02.507Z",
  "activities": [
    {
      "type": "moved",
      "actor": "michsindlinger",
      "task": "Das ist ein Test",
      "from": "backlog",
      "to": "in_progress",
      "time": "just now"
    },
    {
      "type": "moved",
      "actor": "michsindlinger",
      "task": "Das ist ein Test",
      "from": "in_progress",
      "to": "backlog",
      "time": "just now"
    },
    {
      "type": "moved",
      "actor": "michsindlinger",
      "task": "Das ist ein Test",
      "from": "backlog",
      "to": "in_progress",
      "time": "just now"
    },
    {
      "type": "archive",
      "actor": "rdsthomas",
      "task": "Archived 6 tasks",
      "time": "just now"
    },
    {
      "type": "moved",
      "actor": "rdsthomas",
      "task": "📚 Documentation Overhaul",
      "from": "backlog",
      "to": "done",
      "time": "just now"
    },
    {
      "type": "moved",
      "actor": "rdsthomas",
      "task": "📊 Real-time Analytics Pipeline",
      "from": "backlog",
      "to": "done",
      "time": "just now"
    },
    {
      "type": "moved",
      "actor": "rdsthomas",
      "task": "🎨 Dashboard UI Redesign",
      "from": "backlog",
      "to": "done",
      "time": "just now"
    },
    {
      "type": "moved",
      "actor": "rdsthomas",
      "task": "☸️ Migrate to Kubernetes",
      "from": "backlog",
      "to": "done",
      "time": "just now"
    },
    {
      "type": "moved",
      "actor": "rdsthomas",
      "task": "📱 Implement Push Notifications for Mobile App",
      "from": "in_progress",
      "to": "done",
      "time": "just now"
    },
    {
      "type": "archive",
      "actor": "rdsthomas",
      "task": "Archived 2 tasks",
      "time": "just now"
    },
    {
      "type": "archive",
      "actor": "rdsthomas",
      "task": "Archived 4 tasks",
      "time": "just now"
    }
  ]
}
```

### data/skills.json

```json
{
  "skills": [
    {
      "id": "join",
      "name": "JOIN.com API",
      "description": "JOIN.com API für Recruiting und Bewerbermanagement. Jobs auflisten, Bewerbungen abrufen, Kandidaten verwalten.",
      "status": "ready",
      "source": "workspace",
      "icon": "📦",
      "configurable": true,
      "config": {
        "token": "configured"
      }
    },
    {
      "id": "gog",
      "name": "Google Workspace",
      "description": "Gmail, Calendar, Drive, Contacts, Sheets, Docs",
      "status": "ready",
      "source": "bundled",
      "icon": "🎮"
    },
    {
      "id": "slack",
      "name": "Slack",
      "description": "Slack-Nachrichten senden, reagieren, pinnen",
      "status": "ready",
      "source": "bundled",
      "icon": "💬"
    },
    {
      "id": "imsg",
      "name": "iMessage",
      "description": "iMessage/SMS CLI für Chats und Nachrichten",
      "status": "ready",
      "source": "bundled",
      "icon": "📨"
    },
    {
      "id": "wacli",
      "name": "WhatsApp",
      "description": "WhatsApp Nachrichten senden und History durchsuchen",
      "status": "ready",
      "source": "bundled",
      "icon": "📱"
    },
    {
      "id": "github",
      "name": "GitHub",
      "description": "GitHub CLI für Issues, PRs, Repos",
      "status": "ready",
      "source": "bundled",
      "icon": "🐙"
    },
    {
      "id": "weather",
      "name": "Weather",
      "description": "Wetter und Vorhersagen abrufen",
      "status": "ready",
      "source": "bundled",
      "icon": "🌤️"
    }
  ],
  "lastUpdated": "2026-02-03T14:03:00.000Z"
}
```

### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mission Control - MoltBot</title>
    <link rel="stylesheet" href="css/styles.css">
</head>
<body>
    <!-- Login Required Screen (shown when not authenticated) -->
    <div id="login-screen" class="login-screen">
        <div class="login-container">
            <div class="login-logo">🎯</div>
            <h1 class="login-title">Mission Control</h1>
            <p class="login-subtitle">Task & Project Management Dashboard</p>

            <div class="login-card">
                <h2>🔐 Login Required</h2>
                <p>Connect your GitHub account to access the dashboard.</p>

                <div class="login-steps">
                    <div class="login-step">
                        <span class="login-step-num">1</span>
                        <div>
                            <strong>Create a Personal Access Token</strong>
                            <a href="https://github.com/settings/tokens/new?scopes=repo&description=Mission%20Control%20Dashboard" target="_blank" class="login-link">
                                Create token on GitHub →
                            </a>
                        </div>
                    </div>
                    <div class="login-step">
                        <span class="login-step-num">2</span>
                        <div>
                            <strong>Select "repo" scope</strong>
                            <span class="login-hint">Allows read/write access to repositories</span>
                        </div>
                    </div>
                    <div class="login-step">
                        <span class="login-step-num">3</span>
                        <div>
                            <strong>Paste your token below</strong>
                            <span class="login-hint">Starts with "ghp_"</span>
                        </div>
                    </div>
                </div>

                <div class="login-form">
                    <input type="password" id="login-token-input" class="login-input" placeholder="ghp_xxxxxxxxxxxxxxxxxxxx" autocomplete="off">
                    <button id="login-btn" class="login-btn" onclick="handleLogin()">
                        <svg width="20" height="20" viewBox="0 0 16 16" fill="currentColor">
                            <path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/>
                        </svg>
                        Connect with GitHub
                    </button>
                    <div id="login-error" class="login-error"></div>
                    <div id="login-loading" class="login-loading">
                        <div class="spinner"></div>
                        <span>Validating...</span>
                    </div>
                </div>

                <p class="login-security">🔒 Your token is stored locally and never sent anywhere except GitHub.</p>
            </div>
        </div>
    </div>

    <!-- Main Dashboard (hidden until authenticated) -->
    <div id="dashboard" class="dashboard" style="display: none;">

    <header class="header">
        <div class="header-left">
            <div class="logo">
                <span>🎯</span>
                <span>Mission Control</span>
            </div>
            <nav class="nav-tabs">
                <div class="nav-tab active" data-view="tasks" onclick="switchView('tasks')">Tasks</div>
                <div class="nav-tab" data-view="skills" onclick="switchView('skills')">Skills</div>
                <div class="nav-tab" data-view="brain" onclick="switchView('brain')">Brain</div>
                <div class="nav-tab" data-view="docs" onclick="switchView('docs')">Docs</div>
                <div class="nav-tab" data-view="people" onclick="switchView('people')">Team</div>
            </nav>
            
            <!-- Search -->
            <div class="search-container">
                <div class="search-input-wrapper">
                    <input type="text" 
                           id="search-input" 
                           class="search-input" 
                           placeholder="Search tasks..." 
                           oninput="handleSearch(this.value)"
                           onkeydown="if(event.key==='Escape'){clearSearch()}">
                    <svg class="search-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <circle cx="11" cy="11" r="8"></circle>
                        <path d="M21 21l-4.35-4.35"></path>
                    </svg>
                    <button class="search-clear" onmousedown="event.preventDefault()" onclick="clearSearch()" title="Clear search">×</button>
                </div>
                <span class="search-info" id="search-info"></span>
                <label class="archive-search-toggle" title="Include archived tasks in search">
                    <input type="checkbox" id="search-include-archived" onchange="toggleArchiveSearch(this.checked)">
                    <span>📦 Archive</span>
                </label>
            </div>
        </div>
        <div class="header-right">
            <span class="live-indicator live" id="live-indicator">Live</span>
            <button class="btn btn-secondary" onclick="pollForUpdates(); window.location.reload()">↻ Refresh</button>

            <!-- Not Logged In -->
            <button class="btn btn-github" id="btn-connect" onclick="showAuthModal()">
                <svg width="16" height="16" viewBox="0 0 16 16" fill="currentColor">
                    <path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/>
                </svg>
                Connect GitHub
            </button>

            <!-- Logged In (hidden by default) -->
            <div class="user-profile" id="user-profile" style="display: none;">
                <img class="user-avatar" id="user-avatar" src="" alt="Avatar">
                <span class="user-name" id="user-name"></span>
                <button class="btn-icon" onclick="showSettingsModal()" title="Settings">⚙️</button>
                <span class="user-logout" onclick="logout()">Logout</span>
            </div>
        </div>
    </header>

    <!-- Unsaved Changes Banner -->
    <div class="unsaved-banner" id="unsaved-banner">
        <span class="unsaved-text">⚠️ You have unsaved changes</span>
        <div>
            <button class="btn btn-secondary btn-small" onclick="discardChanges()">Discard</button>
            <button class="btn btn-primary btn-small" onclick="showCommitModal()">Save & Commit</button>
        </div>
    </div>

    <!-- TASKS VIEW -->
    <div id="view-tasks" class="view active">

    <div class="stats-bar">
        <div class="stat">
            <span class="stat-value" id="stat-week">0</span>
            <span class="stat-label">This week</span>
        </div>
        <div class="stat">
            <span class="stat-value" id="stat-progress">0</span>
            <span class="stat-label">In progress</span>
        </div>
        <div class="stat">
            <span class="stat-value" id="stat-total">0</span>
            <span class="stat-label">Total</span>
        </div>
        <div class="stat">
            <span class="stat-value stat-highlight" id="stat-completion">0%</span>
            <span class="stat-label">Completion</span>
        </div>
    </div>

    <div class="filters" id="filters">
        <button class="filter-btn active" data-filter="all">All projects</button>
    </div>

    <main class="main">
        <div class="kanban">
            <div class="column column-templates">
                <div class="column-header">
                    <div class="column-dot templates"></div>
                    <span class="column-title">📑 Templates</span>
                    <span class="column-count" id="count-templates">0</span>
                    <span class="column-add" onclick="openNewTemplate()" title="Add new template">+</span>
                </div>
                <div class="column-tasks" id="tasks-templates"></div>
            </div>

            <div class="column column-recurring">
                <div class="column-header">
                    <div class="column-dot recurring"></div>
                    <span class="column-title">Recurring</span>
                    <span class="column-count" id="count-recurring">0</span>
                </div>
                <div class="column-tasks" id="tasks-recurring" ondragover="handleCronDragOver(event)" ondragleave="handleCronDragLeave(event)" ondrop="handleCronDrop(event)"></div>
            </div>

            <div class="column column-scheduled">
                <div class="column-header">
                    <div class="column-dot scheduled"></div>
                    <span class="column-title">📅 Scheduled</span>
                    <span class="column-count" id="count-scheduled">0</span>
                    <span class="column-add" onclick="openScheduledTaskModal()" title="Schedule a task">+</span>
                </div>
                <div class="column-tasks" id="tasks-scheduled" ondragover="handleDragOver(event)" ondragleave="handleDragLeave(event)" ondrop="handleDrop(event, 'scheduled')"></div>
            </div>

            <div class="column">
                <div class="column-header">
                    <div class="column-dot backlog"></div>
                    <span class="column-title">Backlog</span>
                    <span class="column-count" id="count-backlog">0</span>
                    <span class="column-add" onclick="openNewTask('backlog')" title="Add new task">+</span>
                </div>
                <div class="column-tasks" id="tasks-backlog" ondragover="handleDragOver(event)" ondragleave="handleDragLeave(event)" ondrop="handleDrop(event, 'backlog')"></div>
            </div>

            <div class="column column-wide">
                <div class="column-header">
                    <div class="column-dot in-progress"></div>
                    <span class="column-title">In Progress</span>
                    <span class="column-count" id="count-in_progress">0</span>
                    <span class="column-add" onclick="openNewTask('in_progress')" title="Add new task">+</span>
                </div>
                <div class="column-tasks" id="tasks-in_progress" ondragover="handleDragOver(event)" ondragleave="handleDragLeave(event)" ondrop="handleDrop(event, 'in_progress')"></div>
            </div>

            <div class="column">
                <div class="column-header">
                    <div class="column-dot review"></div>
                    <span class="column-title">Review</span>
                    <span class="column-count" id="count-review">0</span>
                    <span class="column-add" onclick="openNewTask('review')" title="Add new task">+</span>
                </div>
                <div class="column-tasks" id="tasks-review" ondragover="handleDragOver(event)" ondragleave="handleDragLeave(event)" ondrop="handleDrop(event, 'review')"></div>
            </div>

            <div class="column">
                <div class="column-header">
                    <div class="column-dot done"></div>
                    <span class="column-title">Done</span>
                    <span class="column-count" id="count-done">0</span>
                    <button class="archive-all-btn" onclick="showArchiveView()" title="View archived tasks" style="background: transparent;">📂 View</button>
                    <button class="archive-all-btn" onclick="archiveAllDone()" title="Archive all done tasks">📦 Archive All</button>
                </div>
                <div class="column-tasks" id="tasks-done" ondragover="handleDragOver(event)" ondragleave="handleDragLeave(event)" ondrop="handleDrop(event, 'done')"></div>
            </div>
        </div>

        <aside class="activity" id="activity-sidebar">
            <div class="activity-header">
                <span>ACTIVITY</span>
                <button class="activity-toggle" onclick="toggleActivity()" title="Hide Activity">
                    <span id="activity-toggle-icon">✕</span>
                </button>
            </div>
            <div class="activity-list" id="activity-list"></div>
        </aside>
        <button class="activity-reopen" id="activity-reopen" onclick="toggleActivity()" title="Show Activity">
            ACTIVITY
        </button>
    </main>

    </div><!-- END view-tasks -->

    <!-- SKILLS VIEW -->
    <div id="view-skills" class="view" style="display: none;">
        <div class="skills-view">
            <!-- Skills Header with Stats -->
            <div class="skills-header">
                <div class="skills-stats">
                    <div class="skills-stat">
                        <span class="skills-stat-value" id="skills-total">0</span>
                        <span class="skills-stat-label">Total Skills</span>
                    </div>
                    <div class="skills-stat">
                        <span class="skills-stat-value" id="skills-ready">0</span>
                        <span class="skills-stat-label">Ready</span>
                    </div>
                    <div class="skills-stat">
                        <span class="skills-stat-value" id="skills-needs-setup">0</span>
                        <span class="skills-stat-label">Needs Setup</span>
                    </div>
                </div>
                <div class="skills-header-actions">
                    <button class="btn btn-secondary" onclick="refreshSkills()">↻ Refresh</button>
                    <button class="btn btn-clawdhub" onclick="openClawdHub()">
                        🧩 Browse ClawdHub
                    </button>
                </div>
            </div>

            <!-- Skills Filter Bar -->
            <div class="skills-filters">
                <div class="skills-filter-chips">
                    <button class="skills-filter-chip active" data-filter="all" onclick="resetSkillFilters()">All</button>
                    <button class="skills-filter-chip" data-filter="enabled" onclick="toggleSkillFilter('enabled')">✅ Enabled</button>
                    <button class="skills-filter-chip" data-filter="disabled" onclick="toggleSkillFilter('disabled')">⏸️ Disabled</button>
                    <button class="skills-filter-chip" data-filter="ready" onclick="toggleSkillFilter('ready')">🟢 Ready</button>
                    <button class="skills-filter-chip" data-filter="needs-setup" onclick="toggleSkillFilter('needs-setup')">🟡 Needs Setup</button>
                    <button class="skills-filter-chip" data-filter="builtin" onclick="toggleSkillFilter('builtin')">📦 Built-in</button>
                    <button class="skills-filter-chip" data-filter="workspace" onclick="toggleSkillFilter('workspace')">🏠 Workspace</button>
                </div>
            </div>

            <!-- Skills Grid Container -->
            <div id="skills-grid-container">
                <!-- Skills will be rendered here by JavaScript -->
                <div class="skills-empty">
                    <div class="skills-empty-icon">🧩</div>
                    <div class="skills-empty-title">Loading skills...</div>
                    <div class="skills-empty-text">Please wait while we load your skills.</div>
                </div>
            </div>
        </div>
    </div><!-- END view-skills -->

    <!-- BRAIN VIEW -->
    <div id="view-brain" class="view" style="display: none;">
        <div class="brain-view">
            <!-- Memory Explorer (Left Panel) -->
            <div class="brain-explorer">
                <div class="brain-explorer-header">
                    <div class="brain-explorer-title">Memory Files</div>
                    <div class="brain-search">
                        <span class="brain-search-icon">🔍</span>
                        <input type="text" id="brain-search-input" placeholder="Search memory..." oninput="handleBrainSearch(this.value)">
                    </div>
                </div>
                
                <div class="brain-file-tree" id="brain-file-tree">
                    <!-- Files will be rendered by JavaScript -->
                    <div class="brain-empty">
                        <div class="brain-empty-icon">📂</div>
                        <div class="brain-empty-title">Loading...</div>
                    </div>
                </div>
                
                <div class="brain-tags">
                    <div class="brain-tags-title">Tags</div>
                    <div class="brain-tag-cloud" id="brain-tag-cloud">
                        <!-- Tags will be rendered by JavaScript -->
                    </div>
                </div>
            </div>
            
            <!-- Editor (Center Panel) -->
            <div class="brain-editor">
                <div class="brain-editor-header">
                    <div class="brain-editor-tabs" id="brain-editor-tabs">
                        <!-- Tabs will be rendered when files are opened -->
                        <span style="color: var(--text-secondary); font-size: 0.875rem; padding: 0.5rem;">Select a file to edit</span>
                    </div>
                    <div class="brain-editor-actions">
                        <button class="btn btn-secondary btn-small" onclick="toggleBrainPreview()" id="brain-preview-toggle" disabled>
                            👁️ Preview
                        </button>
                        <button class="btn btn-secondary btn-small" onclick="openMemoryMerge()">
                            🔄 Merge Notes
                        </button>
                        <button class="btn btn-primary btn-small" onclick="openKnowledgeBuilder()">
                            🧙 Add Knowledge
                        </button>
                    </div>
                </div>
                
                <div class="brain-editor-toolbar" id="brain-editor-toolbar" style="display: none;">
                    <button class="brain-toolbar-btn" onclick="brainInsert('**', '**')" title="Bold">𝐁</button>
                    <button class="brain-toolbar-btn" onclick="brainInsert('*', '*')" title="Italic">𝐼</button>
                    <button class="brain-toolbar-btn" onclick="brainInsert('`', '`')" title="Code">&lt;/&gt;</button>
                    <button class="brain-toolbar-btn" onclick="brainInsert('[', '](url)')" title="Link">🔗</button>
                    <div class="brain-toolbar-divider"></div>
                    <button class="brain-toolbar-btn" onclick="brainInsertLine('- ')" title="List">• List</button>
                    <button class="brain-toolbar-btn" onclick="brainInsertLine('## ')" title="Heading">H2</button>
                    <button class="brain-toolbar-btn" onclick="brainInsertLine('#')" title="Tag">#tag</button>
                    <div class="brain-toolbar-divider"></div>
                    <button class="brain-toolbar-btn" onclick="brainInsertLine('---')" title="Divider">―</button>
                </div>
                
                <div class="brain-editor-content" id="brain-editor-content">
                    <div class="brain-empty">
                        <div class="brain-empty-icon">🧠</div>
                        <div class="brain-empty-title">Your Memory, Organized</div>
                        <div class="brain-empty-text">
                            Select a file from the explorer to view and edit, or use the Knowledge Builder to add new information.
                        </div>
                    </div>
                </div>
                
                <div class="brain-editor-footer" id="brain-editor-footer" style="display: none;">
                    <div class="brain-footer-left">
                        <span id="brain-cursor-pos">Ln 1, Col 1</span>
                        <span id="brain-word-count">0 words</span>
                        <span id="brain-tag-count">0 tags</span>
                    </div>
                    <div class="brain-footer-right">
                        <span id="brain-save-status">Saved</span>
                    </div>
                </div>
            </div>
            
            <!-- Changelog (Right Panel) -->
            <div class="brain-changelog" id="brain-changelog">
                <div class="brain-changelog-header">
                    <span class="brain-changelog-title">📜 Changelog</span>
                    <button class="brain-changelog-toggle" onclick="toggleBrainChangelog()" title="Collapse">
                        ✕
                    </button>
                </div>
                <div class="brain-changelog-list" id="brain-changelog-list">
                    <!-- Changelog items will be rendered by JavaScript -->
                    <div style="text-align: center; padding: 2rem; color: var(--text-secondary);">
                        <div style="font-size: 2rem; margin-bottom: 0.5rem;">📜</div>
                        <div>Loading history...</div>
                    </div>
                </div>
            </div>
        </div>
    </div><!-- END view-brain -->

    <!-- Knowledge Builder Modal -->
    <div class="brain-knowledge-builder" id="brain-knowledge-builder">
        <div class="brain-kb-modal">
            <div class="brain-kb-header">
                <span class="brain-kb-title">🧙 Knowledge Builder</span>
                <button class="brain-kb-close" onclick="closeKnowledgeBuilder()">×</button>
            </div>
            <div class="brain-kb-content">
                <label style="font-size: 0.875rem; color: var(--text-secondary); margin-bottom: 0.5rem; display: block;">
                    Paste or type any information you want to remember:
                </label>
                <textarea class="brain-kb-input" id="brain-kb-input" placeholder="e.g., JetBrains account uses thomas@example.com, password in 1Password. Renewal date is March 15th."></textarea>
                
                <div style="display: flex; gap: 0.5rem; flex-wrap: wrap; align-items: center;">
                    <button class="btn btn-secondary btn-small" onclick="processKnowledge('format')">📝 Format</button>
                    <button class="btn btn-secondary btn-small" onclick="processKnowledge('extract')">🔍 Extract Facts</button>
                    <button class="btn btn-secondary btn-small" onclick="processKnowledge('tags')">🏷️ Tags</button>
                    <div style="width: 1px; height: 20px; background: var(--border); margin: 0 0.25rem;"></div>
                    <button class="btn btn-primary btn-small" onclick="processKnowledge('ai')" id="brain-kb-ai-btn" title="Process with AI (requires API key)">🤖 AI Process</button>
                    <button class="btn btn-secondary btn-small" onclick="showAISettings()" title="Configure AI">⚙️</button>
                </div>
                
                <div class="brain-kb-result" id="brain-kb-result" style="display: none;">
                    <div class="brain-kb-result-label">Result</div>
                    <div id="brain-kb-result-content"></div>
                </div>
                
                <div style="margin-top: 1rem;">
                    <label style="font-size: 0.875rem; color: var(--text-secondary); margin-bottom: 0.5rem; display: block;">
                        Save to:
                    </label>
                    <select id="brain-kb-target" style="width: 100%; padding: 0.5rem; background: var(--bg-secondary); border: 1px solid var(--border); border-radius: 6px; color: var(--text-primary);">
                        <option value="today">📅 Today's memory (memory/YYYY-MM-DD.md)</option>
                        <option value="memory">🧠 Long-term memory (MEMORY.md)</option>
                    </select>
                </div>
            </div>
            <div class="brain-kb-footer">
                <button class="btn btn-secondary" onclick="closeKnowledgeBuilder()">Cancel</button>
                <button class="btn btn-primary" onclick="saveKnowledge()" id="brain-kb-save" disabled>Save to Memory</button>
            </div>
        </div>
    </div>

    <!-- AI Settings Modal -->
    <div class="brain-ai-settings" id="brain-ai-settings">
        <div class="brain-ai-settings-modal">
            <div class="brain-ai-settings-header">
                <span class="brain-ai-settings-title">⚙️ AI Settings</span>
                <button class="brain-kb-close" onclick="hideAISettings()">×</button>
            </div>
            <div class="brain-ai-settings-content">
                <div class="brain-ai-status" id="brain-ai-status">
                    <span>🔌</span>
                    <span id="brain-ai-status-text">Checking...</span>
                </div>
                
                <div class="brain-ai-settings-field">
                    <label for="brain-ai-provider">AI Provider</label>
                    <select id="brain-ai-provider" onchange="updateAIProviderUI()">
                        <option value="openrouter">OpenRouter (recommended)</option>
                        <option value="openai">OpenAI</option>
                        <option value="local">Local only (no API)</option>
                    </select>
                </div>
                
                <div class="brain-ai-settings-field" id="brain-ai-key-field">
                    <label for="brain-ai-key">API Key</label>
                    <input type="password" id="brain-ai-key" placeholder="sk-or-... or sk-...">
                    <div class="brain-ai-settings-hint">
                        Get your key from <a href="https://openrouter.ai/keys" target="_blank" style="color: var(--accent-blue);">openrouter.ai/keys</a>
                    </div>
                </div>
                
                <div class="brain-ai-settings-field" id="brain-ai-model-field">
                    <label for="brain-ai-model">Model</label>
                    <select id="brain-ai-model">
                        <option value="anthropic/claude-3.5-sonnet">Claude 3.5 Sonnet (fast)</option>
                        <option value="anthropic/claude-3-opus">Claude 3 Opus (best)</option>
                        <option value="openai/gpt-4o">GPT-4o</option>
                        <option value="openai/gpt-4o-mini">GPT-4o Mini (cheap)</option>
                        <option value="google/gemini-pro-1.5">Gemini 1.5 Pro</option>
                    </select>
                </div>
            </div>
            <div class="brain-ai-settings-footer">
                <button class="btn btn-secondary" onclick="hideAISettings()">Cancel</button>
                <button class="btn btn-primary" onclick="saveAISettings()">Save</button>
            </div>
        </div>
    </div>

    <!-- Diff View Modal -->
    <div class="brain-diff-modal" id="brain-diff-modal">
        <div class="brain-diff-container">
            <div class="brain-diff-header">
                <div>
                    <div class="brain-diff-title" id="brain-diff-title">Commit Details</div>
                    <div class="brain-diff-meta" id="brain-diff-meta"></div>
                </div>
                <button class="brain-diff-close" onclick="closeDiffModal()">×</button>
            </div>
            <div class="brain-diff-content" id="brain-diff-content">
                <div class="brain-diff-loading">Loading diff...</div>
            </div>
        </div>
    </div>

    <!-- Memory Merge Modal -->
    <div class="brain-merge-modal" id="brain-merge-modal">
        <div class="brain-merge-container">
            <div class="brain-merge-header">
                <span class="brain-merge-title">🔄 Merge Daily Notes to Long-Term Memory</span>
                <button class="brain-kb-close" onclick="closeMemoryMerge()">×</button>
            </div>
            <div class="brain-merge-content">
                <p style="color: var(--text-secondary); margin-bottom: 1rem; font-size: 0.875rem;">
                    Select daily notes to consolidate into MEMORY.md. AI will summarize and deduplicate the content.
                </p>
                
                <div class="brain-merge-files" id="brain-merge-files">
                    <!-- File checkboxes will be rendered here -->
                </div>
                
                <div class="brain-merge-options">
                    <label class="brain-merge-checkbox">
                        <input type="checkbox" id="brain-merge-archive" checked>
                        <span>Archive merged files (add .merged suffix)</span>
                    </label>
                    <label class="brain-merge-checkbox">
                        <input type="checkbox" id="brain-merge-ai" checked>
                        <span>Use AI for smart summarization</span>
                    </label>
                </div>
                
                <div class="brain-merge-preview" id="brain-merge-preview" style="display: none;">
                    <div class="brain-merge-preview-label">Preview</div>
                    <div class="brain-merge-preview-content" id="brain-merge-preview-content"></div>
                </div>
            </div>
            <div class="brain-merge-footer">
                <button class="btn btn-secondary" onclick="closeMemoryMerge()">Cancel</button>
                <button class="btn btn-secondary" onclick="previewMerge()" id="brain-merge-preview-btn">👁️ Preview</button>
                <button class="btn btn-primary" onclick="executeMerge()" id="brain-merge-execute" disabled>Merge Selected</button>
            </div>
        </div>
    </div>

    <!-- Skill Detail Panel (Slide-in) -->
    <div class="skill-panel-overlay" id="skill-panel-overlay" onclick="closeSkillPanel()"></div>
    <div class="skill-panel" id="skill-panel">
        <div class="skill-panel-header">
            <div class="skill-panel-title">
                <span class="skill-panel-title-emoji" id="skill-panel-emoji">🧩</span>
                <span class="skill-panel-title-text" id="skill-panel-name">Skill Name</span>
            </div>
            <button class="skill-panel-close" onclick="closeSkillPanel()" title="Close (Esc)">×</button>
        </div>
        <div class="skill-panel-content" id="skill-panel-content">
            <!-- Content will be rendered by JavaScript -->
        </div>
        <div class="skill-panel-footer" id="skill-panel-footer">
            <button class="btn btn-secondary" onclick="closeSkillPanel()">Close</button>
            <button class="btn btn-primary" id="skill-panel-save" onclick="saveSkillFromPanel()">Save Changes</button>
        </div>
    </div>

    <!-- DOCS VIEW -->
    <div id="view-docs" class="view" style="display: none;">
        <div class="docs-container" style="max-width: 900px; margin: 0 auto; padding: 2rem;">
            <h1 style="margin-bottom: 1.5rem;">📚 Mission Control Documentation</h1>

            <div class="docs-section" style="margin-bottom: 2rem; background: var(--bg-secondary); padding: 1.5rem; border-radius: 12px; border-left: 4px solid var(--accent);">
                <h2 style="color: var(--accent); margin-bottom: 0.5rem;">📌 Demo Mode</h2>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    You're currently viewing <strong>sample data</strong>. To manage your own tasks, click <strong>"Connect GitHub"</strong> in the top right corner to link your repository.
                </p>
            </div>

            <div class="docs-section" style="margin-bottom: 2rem;">
                <h2 style="color: var(--accent); margin-bottom: 1rem;">🚀 Getting Started</h2>

                <h3 style="margin: 1rem 0 0.5rem;">Installation</h3>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    Add Mission Control to your existing MoltBot workspace:
                </p>
                <ol style="color: var(--text-secondary); line-height: 1.8; margin-left: 1.5rem;">
                    <li><strong>Fork</strong> this repository to your GitHub account</li>
                    <li><strong>Copy dashboard files</strong> to your workspace: <code>index.html</code>, <code>data/</code>, <code>canvas/</code>, <code>scripts/</code>, <code>.github/</code></li>
                    <li>Enable <strong>GitHub Pages</strong> in your repo settings (Settings → Pages → Branch: main)</li>
                    <li>Visit <code>https://[username].github.io/mission-control/</code></li>
                </ol>

                <h3 style="margin: 1.5rem 0 0.5rem;">Connect to GitHub</h3>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    Click <strong>"Connect GitHub"</strong> in the top right corner. You'll need a GitHub Personal Access Token with <code>repo</code> permissions.
                </p>
                <ol style="color: var(--text-secondary); line-height: 1.8; margin-left: 1.5rem;">
                    <li>Go to <a href="https://github.com/settings/tokens" target="_blank" style="color: var(--accent);">GitHub Settings → Tokens</a></li>
                    <li>Click "Generate new token (classic)"</li>
                    <li>Select scope: <code>repo</code> (Full control of private repositories)</li>
                    <li>Copy the token and paste it in Mission Control</li>
                </ol>

                <h3 style="margin: 1.5rem 0 0.5rem;">Understanding the Board</h3>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    Mission Control uses a Kanban-style board with these columns:
                </p>
                <ul style="color: var(--text-secondary); line-height: 1.8; margin-left: 1.5rem;">
                    <li><strong>🔄 Recurring</strong> - Cron jobs that run on schedule</li>
                    <li><strong>📅 Scheduled</strong> - One-time tasks with a future date</li>
                    <li><strong>📑 Templates</strong> - Reusable task templates</li>
                    <li><strong>📋 Backlog</strong> - Tasks waiting to be started</li>
                    <li><strong>🚀 In Progress</strong> - Currently being worked on</li>
                    <li><strong>👀 Review</strong> - Done, awaiting approval</li>
                    <li><strong>✅ Done</strong> - Completed tasks</li>
                </ul>
            </div>

            <div class="docs-section" style="margin-bottom: 2rem;">
                <h2 style="color: var(--accent); margin-bottom: 1rem;">✨ Features</h2>

                <h3 style="margin: 1rem 0 0.5rem;">Auto-Save</h3>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    All changes are <strong>automatically saved</strong> to GitHub. No manual "Save" button needed!
                </p>
                <ul style="color: var(--text-secondary); line-height: 1.8; margin-left: 1.5rem;">
                    <li>Drag & drop tasks between columns → instant save</li>
                    <li>Edit task details → instant save</li>
                    <li>Add/remove subtasks → instant save</li>
                    <li>Add comments → instant save</li>
                </ul>

                <h3 style="margin: 1.5rem 0 0.5rem;">Drag & Drop</h3>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    Click and drag any task card to move it between columns. The status updates automatically.
                </p>

                <h3 style="margin: 1.5rem 0 0.5rem;">Subtasks</h3>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    Break down tasks into smaller steps. Click on a subtask to edit it inline.
                </p>

                <h3 style="margin: 1.5rem 0 0.5rem;">Comments</h3>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    Add comments to tasks for context or feedback. Comments on <strong>Review</strong> tasks trigger notifications to MoltBot.
                </p>

                <h3 style="margin: 1.5rem 0 0.5rem;">Projects & Tags</h3>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    Organize tasks by project. Use the ⚙️ Settings to add new projects. Filter tasks using the project buttons.
                </p>
            </div>

            <div class="docs-section" style="margin-bottom: 2rem;">
                <h2 style="color: var(--accent); margin-bottom: 1rem;">🤖 MoltBot Integration</h2>
                <p style="color: var(--text-secondary); line-height: 1.6;">
                    Mission Control is connected to MoltBot via webhooks. When you make changes:
                </p>
                <ul style="color: var(--text-secondary); line-height: 1.8; margin-left: 1.5rem;">
                    <li><strong>Move task to "In Progress"</strong> → MoltBot receives a work order and starts processing</li>
                    <li><strong>Add comment on Review task</strong> → MoltBot sees your feedback</li>
                    <li><strong>MoltBot completes work</strong> → Task moves to "Review" automatically</li>
                </ul>

                <div style="background: var(--bg-secondary); padding: 1rem; border-radius: 8px; margin-top: 1rem;">
                    <strong>💡 Pro Tip:</strong> Write clear task descriptions and subtasks. The more detail you provide, the better MoltBot can execute the task.
                </div>
            </div>

            <div class="docs-section" style="margin-bottom: 2rem;">
                <h2 style="color: var(--accent); margin-bottom: 1rem;">⌨️ Keyboard Shortcuts</h2>
                <table style="width: 100%; border-collapse: collapse;">
                    <tr style="border-bottom: 1px solid var(--border-color);">
                        <td style="padding: 0.5rem; color: var(--text-secondary);"><code>Cmd/Ctrl + Shift + R</code></td>
                        <td style="padding: 0.5rem;">Hard refresh (clear cache)</td>
                    </tr>
                    <tr style="border-bottom: 1px solid var(--border-color);">
                        <td style="padding: 0.5rem; color: var(--text-secondary);"><code>Escape</code></td>
                        <td style="padding: 0.5rem;">Close modals</td>
                    </tr>
                    <tr style="border-bottom: 1px solid var(--border-color);">
                        <td style="padding: 0.5rem; color: var(--text-secondary);"><code>Enter</code></td>
                        <td style="padding: 0.5rem;">Save inline edits</td>
                    </tr>
                </table>
            </div>

            <div class="docs-section">
                <h2 style="color: var(--accent); margin-bottom: 1rem;">❓ FAQ</h2>

                <details style="margin-bottom: 1rem;">
                    <summary style="cursor: pointer; font-weight: 500;">Why don't I see my changes?</summary>
                    <p style="color: var(--text-secondary); padding: 0.5rem 0 0 1rem;">
                        GitHub Pages can cache content. Try a hard refresh (Cmd+Shift+R) or open in an incognito window.
                    </p>
                </details>

                <details style="margin-bottom: 1rem;">
                    <summary style="cursor: pointer; font-weight: 500;">How do I create a new project?</summary>
                    <p style="color: var(--text-secondary); padding: 0.5rem 0 0 1rem;">
                        Click the ⚙️ Settings button (when logged in) → Add a new project with ID, name, icon, and color.
                    </p>
                </details>

                <details style="margin-bottom: 1rem;">
                    <summary style="cursor: pointer; font-weight: 500;">Can multiple people use this?</summary>
                    <p style="color: var(--text-secondary); padding: 0.5rem 0 0 1rem;">
                        Yes! Anyone with repo access can connect their GitHub token. Changes from all users sync automatically.
                    </p>
                </details>
            </div>
        </div>
    </div><!-- END view-docs -->

    <!-- PEOPLE VIEW -->
    <div id="view-people" class="view" style="display: none;">
        <div class="people-container">
            <div class="people-header">
                <h1>👥 Team</h1>
                <div class="people-stats" id="people-stats">
                    <!-- Stats filled by JS -->
                </div>
            </div>
            <div id="collaborators-container">
                <div class="people-loading">
                    <div class="spinner"></div>
                    <p>Loading collaborators...</p>
                </div>
            </div>
        </div>
    </div><!-- END view-people -->

    <!-- Auth Modal -->
    <div class="modal-overlay" id="auth-modal" onclick="if(event.target===this)hideAuthModal()">
        <div class="modal">
            <div class="modal-header">
                <h2 class="modal-title">🔐 Connect to GitHub</h2>
                <button class="modal-close" onclick="hideAuthModal()">&times;</button>
            </div>
            <div class="modal-body">
                <p style="color: var(--text-secondary); margin-bottom: 1.5rem;">
                    Connect your GitHub account to create, edit, and save tasks directly to the repository.
                </p>

                <div class="steps">
                    <div class="step">
                        <span class="step-number">1</span>
                        <div class="step-content">
                            <div class="step-title">Create a Personal Access Token</div>
                            <div class="step-description">
                                <a href="https://github.com/settings/tokens/new?scopes=repo&description=Mission%20Control%20Dashboard" target="_blank">
                                    Click here to create a token →
                                </a>
                            </div>
                        </div>
                    </div>
                    <div class="step">
                        <span class="step-number">2</span>
                        <div class="step-content">
                            <div class="step-title">Select "repo" scope</div>
                            <div class="step-description">This allows read/write access to repositories</div>
                        </div>
                    </div>
                    <div class="step">
                        <span class="step-number">3</span>
                        <div class="step-content">
                            <div class="step-title">Paste your token below</div>
                            <div class="step-description">The token starts with "ghp_"</div>
                        </div>
                    </div>
                </div>

                <div class="form-group">
                    <label class="form-label">GitHub Personal Access Token</label>
                    <input type="password" class="form-input" id="token-input" placeholder="ghp_xxxxxxxxxxxxxxxxxxxx" autocomplete="off">
                    <div class="form-hint">
                        🔒 Your token is stored locally and never sent anywhere except GitHub.
                    </div>
                    <div class="validation-loading" id="validation-loading">
                        <div class="spinner"></div>
                        <span>Validating token...</span>
                    </div>
                    <div class="validation-success" id="validation-success">
                        <span>✓</span>
                        <span>Connected as <strong id="validated-user"></strong></span>
                    </div>
                    <div class="validation-error" id="validation-error">
                        <span>✗</span>
                        <span id="error-message">Invalid token</span>
                    </div>
                </div>
            </div>
            <div class="modal-footer">
                <button class="btn btn-secondary" onclick="hideAuthModal()">Cancel</button>
                <button class="btn btn-primary" id="btn-save-token" onclick="validateAndSaveToken()" disabled>Connect</button>
            </div>
        </div>
    </div>

    <!-- Settings Modal -->
    <div class="modal-overlay" id="settings-modal" onclick="if(event.target===this)hideSettingsModal()">
        <div class="modal" style="max-width: 500px;">
            <div class="modal-header">
                <h2 class="modal-title">⚙️ Settings</h2>
                <button class="modal-close" onclick="hideSettingsModal()">&times;</button>
            </div>
            <div class="modal-body">
                <h3 style="margin-bottom: 12px; font-size: 1rem;">Gateway Connection</h3>
                <div style="margin-bottom: 16px; padding-bottom: 16px; border-bottom: 1px solid var(--border);">
                    <p style="font-size: 0.85rem; color: var(--text-secondary); margin-bottom: 8px;">Connect to your OpenClaw Gateway for Run History and real-time sync.</p>
                    <div style="display: flex; gap: 8px; margin-bottom: 8px;">
                        <input type="text" class="form-input" id="gateway-url-input" placeholder="http://localhost:18789" style="flex: 1;">
                        <button class="btn btn-primary" onclick="saveGatewayUrl()">Connect</button>
                    </div>
                    <div id="gateway-status" style="font-size: 0.8rem; margin-top: 6px; color: var(--text-secondary);"></div>
                    <div style="margin-top: 10px;">
                        <p style="font-size: 0.85rem; color: var(--text-secondary); margin-bottom: 8px;">Gateway Token (from gateway.auth.token in openclaw.json)</p>
                        <div style="display: flex; gap: 8px;">
                            <input type="password" class="form-input" id="gateway-token-input" placeholder="Gateway Auth Token" style="flex: 1;">
                            <button class="btn btn-secondary" onclick="toggleGatewayTokenVisibility()" title="Show/Hide">👁️</button>
                            <button class="btn btn-primary" onclick="saveGatewayToken()">Save</button>
                        </div>
                        <div id="gateway-token-status" style="font-size: 0.8rem; margin-top: 6px; color: var(--text-secondary);"></div>
                    </div>
                </div>
                
                <h3 style="margin-bottom: 12px; font-size: 1rem;">💭 Live Thinking</h3>
                <div style="margin-bottom: 16px; padding-bottom: 16px; border-bottom: 1px solid var(--border);">
                    <p style="font-size: 0.85rem; color: var(--text-secondary); margin-bottom: 8px;">Enable real-time thinking visibility during task processing. Requires Gateway Hooks Token.</p>
                    <div style="display: flex; gap: 8px;">
                        <input type="password" class="form-input" id="hooks-token-input" placeholder="Hooks Token (from openclaw.json)" style="flex: 1;">
                        <button class="btn btn-secondary" onclick="toggleHooksTokenVisibility()" title="Show/Hide">👁️</button>
                        <button class="btn btn-primary" onclick="saveHooksToken()">Save</button>
                    </div>
                    <div id="hooks-token-status" style="font-size: 0.8rem; margin-top: 6px; color: var(--text-secondary);"></div>
                </div>
                
                <h3 style="margin-bottom: 12px; font-size: 1rem;">Projects</h3>
                <div id="projects-list" class="projects-list"></div>

                <div class="add-project-form" style="margin-top: 16px; padding-top: 16px; border-top: 1px solid var(--border-color);">
                    <h4 style="margin-bottom: 8px; font-size: 0.9rem;" id="project-form-title">Add New Project</h4>
                    <div style="display: grid; gap: 8px;">
                        <input type="text" class="form-input" id="new-project-id" placeholder="ID (z.B. marketing)">
                        <input type="text" class="form-input" id="new-project-name" placeholder="Name (z.B. Marketing)">
                        <div style="margin-bottom: 8px;">
                            <label style="font-size: 0.8rem; color: var(--text-secondary);">Icon</label>
                            <div class="emoji-picker" style="display: flex; flex-wrap: wrap; gap: 4px; margin-top: 4px;">
                                <button type="button" class="emoji-btn" onclick="selectEmoji('📁')">📁</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('📊')">📊</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('💼')">💼</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('🚀')">🚀</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('💡')">💡</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('🎯')">🎯</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('📣')">📣</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('🛠️')">🛠️</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('📱')">📱</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('🌐')">🌐</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('💰')">💰</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('📝')">📝</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('🏠')">🏠</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('❤️')">❤️</button>
                                <button type="button" class="emoji-btn" onclick="selectEmoji('⭐')">⭐</button>
                                <input type="text" class="form-input" id="new-project-icon" placeholder="or custom..." style="width: 100px; font-size: 1.1rem;">
                            </div>
                        </div>
                        <div style="display: flex; gap: 8px; align-items: center;">
                            <label style="font-size: 0.8rem; color: var(--text-secondary);">Farbe:</label>
                            <input type="color" id="new-project-color" value="#6366f1" style="width: 50px; height: 32px; border: none; cursor: pointer; border-radius: 4px;">
                            <button class="btn btn-secondary" id="btn-cancel-project" onclick="cancelEditProject()" style="display: none;">Cancel</button>
                            <button class="btn btn-primary" id="btn-save-project" onclick="saveProject()" style="flex: 1;">+ Add Project</button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Commit Modal -->
    <div class="modal-overlay" id="commit-modal" onclick="if(event.target===this)hideCommitModal()">
        <div class="modal">
            <div class="modal-header">
                <h2 class="modal-title">💾 Save Changes to GitHub</h2>
                <button class="modal-close" onclick="hideCommitModal()">&times;</button>
            </div>
            <div class="modal-body">
                <div class="form-group">
                    <label class="form-label">Commit Message</label>
                    <input type="text" class="form-input" id="commit-message" placeholder="Update tasks" autocomplete="off">
                    <div class="form-hint">
                        Describe what you changed (optional - will use default if empty)
                    </div>
                </div>
                <div id="changes-summary" style="margin-top: 1rem; padding: 1rem; background: var(--bg-card); border-radius: 6px; font-size: 0.875rem;">
                    <!-- Changes will be listed here -->
                </div>
            </div>
            <div class="modal-footer">
                <button class="btn btn-secondary" onclick="hideCommitModal()">Cancel</button>
                <button class="btn btn-primary" id="btn-commit" onclick="commitChanges()">
                    <span id="commit-btn-text">Commit & Push</span>
                    <div class="spinner" id="commit-spinner" style="display: none;"></div>
                </button>
            </div>
        </div>
    </div>

    <!-- Task Edit Modal -->
    <div class="modal-overlay" id="task-modal" onclick="if(event.target===this)hideTaskModal()">
        <div class="modal" style="max-width: 600px;">
            <div class="modal-header">
                <h2 class="modal-title" id="task-modal-title">Edit Task</h2>
                <button class="modal-close" onclick="hideTaskModal()">&times;</button>
            </div>
            <div class="modal-body">
                <div class="form-group">
                    <label class="form-label">Title</label>
                    <input type="text" class="form-input" id="task-title" placeholder="Task title">
                </div>
                <div class="form-group">
                    <label class="form-label">Description</label>
                    <textarea class="form-input" id="task-description" rows="3" placeholder="Task description" style="resize: vertical;"></textarea>
                </div>
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
                    <div class="form-group">
                        <label class="form-label">Status</label>
                        <select class="form-input" id="task-status">
                            <option value="scheduled">Scheduled</option>
                            <option value="backlog">Backlog</option>
                            <option value="in_progress">In Progress</option>
                            <option value="review">Review</option>
                            <option value="done">Done</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <label class="form-label">Priority</label>
                        <select class="form-input" id="task-priority">
                            <option value="low">Low</option>
                            <option value="medium">Medium</option>
                            <option value="high">High</option>
                        </select>
                    </div>
                </div>
                <div class="form-group">
                    <label class="form-label">Project</label>
                    <select class="form-input" id="task-project">
                        <!-- Populated dynamically from STATE.data.projects -->
                    </select>
                </div>
                <div class="form-group">
                    <label class="form-label">Tags</label>
                    <div id="tags-chips" class="tags-chips-container" style="display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 8px;"></div>
                    <div style="display: flex; gap: 8px;">
                        <input type="text" class="form-input" id="new-tag-input" placeholder="Add tag..." style="flex: 1;" onkeydown="if(event.key==='Enter'){event.preventDefault();addTag();}">
                        <button class="btn btn-secondary btn-small" onclick="addTag()">+ Add</button>
                    </div>
                    <input type="hidden" id="task-tags">
                </div>

                <!-- Subtasks Section -->
                <div class="form-group" id="subtasks-section">
                    <label class="form-label">Subtasks</label>
                    <div class="subtasks-list" id="subtasks-list"></div>
                    <div class="subtask-add">
                        <input type="text" class="form-input" id="new-subtask-input" placeholder="Add new subtask...">
                        <button class="btn btn-secondary btn-small" onclick="addSubtask()">+ Add</button>
                    </div>
                </div>

                <!-- Comments Section -->
                <div class="form-group" id="comments-section">
                    <label class="form-label">Comments</label>
                    <div class="comments-list" id="comments-list"></div>
                    <div class="comment-add">
                        <textarea class="form-input" id="new-comment-input" rows="2" placeholder="Add a comment..."></textarea>
                        <button class="btn btn-secondary btn-small" onclick="addComment()">Post Comment</button>
                    </div>
                </div>
                
                <!-- Learnings Section (visible only in review status) -->
                <div class="form-group" id="learnings-section" style="display: none;">
                    <label class="form-label">
                        🧠 Learnings from this Task
                        <span class="learnings-hint">(Accept learnings to save to Memory)</span>
                    </label>
                    <div class="learnings-list" id="learnings-list">
                        <!-- Learnings will be rendered here -->
                    </div>
                    <div class="learnings-actions">
                        <button class="btn btn-secondary btn-small" onclick="extractLearnings()">🔍 Extract from Comments</button>
                        <button class="btn btn-secondary btn-small" onclick="addManualLearning()">+ Add Learning</button>
                    </div>
                </div>
            </div>
            <div class="modal-footer">
                <button class="btn btn-danger" id="btn-delete-task" onclick="deleteTask()" style="margin-right: auto;">Delete</button>
                <button class="btn btn-secondary" id="btn-task-to-cron" onclick="openTaskToCronWizard(currentEditingTaskId)" title="Convert to recurring cron job">⏰ As Cron</button>
                <button class="btn btn-secondary" onclick="hideTaskModal()">Cancel</button>
                <button class="btn btn-primary" onclick="saveTask()">Save Task</button>
            </div>
        </div>
    </div>

    <!-- Toast Container -->
    <div class="toast-container" id="toast-container"></div>

    <script>
        // === CONFIG ===
        // Auto-detect repo from GitHub Pages URL (works for any fork)
        const getRepoFromURL = () => {
            const hostname = window.location.hostname;
            const pathname = window.location.pathname;
            // GitHub Pages format: {owner}.github.io/{repo}/
            if (hostname.includes('.github.io')) {
                const owner = hostname.split('.github.io')[0];
                const repo = pathname.split('/')[1] || 'mission-control';
                return { owner, repo };
            }
            // Fallback for local development
            return { owner: 'rdsthomas', repo: 'mission-control' };
        };
        const { owner: detectedOwner, repo: detectedRepo } = getRepoFromURL();
        
        const CONFIG = {
            owner: detectedOwner,
            repo: detectedRepo,
            branch: 'main',
            tasksFile: 'data/tasks.json'
        };

        // === STATE ===
        let STATE = {
            user: null,
            token: null,
            data: null,  // Loaded from GitHub or fallback
            originalData: null,  // For detecting changes
            hasUnsavedChanges: false,
            isLoading: false,
            gatewayUrl: null,  // Set via config or auto-detected
            sessionKey: null,  // Session key for thinking visibility
            skills: [],  // Skills list for skill column
            crons: [],   // Crons list for recurring column
            searchQuery: '',  // Current search filter
            thinkingHistory: {},  // Task ID -> thinking blocks
            thinkingPolling: null,  // Polling interval ID
            expandedTasks: new Set()  // Set of expanded task IDs
        };
        
        // Gateway URL detection
        const KNOWN_GATEWAY_URLS = [
            'http://localhost:18789',
            'http://localhost:3033',
            'https://your-gateway.example.com'
        ];
        
        function getGatewayUrl() {
            // 1. Check URL query parameter (highest priority)
            const urlParams = new URLSearchParams(window.location.search);
            const queryGateway = urlParams.get('gateway');
            if (queryGateway) {
                // Save to localStorage for future visits
                localStorage.setItem('mc_gateway_url', queryGateway);
                STATE.gatewayUrl = queryGateway;
                // Clean URL (remove query param)
                if (window.history.replaceState) {
                    const cleanUrl = window.location.pathname + window.location.hash;
                    window.history.replaceState({}, document.title, cleanUrl);
                }
                return queryGateway;
            }
            
            // 2. Check if manually configured in state
            if (STATE.gatewayUrl) return STATE.gatewayUrl;
            
            // 3. Check localStorage
            const stored = localStorage.getItem('mc_gateway_url');
            if (stored) return stored;
            
            // 4. Auto-detect for local development
            const isLocal = location.hostname === 'localhost' || 
                           location.hostname === '127.0.0.1' ||
                           location.protocol === 'file:';
            if (isLocal) return 'http://localhost:18789';
            
            // 5. Return null - will trigger auto-probe
            return null;
        }
        
        function setGatewayUrl(url) {
            STATE.gatewayUrl = url;
            if (url) {
                localStorage.setItem('mc_gateway_url', url);
            } else {
                localStorage.removeItem('mc_gateway_url');
            }
        }
        
        // === GATEWAY ADAPTER (OpenClaw /tools/invoke) ===
        
        /**
         * Invoke an OpenClaw tool via /tools/invoke.
         * @param {string} tool - Tool name (e.g. 'cron')
         * @param {object} args - Tool arguments
         * @param {object} [opts] - { gatewayUrl, token, timeout }
         * @returns {Promise<object>} - result from data.result
         * @throws on network/HTTP/invoke errors
         */
        async function gatewayInvoke(tool, args, opts = {}) {
            const url = opts.gatewayUrl || getGatewayUrl();
            if (!url) throw new Error('No gateway URL configured');
            
            const token = opts.token !== undefined ? opts.token 
                : (localStorage.getItem(`gateway_token_${btoa(url)}`) || '');
            
            const headers = {
                'Content-Type': 'application/json',
                'ngrok-skip-browser-warning': 'true'
            };
            if (token) headers['Authorization'] = `Bearer ${token}`;
            
            const controller = new AbortController();
            const timeoutMs = opts.timeout || 30000;
            const timeoutId = setTimeout(() => controller.abort(), timeoutMs);
            
            let response;
            try {
                response = await fetch(`${url}/tools/invoke`, {
                    method: 'POST',
                    headers,
                    body: JSON.stringify({ tool, args }),
                    signal: controller.signal
                });
            } finally {
                clearTimeout(timeoutId);
            }
            
            if (!response.ok) {
                const text = await response.text().catch(() => '');
                const err = new Error(`Gateway error ${response.status}: ${text.substring(0, 200)}`);
                err.status = response.status;
                throw err;
            }
            
            const data = await response.json();
            if (!data.ok) throw new Error(data.error || 'Gateway invoke failed');
            return data.result;
        }
        
        /**
         * Probe whether a gateway URL is reachable.
         * Returns true if the gateway responds (even with 401).
         */
        async function probeGateway(url) {
            try {
                const token = localStorage.getItem(`gateway_token_${btoa(url)}`) || '';
                await gatewayInvoke('cron', { action: 'list' }, { gatewayUrl: url, token, timeout: 3000 });
                return true;
            } catch (e) {
                // 401 = gateway is alive but needs auth
                if (e.status === 401) return true;
                return false;
            }
        }
        
        // Extract structured data from tools/invoke response
        function extractInvokeData(result) {
            // Prefer details (structured) over content[0].text (JSON string)
            if (result.details) return result.details;
            if (result.content && result.content[0] && result.content[0].text) {
                try { return JSON.parse(result.content[0].text); } catch(e) {}
            }
            return result;
        }
        
        // Auto-probe known Gateway URLs
        async function autoProbeGateway() {
            if (STATE.gatewayUrl || localStorage.getItem('mc_gateway_url')) {
                return getGatewayUrl();
            }
            
            console.log('Auto-probing Gateway URLs...');
            
            for (const url of KNOWN_GATEWAY_URLS) {
                try {
                    const found = await probeGateway(url);
                    if (found) {
                        console.log(`✓ Gateway found at ${url}`);
                        setGatewayUrl(url);
                        return url;
                    }
                } catch (e) {
                    console.log(`✗ Gateway not available at ${url}`);
                }
            }
            
            console.log('No Gateway found via auto-probe');
            return null;
        }
// === EMBEDDED DATA (fallback when not logged in) ===
        const FALLBACK_DATA = {
            tasks: [
                // === TEMPLATES (reusable task templates) ===
                {
                    id: "task_p01",
                    title: "Weekly backup check",
                    description: "Verify all automated backups completed successfully",
                    status: "backlog",
                    isTemplate: true,
                    baseStatus: "backlog",
                    project: "devops",
                    tags: ["devops", "maintenance"],
                    subtasks: [
                        { id: "sub_001", title: "Check database backups", done: false },
                        { id: "sub_002", title: "Verify file storage sync", done: false },
                        { id: "sub_003", title: "Test restore procedure", done: false }
                    ],
                    priority: "high",
                    executionCount: 0,
                    createdAt: "2026-01-15T09:00:00Z"
                },
                {
                    id: "task_p02",
                    title: "Review analytics dashboard",
                    description: "Check KPIs and identify trends or anomalies",
                    status: "backlog",
                    isTemplate: true,
                    baseStatus: "backlog",
                    project: "growth",
                    tags: ["growth", "analytics"],
                    subtasks: [],
                    priority: "medium",
                    executionCount: 0,
                    createdAt: "2026-01-15T09:00:00Z"
                },
                // === BACKLOG ===
                {
                    id: "task_001",
                    title: "Redesign landing page",
                    description: "Modern refresh with improved conversion focus and mobile-first approach",
                    status: "backlog",
                    project: "design",
                    tags: ["design", "growth"],
                    subtasks: [
                        { id: "sub_001", title: "Competitor analysis", done: false },
                        { id: "sub_002", title: "Wireframe concepts", done: false },
                        { id: "sub_003", title: "Design mockups", done: false },
                        { id: "sub_004", title: "Get stakeholder feedback", done: false }
                    ],
                    priority: "high",
                    createdAt: "2026-01-20T10:00:00Z"
                },
                {
                    id: "task_002",
                    title: "Plan weekend hiking trip",
                    description: "Research trails, check weather, prepare gear for Saturday adventure",
                    status: "backlog",
                    project: "personal",
                    tags: ["personal", "wellness"],
                    subtasks: [
                        { id: "sub_001", title: "Choose trail (moderate difficulty)", done: false },
                        { id: "sub_002", title: "Check weather forecast", done: false },
                        { id: "sub_003", title: "Pack essentials", done: false }
                    ],
                    priority: "low",
                    createdAt: "2026-01-25T18:00:00Z"
                },
                {
                    id: "task_003",
                    title: "Set up CI/CD pipeline",
                    description: "Automate testing and deployment for the main project repository",
                    status: "backlog",
                    project: "devops",
                    tags: ["devops", "automation"],
                    subtasks: [
                        { id: "sub_001", title: "Configure GitHub Actions", done: false },
                        { id: "sub_002", title: "Add test coverage reports", done: false },
                        { id: "sub_003", title: "Set up staging environment", done: false },
                        { id: "sub_004", title: "Document deployment process", done: false }
                    ],
                    priority: "high",
                    createdAt: "2026-01-22T14:00:00Z"
                },
                {
                    id: "task_004",
                    title: "Research email automation tools",
                    description: "Compare options for newsletter and drip campaigns",
                    status: "backlog",
                    project: "growth",
                    tags: ["growth", "research"],
                    subtasks: [],
                    priority: "medium",
                    createdAt: "2026-01-24T11:00:00Z"
                },
                // === IN PROGRESS ===
                {
                    id: "task_005",
                    title: "Implement dark mode",
                    description: "Add theme toggle with system preference detection and persistence",
                    status: "in_progress",
                    project: "devops",
                    tags: ["devops", "design"],
                    subtasks: [
                        { id: "sub_001", title: "Define color variables", done: true },
                        { id: "sub_002", title: "Create theme toggle component", done: true },
                        { id: "sub_003", title: "Persist preference in localStorage", done: false },
                        { id: "sub_004", title: "Test across browsers", done: false }
                    ],
                    priority: "medium",
                    createdAt: "2026-01-23T09:00:00Z"
                },
                {
                    id: "task_006",
                    title: "Write Q1 blog post",
                    description: "Industry trends article for company blog, target 1500 words",
                    status: "in_progress",
                    project: "growth",
                    tags: ["growth", "content"],
                    subtasks: [
                        { id: "sub_001", title: "Outline key points", done: true },
                        { id: "sub_002", title: "Write first draft", done: true },
                        { id: "sub_003", title: "Add visuals and examples", done: false },
                        { id: "sub_004", title: "SEO optimization", done: false }
                    ],
                    priority: "medium",
                    createdAt: "2026-01-21T10:00:00Z"
                },
                {
                    id: "task_007",
                    title: "Organize home office",
                    description: "Declutter desk, improve cable management, add plants",
                    status: "in_progress",
                    project: "personal",
                    tags: ["personal", "wellness"],
                    subtasks: [
                        { id: "sub_001", title: "Sort through papers", done: true },
                        { id: "sub_002", title: "Order cable organizers", done: true },
                        { id: "sub_003", title: "Buy desk plant", done: false }
                    ],
                    priority: "low",
                    createdAt: "2026-01-26T15:00:00Z"
                },
                // === REVIEW ===
                {
                    id: "task_008",
                    title: "API documentation update",
                    description: "Complete overhaul of REST API docs with examples and error codes",
                    status: "review",
                    project: "devops",
                    tags: ["devops", "documentation"],
                    subtasks: [
                        { id: "sub_001", title: "Document all endpoints", done: true },
                        { id: "sub_002", title: "Add request/response examples", done: true },
                        { id: "sub_003", title: "Include authentication guide", done: true },
                        { id: "sub_004", title: "Peer review", done: false }
                    ],
                    priority: "high",
                    createdAt: "2026-01-18T09:00:00Z"
                },
                {
                    id: "task_009",
                    title: "New logo concepts",
                    description: "Three variations for brand refresh, awaiting team vote",
                    status: "review",
                    project: "design",
                    tags: ["design", "branding"],
                    subtasks: [
                        { id: "sub_001", title: "Minimalist version", done: true },
                        { id: "sub_002", title: "Bold/modern version", done: true },
                        { id: "sub_003", title: "Classic refined version", done: true }
                    ],
                    priority: "medium",
                    createdAt: "2026-01-19T11:00:00Z"
                },
                // === DONE ===
                {
                    id: "task_010",
                    title: "Fix login redirect bug",
                    description: "Users were redirected to wrong page after OAuth login",
                    status: "done",
                    project: "devops",
                    tags: ["devops", "bugfix"],
                    subtasks: [
                        { id: "sub_001", title: "Reproduce issue", done: true },
                        { id: "sub_002", title: "Identify root cause", done: true },
                        { id: "sub_003", title: "Implement fix", done: true },
                        { id: "sub_004", title: "Write regression test", done: true }
                    ],
                    priority: "high",
                    createdAt: "2026-01-17T08:00:00Z"
                },
                {
                    id: "task_011",
                    title: "Quarterly tax prep",
                    description: "Gather documents and submit to accountant",
                    status: "done",
                    project: "personal",
                    tags: ["personal", "finance"],
                    subtasks: [
                        { id: "sub_001", title: "Export bank statements", done: true },
                        { id: "sub_002", title: "Organize receipts", done: true },
                        { id: "sub_003", title: "Send to accountant", done: true }
                    ],
                    priority: "high",
                    createdAt: "2026-01-10T09:00:00Z"
                },
                {
                    id: "task_012",
                    title: "Social media content calendar",
                    description: "Plan posts for February across all platforms",
                    status: "done",
                    project: "growth",
                    tags: ["growth", "content"],
                    subtasks: [
                        { id: "sub_001", title: "Identify key dates/events", done: true },
                        { id: "sub_002", title: "Draft post ideas", done: true },
                        { id: "sub_003", title: "Schedule in buffer", done: true }
                    ],
                    priority: "medium",
                    createdAt: "2026-01-12T14:00:00Z"
                }
            ],
            projects: [
                { id: "devops", name: "DevOps", color: "#3b82f6", icon: "💻" },
                { id: "growth", name: "Growth", color: "#10b981", icon: "📈" },
                { id: "design", name: "Design", color: "#f59e0b", icon: "🎨" },
                { id: "personal", name: "Personal", color: "#8b5cf6", icon: "🏠" },
                { id: "wellness", name: "Wellness", color: "#ec4899", icon: "🧘" }
            ],
            activities: [
                { type: "completed", actor: "You", task: "Social media content calendar", time: "2 hours ago" },
                { type: "moved", actor: "AI Assistant", task: "API documentation update", from: "in_progress", to: "review", time: "4 hours ago" },
                { type: "created", actor: "You", task: "Plan weekend hiking trip", time: "yesterday" },
                { type: "completed", actor: "You", task: "Fix login redirect bug", time: "2 days ago" },
                { type: "moved", actor: "AI Assistant", task: "Implement dark mode", from: "backlog", to: "in_progress", time: "3 days ago" }
            ],
            lastUpdated: new Date().toISOString()
        };
        async function loadTasksFromGitHub() {
            if (!STATE.token) {
                console.log('No token, using fallback data');
                STATE.data = JSON.parse(JSON.stringify(FALLBACK_DATA));
                return;
            }

            STATE.isLoading = true;
            showToast('success', '📥 Loading tasks from GitHub...');

            try {
                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/${CONFIG.tasksFile}`,
                    {
                        headers: {
                            'Authorization': `token ${STATE.token}`,
                            'Accept': 'application/vnd.github.v3+json'
                        }
                    }
                );

                if (!response.ok) {
                    throw new Error('Could not load tasks file');
                }

                const fileData = await response.json();
                // UTF-8 safe base64 decode
                const bytes = Uint8Array.from(atob(fileData.content), c => c.charCodeAt(0));
                const content = new TextDecoder().decode(bytes);
                const data = JSON.parse(content);

                STATE.data = data;
                STATE.originalData = JSON.parse(JSON.stringify(data));
                STATE.fileSha = fileData.sha;  // Needed for updates

                console.log('Loaded tasks from GitHub:', data.tasks.length, 'tasks');
                showToast('success', `✓ Loaded ${data.tasks.length} tasks from GitHub`);

            } catch (error) {
                console.error('Error loading from GitHub:', error);
                showToast('error', 'Could not load from GitHub, using cached data');
                STATE.data = JSON.parse(JSON.stringify(FALLBACK_DATA));
            }

            STATE.isLoading = false;
            renderAll();
        }

        async function saveTasksToGitHub(commitMessage, forceOverwrite = false) {
            if (!STATE.token || !STATE.data) {
                showToast('error', 'Not logged in');
                return false;
            }

            // Block polling during save
            STATE.isSaving = true;
            
            try {
                // CONFLICT DETECTION: Check if remote has newer version
                if (!forceOverwrite) {
                    const checkResponse = await fetch(
                        `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/${CONFIG.tasksFile}`,
                        {
                            headers: {
                                'Authorization': `token ${STATE.token}`,
                                'Accept': 'application/vnd.github.v3+json',
                                'If-None-Match': ''  // Bypass cache
                            }
                        }
                    );
                    if (checkResponse.ok) {
                        const remoteFile = await checkResponse.json();
                        if (remoteFile.sha !== STATE.fileSha) {
                            STATE.isSaving = false;
                            // Show conflict dialog
                            const choice = await showConflictDialog();
                            if (choice === 'reload') {
                                // Reload remote version
                                const bytes = Uint8Array.from(atob(remoteFile.content), c => c.charCodeAt(0));
                                const content = new TextDecoder().decode(bytes);
                                STATE.data = JSON.parse(content);
                                STATE.originalData = JSON.parse(JSON.stringify(STATE.data));
                                STATE.fileSha = remoteFile.sha;
                                STATE.hasUnsavedChanges = false;
                                renderAll();
                                showToast('info', '🔄 Loaded latest version from GitHub');
                                return false;
                            } else if (choice === 'overwrite') {
                                // Continue with save, using new SHA
                                STATE.fileSha = remoteFile.sha;
                                return saveTasksToGitHub(commitMessage + ' [overwrite]', true);
                            } else {
                                // Cancelled
                                return false;
                            }
                        }
                    }
                }

                const content = btoa(unescape(encodeURIComponent(JSON.stringify(STATE.data, null, 2))));

                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/${CONFIG.tasksFile}`,
                    {
                        method: 'PUT',
                        headers: {
                            'Authorization': `token ${STATE.token}`,
                            'Accept': 'application/vnd.github.v3+json',
                            'Content-Type': 'application/json'
                        },
                        body: JSON.stringify({
                            message: commitMessage || 'Update tasks via Mission Control',
                            content: content,
                            sha: STATE.fileSha,
                            branch: CONFIG.branch
                        })
                    }
                );

                if (!response.ok) {
                    const error = await response.json();
                    // Handle 409 Conflict specifically
                    if (response.status === 409) {
                        STATE.isSaving = false;
                        showToast('warning', '⚠️ Conflict detected - please refresh');
                        return false;
                    }
                    throw new Error(error.message || 'Failed to save');
                }

                const result = await response.json();
                STATE.fileSha = result.content.sha;
                STATE.originalData = JSON.parse(JSON.stringify(STATE.data));
                STATE.hasUnsavedChanges = false;
                document.getElementById('unsaved-banner').classList.remove('visible');

                showToast('success', '✓ Saved to GitHub!');
                STATE.isSaving = false;
                return true;

            } catch (error) {
                console.error('Error saving to GitHub:', error);
                showToast('error', `Failed to save: ${error.message}`);
                STATE.isSaving = false;
                return false;
            }
        }

        // Conflict resolution dialog
        // === MODAL FACTORY ===
        function createModal({ id, title, body, footer, maxWidth = '500px', onClose = null }) {
            // Remove existing modal with same ID
            const existing = document.getElementById(id);
            if (existing) existing.remove();

            const dialog = document.createElement('div');
            dialog.className = 'modal-overlay visible';
            dialog.id = id;
            
            // Close on backdrop click
            dialog.addEventListener('click', (e) => {
                if (e.target === dialog) {
                    closeModal(id);
                    if (onClose) onClose();
                }
            });

            dialog.innerHTML = `
                <div class="modal" style="max-width: ${maxWidth};">
                    <div class="modal-header">
                        <h2 class="modal-title">${title}</h2>
                        <button class="modal-close" onclick="closeModal('${id}')">&times;</button>
                    </div>
                    <div class="modal-body">${body}</div>
                    ${footer ? `<div class="modal-footer">${footer}</div>` : ''}
                </div>
            `;

            document.body.appendChild(dialog);
            return dialog;
        }

        function closeModal(id) {
            const modal = document.getElementById(id);
            if (modal) {
                modal.classList.remove('visible');
                setTimeout(() => modal.remove(), 200);
            }
        }

        // Global ESC key handler for modals
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape') {
                const visibleModal = document.querySelector('.modal-overlay.visible');
                if (visibleModal) {
                    closeModal(visibleModal.id);
                }
            }
        });

        function showConflictDialog() {
            return new Promise((resolve) => {
                const dialog = document.createElement('div');
                dialog.className = 'modal-overlay visible';
                dialog.id = 'conflict-dialog';
                dialog.innerHTML = `
                    <div class="modal" style="max-width: 450px;">
                        <div class="modal-header">
                            <h2 class="modal-title">⚠️ Newer Version Exists</h2>
                        </div>
                        <div class="modal-body">
                            <p style="margin-bottom: 16px;">Someone else (or another process) has updated the tasks since you loaded them.</p>
                            <p style="margin-bottom: 16px;"><strong>What would you like to do?</strong></p>
                        </div>
                        <div class="modal-footer" style="display: flex; gap: 8px; justify-content: flex-end;">
                            <button class="btn btn-secondary" onclick="document.getElementById('conflict-dialog').remove(); window._conflictResolve('cancel')">Cancel</button>
                            <button class="btn btn-primary" onclick="document.getElementById('conflict-dialog').remove(); window._conflictResolve('reload')">🔄 Load Latest</button>
                            <button class="btn btn-danger" onclick="document.getElementById('conflict-dialog').remove(); window._conflictResolve('overwrite')">⚠️ Overwrite</button>
                        </div>
                    </div>
                `;
                document.body.appendChild(dialog);
                window._conflictResolve = resolve;
            });
        }

        // === ERROR BOUNDARY FOR RENDER FUNCTIONS ===
        function safeRender(fn, sectionName = 'section') {
            try {
                fn();
            } catch (error) {
                console.error(`Error rendering ${sectionName}:`, error);
                showToast('error', `Failed to render ${sectionName}. Check console for details.`);
            }
        }

        function renderAll() {
            safeRender(renderFilters, 'filters');
            safeRender(renderTasks, 'tasks');
            safeRender(renderCrons, 'crons');
            safeRender(renderTemplates, 'templates');
            safeRender(renderScheduledTasks, 'scheduled tasks');
            safeRender(renderActivity, 'activity');
            safeRender(updateStats, 'stats');
            safeRender(updateProjectDropdown, 'projects');
        }

        // === CRON RENDERING ===
        async function loadCronsFromGitHub() {
            try {
                const token = STATE.token || localStorage.getItem('gh_token');
                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/data/crons.json`,
                    { headers: { 'Authorization': `token ${token}` } }
                );
                
                if (response.ok) {
                    const data = await response.json();
                    const content = JSON.parse(decodeURIComponent(escape(atob(data.content))));
                    STATE.crons = content.crons || [];
                    STATE.cronsSha = data.sha; // Save SHA for later updates
                    renderCrons();
                }
            } catch (e) {
                console.log('No crons.json found or error loading:', e);
                STATE.crons = [];
            }
        }
        
        // Save crons to GitHub (for fallback when Gateway unavailable)
        async function saveCronsToGitHub(commitMessage) {
            if (!STATE.token) {
                showToast('error', 'Not logged in - cannot save crons');
                return false;
            }
            
            try {
                const content = btoa(unescape(encodeURIComponent(JSON.stringify({ crons: STATE.crons }, null, 2))));
                
                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/data/crons.json`,
                    {
                        method: 'PUT',
                        headers: {
                            'Authorization': `token ${STATE.token}`,
                            'Accept': 'application/vnd.github.v3+json',
                            'Content-Type': 'application/json'
                        },
                        body: JSON.stringify({
                            message: commitMessage || 'Update crons via Mission Control',
                            content: content,
                            sha: STATE.cronsSha,
                            branch: CONFIG.branch
                        })
                    }
                );
                
                if (!response.ok) {
                    const error = await response.json();
                    throw new Error(error.message || 'Failed to save crons');
                }
                
                const result = await response.json();
                STATE.cronsSha = result.content.sha;
                return true;
                
            } catch (error) {
                console.error('Error saving crons to GitHub:', error);
                showToast('error', `Failed to save crons: ${error.message}`);
                return false;
            }
        }

        // Load crons from OpenClaw Gateway (primary source when available)
        async function loadCronsFromGateway() {
            const gatewayUrl = getGatewayUrl();
            if (!gatewayUrl) return false;
            
            try {
                const result = await gatewayInvoke('cron', { action: 'list', includeDisabled: true });
                const data = extractInvokeData(result);
                const jobs = data.jobs || [];
                
                // Map gateway format → dashboard format
                STATE.crons = jobs.map(job => ({
                    id: job.id,
                    name: job.name || '(unnamed)',
                    prompt: job.payload?.text || '',
                    schedule: job.schedule?.expr || job.schedule?.everyMs || '',
                    scheduleKind: job.schedule?.kind || 'cron',
                    scheduleHuman: cronToHuman(job.schedule?.expr || ''),
                    timezone: job.schedule?.tz || 'UTC',
                    enabled: job.enabled !== false,
                    sessionTarget: job.sessionTarget || 'main',
                    payload: job.payload,
                    tags: job.tags || [],
                    project: job.project || '',
                    lastRunAt: job.state?.lastRunAtMs ? new Date(job.state.lastRunAtMs).toISOString() : null,
                    nextRunAt: job.state?.nextRunAtMs ? new Date(job.state.nextRunAtMs).toISOString() : null,
                    lastStatus: job.state?.lastStatus || null,
                    lastDurationMs: job.state?.lastDurationMs || 0,
                    consecutiveErrors: job.state?.consecutiveErrors || 0,
                    _source: 'gateway'
                }));
                
                console.log(`✓ Loaded ${STATE.crons.length} crons from Gateway`);
                renderCrons();
                return true;
            } catch (e) {
                console.log('Failed to load crons from Gateway:', e.message);
                return false;
            }
        }
        
        function renderCrons() {
            const container = document.getElementById('tasks-recurring');
            const countEl = document.getElementById('count-recurring');
            let crons = STATE.crons || [];
            
            // Apply project filter (matches project OR tags containing the filter)
            if (currentFilter !== 'all') {
                crons = crons.filter(c => 
                    c.project === currentFilter || 
                    (c.tags || []).includes(currentFilter)
                );
            }
            
            // Apply search filter (also search in tags)
            if (searchQuery) {
                crons = crons.filter(c => {
                    const nameMatch = (c.name || '').toLowerCase().includes(searchQuery);
                    const promptMatch = (c.prompt || '').toLowerCase().includes(searchQuery);
                    const scheduleMatch = (c.scheduleHuman || c.schedule || '').toLowerCase().includes(searchQuery);
                    const tagMatch = (c.tags || []).some(tag => tag.toLowerCase().includes(searchQuery));
                    return nameMatch || promptMatch || scheduleMatch || tagMatch;
                });
            }
            
            // Auto-Sort: By lastRunAt (newest first), enabled jobs first
            crons.sort((a, b) => {
                // Enabled jobs first
                if (a.enabled !== b.enabled) return a.enabled ? -1 : 1;
                // Then by lastRunAt (newest first)
                const timeA = a.lastRunAt ? new Date(a.lastRunAt).getTime() : 0;
                const timeB = b.lastRunAt ? new Date(b.lastRunAt).getTime() : 0;
                return timeB - timeA;
            });
            
            countEl.textContent = crons.filter(c => c.enabled).length;
            
            if (crons.length === 0) {
                container.innerHTML = searchQuery || currentFilter !== 'all' 
                    ? '<div class="empty-state">No matching cron jobs</div>'
                    : '<div class="empty-state">No recurring jobs</div>';
                return;
            }
            
            container.innerHTML = crons.map(cron => {
                const statusClass = cron.pendingExecution ? 'pending' :
                                   cron.pending ? 'pending' :
                                   !cron.enabled ? 'disabled' : 
                                   cron.lastStatus === 'error' ? 'error' : 
                                   isRunning(cron) ? 'running' : 'ok';
                const statusText = cron.pendingExecution ? 'Queued ⏳' :
                                  cron.pending ? 'Pending sync' :
                                  !cron.enabled ? 'Disabled' :
                                  isRunning(cron) ? 'Running...' :
                                  cron.lastStatus === 'error' ? 'Error' : 'Active';
                const nextRun = cron.pendingExecution ? 'Will run on sync' : 
                               cron.pending ? '⏳' : (cron.nextRunAt ? formatRelativeTime(new Date(cron.nextRunAt)) : 'N/A');
                
                const projectData = cron.project ? (STATE.data?.projects || []).find(p => p.id === cron.project) : null;
                const projectTag = projectData ? `<span class="task-tag" style="background: ${projectData.color}20; color: ${projectData.color};">${projectData.icon || ''} ${projectData.name}</span>` : '';
                const cronTags = (cron.tags || []).map(tag => `<span class="task-tag ${tag}">${tag}</span>`).join('');
                const allTags = [projectTag, cronTags].filter(Boolean).join('');
                
                return `
                    <div class="cron-card" 
                         data-cron-id="${cron.id}"
                         draggable="true"
                         ondragstart="handleCronDragStart(event, '${cron.id}')"
                         ondragend="handleCronDragEnd(event)"
                         onclick="openCronDetail('${cron.id}')">
                        <div class="cron-name">${cron.name}</div>
                        <div class="cron-schedule">${cron.scheduleHuman || cronToHuman(cron.schedule) || cron.schedule}</div>
                        ${allTags ? `<div class="task-tags" style="margin: 0.5rem 0;">${allTags}</div>` : ''}
                        <div class="cron-status">
                            <span class="cron-status-dot ${statusClass}"></span>
                            <span>${statusText}</span>
                        </div>
                        <div class="cron-next">Next: ${nextRun}</div>
                    </div>
                `;
            }).join('');
        }

        function isRunning(cron) {
            if (!cron.nextRunAt) return false;
            const nextRun = new Date(cron.nextRunAt).getTime();
            const now = Date.now();
            // Smart running detection:
            // 1. nextRunAt is in the past (job should have started)
            // 2. Within expected duration window (avgDurationMs or fallback to 5 min)
            const expectedDuration = cron.avgDurationMs || 300000; // Default 5 minutes
            const maxRunTime = Math.max(expectedDuration, 60000); // At least 1 minute window
            return nextRun <= now && (now - nextRun) < maxRunTime;
        }

        function formatRelativeTime(date) {
            const now = new Date();
            const diff = date - now;
            const minutes = Math.floor(diff / 60000);
            const hours = Math.floor(diff / 3600000);
            const days = Math.floor(diff / 86400000);
            
            if (diff < 0) return 'overdue';
            if (minutes < 60) return `in ${minutes}m`;
            if (hours < 24) return `in ${hours}h`;
            return `in ${days}d`;
        }

        // === SKILLS RENDERING ===
        async function loadSkillsFromGitHub() {
            try {
                const token = STATE.token || localStorage.getItem('gh_token');
                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/data/skills.json`,
                    { headers: { 'Authorization': `token ${token}` } }
                );
                
                if (response.ok) {
                    const data = await response.json();
                    const content = JSON.parse(decodeURIComponent(escape(atob(data.content))));
                    // Support both old format (array) and new format ({skills: []})
                    STATE.skills = Array.isArray(content) ? content : (content.skills || []);
                    STATE.skillsSha = data.sha; // Store SHA for updates
                    renderSkills();
                }
            } catch (e) {
                console.log('No skills.json found or error loading:', e);
                STATE.skills = [];
                renderSkills();
            }
        }
        
        function renderSkills() {
            // Render the Skills tab (full page view)
            renderSkillsTab();
        }
        
        function getSkillStatusBadge(skill) {
            const status = skill.configStatus || 'ready';
            const hint = skill.configHint || '';
            
            const badges = {
                'ready': { icon: '✅', class: 'ready' },
                'needs-config': { icon: '⚠️', class: 'needs-config' },
                'missing-deps': { icon: '❌', class: 'missing-deps' },
                'unknown': { icon: '❓', class: 'needs-config' }
            };
            
            const badge = badges[status] || badges['ready'];
            const tooltip = hint ? ` title="${escapeHtml(hint)}"` : '';
            
            return `<span class="skill-config-badge ${badge.class}"${tooltip}>${badge.icon}</span>`;
        }
        
        function renderSkillDepsSection(skill) {
            const cliDeps = skill.cliDeps || { required: [], found: [], missing: [] };
            const configDeps = skill.configDeps || { required: [], satisfied: [], missing: [] };
            
            // Don't show section if no dependencies detected
            if (cliDeps.required.length === 0 && configDeps.required.length === 0) {
                return '<div class="form-hint" style="margin-top: 0.5rem;">No dependencies detected. This skill should work out of the box.</div>';
            }
            
            let html = '<div class="skill-deps-section">';
            
            // CLI Dependencies
            if (cliDeps.required.length > 0) {
                html += `
                    <div class="skill-deps-title">🔧 CLI Dependencies</div>
                    <div class="skill-deps-list">
                `;
                for (const cmd of cliDeps.required) {
                    const isFound = cliDeps.found.includes(cmd);
                    html += `
                        <div class="skill-dep-item ${isFound ? 'found' : 'missing'}">
                            <span class="skill-dep-icon">${isFound ? '✅' : '❌'}</span>
                            <code>${cmd}</code>
                            ${isFound ? '<span style="color: var(--text-secondary); font-size: 0.75rem;">(installed)</span>' : '<span style="color: var(--accent-red); font-size: 0.75rem;">(not found)</span>'}
                        </div>
                    `;
                }
                html += '</div>';
            }
            
            // Config/Auth Dependencies
            if (configDeps.required.length > 0) {
                html += `
                    <div class="skill-deps-title" style="margin-top: ${cliDeps.required.length > 0 ? '1rem' : '0'};">🔑 Configuration</div>
                    <div class="skill-deps-list">
                `;
                for (const req of configDeps.required) {
                    const isSatisfied = configDeps.satisfied.some(r => 
                        (r.type === 'env' && req.type === 'env' && r.name === req.name) ||
                        (r.type === 'file' && req.type === 'file' && r.path === req.path) ||
                        (r.type === 'command' && req.type === 'command' && r.cmd === req.cmd)
                    );
                    
                    let label = '';
                    if (req.type === 'env') {
                        label = `$${req.name}`;
                    } else if (req.type === 'file') {
                        label = req.path || req.name;
                    } else if (req.type === 'command') {
                        label = req.name || req.cmd;
                    }
                    
                    html += `
                        <div class="skill-dep-item ${isSatisfied ? 'found' : 'missing'}">
                            <span class="skill-dep-icon">${isSatisfied ? '✅' : '❌'}</span>
                            <code>${escapeHtml(label)}</code>
                            ${isSatisfied ? '<span style="color: var(--text-secondary); font-size: 0.75rem;">(configured)</span>' : '<span style="color: var(--accent-red); font-size: 0.75rem;">(missing)</span>'}
                        </div>
                    `;
                }
                html += '</div>';
            }
            
            html += '</div>';
            return html;
        }
        
        function openSkillDetail(skillId) {
            const skill = (STATE.skills || []).find(s => s.id === skillId);
            if (!skill) {
                showToast('error', 'Skill not found');
                return;
            }
            
            const isEditable = skill.editable === true;
            const skillMdContent = skill.skillMdContent || '';
            const statusBadge = getSkillStatusBadge(skill);
            const depsSection = renderSkillDepsSection(skill);
            
            const dialog = document.createElement('div');
            dialog.className = 'modal-overlay visible';
            dialog.id = 'skill-editor-dialog';
            dialog.innerHTML = `
                <div class="modal" style="max-width: 800px; max-height: 90vh;">
                    <div class="modal-header">
                        <h2 class="modal-title">${skill.emoji || '🔧'} ${skill.name} ${statusBadge}</h2>
                        <button class="modal-close" onclick="closeSkillDetail()">&times;</button>
                    </div>
                    <div class="modal-body" style="max-height: calc(90vh - 140px); overflow-y: auto;">
                        <!-- Tabs -->
                        <div class="skill-tabs" style="display: flex; gap: 0.5rem; margin-bottom: 1rem; border-bottom: 1px solid var(--border-color);">
                            <button class="skill-tab active" onclick="switchSkillTab('overview', this)">📋 Overview</button>
                            <button class="skill-tab" onclick="switchSkillTab('deps', this)">🔧 Dependencies</button>
                            <button class="skill-tab" onclick="switchSkillTab('editor', this)">📝 SKILL.md ${!isEditable ? '(read-only)' : ''}</button>
                        </div>
                        
                        <!-- Overview Tab -->
                        <div id="skill-tab-overview" class="skill-tab-content">
                            <div class="form-group">
                                <label class="form-label">Description</label>
                                <div class="skill-detail-text">${skill.description || 'No description available'}</div>
                            </div>
                            
                            <div class="form-group">
                                <label class="form-label">Details</label>
                                <div class="skill-detail-meta">
                                    <div><strong>Location:</strong> <code style="font-size: 0.8rem; word-break: break-all;">${skill.location || 'Unknown'}</code></div>
                                    <div><strong>Source:</strong> <span class="skill-source-badge ${skill.source}">${skill.source === 'builtin' ? '📦 Built-in (read-only)' : skill.source === 'workspace' ? '📁 Workspace (editable)' : skill.source || 'Unknown'}</span></div>
                                    ${skill.homepage ? `<div><strong>Homepage:</strong> <a href="${skill.homepage}" target="_blank" rel="noopener">${skill.homepage}</a></div>` : ''}
                                </div>
                            </div>
                            
                            <div class="form-group">
                                <label style="display: flex; align-items: center; gap: 0.5rem; cursor: pointer;">
                                    <input type="checkbox" id="skill-enabled-toggle" ${skill.enabled !== false ? 'checked' : ''}>
                                    <span>Enabled</span>
                                </label>
                                <div class="form-hint">Disabled skills won't appear in the agent's available_skills list.</div>
                            </div>
                        </div>
                        
                        <!-- Dependencies Tab -->
                        <div id="skill-tab-deps" class="skill-tab-content" style="display: none;">
                            <div class="form-group">
                                <label class="form-label">Skill Dependencies & Configuration</label>
                                ${depsSection}
                            </div>
                        </div>
                        
                        <!-- SKILL.md Editor Tab -->
                        <div id="skill-tab-editor" class="skill-tab-content" style="display: none;">
                            ${isEditable ? `
                                <div class="form-group">
                                    <label class="form-label">Edit SKILL.md</label>
                                    <textarea id="skill-md-editor" class="form-input skill-md-textarea" rows="20" 
                                              style="font-family: monospace; font-size: 0.85rem; line-height: 1.4;"
                                              placeholder="SKILL.md content...">${escapeHtml(skillMdContent)}</textarea>
                                    <div class="form-hint">Changes will be saved to: ${skill.location}/SKILL.md</div>
                                </div>
                            ` : `
                                <div class="form-group">
                                    <label class="form-label">SKILL.md (read-only)</label>
                                    <div class="skill-md-readonly" style="background: var(--bg-secondary); padding: 1rem; border-radius: 8px; max-height: 400px; overflow-y: auto;">
                                        <pre style="margin: 0; white-space: pre-wrap; font-size: 0.85rem; line-height: 1.4;">${escapeHtml(skillMdContent) || 'Content not available for built-in skills. View the file directly at:\n' + skill.location + '/SKILL.md'}</pre>
                                    </div>
                                    <div class="form-hint" style="margin-top: 0.5rem;">
                                        💡 Built-in skills cannot be edited. To customize, copy to ~/clawd/skills/${skill.id}/ and edit there.
                                    </div>
                                </div>
                            `}
                        </div>
                    </div>
                    <div class="modal-footer">
                        <button class="btn btn-secondary" onclick="closeSkillDetail()">Cancel</button>
                        <button class="btn btn-primary" onclick="saveSkillChanges('${skill.id}')">${isEditable ? 'Save All Changes' : 'Save Settings'}</button>
                    </div>
                </div>
            `;
            document.body.appendChild(dialog);
        }
        
        function switchSkillTab(tabName, button) {
            // Hide all tabs
            document.querySelectorAll('.skill-tab-content').forEach(el => el.style.display = 'none');
            document.querySelectorAll('.skill-tab').forEach(el => el.classList.remove('active'));
            
            // Show selected tab
            document.getElementById('skill-tab-' + tabName).style.display = 'block';
            button.classList.add('active');
        }
        
        function escapeHtml(text) {
            if (!text) return '';
            const div = document.createElement('div');
            div.textContent = text;
            return div.innerHTML;
        }
        
        function closeSkillDetail() {
            const dialog = document.getElementById('skill-editor-dialog');
            if (dialog) dialog.remove();
        }
        
        async function saveSkillChanges(skillId) {
            const skill = (STATE.skills || []).find(s => s.id === skillId);
            if (!skill) return;
            
            const enabled = document.getElementById('skill-enabled-toggle').checked;
            const editorEl = document.getElementById('skill-md-editor');
            const newSkillMdContent = editorEl ? editorEl.value : null;
            
            // Track what changed
            const changes = [];
            
            // Update enabled status
            if (skill.enabled !== enabled) {
                skill.enabled = enabled;
                skill.pendingSync = true;
                changes.push(enabled ? 'enabled' : 'disabled');
            }
            
            // Update SKILL.md content (for editable skills)
            if (skill.editable && newSkillMdContent !== null && newSkillMdContent !== skill.skillMdContent) {
                skill.pendingSkillMdContent = newSkillMdContent;
                skill.skillMdContent = newSkillMdContent; // Update local state
                changes.push('SKILL.md updated');
            }
            
            if (changes.length === 0) {
                closeSkillDetail();
                showToast('info', 'No changes to save');
                return;
            }
            
            // Save to GitHub
            try {
                await saveSkillsToGitHub(`Update skill ${skill.name}: ${changes.join(', ')}`);
                closeSkillDetail();
                renderSkills();
                showToast('success', `${skill.name}: ${changes.join(', ')} (syncs on next cron run)`);
            } catch (error) {
                showToast('error', 'Failed to save: ' + error.message);
            }
        }
        
        async function saveSkillsToGitHub(commitMessage) {
            if (!STATE.token) {
                showToast('error', 'Not logged in - cannot save');
                return;
            }
            
            const content = btoa(unescape(encodeURIComponent(JSON.stringify({ 
                skills: STATE.skills,
                updatedAt: new Date().toISOString()
            }, null, 2))));
            
            // Get current SHA
            const getResponse = await fetch(
                `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/data/skills.json`,
                { headers: { 'Authorization': `token ${STATE.token}` } }
            );
            
            let sha = null;
            if (getResponse.ok) {
                const data = await getResponse.json();
                sha = data.sha;
            }
            
            const body = {
                message: commitMessage || 'Update skills via Mission Control',
                content,
                branch: 'main'
            };
            if (sha) body.sha = sha;
            
            const response = await fetch(
                `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/data/skills.json`,
                {
                    method: 'PUT',
                    headers: {
                        'Authorization': `token ${STATE.token}`,
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify(body)
                }
            );
            
            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.message || 'Failed to save');
            }
        }
        
        function createSkillTicket(skillId) {
            const skill = (STATE.skills || []).find(s => s.id === skillId);
            if (!skill) return;
            
            closeSkillDetail();
            
            // Open new task modal with prefilled skill context
            openNewTask('backlog');
            
            // Wait for modal to render, then prefill
            setTimeout(() => {
                const titleInput = document.querySelector('#new-task-modal input[type="text"]');
                const descTextarea = document.querySelector('#new-task-modal textarea');
                
                if (titleInput) {
                    titleInput.value = `[${skill.name}] `;
                    titleInput.focus();
                    titleInput.setSelectionRange(titleInput.value.length, titleInput.value.length);
                }
                
                if (descTextarea) {
                    descTextarea.value = `**Skill:** ${skill.emoji} ${skill.name}\n**Pfad:** ${skill.location}/SKILL.md\n\n---\n\n`;
                }
            }, 100);
        }

        // =====================================================
        // SKILLS TAB - Full Page Layout Functions
        // =====================================================
        
        // State for Skills Tab
        STATE.skillsFilter = 'all';
        STATE.skillsFilters = [];  // Multi-select filters
        STATE.skillsSearchQuery = '';
        
        function renderSkillsTab() {
            const container = document.getElementById('skills-grid-container');
            if (!container) return;
            
            const skills = STATE.skills || [];
            const filters = STATE.skillsFilters || [];
            const searchQuery = (STATE.skillsSearchQuery || '').toLowerCase();
            
            // Filter skills
            let filteredSkills = skills.filter(skill => {
                // Search filter
                if (searchQuery) {
                    const matchesSearch = 
                        (skill.name || '').toLowerCase().includes(searchQuery) ||
                        (skill.description || '').toLowerCase().includes(searchQuery) ||
                        (skill.id || '').toLowerCase().includes(searchQuery);
                    if (!matchesSearch) return false;
                }
                
                // Multi-filter: if no filters selected, show all
                if (filters.length === 0) return true;
                
                // Group filters by category for AND logic between categories
                const enabledFilters = filters.filter(f => f === 'enabled' || f === 'disabled');
                const statusFilters = filters.filter(f => f === 'ready' || f === 'needs-setup');
                const sourceFilters = filters.filter(f => f === 'builtin' || f === 'workspace');
                
                // Check each category - within category: OR, between categories: AND
                const matchesEnabled = enabledFilters.length === 0 || enabledFilters.some(f => {
                    if (f === 'enabled') return skill.enabled !== false;
                    if (f === 'disabled') return skill.enabled === false;
                    return false;
                });
                
                const matchesStatus = statusFilters.length === 0 || statusFilters.some(f => {
                    if (f === 'ready') return (skill.configStatus || 'ready') === 'ready';
                    if (f === 'needs-setup') return skill.configStatus === 'needs-config' || skill.configStatus === 'missing-deps';
                    return false;
                });
                
                const matchesSource = sourceFilters.length === 0 || sourceFilters.some(f => {
                    if (f === 'builtin') return skill.source === 'builtin';
                    if (f === 'workspace') return skill.source === 'workspace';
                    return false;
                });
                
                // AND between categories (smallest common denominator)
                return matchesEnabled && matchesStatus && matchesSource;
            });
            
            // Sort alphabetically
            filteredSkills.sort((a, b) => (a.name || '').localeCompare(b.name || ''));
            
            // Update stats
            updateSkillsStats(skills);
            
            // Render empty state
            if (filteredSkills.length === 0) {
                container.innerHTML = `
                    <div class="skills-empty">
                        <div class="skills-empty-icon">🔍</div>
                        <div class="skills-empty-title">No skills found</div>
                        <div class="skills-empty-text">
                            ${searchQuery ? 'Try a different search term or clear filters.' : 'No skills match the selected filter.'}
                        </div>
                    </div>
                `;
                return;
            }
            
            // Group skills by category (auto-categories)
            const builtinSkills = filteredSkills.filter(s => s.source === 'builtin');
            const workspaceSkills = filteredSkills.filter(s => s.source === 'workspace');
            
            let html = '';
            
            // Workspace Skills first (if any)
            // Show if: no filters OR workspace filter active OR not specifically filtering only for builtin
            const showWorkspace = workspaceSkills.length > 0 && (filters.length === 0 || !filters.includes('builtin') || filters.includes('workspace'));
            if (showWorkspace) {
                html += `
                    <div class="skills-category">
                        <div class="skills-category-header">
                            <span class="skills-category-title">🏠 Workspace Skills</span>
                            <span class="skills-category-count">${workspaceSkills.length}</span>
                        </div>
                        <div class="skills-grid">
                            ${workspaceSkills.map(skill => renderSkillCard(skill)).join('')}
                        </div>
                    </div>
                `;
            }
            
            // Built-in Skills
            const showBuiltin = builtinSkills.length > 0 && (filters.length === 0 || !filters.includes('workspace') || filters.includes('builtin'));
            if (showBuiltin) {
                html += `
                    <div class="skills-category">
                        <div class="skills-category-header">
                            <span class="skills-category-title">📦 Built-in Skills</span>
                            <span class="skills-category-count">${builtinSkills.length}</span>
                        </div>
                        <div class="skills-grid">
                            ${builtinSkills.map(skill => renderSkillCard(skill)).join('')}
                        </div>
                    </div>
                `;
            }
            
            container.innerHTML = html;
        }
        
        function renderSkillCard(skill) {
            const statusBadge = getSkillStatusBadge(skill);
            const isDisabled = skill.enabled === false;
            const isMissingDeps = skill.configStatus === 'missing-deps';
            const sourceBadge = skill.source === 'builtin' 
                ? '<span class="skill-source-badge builtin">Built-in</span>'
                : '<span class="skill-source-badge workspace">Workspace</span>';
            
            // Toggle for installed skills, "Install" button for missing deps
            const actionElement = isMissingDeps
                ? `<button class="skill-install-btn" onclick="event.stopPropagation(); installSkill('${skill.id}')">
                       Install
                   </button>`
                : `<label class="skill-toggle" onclick="event.stopPropagation()">
                       <input type="checkbox" 
                              ${!isDisabled ? 'checked' : ''} 
                              onchange="toggleSkillEnabled('${skill.id}', this.checked)">
                       <span class="skill-toggle-slider"></span>
                   </label>`;
            
            return `
                <div class="skill-card-full${isDisabled ? ' disabled' : ''}${isMissingDeps ? ' not-installed' : ''}" 
                     onclick="openSkillPanel('${skill.id}')"
                     data-skill-id="${skill.id}">
                    <div class="skill-card-top">
                        <div class="skill-card-info">
                            <span class="skill-card-emoji">${skill.emoji || '🔧'}</span>
                            <span class="skill-card-title">${escapeHtml(skill.name)}</span>
                        </div>
                        ${actionElement}
                    </div>
                    <div class="skill-card-desc">${escapeHtml(skill.description || 'No description')}</div>
                    <div class="skill-card-footer">
                        <div class="skill-card-badges">
                            ${sourceBadge}
                            ${statusBadge}
                        </div>
                    </div>
                </div>
            `;
        }
        
        function updateSkillsStats(skills) {
            const total = skills.length;
            const ready = skills.filter(s => (s.configStatus || 'ready') === 'ready').length;
            const needsSetup = skills.filter(s => s.configStatus === 'needs-config' || s.configStatus === 'missing-deps').length;
            
            const totalEl = document.getElementById('skills-total');
            const readyEl = document.getElementById('skills-ready');
            const needsSetupEl = document.getElementById('skills-needs-setup');
            
            if (totalEl) totalEl.textContent = total;
            if (readyEl) readyEl.textContent = ready;
            if (needsSetupEl) needsSetupEl.textContent = needsSetup;
        }
        
        function handleSkillSearch(query) {
            STATE.skillsSearchQuery = query;
            // Show/hide clear button
            const clearBtn = document.getElementById('skills-search-clear');
            if (clearBtn) {
                clearBtn.style.display = query ? 'block' : 'none';
            }
            renderSkillsTab();
        }
        
        function clearSkillSearch() {
            const input = document.getElementById('skills-search-input');
            if (input) {
                input.value = '';
                input.focus();
            }
            handleSkillSearch('');
        }
        
        function toggleSkillFilter(filter) {
            // Initialize filters array if needed
            if (!STATE.skillsFilters) {
                STATE.skillsFilters = [];
            }
            
            // Toggle the filter
            const index = STATE.skillsFilters.indexOf(filter);
            if (index > -1) {
                STATE.skillsFilters.splice(index, 1);
            } else {
                STATE.skillsFilters.push(filter);
            }
            
            // Update active states
            updateFilterChipStates();
            renderSkillsTab();
        }
        
        function resetSkillFilters() {
            STATE.skillsFilters = [];
            updateFilterChipStates();
            renderSkillsTab();
        }
        
        function updateFilterChipStates() {
            const filters = STATE.skillsFilters || [];
            const allActive = filters.length === 0;
            
            document.querySelectorAll('.skills-filter-chip').forEach(chip => {
                const filter = chip.dataset.filter;
                if (filter === 'all') {
                    chip.classList.toggle('active', allActive);
                } else {
                    chip.classList.toggle('active', filters.includes(filter));
                }
            });
        }
        
        // Keep old function for compatibility
        function setSkillFilter(filter) {
            if (filter === 'all') {
                resetSkillFilters();
            } else {
                STATE.skillsFilters = [filter];
                updateFilterChipStates();
                renderSkillsTab();
            }
        }
        
        async function toggleSkillEnabled(skillId, enabled) {
            const skill = (STATE.skills || []).find(s => s.id === skillId);
            if (!skill) return;
            
            // Update local state
            skill.enabled = enabled;
            skill.pendingSync = true;
            
            // Re-render card to update visual state
            const card = document.querySelector(`[data-skill-id="${skillId}"]`);
            if (card) {
                card.classList.toggle('disabled', !enabled);
            }
            
            // Show toast
            showToast('success', `${skill.name} ${enabled ? 'enabled' : 'disabled'}`);
            
            // Update stats
            updateSkillsStats(STATE.skills);
            
            // Save to GitHub
            try {
                await saveSkillsToGitHub(`${enabled ? 'Enable' : 'Disable'} skill: ${skill.name}`);
            } catch (e) {
                console.error('Failed to save skill state:', e);
                showToast('error', 'Failed to save - changes may not persist');
            }
        }
        
        function installSkill(skillId) {
            const skill = (STATE.skills || []).find(s => s.id === skillId);
            if (!skill) return;
            
            // Open ClawdHub page for this skill
            const clawdhubUrl = `https://clawdhub.com/skills/${skill.id}`;
            window.open(clawdhubUrl, '_blank');
            
            showToast('info', `Opening ClawdHub to install ${skill.name}...`);
        }
        
        function openSkillPanel(skillId) {
            const skill = (STATE.skills || []).find(s => s.id === skillId);
            if (!skill) {
                showToast('error', 'Skill not found');
                return;
            }
            
            STATE.currentPanelSkillId = skillId;
            
            // Update panel header
            document.getElementById('skill-panel-emoji').textContent = skill.emoji || '🔧';
            document.getElementById('skill-panel-name').textContent = skill.name;
            
            // Build panel content
            const isEditable = skill.editable === true;
            const statusBadge = getSkillStatusBadge(skill);
            const depsSection = renderSkillDepsSection(skill);
            
            const content = `
                <div class="skill-panel-section">
                    <div class="skill-panel-section-title">Description</div>
                    <div class="skill-detail-text">${escapeHtml(skill.description || 'No description available')}</div>
                </div>
                
                <div class="skill-panel-section">
                    <div class="skill-panel-section-title">Status</div>
                    <div style="display: flex; gap: 0.5rem; align-items: center; flex-wrap: wrap;">
                        ${statusBadge}
                        <span class="skill-source-badge ${skill.source}">${skill.source === 'builtin' ? '📦 Built-in' : '🏠 Workspace'}</span>
                        ${skill.enabled !== false 
                            ? '<span style="color: #10b981;">✓ Enabled</span>' 
                            : '<span style="color: var(--text-secondary);">○ Disabled</span>'}
                    </div>
                </div>
                
                <div class="skill-panel-section">
                    <div class="skill-panel-section-title">Location</div>
                    <code style="font-size: 0.8rem; word-break: break-all; color: var(--text-secondary);">${escapeHtml(skill.location || 'Unknown')}</code>
                </div>
                
                ${skill.homepage ? `
                <div class="skill-panel-section">
                    <div class="skill-panel-section-title">Homepage</div>
                    <a href="${skill.homepage}" target="_blank" rel="noopener" style="color: var(--accent-blue);">${skill.homepage}</a>
                </div>
                ` : ''}
                
                <div class="skill-panel-section">
                    <div class="skill-panel-section-title">Dependencies</div>
                    ${depsSection}
                </div>
                
                <div class="skill-panel-section">
                    <div class="skill-panel-section-title">Settings</div>
                    <label style="display: flex; align-items: center; gap: 0.75rem; cursor: pointer; padding: 0.5rem 0;">
                        <input type="checkbox" id="panel-skill-enabled" ${skill.enabled !== false ? 'checked' : ''} style="width: 18px; height: 18px;">
                        <span>Enabled</span>
                    </label>
                    <div style="font-size: 0.8rem; color: var(--text-secondary); margin-top: 0.25rem;">
                        Disabled skills won't appear in the agent's available skills list.
                    </div>
                </div>
                
                ${isEditable ? `
                <div class="skill-panel-section">
                    <div class="skill-panel-section-title">SKILL.md</div>
                    <textarea id="panel-skill-md-editor" class="skill-md-textarea" rows="12" 
                              style="font-family: monospace; font-size: 0.8rem;"
                              placeholder="SKILL.md content...">${escapeHtml(skill.skillMdContent || '')}</textarea>
                </div>
                ` : `
                <div class="skill-panel-section">
                    <div class="skill-panel-section-title">SKILL.md (read-only)</div>
                    <div style="background: var(--bg-card); padding: 0.75rem; border-radius: 8px; max-height: 200px; overflow-y: auto;">
                        <pre style="margin: 0; white-space: pre-wrap; font-size: 0.8rem; color: var(--text-secondary);">${escapeHtml(skill.skillMdContent || 'Content not available for built-in skills.')}</pre>
                    </div>
                    <div style="font-size: 0.75rem; color: var(--text-secondary); margin-top: 0.5rem;">
                        💡 Built-in skills cannot be edited. Copy to workspace to customize.
                    </div>
                </div>
                `}
            `;
            
            document.getElementById('skill-panel-content').innerHTML = content;
            
            // Update save button text
            document.getElementById('skill-panel-save').textContent = isEditable ? 'Save All Changes' : 'Save Settings';
            
            // Show panel
            document.getElementById('skill-panel-overlay').classList.add('visible');
            document.getElementById('skill-panel').classList.add('visible');
            
            // Add ESC key listener
            document.addEventListener('keydown', handleSkillPanelEsc);
        }
        
        function closeSkillPanel() {
            document.getElementById('skill-panel-overlay').classList.remove('visible');
            document.getElementById('skill-panel').classList.remove('visible');
            document.removeEventListener('keydown', handleSkillPanelEsc);
            STATE.currentPanelSkillId = null;
        }
        
        function handleSkillPanelEsc(e) {
            if (e.key === 'Escape') {
                closeSkillPanel();
            }
        }
        
        async function saveSkillFromPanel() {
            const skillId = STATE.currentPanelSkillId;
            if (!skillId) return;
            
            const skill = (STATE.skills || []).find(s => s.id === skillId);
            if (!skill) return;
            
            const enabledCheckbox = document.getElementById('panel-skill-enabled');
            const mdEditor = document.getElementById('panel-skill-md-editor');
            
            const enabled = enabledCheckbox ? enabledCheckbox.checked : skill.enabled;
            const newMdContent = mdEditor ? mdEditor.value : null;
            
            const changes = [];
            
            // Update enabled status
            if (skill.enabled !== enabled) {
                skill.enabled = enabled;
                skill.pendingSync = true;
                changes.push(enabled ? 'enabled' : 'disabled');
            }
            
            // Update SKILL.md content (for editable skills)
            if (newMdContent !== null && skill.editable && newMdContent !== skill.skillMdContent) {
                skill.skillMdContent = newMdContent;
                skill.pendingSync = true;
                changes.push('updated SKILL.md');
            }
            
            if (changes.length === 0) {
                showToast('info', 'No changes to save');
                closeSkillPanel();
                return;
            }
            
            try {
                await saveSkillsToGitHub(`Update skill ${skill.name}: ${changes.join(', ')}`);
                showToast('success', `Saved: ${changes.join(', ')}`);
                renderSkillsTab();
                closeSkillPanel();
            } catch (e) {
                console.error('Failed to save skill:', e);
                showToast('error', 'Failed to save changes');
            }
        }
        
        async function refreshSkills() {
            showToast('info', 'Refreshing skills...');
            await loadSkillsFromGitHub();
            renderSkillsTab();
            showToast('success', 'Skills refreshed');
        }
        
        function openClawdHub() {
            window.open('https://clawdhub.com', '_blank');
        }

        // =====================================================
        // BRAIN TAB - Memory Management Functions
        // =====================================================
        
        // State for Brain Tab
        STATE.brainMemoryFiles = [];      // List of memory files from GitHub
        STATE.brainOpenFiles = [];         // Currently open files (tabs)
        STATE.brainActiveFile = null;      // Currently active file path
        STATE.brainFileContents = {};      // Cached file contents by path
        STATE.brainModifiedFiles = {};     // Track modified files
        STATE.brainTags = new Set();       // All extracted tags
        STATE.brainActiveTag = null;       // Currently filtered tag
        STATE.brainSearchQuery = '';       // Search query
        STATE.brainSearchResults = {};     // Search results per file
        STATE.brainChangelog = [];         // Git history
        STATE.brainPreviewMode = false;    // Preview toggle
        STATE.brainChangelogCollapsed = false;
        STATE.brainContentsLoaded = false; // Track if all contents are loaded
        
        async function renderBrainTab() {
            // Load memory files if not loaded
            if (STATE.brainMemoryFiles.length === 0) {
                await loadMemoryFiles();
            }
            renderMemoryFileTree();
            renderBrainTagCloud();
            renderBrainChangelog();
            
            // Pre-load all file contents for search (in background)
            if (!STATE.brainContentsLoaded && STATE.brainMemoryFiles.length > 0) {
                STATE.brainContentsLoaded = true;
                loadAllMemoryContents().then(() => {
                    console.log('All memory contents loaded for search');
                });
            }
        }
        
        async function loadMemoryFiles() {
            if (!STATE.token) {
                showBrainEmpty('Connect to GitHub to view your memory files.');
                return;
            }
            
            try {
                // Load MEMORY.md
                const memoryFiles = [];
                
                // Get MEMORY.md
                try {
                    const memoryMd = await fetchGitHubFile('MEMORY.md');
                    if (memoryMd) {
                        memoryFiles.push({
                            path: 'MEMORY.md',
                            name: 'MEMORY.md',
                            type: 'long-term',
                            sha: memoryMd.sha
                        });
                    }
                } catch (e) {
                    console.log('MEMORY.md not found');
                }
                
                // Get memory/ folder contents
                try {
                    const memoryFolder = await fetchGitHubDirectory('memory');
                    if (memoryFolder && Array.isArray(memoryFolder)) {
                        for (const file of memoryFolder) {
                            if (file.name.endsWith('.md')) {
                                memoryFiles.push({
                                    path: file.path,
                                    name: file.name,
                                    type: 'daily',
                                    sha: file.sha
                                });
                            }
                        }
                    }
                } catch (e) {
                    console.log('memory/ folder not found');
                }
                
                // Sort: MEMORY.md first, then daily files by date descending
                memoryFiles.sort((a, b) => {
                    if (a.type === 'long-term') return -1;
                    if (b.type === 'long-term') return 1;
                    return b.name.localeCompare(a.name);
                });
                
                STATE.brainMemoryFiles = memoryFiles;
                
            } catch (error) {
                console.error('Error loading memory files:', error);
                showToast('error', 'Failed to load memory files');
            }
        }
        
        async function fetchGitHubFile(path) {
            const response = await fetch(
                `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/${path}?ref=${CONFIG.branch}`,
                { headers: { 'Authorization': `token ${STATE.token}` } }
            );
            if (!response.ok) return null;
            return await response.json();
        }
        
        async function fetchGitHubDirectory(path) {
            const response = await fetch(
                `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/${path}?ref=${CONFIG.branch}`,
                { headers: { 'Authorization': `token ${STATE.token}` } }
            );
            if (!response.ok) return null;
            return await response.json();
        }
        
        function renderMemoryFileTree() {
            const container = document.getElementById('brain-file-tree');
            if (!container) return;
            
            let files = STATE.brainMemoryFiles;
            const searchQuery = (STATE.brainSearchQuery || '').toLowerCase();
            const activeTag = STATE.brainActiveTag;
            
            if (files.length === 0) {
                container.innerHTML = `
                    <div class="brain-empty">
                        <div class="brain-empty-icon">📂</div>
                        <div class="brain-empty-title">No memory files</div>
                        <div class="brain-empty-text">Create your first memory entry with the Knowledge Builder.</div>
                    </div>
                `;
                return;
            }
            
            // Filter by tag
            if (activeTag) {
                files = files.filter(f => {
                    const content = STATE.brainFileContents[f.path] || '';
                    return content.toLowerCase().includes(activeTag.toLowerCase());
                });
            }
            
            // Filter by search query
            if (searchQuery.length >= 2) {
                files = files.filter(f => {
                    // Check filename
                    if (f.name.toLowerCase().includes(searchQuery)) return true;
                    // Check content
                    const content = STATE.brainFileContents[f.path] || '';
                    return content.toLowerCase().includes(searchQuery);
                });
            }
            
            // Group files
            const longTermFiles = files.filter(f => f.type === 'long-term');
            const dailyFiles = files.filter(f => f.type === 'daily');
            
            let html = '';
            
            // Show filter status
            const totalFiles = STATE.brainMemoryFiles.length;
            const filteredCount = files.length;
            if (activeTag || searchQuery.length >= 2) {
                html += `
                    <div class="brain-filter-status">
                        Showing ${filteredCount} of ${totalFiles} files
                        ${activeTag ? `<span class="brain-filter-tag">#${activeTag}</span>` : ''}
                        ${searchQuery.length >= 2 ? `<span class="brain-filter-query">"${escapeHtml(searchQuery)}"</span>` : ''}
                        <button class="brain-filter-clear" onclick="clearBrainFilters()">Clear</button>
                    </div>
                `;
            }
            
            // Long-term memory section
            if (longTermFiles.length > 0) {
                html += `
                    <div class="brain-file-group">
                        <div class="brain-file-group-header" onclick="toggleBrainFileGroup(this)">
                            <span>🧠 Long-term Memory</span>
                            <span class="brain-file-group-count">${longTermFiles.length}</span>
                        </div>
                        <div class="brain-file-group-items">
                            ${longTermFiles.map(f => renderBrainFileItem(f, searchQuery)).join('')}
                        </div>
                    </div>
                `;
            }
            
            // Daily notes section
            if (dailyFiles.length > 0) {
                html += `
                    <div class="brain-file-group">
                        <div class="brain-file-group-header" onclick="toggleBrainFileGroup(this)">
                            <span>📅 Daily Notes</span>
                            <span class="brain-file-group-count">${dailyFiles.length}</span>
                        </div>
                        <div class="brain-file-group-items">
                            ${dailyFiles.map(f => renderBrainFileItem(f, searchQuery)).join('')}
                        </div>
                    </div>
                `;
            }
            
            // No results message
            if (files.length === 0) {
                html += `
                    <div class="brain-empty">
                        <div class="brain-empty-icon">🔍</div>
                        <div class="brain-empty-title">No matches found</div>
                        <div class="brain-empty-text">Try a different search term or clear filters.</div>
                    </div>
                `;
            }
            
            container.innerHTML = html;
        }
        
        function clearBrainFilters() {
            STATE.brainSearchQuery = '';
            STATE.brainActiveTag = null;
            STATE.brainSearchResults = {};
            document.getElementById('brain-search-input').value = '';
            renderMemoryFileTree();
            renderBrainTagCloud();
        }
        
        function renderBrainFileItem(file, searchQuery = '') {
            const isActive = STATE.brainActiveFile === file.path;
            const isModified = STATE.brainModifiedFiles[file.path];
            const icon = file.type === 'long-term' ? '🧠' : '📄';
            const hasSearchMatch = STATE.brainSearchResults[file.path] && STATE.brainSearchResults[file.path].length > 0;
            
            // Format date from filename if daily
            let displayName = file.name;
            if (file.type === 'daily') {
                const match = file.name.match(/(\d{4}-\d{2}-\d{2})/);
                if (match) {
                    const date = new Date(match[1]);
                    const today = new Date();
                    const yesterday = new Date(today);
                    yesterday.setDate(yesterday.getDate() - 1);
                    
                    if (match[1] === today.toISOString().split('T')[0]) {
                        displayName = 'Today';
                    } else if (match[1] === yesterday.toISOString().split('T')[0]) {
                        displayName = 'Yesterday';
                    } else {
                        displayName = date.toLocaleDateString('de-DE', { 
                            day: 'numeric', month: 'short', year: 'numeric' 
                        });
                    }
                }
            }
            
            // Build search match preview
            let matchPreview = '';
            if (hasSearchMatch) {
                const matches = STATE.brainSearchResults[file.path].slice(0, 2);
                matchPreview = `
                    <div class="brain-file-matches">
                        ${matches.map(m => `
                            <div class="brain-file-match">
                                <span class="brain-file-match-line">L${m.line}:</span>
                                <span class="brain-file-match-text">${escapeHtml(m.text.substring(0, 50))}...</span>
                            </div>
                        `).join('')}
                    </div>
                `;
            }
            
            return `
                <div class="brain-file-item${isActive ? ' active' : ''}${isModified ? ' modified' : ''}${hasSearchMatch ? ' has-match' : ''}" 
                     onclick="openMemoryFile('${file.path}')">
                    <div class="brain-file-item-header">
                        <span class="brain-file-icon">${icon}</span>
                        <span class="brain-file-name">${escapeHtml(displayName)}</span>
                        ${hasSearchMatch ? `<span class="brain-file-match-count">${STATE.brainSearchResults[file.path].length}</span>` : ''}
                    </div>
                    ${matchPreview}
                </div>
            `;
        }
        
        function toggleBrainFileGroup(header) {
            const items = header.nextElementSibling;
            items.style.display = items.style.display === 'none' ? 'block' : 'none';
            header.classList.toggle('collapsed');
        }
        
        async function openMemoryFile(path) {
            STATE.brainActiveFile = path;
            
            // Add to open files if not already open
            if (!STATE.brainOpenFiles.includes(path)) {
                STATE.brainOpenFiles.push(path);
            }
            
            // Load content if not cached
            if (!STATE.brainFileContents[path]) {
                try {
                    const fileData = await fetchGitHubFile(path);
                    if (fileData && fileData.content) {
                        STATE.brainFileContents[path] = atob(fileData.content);
                        extractTagsFromContent(STATE.brainFileContents[path]);
                    }
                } catch (error) {
                    console.error('Error loading file:', error);
                    showToast('error', 'Failed to load file');
                    return;
                }
            }
            
            renderBrainEditor();
            renderBrainEditorTabs();
            renderMemoryFileTree();
        }
        
        function extractTagsFromContent(content) {
            const tags = content.match(/#[a-zA-Z0-9_-]+/g) || [];
            tags.forEach(tag => STATE.brainTags.add(tag));
            renderBrainTagCloud();
        }
        
        function renderBrainTagCloud() {
            const container = document.getElementById('brain-tag-cloud');
            if (!container) return;
            
            const tags = Array.from(STATE.brainTags).sort();
            
            if (tags.length === 0) {
                container.innerHTML = '<span style="color: var(--text-secondary); font-size: 0.75rem;">No tags yet</span>';
                return;
            }
            
            container.innerHTML = tags.map(tag => `
                <span class="brain-tag${STATE.brainActiveTag === tag ? ' active' : ''}" 
                      onclick="toggleBrainTagFilter('${escapeHtml(tag)}')">
                    ${escapeHtml(tag)}
                </span>
            `).join('');
        }
        
        function toggleBrainTagFilter(tag) {
            STATE.brainActiveTag = STATE.brainActiveTag === tag ? null : tag;
            renderBrainTagCloud();
            renderMemoryFileTree();
        }
        
        function renderBrainEditorTabs() {
            const container = document.getElementById('brain-editor-tabs');
            if (!container) return;
            
            if (STATE.brainOpenFiles.length === 0) {
                container.innerHTML = '<span style="color: var(--text-secondary); font-size: 0.875rem; padding: 0.5rem;">Select a file to edit</span>';
                return;
            }
            
            container.innerHTML = STATE.brainOpenFiles.map(path => {
                const file = STATE.brainMemoryFiles.find(f => f.path === path);
                const name = file ? file.name : path;
                const isActive = STATE.brainActiveFile === path;
                const isModified = STATE.brainModifiedFiles[path];
                
                return `
                    <div class="brain-editor-tab${isActive ? ' active' : ''}" onclick="openMemoryFile('${path}')">
                        <span>${escapeHtml(name)}${isModified ? ' •' : ''}</span>
                        <span class="brain-editor-tab-close" onclick="event.stopPropagation(); closeBrainTab('${path}')">×</span>
                    </div>
                `;
            }).join('');
        }
        
        function closeBrainTab(path) {
            const index = STATE.brainOpenFiles.indexOf(path);
            if (index > -1) {
                STATE.brainOpenFiles.splice(index, 1);
                delete STATE.brainFileContents[path];
                delete STATE.brainModifiedFiles[path];
                
                // Switch to another tab or clear editor
                if (STATE.brainActiveFile === path) {
                    if (STATE.brainOpenFiles.length > 0) {
                        openMemoryFile(STATE.brainOpenFiles[Math.max(0, index - 1)]);
                    } else {
                        STATE.brainActiveFile = null;
                        renderBrainEditor();
                    }
                }
                renderBrainEditorTabs();
            }
        }
        
        function renderBrainEditor() {
            const contentContainer = document.getElementById('brain-editor-content');
            const toolbar = document.getElementById('brain-editor-toolbar');
            const footer = document.getElementById('brain-editor-footer');
            const previewToggle = document.getElementById('brain-preview-toggle');
            
            if (!STATE.brainActiveFile) {
                contentContainer.innerHTML = `
                    <div class="brain-empty">
                        <div class="brain-empty-icon">🧠</div>
                        <div class="brain-empty-title">Your Memory, Organized</div>
                        <div class="brain-empty-text">
                            Select a file from the explorer to view and edit, or use the Knowledge Builder to add new information.
                        </div>
                    </div>
                `;
                toolbar.style.display = 'none';
                footer.style.display = 'none';
                previewToggle.disabled = true;
                return;
            }
            
            const content = STATE.brainFileContents[STATE.brainActiveFile] || '';
            
            toolbar.style.display = 'flex';
            footer.style.display = 'flex';
            previewToggle.disabled = false;
            
            if (STATE.brainPreviewMode) {
                contentContainer.innerHTML = `
                    <div class="brain-preview">
                        ${renderMarkdown(content)}
                    </div>
                `;
            } else {
                contentContainer.innerHTML = `
                    <textarea class="brain-textarea" 
                              id="brain-editor-textarea"
                              spellcheck="false"
                              oninput="handleBrainEdit()"
                              onkeyup="updateBrainCursorPos()"
                              onclick="updateBrainCursorPos()">${escapeHtml(content)}</textarea>
                `;
            }
            
            updateBrainStats(content);
        }
        
        function handleBrainEdit() {
            const textarea = document.getElementById('brain-editor-textarea');
            if (!textarea || !STATE.brainActiveFile) return;
            
            const newContent = textarea.value;
            STATE.brainFileContents[STATE.brainActiveFile] = newContent;
            STATE.brainModifiedFiles[STATE.brainActiveFile] = true;
            
            // Update UI
            renderBrainEditorTabs();
            renderMemoryFileTree();
            updateBrainStats(newContent);
            
            // Extract new tags
            extractTagsFromContent(newContent);
            
            // Update save status
            document.getElementById('brain-save-status').textContent = 'Unsaved changes';
            document.getElementById('brain-save-status').style.color = 'var(--accent-yellow)';
            
            // Debounced auto-save
            clearTimeout(STATE.brainSaveTimeout);
            STATE.brainSaveTimeout = setTimeout(() => saveBrainFile(), 2000);
        }
        
        function updateBrainCursorPos() {
            const textarea = document.getElementById('brain-editor-textarea');
            if (!textarea) return;
            
            const text = textarea.value.substring(0, textarea.selectionStart);
            const lines = text.split('\n');
            const line = lines.length;
            const col = lines[lines.length - 1].length + 1;
            
            document.getElementById('brain-cursor-pos').textContent = `Ln ${line}, Col ${col}`;
        }
        
        function updateBrainStats(content) {
            const words = content.trim().split(/\s+/).filter(w => w.length > 0).length;
            const tags = (content.match(/#[a-zA-Z0-9_-]+/g) || []).length;
            
            const wordCount = document.getElementById('brain-word-count');
            const tagCount = document.getElementById('brain-tag-count');
            
            if (wordCount) wordCount.textContent = `${words} words`;
            if (tagCount) tagCount.textContent = `${tags} tags`;
        }
        
        async function saveBrainFile() {
            if (!STATE.brainActiveFile || !STATE.brainModifiedFiles[STATE.brainActiveFile]) return;
            
            const content = STATE.brainFileContents[STATE.brainActiveFile];
            const path = STATE.brainActiveFile;
            
            document.getElementById('brain-save-status').textContent = 'Saving...';
            
            try {
                // Get current SHA
                const fileData = await fetchGitHubFile(path);
                const sha = fileData ? fileData.sha : null;
                
                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/${path}`,
                    {
                        method: 'PUT',
                        headers: {
                            'Authorization': `token ${STATE.token}`,
                            'Content-Type': 'application/json'
                        },
                        body: JSON.stringify({
                            message: `Update ${path} via Brain Tab`,
                            content: btoa(unescape(encodeURIComponent(content))),
                            sha: sha,
                            branch: CONFIG.branch
                        })
                    }
                );
                
                if (response.ok) {
                    STATE.brainModifiedFiles[path] = false;
                    document.getElementById('brain-save-status').textContent = 'Saved';
                    document.getElementById('brain-save-status').style.color = 'var(--accent-green)';
                    renderBrainEditorTabs();
                    renderMemoryFileTree();
                    
                    // Refresh changelog
                    loadBrainChangelog();
                } else {
                    throw new Error('Save failed');
                }
            } catch (error) {
                console.error('Error saving file:', error);
                document.getElementById('brain-save-status').textContent = 'Save failed';
                document.getElementById('brain-save-status').style.color = 'var(--accent-red)';
                showToast('error', 'Failed to save file');
            }
        }
        
        function toggleBrainPreview() {
            STATE.brainPreviewMode = !STATE.brainPreviewMode;
            const btn = document.getElementById('brain-preview-toggle');
            btn.innerHTML = STATE.brainPreviewMode ? '✏️ Edit' : '👁️ Preview';
            renderBrainEditor();
        }
        
        // Editor toolbar functions
        function brainInsert(before, after) {
            const textarea = document.getElementById('brain-editor-textarea');
            if (!textarea) return;
            
            const start = textarea.selectionStart;
            const end = textarea.selectionEnd;
            const text = textarea.value;
            const selected = text.substring(start, end);
            
            textarea.value = text.substring(0, start) + before + selected + after + text.substring(end);
            textarea.selectionStart = start + before.length;
            textarea.selectionEnd = start + before.length + selected.length;
            textarea.focus();
            
            handleBrainEdit();
        }
        
        function brainInsertLine(prefix) {
            const textarea = document.getElementById('brain-editor-textarea');
            if (!textarea) return;
            
            const start = textarea.selectionStart;
            const text = textarea.value;
            
            // Find start of current line
            let lineStart = start;
            while (lineStart > 0 && text[lineStart - 1] !== '\n') {
                lineStart--;
            }
            
            textarea.value = text.substring(0, lineStart) + prefix + text.substring(lineStart);
            textarea.selectionStart = textarea.selectionEnd = start + prefix.length;
            textarea.focus();
            
            handleBrainEdit();
        }
        
        function handleBrainSearch(query) {
            STATE.brainSearchQuery = query.toLowerCase();
            STATE.brainSearchResults = {};
            
            if (query.length >= 2) {
                // Search in cached file contents
                for (const [path, content] of Object.entries(STATE.brainFileContents)) {
                    const lowerContent = content.toLowerCase();
                    const lowerQuery = query.toLowerCase();
                    
                    if (lowerContent.includes(lowerQuery)) {
                        // Find context around matches
                        const lines = content.split('\n');
                        const matchLines = [];
                        
                        lines.forEach((line, i) => {
                            if (line.toLowerCase().includes(lowerQuery)) {
                                matchLines.push({
                                    line: i + 1,
                                    text: line.trim().substring(0, 80)
                                });
                            }
                        });
                        
                        STATE.brainSearchResults[path] = matchLines;
                    }
                }
            }
            
            renderMemoryFileTree();
        }
        
        async function loadAllMemoryContents() {
            // Pre-load all memory file contents for search
            const loadPromises = STATE.brainMemoryFiles.map(async (file) => {
                if (!STATE.brainFileContents[file.path]) {
                    try {
                        const fileData = await fetchGitHubFile(file.path);
                        if (fileData && fileData.content) {
                            STATE.brainFileContents[file.path] = atob(fileData.content);
                            extractTagsFromContent(STATE.brainFileContents[file.path]);
                        }
                    } catch (e) {
                        console.warn('Failed to load', file.path);
                    }
                }
            });
            
            await Promise.all(loadPromises);
            renderBrainTagCloud();
        }
        
        async function loadFileContent(path) {
            // Return from cache if available
            if (STATE.brainFileContents[path]) {
                return STATE.brainFileContents[path];
            }
            
            // Load from GitHub
            try {
                const fileData = await fetchGitHubFile(path);
                if (fileData && fileData.content) {
                    const content = atob(fileData.content);
                    STATE.brainFileContents[path] = content;
                    return content;
                }
            } catch (e) {
                console.warn('Failed to load', path);
            }
            
            return '';
        }
        
        // Changelog functions
        async function loadBrainChangelog() {
            if (!STATE.token) return;
            
            try {
                // Fetch commits for memory files
                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/commits?path=memory&per_page=20`,
                    { headers: { 'Authorization': `token ${STATE.token}` } }
                );
                
                const commits = await response.json();
                
                // Also get MEMORY.md commits
                const memoryResponse = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/commits?path=MEMORY.md&per_page=10`,
                    { headers: { 'Authorization': `token ${STATE.token}` } }
                );
                
                const memoryCommits = await memoryResponse.json();
                
                // Merge and sort by date
                const allCommits = [...(commits || []), ...(memoryCommits || [])];
                allCommits.sort((a, b) => new Date(b.commit.author.date) - new Date(a.commit.author.date));
                
                // Dedupe by SHA
                const seen = new Set();
                STATE.brainChangelog = allCommits.filter(c => {
                    if (seen.has(c.sha)) return false;
                    seen.add(c.sha);
                    return true;
                }).slice(0, 20);
                
                renderBrainChangelog();
            } catch (error) {
                console.error('Error loading changelog:', error);
            }
        }
        
        function renderBrainChangelog() {
            const container = document.getElementById('brain-changelog-list');
            if (!container) return;
            
            if (STATE.brainChangelog.length === 0) {
                loadBrainChangelog();
                return;
            }
            
            container.innerHTML = STATE.brainChangelog.map(commit => {
                const date = new Date(commit.commit.author.date);
                const relativeTime = getRelativeTime(date);
                const author = commit.commit.author.name;
                const message = commit.commit.message.split('\n')[0];
                const isBot = author.toLowerCase().includes('bot') || author.toLowerCase().includes('openclaw');
                
                return `
                    <div class="brain-changelog-item" onclick="openDiffModal('${commit.sha}')" title="Click to view changes">
                        <div class="brain-changelog-item-header">
                            <span class="brain-changelog-author">${isBot ? '🤖' : '👤'} ${escapeHtml(author)}</span>
                            <span class="brain-changelog-time">${relativeTime}</span>
                        </div>
                        <div class="brain-changelog-message">${escapeHtml(message)}</div>
                    </div>
                `;
            }).join('');
        }
        
        function getRelativeTime(date) {
            const now = new Date();
            const diff = now - date;
            const minutes = Math.floor(diff / 60000);
            const hours = Math.floor(diff / 3600000);
            const days = Math.floor(diff / 86400000);
            
            if (minutes < 1) return 'just now';
            if (minutes < 60) return `${minutes}m ago`;
            if (hours < 24) return `${hours}h ago`;
            if (days < 7) return `${days}d ago`;
            return date.toLocaleDateString('de-DE', { day: 'numeric', month: 'short' });
        }
        
        function toggleBrainChangelog() {
            const changelog = document.getElementById('brain-changelog');
            STATE.brainChangelogCollapsed = !STATE.brainChangelogCollapsed;
            changelog.classList.toggle('collapsed', STATE.brainChangelogCollapsed);
        }
        
        // Diff Modal functions
        async function openDiffModal(sha) {
            const modal = document.getElementById('brain-diff-modal');
            const titleEl = document.getElementById('brain-diff-title');
            const metaEl = document.getElementById('brain-diff-meta');
            const contentEl = document.getElementById('brain-diff-content');
            
            modal.classList.add('visible');
            contentEl.innerHTML = '<div class="brain-diff-loading">Loading diff...</div>';
            
            // Find commit info
            const commit = STATE.brainChangelog.find(c => c.sha === sha);
            if (commit) {
                const date = new Date(commit.commit.author.date);
                titleEl.textContent = commit.commit.message.split('\n')[0];
                metaEl.textContent = `${commit.commit.author.name} • ${date.toLocaleString('de-DE')} • ${sha.substring(0, 7)}`;
            }
            
            try {
                // Fetch commit details with diff
                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/commits/${sha}`,
                    { headers: { 'Authorization': `token ${STATE.token}` } }
                );
                
                const commitData = await response.json();
                
                if (!commitData.files || commitData.files.length === 0) {
                    contentEl.innerHTML = '<div class="brain-diff-loading">No file changes in this commit.</div>';
                    return;
                }
                
                // Filter to memory-related files
                const memoryFiles = commitData.files.filter(f => 
                    f.filename.startsWith('memory/') || 
                    f.filename === 'MEMORY.md' ||
                    f.filename.endsWith('.md')
                );
                
                if (memoryFiles.length === 0) {
                    contentEl.innerHTML = '<div class="brain-diff-loading">No memory file changes in this commit.</div>';
                    return;
                }
                
                // Render diff for each file
                let html = '';
                for (const file of memoryFiles) {
                    html += renderFileDiff(file);
                }
                
                contentEl.innerHTML = html;
            } catch (error) {
                console.error('Error loading diff:', error);
                contentEl.innerHTML = '<div class="brain-diff-loading">Error loading diff. Please try again.</div>';
            }
        }
        
        function renderFileDiff(file) {
            const additions = file.additions || 0;
            const deletions = file.deletions || 0;
            const patch = file.patch || '';
            
            // Parse the patch into lines
            const lines = patch.split('\n');
            let lineHtml = '';
            let oldLine = 0;
            let newLine = 0;
            
            for (const line of lines) {
                let lineClass = '';
                let prefix = ' ';
                let lineNum = '';
                
                if (line.startsWith('@@')) {
                    // Hunk header - extract line numbers
                    lineClass = 'hunk';
                    prefix = '';
                    const match = line.match(/@@ -(\d+),?\d* \+(\d+),?\d* @@/);
                    if (match) {
                        oldLine = parseInt(match[1]) - 1;
                        newLine = parseInt(match[2]) - 1;
                    }
                    lineHtml += `<div class="brain-diff-line ${lineClass}"><div class="brain-diff-line-content">${escapeHtml(line)}</div></div>`;
                    continue;
                } else if (line.startsWith('+')) {
                    lineClass = 'add';
                    prefix = '+';
                    newLine++;
                    lineNum = newLine;
                } else if (line.startsWith('-')) {
                    lineClass = 'del';
                    prefix = '-';
                    oldLine++;
                    lineNum = oldLine;
                } else {
                    oldLine++;
                    newLine++;
                    lineNum = newLine;
                }
                
                lineHtml += `
                    <div class="brain-diff-line ${lineClass}">
                        <div class="brain-diff-line-num">${lineNum}</div>
                        <div class="brain-diff-line-prefix">${prefix}</div>
                        <div class="brain-diff-line-content">${escapeHtml(line.substring(1))}</div>
                    </div>
                `;
            }
            
            // File icon based on filename
            const icon = file.filename === 'MEMORY.md' ? '🧠' : '📄';
            
            return `
                <div class="brain-diff-file">
                    <div class="brain-diff-file-header">
                        <span>${icon} ${file.filename}</span>
                        <div class="brain-diff-stats">
                            <span class="brain-diff-stats-add">+${additions}</span>
                            <span class="brain-diff-stats-del">-${deletions}</span>
                        </div>
                    </div>
                    <div class="brain-diff-lines">
                        ${lineHtml || '<div class="brain-diff-line"><div class="brain-diff-line-content" style="color: var(--text-secondary); padding: 1rem;">Binary file or no changes</div></div>'}
                    </div>
                </div>
            `;
        }
        
        function closeDiffModal() {
            document.getElementById('brain-diff-modal').classList.remove('visible');
        }
        
        // Close diff modal on Escape
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape') {
                const diffModal = document.getElementById('brain-diff-modal');
                if (diffModal && diffModal.classList.contains('visible')) {
                    closeDiffModal();
                }
            }
        });
        
        // Knowledge Builder functions
        function openKnowledgeBuilder() {
            document.getElementById('brain-knowledge-builder').classList.add('visible');
            document.getElementById('brain-kb-input').focus();
            
            // Update AI button status
            const settings = getAISettings();
            const aiBtn = document.getElementById('brain-kb-ai-btn');
            if (settings.provider === 'local' || !settings.apiKey) {
                aiBtn.title = 'Configure AI first (click ⚙️)';
                aiBtn.style.opacity = '0.6';
            } else {
                aiBtn.title = `Process with ${settings.provider === 'openrouter' ? 'OpenRouter' : 'OpenAI'}`;
                aiBtn.style.opacity = '1';
            }
        }
        
        function closeKnowledgeBuilder() {
            document.getElementById('brain-knowledge-builder').classList.remove('visible');
            document.getElementById('brain-kb-input').value = '';
            document.getElementById('brain-kb-result').style.display = 'none';
            document.getElementById('brain-kb-save').disabled = true;
        }
        
        // AI Settings functions
        function getAISettings() {
            return {
                provider: localStorage.getItem('brain-ai-provider') || 'local',
                apiKey: localStorage.getItem('brain-ai-key') || '',
                model: localStorage.getItem('brain-ai-model') || 'anthropic/claude-3.5-sonnet'
            };
        }
        
        function showAISettings() {
            const settings = getAISettings();
            document.getElementById('brain-ai-provider').value = settings.provider;
            document.getElementById('brain-ai-key').value = settings.apiKey;
            document.getElementById('brain-ai-model').value = settings.model;
            updateAIProviderUI();
            updateAIStatus();
            document.getElementById('brain-ai-settings').classList.add('visible');
        }
        
        function hideAISettings() {
            document.getElementById('brain-ai-settings').classList.remove('visible');
        }
        
        function updateAIProviderUI() {
            const provider = document.getElementById('brain-ai-provider').value;
            const keyField = document.getElementById('brain-ai-key-field');
            const modelField = document.getElementById('brain-ai-model-field');
            const hint = keyField.querySelector('.brain-ai-settings-hint');
            
            if (provider === 'local') {
                keyField.style.display = 'none';
                modelField.style.display = 'none';
            } else {
                keyField.style.display = 'block';
                modelField.style.display = 'block';
                if (provider === 'openrouter') {
                    hint.innerHTML = 'Get your key from <a href="https://openrouter.ai/keys" target="_blank" style="color: var(--accent-blue);">openrouter.ai/keys</a>';
                } else {
                    hint.innerHTML = 'Get your key from <a href="https://platform.openai.com/api-keys" target="_blank" style="color: var(--accent-blue);">platform.openai.com</a>';
                }
            }
        }
        
        function updateAIStatus() {
            const settings = getAISettings();
            const statusEl = document.getElementById('brain-ai-status');
            const textEl = document.getElementById('brain-ai-status-text');
            
            if (settings.provider === 'local') {
                statusEl.className = 'brain-ai-status disconnected';
                textEl.textContent = 'Local processing only (no AI)';
            } else if (settings.apiKey) {
                statusEl.className = 'brain-ai-status connected';
                textEl.textContent = `Connected to ${settings.provider === 'openrouter' ? 'OpenRouter' : 'OpenAI'}`;
            } else {
                statusEl.className = 'brain-ai-status disconnected';
                textEl.textContent = 'API key not configured';
            }
        }
        
        function saveAISettings() {
            const provider = document.getElementById('brain-ai-provider').value;
            const apiKey = document.getElementById('brain-ai-key').value.trim();
            const model = document.getElementById('brain-ai-model').value;
            
            localStorage.setItem('brain-ai-provider', provider);
            localStorage.setItem('brain-ai-key', apiKey);
            localStorage.setItem('brain-ai-model', model);
            
            hideAISettings();
            showToast('success', 'AI settings saved');
        }
        
        async function callAI(prompt) {
            const settings = getAISettings();
            
            if (settings.provider === 'local' || !settings.apiKey) {
                throw new Error('AI not configured');
            }
            
            const baseUrl = settings.provider === 'openrouter' 
                ? 'https://openrouter.ai/api/v1' 
                : 'https://api.openai.com/v1';
            
            const response = await fetch(`${baseUrl}/chat/completions`, {
                method: 'POST',
                headers: {
                    'Authorization': `Bearer ${settings.apiKey}`,
                    'Content-Type': 'application/json',
                    ...(settings.provider === 'openrouter' && {
                        'HTTP-Referer': window.location.origin,
                        'X-Title': 'Mission Control Brain'
                    })
                },
                body: JSON.stringify({
                    model: settings.provider === 'openrouter' ? settings.model : settings.model.replace('openai/', ''),
                    messages: [{ role: 'user', content: prompt }],
                    max_tokens: 2000,
                    temperature: 0.7
                })
            });
            
            if (!response.ok) {
                const error = await response.json().catch(() => ({}));
                throw new Error(error.error?.message || `API error: ${response.status}`);
            }
            
            const data = await response.json();
            return data.choices[0].message.content;
        }
        
        async function processKnowledge(action) {
            const input = document.getElementById('brain-kb-input').value.trim();
            if (!input) {
                showToast('error', 'Please enter some information first');
                return;
            }
            
            const resultContainer = document.getElementById('brain-kb-result');
            const resultContent = document.getElementById('brain-kb-result-content');
            
            resultContainer.style.display = 'block';
            
            let result = '';
            
            // AI processing
            if (action === 'ai') {
                const settings = getAISettings();
                
                if (settings.provider === 'local' || !settings.apiKey) {
                    showToast('error', 'Configure AI in settings first (click ⚙️)');
                    resultContent.innerHTML = '<div style="color: var(--accent-yellow);">⚠️ AI not configured. Click ⚙️ to add your API key.</div>';
                    return;
                }
                
                resultContent.innerHTML = '<div class="brain-kb-loading">Processing with AI...</div>';
                
                try {
                    const prompt = `You are a memory formatting assistant. Convert the following information into a clean, well-structured memory entry for an AI assistant's knowledge base.

Rules:
- Use markdown formatting
- Start with a descriptive ## heading based on the content
- Extract key facts as bullet points
- Add relevant hashtags at the end (e.g. #account #credentials #process)
- Be concise but preserve all important details
- If it contains credentials or sensitive info, note it clearly
- Use the current date: ${new Date().toISOString().split('T')[0]}

Input:
${input}

Output the formatted memory entry:`;

                    result = await callAI(prompt);
                    showToast('success', 'AI processing complete');
                } catch (error) {
                    console.error('AI error:', error);
                    showToast('error', `AI error: ${error.message}`);
                    resultContent.innerHTML = `<div style="color: var(--accent-red);">❌ ${escapeHtml(error.message)}</div>`;
                    return;
                }
            }
            // Local processing (fallback/quick options)
            else if (action === 'format') {
                resultContent.innerHTML = '<div style="color: var(--text-secondary);">Formatting...</div>';
                const now = new Date();
                const timestamp = now.toISOString().split('T')[0];
                
                // Smart formatting - detect content type
                const lines = input.split('\n').filter(l => l.trim());
                const hasMultipleLines = lines.length > 1;
                const looksLikeList = lines.some(l => /^[-*•]/.test(l.trim()) || /^\d+[.)]/.test(l.trim()));
                
                if (looksLikeList || hasMultipleLines) {
                    // Format as structured list
                    const formatted = lines.map(l => {
                        const cleaned = l.trim().replace(/^[-*•]\s*/, '').replace(/^\d+[.)]\s*/, '');
                        return `- ${cleaned}`;
                    }).join('\n');
                    result = `## Notes from ${timestamp}\n\n${formatted}\n`;
                } else {
                    // Single item - try to create a heading from first words
                    const words = input.split(' ').slice(0, 4).join(' ');
                    const heading = words.length > 30 ? words.substring(0, 30) + '...' : words;
                    result = `## ${heading}\n\n${input}\n`;
                }
            } else if (action === 'extract') {
                resultContent.innerHTML = '<div style="color: var(--text-secondary);">Extracting facts...</div>';
                // Smarter extraction - handle different formats
                let facts = [];
                
                // Try to extract from sentences
                const sentences = input.split(/[.!?]+/).filter(s => s.trim().length > 5);
                facts = sentences.map(s => {
                    const trimmed = s.trim();
                    // Capitalize first letter
                    return trimmed.charAt(0).toUpperCase() + trimmed.slice(1);
                });
                
                // Also extract key-value pairs (e.g., "email: test@test.com")
                const keyValues = input.match(/\b(\w+)\s*[:=]\s*([^\n,]+)/g);
                if (keyValues) {
                    const kvFacts = keyValues.map(kv => `**${kv.trim()}**`);
                    facts = [...new Set([...kvFacts, ...facts])];
                }
                
                result = facts.map(f => `- ${f}`).join('\n');
            } else if (action === 'tags') {
                resultContent.innerHTML = '<div style="color: var(--text-secondary);">Analyzing tags...</div>';
                // Smarter tag extraction
                const text = input.toLowerCase();
                const tagSuggestions = new Set();
                
                // Common categories
                const categories = {
                    account: ['account', 'login', 'password', 'credential', 'email', 'username', 'auth'],
                    process: ['step', 'how to', 'process', 'workflow', 'procedure', 'guide'],
                    contact: ['phone', 'email', 'address', 'contact', 'person', 'name'],
                    finance: ['invoice', 'payment', 'price', 'cost', 'budget', 'expense', 'billing'],
                    project: ['project', 'task', 'deadline', 'milestone', 'sprint', 'feature'],
                    tool: ['api', 'tool', 'software', 'app', 'service', 'platform'],
                    meeting: ['meeting', 'call', 'zoom', 'schedule', 'appointment']
                };
                
                for (const [tag, keywords] of Object.entries(categories)) {
                    if (keywords.some(kw => text.includes(kw))) {
                        tagSuggestions.add(tag);
                    }
                }
                
                // Extract potential proper nouns / names
                const properNouns = input.match(/\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*/g) || [];
                properNouns.slice(0, 3).forEach(noun => {
                    tagSuggestions.add(noun.toLowerCase().replace(/\s+/g, '-'));
                });
                
                // Frequency-based tags for remaining
                const words = text.match(/\b[a-z]{4,}\b/g) || [];
                const stopWords = new Set(['this', 'that', 'with', 'from', 'have', 'been', 'will', 'would', 'could', 'should', 'about', 'which', 'their', 'there', 'where', 'when', 'what', 'some', 'more', 'into', 'also', 'just', 'only', 'than', 'then', 'very', 'after', 'before']);
                const wordFreq = {};
                words.forEach(w => {
                    if (!stopWords.has(w)) {
                        wordFreq[w] = (wordFreq[w] || 0) + 1;
                    }
                });
                Object.entries(wordFreq)
                    .sort((a, b) => b[1] - a[1])
                    .slice(0, 3)
                    .forEach(([w]) => tagSuggestions.add(w));
                
                const tags = Array.from(tagSuggestions).slice(0, 7).map(t => `#${t}`);
                result = `Suggested tags:\n\n${tags.join(' ')}`;
            }
            
            resultContent.innerHTML = `<pre style="white-space: pre-wrap; font-family: inherit;">${escapeHtml(result)}</pre>`;
            STATE.brainKBResult = result;
            document.getElementById('brain-kb-save').disabled = false;
        }
        
        async function saveKnowledge() {
            const result = STATE.brainKBResult;
            if (!result) return;
            
            const target = document.getElementById('brain-kb-target').value;
            let targetPath;
            
            if (target === 'today') {
                const today = new Date().toISOString().split('T')[0];
                targetPath = `memory/${today}.md`;
            } else {
                targetPath = 'MEMORY.md';
            }
            
            try {
                // Get existing content or create new
                let existingContent = '';
                let sha = null;
                
                try {
                    const fileData = await fetchGitHubFile(targetPath);
                    if (fileData && fileData.content) {
                        existingContent = atob(fileData.content);
                        sha = fileData.sha;
                    }
                } catch (e) {
                    // File doesn't exist, will create new
                }
                
                // Append new content
                const newContent = existingContent + '\n' + result + '\n';
                
                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/${targetPath}`,
                    {
                        method: 'PUT',
                        headers: {
                            'Authorization': `token ${STATE.token}`,
                            'Content-Type': 'application/json'
                        },
                        body: JSON.stringify({
                            message: `Add knowledge via Brain Tab`,
                            content: btoa(unescape(encodeURIComponent(newContent))),
                            sha: sha,
                            branch: CONFIG.branch
                        })
                    }
                );
                
                if (response.ok) {
                    showToast('success', `Knowledge saved to ${targetPath}`);
                    closeKnowledgeBuilder();
                    
                    // Refresh files
                    STATE.brainMemoryFiles = [];
                    STATE.brainFileContents = {};
                    await loadMemoryFiles();
                    renderMemoryFileTree();
                    openMemoryFile(targetPath);
                } else {
                    throw new Error('Save failed');
                }
            } catch (error) {
                console.error('Error saving knowledge:', error);
                showToast('error', 'Failed to save knowledge');
            }
        }
        
        function showBrainEmpty(message) {
            const container = document.getElementById('brain-file-tree');
            if (container) {
                container.innerHTML = `
                    <div class="brain-empty">
                        <div class="brain-empty-icon">🔒</div>
                        <div class="brain-empty-title">Connect Required</div>
                        <div class="brain-empty-text">${escapeHtml(message)}</div>
                    </div>
                `;
            }
        }
        
        // =====================================================
        // MEMORY MERGE FUNCTIONS
        // =====================================================
        
        STATE.brainMergeSelected = new Set();
        
        function openMemoryMerge() {
            const modal = document.getElementById('brain-merge-modal');
            const filesContainer = document.getElementById('brain-merge-files');
            
            // Only show daily files (not MEMORY.md)
            const dailyFiles = STATE.brainMemoryFiles.filter(f => f.type === 'daily');
            
            if (dailyFiles.length === 0) {
                showToast('info', 'No daily notes to merge');
                return;
            }
            
            // Render file checkboxes
            let html = '';
            dailyFiles.forEach(file => {
                const displayDate = formatMergeFileDate(file.name);
                const wordCount = getFileWordCount(file.path);
                html += `
                    <label class="brain-merge-file" onclick="toggleMergeFile('${file.path}')">
                        <input type="checkbox" id="merge-${file.path}" onchange="updateMergeSelection()">
                        <div class="brain-merge-file-info">
                            <div class="brain-merge-file-name">📅 ${displayDate}</div>
                            <div class="brain-merge-file-meta">${file.name} • ${wordCount} words</div>
                        </div>
                    </label>
                `;
            });
            
            filesContainer.innerHTML = html;
            STATE.brainMergeSelected.clear();
            document.getElementById('brain-merge-preview').style.display = 'none';
            document.getElementById('brain-merge-execute').disabled = true;
            
            modal.classList.add('visible');
        }
        
        function closeMemoryMerge() {
            document.getElementById('brain-merge-modal').classList.remove('visible');
            STATE.brainMergeSelected.clear();
        }
        
        function toggleMergeFile(path) {
            const checkbox = document.getElementById(`merge-${path}`);
            if (checkbox) {
                checkbox.checked = !checkbox.checked;
                updateMergeSelection();
            }
        }
        
        function updateMergeSelection() {
            STATE.brainMergeSelected.clear();
            const checkboxes = document.querySelectorAll('.brain-merge-files input[type="checkbox"]:checked');
            checkboxes.forEach(cb => {
                const path = cb.id.replace('merge-', '');
                STATE.brainMergeSelected.add(path);
            });
            
            const executeBtn = document.getElementById('brain-merge-execute');
            executeBtn.disabled = STATE.brainMergeSelected.size === 0;
            executeBtn.textContent = STATE.brainMergeSelected.size > 0 
                ? `Merge ${STATE.brainMergeSelected.size} file${STATE.brainMergeSelected.size > 1 ? 's' : ''}`
                : 'Merge Selected';
        }
        
        function formatMergeFileDate(filename) {
            const match = filename.match(/(\d{4}-\d{2}-\d{2})/);
            if (!match) return filename;
            
            const date = new Date(match[1]);
            const today = new Date();
            const yesterday = new Date(today);
            yesterday.setDate(yesterday.getDate() - 1);
            
            if (match[1] === today.toISOString().split('T')[0]) {
                return 'Today';
            } else if (match[1] === yesterday.toISOString().split('T')[0]) {
                return 'Yesterday';
            } else {
                return date.toLocaleDateString('de-DE', { 
                    weekday: 'short', day: 'numeric', month: 'short', year: 'numeric' 
                });
            }
        }
        
        function getFileWordCount(path) {
            const content = STATE.brainFileContents[path] || '';
            return content.split(/\s+/).filter(w => w.length > 0).length;
        }
        
        async function previewMerge() {
            if (STATE.brainMergeSelected.size === 0) return;
            
            const previewDiv = document.getElementById('brain-merge-preview');
            const previewContent = document.getElementById('brain-merge-preview-content');
            const useAI = document.getElementById('brain-merge-ai').checked;
            
            previewDiv.style.display = 'block';
            previewContent.innerHTML = '<div style="color: var(--text-secondary);">Generating preview...</div>';
            
            try {
                // Collect all content
                const contents = [];
                for (const path of STATE.brainMergeSelected) {
                    const content = STATE.brainFileContents[path] || await loadFileContent(path);
                    const date = path.match(/(\d{4}-\d{2}-\d{2})/)?.[1] || 'Unknown';
                    contents.push({ path, date, content });
                }
                
                // Sort by date descending
                contents.sort((a, b) => b.date.localeCompare(a.date));
                
                let mergedContent;
                
                const aiSettings = getAISettings();
                if (useAI && aiSettings.provider !== 'local' && aiSettings.apiKey) {
                    // Use AI for smart merge
                    mergedContent = await aiMergeContent(contents);
                } else {
                    // Simple concatenation with headers
                    mergedContent = simpleMergeContent(contents);
                }
                
                previewContent.textContent = mergedContent;
                STATE.brainMergePreview = mergedContent;
                
            } catch (error) {
                console.error('Preview error:', error);
                previewContent.innerHTML = `<div style="color: var(--accent-red);">Error: ${escapeHtml(error.message)}</div>`;
            }
        }
        
        function simpleMergeContent(contents) {
            let result = `## Merged Notes\n\n_Merged on ${new Date().toISOString().split('T')[0]}_\n\n---\n\n`;
            
            for (const { date, content } of contents) {
                result += `### From ${date}\n\n${content}\n\n---\n\n`;
            }
            
            return result.trim();
        }
        
        async function aiMergeContent(contents) {
            const allContent = contents.map(c => `=== ${c.date} ===\n${c.content}`).join('\n\n');
            
            const prompt = `You are consolidating daily notes into long-term memory. 

Analyze these daily notes and create a clean, deduplicated summary:
- Remove redundant information
- Group related topics together
- Preserve important facts, decisions, and learnings
- Keep the format clean with headers and bullet points
- Remove date-specific details that are no longer relevant
- Keep actionable items and important context

Daily notes to merge:

${allContent}

Output the consolidated content in clean Markdown format:`;

            try {
                const response = await callAI(prompt);
                return response || simpleMergeContent(contents);
            } catch (e) {
                console.error('AI merge failed:', e);
                return simpleMergeContent(contents);
            }
        }
        
        async function executeMerge() {
            if (STATE.brainMergeSelected.size === 0) return;
            
            // Generate preview if not already done
            if (!STATE.brainMergePreview) {
                await previewMerge();
            }
            
            if (!STATE.brainMergePreview) {
                showToast('error', 'Failed to generate merge content');
                return;
            }
            
            const executeBtn = document.getElementById('brain-merge-execute');
            executeBtn.disabled = true;
            executeBtn.textContent = 'Merging...';
            
            try {
                // Load existing MEMORY.md
                let existingMemory = '';
                try {
                    const memoryFile = await fetchGitHubFile('MEMORY.md');
                    if (memoryFile && memoryFile.content) {
                        existingMemory = atob(memoryFile.content);
                    }
                } catch (e) {
                    console.log('No existing MEMORY.md');
                }
                
                // Append merged content
                const newContent = existingMemory 
                    ? `${existingMemory}\n\n---\n\n${STATE.brainMergePreview}`
                    : STATE.brainMergePreview;
                
                // Save to MEMORY.md
                await saveFileToGitHub('MEMORY.md', newContent, 'Merge daily notes to long-term memory');
                
                // Archive merged files if option is checked
                const shouldArchive = document.getElementById('brain-merge-archive').checked;
                if (shouldArchive) {
                    for (const path of STATE.brainMergeSelected) {
                        // Rename by adding .merged suffix (or delete)
                        const content = STATE.brainFileContents[path] || '';
                        const newPath = path.replace('.md', '.merged.md');
                        
                        // Save with .merged suffix
                        await saveFileToGitHub(newPath, content, `Archive merged file: ${path}`);
                        
                        // Delete original
                        await deleteGitHubFile(path, `Delete after merge: ${path}`);
                    }
                }
                
                showToast('success', `Merged ${STATE.brainMergeSelected.size} files to MEMORY.md`);
                closeMemoryMerge();
                
                // Refresh the file list
                STATE.brainMemoryFiles = [];
                STATE.brainFileContents = {};
                STATE.brainContentsLoaded = false;
                await loadMemoryFiles();
                await loadAllMemoryContents();
                renderMemoryFileTree();
                
                // Open MEMORY.md
                openMemoryFile('MEMORY.md');
                
            } catch (error) {
                console.error('Merge error:', error);
                showToast('error', `Merge failed: ${error.message}`);
            } finally {
                executeBtn.disabled = false;
                executeBtn.textContent = 'Merge Selected';
            }
        }
        
        async function saveFileToGitHub(path, content, message) {
            if (!STATE.token) {
                throw new Error('Not logged in');
            }
            
            // Get existing file SHA if it exists
            let sha = null;
            try {
                const existingFile = await fetchGitHubFile(path);
                if (existingFile && existingFile.sha) {
                    sha = existingFile.sha;
                }
            } catch (e) {
                // File doesn't exist, that's OK
            }
            
            const encodedContent = btoa(unescape(encodeURIComponent(content)));
            
            const body = {
                message: message || `Update ${path}`,
                content: encodedContent,
                branch: CONFIG.branch
            };
            
            if (sha) {
                body.sha = sha;
            }
            
            const response = await fetch(
                `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/${path}`,
                {
                    method: 'PUT',
                    headers: {
                        'Authorization': `token ${STATE.token}`,
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify(body)
                }
            );
            
            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.message || 'Save failed');
            }
            
            return await response.json();
        }
        
        async function deleteGitHubFile(path, message) {
            // Get file SHA first
            const file = await fetchGitHubFile(path);
            if (!file || !file.sha) {
                throw new Error(`File not found: ${path}`);
            }
            
            const response = await fetch(
                `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/${path}`,
                {
                    method: 'DELETE',
                    headers: {
                        'Authorization': `token ${STATE.token}`,
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({
                        message: message || `Delete ${path}`,
                        sha: file.sha,
                        branch: CONFIG.branch
                    })
                }
            );
            
            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.message || 'Delete failed');
            }
            
            return true;
        }

        // === AUTH FUNCTIONS ===
        function showAuthModal() {
            document.getElementById('auth-modal').classList.add('visible');
            document.getElementById('token-input').focus();
        }

        function hideAuthModal() {
            document.getElementById('auth-modal').classList.remove('visible');
            document.getElementById('token-input').value = '';
            hideValidationStates();
        }

        function hideValidationStates() {
            document.getElementById('validation-loading').classList.remove('visible');
            document.getElementById('validation-success').classList.remove('visible');
            document.getElementById('validation-error').classList.remove('visible');
        }

        async function validateAndSaveToken() {
            const token = document.getElementById('token-input').value.trim();

            if (!token) {
                showValidationError('Please enter a token');
                return;
            }

            hideValidationStates();
            document.getElementById('validation-loading').classList.add('visible');
            document.getElementById('btn-save-token').disabled = true;

            try {
                // Validate token by fetching user info
                const response = await fetch('https://api.github.com/user', {
                    headers: {
                        'Authorization': `token ${token}`,
                        'Accept': 'application/vnd.github.v3+json'
                    }
                });

                if (!response.ok) {
                    throw new Error('Invalid token');
                }

                const user = await response.json();

                // Check repo access
                const repoResponse = await fetch(`https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}`, {
                    headers: {
                        'Authorization': `token ${token}`,
                        'Accept': 'application/vnd.github.v3+json'
                    }
                });

                if (!repoResponse.ok) {
                    throw new Error('No access to repository. Make sure you have "repo" scope.');
                }

                // Success!
                document.getElementById('validation-loading').classList.remove('visible');
                document.getElementById('validation-success').classList.add('visible');
                document.getElementById('validated-user').textContent = user.login;

                // Save to localStorage
                localStorage.setItem('github_token', token);
                localStorage.setItem('github_user', JSON.stringify({
                    login: user.login,
                    avatar_url: user.avatar_url,
                    name: user.name || user.login
                }));

                STATE.token = token;
                STATE.user = user;

                // Update UI and load data
                setTimeout(async () => {
                    hideAuthModal();
                    updateAuthUI();
                    await loadTasksFromGitHub();
                    if (!(await loadCronsFromGateway())) await loadCronsFromGitHub();
                    await loadSkillsFromGitHub();
                }, 1000);

            } catch (error) {
                showValidationError(error.message);
            }
        }

        function showValidationError(message) {
            document.getElementById('validation-loading').classList.remove('visible');
            document.getElementById('validation-error').classList.add('visible');
            document.getElementById('error-message').textContent = message;
            document.getElementById('btn-save-token').disabled = false;
        }

        function logout() {
            localStorage.removeItem('github_token');
            localStorage.removeItem('github_user');
            STATE.token = null;
            STATE.user = null;
            STATE.data = JSON.parse(JSON.stringify(FALLBACK_DATA));
            STATE.hasUnsavedChanges = false;
            document.getElementById('unsaved-banner').classList.remove('visible');
            updateAuthUI();
            renderAll();
            showToast('success', 'Logged out');
        }

        function updateAuthUI() {
            const connectBtn = document.getElementById('btn-connect');
            const userProfile = document.getElementById('user-profile');

            if (STATE.user) {
                connectBtn.style.display = 'none';
                userProfile.style.display = 'flex';
                document.getElementById('user-avatar').src = STATE.user.avatar_url;
                document.getElementById('user-name').textContent = STATE.user.name || STATE.user.login;
            } else {
                connectBtn.style.display = 'inline-flex';
                userProfile.style.display = 'none';
            }
        }

        function checkSavedAuth() {
            const token = localStorage.getItem('github_token');
            const userJson = localStorage.getItem('github_user');

            if (token && userJson) {
                STATE.token = token;
                STATE.user = JSON.parse(userJson);
                updateAuthUI();
            }
        }

        // === TOKEN INPUT HANDLING ===
        document.getElementById('token-input').addEventListener('input', function() {
            const value = this.value.trim();
            document.getElementById('btn-save-token').disabled = !value;
            hideValidationStates();
        });

        document.getElementById('token-input').addEventListener('keypress', function(e) {
            if (e.key === 'Enter' && this.value.trim()) {
                validateAndSaveToken();
            }
        });

        // === TOAST NOTIFICATIONS ===
        function showToast(type, message) {
            const container = document.getElementById('toast-container');
            const toast = document.createElement('div');
            toast.className = `toast ${type}`;
            toast.innerHTML = `
                <span>${type === 'success' ? '✓' : '✗'}</span>
                <span>${message}</span>
            `;
            container.appendChild(toast);

            setTimeout(() => {
                toast.remove();
            }, 3000);
        }

        // === MARKDOWN RENDERER ===
        function renderMarkdown(text) {
            if (!text) return '';
            
            // Escape HTML first to prevent XSS
            let html = text
                .replace(/&/g, '&amp;')
                .replace(/</g, '&lt;')
                .replace(/>/g, '&gt;');
            
            // Bold: **text** or __text__
            html = html.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
            html = html.replace(/__(.+?)__/g, '<strong>$1</strong>');
            
            // Italic: *text* or _text_ (but not inside words)
            html = html.replace(/(?<!\w)\*(?!\*)(.+?)(?<!\*)\*(?!\w)/g, '<em>$1</em>');
            html = html.replace(/(?<!\w)_(?!_)(.+?)(?<!_)_(?!\w)/g, '<em>$1</em>');
            
            // Inline code: `code`
            html = html.replace(/`([^`]+)`/g, '<code style="background: var(--bg-secondary); padding: 2px 6px; border-radius: 3px; font-family: monospace; font-size: 0.9em;">$1</code>');
            
            // Links: [text](url)
            html = html.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank" style="color: var(--accent-blue);">$1</a>');
            
            // URLs without markdown (auto-link)
            html = html.replace(/(^|[^"=])(https?:\/\/[^\s<]+)/g, '$1<a href="$2" target="_blank" style="color: var(--accent-blue);">$2</a>');
            
            // Checkboxes: ✅ and ☑️ (already rendered, just style them)
            // Keep emojis as-is
            
            // Tables: | col | col |
            if (html.includes('|') && html.split('\n').some(line => line.trim().startsWith('|'))) {
                const lines = html.split('\n');
                let inTable = false;
                let tableHtml = '';
                const result = [];
                
                for (const line of lines) {
                    const trimmed = line.trim();
                    if (trimmed.startsWith('|') && trimmed.endsWith('|')) {
                        if (!inTable) {
                            inTable = true;
                            tableHtml = '<table style="border-collapse: collapse; margin: 8px 0; font-size: 0.85em; width: 100%;">';
                        }
                        // Skip separator rows (|---|---|)
                        if (trimmed.match(/^\|[\s\-:]+\|$/)) continue;
                        
                        const cells = trimmed.slice(1, -1).split('|').map(c => c.trim());
                        const isHeader = !tableHtml.includes('<tr>');
                        const cellTag = isHeader ? 'th' : 'td';
                        const cellStyle = isHeader 
                            ? 'style="border: 1px solid var(--border); padding: 6px 10px; background: var(--bg-secondary); text-align: left;"'
                            : 'style="border: 1px solid var(--border); padding: 6px 10px;"';
                        tableHtml += `<tr>${cells.map(c => `<${cellTag} ${cellStyle}>${c}</${cellTag}>`).join('')}</tr>`;
                    } else {
                        if (inTable) {
                            inTable = false;
                            tableHtml += '</table>';
                            result.push(tableHtml);
                            tableHtml = '';
                        }
                        result.push(line);
                    }
                }
                if (inTable) {
                    tableHtml += '</table>';
                    result.push(tableHtml);
                }
                html = result.join('\n');
            }
            
            // Line breaks
            html = html.replace(/\n/g, '<br>');
            
            return html;
        }

        // === RENDER FUNCTIONS ===
        function renderTasks(animate = false) {
            const columns = ['backlog', 'in_progress', 'review', 'done'];
            const data = STATE.data || FALLBACK_DATA;
            const priorityOrder = { high: 0, medium: 1, low: 2 };

            // FLIP Animation: Capture old positions
            const oldPositions = {};
            if (animate) {
                document.querySelectorAll('.task-card').forEach(card => {
                    const taskId = card.getAttribute('data-task-id');
                    if (taskId) {
                        oldPositions[taskId] = card.getBoundingClientRect();
                    }
                });
            }

            columns.forEach(status => {
                const container = document.getElementById(`tasks-${status}`);
                let tasks = data.tasks.filter(t => t.status === status && !t.isTemplate && t.status !== 'scheduled');

                // Filter out archived tasks (unless searching with archive enabled)
                if (!(showArchivedInSearch && searchQuery)) {
                    tasks = tasks.filter(t => !t.archived);
                }

                // Apply project filter
                if (currentFilter !== 'all') {
                    tasks = tasks.filter(t => t.project === currentFilter || (t.tags && t.tags.includes(currentFilter)));
                }

                // Auto-Sort: By last activity (newest first), with priority as tiebreaker
                // Uses: lastExecutedAt > updatedAt > createdAt as timestamp
                function getLastActivityTime(task) {
                    if (task.lastExecutedAt) return new Date(task.lastExecutedAt).getTime();
                    if (task.updatedAt) return new Date(task.updatedAt).getTime();
                    if (task.createdAt) return new Date(task.createdAt).getTime();
                    return 0;
                }
                
                if (status === 'done') {
                    // Done: newest completed tasks first
                    tasks.sort((a, b) => {
                        const dateA = a.completedAt ? new Date(a.completedAt).getTime() : 0;
                        const dateB = b.completedAt ? new Date(b.completedAt).getTime() : 0;
                        return dateB - dateA; // Descending (newest first)
                    });
                } else {
                    // Other columns: priority first, then by last activity (newest first)
                    tasks.sort((a, b) => {
                        const prioA = priorityOrder[a.priority] ?? 1;
                        const prioB = priorityOrder[b.priority] ?? 1;
                        if (prioA !== prioB) return prioA - prioB;
                        // Sort by last activity (newest first)
                        const timeA = getLastActivityTime(a);
                        const timeB = getLastActivityTime(b);
                        return timeB - timeA; // Descending
                    });
                }

                const count = document.getElementById(`count-${status}`);
                count.textContent = tasks.length;
                container.innerHTML = tasks.length === 0
                    ? '<div class="empty-state">No tasks</div>'
                    : tasks.map(renderTaskCard).join('');
            });

            // FLIP Animation: Animate from old to new positions
            if (animate && Object.keys(oldPositions).length > 0) {
                document.querySelectorAll('.task-card').forEach(card => {
                    const taskId = card.getAttribute('data-task-id');
                    if (taskId && oldPositions[taskId]) {
                        const oldPos = oldPositions[taskId];
                        const newPos = card.getBoundingClientRect();
                        const deltaY = oldPos.top - newPos.top;

                        if (Math.abs(deltaY) > 5) {
                            card.style.transform = `translateY(${deltaY}px)`;
                            card.style.transition = 'none';

                            requestAnimationFrame(() => {
                                card.style.transition = 'transform 0.4s cubic-bezier(0.2, 0, 0.2, 1)';
                                card.style.transform = 'translateY(0)';
                            });
                        }
                    }
                });
            }

            updateStats();
            
            // Re-apply search filter after rendering
            if (searchQuery) {
                applySearchFilter();
            }
        }

        function renderTaskCard(task) {
            const subtasks = task.subtasks || [];
            const subtasksDone = subtasks.filter(s => s.done).length;
            const subtasksTotal = subtasks.length;
            const progress = subtasksTotal > 0 ? Math.round((subtasksDone / subtasksTotal) * 100) : 0;
            const commentsCount = (task.comments || []).length;
            const isArchived = task.archived === true;

            // Review actions
            const reviewActions = task.status === 'review' ? `
                <div class="task-actions" onclick="event.stopPropagation()">
                    <button class="task-action-btn done" onclick="quickMoveTask('${task.id}', 'done')" title="Mark as Done">✓ Done</button>
                    <button class="task-action-btn backlog" onclick="quickMoveTask('${task.id}', 'backlog')" title="Move to Backlog">↩ Backlog</button>
                </div>
            ` : '';

            // Archive/Unarchive actions for done tasks
            const archiveActions = task.status === 'done' && !isArchived ? `
                <div class="task-actions" onclick="event.stopPropagation()">
                    <button class="task-action-btn archive" onclick="archiveTask('${task.id}')" title="Archive this task">📦 Archive</button>
                </div>
            ` : '';

            // Unarchive button for archived tasks
            const unarchiveActions = isArchived ? `
                <div class="task-actions" onclick="event.stopPropagation()">
                    <button class="task-action-btn unarchive" onclick="unarchiveTask('${task.id}')" title="Restore from archive">📤 Unarchive</button>
                </div>
            ` : '';

            // Archived badge
            const archivedBadge = isArchived ? `
                <span class="archived-badge">📦 Archived</span>
            ` : '';

            // Comment indicator
            const commentIndicator = commentsCount > 0 ? `
                <div class="task-comment-indicator" title="${commentsCount} comment${commentsCount > 1 ? 's' : ''}">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path>
                    </svg>
                    <span>${commentsCount}</span>
                </div>
            ` : '';
            
            // Processing indicator with timeout warning
            // ENHANCED: Show live status for ALL "In Progress" tasks
            const isInProgress = task.status === 'in_progress';
            const hasExplicitProcessing = task.processingStartedAt || task.processing;
            
            // Get the latest comment for live status display
            const latestComment = (task.comments || []).slice(-1)[0];
            const hasRecentActivity = latestComment && (Date.now() - new Date(latestComment.createdAt).getTime() < 30 * 60 * 1000); // 30 min
            
            // Show processing state for ALL in_progress tasks with recent activity
            const isProcessing = isInProgress && (hasExplicitProcessing || hasRecentActivity || task.comments?.length > 0);
            let processingIndicator = '';
            let processingClass = '';
            let liveStatusBanner = '';
            
            if (isInProgress) {
                // Always show live status for in_progress tasks
                if (hasExplicitProcessing && task.processingStartedAt) {
                    const startedAt = new Date(task.processingStartedAt);
                    const now = new Date();
                    const minutesElapsed = Math.floor((now - startedAt) / 60000);
                    const isTimeout = minutesElapsed >= 30;
                    
                    processingClass = isTimeout ? ' processing-timeout' : ' processing';
                    const timeText = minutesElapsed < 1 ? 'gerade gestartet' : 
                                     minutesElapsed === 1 ? '1 Min' : `${minutesElapsed} Min`;
                    
                    processingIndicator = `
                        <div class="processing-indicator${isTimeout ? ' timeout' : ''}" title="${task.isTemporary ? 'Cron job executing...' : 'Agent arbeitet an diesem Task...'}">
                            <div class="spinner"></div>
                            <span>${isTimeout ? '⚠️ ' : ''}In Bearbeitung seit <span class="processing-time${isTimeout ? ' timeout' : ''}" data-started-at="${task.processingStartedAt}">${timeText}</span></span>
                        </div>
                    `;
                } else if (hasRecentActivity) {
                    // Show recent activity as processing
                    processingClass = ' processing';
                    const minutesAgo = Math.floor((Date.now() - new Date(latestComment.createdAt).getTime()) / 60000);
                    const timeText = minutesAgo < 1 ? 'gerade eben' : minutesAgo === 1 ? 'vor 1 Min' : `vor ${minutesAgo} Min`;
                    processingIndicator = `
                        <div class="processing-indicator" title="Letzte Aktivität: ${timeText}">
                            <div class="spinner"></div>
                            <span>Aktiv (${timeText})</span>
                        </div>
                    `;
                } else {
                    // No recent activity but still in progress - waiting state
                    processingClass = ' processing-waiting';
                }
                
                // Live status banner showing latest comment preview
                if (latestComment) {
                    const commentText = latestComment.content || latestComment.text || '';
                    const preview = commentText.length > 80 ? commentText.substring(0, 80) + '...' : commentText;
                    const author = latestComment.author || 'Agent';
                    liveStatusBanner = `
                        <div class="live-status-banner" title="Letzter Status von ${author}">
                            <span class="live-status-author">${author}:</span>
                            <span class="live-status-text">${escapeHtml(preview)}</span>
                        </div>
                    `;
                }
            }
            // Note: Processing indicator only shown for in_progress tasks with live status
            // Tasks in review/done should NOT show processing indicator even if processingStartedAt exists

            return `
                <div class="task-card priority-${task.priority}${isArchived ? ' archived' : ''}${processingClass}" data-task-id="${task.id}"
                     draggable="${!isArchived}"
                     ondragstart="handleDragStart(event, '${task.id}')"
                     ondragend="handleDragEnd(event)"
                     onclick="openTaskDetail('${task.id}')">
                    <div class="task-title">
                        <span class="task-title-text">${task.title}</span>
                        ${archivedBadge}
                    </div>
                    ${processingIndicator}
                    ${liveStatusBanner}
                    <div class="task-description">${task.description}</div>
                    <div class="task-meta">
                        <div class="task-tags">
                            ${task.tags.map(tag => `<span class="task-tag ${tag}">${tag}</span>`).join('')}
                        </div>
                        ${commentIndicator}
                    </div>
                    ${subtasksTotal > 0 ? `
                        <div class="task-subtasks">
                            <div class="subtask-progress">
                                <span>${subtasksDone}/${subtasksTotal}</span>
                                <div class="progress-bar">
                                    <div class="progress-fill" style="width: ${progress}%"></div>
                                </div>
                                <span>${progress}%</span>
                            </div>
                        </div>
                    ` : ''}
                    ${reviewActions}
                    ${archiveActions}
                    ${unarchiveActions}
                    ${task.status === 'in_progress' && commentsCount > 0 ? `
                        <div class="thinking-section" onclick="event.stopPropagation()">
                            <button class="thinking-toggle" onclick="toggleThinkingPanel('${task.id}')">
                                💭 Activity Log <span class="thinking-badge">${hasRecentActivity ? 'Live' : commentsCount}</span>
                            </button>
                            <div class="thinking-panel" id="thinking-panel-${task.id}" style="display: ${hasRecentActivity ? 'block' : 'none'};">
                                <div class="thinking-panel-header">
                                    💭 Agent Activity Stream
                                </div>
                                <div id="thinking-content-${task.id}">
                                    ${renderActivityLog(task.comments || [], 'thinking-panel-' + task.id)}
                                </div>
                            </div>
                        </div>
                    ` : ''}
                </div>
            `;
        }
        
        function toggleThinkingPanel(taskId) {
            const panel = document.getElementById(`thinking-panel-${taskId}`);
            if (!panel) return;
            
            const isVisible = panel.style.display !== 'none';
            panel.style.display = isVisible ? 'none' : 'block';
            
            if (!isVisible) {
                // Start polling when panel is opened
                startThinkingPolling(taskId);
            } else {
                // Stop polling when panel is closed
                stopThinkingPolling();
            }
        }

        function quickMoveTask(taskId, newStatus) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (task) {
                const oldStatus = task.status;
                task.status = newStatus;
                // Set completedAt when moving to done
                if (newStatus === 'done') {
                    task.completedAt = new Date().toISOString();
                } else if (oldStatus === 'done') {
                    delete task.completedAt; // Remove if moving out of done
                }
                // Clear processing state when moving OUT of in_progress
                if (oldStatus === 'in_progress' && newStatus !== 'in_progress') {
                    task.processingStartedAt = null;
                    task.processing = null;
                }
                STATE.data.lastUpdated = new Date().toISOString();
                renderTasks();

                // AUTO-SAVE
                debouncedAutoSave(`Move "${task.title}" → ${newStatus}`);
            }
        }

        // === DRAG & DROP (Trello-style smooth) ===
        let draggedTaskId = null;
        let draggedElement = null;
        let dropTargetInfo = null;
        let lastDropTargetInfo = null;
        let dragOverThrottle = null;

        function handleDragStart(event, taskId) {
            draggedTaskId = taskId;
            draggedElement = event.target;

            // Small delay before adding dragging class for smoother pickup
            requestAnimationFrame(() => {
                event.target.classList.add('dragging');
            });

            event.dataTransfer.effectAllowed = 'move';
            event.dataTransfer.setData('text/plain', taskId);
        }

        function handleDragEnd(event) {
            event.target.classList.remove('dragging');

            // Clear all space indicators
            document.querySelectorAll('.task-card').forEach(card => {
                card.classList.remove('make-space-above', 'make-space-below');
            });
            document.querySelectorAll('.column-tasks').forEach(col => {
                col.classList.remove('drag-over');
            });
            document.querySelectorAll('.drop-indicator').forEach(el => {
                el.classList.remove('visible');
            });

            draggedTaskId = null;
            draggedElement = null;
            dropTargetInfo = null;
            lastDropTargetInfo = null;
        }

        function handleDragOver(event) {
            event.preventDefault();
            event.dataTransfer.dropEffect = 'move';

            // Throttle to reduce jank
            if (dragOverThrottle) return;
            dragOverThrottle = setTimeout(() => { dragOverThrottle = null; }, 50);

            const container = event.currentTarget;

            // Only add drag-over to the hovered container
            document.querySelectorAll('.column-tasks').forEach(col => {
                if (col !== container) col.classList.remove('drag-over');
            });
            container.classList.add('drag-over');

            // Find insert position based on mouse Y
            const cards = [...container.querySelectorAll('.task-card:not(.dragging)')];
            const mouseY = event.clientY;

            // Clear space classes from cards not in this container
            document.querySelectorAll('.column-tasks').forEach(col => {
                if (col !== container) {
                    col.querySelectorAll('.task-card').forEach(card => {
                        card.classList.remove('make-space-above', 'make-space-below');
                    });
                }
            });

            // Find which card we're hovering over/between
            let insertBeforeId = null;
            let insertIndex = cards.length;
            let targetCard = null;

            for (let i = 0; i < cards.length; i++) {
                const card = cards[i];
                const rect = card.getBoundingClientRect();
                const cardMiddle = rect.top + rect.height / 2;

                if (mouseY < cardMiddle) {
                    insertBeforeId = card.getAttribute('data-task-id');
                    insertIndex = i;
                    targetCard = card;
                    break;
                }
            }

            // Check if position changed
            const newDropInfo = JSON.stringify({ insertBeforeId, insertIndex, containerId: container.id });
            if (newDropInfo === JSON.stringify(lastDropTargetInfo)) return;
            lastDropTargetInfo = { insertBeforeId, insertIndex, containerId: container.id };

            // Clear all space classes in this container first
            cards.forEach(card => {
                card.classList.remove('make-space-above', 'make-space-below');
            });

            // Add space above the target card (Trello-style gap opening)
            if (targetCard) {
                targetCard.classList.add('make-space-above');
            }

            dropTargetInfo = { insertBeforeId, insertIndex };
        }

        function handleDragLeave(event) {
            // Only remove if actually leaving the container (not entering a child)
            const rect = event.currentTarget.getBoundingClientRect();
            const x = event.clientX;
            const y = event.clientY;

            if (x < rect.left || x > rect.right || y < rect.top || y > rect.bottom) {
                event.currentTarget.classList.remove('drag-over');
                event.currentTarget.querySelectorAll('.task-card').forEach(card => {
                    card.classList.remove('make-space-above', 'make-space-below');
                });
            }
        }

        function handleDrop(event, newStatus) {
            event.preventDefault();

            const container = event.currentTarget;
            container.classList.remove('drag-over');

            // Clear all spacing classes
            document.querySelectorAll('.task-card').forEach(card => {
                card.classList.remove('make-space-above', 'make-space-below');
            });

            if (!draggedTaskId || !STATE.user) return;

            const task = STATE.data.tasks.find(t => t.id === draggedTaskId);
            if (!task) return;

            const oldStatus = task.status;
            const statusChanged = task.status !== newStatus;
            task.status = newStatus;

            // Set completedAt when moving to done
            if (newStatus === 'done') {
                task.completedAt = new Date().toISOString();
            } else if (oldStatus === 'done') {
                delete task.completedAt;
            }
            
            // Clear processing state when moving OUT of in_progress
            if (oldStatus === 'in_progress' && newStatus !== 'in_progress') {
                task.processingStartedAt = null;
                task.processing = null;
            }

            // Calculate new sortOrder based on drop position
            const priorityOrder = { high: 0, medium: 1, low: 2 };
            let tasksInColumn = STATE.data.tasks
                .filter(t => t.status === newStatus && t.id !== task.id)
                .sort((a, b) => {
                    const prioA = priorityOrder[a.priority] ?? 1;
                    const prioB = priorityOrder[b.priority] ?? 1;
                    if (prioA !== prioB) return prioA - prioB;
                    return (a.sortOrder ?? 999999) - (b.sortOrder ?? 999999);
                });

            // Find insert position
            let insertIdx = tasksInColumn.length;
            if (dropTargetInfo?.insertBeforeId) {
                const targetIdx = tasksInColumn.findIndex(t => t.id === dropTargetInfo.insertBeforeId);
                if (targetIdx >= 0) insertIdx = targetIdx;
            }

            // Insert task at position
            tasksInColumn.splice(insertIdx, 0, task);

            // Recalculate sortOrder for all tasks in this column (within same priority groups)
            let currentPriority = null;
            let orderCounter = 0;
            tasksInColumn.forEach(t => {
                if (t.priority !== currentPriority) {
                    currentPriority = t.priority;
                    orderCounter = 0;
                }
                t.sortOrder = orderCounter++;
            });

            STATE.data.lastUpdated = new Date().toISOString();

            // Add activity if status changed
            if (statusChanged) {
                STATE.data.activities = STATE.data.activities || [];
                STATE.data.activities.unshift({
                    type: 'moved',
                    actor: STATE.user?.login || 'User',
                    task: task.title,
                    from: oldStatus,
                    to: newStatus,
                    time: 'just now'
                });
                renderActivity();
                
                // AUTO-EXTRACT LEARNINGS when moved to review
                if (newStatus === 'review' && task.comments && task.comments.length > 0) {
                    autoExtractLearningsForTask(task);
                }
            }

            // Optimistic UI: Immediately re-render affected columns
            // Use requestAnimationFrame to ensure DOM is ready after drag operation
            requestAnimationFrame(() => {
                renderTasksSmooth(oldStatus, newStatus, task.id);
            });

            // AUTO-SAVE (async, doesn't block UI)
            const action = statusChanged
                ? `Move "${task.title}" → ${newStatus}`
                : `Reorder "${task.title}"`;
            debouncedAutoSave(action);

            dropTargetInfo = null;
            lastDropTargetInfo = null;
        }

        // Smooth render that only animates affected columns
        function renderTasksSmooth(oldStatus, newStatus, movedTaskId) {
            // Always render both columns to ensure consistency
            const affectedColumns = oldStatus === newStatus
                ? [newStatus]
                : [oldStatus, newStatus];
            
            // First, remove any lingering dragged elements to prevent duplicates
            document.querySelectorAll('.task-card.dragging').forEach(el => el.remove());

            const priorityOrder = { high: 0, medium: 1, low: 2 };
            const data = STATE.data || FALLBACK_DATA;

            // Capture old positions for FLIP animation
            const oldPositions = {};
            affectedColumns.forEach(status => {
                const container = document.getElementById(`tasks-${status}`);
                container.querySelectorAll('.task-card').forEach(card => {
                    const taskId = card.getAttribute('data-task-id');
                    if (taskId) {
                        oldPositions[taskId] = card.getBoundingClientRect();
                    }
                });
            });

            // Re-render only affected columns
            affectedColumns.forEach(status => {
                const container = document.getElementById(`tasks-${status}`);
                let tasks = data.tasks.filter(t => t.status === status && !t.isTemplate && t.status !== 'scheduled');
                
                // Filter out archived tasks (same as renderTasks)
                if (!(showArchivedInSearch && searchQuery)) {
                    tasks = tasks.filter(t => !t.archived);
                }

                // Apply project filter
                if (currentFilter !== 'all') {
                    tasks = tasks.filter(t => t.project === currentFilter || (t.tags && t.tags.includes(currentFilter)));
                }

                // Auto-Sort helper (same as renderTasks)
                function getLastActivityTime(task) {
                    if (task.lastExecutedAt) return new Date(task.lastExecutedAt).getTime();
                    if (task.updatedAt) return new Date(task.updatedAt).getTime();
                    if (task.createdAt) return new Date(task.createdAt).getTime();
                    return 0;
                }
                
                // Sort: Done column by completedAt (newest first), others by priority + last activity
                if (status === 'done') {
                    tasks.sort((a, b) => {
                        const dateA = a.completedAt ? new Date(a.completedAt).getTime() : 0;
                        const dateB = b.completedAt ? new Date(b.completedAt).getTime() : 0;
                        return dateB - dateA;
                    });
                } else {
                    tasks.sort((a, b) => {
                        const prioA = priorityOrder[a.priority] ?? 1;
                        const prioB = priorityOrder[b.priority] ?? 1;
                        if (prioA !== prioB) return prioA - prioB;
                        // Sort by last activity (newest first)
                        const timeA = getLastActivityTime(a);
                        const timeB = getLastActivityTime(b);
                        return timeB - timeA;
                    });
                }

                // Update count
                const count = document.getElementById(`count-${status}`);
                count.textContent = tasks.length;

                // Disable transitions during DOM update
                container.classList.add('no-transition');
                container.innerHTML = tasks.length === 0
                    ? '<div class="empty-state">No tasks</div>'
                    : tasks.map(renderTaskCard).join('');

                // Force reflow
                container.offsetHeight;
                container.classList.remove('no-transition');
            });

            // FLIP animation for smooth movement
            requestAnimationFrame(() => {
                affectedColumns.forEach(status => {
                    const container = document.getElementById(`tasks-${status}`);
                    container.querySelectorAll('.task-card').forEach(card => {
                        const taskId = card.getAttribute('data-task-id');
                        if (taskId && oldPositions[taskId]) {
                            const oldPos = oldPositions[taskId];
                            const newPos = card.getBoundingClientRect();
                            // Only animate Y-axis (vertical) - no horizontal movement
                            const deltaY = oldPos.top - newPos.top;

                            if (Math.abs(deltaY) > 5) {
                                card.style.transform = `translateY(${deltaY}px)`;
                                card.style.transition = 'none';

                                requestAnimationFrame(() => {
                                    card.style.transition = 'transform 0.25s cubic-bezier(0.2, 0, 0.2, 1)';
                                    card.style.transform = 'translateY(0)';
                                });
                            }
                        } else if (taskId === movedTaskId) {
                            // New card entering - just fade in, no scale
                            card.style.opacity = '0';
                            requestAnimationFrame(() => {
                                card.style.transition = 'opacity 0.2s ease';
                                card.style.opacity = '1';
                            });
                        }
                    });
                });
            });

            updateStats();
        }

        // === DEBOUNCE UTILITY ===
        function debounce(fn, delay) {
            let timeoutId;
            return function(...args) {
                clearTimeout(timeoutId);
                timeoutId = setTimeout(() => fn.apply(this, args), delay);
            };
        }

        // === AUTO-SAVE FUNKTION ===
        async function autoSave(action) {
            if (!STATE.token || !STATE.user) {
                showToast('warning', 'Not logged in - changes not saved');
                markAsChanged();
                return;
            }

            const commitMessage = `${action} (via Mission Control)`;
            showToast('info', '💾 Saving...');

            const success = await saveTasksToGitHub(commitMessage);
            if (!success) {
                markAsChanged(); // Show "unsaved changes" if failed
            }
        }

        // Debounced version for non-critical saves (2 second delay)
        // Use this for edits, moves, renames - NOT for deletes
        const debouncedAutoSave = debounce(autoSave, 2000);

        function renderActivity() {
            const container = document.getElementById('activity-list');
            const data = STATE.data || FALLBACK_DATA;
            const activities = data.activities || FALLBACK_DATA.activities;
            container.innerHTML = activities.map(a => `
                <div class="activity-item">
                    <div class="activity-dot ${a.type}"></div>
                    <div class="activity-content">
                        <span class="activity-actor">${a.actor}</span>
                        <span class="activity-action">${getActionText(a)}</span>
                        <span class="activity-task">${a.task}</span>
                        <div class="activity-time">${a.time}</div>
                    </div>
                </div>
            `).join('');
        }

        function getActionText(activity) {
            switch(activity.type) {
                case 'created': return ' created ';
                case 'moved': return ` moved to ${activity.to} `;
                case 'completed': return ' completed ';
                case 'deleted': return ' deleted ';
                case 'archive': return ' archived ';
                case 'unarchive': return ' unarchived ';
                default: return ' updated ';
            }
        }

        // Add activity to the activity feed
        function addActivity(text, type = 'updated') {
            STATE.data.activities = STATE.data.activities || [];
            
            // Parse the text to extract task name (format: "📦 Archived: Task Name" or similar)
            const taskMatch = text.match(/:\s*(.+)$/) || text.match(/Archived\s+\d+\s+tasks?/);
            const taskName = taskMatch ? taskMatch[1] || taskMatch[0] : text;
            
            STATE.data.activities.unshift({
                type: type,
                actor: STATE.user?.login || 'User',
                task: taskName,
                time: 'just now'
            });
            
            renderActivity();
        }

        function renderFilters() {
            const container = document.getElementById('filters');
            const data = STATE.data || FALLBACK_DATA;
            const projects = data.projects || FALLBACK_DATA.projects;
            const projectButtons = projects.map(p =>
                `<button class="filter-btn" data-filter="${p.id}" onclick="filterByProject('${p.id}')">${p.icon} ${p.name}</button>`
            ).join('');
            container.innerHTML = `
                <button class="filter-btn active" data-filter="all" onclick="filterByProject('all')">All projects</button>
                ${projectButtons}
            `;
        }

        let currentFilter = 'all';
        let searchQuery = '';
        let showArchivedInSearch = false;

        // === ARCHIVE FUNCTIONS ===
        function archiveTask(taskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (task) {
                task.archived = true;
                task.archivedAt = new Date().toISOString();
                addActivity(`📦 Archived: ${task.title}`, 'archive');
                renderTasks();
                saveToGitHub();
            }
        }

        function unarchiveTask(taskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (task) {
                delete task.archived;
                delete task.archivedAt;
                // Move back to done or backlog
                task.status = 'done';
                addActivity(`📤 Unarchived: ${task.title}`, 'unarchive');
                renderTasks();
                saveToGitHub();
            }
        }

        function archiveAllDone() {
            const doneTasks = STATE.data.tasks.filter(t => t.status === 'done' && !t.archived);
            if (doneTasks.length === 0) {
                showToast('No tasks to archive', 'info');
                return;
            }
            
            const count = doneTasks.length;
            doneTasks.forEach(task => {
                task.archived = true;
                task.archivedAt = new Date().toISOString();
            });
            
            addActivity(`📦 Archived ${count} task${count > 1 ? 's' : ''} from Done`, 'archive');
            renderTasks();
            debouncedAutoSave(`Archive ${count} task${count > 1 ? 's' : ''}`);
            showToast(`Archived ${count} task${count > 1 ? 's' : ''}`, 'success');
            
            // Check if we need to move old tasks to archive files
            checkAndMoveOldArchivedTasks();
        }
        
        // === TASK 6: ARCHIV-STRATEGIE ===
        let archivedTasksLoaded = false;
        let archiveIndex = null;
        
        async function checkAndMoveOldArchivedTasks() {
            const now = new Date();
            const cutoffDate = new Date(now.getTime() - (90 * 24 * 60 * 60 * 1000)); // 90 days ago
            
            const oldArchivedTasks = STATE.data.tasks.filter(t => 
                t.archived && 
                t.archivedAt && 
                new Date(t.archivedAt) < cutoffDate
            );
            
            if (oldArchivedTasks.length === 0) return;
            
            // Group by month
            const byMonth = {};
            oldArchivedTasks.forEach(task => {
                const date = new Date(task.archivedAt);
                const key = `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}`;
                if (!byMonth[key]) byMonth[key] = [];
                byMonth[key].push(task);
            });
            
            console.log(`Moving ${oldArchivedTasks.length} old archived tasks to archive files`);
            
            // For now, just mark them as offloaded (actual file operations would need backend)
            oldArchivedTasks.forEach(task => {
                task.offloadedToArchive = true;
            });
            
            // Update archive index
            await updateArchiveIndex(byMonth);
        }
        
        async function updateArchiveIndex(byMonth) {
            if (!archiveIndex) {
                archiveIndex = { archives: {}, lastUpdated: null };
            }
            
            Object.keys(byMonth).forEach(monthKey => {
                if (!archiveIndex.archives[monthKey]) {
                    archiveIndex.archives[monthKey] = { count: 0, tasks: [] };
                }
                archiveIndex.archives[monthKey].count += byMonth[monthKey].length;
                archiveIndex.archives[monthKey].tasks.push(...byMonth[monthKey].map(t => ({
                    id: t.id,
                    title: t.title,
                    archivedAt: t.archivedAt
                })));
            });
            
            archiveIndex.lastUpdated = new Date().toISOString();
        }
        
        async function loadArchivedTasks() {
            if (archivedTasksLoaded) return;
            
            showToast('info', 'Loading archived tasks...');
            
            try {
                // Load archive index from GitHub
                const token = STATE.token || localStorage.getItem('gh_token');
                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/archive/archive-index.json`,
                    { headers: { 'Authorization': `token ${token}` } }
                );
                
                if (response.ok) {
                    const data = await response.json();
                    archiveIndex = JSON.parse(atob(data.content));
                    archivedTasksLoaded = true;
                    showToast('success', `Loaded archive index`);
                }
            } catch (e) {
                console.log('No archive index found or error:', e);
            }
        }
        
        function exportArchivedTasksCSV() {
            const archivedTasks = STATE.data.tasks.filter(t => t.archived);
            
            if (archivedTasks.length === 0) {
                showToast('info', 'No archived tasks to export');
                return;
            }
            
            // CSV Header
            const headers = ['ID', 'Title', 'Description', 'Status', 'Priority', 'Project', 'Tags', 'Created', 'Completed', 'Archived'];
            
            // CSV Rows
            const rows = archivedTasks.map(task => [
                task.id,
                `"${(task.title || '').replace(/"/g, '""')}"`,
                `"${(task.description || '').replace(/"/g, '""').replace(/\n/g, ' ')}"`,
                task.status,
                task.priority,
                task.project || '',
                (task.tags || []).join(';'),
                task.createdAt || '',
                task.completedAt || '',
                task.archivedAt || ''
            ]);
            
            const csv = [headers.join(','), ...rows.map(r => r.join(','))].join('\n');
            
            // Download
            const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
            const link = document.createElement('a');
            link.href = URL.createObjectURL(blob);
            link.download = `archived-tasks-${new Date().toISOString().slice(0, 10)}.csv`;
            link.click();
            
            showToast('success', `Exported ${archivedTasks.length} archived tasks to CSV`);
        }
        
        function showArchiveView() {
            // Load archived tasks if not already loaded
            loadArchivedTasks();
            
            const archivedTasks = STATE.data.tasks.filter(t => t.archived);
            
            const dialog = document.createElement('div');
            dialog.className = 'modal-overlay visible';
            dialog.id = 'archive-view-dialog';
            dialog.innerHTML = `
                <div class="modal" style="max-width: 700px; max-height: 80vh;">
                    <div class="modal-header">
                        <h2 class="modal-title">📦 Archive (${archivedTasks.length} tasks)</h2>
                        <button class="modal-close" onclick="closeArchiveView()">&times;</button>
                    </div>
                    <div class="modal-body" style="overflow-y: auto; max-height: 50vh;">
                        ${archivedTasks.length === 0 ? '<div class="empty-state">No archived tasks</div>' : 
                          archivedTasks.map(task => `
                            <div style="padding: 0.75rem; background: var(--bg-secondary); border-radius: 6px; margin-bottom: 0.5rem; display: flex; justify-content: space-between; align-items: center;">
                                <div>
                                    <strong>${task.title}</strong>
                                    <div style="font-size: 0.8rem; color: var(--text-secondary);">
                                        Archived: ${new Date(task.archivedAt).toLocaleDateString()}
                                    </div>
                                </div>
                                <button class="btn btn-secondary btn-small" onclick="unarchiveTask('${task.id}'); closeArchiveView();">
                                    📤 Restore
                                </button>
                            </div>
                          `).join('')
                        }
                    </div>
                    <div class="modal-footer">
                        <button class="btn btn-secondary" onclick="exportArchivedTasksCSV()">📥 Export CSV</button>
                        <button class="btn btn-primary" onclick="closeArchiveView()">Close</button>
                    </div>
                </div>
            `;
            document.body.appendChild(dialog);
        }
        
        function closeArchiveView() {
            const dialog = document.getElementById('archive-view-dialog');
            if (dialog) dialog.remove();
        }

        function toggleArchiveSearch(enabled) {
            showArchivedInSearch = enabled;
            renderTasks();
            if (searchQuery) {
                applySearchFilter();
            }
        }

        function handleSearch(query) {
            const searchInput = document.getElementById('search-input');
            const clearBtn = document.querySelector('.search-clear');
            
            // Route to skills search if on skills view
            if (STATE.currentView === 'skills') {
                STATE.skillsSearchQuery = query.trim();
                renderSkillsTab();
                
                // Toggle clear button visibility
                if (clearBtn) {
                    clearBtn.style.display = query.length > 0 ? 'block' : 'none';
                }
                return;
            }
            
            // Default: Tasks search
            searchQuery = query.toLowerCase().trim();
            STATE.searchQuery = searchQuery; // Store in STATE for skill filtering
            
            // Re-render tasks if archive search is enabled (to show/hide archived tasks)
            if (showArchivedInSearch) {
                renderTasks();
            }
            
            applySearchFilter();
            renderCrons(); // Also filter cron jobs
            renderSkills(); // Also filter skills
            
            // Keep expanded when has content
            if (searchInput) {
                searchInput.classList.toggle('expanded', query.length > 0);
            }
            
            // Toggle clear button visibility
            if (clearBtn) {
                clearBtn.style.display = query.length > 0 ? 'block' : 'none';
            }
        }

        function applySearchFilter() {
            const cards = document.querySelectorAll('.task-card');
            const data = STATE.data || FALLBACK_DATA;
            
            cards.forEach(card => {
                const taskId = card.getAttribute('data-task-id');
                const task = data.tasks.find(t => t.id === taskId);
                
                if (!task || !searchQuery) {
                    card.classList.remove('search-dimmed');
                    return;
                }
                
                // Search in title, description, tags, and comments
                const titleMatch = task.title.toLowerCase().includes(searchQuery);
                const descMatch = task.description.toLowerCase().includes(searchQuery);
                const tagMatch = task.tags.some(tag => tag.toLowerCase().includes(searchQuery));
                const commentMatch = task.comments && task.comments.some(c => 
                    c.text.toLowerCase().includes(searchQuery) || 
                    c.author.toLowerCase().includes(searchQuery)
                );
                
                if (titleMatch || descMatch || tagMatch || commentMatch) {
                    card.classList.remove('search-dimmed');
                } else {
                    card.classList.add('search-dimmed');
                }
            });
            
            // Update search result count
            const matchCount = document.querySelectorAll('.task-card:not(.search-dimmed)').length;
            const totalCount = cards.length;
            const searchInfo = document.getElementById('search-info');
            if (searchInfo) {
                if (searchQuery) {
                    searchInfo.textContent = `${matchCount}/${totalCount}`;
                    searchInfo.style.display = 'inline';
                } else {
                    searchInfo.style.display = 'none';
                }
            }
        }

        function clearSearch() {
            const searchInput = document.getElementById('search-input');
            const clearBtn = document.querySelector('.search-clear');
            
            if (searchInput) {
                searchInput.value = '';
                searchInput.classList.remove('expanded');
                searchInput.blur();
            }
            
            // Hide clear button
            if (clearBtn) {
                clearBtn.style.display = 'none';
            }
            
            // Route to skills clear if on skills view
            if (STATE.currentView === 'skills') {
                STATE.skillsSearchQuery = '';
                renderSkillsTab();
                return;
            }
            
            // Default: Clear tasks search
            searchQuery = '';
            STATE.searchQuery = ''; // Clear STATE too
            
            // Re-render to hide archived tasks when search is cleared
            if (showArchivedInSearch) {
                renderTasks();
            }
            
            applySearchFilter();
            renderCrons(); // Also clear cron filter
            renderSkills(); // Also clear skills filter
        }

        function filterByProject(projectId) {
            currentFilter = projectId;

            // Update active state
            document.querySelectorAll('.filter-btn').forEach(btn => {
                btn.classList.toggle('active', btn.dataset.filter === projectId);
            });

            renderTasks();
            renderCrons();
        }

        function updateStats() {
            const data = STATE.data || FALLBACK_DATA;
            // Exclude archived tasks and templates from stats
            const activeTasks = data.tasks.filter(t => !t.archived && !t.isTemplate);
            const total = activeTasks.length;
            const inProgress = activeTasks.filter(t => t.status === 'in_progress').length;
            const review = activeTasks.filter(t => t.status === 'review').length;
            const completion = total > 0 ? Math.round((review / total) * 100) : 0;

            document.getElementById('stat-total').textContent = total;
            document.getElementById('stat-progress').textContent = inProgress;
            document.getElementById('stat-week').textContent = review;
            document.getElementById('stat-completion').textContent = completion + '%';
        }

        // === TASK EDITING ===
        let currentEditingTaskId = null;
        let currentTaskTags = [];

        // === CRON TAG FUNCTIONS ===
        let currentCronTags = [];

        function renderCronTagChips() {
            const container = document.getElementById('cron-tags-chips');
            if (!container) return;

            if (currentCronTags.length === 0) {
                container.innerHTML = '<span style="color: var(--text-secondary); font-size: 0.875rem;">No tags</span>';
                return;
            }

            container.innerHTML = currentCronTags.map(tag => `
                <span class="tag-chip">
                    ${tag}
                    <span class="tag-remove" onclick="removeCronTag('${tag}')" title="Remove">✕</span>
                </span>
            `).join('');
        }

        function addCronTag() {
            const input = document.getElementById('new-cron-tag-input');
            const tag = input.value.trim().toLowerCase();
            if (!tag) return;

            if (!currentCronTags.includes(tag)) {
                currentCronTags.push(tag);
                renderCronTagChips();
            }
            input.value = '';
        }

        function removeCronTag(tag) {
            currentCronTags = currentCronTags.filter(t => t !== tag);
            renderCronTagChips();
        }

        // === TAG FUNCTIONS ===
        function renderTagChips() {
            const container = document.getElementById('tags-chips');
            if (!container) return;

            if (currentTaskTags.length === 0) {
                container.innerHTML = '<span style="color: var(--text-secondary); font-size: 0.875rem;">No tags</span>';
                return;
            }

            container.innerHTML = currentTaskTags.map(tag => `
                <span class="tag-chip">
                    ${tag}
                    <span class="tag-remove" onclick="removeTag('${tag}')" title="Remove">✕</span>
                </span>
            `).join('');
        }

        function addTag() {
            const input = document.getElementById('new-tag-input');
            const tag = input.value.trim().toLowerCase();
            if (!tag) return;

            if (!currentTaskTags.includes(tag)) {
                currentTaskTags.push(tag);
                renderTagChips();
            }
            input.value = '';
        }

        function removeTag(tag) {
            currentTaskTags = currentTaskTags.filter(t => t !== tag);
            renderTagChips();
        }

        function openTaskDetail(taskId) {
            if (!STATE.user) {
                showToast('error', 'Login to edit tasks');
                return;
            }

            const data = STATE.data || FALLBACK_DATA;
            const task = data.tasks.find(t => t.id === taskId);

            if (!task) {
                showToast('error', 'Task not found');
                return;
            }

            currentEditingTaskId = taskId;
            isEditingTemplate = task.isTemplate === true;

            // Populate modal
            document.getElementById('task-modal-title').textContent = task.isTemplate ? '📑 Edit Template' : 'Edit Task';
            document.getElementById('task-title').value = task.title;
            document.getElementById('task-description').value = task.description;
            document.getElementById('task-status').value = task.isTemplate ? (task.baseStatus || 'backlog') : task.status;
            document.getElementById('task-priority').value = task.priority;
            document.getElementById('task-project').value = task.project;
            document.getElementById('btn-delete-task').style.display = 'block';
            
            // Show/hide "As Cron" button based on task type
            const asCronBtn = document.getElementById('btn-task-to-cron');
            if (asCronBtn) {
                asCronBtn.style.display = task.isTemplate ? 'none' : 'inline-flex';
            }

            // Render tags as chips
            currentTaskTags = [...(task.tags || [])];
            renderTagChips();

            // Render subtasks
            renderSubtasks(task);

            // Render comments
            renderComments(task);
            
            // Render learnings (only visible in review status)
            renderLearnings(task);

            document.getElementById('task-modal').classList.add('visible');
        }

        function renderSubtasks(task) {
            const container = document.getElementById('subtasks-list');
            if (!task.subtasks || task.subtasks.length === 0) {
                container.innerHTML = '<div style="color: var(--text-secondary); font-size: 0.875rem;">No subtasks yet</div>';
                return;
            }
            container.innerHTML = task.subtasks.map(sub => `
                <div class="subtask-item">
                    <input type="checkbox" ${sub.done ? 'checked' : ''} onchange="toggleSubtask('${task.id}', '${sub.id}')">
                    <span class="subtask-title ${sub.done ? 'done' : ''}"
                          onclick="startEditSubtask('${task.id}', '${sub.id}')"
                          title="Click to edit"
                          style="cursor: pointer;">${sub.title}</span>
                    <button class="subtask-delete" onclick="deleteSubtask('${task.id}', '${sub.id}')" title="Delete">✕</button>
                </div>
            `).join('');
        }

        function startEditSubtask(taskId, subtaskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task) return;
            const subtask = task.subtasks.find(s => s.id === subtaskId);
            if (!subtask) return;

            // Replace span with input
            const container = document.getElementById('subtasks-list');
            const items = container.querySelectorAll('.subtask-item');
            items.forEach(item => {
                const span = item.querySelector('.subtask-title');
                if (span && span.textContent === subtask.title) {
                    const input = document.createElement('input');
                    input.type = 'text';
                    input.value = subtask.title;
                    input.className = 'subtask-edit-input';
                    input.style.cssText = 'flex: 1; padding: 4px 8px; border: 1px solid var(--accent); border-radius: 4px; background: var(--bg-secondary); color: var(--text-primary);';

                    input.onblur = () => saveSubtaskEdit(taskId, subtaskId, input.value);
                    input.onkeydown = (e) => {
                        if (e.key === 'Enter') {
                            e.preventDefault();
                            saveSubtaskEdit(taskId, subtaskId, input.value);
                        }
                        if (e.key === 'Escape') {
                            renderSubtasks(task);
                        }
                    };

                    span.replaceWith(input);
                    input.focus();
                    input.select();
                }
            });
        }

        function saveSubtaskEdit(taskId, subtaskId, newTitle) {
            newTitle = newTitle.trim();
            if (!newTitle) return;

            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task) return;
            const subtask = task.subtasks.find(s => s.id === subtaskId);
            if (!subtask) return;

            if (subtask.title !== newTitle) {
                const oldTitle = subtask.title;
                subtask.title = newTitle;
                renderSubtasks(task);
                // AUTO-SAVE
                debouncedAutoSave(`Rename subtask "${oldTitle}" → "${newTitle}"`);
            } else {
                renderSubtasks(task);
            }
        }

        function renderComments(task) {
            const container = document.getElementById('comments-list');
            const comments = task.comments || [];
            if (comments.length === 0) {
                container.innerHTML = '<div style="color: var(--text-secondary); font-size: 0.875rem;">No comments yet</div>';
                return;
            }
            container.innerHTML = comments.map((c, idx) => `
                <div class="comment-item" data-comment-idx="${idx}">
                    <div class="comment-header">
                        <span class="comment-author">${c.author}</span>
                        <span class="comment-time">${formatTimeAgo(c.createdAt)}</span>
                        <span class="comment-actions">
                            <button class="comment-action-btn" onclick="editComment('${task.id}', ${idx})" title="Edit">✏️</button>
                            <button class="comment-action-btn" onclick="deleteComment('${task.id}', ${idx})" title="Delete">🗑️</button>
                        </span>
                    </div>
                    <div class="comment-text" id="comment-text-${idx}">${renderMarkdown(c.text)}</div>
                </div>
            `).join('');
        }

        function editComment(taskId, commentIdx) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task || !task.comments || !task.comments[commentIdx]) return;

            const comment = task.comments[commentIdx];
            const textEl = document.getElementById(`comment-text-${commentIdx}`);
            if (!textEl) return;

            const textarea = document.createElement('textarea');
            textarea.value = comment.text;
            textarea.className = 'comment-edit-textarea';
            textarea.style.cssText = 'width: 100%; min-height: 60px; padding: 8px; border: 1px solid var(--accent); border-radius: 4px; background: var(--bg-secondary); color: var(--text-primary); resize: vertical;';

            const saveBtn = document.createElement('button');
            saveBtn.textContent = 'Save';
            saveBtn.className = 'btn btn-primary btn-small';
            saveBtn.style.marginTop = '8px';
            saveBtn.onclick = () => saveCommentEdit(taskId, commentIdx, textarea.value);

            const cancelBtn = document.createElement('button');
            cancelBtn.textContent = 'Cancel';
            cancelBtn.className = 'btn btn-secondary btn-small';
            cancelBtn.style.cssText = 'margin-top: 8px; margin-left: 8px;';
            cancelBtn.onclick = () => renderComments(task);

            textEl.innerHTML = '';
            textEl.appendChild(textarea);
            textEl.appendChild(saveBtn);
            textEl.appendChild(cancelBtn);
            textarea.focus();
        }

        function saveCommentEdit(taskId, commentIdx, newText) {
            newText = newText.trim();
            if (!newText) return;

            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task || !task.comments || !task.comments[commentIdx]) return;

            const oldText = task.comments[commentIdx].text;
            if (oldText !== newText) {
                task.comments[commentIdx].text = newText;
                task.comments[commentIdx].editedAt = new Date().toISOString();
                renderComments(task);
                debouncedAutoSave(`Edit comment on "${task.title}"`);
            } else {
                renderComments(task);
            }
        }

        function deleteComment(taskId, commentIdx) {
            if (!confirm('Delete this comment?')) return;

            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task || !task.comments) return;

            task.comments.splice(commentIdx, 1);
            renderComments(task);
            autoSave(`Delete comment from "${task.title}"`);
        }

        function formatTimeAgo(dateString) {
            const date = new Date(dateString);
            const now = new Date();
            const diffMs = now - date;
            const diffMin = Math.floor(diffMs / 60000);
            const diffHour = Math.floor(diffMs / 3600000);
            const diffDay = Math.floor(diffMs / 86400000);

            if (diffMin < 1) return 'just now';
            if (diffMin < 60) return diffMin + ' min ago';
            if (diffHour < 24) return diffHour + ' hours ago';
            return diffDay + ' days ago';
        }
        
        // =====================================================
        // SELF-LEARNING FUNCTIONS
        // =====================================================
        
        function renderLearnings(task) {
            const container = document.getElementById('learnings-list');
            const section = document.getElementById('learnings-section');
            
            // Only show for review status
            if (task.status !== 'review') {
                section.style.display = 'none';
                return;
            }
            
            section.style.display = 'block';
            
            const learnings = task.learnings || [];
            if (learnings.length === 0) {
                container.innerHTML = `
                    <div class="learnings-empty">
                        No learnings extracted yet. Click "Extract from Comments" to analyze this task.
                    </div>
                `;
                return;
            }
            
            container.innerHTML = learnings.map((l, idx) => `
                <div class="learning-item ${l.status || 'pending'}">
                    <div class="learning-category">
                        <span class="learning-category-badge ${l.category || 'fact'}">${l.category || 'fact'}</span>
                        ${l.status === 'accepted' ? '<span style="color: var(--accent-green); font-size: 0.75rem;">✓ Saved</span>' : ''}
                        ${l.status === 'rejected' ? '<span style="color: var(--accent-red); font-size: 0.75rem;">✕ Rejected</span>' : ''}
                    </div>
                    <div class="learning-text">${escapeHtml(l.text)}</div>
                    ${l.tags && l.tags.length > 0 ? `
                        <div class="learning-tags">
                            ${l.tags.map(t => `<span class="learning-tag">#${t}</span>`).join('')}
                        </div>
                    ` : ''}
                    ${l.status !== 'accepted' && l.status !== 'rejected' ? `
                        <div class="learning-actions">
                            <button class="learning-action-btn accept" onclick="acceptLearning('${task.id}', ${idx})">✓ Accept</button>
                            <button class="learning-action-btn edit" onclick="editLearning('${task.id}', ${idx})">✏️ Edit</button>
                            <button class="learning-action-btn reject" onclick="rejectLearning('${task.id}', ${idx})">✕ Reject</button>
                        </div>
                    ` : ''}
                </div>
            `).join('');
        }
        
        async function extractLearnings() {
            if (!currentEditingTaskId) return;
            
            const task = STATE.data.tasks.find(t => t.id === currentEditingTaskId);
            if (!task) return;
            
            showToast('info', 'Analyzing task...');
            
            try {
                const learnings = await extractLearningsFromTask(task);
                
                if (!task.learnings) task.learnings = [];
                
                // Add new learnings (don't duplicate)
                for (const learning of learnings) {
                    const exists = task.learnings.some(l => l.text === learning.text);
                    if (!exists) {
                        task.learnings.push({
                            ...learning,
                            id: `learn_${Date.now()}_${Math.random().toString(36).substr(2, 5)}`,
                            status: 'pending',
                            createdAt: new Date().toISOString()
                        });
                    }
                }
                
                renderLearnings(task);
                showToast('success', `Found ${learnings.length} potential learnings`);
                
            } catch (error) {
                console.error('Error extracting learnings:', error);
                showToast('error', 'Failed to extract learnings');
            }
        }
        
        // Auto-extract learnings silently when task moves to review
        async function autoExtractLearningsForTask(task) {
            if (!task || !task.comments || task.comments.length === 0) return;
            
            // Don't re-extract if learnings already exist
            if (task.learnings && task.learnings.length > 0) return;
            
            try {
                console.log('Auto-extracting learnings for:', task.title);
                const learnings = await extractLearningsFromTask(task);
                
                if (learnings.length === 0) {
                    console.log('No learnings found for:', task.title);
                    return;
                }
                
                if (!task.learnings) task.learnings = [];
                
                for (const learning of learnings) {
                    const exists = task.learnings.some(l => l.text === learning.text);
                    if (!exists) {
                        task.learnings.push({
                            ...learning,
                            id: `learn_${Date.now()}_${Math.random().toString(36).substr(2, 5)}`,
                            status: 'pending',
                            createdAt: new Date().toISOString()
                        });
                    }
                }
                
                console.log(`Auto-extracted ${learnings.length} learnings for: ${task.title}`);
                showToast('info', `🧠 ${learnings.length} learnings extracted`);
                
            } catch (error) {
                console.error('Auto-extract learnings failed:', error);
            }
        }
        
        async function extractLearningsFromTask(task) {
            // Collect all text from task
            let fullText = `Title: ${task.title}\n\nDescription: ${task.description || ''}\n\n`;
            
            if (task.comments && task.comments.length > 0) {
                fullText += 'Comments:\n';
                task.comments.forEach(c => {
                    fullText += `[${c.author}]: ${c.text}\n\n`;
                });
            }
            
            // Try AI extraction first
            const aiSettings = getAISettings();
            if (aiSettings.provider !== 'local' && aiSettings.apiKey) {
                try {
                    return await aiExtractLearnings(fullText);
                } catch (e) {
                    console.log('AI extraction failed, using local:', e);
                }
            }
            
            // Fallback to local extraction
            return localExtractLearnings(fullText);
        }
        
        async function aiExtractLearnings(text) {
            const prompt = `Analyze this task and its comments. Extract valuable learnings that should be remembered.

Categories:
- technical: Code patterns, architecture decisions, debugging solutions
- process: Workflows, step-by-step procedures, best practices
- preference: How the user wants things done, style preferences
- fact: Important information, contacts, credentials (redact sensitive data)
- correction: What NOT to do, mistakes to avoid

For each learning, provide:
- text: A concise, actionable statement (1-2 sentences)
- category: One of the categories above
- tags: 1-3 relevant tags

Task content:
${text}

Respond with JSON array only:
[{"text": "...", "category": "...", "tags": ["..."]}]`;

            const response = await callAI(prompt);
            
            try {
                // Extract JSON from response
                const jsonMatch = response.match(/\[[\s\S]*\]/);
                if (jsonMatch) {
                    return JSON.parse(jsonMatch[0]);
                }
            } catch (e) {
                console.error('Failed to parse AI response:', e);
            }
            
            return [];
        }
        
        function localExtractLearnings(text) {
            const learnings = [];
            const lines = text.split('\n');
            
            // Pattern matching for common learning indicators (English + German)
            const patterns = [
                // English patterns
                { regex: /(?:solved|fixed|resolved).*?by\s+(.+)/i, category: 'technical' },
                { regex: /(?:remember|note|important):\s*(.+)/i, category: 'fact' },
                { regex: /(?:don't|never|avoid)\s+(.+)/i, category: 'correction' },
                { regex: /(?:always|should|must)\s+(.+)/i, category: 'preference' },
                { regex: /(?:step|process|workflow):\s*(.+)/i, category: 'process' },
                { regex: /(?:use|using)\s+(.+?)\s+(?:for|to)\s+(.+)/i, category: 'technical' },
                // German patterns
                { regex: /(?:merke?\s*dir|speicher|notier)\s*[,:.]?\s*(.+)/i, category: 'preference' },
                { regex: /(?:bevorzugt|favorit|präferier|am liebsten)\s*(.+)/i, category: 'preference' },
                { regex: /(?:niemals|nie|vermeide|nicht)\s+(.+)/i, category: 'correction' },
                { regex: /(?:immer|stets|unbedingt)\s+(.+)/i, category: 'preference' },
                { regex: /(?:gelöst|behoben|gefixt)\s*(?:durch|mit|indem)\s*(.+)/i, category: 'technical' },
                { regex: /(?:wichtig|hinweis|achtung)[:\s]+(.+)/i, category: 'fact' },
                { regex: /(?:mein(?:e)?|unser(?:e)?)\s+(?:telefon|mobil|handy|nummer|kennzeichen|auto|fahrzeug|kfz|adresse|mail)/i, category: 'fact' },
                // Contact/credential patterns
                { regex: /(?:kennzeichen|license\s*plate)[:\s]*([A-Z]{1,3}[-\s]?[A-Z]{1,2}[-\s]?\d{1,4})/i, category: 'fact' },
                { regex: /(?:mobil|handy|tel(?:efon)?)[:\s]*(\+?[\d\s\-\/]{8,})/i, category: 'fact' },
                { regex: /(?:e-?mail)[:\s]*([\w\.\-]+@[\w\.\-]+\.\w+)/i, category: 'fact' }
            ];
            
            for (const line of lines) {
                if (line.trim().length < 15) continue;
                
                for (const { regex, category } of patterns) {
                    const match = line.match(regex);
                    if (match) {
                        learnings.push({
                            text: line.trim().substring(0, 250),
                            category,
                            tags: extractTagsFromText(line)
                        });
                        break;
                    }
                }
            }
            
            // Also extract explicit learnings marked with 🧠 or "Learning:" / "Merke:"
            const learningMarkers = text.match(/(?:🧠|learning:|lesson:|takeaway:|lernen:|merke:|notiz:)\s*([^\n]+)/gi) || [];
            for (const marker of learningMarkers) {
                const cleanText = marker.replace(/(?:🧠|learning:|lesson:|takeaway:|lernen:|merke:|notiz:)\s*/i, '').trim();
                if (cleanText.length > 10) {
                    learnings.push({
                        text: cleanText,
                        category: 'fact',
                        tags: extractTagsFromText(cleanText)
                    });
                }
            }
            
            // Extract full sentences containing preference keywords (more aggressive)
            const preferenceKeywords = /(?:bevorzug|präferier|favorit|am liebsten|für mich|immer bei|standard|default)/i;
            for (const line of lines) {
                if (line.trim().length > 30 && preferenceKeywords.test(line)) {
                    const exists = learnings.some(l => l.text === line.trim().substring(0, 250));
                    if (!exists) {
                        learnings.push({
                            text: line.trim().substring(0, 250),
                            category: 'preference',
                            tags: extractTagsFromText(line)
                        });
                    }
                }
            }
            
            return learnings.slice(0, 15); // Limit to 15 learnings
        }
        
        function extractTagsFromText(text) {
            const tags = [];
            const words = text.toLowerCase().match(/\b[a-z]{4,}\b/g) || [];
            
            const techTerms = ['api', 'database', 'github', 'javascript', 'python', 'react', 'css', 'html', 'docker', 'aws'];
            const stopWords = new Set(['that', 'this', 'with', 'from', 'have', 'been', 'will', 'would', 'could', 'should']);
            
            for (const word of words) {
                if (techTerms.includes(word)) {
                    tags.push(word);
                }
            }
            
            // Add most frequent non-stop word
            const wordFreq = {};
            words.filter(w => !stopWords.has(w)).forEach(w => {
                wordFreq[w] = (wordFreq[w] || 0) + 1;
            });
            
            const topWord = Object.entries(wordFreq).sort((a, b) => b[1] - a[1])[0];
            if (topWord && !tags.includes(topWord[0])) {
                tags.push(topWord[0]);
            }
            
            return tags.slice(0, 3);
        }
        
        function addManualLearning() {
            if (!currentEditingTaskId) return;
            
            const task = STATE.data.tasks.find(t => t.id === currentEditingTaskId);
            if (!task) return;
            
            const text = prompt('Enter the learning:');
            if (!text || text.trim().length < 5) return;
            
            const category = prompt('Category (technical/process/preference/fact/correction):', 'fact') || 'fact';
            
            if (!task.learnings) task.learnings = [];
            
            task.learnings.push({
                id: `learn_${Date.now()}`,
                text: text.trim(),
                category,
                tags: extractTagsFromText(text),
                status: 'pending',
                createdAt: new Date().toISOString()
            });
            
            renderLearnings(task);
            showToast('success', 'Learning added');
        }
        
        async function acceptLearning(taskId, learningIdx) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task || !task.learnings || !task.learnings[learningIdx]) return;
            
            const learning = task.learnings[learningIdx];
            learning.status = 'accepted';
            learning.acceptedAt = new Date().toISOString();
            
            // Save to memory file
            try {
                await saveLearningToMemory(learning, task);
                renderLearnings(task);
                debouncedAutoSave(`Accept learning from "${task.title}"`);
                showToast('success', 'Learning saved to memory');
            } catch (error) {
                console.error('Failed to save learning:', error);
                showToast('error', 'Failed to save to memory');
                learning.status = 'pending';
            }
        }
        
        async function saveLearningToMemory(learning, task) {
            const today = new Date().toISOString().split('T')[0];
            const targetPath = `memory/${today}.md`;
            
            // Format the learning entry
            const entry = `
### Learning from: ${task.title}
_${learning.category} • ${new Date().toLocaleString('de-DE')}_

${learning.text}

${learning.tags.map(t => `#${t}`).join(' ')}

---
`;
            
            // Load existing file or create new
            let existingContent = '';
            try {
                const file = await fetchGitHubFile(targetPath);
                if (file && file.content) {
                    existingContent = atob(file.content);
                }
            } catch (e) {
                // File doesn't exist, start fresh
                existingContent = `# Daily Notes - ${today}\n\n`;
            }
            
            const newContent = existingContent + entry;
            await saveFileToGitHub(targetPath, newContent, `Add learning from task: ${task.title}`);
            
            return true;
        }
        
        function editLearning(taskId, learningIdx) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task || !task.learnings || !task.learnings[learningIdx]) return;
            
            const learning = task.learnings[learningIdx];
            const newText = prompt('Edit learning:', learning.text);
            
            if (newText && newText.trim().length > 5) {
                learning.text = newText.trim();
                learning.tags = extractTagsFromText(newText);
                renderLearnings(task);
            }
        }
        
        function rejectLearning(taskId, learningIdx) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task || !task.learnings || !task.learnings[learningIdx]) return;
            
            task.learnings[learningIdx].status = 'rejected';
            renderLearnings(task);
        }

        function toggleSubtask(taskId, subtaskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (task) {
                const subtask = task.subtasks.find(s => s.id === subtaskId);
                if (subtask) {
                    subtask.done = !subtask.done;
                    renderSubtasks(task);
                    renderTasks();
                    // AUTO-SAVE mit Debounce
                    debouncedAutoSave(`${subtask.done ? '✓' : '○'} "${subtask.title}" in "${task.title}"`);
                }
            }
        }

        function deleteSubtask(taskId, subtaskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (task) {
                const subtask = task.subtasks.find(s => s.id === subtaskId);
                const subtaskTitle = subtask?.title || 'Subtask';
                task.subtasks = task.subtasks.filter(s => s.id !== subtaskId);
                renderSubtasks(task);
                renderTasks();
                // AUTO-SAVE
                autoSave(`Remove subtask "${subtaskTitle}" from "${task.title}"`);
            }
        }

        function addSubtask() {
            if (!currentEditingTaskId) return;
            const input = document.getElementById('new-subtask-input');
            const title = input.value.trim();
            if (!title) return;

            const task = STATE.data.tasks.find(t => t.id === currentEditingTaskId);
            if (task) {
                const newId = 'sub_' + Date.now();
                task.subtasks.push({ id: newId, title: title, done: false });
                renderSubtasks(task);
                renderTasks();
                input.value = '';
                // AUTO-SAVE
                debouncedAutoSave(`Add subtask "${title}" to "${task.title}"`);
            }
        }

        // Note: debouncedAutoSave is now defined earlier using debounce() utility

        async function addComment() {
            if (!currentEditingTaskId) return;
            const input = document.getElementById('new-comment-input');
            const text = input.value.trim();
            if (!text) return;

            const task = STATE.data.tasks.find(t => t.id === currentEditingTaskId);
            if (task) {
                // Store original state for rollback
                const originalStatus = task.status;
                const originalComments = task.comments ? [...task.comments] : [];
                
                if (!task.comments) task.comments = [];
                const newComment = {
                    id: 'c_' + Date.now(),
                    author: STATE.user?.login || 'User',
                    text: text,
                    createdAt: new Date().toISOString()
                };
                task.comments.push(newComment);
                renderComments(task);
                input.value = '';

                // AUTO-MOVE: Review → In Progress when comment is added (signals rework needed)
                let commitMsg;
                const wasReview = task.status === 'review';
                if (wasReview) {
                    task.status = 'in_progress';
                    commitMsg = `💬 Rework "${task.title}": ${text.substring(0, 50)}${text.length > 50 ? '...' : ''} (review → in_progress)`;
                } else {
                    commitMsg = `Comment on "${task.title}": ${text.substring(0, 50)}${text.length > 50 ? '...' : ''}`;
                }
                
                // Save to GitHub
                const success = await saveTasksToGitHub(commitMsg, true); // forceOverwrite=true to skip conflict dialog
                if (success) {
                    if (wasReview) {
                        showToast('info', '🔄 Task moved to In Progress for rework');
                    }
                    renderAll();
                } else {
                    // FULL ROLLBACK: Revert BOTH status AND comment if save failed
                    task.status = originalStatus;
                    task.comments = originalComments;
                    renderComments(task);
                    renderAll();
                    showToast('error', '❌ Could not save comment - changes reverted');
                }
            }
        }

        function openNewTask(status = 'backlog') {
            if (!STATE.user) {
                showToast('error', 'Login to add tasks');
                return;
            }

            currentEditingTaskId = null;

            // Reset modal
            document.getElementById('task-modal-title').textContent = 'New Task';
            document.getElementById('task-title').value = '';
            document.getElementById('task-description').value = '';
            document.getElementById('task-status').value = status;
            document.getElementById('task-priority').value = 'medium';
            document.getElementById('task-project').value = 'system';
            document.getElementById('btn-delete-task').style.display = 'none';

            // Reset tags
            currentTaskTags = [];
            renderTagChips();

            // Clear subtasks and comments for new task
            document.getElementById('subtasks-list').innerHTML = '<div style="color: var(--text-secondary); font-size: 0.875rem;">No subtasks yet</div>';
            document.getElementById('comments-list').innerHTML = '<div style="color: var(--text-secondary); font-size: 0.875rem;">No comments yet</div>';

            document.getElementById('task-modal').classList.add('visible');
        }

        function hideTaskModal() {
            document.getElementById('task-modal').classList.remove('visible');
            currentEditingTaskId = null;
            isEditingTemplate = false;
        }

        function saveTask() {
            const title = document.getElementById('task-title').value.trim();
            const description = document.getElementById('task-description').value.trim();
            const status = document.getElementById('task-status').value;
            const priority = document.getElementById('task-priority').value;
            const project = document.getElementById('task-project').value;
            const tags = currentTaskTags.length > 0 ? [...currentTaskTags] : [project];

            if (!title) {
                showToast('error', 'Title is required');
                return;
            }

            if (currentEditingTaskId) {
                // Update existing task or template
                const task = STATE.data.tasks.find(t => t.id === currentEditingTaskId);
                if (task) {
                    task.title = title;
                    task.description = description;
                    task.priority = priority;
                    task.project = project;
                    task.tags = tags.length > 0 ? tags : [project];
                    
                    if (isEditingTemplate) {
                        task.baseStatus = status; // Store the status to use when executing
                    } else {
                        task.status = status;
                    }
                }
            } else {
                // Create new task or template
                const newItem = {
                    id: (isEditingTemplate ? 'template_' : 'task_') + Date.now(),
                    title: title,
                    description: description,
                    project: project,
                    tags: tags.length > 0 ? tags : [project],
                    subtasks: [],
                    priority: priority,
                    createdAt: new Date().toISOString()
                };
                
                if (isEditingTemplate) {
                    newItem.isTemplate = true;
                    newItem.baseStatus = status;
                    newItem.executionCount = 0;
                } else {
                    newItem.status = status;
                }
                
                STATE.data.tasks.push(newItem);
            }

            STATE.data.lastUpdated = new Date().toISOString();
            hideTaskModal();
            
            if (isEditingTemplate) {
                renderTemplates();
            } else {
                renderTasks(true); // Animate reorder
            }
            
            isEditingTemplate = false;

            // AUTO-SAVE
            const itemType = isEditingTemplate ? 'template' : 'task';
            const action = currentEditingTaskId ? `Update ${itemType} "${title}"` : `Create ${itemType} "${title}"`;
            debouncedAutoSave(action);
        }

        function deleteTask() {
            if (!currentEditingTaskId) return;

            if (!confirm('Are you sure you want to delete this task?')) return;

            const task = STATE.data.tasks.find(t => t.id === currentEditingTaskId);
            const taskTitle = task?.title || 'Task';

            STATE.data.tasks = STATE.data.tasks.filter(t => t.id !== currentEditingTaskId);
            STATE.data.lastUpdated = new Date().toISOString();
            hideTaskModal();
            renderTasks();

            // AUTO-SAVE
            autoSave(`Delete "${taskTitle}"`);
        }

        function markAsChanged() {
            STATE.hasUnsavedChanges = true;
            document.getElementById('unsaved-banner').classList.add('visible');
        }

        function discardChanges() {
            if (STATE.originalData) {
                STATE.data = JSON.parse(JSON.stringify(STATE.originalData));
            }
            STATE.hasUnsavedChanges = false;
            document.getElementById('unsaved-banner').classList.remove('visible');
            renderTasks();
            showToast('success', 'Changes discarded');
        }

        // === COMMIT MODAL ===
        function showCommitModal() {
            if (!STATE.hasUnsavedChanges) {
                showToast('error', 'No changes to save');
                return;
            }

            document.getElementById('commit-message').value = '';
            document.getElementById('changes-summary').innerHTML = generateChangesSummary();
            document.getElementById('commit-modal').classList.add('visible');
        }

        function hideCommitModal() {
            document.getElementById('commit-modal').classList.remove('visible');
        }

        // === SETTINGS MODAL ===
        function showSettingsModal() {
            renderProjectsList();
            // Show current gateway URL
            const gatewayInput = document.getElementById('gateway-url-input');
            const gatewayStatus = document.getElementById('gateway-status');
            const currentUrl = getGatewayUrl();
            if (gatewayInput) {
                gatewayInput.value = currentUrl || '';
            }
            if (gatewayStatus) {
                gatewayStatus.textContent = currentUrl ? '✅ Connected' : '⚠️ Not connected';
                gatewayStatus.style.color = currentUrl ? 'var(--accent-green)' : 'var(--text-secondary)';
            }
            // Show current session key (legacy)
            const sessionInput = document.getElementById('session-key-input');
            const sessionStatus = document.getElementById('session-key-status');
            const currentSession = getSessionKey();
            if (sessionInput) {
                sessionInput.value = currentSession || '';
            }
            if (sessionStatus) {
                sessionStatus.textContent = currentSession ? '✅ Configured' : '⚠️ Not set';
                sessionStatus.style.color = currentSession ? 'var(--accent-green)' : 'var(--text-secondary)';
            }
            // Show current gateway token
            const gwTokenInput = document.getElementById('gateway-token-input');
            const gwTokenStatus = document.getElementById('gateway-token-status');
            const currentGwToken = currentUrl ? (localStorage.getItem(`gateway_token_${btoa(currentUrl)}`) || '') : '';
            if (gwTokenInput) {
                gwTokenInput.value = currentGwToken;
            }
            if (gwTokenStatus) {
                gwTokenStatus.textContent = currentGwToken ? '✅ Token configured' : '⚠️ Not set (cron operations will fail)';
                gwTokenStatus.style.color = currentGwToken ? 'var(--accent-green)' : 'var(--accent-yellow)';
            }
            // Show current hooks token
            const hooksInput = document.getElementById('hooks-token-input');
            const hooksStatus = document.getElementById('hooks-token-status');
            const currentHooksToken = getHooksToken();
            if (hooksInput) {
                hooksInput.value = currentHooksToken || '';
            }
            if (hooksStatus) {
                hooksStatus.textContent = currentHooksToken ? '✅ Token configured' : '⚠️ Not set (using fallback)';
                hooksStatus.style.color = currentHooksToken ? 'var(--accent-green)' : 'var(--text-secondary)';
            }
            document.getElementById('settings-modal').classList.add('visible');
        }

        function hideSettingsModal() {
            document.getElementById('settings-modal').classList.remove('visible');
        }
        
        async function saveGatewayUrl() {
            const input = document.getElementById('gateway-url-input');
            const status = document.getElementById('gateway-status');
            const url = input.value.trim();
            
            if (!url) {
                setGatewayUrl(null);
                status.textContent = '⚠️ Disconnected';
                status.style.color = 'var(--text-secondary)';
                return;
            }
            
            status.textContent = '🔄 Testing connection...';
            status.style.color = 'var(--text-secondary)';
            
            try {
                const found = await probeGateway(url);
                if (found) {
                    setGatewayUrl(url);
                    status.textContent = '✅ Connected!';
                    status.style.color = 'var(--accent-green)';
                    showToast('success', 'Gateway connected');
                } else {
                    status.textContent = '❌ Connection failed (bad response)';
                    status.style.color = 'var(--accent-red)';
                }
            } catch (err) {
                // Try anyway - might just not have a responding endpoint
                setGatewayUrl(url);
                status.textContent = '⚠️ Saved (could not verify)';
                status.style.color = 'var(--accent-yellow)';
                showToast('info', 'Gateway URL saved');
            }
        }
        
        // === GATEWAY AUTH TOKEN ===
        function toggleGatewayTokenVisibility() {
            const input = document.getElementById('gateway-token-input');
            input.type = input.type === 'password' ? 'text' : 'password';
        }
        
        function saveGatewayToken() {
            const input = document.getElementById('gateway-token-input');
            const status = document.getElementById('gateway-token-status');
            const token = input.value.trim();
            const url = getGatewayUrl();
            
            if (!token) {
                if (url) localStorage.removeItem(`gateway_token_${btoa(url)}`);
                status.textContent = '⚠️ Token removed';
                status.style.color = 'var(--accent-yellow)';
                return;
            }
            
            if (!url) {
                status.textContent = '❌ Set Gateway URL first';
                status.style.color = 'var(--accent-red)';
                return;
            }
            
            localStorage.setItem(`gateway_token_${btoa(url)}`, token);
            status.textContent = '✅ Token saved';
            status.style.color = 'var(--accent-green)';
            showToast('success', 'Gateway token saved');
        }
        
        // === HOOKS TOKEN FOR LIVE THINKING ===
        function toggleHooksTokenVisibility() {
            const input = document.getElementById('hooks-token-input');
            input.type = input.type === 'password' ? 'text' : 'password';
        }
        
        async function saveHooksToken() {
            const input = document.getElementById('hooks-token-input');
            const status = document.getElementById('hooks-token-status');
            const token = input.value.trim();
            
            if (!token) {
                setHooksToken(null);
                status.textContent = '⚠️ Token cleared';
                status.style.color = 'var(--text-secondary)';
                return;
            }
            
            status.textContent = '🔄 Testing connection...';
            status.style.color = 'var(--text-secondary)';
            
            try {
                const response = await fetch(`${THINKING_API_URL}?token=${encodeURIComponent(token)}&limit=1`);
                const data = await response.json();
                
                if (response.ok && data.ok) {
                    setHooksToken(token);
                    status.textContent = '✅ Token valid! Live thinking enabled.';
                    status.style.color = 'var(--accent-green)';
                    showToast('success', 'Live thinking enabled');
                } else {
                    status.textContent = '❌ Invalid token: ' + (data.error || 'Unknown error');
                    status.style.color = 'var(--accent-red)';
                }
            } catch (err) {
                // Network error - save anyway, might work later
                setHooksToken(token);
                status.textContent = '⚠️ Saved (could not verify - API may be offline)';
                status.style.color = 'var(--accent-yellow)';
                showToast('info', 'Token saved');
            }
        }
        
        // Load hooks token on settings modal open
        function loadHooksTokenOnModalOpen() {
            const input = document.getElementById('hooks-token-input');
            const stored = getHooksToken();
            if (input && stored) {
                input.value = stored;
            }
        }
        
        // === THINKING VISIBILITY (Legacy - kept for compatibility) ===
        function getSessionKey() {
            if (STATE.sessionKey) return STATE.sessionKey;
            return localStorage.getItem('mc_session_key');
        }
        
        function setSessionKey(key) {
            STATE.sessionKey = key;
            if (key) {
                localStorage.setItem('mc_session_key', key);
            } else {
                localStorage.removeItem('mc_session_key');
            }
        }
        
        function saveSessionKey() {
            const input = document.getElementById('session-key-input');
            const status = document.getElementById('session-key-status');
            const key = input.value.trim();
            
            if (!key) {
                setSessionKey(null);
                status.textContent = '⚠️ No session key configured';
                status.style.color = 'var(--text-secondary)';
                stopThinkingPolling();
                return;
            }
            
            setSessionKey(key);
            status.textContent = '✅ Session key saved';
            status.style.color = 'var(--accent-green)';
            showToast('success', 'Session key saved');
        }
        
        // Thinking API configuration
        const THINKING_API_URL = 'https://your-gateway.example.com/api/thinking';
        
        // Get stored hooks token from localStorage
        function getHooksToken() {
            return localStorage.getItem('mc_hooks_token') || '';
        }
        
        function setHooksToken(token) {
            if (token) {
                localStorage.setItem('mc_hooks_token', token);
            } else {
                localStorage.removeItem('mc_hooks_token');
            }
        }
        
        // Fetch REAL thinking blocks from Gateway API
        async function fetchThinkingBlocks(taskId) {
            const token = getHooksToken();
            
            // If no token, fall back to comment-based approach
            if (!token) {
                return fetchThinkingFromComments(taskId);
            }
            
            try {
                const response = await fetch(`${THINKING_API_URL}?token=${encodeURIComponent(token)}&limit=50`, {
                    method: 'GET',
                    headers: {
                        'Accept': 'application/json'
                    }
                });
                
                if (!response.ok) {
                    console.warn('Thinking API error:', response.status);
                    // Fall back to comments
                    return fetchThinkingFromComments(taskId);
                }
                
                const data = await response.json();
                
                if (data.ok && data.thinking) {
                    // Transform to expected format
                    return data.thinking.map(block => ({
                        text: block.content || block.thinking || '',
                        timestamp: new Date(block.timestamp).getTime() || Date.now()
                    }));
                }
                
                return [];
            } catch (error) {
                console.warn('Thinking API fetch error:', error);
                // Fall back to comment-based approach
                return fetchThinkingFromComments(taskId);
            }
        }
        
        // Fallback: Extract thinking from task comments (prefix: "💭 Thinking:")
        function fetchThinkingFromComments(taskId) {
            const task = STATE.tasks.find(t => t.id === taskId);
            if (!task || !task.comments) {
                return [];
            }
            
            const thinkingBlocks = [];
            for (const comment of task.comments) {
                const content = comment.content || comment.text || '';
                if (content.includes('💭 Thinking:') || content.startsWith('💭')) {
                    let text = content;
                    if (content.includes('💭 Thinking:')) {
                        text = content.split('💭 Thinking:').slice(1).join('💭 Thinking:').trim();
                    } else if (content.startsWith('💭')) {
                        text = content.substring(1).trim();
                    }
                    
                    thinkingBlocks.push({
                        text: text,
                        timestamp: new Date(comment.createdAt).getTime() || Date.now()
                    });
                }
            }
            
            return thinkingBlocks;
        }
        
        function startThinkingPolling(taskId) {
            stopThinkingPolling(); // Clear any existing polling
            
            console.log('Starting thinking polling for task:', taskId);
            const hasToken = !!getHooksToken();
            
            // Poll interval: 3s with API, 5s with comments (GitHub rate limit)
            const pollInterval = hasToken ? 3000 : 5000;
            
            STATE.thinkingPolling = setInterval(async () => {
                if (!hasToken) {
                    // Reload tasks to get latest comments
                    await loadTasks();
                }
                const blocks = await fetchThinkingBlocks(taskId);
                if (blocks && blocks.length > 0) {
                    STATE.thinkingHistory[taskId] = blocks;
                    renderThinkingPanel(taskId, blocks);
                }
            }, pollInterval);
            
            // Initial fetch
            (async () => {
                const blocks = await fetchThinkingBlocks(taskId);
                if (blocks && blocks.length > 0) {
                    STATE.thinkingHistory[taskId] = blocks;
                    renderThinkingPanel(taskId, blocks);
                }
            })();
        }
        
        function stopThinkingPolling() {
            if (STATE.thinkingPolling) {
                clearInterval(STATE.thinkingPolling);
                STATE.thinkingPolling = null;
            }
        }
        
        function renderThinkingPanel(taskId, blocks) {
            const panel = document.getElementById(`thinking-panel-${taskId}`);
            if (!panel) return;
            
            if (!blocks || blocks.length === 0) {
                panel.innerHTML = '<div style="color: var(--text-secondary); font-style: italic;">No thinking data yet...</div>';
                return;
            }
            
            // Show last 10 blocks, most recent at bottom
            const recentBlocks = blocks.slice(-10);
            panel.innerHTML = recentBlocks.map(block => {
                const time = new Date(block.timestamp).toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit', second: '2-digit' });
                const text = block.text.length > 200 ? block.text.substring(0, 200) + '...' : block.text;
                return `<div class="thinking-block">
                    <span class="thinking-time">[${time}]</span>
                    <span class="thinking-text">${escapeHtml(text)}</span>
                </div>`;
            }).join('');
            
            // Auto-scroll to bottom
            panel.scrollTop = panel.scrollHeight;
        }
        
        function escapeHtml(text) {
            const div = document.createElement('div');
            div.textContent = text;
            return div.innerHTML;
        }
        
        // Track seen comment IDs for animation
        const seenCommentIds = new Set();
        
        // Render activity log from comments (for In Progress tasks)
        function renderActivityLog(comments, panelId) {
            if (!comments || comments.length === 0) {
                return '<div style="color: var(--text-secondary); font-style: italic;">Noch keine Aktivität...</div>';
            }
            
            // Show last 10 comments, most recent at bottom
            const recentComments = comments.slice(-10);
            let hasNewComments = false;
            
            const html = recentComments.map(comment => {
                const content = comment.content || comment.text || '';
                const time = new Date(comment.createdAt).toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit' });
                const date = new Date(comment.createdAt).toLocaleDateString('de-DE', { day: '2-digit', month: '2-digit' });
                const author = comment.author || 'Agent';
                const preview = content.length > 300 ? content.substring(0, 300) + '...' : content;
                const isThinking = content.includes('💭') || content.toLowerCase().includes('thinking');
                const isNew = !seenCommentIds.has(comment.id);
                const thinkingClass = isThinking ? ' is-thinking' : '';
                // Only add 'new' class for truly new comments (not seen before)
                const newClass = isNew ? ' new' : '';
                
                if (isNew) hasNewComments = true;
                
                // Mark as seen AFTER checking
                seenCommentIds.add(comment.id);
                
                return '<div class="thinking-block' + thinkingClass + newClass + '" data-comment-id="' + comment.id + '">' +
                    '<span class="thinking-time">[' + date + ' ' + time + ']</span> ' +
                    '<span class="thinking-author">' + author + ':</span> ' +
                    '<span class="thinking-text">' + escapeHtml(preview).replace(/\n/g, '<br>') + '</span>' +
                '</div>';
            }).join('');
            
            // Only auto-scroll if there are NEW comments
            if (panelId && hasNewComments) {
                setTimeout(() => {
                    const panel = document.getElementById(panelId);
                    if (panel) {
                        panel.scrollTop = panel.scrollHeight;
                    }
                }, 50);
            }
            
            return html;
        }

        function renderProjectsList() {
            const container = document.getElementById('projects-list');
            const projects = STATE.data?.projects || [];

            if (projects.length === 0) {
                container.innerHTML = '<div style="color: var(--text-secondary);">No projects yet</div>';
                return;
            }

            container.innerHTML = projects.map(p => `
                <div class="project-item">
                    <span class="project-icon">${p.icon}</span>
                    <span class="project-color" style="background: ${p.color}"></span>
                    <span class="project-name">${p.name}</span>
                    <span class="project-id">${p.id}</span>
                    <div class="project-actions">
                        <button onclick="editProject('${p.id}')" title="Edit">✏️</button>
                        <button onclick="deleteProject('${p.id}')" title="Delete">🗑️</button>
                    </div>
                </div>
            `).join('');

            // Update project dropdown in task modal
            updateProjectDropdown();
        }

        let editingProjectId = null;

        function saveProject() {
            const id = document.getElementById('new-project-id').value.trim().toLowerCase().replace(/\s+/g, '-');
            const name = document.getElementById('new-project-name').value.trim();
            const icon = document.getElementById('new-project-icon').value.trim() || '📁';
            const color = document.getElementById('new-project-color').value;

            if (!id || !name) {
                showToast('error', 'ID and Name are required');
                return;
            }

            if (editingProjectId) {
                // UPDATE existing project
                const project = STATE.data.projects.find(p => p.id === editingProjectId);
                if (project) {
                    // If ID changed, update all tasks using this project
                    if (editingProjectId !== id) {
                        STATE.data.tasks.forEach(t => {
                            if (t.project === editingProjectId) t.project = id;
                        });
                    }
                    project.id = id;
                    project.name = name;
                    project.icon = icon;
                    project.color = color;
                    debouncedAutoSave(`Update project "${name}"`);
                }
            } else {
                // ADD new project
                if (STATE.data.projects.some(p => p.id === id)) {
                    showToast('error', 'Project ID already exists');
                    return;
                }
                STATE.data.projects.push({ id, name, icon, color });
                debouncedAutoSave(`Add project "${name}"`);
            }

            // Reset form
            clearProjectForm();
            renderProjectsList();
            renderFilters();
        }

        function editProject(projectId) {
            const project = STATE.data.projects.find(p => p.id === projectId);
            if (!project) return;

            // Load data into form
            editingProjectId = projectId;
            document.getElementById('new-project-id').value = project.id;
            document.getElementById('new-project-name').value = project.name;
            document.getElementById('new-project-icon').value = project.icon;
            document.getElementById('new-project-color').value = project.color;

            // Update UI
            document.getElementById('project-form-title').textContent = `Edit Project: ${project.name}`;
            document.getElementById('btn-save-project').textContent = '💾 Save Changes';
            document.getElementById('btn-cancel-project').style.display = 'block';

            // Clear emoji selection
            document.querySelectorAll('.emoji-btn').forEach(btn => {
                btn.classList.toggle('selected', btn.textContent.trim() === project.icon);
            });

            // Scroll to form
            document.querySelector('.add-project-form').scrollIntoView({ behavior: 'smooth' });
        }

        function cancelEditProject() {
            clearProjectForm();
        }

        function clearProjectForm() {
            editingProjectId = null;
            document.getElementById('new-project-id').value = '';
            document.getElementById('new-project-name').value = '';
            document.getElementById('new-project-icon').value = '';
            document.getElementById('new-project-color').value = '#6366f1';
            document.getElementById('project-form-title').textContent = 'Add New Project';
            document.getElementById('btn-save-project').textContent = '+ Add Project';
            document.getElementById('btn-cancel-project').style.display = 'none';
            document.querySelectorAll('.emoji-btn').forEach(btn => btn.classList.remove('selected'));
        }

        function deleteProject(projectId) {
            const project = STATE.data.projects.find(p => p.id === projectId);
            if (!project) return;

            // Check if any tasks use this project
            const tasksUsingProject = STATE.data.tasks.filter(t => t.project === projectId);
            if (tasksUsingProject.length > 0) {
                if (!confirm(`${tasksUsingProject.length} task(s) use this project. Delete anyway? Tasks will be moved to "system".`)) {
                    return;
                }
                // Move tasks to system
                tasksUsingProject.forEach(t => t.project = 'system');
            }

            STATE.data.projects = STATE.data.projects.filter(p => p.id !== projectId);

            renderProjectsList();
            renderFilters();
            autoSave(`Delete project "${project.name}"`);
        }

        function updateProjectDropdown() {
            const select = document.getElementById('task-project');
            if (!select) return;

            const projects = STATE.data?.projects || [];
            select.innerHTML = projects.map(p =>
                `<option value="${p.id}">${p.icon} ${p.name}</option>`
            ).join('');
        }

        function selectEmoji(emoji) {
            document.getElementById('new-project-icon').value = emoji;
            // Visual feedback
            document.querySelectorAll('.emoji-btn').forEach(btn => btn.classList.remove('selected'));
            event.target.classList.add('selected');
        }

        // === VIEW SWITCHING ===
        STATE.currentView = 'tasks';
        
        function switchView(viewName) {
            STATE.currentView = viewName;
            
            // Hide all views
            document.querySelectorAll('.view').forEach(v => v.classList.remove('active'));
            document.querySelectorAll('.view').forEach(v => v.style.display = 'none');

            // Show selected view
            const view = document.getElementById('view-' + viewName);
            if (view) {
                view.classList.add('active');
                view.style.display = 'block';
            }

            // Update nav tabs
            document.querySelectorAll('.nav-tab').forEach(tab => {
                tab.classList.toggle('active', tab.dataset.view === viewName);
            });
            
            // Update header search placeholder based on view
            const searchInput = document.getElementById('search-input');
            if (searchInput) {
                if (viewName === 'skills') {
                    searchInput.placeholder = 'Search skills...';
                    // Set value from skills search state
                    searchInput.value = STATE.skillsSearchQuery || '';
                } else {
                    searchInput.placeholder = 'Search tasks...';
                    // Restore tasks search value
                    searchInput.value = STATE.searchQuery || '';
                }
            }
            
            // Render Skills tab when selected
            if (viewName === 'skills') {
                renderSkillsTab();
            }
            
            // Render Brain tab when selected
            if (viewName === 'brain') {
                renderBrainTab();
            }
        }

        function generateChangesSummary() {
            const current = STATE.data.tasks.length;
            const original = STATE.originalData ? STATE.originalData.tasks.length : current;
            const diff = current - original;

            let html = '<strong>Changes to commit:</strong><br>';
            if (diff > 0) {
                html += `• Added ${diff} new task(s)<br>`;
            } else if (diff < 0) {
                html += `• Deleted ${Math.abs(diff)} task(s)<br>`;
            }
            html += `• Total tasks: ${current}`;

            return html;
        }

        async function commitChanges() {
            const message = document.getElementById('commit-message').value.trim() || 'Update tasks via Mission Control';

            document.getElementById('commit-btn-text').textContent = 'Saving...';
            document.getElementById('commit-spinner').style.display = 'inline-block';
            document.getElementById('btn-commit').disabled = true;

            const success = await saveTasksToGitHub(message);

            document.getElementById('commit-btn-text').textContent = 'Commit & Push';
            document.getElementById('commit-spinner').style.display = 'none';
            document.getElementById('btn-commit').disabled = false;

            if (success) {
                hideCommitModal();
            }
        }

        // === ACTIVITY TOGGLE ===
        function toggleActivity() {
            const sidebar = document.getElementById('activity-sidebar');
            const icon = document.getElementById('activity-toggle-icon');
            const reopen = document.getElementById('activity-reopen');
            const isCollapsed = sidebar.classList.toggle('collapsed');
            icon.textContent = isCollapsed ? '☰' : '✕';
            reopen.style.display = isCollapsed ? 'flex' : 'none';
            localStorage.setItem('activity-collapsed', isCollapsed);
        }

        // === AUTO-POLLING ===
        let lastDataHash = null;
        let lastPollTime = Date.now();
        const POLL_INTERVAL_NORMAL = 30000; // 30 seconds when idle
        const POLL_INTERVAL_ACTIVE = 10000; // 10 seconds when tasks are in progress
        let pollIntervalId = null;
        
        function getPollInterval() {
            // Faster polling when there are in-progress tasks
            const hasInProgress = STATE.data?.tasks?.some(t => t.status === 'in_progress');
            return hasInProgress ? POLL_INTERVAL_ACTIVE : POLL_INTERVAL_NORMAL;
        }

        function hashData(data) {
            return JSON.stringify(data);
        }

        async function pollForUpdates() {
            // Don't poll during active drag operations or while saving
            if (!STATE.token || STATE.hasUnsavedChanges || document.hidden || draggedTaskId || STATE.isSaving) return;

            try {
                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/contents/${CONFIG.tasksFile}`,
                    {
                        headers: {
                            'Authorization': `token ${STATE.token}`,
                            'Accept': 'application/vnd.github.v3+json',
                            'If-None-Match': ''  // Bypass cache
                        }
                    }
                );

                if (!response.ok) return;

                const fileData = await response.json();
                const bytes = Uint8Array.from(atob(fileData.content), c => c.charCodeAt(0));
                const content = new TextDecoder().decode(bytes);
                const newData = JSON.parse(content);

                const newHash = hashData(newData);
                if (lastDataHash && newHash !== lastDataHash) {
                    STATE.data = newData;
                    STATE.originalData = JSON.parse(JSON.stringify(newData));
                    STATE.fileSha = fileData.sha;
                    renderAll();
                    showToast('success', '🔄 Dashboard updated');
                }
                lastDataHash = newHash;
                lastPollTime = Date.now();
                updateLiveIndicator();

            } catch (error) {
                console.log('Poll error:', error);
            }
        }

        function updateLiveIndicator() {
            const indicator = document.getElementById('live-indicator');
            if (indicator) {
                const seconds = Math.round((Date.now() - lastPollTime) / 1000);
                indicator.textContent = seconds < 5 ? 'Live' : `${seconds}s ago`;
                indicator.className = 'live-indicator ' + (seconds < 35 ? 'live' : 'stale');
            }
        }

        // Start polling with dynamic interval
        function startDynamicPolling() {
            if (pollIntervalId) clearInterval(pollIntervalId);
            const interval = getPollInterval();
            pollIntervalId = setInterval(() => {
                pollForUpdates();
                // Adjust interval if needed
                const newInterval = getPollInterval();
                if (newInterval !== interval) {
                    startDynamicPolling();
                }
            }, interval);
        }
        startDynamicPolling();
        setInterval(updateLiveIndicator, 1000);

        // === TEMPLATES FUNCTIONS ===
        function renderTemplates() {
            const container = document.getElementById('tasks-templates');
            const countEl = document.getElementById('count-templates');
            const data = STATE.data || FALLBACK_DATA;
            const templates = data.tasks.filter(t => t.isTemplate === true);
            
            countEl.textContent = templates.length;
            
            if (templates.length === 0) {
                container.innerHTML = '<div class="empty-state">No templates yet</div>';
                return;
            }
            
            container.innerHTML = templates.map(template => {
                const execCount = template.executionCount || 0;
                return `
                    <div class="template-card" data-template-id="${template.id}" onclick="openTemplateDetail('${template.id}')">
                        <div class="template-name">${template.title}</div>
                        <div class="template-description">${template.description || ''}</div>
                        <div class="template-meta">
                            <span class="execution-count" title="Times executed">
                                ▶ ${execCount}x
                            </span>
                            ${template.tags ? template.tags.map(t => `<span class="task-tag ${t}">${t}</span>`).join('') : ''}
                        </div>
                        <div class="template-actions" onclick="event.stopPropagation()">
                            <button class="template-action-btn run" onclick="executeTemplate('${template.id}')" title="Run template">▶ Run</button>
                            <button class="template-action-btn" onclick="duplicateTemplate('${template.id}')" title="Duplicate">📋 Copy</button>
                        </div>
                    </div>
                `;
            }).join('');
        }

        function openNewTemplate() {
            if (!STATE.user) {
                showToast('error', 'Login to create templates');
                return;
            }
            
            currentEditingTaskId = null;
            isEditingTemplate = true;
            
            document.getElementById('task-modal-title').textContent = '📑 New Template';
            document.getElementById('task-title').value = '';
            document.getElementById('task-description').value = '';
            document.getElementById('task-status').value = 'backlog';
            document.getElementById('task-priority').value = 'medium';
            document.getElementById('task-project').value = 'system';
            document.getElementById('btn-delete-task').style.display = 'none';
            
            currentTaskTags = [];
            renderTagChips();
            
            document.getElementById('subtasks-list').innerHTML = '<div style="color: var(--text-secondary); font-size: 0.875rem;">No subtasks yet</div>';
            document.getElementById('comments-list').innerHTML = '<div style="color: var(--text-secondary); font-size: 0.875rem;">No comments yet</div>';
            
            document.getElementById('task-modal').classList.add('visible');
        }

        let isEditingTemplate = false;

        function openTemplateDetail(templateId) {
            if (!STATE.user) {
                showToast('error', 'Login to edit templates');
                return;
            }
            
            const data = STATE.data || FALLBACK_DATA;
            const template = data.tasks.find(t => t.id === templateId);
            
            if (!template) {
                showToast('error', 'Template not found');
                return;
            }
            
            currentEditingTaskId = templateId;
            isEditingTemplate = true;
            
            document.getElementById('task-modal-title').textContent = '📑 Edit Template';
            document.getElementById('task-title').value = template.title;
            document.getElementById('task-description').value = template.description;
            document.getElementById('task-status').value = template.baseStatus || 'backlog';
            document.getElementById('task-priority').value = template.priority;
            document.getElementById('task-project').value = template.project;
            document.getElementById('btn-delete-task').style.display = 'block';
            
            currentTaskTags = [...(template.tags || [])];
            renderTagChips();
            
            renderSubtasks(template);
            renderComments(template);
            
            document.getElementById('task-modal').classList.add('visible');
        }

        function executeTemplate(templateId) {
            const data = STATE.data || FALLBACK_DATA;
            const template = data.tasks.find(t => t.id === templateId);
            
            if (!template) {
                showToast('error', 'Template not found');
                return;
            }
            
            // Create task from template
            const newTask = structuredClone(template);
            newTask.id = 'task_' + Date.now();
            newTask.isTemplate = false;
            newTask.status = template.baseStatus || 'backlog';
            newTask.createdAt = new Date().toISOString();
            newTask.createdFromTemplate = templateId;
            delete newTask.executionCount;
            delete newTask.baseStatus;
            
            // Clear subtask completion status
            if (newTask.subtasks) {
                newTask.subtasks = newTask.subtasks.map(s => ({
                    ...s,
                    id: 'sub_' + Date.now() + '_' + Math.random().toString(36).substr(2, 9),
                    done: false
                }));
            }
            
            STATE.data.tasks.push(newTask);
            
            // Increment execution counter
            template.executionCount = (template.executionCount || 0) + 1;
            
            renderTemplates();
            renderTasks();
            debouncedAutoSave(`Execute template "${template.title}"`);
            showToast('success', `Created task from template: ${newTask.title}`);
        }

        // Task 8: Template-Duplikat
        function duplicateTemplate(templateId) {
            const data = STATE.data || FALLBACK_DATA;
            const template = data.tasks.find(t => t.id === templateId);
            
            if (!template) {
                showToast('error', 'Template not found');
                return;
            }
            
            // Deep copy
            const newTemplate = structuredClone(template);
            newTemplate.id = 'template_' + Date.now();
            newTemplate.createdAt = new Date().toISOString();
            newTemplate.executionCount = 0;
            
            // Generate suffix
            const baseName = template.title.replace(/ \(Kopie( \d+)?\)$/, '');
            const existingCopies = data.tasks.filter(t => 
                t.isTemplate && 
                (t.title === baseName + ' (Kopie)' || t.title.match(new RegExp(`^${baseName.replace(/[.*+?^${}()|[\]\\]/g, '\$&')} \\(Kopie \\d+\\)$`)))
            );
            
            if (existingCopies.length === 0) {
                newTemplate.title = baseName + ' (Kopie)';
            } else {
                newTemplate.title = baseName + ' (Kopie ' + (existingCopies.length + 1) + ')';
            }
            
            // Reset subtask IDs
            if (newTemplate.subtasks) {
                newTemplate.subtasks = newTemplate.subtasks.map(s => ({
                    ...s,
                    id: 'sub_' + Date.now() + '_' + Math.random().toString(36).substr(2, 9)
                }));
            }
            
            STATE.data.tasks.push(newTemplate);
            renderTemplates();
            debouncedAutoSave(`Duplicate template "${template.title}"`);
            
            // Open edit modal with focus on title
            setTimeout(() => {
                openTemplateDetail(newTemplate.id);
                setTimeout(() => {
                    const titleInput = document.getElementById('task-title');
                    if (titleInput) {
                        titleInput.focus();
                        titleInput.select();
                    }
                }, 100);
            }, 200);
        }

        // Template Done Confirmation Dialog
        function showTemplateExecutionDialog(taskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task || !task.createdFromTemplate) {
                quickMoveTask(taskId, 'done');
                return;
            }
            
            const dialog = document.createElement('div');
            dialog.className = 'modal-overlay visible';
            dialog.id = 'template-execution-dialog';
            dialog.innerHTML = `
                <div class="modal" style="max-width: 400px;">
                    <div class="modal-header">
                        <h2 class="modal-title">✅ Task Completed</h2>
                        <button class="modal-close" onclick="closeTemplateDialog()">&times;</button>
                    </div>
                    <div class="modal-body">
                        <p style="margin-bottom: 1rem;">This task was created from a template. What would you like to do?</p>
                    </div>
                    <div class="modal-footer" style="flex-direction: column; gap: 0.5rem;">
                        <button class="btn btn-primary" style="width: 100%;" onclick="executeOnlyFromDialog('${taskId}')">
                            ▶ Just Execute (stays available)
                        </button>
                        <button class="btn btn-secondary" style="width: 100%;" onclick="archiveFromDialog('${taskId}')">
                            📦 Archive Task
                        </button>
                    </div>
                </div>
            `;
            document.body.appendChild(dialog);
        }

        function closeTemplateDialog() {
            const dialog = document.getElementById('template-execution-dialog');
            if (dialog) dialog.remove();
        }

        function executeOnlyFromDialog(taskId) {
            closeTemplateDialog();
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (task) {
                // Move to done but don't archive - will auto-return
                task.status = 'done';
                task.completedAt = new Date().toISOString();
                
                // Auto-return to backlog after marking done
                setTimeout(() => {
                    if (task.status === 'done' && !task.archived) {
                        task.status = task.baseStatus || 'backlog';
                        delete task.completedAt;
                        // Reset subtasks
                        if (task.subtasks) {
                            task.subtasks.forEach(s => s.done = false);
                        }
                        renderTasks();
                        showToast('success', `Task "${task.title}" returned to backlog`);
                    }
                }, 2000);
                
                renderTasks();
                debouncedAutoSave(`Complete "${task.title}" (auto-return)`);
            }
        }

        function archiveFromDialog(taskId) {
            closeTemplateDialog();
            quickMoveTask(taskId, 'done');
        }

        // === SCHEDULED TASKS FUNCTIONS (Task 7) ===
        function renderScheduledTasks() {
            const container = document.getElementById('tasks-scheduled');
            const countEl = document.getElementById('count-scheduled');
            const data = STATE.data || FALLBACK_DATA;
            const scheduled = data.tasks.filter(t => t.scheduledAt && t.status === 'scheduled');
            
            countEl.textContent = scheduled.length;
            
            if (scheduled.length === 0) {
                container.innerHTML = '<div class="empty-state">No scheduled tasks</div>';
                return;
            }
            
            // Sort by scheduledAt
            scheduled.sort((a, b) => new Date(a.scheduledAt) - new Date(b.scheduledAt));
            
            container.innerHTML = scheduled.map(task => {
                const scheduledDate = new Date(task.scheduledAt);
                const now = new Date();
                const isOverdue = scheduledDate < now;
                const countdown = formatScheduledCountdown(scheduledDate);
                
                return `
                    <div class="scheduled-card ${isOverdue ? 'overdue' : ''}" data-task-id="${task.id}" onclick="openTaskDetail('${task.id}')">
                        <div class="scheduled-name">${task.title}</div>
                        <div class="scheduled-time">
                            <span class="countdown ${isOverdue ? 'overdue' : ''}">
                                ${isOverdue ? '⚠️ Overdue' : '⏰ ' + countdown}
                            </span>
                        </div>
                        <div class="task-description">${task.description || ''}</div>
                    </div>
                `;
            }).join('');
            
            // Check for overdue tasks
            checkScheduledTasks();
        }

        function formatScheduledCountdown(date) {
            const now = new Date();
            const diff = date - now;
            
            if (diff < 0) return 'Overdue';
            
            const minutes = Math.floor(diff / 60000);
            const hours = Math.floor(diff / 3600000);
            const days = Math.floor(diff / 86400000);
            
            if (days > 0) return `in ${days}d ${hours % 24}h`;
            if (hours > 0) return `in ${hours}h ${minutes % 60}m`;
            return `in ${minutes}m`;
        }

        function checkScheduledTasks() {
            const data = STATE.data || FALLBACK_DATA;
            const scheduled = data.tasks.filter(t => t.scheduledAt && t.status === 'scheduled');
            const now = new Date();
            
            scheduled.forEach(task => {
                const scheduledDate = new Date(task.scheduledAt);
                if (scheduledDate <= now) {
                    // Auto-execute overdue task
                    executeScheduledTask(task.id);
                }
            });
        }

        function executeScheduledTask(taskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task) return;
            
            task.status = 'in_progress';
            delete task.scheduledAt;
            
            renderScheduledTasks();
            renderTasks();
            debouncedAutoSave(`Auto-execute scheduled task "${task.title}"`);
            showToast('success', `Scheduled task "${task.title}" is now in progress!`);
        }

        function openScheduledTaskModal() {
            if (!STATE.user) {
                showToast('error', 'Login to schedule tasks');
                return;
            }
            
            const dialog = document.createElement('div');
            dialog.className = 'modal-overlay visible';
            dialog.id = 'scheduled-task-dialog';
            
            const now = new Date();
            const defaultDate = new Date(now.getTime() + 24 * 60 * 60 * 1000); // Tomorrow
            const dateStr = defaultDate.toISOString().slice(0, 16);
            
            dialog.innerHTML = `
                <div class="modal" style="max-width: 500px;">
                    <div class="modal-header">
                        <h2 class="modal-title">📅 Schedule Task</h2>
                        <button class="modal-close" onclick="closeScheduledTaskDialog()">&times;</button>
                    </div>
                    <div class="modal-body">
                        <div class="form-group">
                            <label class="form-label">Title</label>
                            <input type="text" class="form-input" id="scheduled-title" placeholder="Task title">
                        </div>
                        <div class="form-group">
                            <label class="form-label">Description</label>
                            <textarea class="form-input" id="scheduled-description" rows="2" placeholder="Task description"></textarea>
                        </div>
                        <div class="form-group">
                            <label class="form-label">Scheduled For</label>
                            <input type="datetime-local" class="form-input" id="scheduled-datetime" value="${dateStr}">
                        </div>
                        <div class="form-group">
                            <label class="form-label">Priority</label>
                            <select class="form-input" id="scheduled-priority">
                                <option value="low">Low</option>
                                <option value="medium" selected>Medium</option>
                                <option value="high">High</option>
                            </select>
                        </div>
                    </div>
                    <div class="modal-footer">
                        <button class="btn btn-secondary" onclick="closeScheduledTaskDialog()">Cancel</button>
                        <button class="btn btn-primary" onclick="saveScheduledTask()">Schedule Task</button>
                    </div>
                </div>
            `;
            document.body.appendChild(dialog);
            document.getElementById('scheduled-title').focus();
        }

        function closeScheduledTaskDialog() {
            const dialog = document.getElementById('scheduled-task-dialog');
            if (dialog) dialog.remove();
        }

        function saveScheduledTask() {
            const title = document.getElementById('scheduled-title').value.trim();
            const description = document.getElementById('scheduled-description').value.trim();
            const datetime = document.getElementById('scheduled-datetime').value;
            const priority = document.getElementById('scheduled-priority').value;
            
            if (!title) {
                showToast('error', 'Title is required');
                return;
            }
            
            if (!datetime) {
                showToast('error', 'Please select a date and time');
                return;
            }
            
            const scheduledAt = new Date(datetime).toISOString();
            
            const newTask = {
                id: 'task_' + Date.now(),
                title,
                description,
                status: 'scheduled',
                scheduledAt,
                priority,
                project: 'system',
                tags: ['scheduled'],
                subtasks: [],
                createdAt: new Date().toISOString()
            };
            
            STATE.data.tasks.push(newTask);
            closeScheduledTaskDialog();
            renderScheduledTasks();
            debouncedAutoSave(`Schedule task "${title}"`);
            showToast('success', `Task scheduled for ${new Date(scheduledAt).toLocaleString()}`);
        }

        // Check scheduled tasks every minute
        setInterval(() => {
            if (STATE.data) checkScheduledTasks();
        }, 60000);
        
        // Update scheduled task countdowns every 30 seconds
        setInterval(() => {
            if (STATE.data) renderScheduledTasks();
        }, 30000);
        
        // Update processing time displays every 30 seconds
        setInterval(() => {
            updateProcessingTimes();
        }, 30000);
        
        // Update activity logs for in_progress tasks every 15 seconds
        setInterval(() => {
            updateActivityLogs();
        }, 15000);
        
        function updateActivityLogs() {
            // Find all visible thinking panels and check for NEW comments only
            document.querySelectorAll('.thinking-panel').forEach(panel => {
                if (panel.style.display !== 'none') {
                    const taskId = panel.id.replace('thinking-panel-', '');
                    const task = STATE.data?.tasks?.find(t => t.id === taskId);
                    if (task && task.comments) {
                        // Check if there are actually new comments
                        const hasNewComments = task.comments.some(c => !seenCommentIds.has(c.id));
                        if (hasNewComments) {
                            const contentEl = document.getElementById(`thinking-content-${taskId}`);
                            if (contentEl) {
                                contentEl.innerHTML = renderActivityLog(task.comments, panel.id);
                            }
                        }
                    }
                }
            });
        }
        
        function updateProcessingTimes() {
            // Update all processing time indicators without full re-render
            document.querySelectorAll('.processing-time').forEach(el => {
                const startedAt = el.dataset.startedAt;
                if (startedAt) {
                    const start = new Date(startedAt);
                    const now = new Date();
                    const minutesElapsed = Math.floor((now - start) / 60000);
                    const isTimeout = minutesElapsed >= 30;
                    const timeText = minutesElapsed < 1 ? 'gerade gestartet' : 
                                     minutesElapsed === 1 ? '1 Min' : `${minutesElapsed} Min`;
                    el.textContent = timeText;
                    el.className = 'processing-time' + (isTimeout ? ' timeout' : '');
                }
            });
        }

        // Schedule existing task (when dragged to Scheduled column)
        function openScheduleTaskModal(task) {
            const dialog = document.createElement('div');
            dialog.className = 'modal-overlay visible';
            dialog.id = 'schedule-existing-task-dialog';
            
            const now = new Date();
            const defaultDate = new Date(now.getTime() + 24 * 60 * 60 * 1000); // Tomorrow
            defaultDate.setHours(9, 0, 0, 0); // Default to 9:00 AM
            const dateStr = defaultDate.toISOString().slice(0, 16);
            
            dialog.innerHTML = `
                <div class="modal" style="max-width: 450px;">
                    <div class="modal-header">
                        <h2 class="modal-title">📅 Schedule Task</h2>
                        <button class="modal-close" onclick="closeScheduleExistingTaskDialog()">&times;</button>
                    </div>
                    <div class="modal-body">
                        <div class="form-group">
                            <label class="form-label">Task</label>
                            <div style="padding: 0.5rem; background: var(--bg-secondary); border-radius: 4px; font-weight: 500;">
                                ${task.title}
                            </div>
                        </div>
                        <div class="form-group">
                            <label class="form-label">When should this task be due?</label>
                            <input type="datetime-local" class="form-input" id="schedule-task-datetime" value="${dateStr}">
                        </div>
                    </div>
                    <div class="modal-footer">
                        <button class="btn btn-secondary" onclick="closeScheduleExistingTaskDialog()">Cancel</button>
                        <button class="btn btn-primary" onclick="confirmScheduleTask('${task.id}')">📅 Schedule</button>
                    </div>
                </div>
            `;
            document.body.appendChild(dialog);
        }
        
        function closeScheduleExistingTaskDialog() {
            const dialog = document.getElementById('schedule-existing-task-dialog');
            if (dialog) dialog.remove();
        }
        
        function confirmScheduleTask(taskId) {
            const datetime = document.getElementById('schedule-task-datetime').value;
            
            if (!datetime) {
                showToast('error', 'Please select a date and time');
                return;
            }
            
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task) return;
            
            const oldStatus = task.status;
            task.status = 'scheduled';
            task.scheduledAt = new Date(datetime).toISOString();
            task.updatedAt = new Date().toISOString();
            
            closeScheduleExistingTaskDialog();
            renderTasks();
            renderScheduledTasks();
            
            debouncedAutoSave(`Schedule "${task.title}" for ${new Date(datetime).toLocaleString()}`);
            showToast('success', `📅 Scheduled for ${new Date(datetime).toLocaleString()}`);
        }

        // === TASK 1: CRON DRAG & DROP ===
        let draggedCronId = null;
        
        function handleCronDragStart(event, cronId) {
            draggedCronId = cronId;
            event.target.classList.add('dragging');
            event.dataTransfer.effectAllowed = 'move';
            event.dataTransfer.setData('text/plain', 'cron:' + cronId);
        }
        
        function handleCronDragEnd(event) {
            event.target.classList.remove('dragging');
            draggedCronId = null;
            document.querySelectorAll('.column-tasks').forEach(col => {
                col.classList.remove('drag-over');
            });
        }
        
        function handleCronDragOver(event) {
            event.preventDefault();
            event.dataTransfer.dropEffect = 'move';
        }
        
        function handleCronDragLeave(event) {
            const rect = event.currentTarget.getBoundingClientRect();
            const x = event.clientX;
            const y = event.clientY;
            if (x < rect.left || x > rect.right || y < rect.top || y > rect.bottom) {
                event.currentTarget.classList.remove('drag-over');
            }
        }
        
        function handleCronDrop(event) {
            event.preventDefault();
            event.currentTarget.classList.remove('drag-over');
            // Crons dropped back on Recurring - do nothing
        }
        
        // Extended handleDrop for Cron drops
        const originalHandleDrop = handleDrop;
        handleDrop = function(event, newStatus) {
            event.preventDefault();
            const container = event.currentTarget;
            container.classList.remove('drag-over');
            
            const data = event.dataTransfer.getData('text/plain');
            
            // Check if it's a cron being dropped
            if (data.startsWith('cron:')) {
                const cronId = data.replace('cron:', '');
                const cron = STATE.crons?.find(c => c.id === cronId);
                
                if (!cron) return;
                
                if (newStatus === 'in_progress') {
                    // Execute cron via Gateway API
                    executeCronJob(cronId);
                } else if (newStatus === 'done') {
                    // Disable the cron
                    disableCronJob(cronId);
                } else if (newStatus === 'scheduled') {
                    // Convert cron to one-shot scheduled task
                    openCronToScheduledModal(cron);
                } else {
                    showToast('info', 'Drop on "In Progress" to execute, "Scheduled" to convert, "Done" to disable');
                }
                return;
            }
            
            // Regular task drop
            document.querySelectorAll('.task-card').forEach(card => {
                card.classList.remove('make-space-above', 'make-space-below');
            });

            if (!draggedTaskId || !STATE.user) return;

            const task = STATE.data.tasks.find(t => t.id === draggedTaskId);
            if (!task) return;

            const oldStatus = task.status;
            const statusChanged = task.status !== newStatus;
            
            // Check if this is a template-created task being moved to Done
            if (newStatus === 'done' && task.createdFromTemplate) {
                showTemplateExecutionDialog(draggedTaskId);
                draggedTaskId = null;
                return;
            }
            
            // If moving to Scheduled, show date picker modal
            if (newStatus === 'scheduled' && oldStatus !== 'scheduled') {
                openScheduleTaskModal(task);
                draggedTaskId = null;
                return;
            }
            
            task.status = newStatus;

            // Set completedAt when moving to done
            if (newStatus === 'done') {
                task.completedAt = new Date().toISOString();
            } else if (oldStatus === 'done') {
                delete task.completedAt;
            }
            
            // Clear processing state when moving OUT of in_progress
            if (oldStatus === 'in_progress' && newStatus !== 'in_progress') {
                task.processingStartedAt = null;
                task.processing = null;
            }

            // Calculate new sortOrder based on drop position
            const priorityOrder = { high: 0, medium: 1, low: 2 };
            let tasksInColumn = STATE.data.tasks
                .filter(t => t.status === newStatus && t.id !== task.id)
                .sort((a, b) => {
                    const prioA = priorityOrder[a.priority] ?? 1;
                    const prioB = priorityOrder[b.priority] ?? 1;
                    if (prioA !== prioB) return prioA - prioB;
                    return (a.sortOrder ?? 999999) - (b.sortOrder ?? 999999);
                });

            // Find insert position
            let insertIdx = tasksInColumn.length;
            if (dropTargetInfo?.insertBeforeId) {
                const targetIdx = tasksInColumn.findIndex(t => t.id === dropTargetInfo.insertBeforeId);
                if (targetIdx >= 0) insertIdx = targetIdx;
            }

            // Insert task at position
            tasksInColumn.splice(insertIdx, 0, task);

            // Recalculate sortOrder for all tasks in this column
            let currentPriority = null;
            let orderCounter = 0;
            tasksInColumn.forEach(t => {
                if (t.priority !== currentPriority) {
                    currentPriority = t.priority;
                    orderCounter = 0;
                }
                t.sortOrder = orderCounter++;
            });

            STATE.data.lastUpdated = new Date().toISOString();

            if (statusChanged) {
                STATE.data.activities = STATE.data.activities || [];
                STATE.data.activities.unshift({
                    type: 'moved',
                    actor: STATE.user?.login || 'User',
                    task: task.title,
                    from: oldStatus,
                    to: newStatus,
                    time: 'just now'
                });
                renderActivity();
            }

            renderTasksSmooth(oldStatus, newStatus, task.id);

            const action = statusChanged
                ? `Move "${task.title}" → ${newStatus}`
                : `Reorder "${task.title}"`;
            debouncedAutoSave(action);

            dropTargetInfo = null;
            lastDropTargetInfo = null;
        };
        
        // Create a temporary task in "In Progress" for cron execution
        function createCronExecutionTask(cron) {
            const taskId = `cron_exec_${cron.id}_${Date.now()}`;
            const task = {
                id: taskId,
                title: `🚀 ${cron.name}`,
                description: `Executing cron job...\n\nSchedule: ${cron.scheduleHuman || cron.schedule}`,
                status: 'in_progress',
                tags: ['cron-execution'],
                cronId: cron.id,
                isTemporary: true,
                createdAt: new Date().toISOString(),
                processing: true
            };
            STATE.data.tasks.push(task);
            renderTasks();
            return taskId;
        }
        
        // Remove temporary cron execution task
        function removeCronExecutionTask(cronId, moveToArchive = false) {
            const taskIndex = STATE.data.tasks.findIndex(t => t.cronId === cronId && t.isTemporary);
            if (taskIndex >= 0) {
                if (moveToArchive) {
                    const task = STATE.data.tasks[taskIndex];
                    task.status = 'done';
                    task.completedAt = new Date().toISOString();
                    task.archived = true;
                    task.archivedAt = new Date().toISOString();
                } else {
                    STATE.data.tasks.splice(taskIndex, 1);
                }
                renderTasks();
            }
        }
        
        async function executeCronJob(cronId) {
            const cron = STATE.crons?.find(c => c.id === cronId);
            if (!cron) return;
            
            const gatewayUrl = getGatewayUrl();
            
            // Create temporary task in "In Progress"
            const tempTaskId = createCronExecutionTask(cron);
            
            if (!gatewayUrl) {
                // No gateway available - mark as pending execution
                cron.pendingExecution = true;
                cron.pendingExecutionAt = new Date().toISOString();
                renderCrons();
                
                // Update task to show it's queued
                const task = STATE.data.tasks.find(t => t.id === tempTaskId);
                if (task) {
                    task.title = `⏳ ${cron.name}`;
                    task.description = `Queued for execution (Gateway offline)\n\nWill run on next sync.`;
                    task.processing = false;
                    renderTasks();
                }
                
                // Save to GitHub so sync-crons.sh can pick it up
                const saved = await saveCronsToGitHub(`Queue "${cron.name}" for execution`);
                if (saved) {
                    showToast('warning', `⏳ "${cron.name}" queued - will run on next sync`, 5000);
                } else {
                    showToast('error', `Gateway offline - cannot execute cron`, 5000);
                    delete cron.pendingExecution;
                    delete cron.pendingExecutionAt;
                    removeCronExecutionTask(cronId);
                }
                return;
            }
            
            showToast('info', `🚀 Executing "${cron.name}"...`);
            
            try {
                // Call Gateway via /tools/invoke to execute cron
                await gatewayInvoke('cron', { action: 'run', jobId: cronId });
                showToast('success', `✓ Cron "${cron.name}" started`);
                // Start polling for status
                pollCronStatus(cronId);
            } catch (e) {
                // Gateway not reachable - queue for later
                cron.pendingExecution = true;
                renderCrons();
                
                // Update task to show it's queued
                const task = STATE.data.tasks.find(t => t.id === tempTaskId);
                if (task) {
                    task.title = `⏳ ${cron.name}`;
                    task.description = `Queued for execution (Gateway offline)\n\nWill run on next sync.`;
                    task.processing = false;
                    renderTasks();
                }
                
                showToast('warning', `⏳ Gateway offline - "${cron.name}" queued for next sync`, 5000);
                await saveCronsToGitHub(`Queue "${cron.name}" for execution (gateway offline)`);
            }
        }
        
        let cronPollingIntervals = {};
        
        function pollCronStatus(cronId) {
            // Poll every 2 seconds
            if (cronPollingIntervals[cronId]) {
                clearInterval(cronPollingIntervals[cronId]);
            }
            
            cronPollingIntervals[cronId] = setInterval(async () => {
                try {
                    if (!(await loadCronsFromGateway())) await loadCronsFromGitHub();
                    const cron = STATE.crons?.find(c => c.id === cronId);
                    
                    if (cron && cron.lastStatus === 'ok') {
                        clearInterval(cronPollingIntervals[cronId]);
                        delete cronPollingIntervals[cronId];
                        showToast('success', `✅ Cron "${cron.name}" completed`);
                        // Remove temporary task from In Progress
                        removeCronExecutionTask(cronId);
                        renderCrons();
                    }
                } catch (e) {
                    console.log('Polling error:', e);
                }
            }, 2000);
            
            // Stop polling after 5 minutes
            setTimeout(() => {
                if (cronPollingIntervals[cronId]) {
                    clearInterval(cronPollingIntervals[cronId]);
                    delete cronPollingIntervals[cronId];
                }
            }, 5 * 60 * 1000);
        }
        
        async function disableCronJob(cronId) {
            const cron = STATE.crons?.find(c => c.id === cronId);
            if (!cron) return;
            
            const gatewayUrl = getGatewayUrl();
            if (!gatewayUrl) {
                showToast('info', `Run: openclaw cron update ${cronId} --disabled`, 8000);
                navigator.clipboard?.writeText(`openclaw cron update ${cronId} --disabled`);
                return;
            }
            
            try {
                await gatewayInvoke('cron', { action: 'update', jobId: cronId, patch: { enabled: false } });
                cron.enabled = false;
                renderCrons();
                showToast('success', `Disabled cron "${cron.name}"`);
            } catch (e) {
                showToast('info', `Run: openclaw cron update ${cronId} --disabled`, 8000);
            }
        }

        // === CRON TO SCHEDULED CONVERSION ===
        function openCronToScheduledModal(cron) {
            if (!STATE.user) {
                showToast('error', 'Login required');
                return;
            }
            
            // Calculate next run time as default
            const nextRun = cron.state?.nextRunAtMs ? new Date(cron.state.nextRunAtMs) : new Date(Date.now() + 24 * 60 * 60 * 1000);
            const dateStr = nextRun.toISOString().slice(0, 16);
            
            const dialog = document.createElement('div');
            dialog.className = 'modal-overlay visible';
            dialog.id = 'cron-to-scheduled-dialog';
            
            dialog.innerHTML = `
                <div class="modal" style="max-width: 500px;">
                    <div class="modal-header">
                        <h2 class="modal-title">📅 Convert to Scheduled Task</h2>
                        <button class="modal-close" onclick="closeCronToScheduledDialog()">&times;</button>
                    </div>
                    <div class="modal-body">
                        <div class="cron-info" style="background: var(--bg-tertiary); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
                            <div style="font-weight: 600; margin-bottom: 0.5rem;">${cron.emoji || '🔄'} ${escapeHtml(cron.name)}</div>
                            <div style="font-size: 0.875rem; color: var(--text-secondary);">${escapeHtml(cron.humanSchedule || cron.schedule || '')}</div>
                        </div>
                        <div class="form-group">
                            <label class="form-label">Run Once At</label>
                            <input type="datetime-local" class="form-input" id="cron-scheduled-datetime" value="${dateStr}">
                        </div>
                        <div class="form-group">
                            <label class="form-label">Original Cron Job</label>
                            <div style="display: flex; flex-direction: column; gap: 0.5rem; margin-top: 0.5rem;">
                                <label style="display: flex; align-items: center; gap: 0.5rem; cursor: pointer;">
                                    <input type="radio" name="cron-action" value="disable" checked>
                                    <span>Disable recurring cron</span>
                                </label>
                                <label style="display: flex; align-items: center; gap: 0.5rem; cursor: pointer;">
                                    <input type="radio" name="cron-action" value="keep">
                                    <span>Keep recurring cron active (create copy)</span>
                                </label>
                            </div>
                        </div>
                    </div>
                    <div class="modal-footer">
                        <button class="btn btn-secondary" onclick="closeCronToScheduledDialog()">Cancel</button>
                        <button class="btn btn-primary" onclick="convertCronToScheduled('${cron.id}')">Convert</button>
                    </div>
                </div>
            `;
            document.body.appendChild(dialog);
        }
        
        function closeCronToScheduledDialog() {
            const dialog = document.getElementById('cron-to-scheduled-dialog');
            if (dialog) dialog.remove();
        }
        
        async function convertCronToScheduled(cronId) {
            const cron = STATE.crons?.find(c => c.id === cronId);
            if (!cron) return;
            
            const datetime = document.getElementById('cron-scheduled-datetime').value;
            if (!datetime) {
                showToast('error', 'Please select a date and time');
                return;
            }
            
            const action = document.querySelector('input[name="cron-action"]:checked')?.value || 'disable';
            const scheduledAt = new Date(datetime).toISOString();
            const gatewayUrl = getGatewayUrl();
            
            // Create one-shot cron via Gateway API
            if (gatewayUrl) {
                try {
                    // Create new one-shot cron via /tools/invoke
                    const result = await gatewayInvoke('cron', { 
                        action: 'add',
                        job: {
                            name: cron.name + ' (one-time)',
                            schedule: { kind: 'at', at: new Date(datetime).toISOString() },
                            sessionTarget: cron.sessionTarget || 'main',
                            payload: cron.payload,
                            enabled: true
                        }
                    });
                    
                    {
                        const newCronData = extractInvokeData(result);
                        
                        // Optionally disable original cron
                        if (action === 'disable') {
                            await gatewayInvoke('cron', { action: 'update', jobId: cronId, patch: { enabled: false } });
                            cron.enabled = false;
                        }
                        
                        // Create task in Scheduled column for UI visibility
                        const scheduledTask = {
                            id: 'cron_scheduled_' + (newCronData.id || Date.now()),
                            title: (cron.emoji || '🔄') + ' ' + cron.name,
                            description: `Converted from recurring cron job.\n\nOriginal schedule: ${cron.humanSchedule || cron.schedule || 'N/A'}\n\nThis will run once at the scheduled time.`,
                            status: 'scheduled',
                            scheduledAt: scheduledAt,
                            priority: 'medium',
                            project: 'crons',
                            tags: ['cron-converted', 'scheduled'],
                            subtasks: [],
                            cronJobId: newCronData.id || null,  // Link to Gateway cron
                            originalCronId: cronId,             // Reference to original recurring cron
                            createdAt: new Date().toISOString()
                        };
                        STATE.data.tasks.push(scheduledTask);
                        renderScheduledTasks();
                        renderCrons();  // Update cron display (especially if disabled)
                        debouncedAutoSave(`Convert cron "${cron.name}" to scheduled task`);
                        
                        closeCronToScheduledDialog();
                        showToast('success', `📅 Scheduled for ${new Date(scheduledAt).toLocaleString()}`);
                    }
                } catch (e) {
                    console.error('Convert cron error:', e);
                    showToast('error', 'Gateway connection failed');
                }
            } else {
                // Fallback: Create scheduled task locally (will sync when Gateway is available)
                const scheduledTask = {
                    id: 'cron_scheduled_' + Date.now(),
                    title: (cron.emoji || '🔄') + ' ' + cron.name,
                    description: `Converted from recurring cron job.\n\nOriginal schedule: ${cron.humanSchedule || cron.schedule || 'N/A'}\n\n⚠️ Gateway offline - will be synced when available.`,
                    status: 'scheduled',
                    scheduledAt: scheduledAt,
                    priority: 'medium',
                    project: 'crons',
                    tags: ['cron-converted', 'scheduled', 'pending-sync'],
                    subtasks: [],
                    originalCronId: cronId,
                    pendingGatewaySync: true,  // Flag for sync when Gateway comes online
                    createdAt: new Date().toISOString()
                };
                
                STATE.data.tasks.push(scheduledTask);
                
                // Mark original cron for disable if requested
                if (action === 'disable') {
                    cron.pendingDisable = true;
                }
                
                renderScheduledTasks();
                renderCrons();
                debouncedAutoSave(`Convert cron "${cron.name}" to scheduled task (offline)`);
                
                closeCronToScheduledDialog();
                showToast('warning', `📅 Scheduled locally - Gateway offline, will sync when available`, 5000);
            }
        }

        // === TASK 2: CRON EDITOR ===
        function openCronDetail(cronId) {
            const cron = STATE.crons?.find(c => c.id === cronId);
            if (!cron) {
                showToast('error', 'Cron not found');
                return;
            }
            
            const dialog = document.createElement('div');
            dialog.className = 'modal-overlay visible';
            dialog.id = 'cron-editor-dialog';
            dialog.innerHTML = `
                <div class="modal" style="max-width: 550px;">
                    <div class="modal-header">
                        <h2 class="modal-title">🔄 Edit Cron Job</h2>
                        <button class="modal-close" onclick="closeCronEditor()">&times;</button>
                    </div>
                    <div class="modal-body">
                        <div class="form-group">
                            <label class="form-label">Name</label>
                            <input type="text" class="form-input" id="cron-name" value="${escapeHtml(cron.name)}">
                        </div>
                        <div class="form-group">
                            <label class="form-label">Prompt / Command</label>
                            <textarea class="form-input" id="cron-prompt" rows="4" placeholder="What should this cron do?">${escapeHtml(cron.prompt || '')}</textarea>
                        </div>
                        <div class="form-group">
                            <label class="form-label">Schedule</label>
                            <div id="cron-schedule-picker" style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 0.5rem; margin-bottom: 0.75rem;">
                                <button type="button" class="btn btn-secondary cron-type-btn" data-type="daily" onclick="setCronScheduleType('daily')">📅 Daily</button>
                                <button type="button" class="btn btn-secondary cron-type-btn" data-type="weekly" onclick="setCronScheduleType('weekly')">📆 Weekly</button>
                                <button type="button" class="btn btn-secondary cron-type-btn" data-type="monthly" onclick="setCronScheduleType('monthly')">🗓️ Monthly</button>
                                <button type="button" class="btn btn-secondary cron-type-btn" data-type="custom" onclick="setCronScheduleType('custom')">⚙️ Custom</button>
                            </div>
                            <div style="display: flex; gap: 0.75rem; flex-wrap: wrap; align-items: center;">
                                <div id="cron-time-group" style="display: flex; align-items: center; gap: 0.5rem;">
                                    <label style="font-size: 0.85rem; color: var(--text-secondary);">Time:</label>
                                    <input type="time" class="form-input" id="cron-time" style="width: auto;" value="${extractTimeFromCron(cron.schedule)}">
                                </div>
                                <div id="cron-weekday-group" style="display: none; align-items: center; gap: 0.5rem;">
                                    <label style="font-size: 0.85rem; color: var(--text-secondary);">Day:</label>
                                    <select class="form-input" id="cron-weekday" style="width: auto;">
                                        <option value="1">Monday</option>
                                        <option value="2">Tuesday</option>
                                        <option value="3">Wednesday</option>
                                        <option value="4">Thursday</option>
                                        <option value="5">Friday</option>
                                        <option value="6">Saturday</option>
                                        <option value="0">Sunday</option>
                                    </select>
                                </div>
                                <div id="cron-monthday-group" style="display: none; align-items: center; gap: 0.5rem;">
                                    <label style="font-size: 0.85rem; color: var(--text-secondary);">Day of Month:</label>
                                    <input type="number" class="form-input" id="cron-monthday" style="width: 80px;" min="1" max="31" value="1">
                                </div>
                            </div>
                            <div id="cron-custom-group" style="display: none; margin-top: 0.5rem;">
                                <input type="text" class="form-input" id="cron-schedule" value="${cron.schedule}" placeholder="0 8 * * *">
                            </div>
                            <div class="form-hint" id="cron-schedule-hint" style="margin-top: 0.5rem;">
                                <strong id="cron-schedule-preview">${cron.scheduleHuman || cronToHuman(cron.schedule)}</strong>
                            </div>
                            <div id="cron-validation-error" style="color: var(--accent-red); font-size: 0.8rem; margin-top: 0.25rem; display: none;"></div>
                        </div>
                        <div class="form-group">
                            <label class="form-label">Timezone</label>
                            <select class="form-input" id="cron-timezone">
                                <option value="Europe/Berlin" ${cron.timezone === 'Europe/Berlin' ? 'selected' : ''}>Europe/Berlin</option>
                                <option value="UTC" ${cron.timezone === 'UTC' ? 'selected' : ''}>UTC</option>
                                <option value="America/New_York" ${cron.timezone === 'America/New_York' ? 'selected' : ''}>America/New_York</option>
                                <option value="America/Los_Angeles" ${cron.timezone === 'America/Los_Angeles' ? 'selected' : ''}>America/Los_Angeles</option>
                                <option value="Asia/Tokyo" ${cron.timezone === 'Asia/Tokyo' ? 'selected' : ''}>Asia/Tokyo</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label class="form-label">Project</label>
                            <select class="form-input" id="cron-project">
                                <option value="">— No Project —</option>
                                ${(STATE.data?.projects || []).map(p => 
                                    `<option value="${p.id}" ${cron.project === p.id ? 'selected' : ''}>${p.icon || ''} ${p.name}</option>`
                                ).join('')}
                            </select>
                        </div>
                        <div class="form-group">
                            <label class="form-label">Tags</label>
                            <div id="cron-tags-chips" class="tags-chips-container" style="display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 8px;"></div>
                            <div style="display: flex; gap: 8px;">
                                <input type="text" class="form-input" id="new-cron-tag-input" placeholder="Add tag..." style="flex: 1;" onkeydown="if(event.key==='Enter'){event.preventDefault();addCronTag();}">
                                <button class="btn btn-secondary btn-small" onclick="addCronTag()">+ Add</button>
                            </div>
                        </div>
                        <div class="form-group">
                            <label style="display: flex; align-items: center; gap: 0.5rem; cursor: pointer;">
                                <input type="checkbox" id="cron-enabled" ${cron.enabled ? 'checked' : ''}>
                                <span>Enabled</span>
                            </label>
                        </div>
                        <div class="form-group" style="background: var(--bg-secondary); padding: 1rem; border-radius: 8px;">
                            <label class="form-label" style="margin-bottom: 0.5rem;">📅 Next Run</label>
                            <div id="cron-next-runs" style="font-size: 0.85rem; color: var(--text-secondary);">
                                ${generateNextRuns(cron.schedule, cron.timezone)}
                            </div>
                        </div>
                        <div class="form-group">
                            <button class="btn btn-secondary btn-small" onclick="toggleCronHistory('${cronId}')" style="width: 100%;">
                                📋 Run History
                            </button>
                            <div id="cron-history" style="display: none; margin-top: 0.75rem; background: var(--bg-secondary); padding: 1rem; border-radius: 8px; max-height: 300px; overflow-y: auto;">
                                <div id="cron-history-content" style="font-size: 0.85rem;">Loading...</div>
                            </div>
                        </div>
                    </div>
                    <div class="modal-footer">
                        <button class="btn btn-secondary" style="margin-right: auto;" onclick="convertCronToTask('${cronId}')">📋 As Task</button>
                        <button class="btn btn-secondary btn-small" onclick="duplicateCronJob('${cronId}')" title="Duplicate this cron job">📄 Duplicate</button>
                        <button class="btn btn-danger btn-small" onclick="deleteCronJob('${cronId}')" title="Delete this cron job">🗑️ Delete</button>
                        <button class="btn btn-secondary" onclick="closeCronEditor()">Cancel</button>
                        <button class="btn btn-primary" onclick="saveCronChanges('${cronId}')">Save Changes</button>
                    </div>
                </div>
            `;
            document.body.appendChild(dialog);
            
            // Initialize schedule picker based on current cron
            initCronSchedulePicker(cron.schedule);
            
            // Initialize tags
            currentCronTags = [...(cron.tags || [])];
            renderCronTagChips();
            
            // Add event listeners for schedule changes
            document.getElementById('cron-time')?.addEventListener('change', updateCronFromPicker);
            document.getElementById('cron-weekday')?.addEventListener('change', updateCronFromPicker);
            document.getElementById('cron-monthday')?.addEventListener('change', updateCronFromPicker);
            document.getElementById('cron-schedule')?.addEventListener('input', function() {
                validateCronSchedule(this.value);
            });
        }
        
        function extractTimeFromCron(schedule) {
            const parts = schedule.trim().split(/\s+/);
            if (parts.length >= 2) {
                const minute = parts[0].padStart(2, '0');
                const hour = parts[1].padStart(2, '0');
                if (!isNaN(parseInt(minute)) && !isNaN(parseInt(hour))) {
                    return `${hour}:${minute}`;
                }
            }
            return '08:00';
        }
        
        function detectCronType(schedule) {
            const parts = schedule.trim().split(/\s+/);
            if (parts.length !== 5) return 'custom';
            const [minute, hour, day, month, weekday] = parts;
            
            if (day === '*' && month === '*' && weekday === '*') return 'daily';
            if (day === '*' && month === '*' && weekday !== '*') return 'weekly';
            if (day !== '*' && month === '*' && weekday === '*') return 'monthly';
            return 'custom';
        }
        
        function initCronSchedulePicker(schedule) {
            const type = detectCronType(schedule);
            const parts = schedule.trim().split(/\s+/);
            
            // Highlight the active type button
            document.querySelectorAll('.cron-type-btn').forEach(btn => {
                btn.classList.toggle('btn-primary', btn.dataset.type === type);
                btn.classList.toggle('btn-secondary', btn.dataset.type !== type);
            });
            
            // Show/hide relevant fields
            document.getElementById('cron-time-group').style.display = type !== 'custom' ? 'flex' : 'none';
            document.getElementById('cron-weekday-group').style.display = type === 'weekly' ? 'flex' : 'none';
            document.getElementById('cron-monthday-group').style.display = type === 'monthly' ? 'flex' : 'none';
            document.getElementById('cron-custom-group').style.display = type === 'custom' ? 'block' : 'none';
            
            // Set values from current schedule
            if (type === 'weekly' && parts.length === 5) {
                document.getElementById('cron-weekday').value = parts[4];
            }
            if (type === 'monthly' && parts.length === 5) {
                document.getElementById('cron-monthday').value = parts[2];
            }
            
            window.cronEditorType = type;
        }
        
        function setCronScheduleType(type) {
            window.cronEditorType = type;
            
            // Update button states
            document.querySelectorAll('.cron-type-btn').forEach(btn => {
                btn.classList.toggle('btn-primary', btn.dataset.type === type);
                btn.classList.toggle('btn-secondary', btn.dataset.type !== type);
            });
            
            // Show/hide fields
            document.getElementById('cron-time-group').style.display = type !== 'custom' ? 'flex' : 'none';
            document.getElementById('cron-weekday-group').style.display = type === 'weekly' ? 'flex' : 'none';
            document.getElementById('cron-monthday-group').style.display = type === 'monthly' ? 'flex' : 'none';
            document.getElementById('cron-custom-group').style.display = type === 'custom' ? 'block' : 'none';
            
            updateCronFromPicker();
        }
        
        function updateCronFromPicker() {
            const type = window.cronEditorType || 'daily';
            const time = document.getElementById('cron-time')?.value || '08:00';
            const [hour, minute] = time.split(':').map(s => parseInt(s, 10));
            
            let schedule;
            let scheduleDesc;
            
            if (type === 'daily') {
                schedule = `${minute} ${hour} * * *`;
                scheduleDesc = `Daily at ${time}`;
            } else if (type === 'weekly') {
                const weekday = document.getElementById('cron-weekday')?.value || '1';
                const dayNames = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
                schedule = `${minute} ${hour} * * ${weekday}`;
                scheduleDesc = `Every ${dayNames[parseInt(weekday)]} at ${time}`;
            } else if (type === 'monthly') {
                const monthday = document.getElementById('cron-monthday')?.value || '1';
                schedule = `${minute} ${hour} ${monthday} * *`;
                scheduleDesc = `Monthly on day ${monthday} at ${time}`;
            } else {
                schedule = document.getElementById('cron-schedule')?.value || '0 8 * * *';
                scheduleDesc = cronToHuman(schedule);
            }
            
            // Update hidden cron-schedule field if not in custom mode
            if (type !== 'custom') {
                const scheduleInput = document.getElementById('cron-schedule');
                if (scheduleInput) scheduleInput.value = schedule;
            }
            
            // Update preview
            const preview = document.getElementById('cron-schedule-preview');
            if (preview) preview.textContent = scheduleDesc;
            
            // Update next runs
            const nextRunsEl = document.getElementById('cron-next-runs');
            const timezone = document.getElementById('cron-timezone')?.value || 'Europe/Berlin';
            if (nextRunsEl) nextRunsEl.innerHTML = generateNextRuns(schedule, timezone);
        }
        
        async function deleteCronJob(cronId) {
            if (!confirm('Are you sure you want to delete this cron job? This action cannot be undone.')) {
                return;
            }
            
            const gatewayUrl = getGatewayUrl();
            
            if (gatewayUrl) {
                try {
                    await gatewayInvoke('cron', { action: 'remove', jobId: cronId });
                    showToast('success', 'Cron job deleted');
                    STATE.crons = STATE.crons.filter(c => c.id !== cronId);
                    closeCronEditor();
                    renderCrons();
                } catch (err) {
                    showToast('error', 'Failed to delete: ' + err.message);
                }
            } else {
                // Local only - remove from STATE
                STATE.crons = STATE.crons.filter(c => c.id !== cronId);
                showToast('success', 'Cron job deleted locally');
                closeCronEditor();
                renderCrons();
            }
        }
        
        async function toggleCronHistory(cronId) {
            const historyDiv = document.getElementById('cron-history');
            const contentDiv = document.getElementById('cron-history-content');
            
            if (historyDiv.style.display === 'none') {
                historyDiv.style.display = 'block';
                contentDiv.innerHTML = '<span style="color: var(--text-secondary);">Loading...</span>';
                
                let runs = [];
                
                // First try: Load from synced cron-runs.json (GitHub)
                if (STATE.cronRuns && STATE.cronRuns[cronId]) {
                    runs = STATE.cronRuns[cronId];
                } else {
                    // Try loading from GitHub
                    try {
                        const runsData = await loadCronRunsFromGitHub();
                        if (runsData && runsData[cronId]) {
                            runs = runsData[cronId];
                        }
                    } catch (e) {
                        console.log('Could not load runs from GitHub:', e);
                    }
                }
                
                // Second try: Gateway API via /tools/invoke (if configured)
                const gatewayUrl = getGatewayUrl();
                if (gatewayUrl && runs.length === 0) {
                    try {
                        const result = await gatewayInvoke('cron', { action: 'runs', jobId: cronId });
                        const data = extractInvokeData(result);
                        runs = data.entries || [];
                    } catch (e) {
                        console.log('Gateway not available:', e);
                    }
                }
                
                // Render runs
                if (runs.length === 0) {
                    contentDiv.innerHTML = '<span style="color: var(--text-secondary);">No runs yet</span>';
                } else {
                    contentDiv.innerHTML = runs.slice(0, 10).map(run => {
                        const date = new Date(run.ts || run.runAtMs);
                        const statusIcon = run.status === 'ok' ? '✅' : '❌';
                        const duration = run.durationMs ? `${(run.durationMs / 1000).toFixed(1)}s` : '-';
                        const dateStr = date.toLocaleString('de-DE', { 
                            day: '2-digit', month: '2-digit', year: '2-digit',
                            hour: '2-digit', minute: '2-digit'
                        });
                        const summary = run.summary ? run.summary.substring(0, 100) + (run.summary.length > 100 ? '...' : '') : '';
                        
                        return `
                            <div style="padding: 0.5rem 0; border-bottom: 1px solid var(--border); ${runs.indexOf(run) === runs.length - 1 ? 'border-bottom: none;' : ''}">
                                <div style="display: flex; justify-content: space-between; align-items: center;">
                                    <span>${statusIcon} ${dateStr}</span>
                                    <span style="color: var(--text-secondary);">${duration}</span>
                                </div>
                                ${summary ? `<div style="color: var(--text-secondary); font-size: 0.8rem; margin-top: 0.25rem; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">${escapeHtml(summary.replace(/\n/g, ' '))}</div>` : ''}
                            </div>
                        `;
                    }).join('');
                }
            } else {
                historyDiv.style.display = 'none';
            }
        }
        
        async function loadCronRunsFromGitHub() {
            if (!STATE.githubToken || !STATE.repoOwner || !STATE.repoName) {
                return null;
            }
            
            try {
                const response = await fetch(
                    `https://api.github.com/repos/${STATE.repoOwner}/${STATE.repoName}/contents/data/cron-runs.json`,
                    {
                        headers: {
                            'Authorization': `Bearer ${STATE.githubToken}`,
                            'Accept': 'application/vnd.github.v3+json'
                        }
                    }
                );
                
                if (response.ok) {
                    const data = await response.json();
                    const content = JSON.parse(atob(data.content));
                    STATE.cronRuns = content.runs || {};
                    return STATE.cronRuns;
                }
            } catch (e) {
                console.log('Failed to load cron runs from GitHub:', e);
            }
            return null;
        }
        
        async function duplicateCronJob(cronId) {
            const cron = STATE.crons?.find(c => c.id === cronId);
            if (!cron) {
                showToast('error', 'Cron not found');
                return;
            }
            
            const newCron = {
                ...cron,
                id: crypto.randomUUID ? crypto.randomUUID() : 'cron_' + Date.now(),
                name: cron.name + ' (Copy)',
                enabled: false, // Start disabled to avoid immediate execution
                createdAt: new Date().toISOString()
            };
            
            const gatewayUrl = getGatewayUrl();
            
            if (gatewayUrl) {
                try {
                    const result = await gatewayInvoke('cron', {
                        action: 'add',
                        job: {
                            name: newCron.name,
                            schedule: newCron.schedule ? { kind: 'cron', expr: newCron.schedule, tz: newCron.timezone } : undefined,
                            sessionTarget: newCron.sessionTarget || 'main',
                            payload: newCron.payload,
                            enabled: newCron.enabled !== false
                        }
                    });
                    const created = extractInvokeData(result);
                    STATE.crons.push(created.job || created);
                    showToast('success', `Duplicated as "${newCron.name}"`);
                    closeCronEditor();
                    renderCrons();
                    setTimeout(() => openCronEditor(created.job?.id || created.id), 300);
                } catch (err) {
                    showToast('error', 'Failed to duplicate: ' + err.message);
                }
            } else {
                // Local only
                STATE.crons = STATE.crons || [];
                STATE.crons.push(newCron);
                showToast('success', `Duplicated as "${newCron.name}" (local only)`);
                closeCronEditor();
                renderCrons();
                setTimeout(() => openCronEditor(newCron.id), 300);
            }
        }
        
        function escapeHtml(text) {
            if (!text) return '';
            return text.replace(/&/g, '&amp;')
                       .replace(/</g, '&lt;')
                       .replace(/>/g, '&gt;')
                       .replace(/"/g, '&quot;');
        }
        
        function validateCronSchedule(schedule) {
            const errorEl = document.getElementById('cron-validation-error');
            const hintEl = document.getElementById('cron-schedule-hint');
            const nextRunsEl = document.getElementById('cron-next-runs');
            
            // Simple cron validation (5 fields)
            const parts = schedule.trim().split(/\s+/);
            if (parts.length !== 5) {
                errorEl.textContent = 'Cron expression must have 5 fields (minute hour day month weekday)';
                errorEl.style.display = 'block';
                return false;
            }
            
            // Validate each field
            const ranges = [
                { min: 0, max: 59, name: 'minute' },
                { min: 0, max: 23, name: 'hour' },
                { min: 1, max: 31, name: 'day' },
                { min: 1, max: 12, name: 'month' },
                { min: 0, max: 7, name: 'weekday' }
            ];
            
            for (let i = 0; i < 5; i++) {
                if (!isValidCronField(parts[i], ranges[i])) {
                    errorEl.textContent = `Invalid ${ranges[i].name} field: ${parts[i]}`;
                    errorEl.style.display = 'block';
                    return false;
                }
            }
            
            errorEl.style.display = 'none';
            const humanReadable = cronToHuman(schedule);
            hintEl.innerHTML = `Human readable: <strong>${humanReadable}</strong>`;
            nextRunsEl.innerHTML = generateNextRuns(schedule, document.getElementById('cron-timezone')?.value || 'Europe/Berlin');
            return true;
        }
        
        function isValidCronField(field, range) {
            if (field === '*') return true;
            if (field.includes('/')) {
                const [base, step] = field.split('/');
                if (base !== '*' && !isValidCronField(base, range)) return false;
                const stepNum = parseInt(step);
                return !isNaN(stepNum) && stepNum > 0;
            }
            if (field.includes('-')) {
                const [start, end] = field.split('-').map(Number);
                return !isNaN(start) && !isNaN(end) && start >= range.min && end <= range.max && start <= end;
            }
            if (field.includes(',')) {
                return field.split(',').every(f => isValidCronField(f.trim(), range));
            }
            const num = parseInt(field);
            return !isNaN(num) && num >= range.min && num <= range.max;
        }
        
        function cronToHuman(schedule) {
            const parts = schedule.trim().split(/\s+/);
            if (parts.length !== 5) return schedule;
            
            const [minute, hour, day, month, weekday] = parts;
            
            // Simple patterns
            if (minute !== '*' && hour !== '*' && day === '*' && month === '*' && weekday === '*') {
                return `Daily at ${hour.padStart(2, '0')}:${minute.padStart(2, '0')}`;
            }
            if (minute !== '*' && hour !== '*' && day === '*' && month === '*' && weekday !== '*') {
                const days = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
                const dayName = days[parseInt(weekday)] || weekday;
                return `${dayName} at ${hour.padStart(2, '0')}:${minute.padStart(2, '0')}`;
            }
            if (minute === '0' && hour === '*' && day === '*' && month === '*' && weekday === '*') {
                return 'Every hour';
            }
            if (minute.includes('/')) {
                const interval = minute.split('/')[1];
                return `Every ${interval} minutes`;
            }
            
            return schedule;
        }
        
        function generateNextRuns(schedule, timezone) {
            try {
                const runs = [];
                const now = new Date();
                
                const parts = schedule.trim().split(/\s+/);
                if (parts.length !== 5) return 'Invalid schedule';
                
                const [cronMin, cronHour, cronDay, cronMonth, cronWeekday] = parts;
                
                // Parse fixed values from cron
                const targetMin = cronMin !== '*' ? parseInt(cronMin) : null;
                const targetHour = cronHour !== '*' ? parseInt(cronHour) : null;
                const targetDay = cronDay !== '*' ? parseInt(cronDay) : null;
                const targetWeekday = cronWeekday !== '*' ? parseInt(cronWeekday) : null;
                
                // Start from now, but set to target time if fixed
                let checkDate = new Date(now);
                if (targetMin !== null) checkDate.setMinutes(targetMin, 0, 0);
                if (targetHour !== null) checkDate.setHours(targetHour);
                
                // If this time already passed today, start tomorrow
                if (checkDate <= now) {
                    checkDate.setDate(checkDate.getDate() + 1);
                }
                
                // Find next run (max 365 days search)
                for (let i = 0; i < 365 && runs.length < 1; i++) {
                    const day = checkDate.getDate();
                    const month = checkDate.getMonth() + 1;
                    const weekday = checkDate.getDay();
                    
                    const dayMatch = cronDay === '*' || parseInt(cronDay) === day;
                    const monthMatch = cronMonth === '*' || parseInt(cronMonth) === month;
                    const weekdayMatch = cronWeekday === '*' || parseInt(cronWeekday) === weekday;
                    
                    if (dayMatch && monthMatch && weekdayMatch) {
                        runs.push(checkDate.toLocaleString('de-DE', { 
                            weekday: 'short', 
                            day: '2-digit', 
                            month: '2-digit', 
                            hour: '2-digit', 
                            minute: '2-digit' 
                        }));
                    }
                    
                    // Move to next day
                    checkDate.setDate(checkDate.getDate() + 1);
                }
                
                return runs.length > 0 ? runs[0] : 'Could not calculate next run';
            } catch (e) {
                console.error('generateNextRuns error:', e);
                return 'Error calculating runs';
            }
        }
        
        function matchesCronField(field, value) {
            if (field === '*') return true;
            if (field.includes('/')) {
                const [base, step] = field.split('/');
                const stepNum = parseInt(step);
                if (base === '*') return value % stepNum === 0;
                return false; // Simplified
            }
            if (field.includes(',')) {
                return field.split(',').some(f => matchesCronField(f.trim(), value));
            }
            if (field.includes('-')) {
                const [start, end] = field.split('-').map(Number);
                return value >= start && value <= end;
            }
            return parseInt(field) === value;
        }
        
        function closeCronEditor() {
            const dialog = document.getElementById('cron-editor-dialog');
            if (dialog) dialog.remove();
        }
        
        async function saveCronChanges(cronId) {
            // Ensure schedule is updated from picker before reading
            updateCronFromPicker();
            
            const name = document.getElementById('cron-name').value.trim();
            const prompt = document.getElementById('cron-prompt').value.trim();
            const schedule = document.getElementById('cron-schedule').value.trim();
            const timezone = document.getElementById('cron-timezone').value;
            const project = document.getElementById('cron-project')?.value || '';
            const enabled = document.getElementById('cron-enabled').checked;
            const tags = [...currentCronTags];
            
            if (!name) {
                showToast('error', 'Name is required');
                return;
            }
            
            if (!validateCronSchedule(schedule)) {
                showToast('error', 'Invalid cron schedule');
                return;
            }
            
            const gatewayUrl = getGatewayUrl();
            console.log('[saveCronChanges] gatewayUrl:', gatewayUrl, 'cronId:', cronId);
            if (!gatewayUrl) {
                // Save locally and show CLI command
                const cron = STATE.crons?.find(c => c.id === cronId);
                if (cron) {
                    cron.name = name;
                    cron.prompt = prompt;
                    cron.schedule = schedule;
                    cron.scheduleHuman = cronToHuman(schedule);
                    cron.timezone = timezone;
                    cron.project = project;
                    cron.tags = tags;
                    cron.enabled = enabled;
                }
                closeCronEditor();
                renderCrons();
                showToast('info', 'No Gateway URL configured. Changes saved locally only.');
                return;
            }
            
            try {
                const token = localStorage.getItem(`gateway_token_${btoa(gatewayUrl)}`) || '';
                console.log('[saveCronChanges] token present:', !!token, 'key:', `gateway_token_${btoa(gatewayUrl)}`);
                await gatewayInvoke('cron', { 
                    action: 'update', 
                    jobId: cronId, 
                    patch: { name, schedule: { kind: 'cron', expr: schedule, tz: timezone }, enabled } 
                });
                
                {
                    const cron = STATE.crons?.find(c => c.id === cronId);
                    if (cron) {
                        cron.name = name;
                        cron.prompt = prompt;
                        cron.schedule = schedule;
                        cron.scheduleHuman = cronToHuman(schedule);
                        cron.timezone = timezone;
                        cron.project = project;
                        cron.tags = tags;
                        cron.enabled = enabled;
                    }
                    closeCronEditor();
                    renderCrons();
                    showToast('success', `Cron "${name}" updated`);
                }
            } catch (e) {
                console.error('saveCronChanges error:', e);
                showToast('error', 'Gateway error: ' + (e.message || 'unknown') + '. Changes saved locally only.');
                const cron = STATE.crons?.find(c => c.id === cronId);
                if (cron) {
                    cron.name = name;
                    cron.prompt = prompt;
                    cron.schedule = schedule;
                    cron.scheduleHuman = cronToHuman(schedule);
                    cron.timezone = timezone;
                    cron.tags = tags;
                    cron.enabled = enabled;
                }
                closeCronEditor();
                renderCrons();
            }
        }

        // === TASK 3: TASK → CRON ===
        function openTaskToCronWizard(taskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task) return;
            
            const dialog = document.createElement('div');
            dialog.className = 'modal-overlay visible';
            dialog.id = 'task-to-cron-wizard';
            dialog.innerHTML = `
                <div class="modal" style="max-width: 500px;">
                    <div class="modal-header">
                        <h2 class="modal-title">⏰ Convert to Cron</h2>
                        <button class="modal-close" onclick="closeTaskToCronWizard()">&times;</button>
                    </div>
                    <div class="modal-body">
                        <div class="steps" style="margin-bottom: 1rem;">
                            <div class="step">
                                <span class="step-number">1</span>
                                <div class="step-content">
                                    <div class="step-title">Choose Schedule Type</div>
                                </div>
                            </div>
                        </div>
                        
                        <div id="wizard-step-1">
                            <div style="display: grid; gap: 0.5rem;">
                                <button class="btn btn-secondary" style="justify-content: flex-start;" onclick="setScheduleType('daily')">
                                    📅 Daily
                                </button>
                                <button class="btn btn-secondary" style="justify-content: flex-start;" onclick="setScheduleType('weekly')">
                                    📆 Weekly
                                </button>
                                <button class="btn btn-secondary" style="justify-content: flex-start;" onclick="setScheduleType('monthly')">
                                    🗓️ Monthly
                                </button>
                                <button class="btn btn-secondary" style="justify-content: flex-start;" onclick="setScheduleType('custom')">
                                    ⚙️ Custom Cron Expression
                                </button>
                            </div>
                        </div>
                        
                        <div id="wizard-step-2" style="display: none;">
                            <div class="form-group">
                                <label class="form-label">Time</label>
                                <input type="time" class="form-input" id="wizard-time" value="08:00">
                            </div>
                            <div class="form-group" id="wizard-weekday-group" style="display: none;">
                                <label class="form-label">Day of Week</label>
                                <select class="form-input" id="wizard-weekday">
                                    <option value="1">Monday</option>
                                    <option value="2">Tuesday</option>
                                    <option value="3">Wednesday</option>
                                    <option value="4">Thursday</option>
                                    <option value="5">Friday</option>
                                    <option value="6">Saturday</option>
                                    <option value="0">Sunday</option>
                                </select>
                            </div>
                            <div class="form-group" id="wizard-monthday-group" style="display: none;">
                                <label class="form-label">Day of Month</label>
                                <input type="number" class="form-input" id="wizard-monthday" min="1" max="31" value="1">
                            </div>
                            <div class="form-group" id="wizard-custom-group" style="display: none;">
                                <label class="form-label">Cron Expression</label>
                                <input type="text" class="form-input" id="wizard-custom-cron" placeholder="0 8 * * *">
                            </div>
                        </div>
                        
                        <div id="wizard-step-3" style="display: none;">
                            <div class="form-group">
                                <label class="form-label">Cron Name</label>
                                <input type="text" class="form-input" id="cron-wizard-title" value="${task.title}">
                            </div>
                            <div style="background: var(--bg-secondary); padding: 1rem; border-radius: 8px;">
                                <strong>Summary:</strong>
                                <div id="wizard-summary" style="margin-top: 0.5rem; color: var(--text-secondary);"></div>
                            </div>
                        </div>
                    </div>
                    <div class="modal-footer">
                        <button class="btn btn-secondary" id="wizard-back" onclick="wizardBack()" style="display: none;">Back</button>
                        <button class="btn btn-secondary" onclick="closeTaskToCronWizard()">Cancel</button>
                        <button class="btn btn-primary" id="wizard-next" onclick="wizardNext('${taskId}')" style="display: none;">Next</button>
                        <button class="btn btn-primary" id="wizard-create" onclick="createCronFromTask('${taskId}')" style="display: none;">Create Cron</button>
                    </div>
                </div>
            `;
            document.body.appendChild(dialog);
            
            window.wizardState = { step: 1, type: null, taskId };
        }
        
        function setScheduleType(type) {
            window.wizardState.type = type;
            document.getElementById('wizard-step-1').style.display = 'none';
            document.getElementById('wizard-step-2').style.display = 'block';
            document.getElementById('wizard-back').style.display = 'inline-flex';
            document.getElementById('wizard-next').style.display = 'inline-flex';
            
            // Show relevant fields
            document.getElementById('wizard-weekday-group').style.display = type === 'weekly' ? 'block' : 'none';
            document.getElementById('wizard-monthday-group').style.display = type === 'monthly' ? 'block' : 'none';
            document.getElementById('wizard-custom-group').style.display = type === 'custom' ? 'block' : 'none';
            
            window.wizardState.step = 2;
        }
        
        function wizardBack() {
            if (window.wizardState.step === 2) {
                document.getElementById('wizard-step-2').style.display = 'none';
                document.getElementById('wizard-step-1').style.display = 'block';
                document.getElementById('wizard-back').style.display = 'none';
                document.getElementById('wizard-next').style.display = 'none';
                window.wizardState.step = 1;
            } else if (window.wizardState.step === 3) {
                document.getElementById('wizard-step-3').style.display = 'none';
                document.getElementById('wizard-step-2').style.display = 'block';
                document.getElementById('wizard-next').style.display = 'inline-flex';
                document.getElementById('wizard-create').style.display = 'none';
                window.wizardState.step = 2;
            }
        }
        
        function wizardNext(taskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            const type = window.wizardState.type;
            const time = document.getElementById('wizard-time').value;
            const [hour, minute] = time.split(':');
            
            let schedule;
            let scheduleDesc;
            
            if (type === 'daily') {
                schedule = `${minute} ${hour} * * *`;
                scheduleDesc = `Daily at ${time}`;
            } else if (type === 'weekly') {
                const weekday = document.getElementById('wizard-weekday').value;
                const dayNames = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
                schedule = `${minute} ${hour} * * ${weekday}`;
                scheduleDesc = `Every ${dayNames[parseInt(weekday)]} at ${time}`;
            } else if (type === 'monthly') {
                const monthday = document.getElementById('wizard-monthday').value;
                schedule = `${minute} ${hour} ${monthday} * *`;
                scheduleDesc = `Monthly on day ${monthday} at ${time}`;
            } else {
                schedule = document.getElementById('wizard-custom-cron').value;
                scheduleDesc = schedule;
            }
            
            window.wizardState.schedule = schedule;
            window.wizardState.scheduleDesc = scheduleDesc;
            
            // Build prompt from task
            let prompt = task.description || task.title;
            if (task.subtasks && task.subtasks.length > 0) {
                prompt += '\n\nSubtasks:\n' + task.subtasks.map(s => `- ${s.title}`).join('\n');
            }
            window.wizardState.prompt = prompt;
            
            // Show summary
            document.getElementById('wizard-step-2').style.display = 'none';
            document.getElementById('wizard-step-3').style.display = 'block';
            document.getElementById('wizard-next').style.display = 'none';
            document.getElementById('wizard-create').style.display = 'inline-flex';
            
            document.getElementById('wizard-summary').innerHTML = `
                <strong>Name:</strong> ${task.title}<br>
                <strong>Schedule:</strong> ${scheduleDesc}<br>
                <strong>Cron:</strong> <code>${schedule}</code><br>
                <strong>Original task will be archived.</strong>
            `;
            
            window.wizardState.step = 3;
        }
        
        async function createCronFromTask(taskId) {
            const task = STATE.data.tasks.find(t => t.id === taskId);
            if (!task) return;
            
            // Read current values from wizard inputs (not stored state)
            const titleInput = document.getElementById('cron-wizard-title');
            const cronTitle = titleInput ? titleInput.value.trim() : task.title;
            const { schedule, scheduleDesc, prompt } = window.wizardState;
            const gatewayUrl = getGatewayUrl();
            
            // Helper to create cron locally and save to GitHub
            async function createLocalCron() {
                const newCron = {
                    id: crypto.randomUUID ? crypto.randomUUID() : 'cron_' + Date.now(),
                    name: cronTitle,
                    prompt: prompt,
                    schedule: schedule,
                    scheduleHuman: scheduleDesc,
                    timezone: 'Europe/Berlin',
                    enabled: true,
                    pending: true, // Mark as pending - needs Gateway sync
                    createdAt: new Date().toISOString()
                };
                
                STATE.crons = STATE.crons || [];
                STATE.crons.push(newCron);
                
                // Archive original task
                task.archived = true;
                task.archivedAt = new Date().toISOString();
                task.archivedReason = 'Converted to cron: ' + newCron.id;
                
                // Save crons to GitHub
                const cronsSaved = await saveCronsToGitHub(`Add cron "${cronTitle}" (pending Gateway sync)`);
                
                closeTaskToCronWizard();
                renderCrons();
                renderTasks();
                debouncedAutoSave(`Convert task "${task.title}" to cron`);
                
                if (cronsSaved) {
                    showToast('success', `✓ Cron "${cronTitle}" saved (will activate on next sync)`);
                } else {
                    showToast('warning', `Cron created locally but failed to save to GitHub`);
                }
                return true;
            }
            
            if (!gatewayUrl) {
                // No Gateway available - save locally to GitHub
                await createLocalCron();
                return;
            }
            
            try {
                const result = await gatewayInvoke('cron', {
                    action: 'add',
                    job: {
                        name: cronTitle,
                        schedule: { kind: 'cron', expr: schedule, tz: 'Europe/Berlin' },
                        sessionTarget: 'main',
                        payload: { kind: 'systemEvent', text: prompt },
                        enabled: true
                    }
                });
                
                {
                    const newCron = extractInvokeData(result);
                    STATE.crons = STATE.crons || [];
                    STATE.crons.push(newCron.job || newCron);
                    
                    // Archive original task
                    task.archived = true;
                    task.archivedAt = new Date().toISOString();
                    task.archivedReason = 'Converted to cron: ' + newCron.id;
                    
                    closeTaskToCronWizard();
                    renderCrons();
                    renderTasks();
                    debouncedAutoSave(`Convert task "${task.title}" to cron`);
                    showToast('success', `Created cron "${cronTitle}"`);
                }
            } catch (e) {
                // Gateway not reachable - fallback to local save
                console.log('Gateway not reachable, saving locally:', e);
                await createLocalCron();
            }
        }
        
        function closeTaskToCronWizard() {
            const dialog = document.getElementById('task-to-cron-wizard');
            if (dialog) dialog.remove();
            delete window.wizardState;
        }

        // === TASK 4: CRON → TASK ===
        function convertCronToTask(cronId) {
            const cron = STATE.crons?.find(c => c.id === cronId);
            if (!cron) return;
            
            const dialog = document.createElement('div');
            dialog.className = 'modal-overlay visible';
            dialog.id = 'cron-to-task-dialog';
            dialog.innerHTML = `
                <div class="modal" style="max-width: 400px;">
                    <div class="modal-header">
                        <h2 class="modal-title">📋 Convert to Task</h2>
                        <button class="modal-close" onclick="closeCronToTaskDialog()">&times;</button>
                    </div>
                    <div class="modal-body">
                        <p style="margin-bottom: 1rem;">Create a task from cron "${cron.name}"?</p>
                        <div style="background: var(--bg-secondary); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
                            <strong>Task will include:</strong>
                            <div style="color: var(--text-secondary); margin-top: 0.5rem;">
                                Schedule: ${cron.scheduleHuman || cron.schedule}<br>
                                ${cron.prompt ? `Prompt: ${cron.prompt.substring(0, 100)}${cron.prompt.length > 100 ? '...' : ''}` : ''}
                            </div>
                        </div>
                        <div class="form-group">
                            <label class="form-label">What to do with the cron?</label>
                            <select class="form-input" id="cron-action-select">
                                <option value="disable">Disable cron</option>
                                <option value="delete">Delete cron</option>
                                <option value="keep">Keep cron active</option>
                            </select>
                        </div>
                    </div>
                    <div class="modal-footer">
                        <button class="btn btn-secondary" onclick="closeCronToTaskDialog()">Cancel</button>
                        <button class="btn btn-primary" onclick="executeConvertCronToTask('${cronId}')">Create Task</button>
                    </div>
                </div>
            `;
            document.body.appendChild(dialog);
        }
        
        function closeCronToTaskDialog() {
            const dialog = document.getElementById('cron-to-task-dialog');
            if (dialog) dialog.remove();
        }
        
        async function executeConvertCronToTask(cronId) {
            const cron = STATE.crons?.find(c => c.id === cronId);
            if (!cron) return;
            
            const action = document.getElementById('cron-action-select').value;
            
            // Create task
            const newTask = {
                id: 'task_' + Date.now(),
                title: cron.name,
                description: `Schedule: ${cron.scheduleHuman || cron.schedule}\n\n${cron.prompt || ''}`,
                status: 'backlog',
                project: 'system',
                tags: ['from-cron'],
                subtasks: [],
                priority: 'medium',
                createdAt: new Date().toISOString(),
                createdFromCron: cronId
            };
            
            STATE.data.tasks.push(newTask);
            
            // Handle cron action
            if (action === 'disable') {
                await disableCronJob(cronId);
            } else if (action === 'delete') {
                const gatewayUrl = getGatewayUrl();
                if (gatewayUrl) {
                    try {
                        await gatewayInvoke('cron', { action: 'remove', jobId: cronId });
                        STATE.crons = STATE.crons.filter(c => c.id !== cronId);
                    } catch (e) {
                        console.log('Could not delete cron via API');
                        showToast('info', `Run: openclaw cron remove ${cronId}`, 8000);
                    }
                } else {
                    showToast('info', `Run: openclaw cron remove ${cronId}`, 8000);
                    navigator.clipboard?.writeText(`openclaw cron remove ${cronId}`);
                }
            }
            
            closeCronToTaskDialog();
            closeCronEditor();
            renderCrons();
            renderTasks();
            debouncedAutoSave(`Create task from cron "${cron.name}"`);
            showToast('success', `Created task "${cron.name}"`);
        }

        // === COLLABORATORS / PEOPLE ===
        let collaboratorsLoaded = false;

        async function loadCollaborators() {
            if (collaboratorsLoaded) return;

            const container = document.getElementById('collaborators-container');
            const statsContainer = document.getElementById('people-stats');

            // Show loading
            container.innerHTML = `
                <div class="people-loading">
                    <div class="spinner"></div>
                    <p>Loading collaborators...</p>
                </div>
            `;

            const token = STATE.token || localStorage.getItem('github_token');

            if (!token) {
                container.innerHTML = `
                    <div class="people-empty">
                        <div class="people-empty-icon">🔒</div>
                        <p>Connect to GitHub to see team members</p>
                    </div>
                `;
                return;
            }

            try {
                const response = await fetch(
                    `https://api.github.com/repos/${CONFIG.owner}/${CONFIG.repo}/collaborators`,
                    {
                        headers: {
                            'Authorization': `token ${token}`,
                            'Accept': 'application/vnd.github.v3+json'
                        }
                    }
                );

                if (!response.ok) {
                    throw new Error(`GitHub API error: ${response.status}`);
                }

                const collaborators = await response.json();
                collaboratorsLoaded = true;

                if (collaborators.length === 0) {
                    container.innerHTML = `
                        <div class="people-empty">
                            <div class="people-empty-icon">👤</div>
                            <p>No collaborators found</p>
                        </div>
                    `;
                    return;
                }

                // Count by role
                const roleCounts = { admin: 0, maintain: 0, write: 0, triage: 0, read: 0 };
                collaborators.forEach(c => {
                    const role = c.role_name?.toLowerCase() || 'read';
                    if (roleCounts[role] !== undefined) roleCounts[role]++;
                });

                // Render stats
                statsContainer.innerHTML = `
                    <div class="people-stat"><strong>${collaborators.length}</strong> members</div>
                    ${roleCounts.admin > 0 ? `<div class="people-stat"><strong>${roleCounts.admin}</strong> admins</div>` : ''}
                `;

                // Render collaborator cards
                const cardsHtml = collaborators.map(c => {
                    const role = c.role_name?.toLowerCase() || 'read';
                    const roleLabel = role.charAt(0).toUpperCase() + role.slice(1);
                    const roleIcon = {
                        admin: '👑',
                        maintain: '🔧',
                        write: '✏️',
                        triage: '📋',
                        read: '👁️'
                    }[role] || '👤';

                    return `
                        <div class="collaborator-card">
                            <img class="collaborator-avatar" src="${c.avatar_url}" alt="${c.login}" loading="lazy">
                            <div class="collaborator-info">
                                <div class="collaborator-name">${c.login}</div>
                                <div class="collaborator-username">
                                    <a href="${c.html_url}" target="_blank" rel="noopener">@${c.login}</a>
                                </div>
                                <span class="collaborator-role role-${role}">${roleIcon} ${roleLabel}</span>
                            </div>
                        </div>
                    `;
                }).join('');

                container.innerHTML = `<div class="collaborators-grid">${cardsHtml}</div>`;

            } catch (error) {
                console.error('Failed to load collaborators:', error);
                container.innerHTML = `
                    <div class="people-empty">
                        <div class="people-empty-icon">⚠️</div>
                        <p>Failed to load collaborators</p>
                        <p style="font-size: 0.875rem; margin-top: 0.5rem;">${error.message}</p>
                    </div>
                `;
            }
        }

        // Extend switchView to load collaborators when People tab is selected
        const originalSwitchView = switchView;
        switchView = function(viewName) {
            originalSwitchView(viewName);
            if (viewName === 'people') {
                loadCollaborators();
            }
        };

        // === EVENT DELEGATION FOR KANBAN BOARD ===
        // This provides a centralized event handler for common actions
        // Uses data-action and data-id attributes instead of inline onclick
        document.addEventListener('click', (e) => {
            // Find closest element with data-action
            const actionElement = e.target.closest('[data-action]');
            if (!actionElement) return;

            const action = actionElement.dataset.action;
            const taskId = actionElement.dataset.taskId || actionElement.dataset.id;
            const value = actionElement.dataset.value;

            switch (action) {
                case 'open-task':
                    if (taskId) openTaskDetail(taskId);
                    break;
                case 'delete-task':
                    if (taskId) {
                        currentEditingTaskId = taskId;
                        deleteTask();
                    }
                    break;
                case 'toggle-subtask':
                    if (taskId && value) toggleSubtask(taskId, value);
                    break;
                case 'close-modal':
                    const modalId = actionElement.dataset.modalId;
                    if (modalId) closeModal(modalId);
                    break;
                // Add more actions as needed
            }
        });

        // === INIT ===
        document.addEventListener('DOMContentLoaded', async () => {
            // Restore activity sidebar state
            if (localStorage.getItem('activity-collapsed') === 'true') {
                const sidebar = document.getElementById('activity-sidebar');
                const icon = document.getElementById('activity-toggle-icon');
                const reopen = document.getElementById('activity-reopen');
                if (sidebar) sidebar.classList.add('collapsed');
                if (icon) icon.textContent = '☰';
                if (reopen) reopen.style.display = 'flex';
            }
            // Auth is now handled by checkAuth() in the login script below
        });

        // Pause polling when tab not visible
        document.addEventListener('visibilitychange', () => {
            if (!document.hidden && STATE.token) {
                pollForUpdates();
            }
        });

        // Auto-refresh crons data every 5 minutes for live status updates
        let cronRefreshInterval = null;
        let cronRenderInterval = null;
        
        function startCronAutoRefresh() {
            if (cronRefreshInterval) clearInterval(cronRefreshInterval);
            if (cronRenderInterval) clearInterval(cronRenderInterval);
            
            // Re-render crons every 30 seconds to update running status
            cronRenderInterval = setInterval(() => {
                if (!document.hidden && STATE.crons && STATE.crons.length > 0) {
                    renderCrons();
                }
            }, 30 * 1000); // 30 seconds
            
            // Fetch fresh data from GitHub every 5 minutes
            cronRefreshInterval = setInterval(async () => {
                if (!document.hidden && STATE.token) {
                    try {
                        if (!(await loadCronsFromGateway())) await loadCronsFromGitHub();
                        renderCrons();
                        console.log('🔄 Auto-refreshed cron data from GitHub');
                    } catch (e) {
                        console.warn('Auto-refresh crons failed:', e);
                    }
                }
            }, 5 * 60 * 1000); // 5 minutes
        }
        
        // Start auto-refresh after page loads
        setTimeout(startCronAutoRefresh, 10000); // Start 10s after load

        // Warn before leaving with unsaved changes
        window.addEventListener('beforeunload', (e) => {
            if (STATE.hasUnsavedChanges) {
                e.preventDefault();
                e.returnValue = '';
            }
        });
    </script>

    </div><!-- End Dashboard -->

    <script>
        // === LOGIN/AUTH GATE ===
        async function checkAuth() {
            // Check both old and new token keys, migrate if needed
            let token = localStorage.getItem('gh_token');
            if (!token) {
                const oldToken = localStorage.getItem('github_token');
                if (oldToken) {
                    // Migrate old token to new key
                    localStorage.setItem('gh_token', oldToken);
                    localStorage.removeItem('github_token');
                    localStorage.removeItem('github_user'); // Clean up old user data
                    token = oldToken;
                    console.log('Migrated token from github_token to gh_token');
                }
            }

            if (!token) {
                showLoginScreen();
                return;
            }

            // Validate token
            try {
                const response = await fetch('https://api.github.com/user', {
                    headers: { 'Authorization': `token ${token}` }
                });

                if (response.ok) {
                    const user = await response.json();
                    STATE.token = token;
                    STATE.user = user;
                    showDashboard();
                    await loadTasksFromGitHub();
                    if (!(await loadCronsFromGateway())) await loadCronsFromGitHub(); // Load data after auth
                    await loadSkillsFromGitHub(); // Load skills for skill column
                    
                    // Auto-probe Gateway if not already configured
                    if (!getGatewayUrl()) {
                        autoProbeGateway().then(url => {
                            if (url) {
                                showToast('success', `Gateway connected: ${url.split('//')[1]}`);
                            }
                        });
                    }
                } else {
                    localStorage.removeItem('gh_token');
                    showLoginScreen();
                }
            } catch (e) {
                console.error('Auth check failed:', e);
                showLoginScreen();
            }
        }

        function showLoginScreen() {
            document.getElementById('login-screen').style.display = 'flex';
            document.getElementById('dashboard').style.display = 'none';
        }

        function showDashboard() {
            document.getElementById('login-screen').style.display = 'none';
            document.getElementById('dashboard').style.display = 'block';

            // Update UI with user info
            if (STATE.user) {
                document.getElementById('btn-connect').style.display = 'none';
                document.getElementById('user-profile').style.display = 'flex';
                document.getElementById('user-avatar').src = STATE.user.avatar_url;
                document.getElementById('user-name').textContent = STATE.user.login;
            }
        }

        async function handleLogin() {
            const tokenInput = document.getElementById('login-token-input');
            const token = tokenInput.value.trim();
            const errorDiv = document.getElementById('login-error');
            const loadingDiv = document.getElementById('login-loading');
            const btn = document.getElementById('login-btn');

            if (!token) {
                errorDiv.textContent = 'Please enter a token';
                errorDiv.style.display = 'block';
                return;
            }

            // Show loading
            errorDiv.style.display = 'none';
            loadingDiv.style.display = 'flex';
            btn.disabled = true;

            try {
                const response = await fetch('https://api.github.com/user', {
                    headers: { 'Authorization': `token ${token}` }
                });

                if (response.ok) {
                    const user = await response.json();
                    localStorage.setItem('gh_token', token);
                    STATE.token = token;
                    STATE.user = user;
                    showDashboard();
                    await loadTasksFromGitHub();
                    if (!(await loadCronsFromGateway())) await loadCronsFromGitHub();
                } else {
                    errorDiv.textContent = 'Invalid token. Please check and try again.';
                    errorDiv.style.display = 'block';
                }
            } catch (e) {
                errorDiv.textContent = 'Connection error. Please try again.';
                errorDiv.style.display = 'block';
            } finally {
                loadingDiv.style.display = 'none';
                btn.disabled = false;
            }
        }

        // Handle Enter key on login input
        document.getElementById('login-token-input').addEventListener('keydown', (e) => {
            if (e.key === 'Enter') handleLogin();
        });

        // Check auth on page load
        checkAuth();
    </script>
</body>
</html>
<!-- test Wed Jan 28 19:46:49 CET 2026 -->
<!-- webhook test 19:54:54 -->
<!-- test 19:55:37 -->
<!-- final test 19:56:16 -->
<!-- ctx debug 19:56:50 -->
<!-- real push test 20:18:59 -->
<!-- FINAL TEST 20:20:41 -->
```

### scripts/cors-proxy.js

```javascript
// CORS proxy for OpenClaw Gateway → ngrok
// Handles OPTIONS preflight that the gateway doesn't support
const http = require('http');

const PORT = 18790;
const TARGET = 'http://localhost:18789';

const CORS_HEADERS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET, POST, PUT, PATCH, DELETE, OPTIONS',
  'Access-Control-Allow-Headers': 'Authorization, Content-Type, ngrok-skip-browser-warning',
  'Access-Control-Max-Age': '86400'
};

const server = http.createServer((req, res) => {
  Object.entries(CORS_HEADERS).forEach(([k, v]) => res.setHeader(k, v));

  if (req.method === 'OPTIONS') {
    res.writeHead(204);
    res.end();
    return;
  }

  const targetUrl = new URL(req.url, TARGET);
  const proxyReq = http.request(targetUrl, {
    method: req.method,
    headers: { ...req.headers, host: targetUrl.host }
  }, (proxyRes) => {
    const headers = { ...proxyRes.headers, ...CORS_HEADERS };
    res.writeHead(proxyRes.statusCode, headers);
    proxyRes.pipe(res);
  });

  proxyReq.on('error', (e) => {
    res.writeHead(502);
    res.end('Proxy error: ' + e.message);
  });

  req.pipe(proxyReq);
});

server.listen(PORT, '0.0.0.0', () => {
  console.log(`CORS proxy on :${PORT} → ${TARGET}`);
});
```

### scripts/mc-setup.sh

```shell
#!/bin/bash
# Mission Control Setup Script
# Copies dashboard files to your MoltBot workspace

set -e

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
WORKSPACE="${1:-$(pwd)}"

echo "🎛️ Mission Control Setup"
echo "========================"
echo "Skill directory: $SKILL_DIR"
echo "Target workspace: $WORKSPACE"
echo ""

# Check if workspace exists
if [ ! -d "$WORKSPACE" ]; then
    echo "❌ Workspace directory not found: $WORKSPACE"
    echo "Usage: mc-setup.sh <workspace-path>"
    exit 1
fi

# Check if assets exist
if [ ! -d "$SKILL_DIR/assets" ]; then
    echo "❌ Assets directory not found in skill"
    exit 1
fi

# Copy dashboard files
echo "📦 Copying dashboard files..."

# index.html
if [ -f "$SKILL_DIR/assets/index.html" ]; then
    cp "$SKILL_DIR/assets/index.html" "$WORKSPACE/"
    echo "  ✓ index.html"
fi

# data directory
if [ -d "$SKILL_DIR/assets/data" ]; then
    mkdir -p "$WORKSPACE/data"
    cp -r "$SKILL_DIR/assets/data/"* "$WORKSPACE/data/" 2>/dev/null || true
    echo "  ✓ data/"
fi

# canvas directory
if [ -d "$SKILL_DIR/assets/canvas" ]; then
    mkdir -p "$WORKSPACE/canvas"
    cp -r "$SKILL_DIR/assets/canvas/"* "$WORKSPACE/canvas/" 2>/dev/null || true
    echo "  ✓ canvas/"
fi

# .github/workflows
if [ -d "$SKILL_DIR/assets/.github" ]; then
    mkdir -p "$WORKSPACE/.github/workflows"
    cp -r "$SKILL_DIR/assets/.github/"* "$WORKSPACE/.github/" 2>/dev/null || true
    echo "  ✓ .github/workflows/"
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "  1. Push to GitHub: git add -A && git commit -m 'Add Mission Control' && git push"
echo "  2. Enable GitHub Pages: Settings → Pages → Branch: main"
echo "  3. (Optional) Add SLACK_WEBHOOK_URL secret for notifications"
echo ""
echo "Dashboard will be at: https://[username].github.io/[repo]/"
```

### scripts/mc-update.sh

```shell
#!/bin/bash
# Mission Control Task Update Script
# Usage: mc-update.sh <command> <task_id> [args...]
#
# Commands:
#   status <task_id> <new_status>       - Update task status (backlog, in_progress, review, done)
#   subtask <task_id> <subtask_id> done - Mark subtask as done
#   comment <task_id> "comment text"    - Add comment to task
#   add-subtask <task_id> "title"       - Add new subtask
#   complete <task_id> "summary"        - Move to review + add completion comment
#   start <task_id>                     - Mark task as being processed (prevents duplicate processing)

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(dirname "$SCRIPT_DIR")"
export TASKS_FILE="$REPO_DIR/data/tasks.json"

cd "$REPO_DIR"

# Sanitize input: reject arguments containing characters that could break
# Python string literals or shell commands.
sanitize_input() {
    local val="$1"
    local name="$2"
    # Block backticks and $ to prevent shell/string injection
    if [[ "$val" =~ [\`\$] ]]; then
        echo "✗ Invalid characters in $name" >&2
        exit 1
    fi
}

case "$1" in
    status)
        TASK_ID="$2"
        NEW_STATUS="$3"
        
        if [[ -z "$TASK_ID" || -z "$NEW_STATUS" ]]; then
            echo "Usage: mc-update.sh status <task_id> <new_status>"
            exit 1
        fi
        
        sanitize_input "$TASK_ID" "task_id"
        sanitize_input "$NEW_STATUS" "status"
        
        MC_TASK_ID="$TASK_ID" MC_NEW_STATUS="$NEW_STATUS" python3 -c "
import json, sys, os
tasks_file = os.environ['TASKS_FILE']
task_id = os.environ['MC_TASK_ID']
new_status = os.environ['MC_NEW_STATUS']
with open(tasks_file, 'r', encoding='utf-8') as f:
    data = json.load(f)
found = False
for t in data['tasks']:
    if t['id'] == task_id:
        old_status = t['status']
        t['status'] = new_status
        found = True
        print(f'✓ {t[\"title\"]}: {old_status} → {new_status}')
        break
if not found:
    print(f'✗ Task \"{task_id}\" not found')
    sys.exit(1)
with open(tasks_file, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
" <<< "" 
        ;;
        
    subtask)
        TASK_ID="$2"
        SUBTASK_ID="$3"
        ACTION="$4"
        
        if [[ -z "$TASK_ID" || -z "$SUBTASK_ID" || "$ACTION" != "done" ]]; then
            echo "Usage: mc-update.sh subtask <task_id> <subtask_id> done"
            exit 1
        fi
        
        sanitize_input "$TASK_ID" "task_id"
        sanitize_input "$SUBTASK_ID" "subtask_id"
        
        MC_TASK_ID="$TASK_ID" MC_SUBTASK_ID="$SUBTASK_ID" python3 -c "
import json, sys, os
tasks_file = os.environ['TASKS_FILE']
task_id = os.environ['MC_TASK_ID']
subtask_id = os.environ['MC_SUBTASK_ID']
with open(tasks_file, 'r', encoding='utf-8') as f:
    data = json.load(f)
found = False
for t in data['tasks']:
    if t['id'] == task_id:
        for s in t['subtasks']:
            if s['id'] == subtask_id:
                s['done'] = True
                found = True
                print(f'✓ Subtask \"{s[\"title\"]}\" marked as done')
                break
        break
if not found:
    print('✗ Task or subtask not found')
    sys.exit(1)
with open(tasks_file, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
" <<< ""
        ;;
        
    comment)
        TASK_ID="$2"
        COMMENT_TEXT="$3"
        
        if [[ -z "$TASK_ID" || -z "$COMMENT_TEXT" ]]; then
            echo "Usage: mc-update.sh comment <task_id> \"comment text\""
            exit 1
        fi
        
        sanitize_input "$TASK_ID" "task_id"
        
        MC_TASK_ID="$TASK_ID" MC_COMMENT_TEXT="$COMMENT_TEXT" python3 -c "
import json, sys, os
from datetime import datetime
tasks_file = os.environ['TASKS_FILE']
task_id = os.environ['MC_TASK_ID']
comment_text = os.environ['MC_COMMENT_TEXT']
with open(tasks_file, 'r', encoding='utf-8') as f:
    data = json.load(f)
found = False
for t in data['tasks']:
    if t['id'] == task_id:
        if 'comments' not in t:
            t['comments'] = []
        comment = {
            'id': f'c{len(t[\"comments\"])+1}',
            'author': 'MoltBot',
            'text': comment_text,
            'createdAt': datetime.now().isoformat() + 'Z'
        }
        t['comments'].append(comment)
        found = True
        print(f'✓ Comment added to \"{t[\"title\"]}\"')
        break
if not found:
    print(f'✗ Task \"{task_id}\" not found')
    sys.exit(1)
with open(tasks_file, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
" <<< ""
        ;;
        
    add-subtask)
        TASK_ID="$2"
        SUBTASK_TITLE="$3"
        
        if [[ -z "$TASK_ID" || -z "$SUBTASK_TITLE" ]]; then
            echo "Usage: mc-update.sh add-subtask <task_id> \"subtask title\""
            exit 1
        fi
        
        sanitize_input "$TASK_ID" "task_id"
        
        MC_TASK_ID="$TASK_ID" MC_SUBTASK_TITLE="$SUBTASK_TITLE" python3 -c "
import json, sys, os
tasks_file = os.environ['TASKS_FILE']
task_id = os.environ['MC_TASK_ID']
subtask_title = os.environ['MC_SUBTASK_TITLE']
with open(tasks_file, 'r', encoding='utf-8') as f:
    data = json.load(f)
found = False
for t in data['tasks']:
    if t['id'] == task_id:
        subtask_id = f'sub_{len(t[\"subtasks\"])+1}'
        t['subtasks'].append({
            'id': subtask_id,
            'title': subtask_title,
            'done': False
        })
        found = True
        print(f'✓ Subtask \"{subtask_id}\" added to \"{t[\"title\"]}\"')
        break
if not found:
    print(f'✗ Task \"{task_id}\" not found')
    sys.exit(1)
with open(tasks_file, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
" <<< ""
        ;;
        
    complete)
        TASK_ID="$2"
        SUMMARY="$3"
        
        if [[ -z "$TASK_ID" || -z "$SUMMARY" ]]; then
            echo "Usage: mc-update.sh complete <task_id> \"summary of what was done\""
            exit 1
        fi
        
        sanitize_input "$TASK_ID" "task_id"
        
        MC_TASK_ID="$TASK_ID" MC_SUMMARY="$SUMMARY" python3 -c "
import json, sys, os
from datetime import datetime
tasks_file = os.environ['TASKS_FILE']
task_id = os.environ['MC_TASK_ID']
summary = os.environ['MC_SUMMARY']
with open(tasks_file, 'r', encoding='utf-8') as f:
    data = json.load(f)
found = False
for t in data['tasks']:
    if t['id'] == task_id:
        old_status = t['status']
        t['status'] = 'review'
        # Clear processing flag (stops spinner)
        if 'processingStartedAt' in t:
            del t['processingStartedAt']
        if 'comments' not in t:
            t['comments'] = []
        comment = {
            'id': f'c{len(t[\"comments\"])+1}',
            'author': 'MoltBot',
            'text': summary,
            'createdAt': datetime.now().isoformat() + 'Z'
        }
        t['comments'].append(comment)
        found = True
        print(f'✓ {t[\"title\"]}: {old_status} → review')
        print('✓ Added completion comment')
        break
if not found:
    print(f'✗ Task \"{task_id}\" not found')
    sys.exit(1)
with open(tasks_file, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
" <<< ""
        ;;
        
    start)
        TASK_ID="$2"
        
        if [[ -z "$TASK_ID" ]]; then
            echo "Usage: mc-update.sh start <task_id>"
            exit 1
        fi
        
        sanitize_input "$TASK_ID" "task_id"
        
        MC_TASK_ID="$TASK_ID" python3 -c "
import json, sys, os
from datetime import datetime
tasks_file = os.environ['TASKS_FILE']
task_id = os.environ['MC_TASK_ID']
with open(tasks_file, 'r', encoding='utf-8') as f:
    data = json.load(f)
found = False
for t in data['tasks']:
    if t['id'] == task_id:
        # Check if already being processed
        if t.get('processingStartedAt'):
            print(f'⚠ Task \"{t[\"title\"]}\" is already being processed since {t[\"processingStartedAt\"]}')
            sys.exit(1)
        
        # Set processing timestamp
        now = datetime.now().isoformat() + 'Z'
        t['processingStartedAt'] = now
        
        # Add comment
        if 'comments' not in t:
            t['comments'] = []
        comment = {
            'id': f'c_{int(datetime.now().timestamp()*1000)}',
            'author': 'MoltBot',
            'text': '🤖 Processing started',
            'createdAt': now
        }
        t['comments'].append(comment)
        
        found = True
        print(f'✓ Processing started for \"{t[\"title\"]}\"')
        print(f'✓ processingStartedAt: {now}')
        break
if not found:
    print(f'✗ Task \"{task_id}\" not found')
    sys.exit(1)
with open(tasks_file, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
" <<< ""
        ;;
        
    *)
        echo "Mission Control Task Update Script"
        echo ""
        echo "Usage: mc-update.sh <command> <task_id> [args...]"
        echo ""
        echo "Commands:"
        echo "  status <task_id> <new_status>       - Update task status"
        echo "  subtask <task_id> <subtask_id> done - Mark subtask as done"
        echo "  comment <task_id> \"text\"            - Add comment to task"
        echo "  add-subtask <task_id> \"title\"       - Add new subtask"
        echo "  complete <task_id> \"summary\"        - Move to review + add comment"
        echo "  start <task_id>                     - Mark as being processed (prevents duplicates)"
        exit 1
        ;;
esac

# Auto commit and push if changes were made
if [[ -n "$(git status --porcelain data/tasks.json)" ]]; then
    git add data/tasks.json
    git commit -m "Task update via mc-update.sh: ${1} ${2}"
    git push
    echo "✓ Changes pushed to GitHub"
fi
```

### scripts/sync-to-opensource.sh

```shell
#!/bin/bash
# sync-to-opensource.sh - Export sanitized crons.json for open source repo
# Removes sensitive data like API keys, channel IDs, and personal info

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ASSETS_DIR="$SCRIPT_DIR/../assets"
OUTPUT_FILE="$ASSETS_DIR/data/crons-example.json"

# Create sanitized example crons.json
cat > "$OUTPUT_FILE" << 'EOF'
{
  "lastUpdated": "2026-01-30T14:00:00Z",
  "crons": [
    {
      "id": "example-daily-report",
      "name": "Daily Report",
      "emoji": "📊",
      "schedule": "0 9 * * *",
      "enabled": true,
      "lastStatus": "ok",
      "lastRunAt": 1769756400000,
      "nextRunAt": 1769842800000
    },
    {
      "id": "example-weekly-check",
      "name": "Weekly Check",
      "emoji": "📅",
      "schedule": "0 8 * * 1",
      "enabled": true,
      "lastStatus": "ok",
      "lastRunAt": 1769410800000,
      "nextRunAt": 1770015600000
    },
    {
      "id": "example-reminder",
      "name": "Example Reminder",
      "emoji": "🔔",
      "schedule": "30 14 * * *",
      "enabled": false,
      "lastStatus": null,
      "lastRunAt": null,
      "nextRunAt": 1769867400000
    }
  ]
}
EOF

echo "✅ Sanitized crons exported to $OUTPUT_FILE"
echo "   You can commit this to the open source repo."
```

### scripts/update-version.sh

```shell
#!/bin/bash
# Update version.json with current git hash and timestamp
# Run this after making changes to the dashboard

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ASSETS_DIR="$SCRIPT_DIR/../assets"
VERSION_FILE="$ASSETS_DIR/data/version.json"

# Get current git hash of index.html
BUILD_HASH=$(cd "$ASSETS_DIR" && git log -1 --format="%h" -- index.html 2>/dev/null || echo "$(date +%s)")
BUILD_TIME=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

# Get current version or default
CURRENT_VERSION=$(cat "$VERSION_FILE" 2>/dev/null | grep '"version"' | sed 's/.*: *"\([^"]*\)".*/\1/' || echo "1.0.0")

# Write new version.json
cat > "$VERSION_FILE" << EOF
{
  "version": "$CURRENT_VERSION",
  "buildHash": "$BUILD_HASH",
  "buildTime": "$BUILD_TIME"
}
EOF

echo "✅ Updated version.json"
echo "   Build Hash: $BUILD_HASH"
echo "   Build Time: $BUILD_TIME"
```

