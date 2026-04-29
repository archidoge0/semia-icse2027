---
name: flowclaw
description: "Unkillable Agent Infrastructure. Unified usage monitoring and intelligent load balancing for Anthropic, Google, OpenAI, and Ollama. Never let your agent get stuck."
metadata:
  openclaw:
    emoji: "🦞"
    os:
      - darwin
      - linux
    requires:
      bins:
        - curl
        - python3
---

# FlowClaw — LLM Usage Monitor & Load Balancer

> *Track usage. Balance routing. Never waste a credit.*

Unified dashboard + auto-routing for all your LLM subscriptions. Uses **Earliest Deadline First** scheduling — accounts resetting soonest are prioritized so unused credits aren't wasted.

## Supported Providers

| Provider | Auth | Data Source |
|----------|------|------------|
| **Anthropic Claude Max** | OAuth (unlimited accounts) | `api.anthropic.com/api/oauth/usage` |
| **Google Gemini CLI** | OAuth via OpenClaw | `cloudcode-pa.googleapis.com` |
| **Google Antigravity** | codexbar | codexbar usage API |
| **OpenAI Codex** | OAuth via OpenClaw | `chatgpt.com/backend-api/wham/usage` |
| **GitHub Copilot** | OAuth via OpenClaw | `api.github.com/copilot_internal/user` |
| **Ollama** | Local (auto-detected) | `localhost:11434/api/tags` |

## Commands

```bash
# 📊 Usage Monitoring
flowclaw status [--fresh] [--json]     # Full provider dashboard
flowclaw monitor [--json] [--cached]   # Clean usage report (no scoring)

# 🧠 Load Balancing
flowclaw score [--json]                # Scored ranking of all accounts
flowclaw optimize [--dry-run]          # Reorder OpenClaw model priority
flowclaw auto                          # Optimize silently (for cron jobs)

# 🛠 Utilities
flowclaw test                          # Run scoring engine unit tests
flowclaw history [N]                   # Routing decision history
```

## Setup

### Anthropic (Claude Max) — unlimited accounts
```bash
claude login
bash {baseDir}/scripts/save-account.sh
# Repeat for each account
```

### Google Gemini CLI
```bash
openclaw models auth login --provider google-gemini-cli
```

### Google Antigravity
```bash
openclaw models auth login --provider google-antigravity
brew install --cask steipete/tap/codexbar   # Required for usage metrics
```

### OpenAI Codex
```bash
openclaw models auth login --provider openai-codex
```

### GitHub Copilot
```bash
openclaw models auth login-github-copilot
```

### Ollama
```bash
brew install ollama && ollama pull qwen3:235b
# Auto-detected — no config needed
```

### Cron Automation
```bash
# Optimize routing every 30 minutes
*/30 * * * * bash ~/clawd/skills/flowclaw/scripts/flowclaw.sh auto
```

## Scoring Algorithm

```
score = urgency(0.30) + availability(0.25) + proximity(0.15) + weekly_headroom(0.20) + tier(0.10)
```

| Factor | Formula | Measures |
|--------|---------|----------|
| Urgency | `remaining / hours_to_reset` | Credits wasting per hour |
| Availability | `√(remaining)` | Dampened capacity |
| Proximity | `1 - (hours / window)` | Deadline pressure |
| Weekly headroom | `(100 - weekly%) / 100` | 7-day capacity reserve |
| Tier bonus | Free=+0.8, Sub=0, Local=-0.3 | Cost preference |

**Perishable inventory:** Both 5h session and 7d weekly windows expire. When ≤6h to weekly reset, penalty is removed — burn remaining credits. **Family-aware:** Only swaps within same capability class (Opus↔Opus, not Opus↔Gemini).

## [Additional Markdown]

### README.md

# 🦞 FlowClaw — LLM Usage Monitor & Load Balancer for OpenClaw

> LLM subscription usage monitoring and load balancing for OpenClaw.

```
 ███████╗██╗      ██████╗ ██╗    ██╗
 ██╔════╝██║     ██╔═══██╗██║    ██║
 █████╗  ██║     ██║   ██║██║ █╗ ██║
 ██╔══╝  ██║     ██║   ██║██║███╗██║
 ██║     ███████╗╚██████╔╝╚███╔███╔╝
 ╚═╝     ╚══════╝ ╚═════╝  ╚══╝╚══╝
      ██████╗██╗      █████╗ ██╗    ██╗
     ██╔════╝██║     ██╔══██╗██║    ██║
     ██║     ██║     ███████║██║ █╗ ██║
     ██║     ██║     ██╔══██║██║███╗██║
     ╚██████╗███████╗██║  ██║╚███╔███╔╝
      ╚═════╝╚══════╝╚═╝  ╚═╝ ╚══╝╚══╝
```

