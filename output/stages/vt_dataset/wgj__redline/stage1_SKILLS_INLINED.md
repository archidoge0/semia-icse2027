---
name: redline
description: Live rate-limit awareness for Claude.ai (Max/Pro) and OpenAI (Plus/Pro/Codex). Never hit the red line again — your agent checks remaining budget every heartbeat and automatically throttles from full-send to conservation mode. Two CLI scripts + a 4-tier pacing strategy (GREEN/YELLOW/ORANGE/RED) that keeps you running at maximum token efficiency 24/7.
metadata:
  openclaw:
    requires:
      bins: [python3]
---

# Usage Pacing

Check live rate-limit usage for **Claude.ai** and **OpenAI/Codex** plans, then apply pacing tiers to avoid hitting limits.

## Scripts

### `claude-usage`

Reads the Claude Code OAuth token from macOS Keychain and calls the Anthropic usage API.

```bash
# Human-readable output with color bars
scripts/claude-usage

# JSON output (for programmatic use)
scripts/claude-usage --json
```

**Requirements:**
- macOS with `security` CLI (Keychain access)
- Claude Code OAuth token in Keychain (run `claude login` to set up)
- Token needs `user:profile` scope (standard Claude Code login provides this)

**Token location:** macOS Keychain, service `Claude Code-credentials`, account = your macOS username.

### `openai-usage`

Reads the OpenAI OAuth token from OpenClaw's auth-profiles and calls the ChatGPT usage API.

```bash
# Human-readable output with color bars
scripts/openai-usage

# JSON output
scripts/openai-usage --json
```

**Requirements:**
- OpenClaw with an authenticated `openai-codex` profile (run `openclaw auth openai-codex`)
- Auth profiles at `~/.openclaw/agents/main/agent/auth-profiles.json`

## Pacing Tiers

Wire both scripts into your heartbeat to automatically pace work based on remaining budget:

| Tier | Remaining | Behavior |
|------|-----------|----------|
| 🟢 GREEN | >50% | Normal operations |
| 🟡 YELLOW | 25-50% | Skip sub-agents, defer non-urgent research |
| 🟠 ORANGE | 10-25% | Essential replies only, no proactive checks |
| 🔴 RED | <10% | Critical only, warn user |

### Heartbeat integration

Add to your `HEARTBEAT.md`:

```markdown
## Usage pacing (every heartbeat)
- Run `scripts/claude-usage --json` and `scripts/openai-usage --json` to check rate limits.
- Store readings in memory/heartbeat-state.json under "usage.claude" and "usage.openai".
- Apply pacing tiers:
  - GREEN (>50% left): normal ops
  - YELLOW (25-50%): skip sub-agents, defer non-urgent research
  - ORANGE (10-25%): essential replies only, no proactive checks
  - RED (<10%): critical only, warn user
- If entering YELLOW or worse, mention it briefly when next messaging.
```

### JSON output format

**Claude (`--json`):**
```json
{
  "five_hour": {"utilization": 39.0, "resets_at": "2026-02-18T04:00:00Z"},
  "seven_day": {"utilization": 12.0, "resets_at": "2026-02-24T03:00:00Z"},
  "extra_usage": {"is_enabled": true, "used_credits": 5044, "monthly_limit": 5000}
}
```

**OpenAI (`--json`):**
```json
{
  "plan_type": "plus",
  "rate_limit": {
    "primary_window": {"used_percent": 0, "limit_window_seconds": 10800, "reset_at": 1771556400},
    "secondary_window": {"used_percent": 34, "limit_window_seconds": 86400, "reset_at": 1771556400}
  },
  "credits": {"balance": "882.99"}
}
```

## [Additional Markdown]

### README.md

# 🔴 RedLine

**Never hit the red line again.** Live usage checkers for Claude.ai (Max/Pro) and OpenAI (Plus/Pro/Codex) that give your agent real-time awareness of remaining budget — so it can go full-send when limits are fresh and automatically conserve when they're running low.

Built for [OpenClaw](https://github.com/openclaw/openclaw) agents but the scripts work standalone too.

## Why this exists

AI agents on subscription plans (Anthropic Max, OpenAI Plus/Pro) have rolling rate windows — but no built-in way to check how much is left. Your agent burns through limits at 2 PM, then sits useless until the window resets. Or worse, it rations everything all day "just in case."

This skill gives your agent **live rate-limit awareness**:
- **`claude-usage`** — 5-hour window, weekly window, extra credits, model-specific buckets (Opus/Sonnet) via the Anthropic OAuth API
- **`openai-usage`** — Primary/secondary rate windows, credits balance via the ChatGPT API
- **4-tier pacing** — Automatic throttle from GREEN (full operations) → YELLOW (skip sub-agents) → ORANGE (essential only) → RED (critical only, warn user)

The result: **maximum token efficiency at all hours.** Your agent runs at full capacity when budget allows and gracefully degrades when it doesn't — no surprises, no dead periods.

## Quick start

```bash
# Claude usage (requires `claude login` for OAuth token)
./scripts/claude-usage

# OpenAI usage (requires OpenClaw auth or manual token setup)
./scripts/openai-usage

# JSON output for programmatic use
./scripts/claude-usage --json
./scripts/openai-usage --json
```

## Sample output

```
  Claude Usage (default_claude_max_5x)
  ────────────────────────────────────────
    5-Hour  ████████░░░░░░░░░░░░ 61% left  resets 09:00 PM Feb 17
    Weekly  ██░░░░░░░░░░░░░░░░░░ 88% left  resets 08:00 PM Feb 23
   Credits  ████████████████████ 0% left  $5044/5000 used

  OpenAI Usage  plan: plus
    5h  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ 100% left  resets 10:50 PM MST
   Day  ██████████░░░░░░░░░░░░░░░░░░░░ 66% left  resets 9:15 AM MST
  Credits: $882.99
```

## Pacing tiers

| Tier | Remaining | Agent behavior |
|------|-----------|----------------|
| 🟢 GREEN | >50% | Normal operations |
| 🟡 YELLOW | 25–50% | Skip sub-agents, defer non-urgent work |
| 🟠 ORANGE | 10–25% | Essential replies only |
| 🔴 RED | <10% | Critical only, warn user |

## Requirements

- Python 3.8+
- **Claude checker:** macOS Keychain with Claude Code OAuth token (`claude login`)
- **OpenAI checker:** OpenClaw auth-profiles with `openai-codex` profile, OR manual token

## As an OpenClaw skill

```bash
clawhub install redline
```

Then add the pacing logic to your `HEARTBEAT.md` — see [SKILL.md](SKILL.md) for details.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wgj",
  "slug": "redline",
  "displayName": "RedLine",
  "latest": {
    "version": "0.2.0",
    "publishedAt": 1771476312745,
    "commit": "https://github.com/openclaw/skills/commit/f1975216ae92410665e905a06b62b045534f0e1d"
  },
  "history": []
}
```

