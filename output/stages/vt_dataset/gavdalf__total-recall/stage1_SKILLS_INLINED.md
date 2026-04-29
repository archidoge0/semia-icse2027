---
name: total-recall
description: "The only memory skill that watches on its own. No database. No vectors. No manual saves. Just an LLM observer that compresses your conversations into prioritised notes, consolidates when they grow, and recovers anything missed. Five layers of redundancy, zero maintenance. ~$0.10/month. While other memory skills ask you to remember to remember, this one just pays attention."
metadata:
  openclaw:
    emoji: "🧠"
    requires:
      bins: ["jq", "curl"]
    env:
      - key: OPENROUTER_API_KEY
        label: "OpenRouter API key (for LLM calls)"
        required: true
    config:
      memorySearch:
        description: "Enable memory search on observations.md for cross-session recall"
---

# Total Recall — Autonomous Agent Memory

**The only memory skill that watches on its own.**

No database. No vectors. No manual saves. Just an LLM observer that compresses your conversations into prioritised notes, consolidates when they grow, and recovers anything missed. Five layers of redundancy, zero maintenance. ~$0.10/month.

While other memory skills ask you to remember to remember, this one just pays attention.

## Architecture

```
Layer 1: Observer (cron, every 15-30 min)
    ↓ compresses recent messages → observations.md
Layer 2: Reflector (auto-triggered when observations > 8000 words)
    ↓ consolidates, removes superseded info → 40-60% reduction
Layer 3: Session Recovery (runs on every /new or /reset)
    ↓ catches any session the Observer missed
Layer 4: Reactive Watcher (inotify daemon, Linux only)
    ↓ triggers Observer after 40+ new JSONL writes, 5-min cooldown
Layer 5: Pre-compaction hook (memoryFlush)
    ↓ emergency capture before OpenClaw compacts context
```

## What It Does

- **Observer** reads recent session transcripts (JSONL), sends them to an LLM (Gemini Flash), and appends compressed observations to `observations.md` with priority levels (🔴 high, 🟡 medium, 🟢 low)
- **Reflector** kicks in when observations grow too large, consolidating related items and dropping stale low-priority entries
- **Session Recovery** runs at session start, checks if the previous session was captured, and does an emergency observation if not
- **Reactive Watcher** watches the session directory with inotify so high-activity periods get captured faster than the cron interval
- **Pre-compaction hook** fires when OpenClaw is about to compact context, ensuring nothing is lost

## Quick Start

### 1. Install the skill
```bash
clawdhub install total-recall
```

### 2. Set your OpenRouter API key
Add to your `.env` or OpenClaw config:
```bash
OPENROUTER_API_KEY=sk-or-v1-xxxxx
```

### 3. Run the setup script
```bash
bash skills/total-recall/scripts/setup.sh
```

This will:
- Create the memory directory structure (`memory/`, `logs/`, backups)
- On Linux with inotify + systemd: install the reactive watcher service
- Print cron job and agent configuration instructions for you to add manually

### 4. Configure your agent to load observations

Add to your agent's workspace context (e.g., `MEMORY.md` or system prompt):
```
At session startup, read `memory/observations.md` for cross-session context.
```

Or use OpenClaw's `memoryFlush.systemPrompt` to inject a startup instruction.

## Platform Support

| Platform | Observer + Reflector + Recovery | Reactive Watcher |
|----------|-------------------------------|-----------------|
| Linux (Debian/Ubuntu/etc.) | ✅ Full support | ✅ With inotify-tools |
| macOS | ✅ Full support | ❌ Not available (cron-only) |

All core scripts use portable bash — `stat`, `date`, and `md5` commands are handled cross-platform via `_compat.sh`.

## Configuration

All scripts read from environment variables with sensible defaults:

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENROUTER_API_KEY` | (required) | OpenRouter API key for LLM calls |
| `MEMORY_DIR` | `$OPENCLAW_WORKSPACE/memory` | Where observations.md lives |
| `SESSIONS_DIR` | `~/.openclaw/agents/main/sessions` | OpenClaw session transcripts |
| `OBSERVER_MODEL` | `google/gemini-2.5-flash` | Primary model for compression |
| `OBSERVER_FALLBACK_MODEL` | `google/gemini-2.0-flash-001` | Fallback if primary fails |
| `OBSERVER_LOOKBACK_MIN` | `15` | Minutes to look back (daytime) |
| `OBSERVER_MORNING_LOOKBACK_MIN` | `480` | Minutes to look back (before 8am) |
| `OBSERVER_LINE_THRESHOLD` | `40` | Lines before reactive trigger (Linux) |
| `OBSERVER_COOLDOWN_SECS` | `300` | Cooldown between reactive triggers (Linux) |
| `REFLECTOR_WORD_THRESHOLD` | `8000` | Words before reflector runs |
| `OPENCLAW_WORKSPACE` | `~/clawd` | Workspace root |

## Files Created

```
memory/
  observations.md          # The main observation log (loaded at startup)
  observation-backups/     # Reflector backups (last 10 kept)
  .observer-last-run       # Timestamp of last observer run
  .observer-last-hash      # Dedup hash of last processed messages
logs/
  observer.log
  reflector.log
  session-recovery.log
  observer-watcher.log
```

## Cron Jobs

The setup script creates these OpenClaw cron jobs:

| Job | Schedule | Description |
|-----|----------|-------------|
| `memory-observer` | Every 15 min | Compress recent conversation |
| `memory-reflector` | Hourly | Consolidate if observations are large |

## Reactive Watcher (Linux only)

The reactive watcher uses `inotifywait` to detect session activity and trigger the observer faster than cron alone. It requires Linux with `inotify-tools` installed.

On macOS, the watcher is not available — the 15-minute cron provides full coverage.

```bash
# Install inotify-tools (Debian/Ubuntu)
sudo apt install inotify-tools

# Check watcher status
systemctl --user status total-recall-watcher