**FlowClaw** is the unkillable connectivity layer for [OpenClaw](https://github.com/openclaw/openclaw). It monitors every subscription, balances every credit, and fails over to local silicon when the cloud goes dark.

It ensures your agent **never gets stuck** by intelligently routing prompts to the best available provider — whether that's a fresh Claude subscription, a free Google quota, or a local Ollama model.

**Supported Providers:**

| Provider | Auth Method | What You Get |
|----------|------------|--------------|
| **Anthropic Claude Max** | OAuth (unlimited accounts) | 5h session + 7d windows, Opus/Sonnet breakdown |
| **Google Gemini CLI** | OAuth via OpenClaw | Pro + Flash quota (24h rolling) |
| **Google Antigravity** | codexbar | Claude, Gemini Pro/Flash per-model (12h rolling) |
| **OpenAI Codex** | OAuth via OpenClaw | 3h + daily windows, plan type, credits |
| **GitHub Copilot** | OAuth via OpenClaw | Premium + Chat quota |
| **Ollama** | Local (auto-detected) | Any downloaded model (fallback) |

---

## 🎯 The Problem

Flat-rate LLM subscriptions like Claude Max and Google Gemini CLI have **usage windows that reset on a schedule**. If you don't use your credits before the window closes, they're gone. If you have multiple accounts across multiple providers, you're almost certainly leaving money on the table.

Worse, when a provider goes down or you hit a hard limit, your agent stops.

**Without FlowClaw:**
```
  ┌─────────────────────────────────────────────────────────┐
  │  Anthropic A   ████████████████████░░░░░  80% used      │  ← Resets in 30min!
  │  Anthropic B   ██░░░░░░░░░░░░░░░░░░░░░░  10% used      │  ← Resets in 11h
  │  Gemini CLI    ░░░░░░░░░░░░░░░░░░░░░░░░   0% used      │  ← Wide open
  │  Antigravity   ████░░░░░░░░░░░░░░░░░░░░  40% used      │  ← Resets in 5h
  │  Codex         ░░░░░░░░░░░░░░░░░░░░░░░░   0% used      │  ← Fresh
  │                                                         │
  │  You're using Account B... wasting 80% of Account A 💸  │
  └─────────────────────────────────────────────────────────┘
```

**With FlowClaw:**
```
  ┌─────────────────────────────────────────────────────────┐
  │  ⚡ SWITCH → Anthropic A  (score: 0.94, resets in 30m)  │
  │                                                         │
  │  "Use Account A now — 80% remaining credits expire in   │
  │   30 minutes. Account B and Google can wait."            │
  └─────────────────────────────────────────────────────────┘
```

---

## ✨ Features

- 🦞 **Unstoppable Agents** — Automatically fails over to local Ollama models if all cloud providers are down or exhausted.
- 📈 **Real-time Metrics** — Queries provider APIs directly for accurate usage bars and reset timers.
- 👥 **Multi-account** — Juggle unlimited Anthropic accounts seamlessly.
- 🧠 **EDF Scoring** — Earliest Deadline First algorithm prioritizes credits that are about to expire.
- 🔄 **Smart Routing** — Reconfigures OpenClaw's model priority on the fly.
- 📊 **Family-aware** — Only swaps within the same capability class (Opus↔Opus, not Opus↔Gemini).
- ⏱️ **Cron-ready** — `flowclaw auto` runs silently in the background to keep your agent optimized.

---

## 📊 Dashboard

```bash
$ flowclaw status --fresh
```
```
🦞 FlowClaw — LLM Provider Dashboard

━━━ Anthropic Claude Max ━━━━━━━━━━━━━━━━━━━━

  👤 work (work@example.com) — Max 20x
     ⏱️  5h Session:  🔴 ██████████ 100%  ⏳2h 30m
     📅 7d Overall:   🟢 ████░░░░░░ 41%   ⏳6d 12h
     💎 7d Opus:      🟢 ░░░░░░░░░░ 0%
     💬 7d Sonnet:    🟢 █░░░░░░░░░ 18%
     💰 Extra usage:  🔴 $32.39/$20.00

  👤 personal (personal@example.com) — Max 5x
     ⏱️  5h Session:  🟢 ███░░░░░░░ 30%   ⏳4h 10m
     📅 7d Overall:   🟢 █░░░░░░░░░ 12%   ⏳5d 3h

━━━ Google Gemini CLI ━━━━━━━━━━━━━━━━━━━━━━━

  ♊
     ♊ Pro                🟢 ░░░░░░░░░░ 0%
     ⚡ Flash              🟢 ░░░░░░░░░░ 0%

━━━ Google Antigravity ━━━━━━━━━━━━━━━━━━━━━━━

  🌐 (Antigravity)
     🤖 claude-opus-4-6    🟢 ████░░░░░░ 40%  ⏳1h 27m
     🤖 claude-sonnet-4-6  🟢 ████░░░░░░ 40%  ⏳1h 27m
     ♊ gemini-3-pro-high  🟢 ░░░░░░░░░░ 0%   ⏳5h 0m
     ⚡ gemini-3-flash     🟢 ░░░░░░░░░░ 0%   ⏳5h 0m

━━━ OpenAI Codex ━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  🤖 (Pro)
     🤖 3h                 🟡 ██████░░░░ 60%  ⏳1h 15m
     🤖 Day                🟢 ██░░░░░░░░ 20%  ⏳18h

━━━ Ollama (Local) ━━━━━━━━━━━━━━━━━━━━━━━━━━

  🖥️  qwen3:235b (60.1GB)  🟢 Always available

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📍 02:02 PM PST · Feb 18, 2026
```

---

## 🧮 Scoring

```bash
$ flowclaw score
```
```
🧠 FlowClaw Scoring

  #1  ✅ xtreme          [opus]         score=0.2026  5h:74% 7d:51%    ← recommended
  #2  ✅ epic            [opus]         score=0.1525  5h:11% 7d:96%
  #3  ✅ google-claude   [opus]         score=0.5550  0% used
  #4  ✅ google-gemini   [gemini-pro]   score=0.5550  0% used
  #5  ✅ openai-codex    [gpt5]         score=0.6000  API
  #6  ✅ local-qwen3     [local]        score=0.2200  Local (60.1GB)

  🎯 Recommended: xtreme (anthropic/claude-opus-4-6)
```

> **Why xtreme over epic?** Even though epic has more 5h session capacity (11% vs 74%), xtreme has vastly more 7d weekly headroom (51% vs 96%). FlowClaw conserves the account with more long-term room.

---

## ⚡ Auto-Optimization

```bash
$ flowclaw optimize
```

FlowClaw detects the best routing option, swaps your primary model, and reorganizes fallbacks:

```
🧠 FlowClaw Optimization

  🎯 Recommended primary: google-gemini-cli/claude-opus-4-6-thinking
  📋 Anthropic profile order: anthropic:xtreme anthropic:epic

  ⚙️  Applying...
  ✅ Anthropic profile order updated
  ✅ Primary model set to google-gemini-cli/claude-opus-4-6-thinking
  ✅ Fallbacks: anthropic/claude-opus-4-6, openai/gpt-5.2

  ✅ FlowClaw optimized!
```

---

## 🔬 How the Scoring Algorithm Works

FlowClaw treats every subscription window as **perishable inventory** — like fresh groceries with expiration dates. Credits that expire soonest should be used first.

### The Formula

```
score = urgency × 0.30 + availability × 0.25 + proximity × 0.15
      + weekly_headroom × 0.20 + tier_bonus × 0.10
```

| Factor | Weight | Formula | What it measures |
|--------|--------|---------|-----------------|
| **Urgency** | 30% | `remaining / hours_to_reset` | Credits wasting per hour |
| **Availability** | 25% | `√(remaining)` | Dampened remaining capacity |
| **Proximity** | 15% | `1 - (hours / window)` | How close to reset deadline |
| **Weekly headroom** | 20% | `(100 - weekly%) / 100` | 7-day capacity remaining |
| **Tier bonus** | 10% | Free=+0.8, Paid=0, Local=-0.3 | Provider cost preference |

### Perishable Inventory: The Core Insight

Both the **5-hour session** and **7-day weekly** windows are perishable. The algorithm balances both:

```
  5h Session Window                    7-Day Weekly Window
  ┌──────────────────────┐             ┌──────────────────────┐
  │ ██████████████░░░░░░ │ 74%         │ █████████░░░░░░░░░░░ │ 51%
  │ Resets in 11h        │             │ Resets in 6d 10h     │
  │ → Session credits    │             │ → Weekly budget      │
  │   are replenished    │             │   NOT replenished    │
  │   frequently         │             │   for 6+ days!       │
  └──────────────────────┘             └──────────────────────┘
         ↑ Less urgent                        ↑ More important
```

### 📖 Real-World Scoring Examples

#### Scenario 1: Weekly Headroom Conservation

> *"Which account should I use when both have session capacity?"*

```
  Account A (xtreme):  5h session = 74%   7d weekly = 51%   resets in 6d
  Account B (epic):    5h session = 11%   7d weekly = 96%   resets in 1d
```

```
  xtreme  →  score = 0.2026   ✅ Winner
  epic    →  score = 0.1525   ❌ Deprioritized

  Why? epic is at 96% of its weekly budget. Using it more risks hitting
  the 7-day limit. xtreme has 49% weekly headroom — much safer to use.
```

#### Scenario 2: Burn Mode (≤6h to Weekly Reset)

> *"But what if epic's weekly window is about to reset?"*

```
  Account A (xtreme):  5h session = 74%   7d weekly = 51%   resets in 6d
  Account B (epic):    5h session = 11%   7d weekly = 96%   resets in 5h ← expiring!
```

```
  epic    →  score = 0.3679   ✅ Winner — BURN IT!
  xtreme  →  score = 0.2026   ❌ Save for later

  Why? epic's weekly window resets in 5h. Those remaining 4% of credits
  vanish in 5 hours anyway — use them now! The weekly penalty is removed
  entirely when ≤6h remain. This is the "perishable grocery" rule:
  eat what expires first.
```

#### Scenario 3: Session Limit Hit

> *"What if an account is completely blocked?"*

```
  Account A (xtreme):  5h session = 100%  ← BLOCKED   resets in 2h
  Account B (epic):    5h session = 11%   7d weekly = 96%   resets in 1d
  Google (free):       Claude = 0%        resets in 12h
```

```
  google  →  score = 0.5550   ✅ Winner — free tier, 0% used
  epic    →  score = 0.1525   ✅ Available but conserve it
  xtreme  →  score = 0.0000   🚫 Blocked (can't use until 2h reset)

  Why? 100% on ANY window = instant score 0. Google's free tier gets
  a +0.8 tier bonus, making it the clear winner when available.
```

#### Scenario 4: Cross-Provider Routing

> *"FlowClaw picks the best option across ALL providers."*

```
  ┌─────────────────────────────────────────────────────────────────┐
  │  Provider              Model           Score    Status          │
  │─────────────────────────────────────────────────────────────────│
  │  Google Antigravity    claude-opus     0.5550   0% used   ← #1 │
  │  Google Antigravity    gemini-pro      0.5550   0% used        │
  │  Anthropic (xtreme)    claude-opus     0.2026   5h:74% 7d:51%  │
  │  Anthropic (epic)      claude-opus     0.1525   5h:11% 7d:96%  │
  │  OpenAI Codex          gpt-5.2        0.6000   API             │
  │  Ollama                qwen3:235b     0.2200   Local           │
  └─────────────────────────────────────────────────────────────────┘

  Family-aware routing:
    Opus family  → Google Antigravity (free, 0% used)
    Gemini family → Google Antigravity gemini-pro
    GPT family   → OpenAI Codex
    Local family → Ollama qwen3
```

### Transition Zones

The weekly headroom penalty doesn't flip like a switch — it fades smoothly:

```
  Time to weekly reset    Weekly penalty    Behavior
  ──────────────────────────────────────────────────────
  > 12h                   Full              Conserve weekly capacity
  12h → 6h                Fades linearly    Transitioning to burn mode
  ≤ 6h                    None (= 1.0)      Full burn — use it or lose it
```

### Hard Rules

- **100% on any window** → score = 0 (completely blocked)
- **Free tiers** (Google/Antigravity) → +0.8 bonus (always preferred)
- **Family-aware** — only swaps within same capability class (Opus↔Opus, Gemini↔Gemini)
- **Local models** — always available, never blocked, slight quality penalty

---

## 🏗️ Provider Details

| Provider | Reset Windows | Data Source | Notes |
|----------|---------------|-------------|-------|
| **Anthropic Claude Max** | 5h session + 7d weekly | `api.anthropic.com/api/oauth/usage` | Unlimited accounts via FlowClaw tokens |
| **Google Gemini CLI** | 24h rolling | `cloudcode-pa.googleapis.com` | Pro + Flash request quota |
| **Google Antigravity** | 12h rolling | codexbar | Per-model: Claude, Gemini Pro, Flash |
| **OpenAI Codex** | 3h + daily | `chatgpt.com/backend-api/wham/usage` | Plan type + credit balance |
| **GitHub Copilot** | Monthly | `api.github.com/copilot_internal/user` | Premium + Chat quota |
| **Ollama** | Never | `localhost:11434/api/tags` | Auto-detected, always available |

---

## 🚀 Installation

### Requirements

- macOS or Linux
- `bash`, `python3`, `curl`
- [OpenClaw](https://github.com/openclaw/openclaw) (for routing optimization)

### Quick Start

```bash
# Clone
git clone https://github.com/windseeker1111/flowclaw.git ~/clawd/skills/flowclaw

# Make executable
chmod +x ~/clawd/skills/flowclaw/scripts/*.sh
chmod +x ~/clawd/skills/flowclaw/scripts/*.py

# Add alias (optional)
echo 'alias flowclaw="bash ~/clawd/skills/flowclaw/scripts/flowclaw.sh"' >> ~/.zshrc
source ~/.zshrc
```

### Adding Providers

**Anthropic (Claude Max)** — unlimited accounts:
```bash
claude login                                     # Sign in with each account
bash ~/clawd/skills/flowclaw/scripts/save-account.sh  # Save token with label
# Repeat for each Anthropic account
```

**Google Gemini CLI:**
```bash
openclaw models auth login --provider google-gemini-cli
```

**Google Antigravity:**
```bash
openclaw models auth login --provider google-antigravity
brew install --cask steipete/tap/codexbar         # Required for usage metrics
```

**OpenAI Codex:**
```bash
openclaw models auth login --provider openai-codex
```

**GitHub Copilot:**
```bash
openclaw models auth login-github-copilot
```

**Ollama (Local):**
```bash
brew install ollama && ollama pull qwen3:235b
# Auto-detected — no configuration needed
```

---

## 📋 All Commands

| Command | Description |
|---------|-------------|
| `flowclaw status [--fresh] [--json]` | Full provider usage dashboard |
| `flowclaw monitor [--json] [--cached]` | Clean usage report (no scoring) |
| `flowclaw score [--json]` | Scored ranking of all accounts |
| `flowclaw optimize [--dry-run]` | Reorder OpenClaw routing |
| `flowclaw auto` | Silent optimization (for cron) |
| `flowclaw history [N]` | Routing history with timeline |
| `flowclaw test` | Run scoring engine unit tests |
| `flowclaw help` | Show help |

### Cron Automation

```bash
# Re-optimize routing every 30 minutes
*/30 * * * * bash ~/clawd/skills/flowclaw/scripts/flowclaw.sh auto
```

---

## 🏛️ Architecture

```
flowclaw/
├── SKILL.md                     # OpenClaw skill manifest
├── README.md                    # This file
├── LICENSE                      # MIT
├── scripts/
│   ├── flowclaw.sh             # Main CLI
│   ├── provider-usage.sh        # Usage collector (Anthropic direct + OpenClaw for rest)
│   ├── scoring-engine.py        # EDF urgency scoring algorithm
│   └── save-account.sh          # Anthropic account setup helper
└── config/                      # Auto-generated, gitignored
    ├── flowclaw-state.json     # Current routing state
    └── flowclaw-history.jsonl  # Routing decision log
```

---

## 🔒 Security

- OAuth tokens stored at `~/.openclaw/usage-tokens/` with `600` permissions
- No tokens or credentials in this repository
- Tokens are read-only — FlowClaw never modifies your credentials
- All API calls use HTTPS

---

## 🤝 Contributing

PRs welcome! Adding a new provider:

1. If OpenClaw already supports the provider, it's automatic — FlowClaw picks it up via `openclaw status --usage --json`
2. For custom providers, add a collector in `provider-usage.sh` and scorer in `scoring-engine.py`

The scoring engine is a pure function: usage JSON in → ranked recommendations out.

---

## 📜 License

MIT — see [LICENSE](LICENSE)

---

<p align="center">
  🦞<br>
  <i>A skill for <a href="https://github.com/openclaw/openclaw">OpenClaw</a></i><br>
  <i>LLM subscription usage monitoring and load balancing.</i>
</p>


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "windseeker1111",
  "slug": "flowclaw",
  "displayName": "FlowClaw",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771454636914,
    "commit": "https://github.com/openclaw/skills/commit/8a49c28d25db6726cce7417c35d6cd75b780a917"
  },
  "history": []
}
```

### config/flowclaw-state.json

```json
{
  "last_run": "2026-02-18T22:19:04Z",
  "action": "optimize",
  "primary": "anthropic/claude-opus-4-6",
  "anthropic_order": [
    "anthropic:epic",
    "anthropic:xtreme"
  ]
}
```

### scripts/flowclaw.sh

```shell
#!/bin/bash
# FlowClaw — LLM Usage Monitor & Intelligent Load Balancer
# Track usage across all your LLM subscriptions in one place,
# and optionally auto-balance routing to maximize every credit.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
TOKEN_DIR="${TOKEN_DIR:-$HOME/.openclaw/usage-tokens}"
STATE_FILE="$SCRIPT_DIR/../config/flowclaw-state.json"
HISTORY_FILE="$SCRIPT_DIR/../config/flowclaw-history.jsonl"
CACHE_FILE="/tmp/provider-usage-cache"