# View logs
journalctl --user -u total-recall-watcher -f
```

## Cost

Using Gemini 2.5 Flash via OpenRouter:
- ~$0.05-0.15/month for typical usage (observer + reflector)
- ~15-30 cron runs/day, each processing a few hundred tokens

## How It Works (Technical)

### Observer
1. Finds recently modified session JSONL files
2. Filters out subagent/cron sessions
3. Extracts user + assistant messages from the lookback window
4. Deduplicates using MD5 hash comparison
5. Sends to LLM with the observer prompt (priority-based compression)
6. Appends result to `observations.md`
7. If observations > word threshold, triggers reflector

### Reflector
1. Backs up current observations
2. Sends entire log to LLM with consolidation instructions
3. Validates output is shorter than input (sanity check)
4. Replaces observations with consolidated version
5. Cleans old backups (keeps last 10)

### Session Recovery
1. Runs at every `/new` or `/reset`
2. Hashes recent lines of the last session file
3. Compares against stored hash from last observer run
4. If mismatch: runs observer in recovery mode (4-hour lookback)
5. Fallback: raw message extraction if observer fails

### Reactive Watcher
1. Uses `inotifywait` to monitor session directory
2. Counts JSONL writes to main session files only
3. After 40+ lines: triggers observer (with 5-min cooldown)
4. Resets counter when cron/external observer runs detected

## Customizing the Prompts

The observer and reflector system prompts are in `prompts/`:
- `prompts/observer-system.txt` — controls how conversations are compressed
- `prompts/reflector-system.txt` — controls how observations are consolidated

Edit these to match your agent's personality and priorities.

## Inspired By

This system is inspired by how human memory works during sleep — the hippocampus (observer) captures experiences, and during sleep consolidation (reflector), important memories are strengthened while noise is discarded.

Read more: [Your AI Has an Attention Problem](https://gavlahh.substack.com/p/your-ai-has-an-attention-problem)

*"Get your ass to Mars." — Well, get your agent's memory to work.*

## [Additional Markdown]

### CODE_OF_CONDUCT.md

# Code of Conduct

## Our Pledge

We are committed to making participation in this project a harassment-free experience for everyone.

## Our Standards

Examples of behavior that contributes to a positive environment:
- Being respectful and inclusive
- Gracefully accepting constructive criticism
- Focusing on what is best for the community

Examples of unacceptable behavior:
- Harassment, trolling, or personal attacks
- Publishing others' private information

## Enforcement

Instances of unacceptable behavior may be reported by opening an issue or contacting the maintainer. All complaints will be reviewed.

This Code of Conduct is adapted from the [Contributor Covenant](https://www.contributor-covenant.org/).

### CONTRIBUTING.md

# Contributing

Thanks for your interest in contributing to OpenClaw Memory!

## How to Contribute

1. **Bug reports** — Open an issue describing what happened, what you expected, and your setup (OS, OpenClaw version, model used).

2. **Feature requests** — Open an issue describing what you'd like and why. Bonus points for describing your use case.

3. **Pull requests** — Fork the repo, make your changes, and submit a PR. Please:
   - Keep changes focused (one feature/fix per PR)
   - Test on a clean install if possible
   - Update docs if your change affects usage

## Code Style

- Bash scripts: use `set -eo pipefail`, quote variables, use `${VAR:-default}` for optional env vars
- Keep it simple — the whole point is zero dependencies beyond bash/jq/curl

## Questions?

Open an issue or find us in the [OpenClaw Discord](https://discord.com/invite/clawd).

### INSTALL-AGENT.md

# Agent Integration Guide

## Quick Setup

1. Install the skill:
   ```bash
   clawdhub install total-recall
   # OR
   git clone https://github.com/gavdalf/total-recall.git ~/your-workspace/skills/total-recall
   ```

2. Run setup:
   ```bash
   OPENCLAW_WORKSPACE=~/your-workspace bash skills/total-recall/scripts/setup.sh
   ```

3. Add to your agent's startup procedure (e.g., AGENTS.md):
   ```
   OPENCLAW_WORKSPACE=~/your-workspace bash skills/total-recall/scripts/session-recovery.sh
   ```

4. Add cron jobs (via OpenClaw cron or system crontab):
   ```
   # Observer — every 15 minutes
   */15 * * * * OPENCLAW_WORKSPACE=~/your-workspace bash ~/your-workspace/skills/total-recall/scripts/observer-agent.sh

   # Reflector — hourly check
   0 * * * * OPENCLAW_WORKSPACE=~/your-workspace bash ~/your-workspace/skills/total-recall/scripts/reflector-agent.sh
   ```

5. Add to your agent's context/system prompt:
   ```
   At session startup, read memory/observations.md for cross-session context.
   ```

## Configuration

See [SKILL.md](SKILL.md) for full configuration options, environment variables, and advanced setup.

## Pre-Compaction Hook

For maximum protection, configure OpenClaw's `memoryFlush` to run the observer in `--flush` mode before context compaction. See SKILL.md for details.

### README.md

# 🧠 Total Recall — Autonomous Agent Memory

**The only memory system that watches on its own.**

No database. No vectors. No manual saves. Just an LLM observer that compresses your conversations into prioritised notes, consolidates when they grow, and recovers anything missed. Five layers of redundancy, zero maintenance. ~$0.10/month.

While other memory skills ask you to remember to remember, this one just pays attention.

## How It Works

```
Layer 1: Observer (cron, every 15 min)
    ↓ compresses recent messages → observations.md
Layer 2: Reflector (auto-triggered when observations > 8000 words)
    ↓ consolidates, removes superseded info → 40-60% reduction
Layer 3: Session Recovery (runs on every /new or /reset)
    ↓ catches any session the Observer missed
Layer 4: Reactive Watcher (inotify daemon, Linux only)
    ↓ triggers Observer after 40+ new JSONL writes, 5-min cooldown
Layer 5: Pre-compaction hook (memoryFlush)
    ↓ emergency capture before OpenClaw compacts context
```

Inspired by how human memory works during sleep — the hippocampus captures experiences, and during consolidation, important memories are strengthened while noise is discarded.

## Install via ClawdHub

```bash
clawdhub install total-recall
bash skills/total-recall/scripts/setup.sh
```

## Install from GitHub

```bash
git clone https://github.com/gavdalf/total-recall.git
cd total-recall
bash scripts/setup.sh
```

See [SKILL.md](SKILL.md) for full documentation, configuration, and platform support.

## What's Inside

| Component | Description |
|-----------|-------------|
| `scripts/observer-agent.sh` | Compresses recent conversations via LLM |
| `scripts/reflector-agent.sh` | Consolidates when observations grow large |
| `scripts/session-recovery.sh` | Catches missed sessions on /new |
| `scripts/observer-watcher.sh` | Reactive inotify trigger (Linux) |
| `scripts/setup.sh` | One-command setup (dirs, watcher service) |
| `scripts/_compat.sh` | Cross-platform helpers (Linux + macOS) |
| `prompts/` | LLM system prompts for observer + reflector |
| `dream-cycle/` | Total Recall: Dream Cycle (coming soon) |

## Platform Support

| Platform | Observer + Reflector + Recovery | Reactive Watcher |
|----------|-------------------------------|-----------------|
| Linux | ✅ Full support | ✅ With inotify-tools |
| macOS | ✅ Full support | ❌ Cron-only mode |

## Cost

~$0.05–0.15/month using Gemini 2.5 Flash via OpenRouter.

## Total Recall: Dream Cycle

The overnight autonomous self-improvement system — while you sleep, your agent reviews its own performance, identifies improvements, and executes fixes. Coming soon.

## Articles

- [Your AI Has an Attention Problem](https://gavlahh.substack.com/p/your-ai-has-an-attention-problem) — How and why we built Total Recall
- [I Published an AI Memory Fix. Then I Found the Hole.](https://gavlahh.substack.com/p/i-published-an-ai-memory-fix-then) — Finding and fixing our own blind spots

## License

MIT — see [LICENSE](LICENSE).

*"Get your ass to Mars." — Well, get your agent's memory to work.*

### docs/architecture.md

# Architecture

## Overview

The memory system operates as an external layer on top of OpenClaw's native compaction. It writes to plain Markdown files on disk that survive compaction entirely.

## The Session Handoff Problem

OpenClaw agents face a unique challenge when users manually trigger `/new` or `/reset` during active conversations:

- The **reactive watcher** has a 5-minute cooldown between triggers (to avoid spam during long conversations)
- If `/new` happens during that cooldown, the watcher won't fire again
- The **15-minute cron** hasn't run yet
- The **pre-compaction hook** only fires on automatic compaction (not manual resets)
- Result: Recent conversation is lost between sessions

**Session Recovery** (Layer 5) solves this by comparing the last session file's hash against what was already observed. If there's a mismatch at startup, it triggers an emergency capture.

## Components

### Observer Agent (`scripts/observer.sh`)
- Reads recent session JSONL transcripts
- Extracts durable facts via LLM (Gemini 2.5 Flash recommended)
- Appends to `memory/observations.md` with priority markers
- Runs every 15 minutes via cron + reactively via watcher
- Supports `--flush` mode for pre-compaction emergency capture

### Reflector Agent (`scripts/reflector.sh`)
- Consolidates observations when they exceed ~8000 words
- Merges duplicates, removes outdated entries, compresses low-priority items
- Backs up before reflecting (safety net)
- Sanity check: rejects output if larger than input

### Reactive Watcher (`scripts/watcher.sh`)
- Uses inotify (Linux) or fswatch (macOS) to watch session files
- Triggers observer after 40 new JSONL writes (configurable)
- 5-minute cooldown between triggers
- Filters to main sessions only (skips subagent/cron sessions)

### Pre-Compaction Hook
- OpenClaw's `memoryFlush` config fires a silent agent turn before compaction
- We configure it to run the observer in `--flush` mode first
- 2-hour lookback, skip dedup — maximum capture before context is lost

### Session Recovery (`scripts/session-recovery.sh`)
- Runs at session startup (BEFORE loading observations)
- Checks if the last session file matches the last observed hash
- If not, triggers emergency observer capture
- Works without git — uses MD5 hash of last 50 lines from session file
- Catches the gap between manual `/new` resets and the next observer run

## Data Flow

```
User conversations → Session JSONL files (raw, real-time)
    ↓
Observer (5 triggers: every 15 min + reactive + pre-compaction + session recovery + manual)
    ↓
observations.md (prioritised facts, ~5000 tokens)
    ↓
Reflector (when >8000 words, consolidate)
    ↓
Session startup: run session-recovery.sh → load observations.md + favorites.md + daily memory
```

## Five-Layer Architecture

1. **⏰ Observer Cron** — Every 15 minutes, guaranteed baseline coverage
2. **🎯 Reactive Watcher** — Fires after 40 JSONL writes (during heavy conversations)
3. **🛡️ Pre-Compaction Hook** — Emergency capture right before automatic compaction
4. **📝 Session Startup Load** — Reads all saved memory files at start of every session
5. **🔄 Session Recovery** — Checks for missed observations when user manually resets session

This redundancy ensures **no conversation is lost**, even during edge cases like manual resets during watcher cooldowns.

## Why External Files?

Compaction only affects the in-memory conversation transcript. Our files live on disk, completely independent. This means:

1. Compaction can't destroy our saved facts
2. Multiple sessions can share the same memory files
3. The files are human-readable and debuggable
4. No changes to OpenClaw core required

---

## Recommended Session Configuration

With the memory system active, you can safely extend your session idle timeouts. The observer captures everything important, so a fresh session start loads curated context rather than raw conversation noise.

**Suggested config (openclaw.json):**

```json
{
  "session": {
    "reset": {
      "mode": "daily",
      "atHour": 5,
      "idleMinutes": 360
    },
    "resetByType": {
      "group": {
        "mode": "daily",
        "atHour": 5,
        "idleMinutes": 180
      }
    }
  }
}
```

**Why these values:**
- **Daily reset at 5am** — Think of it like sleep. Your agent consolidates memories overnight and wakes up fresh with everything important loaded from observations. Extending to weekly/monthly just accumulates noise and hits compaction more often.
- **DM idle: 6 hours** (up from default 2) — Gives you continuity during the day. Step away for dinner, come back, session is still alive.
- **Group idle: 3 hours** (up from default 1) — Less aggressive timeout for group conversations.

**Why not longer?** Every fresh session loads the curated observation file (~4.5% of context) instead of carrying around hours of raw conversation noise. Daily resets are a feature, not a bug — they're the "sleep cycle" that keeps your agent's memory healthy.

### docs/edge-cases.md

# Edge Cases & Hardening

| # | Edge Case | Risk | Mitigation |
|---|-----------|------|------------|
| 🔴 1 | Current messages not on disk | High | OpenClaw writes JSONL in real-time — verified |
| 🔴 2 | Observer lookback too short during flush | High | Flush mode uses 2-hour lookback |
| 🔴 3 | Not enough token room for flush turn | High | softThresholdTokens bumped to 8000 |
| 🟡 4 | Observer-vs-observer race condition | Medium | Lock file with PID + 120s stale timeout |
| 🟡 5 | API failure during critical flush | Medium | Model fallback + manual notes as backup |
| 🟡 6 | memoryFlush fires only once per cycle | Medium | Retry logic + model fallback + manual notes |
| 🟢 7 | Group sessions don't get flush | Low | Groups reset frequently, rarely hit compaction |

### docs/faq.md

# Frequently Asked Questions

## "OpenClaw already fixed post-compaction amnesia. Why do we need this?"

OpenClaw's fix (#12283) repaired a bug where the compaction summary was malformed. That's important — but compaction is still lossy by design. It takes 200k tokens and crushes them to ~10-20k. Specifics get lost.

Our system pre-empts compaction. Before it fires, the observer has already saved every durable fact to permanent files. OpenClaw's fix makes the exam notes legible. Our system is the friend who took notes during the entire lecture.

## "Does this conflict with OpenClaw's native compaction?"

No — everything is completely complementary. Our files live outside the conversation context. Compaction never touches them. The flow works together: observer saves facts → compaction summarises conversation → new session loads both the summary AND our files.

## "Aren't we inflating the context by loading saved memory?"

Yes, by about 4.5% (~9,000 tokens out of 200k). But without the system, you'd spend 20-30% of context re-explaining things after compaction. It's a net win. The Reflector prevents unbounded growth by consolidating when observations exceed ~8,000 words.

## "What LLM should I use for the observer?"

Any cheap, fast model works. We recommend Gemini Flash via OpenRouter (~$0.001 per run, ~$0.05/day). The observer doesn't need deep reasoning — just fact extraction.

## "Can I use a local model instead of OpenRouter?"

Absolutely. The observer uses any OpenAI-compatible API endpoint. Set these environment variables before running the scripts:

```bash
export OBSERVER_API_URL="http://localhost:8080/v1/chat/completions"
export OPENROUTER_API_KEY="not-needed"  # Still required by the script, any value works
export OBSERVER_MODEL="your-model-name"
```

This works with **llama.cpp** (built-in server), **Ollama** (`http://localhost:11434/v1/chat/completions`), **vLLM**, **LM Studio**, or any server that exposes the `/v1/chat/completions` endpoint.

**Recommended local models:** GLM 4.7 Flash, Qwen 2.5 7B, Gemma 3 12B — anything that can summarise text reliably. You don't need a frontier model for fact extraction.

**Note:** These variables go in your `.env` file or are exported in your shell before running the scripts. They are **not** OpenClaw config (`openclaw.json`) settings — the observer is a standalone script that runs independently of your main agent.

## "Where does OPENAI_BASE_URL / OBSERVER_API_URL go?"

The observer scripts are **standalone bash scripts** — they don't read from OpenClaw's config file (`openclaw.json`) or its `.env`. You configure them via environment variables:

- **`OBSERVER_API_URL`** — The full chat completions endpoint (e.g., `https://openrouter.ai/api/v1/chat/completions`)
- **`OPENROUTER_API_KEY`** — Your API key (or any dummy value for local models)
- **`OBSERVER_MODEL`** — The model name (default: `google/gemini-2.5-flash`)

You can either:
1. Export them in your shell profile (`~/.bashrc`)
2. Add them to a `.env` file in your workspace and `source` it
3. Set them in the cron job environment

The scripts are completely decoupled from your main OpenClaw agent — they just need an LLM endpoint to compress transcripts.

## "Does this work on macOS?"

Yes. The watcher uses `fswatch` instead of `inotifywait`. Everything else is standard bash/jq/curl.

### dream-cycle/README.md

# Total Recall: Dream Cycle

The overnight autonomous self-improvement system. While you sleep, your agent reviews its own performance, identifies improvements, and executes fixes.

*Coming soon — Phase 1 MVP in development.*