# ── Banner ───────────────────────────────────────────────────────────

show_banner() {
  cat <<'BANNER'

 ███████╗██╗      ██████╗ ██╗    ██╗
 ██╔════╝██║     ██╔═══██╗██║    ██║
 █████╗  ██║     ██║   ██║██║ █╗ ██║
 ██╔══╝  ██║     ██║   ██║██║███╗██║
 ██║     ███████╗╚██████╔╝╚███╔███╔╝
 ╚═╝     ╚══════╝ ╚═════╝  ╚══╝╚══╝
      ██████╗██╗      █████╗ ██╗    ██╗
     ██╔════╝██║     ██╔══██╗██║    ██║
     ██║     ██║     ███████║██║ █╗ ██║
     ██║     ██║     ██╔══██║██║███╗██║
     ╚██████╗███████╗██║  ██║╚███╔███╔╝
      ╚═════╝╚══════╝╚═╝  ╚═╝ ╚══╝╚══╝

 🦞 LLM subscription usage monitoring
 and load balancing for OpenClaw.

BANNER
}

# ── Helpers ──────────────────────────────────────────────────────────

usage_collector() {
  bash "$SCRIPT_DIR/provider-usage.sh" --json --fresh 2>/dev/null
}

scoring_engine() {
  python3 "$SCRIPT_DIR/scoring-engine.py" "$@"
}

log_history() {
  local primary="$1" action="$2" reason="${3:-}"
  mkdir -p "$(dirname "$HISTORY_FILE")"
  python3 -c "
import json, datetime
entry = {
    'timestamp': datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'),
    'primary': '$primary',
    'action': '$action',
    'reason': '$reason'
}
with open('$HISTORY_FILE', 'a') as f:
    f.write(json.dumps(entry) + '\n')
"
}

# ── Commands ─────────────────────────────────────────────────────────

cmd_status() {
  bash "$SCRIPT_DIR/provider-usage.sh" "$@"
}

cmd_monitor() {
  local format_flag=""
  local fresh_flag="--fresh"
  while [[ $# -gt 0 ]]; do
    case $1 in
      --json) format_flag="--json"; shift ;;
      --cached) fresh_flag=""; shift ;;
      *) shift ;;
    esac
  done

  # Collect usage data
  local usage_json
  usage_json=$(bash "$SCRIPT_DIR/provider-usage.sh" --json $fresh_flag 2>/dev/null)

  if [ -z "$usage_json" ] || [ "$usage_json" = "{}" ]; then
    echo "❌ No usage data available. Check provider configuration."
    exit 1
  fi

  if [ -n "$format_flag" ]; then
    echo "$usage_json"
    return
  fi

  # Human-readable usage report (no scoring, no routing recommendations)
  echo "📊 FlowClaw Usage Report"
  echo ""

  python3 - "$usage_json" <<'PYEOF'
import json, sys
from datetime import datetime, timezone

data = json.loads(sys.argv[1])

for provider_name, provider in data.items():
    if provider_name == "_meta":
        continue
    print(f"  ━━━ {provider.get('display_name', provider_name)} ━━━")
    print()

    accounts = provider.get("accounts", [])
    if not accounts:
        accounts = [provider]  # single-account provider

    for acct in accounts:
        name = acct.get("display_name", acct.get("email", acct.get("id", "unknown")))
        print(f"  👤 {name}")

        windows = acct.get("windows", [])
        for w in windows:
            label = w.get("label", w.get("type", "??"))
            pct = w.get("usage_pct", 0)
            remaining = w.get("remaining_str", "")

            bar_width = 10
            filled = int(pct / 100 * bar_width)
            bar = "█" * filled + "░" * (bar_width - filled)

            if pct >= 90:
                color = "🔴"
            elif pct >= 60:
                color = "🟡"
            else:
                color = "🟢"

            line = f"     {label:15s} {color} {bar} {pct:3.0f}%"
            if remaining:
                line += f"  ⏳{remaining}"
            print(line)

        extra = acct.get("extra_usage", {})
        if extra:
            spent = extra.get("spent", 0)
            limit = extra.get("limit", 0)
            if spent > 0 or limit > 0:
                print(f"     💰 Extra usage:    ${spent:.2f}/${limit:.2f}")
        print()

print(f"  📍 {datetime.now().strftime('%I:%M %p %Z')} · {datetime.now().strftime('%b %d, %Y')}")
PYEOF
}

cmd_score() {
  local format_flag=""
  if [[ "${1:-}" == "--json" ]]; then format_flag="--json"; fi

  local usage_json
  usage_json=$(usage_collector)

  if [ -z "$usage_json" ] || [ "$usage_json" = "{}" ]; then
    echo "❌ No usage data available. Check provider configuration."
    exit 1
  fi

  echo "$usage_json" | scoring_engine $format_flag
}