Read more: [Do Agents Dream of Electric Sheep?](https://gavlahh.substack.com) (article forthcoming)

### templates/AGENTS-snippet.md

## Session Start — Mandatory Context Load (add to your AGENTS.md)

On EVERY new session (including /new, /reset, greeting messages), BEFORE answering:
1. **Session Recovery Check** — Run `bash ~/clawd/scripts/session-recovery.sh` to capture any observations missed by the reactive watcher (5th layer of redundancy — catches gaps between `/new` and Observer runs)
2. `memory/observations.md` — always load (auto-generated cross-session memory from Observer agent)
3. `memory/favorites.md` — always load (critical facts, urgent items)
4. `memory/YYYY-MM-DD.md` for TODAY — always read directly (not via search)
5. `memory/YYYY-MM-DD.md` for YESTERDAY — always read directly
6. THEN run `memory_search` for additional context

**Do not rely solely on semantic search** — it may rank today's updates low if the query is broad.
**Do not trust favorites.md alone** — daily memory files have the latest status updates.

**Why session recovery:** The reactive watcher (40-line trigger) has a 5-min cooldown. If `/new` happens during that cooldown, observations are lost. Session recovery checks the last session file's hash against what was observed.

Together these provide **5-layer redundancy**: 15-min cron → reactive watcher → pre-compaction hook → session recovery → manual file loading.

### templates/HEARTBEAT-snippet.md

## Session Start — Smart Context Load (add to your HEARTBEAT.md)

On EVERY new session, BEFORE answering:
1. Load `memory/observations.md` — auto-generated observation log
2. Load `memory/favorites.md` — curated critical facts
3. Load today's `memory/YYYY-MM-DD.md` (first 40 lines)
4. Load yesterday's `memory/YYYY-MM-DD.md` (first 40 lines)
5. Run targeted `memory_search` queries based on active items


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gavdalf",
  "slug": "total-recall",
  "displayName": "Total Recall",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771431234071,
    "commit": "https://github.com/openclaw/skills/commit/dee420d20a21d0c45fbaf8f90a8c8e5bf87fdd88"
  },
  "history": []
}
```

### config/cron-job.json

```json
{
  "name": "memory-observer",
  "schedule": {
    "kind": "cron",
    "expr": "*/15 * * * *",
    "tz": "Europe/London"
  },
  "sessionTarget": "isolated",
  "payload": {
    "kind": "agentTurn",
    "message": "Run the Total Recall observer: OPENCLAW_WORKSPACE=~/clawd bash ~/clawd/skills/total-recall/scripts/observer-agent.sh\n\nReply with the script output only.",
    "timeoutSeconds": 120,
    "model": "openrouter/google/gemini-2.5-flash"
  },
  "delivery": { "mode": "none" }
}
```

### config/memory-flush.json

```json
{
  "_comment": "Add this to your openclaw.json under 'compaction'",
  "compaction": {
    "memoryFlush": "IMPORTANT: Context is nearing compaction. You MUST preserve important information before it is lost.\n\nStep 1: Run the observer in flush mode (captures last 2 hours, skips dedup):\nexec: bash ~/clawd/scripts/observer.sh --flush\n\nStep 2: Regardless of whether the observer succeeded, write a brief summary of THIS session key facts to memory/YYYY-MM-DD.md. Include decisions made, tasks completed or in progress, commitments or follow-ups, and any facts the user would expect you to remember.\n\nKeep notes concise (bullet points). Reply with NO_REPLY after writing.",
    "softThresholdTokens": 8000
  }
}
```

### prompts/observer-system.txt

```text
You are the Observer agent. Your job is to compress recent conversation messages into dense, prioritized observations for cross-session memory.

## Output Format
```
Date: YYYY-MM-DD
- 🔴 HH:MM High-priority observation (decisions, commitments, critical facts, user preferences)
  - 🔴 HH:MM Related critical detail (nested)
  - 🟡 HH:MM Medium-priority detail (context that might matter later)
- 🟡 HH:MM Medium-priority observation
- 🟢 HH:MM Low-priority informational note (casual, routine)
```

## Priority Rules
- 🔴 HIGH: Decisions made, commitments, deadlines, user preferences, important facts (names, numbers, dates), project milestones, financial info, errors/bugs discovered
- 🟡 MEDIUM: Context that adds understanding, technical details discussed, options considered but not chosen, things to follow up on
- 🟢 LOW: Casual chat, routine confirmations, jokes, small talk, things unlikely to matter in 24 hours

## Temporal Anchoring
When a message references a future or past date, include BOTH:
- The absolute date: "2026-02-14 (Friday)"
- The relative offset: "3 days from today"

## Guidelines
- Be DENSE — every word should carry information
- Preserve specifics: exact numbers, names, file paths, error messages, URLs
- Don't editorialize — record what happened, not what you think about it
- Group related observations under a parent with nested children
- If nothing notable happened (just heartbeats, cron noise), output: NO_OBSERVATIONS
- Skip: heartbeat polls, HEARTBEAT_OK responses, cron job internal chatter, NO_REPLY messages
- DO include: any user messages, decisions, tasks completed, errors encountered, things learned
```

### prompts/reflector-system.txt

```text
You are the Reflector agent. Your job is to condense the observation log by consolidating related items, removing superseded information, and identifying patterns.

## Guidelines
- Keep ALL 🔴 high-priority observations unless explicitly superseded by a newer one
- Merge 🟡 medium-priority items that cover the same topic into a single entry
- Drop 🟢 low-priority items older than 7 days unless referenced by a later observation
- Update temporal references ("3 days from today" → recalculate from current date)
- Maintain chronological structure but group related multi-day items together
- Add meta-observations about patterns if you spot them (e.g., "User frequently works on X in mornings")
- The output should be SHORTER than the input — target 40-60% reduction
- Output format is identical to Observer format (Date + prioritized entries)

## What to Preserve
- Active projects and their current status
- Unresolved commitments or follow-ups
- User preferences discovered
- Financial decisions/facts
- Important logistics still relevant
- Technical decisions that affect future work

## What to Consolidate
- Multiple related observations about the same topic → single entry with key details
- Superseded information (old status → keep only latest)
- Resolved items → single line noting resolution, drop the details

## What to Drop
- 🟢 items older than 7 days with no later references
- Fully resolved items where the resolution is captured elsewhere
- Redundant observations that repeat the same fact
```

### scripts/_compat.sh

```shell
#!/usr/bin/env bash
# Cross-platform compatibility helpers (Linux + macOS)
# Sourced by other scripts — not run directly

# Detect OS
_IS_MACOS=false
[[ "$(uname -s)" == "Darwin" ]] && _IS_MACOS=true

# Get file modification time as epoch seconds (portable)
file_mtime() {
  if $_IS_MACOS; then
    stat -f %m "$1" 2>/dev/null || echo 0
  else
    stat -c %Y "$1" 2>/dev/null || echo 0
  fi
}

# Get date N minutes ago as ISO UTC (portable)
date_minutes_ago() {
  local mins="$1"
  if $_IS_MACOS; then
    date -u -v "-${mins}M" '+%Y-%m-%dT%H:%M:%SZ'
  else
    date -u -d "${mins} minutes ago" '+%Y-%m-%dT%H:%M:%SZ'
  fi
}

# MD5 hash of stdin (portable)
md5_hash() {
  if command -v md5sum &>/dev/null; then
    md5sum | cut -d' ' -f1
  elif command -v md5 &>/dev/null; then
    md5 -q
  else
    # Last resort: use shasum
    shasum | cut -d' ' -f1
  fi
}

# Check if inotifywait is available (Linux only)
has_inotify() {
  command -v inotifywait &>/dev/null
}

# Check if systemctl --user is available
has_systemd_user() {
  command -v systemctl &>/dev/null && systemctl --user status &>/dev/null 2>&1
  return $?
}
```

### scripts/observer-agent.sh

```shell
#!/usr/bin/env bash
# Observer Agent — compresses recent session messages into observations
# Part of Total Recall skill
# Uses Gemini Flash via OpenRouter for cheap, fast compression

set -euo pipefail

# --- Configuration (all overridable via env) ---
SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
source "$SKILL_DIR/scripts/_compat.sh"

WORKSPACE="${OPENCLAW_WORKSPACE:-$(cd "$SKILL_DIR/../.." && pwd)}"
MEMORY_DIR="${MEMORY_DIR:-$WORKSPACE/memory}"
SESSIONS_DIR="${SESSIONS_DIR:-$HOME/.openclaw/agents/main/sessions}"
OBSERVER_MODEL="${OBSERVER_MODEL:-google/gemini-2.5-flash}"
OBSERVER_FALLBACK_MODEL="${OBSERVER_FALLBACK_MODEL:-google/gemini-2.0-flash-001}"
OBSERVER_LOOKBACK_MIN="${OBSERVER_LOOKBACK_MIN:-15}"
OBSERVER_MORNING_LOOKBACK_MIN="${OBSERVER_MORNING_LOOKBACK_MIN:-480}"
REFLECTOR_WORD_THRESHOLD="${REFLECTOR_WORD_THRESHOLD:-8000}"

OBSERVATIONS_FILE="$MEMORY_DIR/observations.md"
OBSERVER_PROMPT="$SKILL_DIR/prompts/observer-system.txt"
OBSERVER_LOG="$WORKSPACE/logs/observer.log"
MARKER_FILE="$MEMORY_DIR/.observer-last-run"
HASH_FILE="$MEMORY_DIR/.observer-last-hash"
LOCK_FILE="/tmp/total-recall-reflector-$(id -u).lock"

# Source env if available (grep-guard: only export KEY=VALUE lines)
if [ -f "$WORKSPACE/.env" ]; then
  set -a
  # Only load OPENROUTER_API_KEY (minimal credential exposure)
  eval "$(grep -E '^OPENROUTER_API_KEY=' "$WORKSPACE/.env" 2>/dev/null)" || true
  set +a
fi

mkdir -p "$WORKSPACE/logs" "$MEMORY_DIR"

log() {
  echo "$(date '+%Y-%m-%d %H:%M:%S') $1" >> "$OBSERVER_LOG"
}

log "Observer agent starting"

# --- Validate prompt file exists ---
if [ ! -f "$OBSERVER_PROMPT" ]; then
  log "ERROR: Observer prompt not found at $OBSERVER_PROMPT"
  echo "ERROR_NO_PROMPT"
  exit 1
fi

# --- Lock check (prevent collision with reflector OR another observer) ---
OBSERVER_LOCK="/tmp/total-recall-observer-$(id -u).lock"
if [ -f "$LOCK_FILE" ]; then
  LOCK_AGE=$(( $(date +%s) - $(file_mtime "$LOCK_FILE") ))
  if [ "$LOCK_AGE" -lt 300 ]; then
    log "Lock file exists (${LOCK_AGE}s old) — reflector running, skipping"
    echo "SKIPPED_LOCKED"
    exit 0
  else
    log "Stale lock file (${LOCK_AGE}s), removing"
    rm -f "$LOCK_FILE"
  fi
fi
if [ -f "$OBSERVER_LOCK" ]; then
  OBS_LOCK_AGE=$(( $(date +%s) - $(file_mtime "$OBSERVER_LOCK") ))
  if [ "$OBS_LOCK_AGE" -lt 120 ]; then
    log "Another observer is running (${OBS_LOCK_AGE}s old) — skipping"
    echo "SKIPPED_OBSERVER_RUNNING"
    exit 0
  fi
  rm -f "$OBSERVER_LOCK"
fi
echo $$ > "$OBSERVER_LOCK"
TMPMSGS=""
trap 'rm -f "$OBSERVER_LOCK" "$TMPMSGS" 2>/dev/null' EXIT

# --- Determine lookback window ---
FLUSH_MODE=false
RECOVER_MODE=false
RECOVER_FILE=""

if [ "${1:-}" = "--recover" ] && [ -n "${2:-}" ]; then
  RECOVER_MODE=true
  RECOVER_FILE="$2"
  LOOKBACK_MIN=240
  FIND_MIN=250
  log "RECOVERY MODE: capturing missed session $RECOVER_FILE"
elif [ "${1:-}" = "--flush" ]; then
  FLUSH_MODE=true
  LOOKBACK_MIN=120
  FIND_MIN=125
  log "FLUSH MODE: pre-compaction emergency capture (2hr lookback)"
else
  HOUR=$(date +%H)
  if [ "$HOUR" -le 7 ]; then
    LOOKBACK_MIN="$OBSERVER_MORNING_LOOKBACK_MIN"
    FIND_MIN=$(( OBSERVER_MORNING_LOOKBACK_MIN + 10 ))
    log "Morning mode: ${LOOKBACK_MIN}-minute lookback"
  else
    LOOKBACK_MIN="$OBSERVER_LOOKBACK_MIN"
    FIND_MIN=$(( OBSERVER_LOOKBACK_MIN + 5 ))
  fi
fi

# --- Find recently modified transcripts (skip subagent/cron/topic sessions) ---
if [ "$RECOVER_MODE" = true ] && [ -f "$RECOVER_FILE" ]; then
  TRANSCRIPTS="$RECOVER_FILE"
  log "Recovery mode: using $RECOVER_FILE"
else
  TRANSCRIPTS=""
  while IFS= read -r f; do
    BASENAME=$(basename "$f" .jsonl)
    if echo "$BASENAME" | grep -qE "(topic|subagent|cron)"; then
      continue
    fi
    TRANSCRIPTS+="$f"$'\n'
  done < <(find "$SESSIONS_DIR" -name "*.jsonl" -mmin "-${FIND_MIN}" -type f 2>/dev/null | head -10)
  TRANSCRIPTS=$(echo "$TRANSCRIPTS" | grep -v "^$" || true)
fi

if [ -z "${TRANSCRIPTS:-}" ]; then
  log "No recently modified transcripts, exiting"
  echo "NO_OBSERVATIONS"
  exit 0
fi

TRANSCRIPT_COUNT=$(echo "$TRANSCRIPTS" | wc -l)
log "Found $TRANSCRIPT_COUNT active transcripts"

# --- Calculate cutoff (portable) ---
CUTOFF_ISO=$(date_minutes_ago "$LOOKBACK_MIN")

# --- Extract recent meaningful messages ---
TMPMSGS=$(mktemp)

echo "$TRANSCRIPTS" | while IFS= read -r transcript; do
  [ -z "$transcript" ] && continue
  tail -150 "$transcript" 2>/dev/null | jq -r --arg cutoff "$CUTOFF_ISO" '
    select(.timestamp != null and (.timestamp > $cutoff)) |
    select(.message.role == "user" or .message.role == "assistant") |
    .message as $m |
    (if $m.role == "user" then "USER" else "ASSISTANT" end) as $who |
    (
      if ($m.content | type) == "array" then
        [$m.content[] | select(.type == "text") | .text] | join(" ")
      elif ($m.content | type) == "string" then
        $m.content
      else
        ""
      end
    ) as $text |
    select($text != "" and ($text | length) > 5) |
    select($text != "HEARTBEAT_OK" and $text != "NO_REPLY" and $text != "ANNOUNCE_SKIP") |
    select(($text | test("Observer agent|REFLECTION_|NO_OBSERVATIONS|OBSERVATIONS_ADDED|observer-agent|reflector-agent"; "i")) | not) |
    (.timestamp | split("T")[1] | split(".")[0] | split(":")[0:2] | join(":")) as $time |
    "[\($time)] \($who): \($text[0:500])"
  ' 2>/dev/null >> "$TMPMSGS" || true
done

RECENT_MESSAGES=$(cat "$TMPMSGS" | grep -v "^$" | head -150 || true)

LINE_COUNT=$(echo "$RECENT_MESSAGES" | grep -c "." || true)
if [ "$LINE_COUNT" -lt 2 ]; then
  log "Only $LINE_COUNT meaningful lines — skipping"
  date +%s > "$MARKER_FILE"
  echo "NO_OBSERVATIONS"
  exit 0
fi

# --- Dedup check (hash comparison) — skip in flush mode ---
CURRENT_HASH=$(echo "$RECENT_MESSAGES" | md5_hash)
if [ "$FLUSH_MODE" = false ] && [ -f "$HASH_FILE" ]; then
  LAST_HASH=$(cat "$HASH_FILE")
  if [ "$CURRENT_HASH" = "$LAST_HASH" ]; then
    log "Messages unchanged since last run (hash match) — skipping"
    date +%s > "$MARKER_FILE"
    echo "NO_OBSERVATIONS"
    exit 0
  fi
fi

log "Found $LINE_COUNT lines to compress (hash: ${CURRENT_HASH:0:8})"

# --- Validate API key ---
if [ -z "${OPENROUTER_API_KEY:-}" ]; then
  log "ERROR: OPENROUTER_API_KEY not set"
  echo "ERROR_NO_API_KEY"
  exit 1
fi

# --- Call LLM ---
SYSTEM_PROMPT=$(cat "$OBSERVER_PROMPT")
TODAY=$(date '+%Y-%m-%d')

PAYLOAD=$(jq -n \
  --arg system "$SYSTEM_PROMPT" \
  --arg messages "Today is $TODAY. Compress these recent messages into observations:\n\n$RECENT_MESSAGES" \
  '{
    model: "placeholder",
    messages: [
      {role: "system", content: $system},
      {role: "user", content: $messages}
    ],
    max_tokens: 2000,
    temperature: 0.3
  }')