cmd_optimize() {
  local dry_run=0
  local verbose=0
  while [[ $# -gt 0 ]]; do
    case $1 in
      --dry-run) dry_run=1; shift ;;
      --verbose|-v) verbose=1; shift ;;
      *) shift ;;
    esac
  done

  # Collect and score
  local usage_json
  usage_json=$(usage_collector)
  local scored_json
  scored_json=$(echo "$usage_json" | scoring_engine --json)

  # Extract recommendations — FAMILY-AWARE routing
  # Only recommend switching to a model in the same capability family as current primary
  local recommended_primary
  local anthropic_order
  read -r recommended_primary anthropic_order < <(echo "$scored_json" | python3 -c "
import json, sys, subprocess

d = json.load(sys.stdin)

# Get current primary model from openclaw config
try:
    import pathlib, os
    cfg_path = pathlib.Path(os.path.expanduser('~/.openclaw/openclaw.json'))
    if cfg_path.exists():
        cfg = json.loads(cfg_path.read_text())
        current_primary = cfg.get('agents', {}).get('defaults', {}).get('model', {}).get('primary', '')
    else:
        current_primary = ''
except:
    current_primary = ''

# Determine current model family
def get_family(model):
    m = model.lower()
    if 'opus' in m: return 'opus'
    if 'sonnet' in m: return 'sonnet'
    if 'gemini-3-pro' in m or 'gemini-pro' in m: return 'gemini-pro'
    if 'gemini-3-flash' in m or 'gemini-flash' in m: return 'gemini-flash'
    return 'other'

current_family = get_family(current_primary) if current_primary else 'opus'

# Find best available model in the SAME family
ranked = d.get('ranked', [])
best_same_family = None
for r in ranked:
    if r['available'] and get_family(r['model']) == current_family:
        best_same_family = r['model']
        break

# Fallback: if no same-family available, use overall best
if not best_same_family:
    best_same_family = d.get('recommended_primary', '')

# Anthropic order (unchanged)
order = d.get('recommended_anthropic_order', [])

print(f\"{best_same_family or ''} {' '.join(order)}\")
")

  # Get ranked summary for display
  local ranked_summary
  ranked_summary=$(echo "$scored_json" | python3 -c "
import json, sys
d = json.load(sys.stdin)
for r in d.get('ranked', []):
    status = '✅' if r['available'] else '🚫'
    print(f\"  #{r['rank']}  {status} {r['account']:15s}  score={r['score']:.4f}  {r['reason']}\")
")

  echo "🧠 FlowClaw Optimization"
  echo ""
  echo "$ranked_summary"
  echo ""

  if [ -z "$recommended_primary" ]; then
    echo "⚠️  All accounts exhausted — no routing change needed."
    log_history "none" "skip" "all_exhausted"
    return
  fi

  echo "  🎯 Recommended primary: $recommended_primary"
  echo "  📋 Anthropic profile order: $anthropic_order"
  echo ""

  # ── Info: switching to Google provider ──
  if [[ "$recommended_primary" == google-gemini-cli/* ]]; then
    echo "  ℹ️  Routing to Google (Gemini CLI) — free tier credits available"
    echo ""
  fi

  if [ "$dry_run" -eq 1 ]; then
    echo "  🔍 DRY RUN — no changes applied."
    echo ""
    echo "  Would run:"
    echo "    openclaw models auth order set --provider anthropic $anthropic_order"
    echo "    Set primary model → $recommended_primary"
    echo "    Reorganize fallbacks accordingly"
    return
  fi

  # Apply changes
  echo "  ⚙️  Applying..."

  # 1. Reorder Anthropic profiles
  if [ -n "$anthropic_order" ]; then
    openclaw models auth order set --provider anthropic $anthropic_order 2>/dev/null && \
      echo "  ✅ Anthropic profile order updated" || \
      echo "  ⚠️  Failed to update Anthropic profile order"
  fi

  # 2. Swap primary + fallbacks in openclaw.json
  # We need to edit the JSON directly because `openclaw config set` only sets
  # the primary but doesn't reorganize fallbacks
  python3 << PYEOF
import json

config_path = "$HOME/.openclaw/openclaw.json"
recommended = "$recommended_primary"

with open(config_path) as f:
    cfg = json.load(f)

model_cfg = cfg.setdefault("agents", {}).setdefault("defaults", {}).setdefault("model", {})
current_primary = model_cfg.get("primary", "")
current_fallbacks = model_cfg.get("fallbacks", [])

# Build consolidated model list: recommended first, then all others
all_models = [current_primary] + current_fallbacks
# Remove duplicates while preserving order
seen = set()
unique_models = []
for m in all_models:
    if m and m not in seen:
        seen.add(m)
        unique_models.append(m)

# Move recommended to primary, everything else to fallbacks
if recommended in unique_models:
    unique_models.remove(recommended)

model_cfg["primary"] = recommended
model_cfg["fallbacks"] = unique_models

with open(config_path, "w") as f:
    json.dump(cfg, f, indent=4)

print(f"  ✅ Primary model set to {recommended}")
print(f"  ✅ Fallbacks: {', '.join(unique_models)}")
PYEOF

  # Log to history
  log_history "$recommended_primary" "optimize" "scored_switch"

  # Save state
  python3 -c "
import json
state = {
    'last_run': '$(date -u +%Y-%m-%dT%H:%M:%SZ)',
    'action': 'optimize',
    'primary': '$recommended_primary',
    'anthropic_order': '$anthropic_order'.split(),
}
json.dump(state, open('$STATE_FILE', 'w'), indent=2)
"

  echo ""
  echo "  ✅ FlowClaw optimized!"
  rm -f "$CACHE_FILE"
}

cmd_auto() {
  cmd_optimize "$@" 2>&1 | tee -a /tmp/flowclaw-auto.log
}

cmd_test() {
  scoring_engine --test
}

cmd_history() {
  local num_entries="${1:-20}"

  if [ ! -f "$HISTORY_FILE" ]; then
    echo "📊 No routing history yet. Run 'flowclaw optimize' first."
    return
  fi

  echo "📊 FlowClaw Routing History"
  echo ""

  python3 - "$HISTORY_FILE" "$num_entries" << 'PYEOF'
import json, sys
from datetime import datetime

history_file = sys.argv[1]
num = int(sys.argv[2])

entries = []
with open(history_file) as f:
    for line in f:
        line = line.strip()
        if line:
            entries.append(json.loads(line))

if not entries:
    print("  No entries.")
    sys.exit(0)

entries = entries[-num:]

# Assign symbols to providers
provider_map = {}
symbols = ["🔵", "🟢", "🟠", "🔴", "🟣", "⚪"]
sym_idx = 0

# Timeline
print("  ┌─── Routing Timeline ───────────────────────────────────────")
prev_primary = None
for e in entries:
    ts = e.get("timestamp", "?")
    try:
        dt = datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ")
        time_str = dt.strftime("%b %d %I:%M%p")
    except:
        time_str = ts[:16]

    primary = e.get("primary", "none")
    action = e.get("action", "?")

    if primary not in provider_map:
        provider_map[primary] = symbols[sym_idx % len(symbols)]
        sym_idx += 1
    sym = provider_map[primary]

    # Switchover marker
    if prev_primary and prev_primary != primary:
        print(f"  │  ⚡ SWITCH: {prev_primary}")
        print(f"  │         → {primary}")

    print(f"  │ {time_str:>14s}  {sym} {primary}")
    prev_primary = primary

print("  └──────────────────────────────────────────────────────────")
print()

# Distribution chart
print("  Provider Distribution:")
counts = {}
for e in entries:
    p = e.get("primary", "none")
    counts[p] = counts.get(p, 0) + 1
total = len(entries)
bar_width = 30

for provider, count in sorted(counts.items(), key=lambda x: -x[1]):
    pct = count / total * 100
    filled = int(pct / 100 * bar_width)
    bar = "█" * filled + "░" * (bar_width - filled)
    sym = provider_map.get(provider, "⚪")
    short = provider.split("/")[-1] if "/" in provider else provider
    if len(short) > 25:
        short = short[:22] + "..."
    print(f"    {sym} {short:25s} {bar} {pct:5.1f}% ({count})")

print()
print(f"  Total routing decisions: {total}")

# Switchover count
switches = 0
prev = None
for e in entries:
    p = e.get("primary", "none")
    if prev and prev != p:
        switches += 1
    prev = p
print(f"  Total switchovers: {switches}")
PYEOF
}

# ── Main ─────────────────────────────────────────────────────────────

case "${1:-help}" in
  status)   shift; cmd_status "$@" ;;
  monitor)  shift; cmd_monitor "$@" ;;
  score)    shift; cmd_score "$@" ;;
  optimize) shift; cmd_optimize "$@" ;;
  auto)     shift; cmd_auto "$@" ;;
  test)     shift; cmd_test "$@" ;;
  history)  shift; cmd_history "$@" ;;
  -h|--help|help)
    show_banner
    echo ""
    cat <<'EOF'
Usage: flowclaw <command> [options]

📊 Usage Monitoring:
  status [--fresh] [--json]        Raw usage dashboard from all providers
  monitor [--json] [--cached]      Clean usage report (no scoring/routing)

🧠 Load Balancing:
  score [--json]                   Scored ranking of all accounts
  optimize [--dry-run] [--verbose] Reorder OpenClaw routing for optimal usage
  auto                             Run optimize silently (for cron jobs)
  history [N]                      Routing history & switchover graph

🛠  Utilities:
  test                             Run scoring engine unit tests
  help                             Show this help message

Options:
  --fresh          Bypass cache, query APIs directly
  --json           Output as JSON (for piping/scripting)
  --cached         Use cached data (monitor only)
  --dry-run        Show proposed changes without applying

Examples:
  flowclaw monitor                 # Quick usage check across all providers
  flowclaw monitor --json          # Usage data as JSON for scripting
  flowclaw status --fresh          # Full provider dashboard
  flowclaw score                   # See which account FlowClaw recommends
  flowclaw optimize --dry-run      # Preview routing changes
  flowclaw optimize                # Apply optimal routing
  flowclaw history 50              # Last 50 routing decisions
EOF
    ;;
  *)
    echo "Unknown command: $1. Run 'flowclaw help' for usage."
    exit 1
    ;;
esac
```

### scripts/provider-usage.sh

```shell
#!/bin/bash
# FlowClaw — Unified Provider Usage Dashboard
# Queries all configured LLM providers for real-time usage data:
#   - Anthropic Claude Max (via direct OAuth API — supports multiple accounts)
#   - Google Gemini CLI (via OpenClaw → cloudcode-pa.googleapis.com)
#   - Google Antigravity (via OpenClaw → codexbar usage API)
#   - OpenAI Codex (via OpenClaw → chatgpt.com/backend-api/wham/usage)
#   - GitHub Copilot (via OpenClaw → api.github.com/copilot_internal/user)
#   - Ollama (local models, always available)
#
# Anthropic uses FlowClaw's own token store for multi-account support.
# All other providers use OpenClaw's unified `openclaw status --usage --json`.

set -euo pipefail

FORMAT="text"
FORCE_REFRESH=0
TOKEN_DIR="${TOKEN_DIR:-$HOME/.openclaw/usage-tokens}"
CACHE_FILE="/tmp/provider-usage-cache"
CACHE_TTL=60

while [[ $# -gt 0 ]]; do
  case $1 in
    --json) FORMAT="json"; shift ;;
    --fresh|--force) FORCE_REFRESH=1; shift ;;
    --cache-ttl) CACHE_TTL="$2"; shift 2 ;;
    -h|--help)
      cat <<'EOF'
Usage: provider-usage.sh [OPTIONS]

Unified usage dashboard for all LLM providers.

Options:
  --fresh, --force       Force refresh (ignore cache)
  --json                 JSON output
  --cache-ttl SEC        Cache TTL (default: 60)
  -h, --help             Show this help
EOF
      exit 0 ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

# Check cache
if [ "$FORCE_REFRESH" -eq 0 ] && [ -f "$CACHE_FILE" ]; then
  if [[ "$OSTYPE" == "darwin"* ]]; then
    age=$(($(date +%s) - $(stat -f%m "$CACHE_FILE")))
  else
    age=$(($(date +%s) - $(stat -c%Y "$CACHE_FILE")))
  fi
  if [ "$age" -lt "$CACHE_TTL" ]; then
    cat "$CACHE_FILE"
    exit 0
  fi
fi

# ── Helpers ──────────────────────────────────────────────────────────

secs_to_human() {
  local secs=$1
  if [ "$secs" -lt 0 ]; then secs=0; fi
  local days=$((secs / 86400))
  local hours=$(((secs % 86400) / 3600))
  local mins=$(((secs % 3600) / 60))
  if [ "$days" -gt 0 ]; then echo "${days}d ${hours}h"
  elif [ "$hours" -gt 0 ]; then echo "${hours}h ${mins}m"
  else echo "${mins}m"
  fi
}

bar() {
  local pct=${1%.*}
  local filled=$((pct / 10))
  local empty=$((10 - filled))
  local b=""
  for ((i=0; i<filled; i++)); do b+="█"; done
  for ((i=0; i<empty; i++)); do b+="░"; done
  echo "$b"
}

dot() {
  local pct=${1%.*}
  if [ "$pct" -ge 80 ]; then echo "🔴"
  elif [ "$pct" -ge 50 ]; then echo "🟡"
  else echo "🟢"
  fi
}

NOW=$(date +%s)
JSON_SECTIONS=""
TEXT_OUTPUT=""

# ── Anthropic Claude Max ─────────────────────────────────────────────
# Uses FlowClaw's own token store for multi-account support

if [ -d "$TOKEN_DIR" ]; then
  ACCT_FILES=$(ls "$TOKEN_DIR"/account-*.json 2>/dev/null || echo "")
  if [ -n "$ACCT_FILES" ]; then
    TEXT_OUTPUT+="━━━ Anthropic Claude Max ━━━━━━━━━━━━━━━━━━━━\n\n"

    for TOKEN_FILE in $ACCT_FILES; do
      LABEL=$(python3 -c "import json; d=json.load(open('$TOKEN_FILE')); print(d.get('label','?'))")
      EMAIL=$(python3 -c "import json; d=json.load(open('$TOKEN_FILE')); print(d.get('email','?'))")
      TOKEN=$(python3 -c "import json; d=json.load(open('$TOKEN_FILE')); print(d.get('accessToken',''))")

      if [ -z "$TOKEN" ]; then
        TEXT_OUTPUT+="  ⚠️  $LABEL: No token\n\n"
        continue
      fi

      RESP=$(curl -s --max-time 10 "https://api.anthropic.com/api/oauth/usage" \
        -H "Authorization: Bearer $TOKEN" \
        -H "anthropic-beta: oauth-2025-04-20" 2>/dev/null || echo "")

      if echo "$RESP" | grep -q '"error"' 2>/dev/null; then
        ERROR_MSG=$(echo "$RESP" | python3 -c "import json,sys; print(json.load(sys.stdin)['error']['message'])" 2>/dev/null || echo "API error")
        TEXT_OUTPUT+="  ⚠️  $LABEL ($EMAIL): $ERROR_MSG\n\n"
        JSON_SECTIONS+="${JSON_SECTIONS:+,}{\"provider\":\"anthropic\",\"account\":\"$LABEL\",\"email\":\"$EMAIL\",\"error\":\"$ERROR_MSG\"}"
        continue
      fi

      PARSED=$(python3 << PYEOF
import json
d = json.loads('''$RESP''')
fh = d.get('five_hour') or {}
sd = d.get('seven_day') or {}
sn = d.get('seven_day_sonnet') or {}
op = d.get('seven_day_opus') or {}
ex = d.get('extra_usage') or {}
print(fh.get('utilization', 0))
print(fh.get('resets_at', ''))
print(sd.get('utilization', 0))
print(sd.get('resets_at', ''))
print(sn.get('utilization', 0))
print(sn.get('resets_at', ''))
print(op.get('utilization', 0))
print(op.get('resets_at', ''))
print(ex.get('is_enabled', False))
print(ex.get('utilization', 0))
print(ex.get('used_credits', 0))
print(ex.get('monthly_limit', 0))
PYEOF
      )

      SESSION_PCT=$(echo "$PARSED" | sed -n '1p')
      SESSION_RESET=$(echo "$PARSED" | sed -n '2p')
      WEEKLY_PCT=$(echo "$PARSED" | sed -n '3p')
      WEEKLY_RESET=$(echo "$PARSED" | sed -n '4p')
      SONNET_PCT=$(echo "$PARSED" | sed -n '5p')
      OPUS_PCT=$(echo "$PARSED" | sed -n '7p')
      EXTRA_ENABLED=$(echo "$PARSED" | sed -n '9p')
      EXTRA_PCT=$(echo "$PARSED" | sed -n '10p')
      EXTRA_USED=$(echo "$PARSED" | sed -n '11p')
      EXTRA_LIMIT=$(echo "$PARSED" | sed -n '12p')

      parse_reset() {
        local reset_ts="$1"
        if [ -z "$reset_ts" ] || [ "$reset_ts" = "None" ] || [ "$reset_ts" = "" ]; then
          echo "—"
          return
        fi
        local clean=$(echo "$reset_ts" | sed 's/\.[0-9]*+.*//;s/\.[0-9]*Z//')
        local epoch=0
        if [[ "$OSTYPE" == "darwin"* ]]; then
          epoch=$(date -j -f "%Y-%m-%dT%H:%M:%S" "$clean" +%s 2>/dev/null || echo 0)
        else
          epoch=$(date -d "$reset_ts" +%s 2>/dev/null || echo 0)
        fi
        if [ "$epoch" -gt 0 ]; then
          secs_to_human $((epoch - NOW))
        else
          echo "—"
        fi
      }

      S_LEFT=$(parse_reset "$SESSION_RESET")
      W_LEFT=$(parse_reset "$WEEKLY_RESET")

      SI=${SESSION_PCT%.*}; WI=${WEEKLY_PCT%.*}; SNI=${SONNET_PCT%.*}; OPI=${OPUS_PCT%.*}; EI=${EXTRA_PCT%.*}

      TIER_LABEL=$(python3 -c "import json; d=json.load(open('$TOKEN_FILE')); print(d.get('rateLimitTier', d.get('subscriptionType', 'Max')))" 2>/dev/null || echo "Max")
      TEXT_OUTPUT+="  👤 $LABEL ($EMAIL) — $TIER_LABEL\n"
      TEXT_OUTPUT+="     ⏱️  5h Session:  $(dot $SI) $(bar $SI) ${SI}%  ⏳${S_LEFT}\n"
      TEXT_OUTPUT+="     📅 7d Overall:   $(dot $WI) $(bar $WI) ${WI}%  ⏳${W_LEFT}\n"
      TEXT_OUTPUT+="     💎 7d Opus:      $(dot $OPI) $(bar $OPI) ${OPI}%\n"
      TEXT_OUTPUT+="     💬 7d Sonnet:    $(dot $SNI) $(bar $SNI) ${SNI}%\n"
      if [ "$EXTRA_ENABLED" = "True" ]; then
        EXTRA_USED_FMT=$(python3 -c "print(f'{${EXTRA_USED}/100:.2f}')")
        EXTRA_LIMIT_FMT=$(python3 -c "print(f'{${EXTRA_LIMIT}/100:.2f}')")
        TEXT_OUTPUT+="     💰 Extra usage:  $(dot $EI) \$${EXTRA_USED_FMT}/\$${EXTRA_LIMIT_FMT}\n"
      fi
      TEXT_OUTPUT+="\n"

      JSON_SECTIONS+="${JSON_SECTIONS:+,}{\"provider\":\"anthropic\",\"account\":\"$LABEL\",\"email\":\"$EMAIL\",\"session\":{\"utilization\":$SESSION_PCT,\"resets_in\":\"$S_LEFT\"},\"weekly\":{\"utilization\":$WEEKLY_PCT,\"resets_in\":\"$W_LEFT\"},\"opus\":{\"utilization\":$OPUS_PCT},\"sonnet\":{\"utilization\":$SONNET_PCT},\"extra\":{\"enabled\":$( [ "$EXTRA_ENABLED" = "True" ] && echo true || echo false ),\"utilization\":$EXTRA_PCT,\"used\":$EXTRA_USED,\"limit\":$EXTRA_LIMIT}}"
    done
  fi
fi

# ── All Other Providers (via OpenClaw) ────────────────────────────────
# Uses `openclaw status --usage --json` which queries source APIs:
#   - Google Gemini CLI → cloudcode-pa.googleapis.com/v1internal:retrieveUserQuota
#   - Google Antigravity → codexbar usage API
#   - OpenAI Codex → chatgpt.com/backend-api/wham/usage
#   - GitHub Copilot → api.github.com/copilot_internal/user

if command -v openclaw >/dev/null 2>&1; then
  OPENCLAW_TMP=$(mktemp /tmp/flowclaw-oc-XXXXXX.json)
  openclaw status --usage --json > "$OPENCLAW_TMP" 2>/dev/null || echo "{}" > "$OPENCLAW_TMP"

  if python3 -c "import json; json.load(open('$OPENCLAW_TMP'))" 2>/dev/null; then
    PROVIDER_OUTPUT=$(python3 << PYEOF
import json, time

data = json.load(open("$OPENCLAW_TMP"))
usage = data.get("usage", data)
providers = usage.get("providers", [])
now = $NOW

sections = []
json_parts = []

# Provider display config
PROVIDER_CONFIG = {
    "google-gemini-cli": {"header": "Google Gemini CLI", "icon": "♊"},
    "google-antigravity": {"header": "Google Antigravity", "icon": "🌐"},
    "openai-codex": {"header": "OpenAI Codex", "icon": "🤖"},
    "github-copilot": {"header": "GitHub Copilot", "icon": "🐙"},
}

def secs_human(secs):
    if secs <= 0: return "—"
    days = secs // 86400
    hours = (secs % 86400) // 3600
    mins = (secs % 3600) // 60
    if days > 0: return f"{days}d {hours}h"
    if hours > 0: return f"{hours}h {mins}m"
    return f"{mins}m"

def bar(pct):
    pct = int(pct)
    filled = pct // 10
    empty = 10 - filled
    return "█" * filled + "░" * empty

def dot(pct):
    pct = int(pct)
    if pct >= 80: return "🔴"
    if pct >= 50: return "🟡"
    return "🟢"

for prov in providers:
    pid = prov.get("provider", "")
    if pid == "anthropic":
        continue  # handled by FlowClaw's own token store
    if pid not in PROVIDER_CONFIG:
        continue

    config = PROVIDER_CONFIG[pid]
    windows = prov.get("windows", [])
    error = prov.get("error")
    plan = prov.get("plan", "")

    header = f"━━━ {config['header']} ━━━━━━━━━━━━━━━━━━━━━━━"
    lines = [header, ""]

    if error:
        lines.append(f"  ⚠️  {error}")
        lines.append("")
        json_parts.append(f'{{"provider":"{pid}","error":"{error}"}}')
    elif not windows:
        lines.append(f"  {config['icon']} No usage data available")
        lines.append("")
        json_parts.append(f'{{"provider":"{pid}","windows":[]}}')
    else:
        # Group windows by model family for cleaner display
        json_windows = []
        for w in windows:
            label = w.get("label", "?")
            used = w.get("usedPercent", 0)
            reset_at = w.get("resetAt")
            used_int = int(used)

            reset_str = ""
            if reset_at:
                remaining = int(reset_at / 1000) - now
                if remaining > 0:
                    reset_str = f"  ⏳{secs_human(remaining)}"

            icon = config["icon"]
            if "flash" in label.lower():
                icon = "⚡"
            elif "pro" in label.lower() or "gemini" in label.lower():
                icon = "♊"
            elif "claude" in label.lower():
                icon = "🤖"
            elif "premium" in label.lower():
                icon = "💎"
            elif "chat" in label.lower():
                icon = "💬"

            lines.append(f"     {icon} {label:18s} {dot(used_int)} {bar(used_int)} {used_int}%{reset_str}")
            json_windows.append(f'{{"label":"{label}","used_pct":{used_int}}}')

        plan_str = f" ({plan})" if plan else ""
        lines.insert(2, f"  {config['icon']}{plan_str}")
        lines.append("")
        json_parts.append(f'{{"provider":"{pid}","plan":"{plan}","windows":[{",".join(json_windows)}]}}')

    for line in lines:
        print(f"TEXT:{line}")

for j in json_parts:
    print(f"JSON:{j}")
PYEOF
    )

    # Parse the output
    while IFS= read -r line; do
      if [[ "$line" == TEXT:* ]]; then
        TEXT_OUTPUT+="${line#TEXT:}\n"
      elif [[ "$line" == JSON:* ]]; then
        JSON_SECTIONS+="${JSON_SECTIONS:+,}${line#JSON:}"
      fi
    done <<< "$PROVIDER_OUTPUT"
  fi
  rm -f "$OPENCLAW_TMP"
fi

# ── Ollama (Local Models) ────────────────────────────────────────────

if command -v ollama >/dev/null 2>&1; then
  OLLAMA_RUNNING=$(curl -s --max-time 2 http://localhost:11434/api/tags 2>/dev/null || echo "")
  if [ -n "$OLLAMA_RUNNING" ] && echo "$OLLAMA_RUNNING" | python3 -c "import json,sys; json.load(sys.stdin)" 2>/dev/null; then
    OLLAMA_MODELS=$(echo "$OLLAMA_RUNNING" | python3 -c "
import json, sys
d = json.load(sys.stdin)
models = d.get('models', [])
for m in models:
    name = m.get('name', '?')
    size_gb = m.get('size', 0) / (1024**3)
    print(f'{name}|{size_gb:.1f}GB')
")
    if [ -n "$OLLAMA_MODELS" ]; then
      TEXT_OUTPUT+="━━━ Ollama (Local) ━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
      while IFS='|' read -r OL_NAME OL_SIZE; do
        TEXT_OUTPUT+="  🖥️  $OL_NAME ($OL_SIZE)  🟢 Always available\n"
        JSON_SECTIONS+="${JSON_SECTIONS:+,}{\"provider\":\"ollama\",\"model\":\"$OL_NAME\",\"size\":\"$OL_SIZE\",\"available\":true}"
      done <<< "$OLLAMA_MODELS"
      TEXT_OUTPUT+="\n"
    fi
  fi
fi

# ── Output ───────────────────────────────────────────────────────────

if [ -z "$TEXT_OUTPUT" ]; then
  TEXT_OUTPUT="❌ No providers configured.\n"
  TEXT_OUTPUT+="   Run 'flowclaw setup' to add your first provider.\n"
fi

if [ "$FORMAT" = "json" ]; then
  OUTPUT="{\"providers\":[$JSON_SECTIONS],\"checked_at\":\"$(date -u +%Y-%m-%dT%H:%M:%SZ)\"}"
else
  OUTPUT="🦞 FlowClaw — LLM Provider Dashboard\n\n${TEXT_OUTPUT}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n📍 $(date '+%I:%M %p %Z') · $(date '+%b %d, %Y')"
fi

echo -e "$OUTPUT" > "$CACHE_FILE"
echo -e "$OUTPUT"
```

### scripts/save-account.sh

```shell
#!/bin/bash
# FlowClaw Account Setup — Save Claude Code CLI OAuth token for multi-account monitoring
# Supports up to 4+ accounts. Run 'claude login', then this script to save the token.

set -euo pipefail

TOKEN_DIR="${TOKEN_DIR:-$HOME/.openclaw/usage-tokens}"
mkdir -p "$TOKEN_DIR"

echo "🧠 FlowClaw — Add Account"
echo ""

# Check for Claude Code CLI
if ! command -v claude >/dev/null 2>&1; then
  echo "❌ Claude Code CLI not found."
  echo "   Install: npm install -g @anthropic-ai/claude-code"
  exit 1
fi

# Read current keychain credential
CREDS=$(security find-generic-password -s "Claude Code-credentials" -w 2>/dev/null || echo "")
if [ -z "$CREDS" ]; then
  echo "❌ No Claude Code credentials found in Keychain."
  echo "   Run 'claude login' first, then try again."
  exit 1
fi

# Parse token
PARSED=$(python3 << 'PYEOF'
import json, sys
creds = json.loads(sys.argv[1] if len(sys.argv) > 1 else input())
oauth = creds.get("claudeAiOauth", {})
if not oauth.get("accessToken"):
    print("ERROR: No access token found")
    sys.exit(1)
scopes = oauth.get("scopes", [])
if "user:profile" not in scopes:
    print(f"WARNING: Token missing 'user:profile' scope. Has: {scopes}")
sub = oauth.get("subscriptionType", "unknown")
tier = oauth.get("rateLimitTier", "unknown")
print(f"OK|{sub}|{tier}")
PYEOF
<<< "$CREDS")

if [[ "$PARSED" == ERROR* ]]; then
  echo "❌ $PARSED"
  exit 1
fi

if [[ "$PARSED" == WARNING* ]]; then
  echo "⚠️  $PARSED"
  echo "   The token may not work for usage monitoring."
  echo "   Try: claude logout && claude login"
  exit 1
fi

SUB_TYPE=$(echo "$PARSED" | cut -d'|' -f2)
TIER=$(echo "$PARSED" | cut -d'|' -f3)

# Ask for label
EXISTING=$(ls "$TOKEN_DIR"/account-*.json 2>/dev/null | wc -l | tr -d ' ')
echo "📊 Found token: $SUB_TYPE ($TIER)"
echo "📁 Existing accounts: $EXISTING"
echo ""

read -p "Account label (e.g., 'work', 'personal', 'main'): " LABEL
if [ -z "$LABEL" ]; then
  echo "❌ Label required."
  exit 1
fi

read -p "Email for this account: " EMAIL
if [ -z "$EMAIL" ]; then
  echo "❌ Email required."
  exit 1
fi

# Check for duplicate labels
for f in "$TOKEN_DIR"/account-*.json; do
  [ -f "$f" ] || continue
  EXISTING_LABEL=$(python3 -c "import json; print(json.load(open('$f')).get('label',''))")
  if [ "$EXISTING_LABEL" = "$LABEL" ]; then
    read -p "⚠️  Account '$LABEL' already exists. Overwrite? (y/N): " OVERWRITE
    if [ "${OVERWRITE,,}" != "y" ]; then
      echo "Aborted."
      exit 0
    fi
    # Remove old one, will be recreated
    rm "$f"
    EXISTING=$((EXISTING - 1))
    break
  fi
done

# Determine account number
ACCT_NUM=$((EXISTING + 1))
ACCT_FILE="$TOKEN_DIR/account-${ACCT_NUM}.json"

# Save token
python3 << PYEOF
import json
creds = json.loads('''$CREDS''')
oauth = creds["claudeAiOauth"]
account = {
    "label": "$LABEL",
    "email": "$EMAIL",
    "accessToken": oauth["accessToken"],
    "refreshToken": oauth["refreshToken"],
    "expiresAt": oauth["expiresAt"],
    "subscriptionType": oauth.get("subscriptionType"),
    "rateLimitTier": oauth.get("rateLimitTier"),
    "scopes": oauth.get("scopes", []),
}
with open("$ACCT_FILE", "w") as f:
    json.dump(account, f, indent=2)
PYEOF

chmod 600 "$ACCT_FILE"

echo ""
echo "✅ Account saved: $ACCT_FILE"
echo "   Label: $LABEL"
echo "   Email: $EMAIL"
echo "   Type: $SUB_TYPE ($TIER)"
echo ""

# Test it
echo "🔍 Testing usage API..."
RESULT=$(python3 << PYEOF
import json, urllib.request
d = json.load(open("$ACCT_FILE"))
req = urllib.request.Request("https://api.anthropic.com/api/oauth/usage",
    headers={"Authorization": f"Bearer {d['accessToken']}", "anthropic-beta": "oauth-2025-04-20"})
try:
    resp = urllib.request.urlopen(req)
    data = json.loads(resp.read())
    fh = data.get("five_hour", {})
    sd = data.get("seven_day", {})
    print(f"OK|5h: {fh.get('utilization',0)}%|7d: {sd.get('utilization',0)}%")
except Exception as e:
    print(f"ERROR|{e}")
PYEOF
)

if [[ "$RESULT" == OK* ]]; then
  echo "   ✅ API working: $(echo "$RESULT" | cut -d'|' -f2-)"
else
  echo "   ❌ API error: $(echo "$RESULT" | cut -d'|' -f2)"
fi

echo ""
TOTAL=$(ls "$TOKEN_DIR"/account-*.json 2>/dev/null | wc -l | tr -d ' ')
echo "📊 Total accounts configured: $TOTAL"
echo "   Run 'flowclaw status --fresh' to see all accounts."
```

### scripts/scoring-engine.py

```python
#!/usr/bin/env python3
"""FlowClaw Scoring Engine — EDF-based urgency scoring for LLM account routing.

Reads usage JSON from stdin (produced by usage collector), computes urgency
scores for each account, and outputs a ranked list with recommended routing.

Providers: Anthropic, Google Gemini CLI, Google Antigravity, OpenAI Codex,
           GitHub Copilot, Ollama

Scoring based on Earliest Deadline First + perishable inventory management:
  score = urgency * 0.30 + availability * 0.25 + proximity * 0.15
        + weekly_headroom * 0.20 + tier_bonus * 0.10

The weekly_headroom factor ensures accounts near their weekly limit are
deprioritized — prefer the account with more long-term capacity even if
both have available session capacity.
"""

import json
import sys
from dataclasses import dataclass, field

# ── Provider tier bonuses (cost optimization) ─────────────────────────
TIER_BONUS = {
    "google": 0.8,             # Free tier (Gemini CLI / Antigravity), prefer strongly
    "google-gemini-cli": 0.5,  # Paid Gemini CLI, still preferred
    "google-antigravity": 0.8, # Free Antigravity tier
    "anthropic": 0.0,          # Subscription baseline
    "openai": 0.0,             # Codex subscription baseline
    "github-copilot": 0.0,     # Copilot subscription baseline
    "ollama": -0.3,            # Quality penalty, but always available
}

TIER_EXTRA_PENALTY = -1.0  # Heavy penalty when burning extra usage $$$

# ── Scoring weights ───────────────────────────────────────────────────
W_URGENCY = 0.30       # Credits wasting per hour (session-level)
W_AVAILABILITY = 0.25  # Remaining capacity (dampened)
W_PROXIMITY = 0.15     # How close to reset deadline
W_WEEKLY = 0.20        # Long-term headroom (7d usage)
W_TIER = 0.10          # Provider cost preference

@dataclass
class ScoredAccount:
    provider: str
    account: str
    email: str
    profile_id: str       # OpenClaw profile ID
    model: str            # OpenClaw model string
    score: float
    available: bool
    reason: str
    utilization: float
    resets_in: str
    family: str = field(default="other")

def parse_reset_hours(resets_in: str) -> float:
    """Parse human-readable reset string to hours. Returns 999 if unknown."""
    if not resets_in or resets_in in ("—", "unknown", ""):
        return 999.0
    hours = 0.0
    parts = resets_in.split()
    for part in parts:
        if part.endswith("d"):
            hours += float(part[:-1]) * 24
        elif part.endswith("h"):
            hours += float(part[:-1])
        elif part.endswith("m"):
            hours += float(part[:-1]) / 60
    return max(hours, 0.01)

def model_family(model: str) -> str:
    """Classify a model into a capability family for fair comparison."""
    m = model.lower()
    if "opus" in m:
        return "opus"
    elif "sonnet" in m:
        return "sonnet"
    elif "gpt-5.2" in m or "gpt-5" in m and "mini" not in m:
        return "gpt5"
    elif "gpt-5-mini" in m or "gpt-4o" in m:
        return "gpt5-mini"
    elif "gemini-3-pro" in m or "gemini-pro" in m:
        return "gemini-pro"
    elif "gemini-3-flash" in m or "gemini-flash" in m:
        return "gemini-flash"
    elif "ollama" in m:
        return "local"
    return "other"


def score_anthropic(account: dict) -> list[ScoredAccount]:
    """Score an Anthropic Max account."""
    email = account.get("email", "?")
    name = account.get("account", "?")
    profile_id = f"anthropic:{name}"
    model = "anthropic/claude-opus-4-6"

    session = account.get("session", {})
    weekly = account.get("weekly", {})
    extra = account.get("extra", {})

    s_util = session.get("utilization", 0)
    w_util = weekly.get("utilization", 0)
    s_reset_h = parse_reset_hours(session.get("resets_in", ""))
    w_reset_h = parse_reset_hours(weekly.get("resets_in", ""))

    if s_util >= 100:
        return [ScoredAccount(
            provider="anthropic", account=name, email=email,
            profile_id=profile_id, model=model,
            score=0.0, available=False,
            reason=f"5h session limit (resets in {session.get('resets_in', '?')})",
            utilization=s_util, resets_in=session.get("resets_in", "?")
        )]
    if w_util >= 100:
        return [ScoredAccount(
            provider="anthropic", account=name, email=email,
            profile_id=profile_id, model=model,
            score=0.0, available=False,
            reason=f"7d weekly limit (resets in {weekly.get('resets_in', '?')})",
            utilization=w_util, resets_in=weekly.get("resets_in", "?")
        )]

    s_remaining = (100 - s_util) / 100
    w_remaining = (100 - w_util) / 100
    s_pressure = s_util / max(s_reset_h, 0.01)
    w_pressure = w_util / max(w_reset_h, 0.01)

    # Session urgency (5h window) — how fast are session credits expiring?
    if s_pressure > w_pressure:
        remaining, reset_h = s_remaining, s_reset_h
        window_h = 5.0
        resets_in = session.get("resets_in", "?")
    else:
        remaining, reset_h = w_remaining, w_reset_h
        window_h = 168.0
        resets_in = weekly.get("resets_in", "?")

    urgency = remaining / reset_h if reset_h > 0 else 0
    availability = remaining ** 0.5
    proximity = max(0, 1 - reset_h / window_h)

    # Weekly headroom — how much 7-day capacity remains?
    # An account at 96% weekly should be heavily deprioritized vs 51%...
    # UNLESS the weekly window is about to reset (≤12h) — then burn it!
    weekly_headroom = w_remaining  # 1.0 = fresh, 0.0 = exhausted
    if w_reset_h <= 6:
        # About to reset — ignore weekly headroom entirely, burn away
        weekly_headroom = 1.0
    elif w_reset_h <= 12:
        # Transitional zone: linearly reduce the penalty from 12h→6h
        # At 12h: use actual headroom; at 6h: treat as fully fresh
        blend = (w_reset_h - 6) / 6  # 1.0 at 12h, 0.0 at 6h
        weekly_headroom = w_remaining * blend + 1.0 * (1 - blend)

    tier = TIER_BONUS.get("anthropic", 0)
    if extra.get("enabled") and extra.get("utilization", 0) >= 100:
        tier += TIER_EXTRA_PENALTY * 0.3

    score = (
        urgency * W_URGENCY +
        availability * W_AVAILABILITY +
        proximity * W_PROXIMITY +
        weekly_headroom * W_WEEKLY +
        tier * W_TIER
    )

    return [ScoredAccount(
        provider="anthropic", account=name, email=email,
        profile_id=profile_id, model=model,
        score=round(score, 4), available=True,
        reason=f"5h:{s_util}% 7d:{w_util}%",
        utilization=max(s_util, w_util), resets_in=resets_in
    )]


def score_google(account: dict) -> list[ScoredAccount]:
    """Score a Google account (via Gemini CLI).
    
    Google provides access to both Claude and Gemini models through a single account.
    OpenClaw provider: google-gemini-cli/*
    """
    email = account.get("email", "?")
    provider_prefix = "google-gemini-cli"
    
    results = []
    models = [
        ("claude", f"{provider_prefix}/claude-opus-4-6-thinking", "🤖"),
        ("gemini_pro", f"{provider_prefix}/gemini-3-pro-high", "♊"),
        ("gemini_flash", f"{provider_prefix}/gemini-3-flash", "⚡"),
    ]

    for key, model, emoji in models:
        data = account.get(key, {})
        util = data.get("used_pct", 0)
        resets_in = data.get("resets_in", "?")
        reset_h = parse_reset_hours(resets_in)

        if util >= 100:
            results.append(ScoredAccount(
                provider="google", account=f"google-{key}", email=email,
                profile_id=f"{provider_prefix}:{email}", model=model,
                score=0.0, available=False,
                reason=f"Limit reached (resets in {resets_in})",
                utilization=util, resets_in=resets_in
            ))
            continue

        remaining = (100 - util) / 100
        urgency = remaining / reset_h if reset_h > 0 else 0
        availability = remaining ** 0.5
        proximity = max(0, 1 - reset_h / 12.0)
        weekly_headroom = remaining  # single-window provider
        tier = TIER_BONUS.get("google", TIER_BONUS.get(provider_prefix, 0))

        score = (
            urgency * W_URGENCY +
            availability * W_AVAILABILITY +
            proximity * W_PROXIMITY +
            weekly_headroom * W_WEEKLY +
            tier * W_TIER
        )

        results.append(ScoredAccount(
            provider="google", account=f"google-{key}", email=email,
            profile_id=f"{provider_prefix}:{email}", model=model,
            score=round(score, 4), available=True,
            reason=f"{util}% used",
            utilization=util, resets_in=resets_in
        ))

    return results


def score_openai(account: dict) -> list[ScoredAccount]:
    """Score an OpenAI account. API-based billing (no hard rate windows like Anthropic)."""
    source = account.get("source", "api")
    today_tokens = account.get("today_tokens", 0)
    available = account.get("available", True)
    error = account.get("error", "")
    
    if error:
        return [ScoredAccount(
            provider="openai", account="openai-api", email="api",
            profile_id="openai:default", model="openai/gpt-5.2",
            score=0.0, available=False,
            reason=f"Error: {error}",
            utilization=0, resets_in="—"
        )]
    
    # OpenAI is pay-per-token — always available if key works
    # Lower tier bonus than free Google, but no rate limits
    tier = TIER_BONUS.get("openai", 0)
    score = (0.5 * W_URGENCY) + (1.0 * W_AVAILABILITY) + (0.0 * W_PROXIMITY) + (1.0 * W_WEEKLY) + (tier * W_TIER)
    
    return [ScoredAccount(
        provider="openai", account="openai-api", email="api",
        profile_id="openai:default", model="openai/gpt-5.2",
        score=round(score, 4), available=available,
        reason=f"API ({today_tokens // 1000}K tokens today)",
        utilization=0, resets_in="never"
    )]


def score_ollama(account: dict) -> list[ScoredAccount]:
    """Score Ollama local model. Always available, quality penalty."""
    model = account.get("model", "unknown")
    size = account.get("size", "?")
    tier = TIER_BONUS.get("ollama", -0.3)
    score = (0.0 * W_URGENCY) + (1.0 * W_AVAILABILITY) + (0.0 * W_PROXIMITY) + (1.0 * W_WEEKLY) + (tier * W_TIER)
    return [ScoredAccount(
        provider="ollama", account=f"local-{model}", email="localhost",
        profile_id=f"ollama:{model}", model=f"ollama/{model}",
        score=round(score, 4), available=True,
        reason=f"Local ({size})",
        utilization=0, resets_in="never"
    )]


def score_all(data: dict) -> list[ScoredAccount]:
    """Score all accounts from usage JSON."""
    scored = []
    for entry in data.get("providers", []):
        provider = entry.get("provider", "")
        if provider == "anthropic":
            scored.extend(score_anthropic(entry))
        elif provider == "google":
            scored.extend(score_google(entry))
        elif provider == "openai":
            scored.extend(score_openai(entry))
        elif provider == "ollama":
            scored.extend(score_ollama(entry))
    for s in scored:
        s.family = model_family(s.model)
    return sorted(scored, key=lambda s: s.score, reverse=True)


def best_per_family(scored: list[ScoredAccount]) -> dict[str, ScoredAccount]:
    """Return the best available account for each model family."""
    best = {}
    for s in scored:
        fam = model_family(s.model)
        if fam not in best and s.available:
            best[fam] = s
    return best


def run_tests():
    """Built-in unit tests."""
    print("Running scoring engine tests...\n")

    # Test 1: Anthropic 100% session → blocked
    result = score_anthropic({"account": "test", "email": "t@t.com",
        "session": {"utilization": 100, "resets_in": "2h 30m"},
        "weekly": {"utilization": 41, "resets_in": "6d 12h"},
        "extra": {"enabled": True, "utilization": 100}})
    assert not result[0].available
    assert result[0].score == 0.0
    print("  ✅ Test 1: Anthropic 100% session → blocked")

    # Test 2: High urgency (resets soon)
    result = score_anthropic({"account": "soon", "email": "t@t.com",
        "session": {"utilization": 50, "resets_in": "10m"},
        "weekly": {"utilization": 20, "resets_in": "5d"},
        "extra": {"enabled": False}})
    soon_score = result[0].score
    print(f"  ✅ Test 2: 50% used, resets in 10m → score={soon_score:.4f}")

    # Test 3: Low urgency (resets far)
    result = score_anthropic({"account": "late", "email": "t@t.com",
        "session": {"utilization": 50, "resets_in": "4h 50m"},
        "weekly": {"utilization": 50, "resets_in": "6d"},
        "extra": {"enabled": False}})
    late_score = result[0].score
    assert soon_score > late_score
    print(f"  ✅ Test 3: 50% used, resets in 6d → score={late_score:.4f}")

    # Test 4: Google 0% → high score (free tier bonus)
    result = score_google({"email": "t@t.com",
        "claude": {"used_pct": 0, "resets_in": "12h"},
        "gemini_pro": {"used_pct": 0, "resets_in": "12h"},
        "gemini_flash": {"used_pct": 0, "resets_in": "12h"}})
    assert all(r.available for r in result)
    assert all(r.score > 0 for r in result), "Google free tier should score positive"
    print(f"  ✅ Test 4: Google 0% → scores={[r.score for r in result]}")

    # Test 5: Google mixed usage
    result = score_google({"email": "t@t.com",
        "claude": {"used_pct": 100, "resets_in": "3h"},
        "gemini_pro": {"used_pct": 50, "resets_in": "6h"},
        "gemini_flash": {"used_pct": 0, "resets_in": "12h"}})
    assert not result[0].available
    assert result[1].available
    assert "google-gemini-cli" in result[0].profile_id
    print(f"  ✅ Test 5: Google mixed → Claude blocked, Gemini available")

    # Test 6: OpenAI always available
    result = score_openai({"source": "api", "today_tokens": 50000, "available": True})
    assert result[0].available
    assert result[0].score > 0
    print(f"  ✅ Test 6: OpenAI API → score={result[0].score:.4f}")

    # Test 7: Family classification
    assert model_family("anthropic/claude-opus-4-6") == "opus"
    assert model_family("google-gemini-cli/claude-opus-4-6-thinking") == "opus"
    assert model_family("google-gemini-cli/gemini-3-pro-high") == "gemini-pro"
    assert model_family("openai/gpt-5.2") == "gpt5"
    assert model_family("openai/gpt-5-mini") == "gpt5-mini"
    print(f"  ✅ Test 7: Model family classification correct")

    # Test 8: Cross-provider family routing
    data = {"providers": [
        {"provider": "anthropic", "account": "work", "email": "w@t.com",
         "session": {"utilization": 80, "resets_in": "1h"},
         "weekly": {"utilization": 60, "resets_in": "3d"},
         "extra": {"enabled": False}},
        {"provider": "google", "email": "g@t.com",
         "claude": {"used_pct": 10, "resets_in": "12h"},
         "gemini_pro": {"used_pct": 5, "resets_in": "12h"},
         "gemini_flash": {"used_pct": 0, "resets_in": "12h"}},
    ]}
    scored = score_all(data)
    families = best_per_family(scored)
    assert "opus" in families, "Should have opus family"
    assert "gemini-pro" in families, "Should have gemini-pro family"
    print(f"  ✅ Test 8: Cross-provider family routing → {list(families.keys())}")

    print("\n✅ All tests passed!")


def main():
    if "--test" in sys.argv:
        run_tests()
        return

    if "--file" in sys.argv:
        idx = sys.argv.index("--file") + 1
        data = json.load(open(sys.argv[idx]))
    else:
        data = json.load(sys.stdin)

    scored = score_all(data)
    output_format = "json" if "--json" in sys.argv else "text"

    if output_format == "json":
        family_best = best_per_family(scored)
        result = {
            "ranked": [{
                "rank": i + 1,
                "provider": s.provider,
                "account": s.account,
                "email": s.email,
                "profile_id": s.profile_id,
                "model": s.model,
                "family": s.family,
                "score": s.score,
                "available": s.available,
                "reason": s.reason,
                "utilization": s.utilization,
                "resets_in": s.resets_in,
            } for i, s in enumerate(scored)],
            "recommended_primary": next((s.model for s in scored if s.available), None),
            "recommended_per_family": {fam: s.model for fam, s in family_best.items()},
            "recommended_anthropic_order": [s.profile_id for s in scored if s.provider == "anthropic"],
        }
        print(json.dumps(result, indent=2))
    else:
        print("🧠 FlowClaw Scoring\n")
        for i, s in enumerate(scored):
            status = "✅" if s.available else "🚫"
            print(f"  #{i+1}  {status} {s.account:15s}  [{s.family:12s}]  score={s.score:.4f}  {s.reason}")
            print(f"       model: {s.model}")
            print(f"       profile: {s.profile_id}  resets: {s.resets_in}")
            print()

        best = next((s for s in scored if s.available), None)
        if best:
            print(f"  🎯 Recommended: {best.account} ({best.model})")
        else:
            print("  ⚠️  All accounts exhausted!")


if __name__ == "__main__":
    main()
```