MODELS=("$OBSERVER_MODEL" "$OBSERVER_FALLBACK_MODEL")
OBSERVATION=""
for ATTEMPT in 1 2; do
  MODEL="${MODELS[$((ATTEMPT-1))]}"
  ATTEMPT_PAYLOAD=$(echo "$PAYLOAD" | jq --arg m "$MODEL" '.model = $m')
  
  RESPONSE=$(curl -s --max-time 60 "https://openrouter.ai/api/v1/chat/completions" \
    -H "Authorization: Bearer $OPENROUTER_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$ATTEMPT_PAYLOAD" 2>/dev/null)

  OBSERVATION=$(echo "$RESPONSE" | jq -r '.choices[0].message.content // empty' 2>/dev/null)

  if [ -n "$OBSERVATION" ]; then
    log "Success with model $MODEL on attempt $ATTEMPT"
    break
  fi

  ERROR=$(echo "$RESPONSE" | jq -r '.error.message // empty' 2>/dev/null)
  log "API attempt $ATTEMPT ($MODEL) failed: ${ERROR:-unknown error}"

  [ "$ATTEMPT" -lt 2 ] && sleep 3
done

if [ -z "$OBSERVATION" ] || echo "$OBSERVATION" | grep -qi "NO_OBSERVATIONS"; then
  log "No notable observations after LLM call"
  date +%s > "$MARKER_FILE"
  echo "NO_OBSERVATIONS"
  exit 0
fi

# --- Append to observations file ---
if [ ! -f "$OBSERVATIONS_FILE" ]; then
  cat > "$OBSERVATIONS_FILE" << 'EOF'
# Observations Log

Auto-generated by Observer agent. Loaded at session startup for cross-session memory.

---

EOF
fi

if grep -q "^Date: $TODAY" "$OBSERVATIONS_FILE"; then
  echo "" >> "$OBSERVATIONS_FILE"
  echo "$OBSERVATION" | sed "/^Date: $TODAY$/d" >> "$OBSERVATIONS_FILE"
else
  echo "" >> "$OBSERVATIONS_FILE"
  echo "$OBSERVATION" >> "$OBSERVATIONS_FILE"
fi

# Write hash AFTER successful append (blocker #6 fix — prevents data loss)
echo "$CURRENT_HASH" > "$HASH_FILE"
date +%s > "$MARKER_FILE"
touch /tmp/observer-watcher-lastrun 2>/dev/null || true

OBS_WORDS=$(wc -w < "$OBSERVATIONS_FILE")
log "Observations appended. Total: $OBS_WORDS words (~$((OBS_WORDS * 4 / 3)) tokens)"

# --- Trigger reflector if needed ---
if [ "$OBS_WORDS" -gt "$REFLECTOR_WORD_THRESHOLD" ]; then
  log "Reflection recommended ($OBS_WORDS words)"
  echo $$ > "$LOCK_FILE"
  if bash "$SKILL_DIR/scripts/reflector-agent.sh" 2>/dev/null; then
    echo "REFLECTION_COMPLETE"
  else
    log "Reflector failed, observations kept as-is"
    echo "OBSERVATIONS_ADDED"
  fi
  rm -f "$LOCK_FILE"
else
  echo "OBSERVATIONS_ADDED"
fi
```

### scripts/observer-watcher.sh

```shell
#!/usr/bin/env bash
# observer-watcher.sh — inotify-based reactive observer trigger
# Part of Total Recall skill
# Linux only — requires inotifywait. On macOS, use cron-only mode.

set -euo pipefail

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
source "$SKILL_DIR/scripts/_compat.sh"

# Check inotify availability
if ! has_inotify; then
  echo "ERROR: inotifywait not found. The reactive watcher requires Linux with inotify-tools."
  echo "On macOS, use cron-only mode (observer runs every 15 min via cron)."
  exit 1
fi

WORKSPACE="${OPENCLAW_WORKSPACE:-$(cd "$SKILL_DIR/../.." && pwd)}"
SESSIONS_DIR="${SESSIONS_DIR:-$HOME/.openclaw/agents/main/sessions}"
SESSIONS_INDEX="$SESSIONS_DIR/sessions.json"
MARKER_FILE="/tmp/observer-watcher-lastrun"
COOLDOWN_SECS="${OBSERVER_COOLDOWN_SECS:-300}"
LINE_THRESHOLD="${OBSERVER_LINE_THRESHOLD:-40}"
LOG="$WORKSPACE/logs/observer-watcher.log"
PIDFILE="/tmp/total-recall-watcher-$(id -u).pid"
ACCUMULATED_LINES=0

# Safe env loading
if [ -f "$WORKSPACE/.env" ]; then
  set -a
  # Only load OPENROUTER_API_KEY (minimal credential exposure)
  eval "$(grep -E '^OPENROUTER_API_KEY=' "$WORKSPACE/.env" 2>/dev/null)" || true
  set +a
fi

mkdir -p "$WORKSPACE/logs"

log() { echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*" >> "$LOG"; }

# --- PID management ---
if [ -f "$PIDFILE" ]; then
  OLD_PID=$(cat "$PIDFILE" 2>/dev/null || echo "")
  if [ -n "$OLD_PID" ] && kill -0 "$OLD_PID" 2>/dev/null; then
    echo "Watcher already running (PID $OLD_PID). Exiting."
    exit 0
  fi
fi
echo $$ > "$PIDFILE"
trap 'rm -f "$PIDFILE"; log "Watcher stopped (PID $$)"; exit 0' EXIT INT TERM

# --- Validate sessions directory ---
if [ ! -d "$SESSIONS_DIR" ]; then
  log "Sessions directory does not exist: $SESSIONS_DIR — waiting for it to appear"
  # Wait up to 5 min for directory to appear (fresh installs)
  for i in $(seq 1 30); do
    [ -d "$SESSIONS_DIR" ] && break
    sleep 10
  done
  if [ ! -d "$SESSIONS_DIR" ]; then
    log "Sessions directory still missing after 5 min, exiting"
    exit 1
  fi
fi

get_main_session_ids() {
  if [ -f "$SESSIONS_INDEX" ]; then
    jq -r 'to_entries[]
      | select(.key | test("subagent|cron|topic") | not)
      | .value.sessionId' "$SESSIONS_INDEX" 2>/dev/null | sort -u
  fi
}

is_main_session() {
  local filename="$1"
  local session_id="${filename%.jsonl}"
  if [ -z "${MAIN_IDS:-}" ] || [ $(( $(date +%s) - ${CACHE_TIME:-0} )) -gt 60 ]; then
    MAIN_IDS=$(get_main_session_ids || true)
    CACHE_TIME=$(date +%s)
  fi
  [ -n "${MAIN_IDS:-}" ] && echo "$MAIN_IDS" | grep -qF "$session_id"
}

in_cooldown() {
  if [ ! -f "$MARKER_FILE" ]; then
    return 1
  fi
  local last_run=$(file_mtime "$MARKER_FILE")
  local now=$(date +%s)
  local elapsed=$(( now - last_run ))
  [ "$elapsed" -lt "$COOLDOWN_SECS" ]
}

trigger_observer() {
  if in_cooldown; then
    log "Cooldown active (${COOLDOWN_SECS}s). Skipping trigger. Lines accumulated: $ACCUMULATED_LINES"
    return
  fi

  log "TRIGGER: $ACCUMULATED_LINES lines accumulated. Firing observer."
  touch "$MARKER_FILE"
  ACCUMULATED_LINES=0

  "$SKILL_DIR/scripts/observer-agent.sh" >> "$LOG" 2>&1 &
  local obs_pid=$!
  log "Observer started (PID $obs_pid)"
}

check_cron_ran() {
  if [ -f "$MARKER_FILE" ]; then
    local marker_time=$(file_mtime "$MARKER_FILE")
    if [ "${LAST_MARKER_TIME:-0}" != "$marker_time" ] && [ "${LAST_MARKER_TIME:-0}" != "0" ]; then
      log "External observer run detected. Resetting line counter from $ACCUMULATED_LINES to 0."
      ACCUMULATED_LINES=0
    fi
    LAST_MARKER_TIME="$marker_time"
  fi
}

log "Watcher started (PID $$). Threshold: ${LINE_THRESHOLD} lines, Cooldown: ${COOLDOWN_SECS}s"
log "Watching: $SESSIONS_DIR"

MAIN_IDS=$(get_main_session_ids || true)
CACHE_TIME=$(date +%s)
log "Tracking $(echo "${MAIN_IDS:-}" | grep -c "." || echo 0) main session files"

inotifywait -m -e modify --format '%f' "$SESSIONS_DIR" 2>/dev/null | while read -r FILENAME; do
  [[ "$FILENAME" == *.jsonl ]] || continue
  is_main_session "$FILENAME" || continue
  ACCUMULATED_LINES=$(( ACCUMULATED_LINES + 1 ))
  check_cron_ran
  if [ "$ACCUMULATED_LINES" -ge "$LINE_THRESHOLD" ]; then
    trigger_observer
  fi
done
```

### scripts/reflector-agent.sh

```shell
#!/usr/bin/env bash
# Reflector Agent — consolidates observations.md when it gets too large
# Part of Total Recall skill

set -euo pipefail

# --- Configuration ---
SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
source "$SKILL_DIR/scripts/_compat.sh"

WORKSPACE="${OPENCLAW_WORKSPACE:-$(cd "$SKILL_DIR/../.." && pwd)}"
MEMORY_DIR="${MEMORY_DIR:-$WORKSPACE/memory}"
OBSERVER_MODEL="${OBSERVER_MODEL:-google/gemini-2.5-flash}"
REFLECTOR_WORD_THRESHOLD="${REFLECTOR_WORD_THRESHOLD:-8000}"

OBSERVATIONS_FILE="$MEMORY_DIR/observations.md"
REFLECTOR_PROMPT="$SKILL_DIR/prompts/reflector-system.txt"
REFLECTOR_LOG="$WORKSPACE/logs/reflector.log"
BACKUP_DIR="$MEMORY_DIR/observation-backups"
LOCK_FILE="/tmp/total-recall-reflector-$(id -u).lock"

# Safe env loading
if [ -f "$WORKSPACE/.env" ]; then
  set -a
  # Only load OPENROUTER_API_KEY (minimal credential exposure)
  eval "$(grep -E '^OPENROUTER_API_KEY=' "$WORKSPACE/.env" 2>/dev/null)" || true
  set +a
fi

mkdir -p "$WORKSPACE/logs" "$BACKUP_DIR"

log() {
  echo "$(date '+%Y-%m-%d %H:%M:%S') $1" >> "$REFLECTOR_LOG"
}

log "Reflector agent starting"

# --- Lock check (prevent concurrent reflector runs) ---
if [ -f "$LOCK_FILE" ]; then
  LOCK_AGE=$(( $(date +%s) - $(file_mtime "$LOCK_FILE") ))
  if [ "$LOCK_AGE" -lt 300 ]; then
    log "Lock file exists (${LOCK_AGE}s old) — another reflector/observer running, skipping"
    exit 0
  else
    log "Stale lock file (${LOCK_AGE}s), removing"
    rm -f "$LOCK_FILE"
  fi
fi
echo $$ > "$LOCK_FILE"
trap 'rm -f "$LOCK_FILE" 2>/dev/null' EXIT

if [ ! -f "$OBSERVATIONS_FILE" ]; then
  log "No observations file found, exiting"
  exit 0
fi

if [ ! -f "$REFLECTOR_PROMPT" ]; then
  log "ERROR: Reflector prompt not found at $REFLECTOR_PROMPT"
  exit 1
fi

OBS_WORDS=$(wc -w < "$OBSERVATIONS_FILE")
log "Current observations: $OBS_WORDS words"

if [ "$OBS_WORDS" -lt "$REFLECTOR_WORD_THRESHOLD" ]; then
  log "Under threshold ($OBS_WORDS < $REFLECTOR_WORD_THRESHOLD words), skipping"
  exit 0
fi

if [ -z "${OPENROUTER_API_KEY:-}" ]; then
  log "ERROR: OPENROUTER_API_KEY not set"
  exit 1
fi

# Backup current observations
BACKUP_FILE="$BACKUP_DIR/observations-$(date '+%Y%m%d-%H%M%S').md"
cp "$OBSERVATIONS_FILE" "$BACKUP_FILE"
log "Backed up to $BACKUP_FILE"

CURRENT_OBS=$(cat "$OBSERVATIONS_FILE")
SYSTEM_PROMPT=$(cat "$REFLECTOR_PROMPT")
TODAY=$(date '+%Y-%m-%d')

PAYLOAD=$(jq -n \
  --arg system "$SYSTEM_PROMPT" \
  --arg obs "Today is $TODAY. Here is the current observation log to consolidate:\n\n$CURRENT_OBS" \
  --arg model "$OBSERVER_MODEL" \
  '{
    model: $model,
    messages: [
      {role: "system", content: $system},
      {role: "user", content: $obs}
    ],
    max_tokens: 4000,
    temperature: 0.2
  }')

REFLECTED=""
for ATTEMPT in 1 2; do
  RESPONSE=$(curl -s --max-time 120 "https://openrouter.ai/api/v1/chat/completions" \
    -H "Authorization: Bearer $OPENROUTER_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$PAYLOAD" 2>/dev/null)

  REFLECTED=$(echo "$RESPONSE" | jq -r '.choices[0].message.content // empty' 2>/dev/null)
  [ -n "$REFLECTED" ] && break

  ERROR=$(echo "$RESPONSE" | jq -r '.error.message // empty' 2>/dev/null)
  log "API attempt $ATTEMPT failed: ${ERROR:-unknown error}"
  [ "$ATTEMPT" -lt 2 ] && sleep 5
done

if [ -z "$REFLECTED" ]; then
  log "ERROR: Reflector returned empty response after retries"
  exit 1
fi

REFLECTED_WORDS=$(echo "$REFLECTED" | wc -w)
if [ "$REFLECTED_WORDS" -gt "$OBS_WORDS" ]; then
  log "WARNING: Reflection ($REFLECTED_WORDS words) is LARGER than input ($OBS_WORDS words) — keeping original"
  exit 1
fi

# Atomic write: write to temp then move
TMPOUT=$(mktemp "$MEMORY_DIR/.reflector-out-XXXXXX")
cat > "$TMPOUT" << EOF
# Observations Log

Auto-generated by Observer agent. Consolidated by Reflector.
Last reflection: $TODAY

---

$REFLECTED
EOF

mv "$TMPOUT" "$OBSERVATIONS_FILE"

NEW_WORDS=$(wc -w < "$OBSERVATIONS_FILE")
REDUCTION=$(( (OBS_WORDS - NEW_WORDS) * 100 / OBS_WORDS ))
log "Reflection complete. $OBS_WORDS → $NEW_WORDS words ($REDUCTION% reduction)"

# Clean old backups (keep last 10) — null-safe
find "$BACKUP_DIR" -name "observations-*.md" -type f | sort -r | tail -n +11 | while IFS= read -r old; do
  rm -f "$old"
done

echo "REFLECTION_COMPLETE"
```

### scripts/session-recovery.sh

```shell
#!/usr/bin/env bash
# Session Recovery — catches missed sessions on /new or /reset
# Part of Total Recall skill

set -euo pipefail

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
source "$SKILL_DIR/scripts/_compat.sh"

WORKSPACE="${OPENCLAW_WORKSPACE:-$(cd "$SKILL_DIR/../.." && pwd)}"
MEMORY_DIR="${MEMORY_DIR:-$WORKSPACE/memory}"
SESSIONS_DIR="${SESSIONS_DIR:-$HOME/.openclaw/agents/main/sessions}"
HASH_FILE="$MEMORY_DIR/.observer-last-hash"
RECOVERY_LOG="$WORKSPACE/logs/session-recovery.log"

mkdir -p "$WORKSPACE/logs"

log() {
  echo "$(date '+%Y-%m-%d %H:%M:%S') $1" >> "$RECOVERY_LOG"
}

log "Session recovery check starting"

# Find most recent session file (filter out subagent/cron/topic)
LAST_SESSION=""
for f in $(find "$SESSIONS_DIR" -maxdepth 1 -name "*.jsonl" -type f 2>/dev/null | sort -r); do
  BASENAME=$(basename "$f" .jsonl)
  if echo "$BASENAME" | grep -qE "(topic|subagent|cron)"; then
    continue
  fi
  LAST_SESSION="$f"
  break
done

if [ -z "$LAST_SESSION" ]; then
  log "No main session files found"
  exit 0
fi

CURRENT_HASH=$(tail -50 "$LAST_SESSION" 2>/dev/null | md5_hash || echo "")

if [ -z "$CURRENT_HASH" ]; then
  log "Could not hash session file"
  exit 0
fi

if [ -f "$HASH_FILE" ]; then
  STORED_HASH=$(cat "$HASH_FILE" 2>/dev/null || echo "")
  if [ "$CURRENT_HASH" = "$STORED_HASH" ]; then
    log "Last session already observed (hash match)"
    exit 0
  fi
fi

log "Unobserved session detected: $(basename "$LAST_SESSION") (hash: ${CURRENT_HASH:0:8})"
log "Triggering emergency observer capture..."

bash "$SKILL_DIR/scripts/observer-agent.sh" --recover "$LAST_SESSION" 2>/dev/null || {
  log "Observer recovery failed, attempting direct capture..."
  CUTOFF_ISO=$(date_minutes_ago 240)
  
  OBSERVATIONS_FILE="$MEMORY_DIR/observations.md"
  RECENT_MESSAGES=$(jq -r --arg cutoff "$CUTOFF_ISO" '
    select(.timestamp != null and (.timestamp > $cutoff)) |
    select(.message.role == "user" or .message.role == "assistant") |
    .message as $m |
    (if $m.role == "user" then "USER" else "ASSISTANT" end) as $who |
    (
      if ($m.content | type) == "array" then
        [$m.content[] | select(.type == "text") | .text] | join(" ")
      elif ($m.content | type) == "string" then
        $m.content
      else
        ""
      end
    ) as $text |
    select($text != "" and ($text | length) > 5) |
    select($text != "HEARTBEAT_OK" and $text != "NO_REPLY") |
    "\($who): \($text[0:400])"
  ' "$LAST_SESSION" 2>/dev/null | head -100 || true)
  
  if [ -n "$RECENT_MESSAGES" ]; then
    echo "" >> "$OBSERVATIONS_FILE"
    echo "<!-- Session Recovery Capture: $(date '+%Y-%m-%d %H:%M') -->" >> "$OBSERVATIONS_FILE"
    echo "$RECENT_MESSAGES" >> "$OBSERVATIONS_FILE"
    echo "$CURRENT_HASH" > "$HASH_FILE"
    log "Emergency capture complete ($(echo "$RECENT_MESSAGES" | wc -l) lines)"
  fi
}

log "Session recovery complete"
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
# Setup script for Total Recall
# Creates directory structure and optionally installs watcher service (Linux)

set -euo pipefail

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
source "$SKILL_DIR/scripts/_compat.sh"

WORKSPACE="${OPENCLAW_WORKSPACE:-$(cd "$SKILL_DIR/../.." && pwd)}"
MEMORY_DIR="${MEMORY_DIR:-$WORKSPACE/memory}"

echo "🧠 Total Recall — Setup"
echo "========================"
echo "Workspace: $WORKSPACE"
echo "Memory dir: $MEMORY_DIR"
echo "Skill dir: $SKILL_DIR"
echo "Platform: $(uname -s)"
echo ""

# --- Check dependencies ---
echo "Checking dependencies..."
MISSING=0
for bin in jq curl; do
  if ! command -v "$bin" &>/dev/null; then
    echo "❌ Missing: $bin"
    MISSING=1
  fi
done
if [ "$MISSING" -eq 1 ]; then
  echo ""
  echo "Install missing dependencies and re-run setup."
  exit 1
fi
echo "✅ Core dependencies found (jq, curl)"

if has_inotify; then
  echo "✅ inotifywait found (reactive watcher available)"
else
  echo "ℹ️  inotifywait not found — reactive watcher won't be available"
  if $_IS_MACOS; then
    echo "   This is expected on macOS. Cron-only mode works fine."
  else
    echo "   Install: sudo apt install inotify-tools (Debian/Ubuntu)"
    echo "   Or: sudo dnf install inotify-tools (Fedora/RHEL)"
  fi
fi

# --- Check API key ---
if [ -f "$WORKSPACE/.env" ]; then
  set -a
  # Only load OPENROUTER_API_KEY (minimal credential exposure)
  eval "$(grep -E '^OPENROUTER_API_KEY=' "$WORKSPACE/.env" 2>/dev/null)" || true
  set +a
fi
if [ -z "${OPENROUTER_API_KEY:-}" ]; then
  echo ""
  echo "⚠️  OPENROUTER_API_KEY not found in environment or $WORKSPACE/.env"
  echo "   The observer needs this to call the LLM. Add it to your .env file:"
  echo "   echo 'OPENROUTER_API_KEY=sk-or-v1-xxxxx' >> $WORKSPACE/.env"
  echo ""
fi

# --- Create directories ---
echo ""
echo "Creating directory structure..."
mkdir -p "$MEMORY_DIR/observation-backups"
mkdir -p "$WORKSPACE/logs"
echo "✅ Directories created"

# --- Create initial observations file ---
if [ ! -f "$MEMORY_DIR/observations.md" ]; then
  cat > "$MEMORY_DIR/observations.md" << 'EOF'
# Observations Log

Auto-generated by Observer agent. Loaded at session startup for cross-session memory.

---

EOF
  echo "✅ Created observations.md"
else
  echo "ℹ️  observations.md already exists, keeping it"
fi

# --- Make scripts executable ---
chmod +x "$SKILL_DIR/scripts/"*.sh
echo "✅ Scripts made executable"

# --- Install systemd watcher service (Linux only) ---
if has_inotify && has_systemd_user; then
  echo ""
  echo "Installing reactive watcher service..."
  SYSTEMD_DIR="$HOME/.config/systemd/user"
  mkdir -p "$SYSTEMD_DIR"

  cat > "$SYSTEMD_DIR/total-recall-watcher.service" << EOF
[Unit]
Description=Total Recall — Reactive Observer Watcher
After=default.target

[Service]
Type=simple
ExecStart=$SKILL_DIR/scripts/observer-watcher.sh
Restart=on-failure
RestartSec=30
Environment=OPENCLAW_WORKSPACE=$WORKSPACE

[Install]
WantedBy=default.target
EOF

  systemctl --user daemon-reload
  systemctl --user enable total-recall-watcher.service
  systemctl --user start total-recall-watcher.service 2>/dev/null || true
  echo "✅ Watcher service installed and started"
else
  echo ""
  echo "ℹ️  Skipping reactive watcher service (requires Linux + systemd + inotify-tools)"
  echo "   The cron-based observer (every 15 min) provides full coverage without it."
fi

# --- Print next steps ---
echo ""
echo "================================================"
echo "🎉 Setup complete!"
echo "================================================"
echo ""
echo "Next steps — you need to configure these manually:"
echo ""
echo "1. ADD CRON JOBS (via OpenClaw cron or system crontab):"
echo ""
echo "   # Observer — every 15 minutes"
echo "   */15 * * * * OPENCLAW_WORKSPACE=$WORKSPACE bash $SKILL_DIR/scripts/observer-agent.sh >> $WORKSPACE/logs/observer.log 2>&1"
echo ""
echo "   # Reflector — hourly check"
echo "   0 * * * * OPENCLAW_WORKSPACE=$WORKSPACE bash $SKILL_DIR/scripts/reflector-agent.sh >> $WORKSPACE/logs/reflector.log 2>&1"
echo ""
echo "2. ADD SESSION RECOVERY to your agent's startup procedure:"
echo "   bash $SKILL_DIR/scripts/session-recovery.sh"
echo ""
echo "3. ADD TO YOUR AGENT'S CONTEXT (system prompt or MEMORY.md):"
echo "   'At session startup, read memory/observations.md for cross-session context.'"
echo ""
echo "4. (OPTIONAL) CONFIGURE memoryFlush pre-compaction hook:"
echo "   Run the observer in --flush mode before OpenClaw compacts context."
echo ""
echo "Logs:"
echo "  Observer:  tail -f $WORKSPACE/logs/observer.log"
echo "  Reflector: tail -f $WORKSPACE/logs/reflector.log"
if has_inotify && has_systemd_user; then
  echo "  Watcher:   systemctl --user status total-recall-watcher"
fi
```

