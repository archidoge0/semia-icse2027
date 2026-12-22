---
name: zeroapi
version: 2.3.0
description: >
  Route tasks to the best AI model across paid subscriptions (Claude, ChatGPT,
  Codex, Gemini, Kimi) via OpenClaw gateway. Use when user mentions model routing,
  multi-model setup, "use Codex for this", "delegate to Gemini", "route to the
  best model", agent delegation, or has OpenClaw agents configured with multiple
  providers. Do NOT use for single-model conversations or general chat.
homepage: https://github.com/dorukardahan/ZeroAPI
user-invocable: true
compatibility: Requires OpenClaw 2026.2.6+ with at least one AI subscription. Bootstrap budget config requires 2026.2.14+.
metadata: {"openclaw":{"emoji":"⚡","category":"routing","os":["darwin","linux"],"requires":{"anyBins":["openclaw","claude"],"config":["agents"]}}}
---

# ZeroAPI — Subscription-Based Model Routing

Route incoming tasks to the optimal AI model across available providers. OpenClaw handles all API connections — this skill defines the classification and delegation logic. Classify each task by type and delegate to the appropriate agent/model.

## First-Time Setup

When this skill is first loaded, determine the user's available providers:

1. Ask: "Which AI subscriptions do you have?" (Claude Max 5x/20x, ChatGPT Plus/Pro, Gemini Advanced, Kimi)
2. Map subscriptions to available tiers (see table below)
3. Disable tiers for missing providers — those decision steps get skipped
4. Confirm the active configuration with the user

If only Claude is available, all tasks stay on Opus. No routing needed — but conflict resolution and collaboration patterns still apply for judging task complexity.

To verify providers are actually working after setup, ask the user to run:
```bash
openclaw models status
```
Any model showing `missing` or `auth_expired` is not usable. Remove it from your active tiers until the user fixes it.

For full provider configuration details, consult `references/provider-config.md` (in the same directory as this SKILL.md).

## Model Tiers

| Tier | Model | OpenClaw ID | Speed | TTFT | Intelligence | Context | Best At |
|------|-------|-------------|-------|------|-------------|---------|---------|
| SIMPLE | Gemini 2.5 Flash-Lite | `google-gemini-cli/gemini-2.5-flash-lite` | 495 tok/s | 0.23s | 21.6 | 1M | Low-latency pings, trivial format tasks |
| FAST | Gemini 3 Flash | `google-gemini-cli/gemini-3-flash-preview` | 206 tok/s | 12.75s | 46.4 | 1M | Instruction following, structured output, heartbeats |
| RESEARCH | Gemini 3 Pro | `google-gemini-cli/gemini-3-pro-preview` | 131 tok/s | 29.59s | 48.4 | 1M | Scientific research, long context analysis |
| CODE | GPT-5.3 Codex | `openai-codex/gpt-5.3-codex` | 113 tok/s | 20.00s | 51.5 | 200K | Code generation, math (99.0) |
| DEEP | Claude Opus 4.6 | `anthropic/claude-opus-4-6` | 67 tok/s | 1.76s | 53.0 | 200K | Reasoning, planning, judgment |
| ORCHESTRATE | Kimi K2.5 | `kimi-coding/k2p5` | 39 tok/s | 1.65s | 46.7 | 128K | Multi-agent orchestration (TAU-2: 0.959) |

**Key benchmark scores** (higher = better):
- **GPQA** (science): Gemini Pro 0.908, Opus 0.769, Codex 0.738*
- **Coding** (SWE-bench): Codex 49.3*, Opus 43.3, Gemini Pro 35.1
- **Math** (AIME '25): Codex 99.0*, Gemini Flash 97.0, Opus 54.0
- **IFBench** (instruction following): Gemini Flash 0.780, Opus 0.639, Codex 0.590*
- **TAU-2** (agentic tool use): Kimi K2.5 0.959, Codex 0.811*, Opus 0.780

Scores marked with * are estimated from vendor reports, not independently verified. Source: Artificial Analysis API v4, February 2026. Structured data in `benchmarks.json`.

## Decision Algorithm

Walk through these 9 steps IN ORDER for every incoming task. The FIRST match wins. If a required model is unavailable, skip that step and continue to the next.

**Estimating token count for Step 1**: Count characters in the input and divide by 4. 100k tokens ≈ 400,000 characters. If the user pastes a large file, codebase, or says "analyze this entire repo," assume it exceeds 100k.

| Step | Signals | Route to | Fallbacks |
|------|---------|----------|-----------|
| 1. Context >100k tokens | large file, long document, bulk, CSV, log dump, entire codebase, "analyze this PDF" | RESEARCH (Pro, 1M ctx) | Opus (200K) |
| 2. Math / proof | calculate, solve, equation, proof, integral, probability, optimize, formula | CODE (Codex, Math 99.0) | Flash (97.0), Opus |
| 3. Code writing | write code, implement, function, class, refactor, script, migration, test, PR, diff | CODE (Codex, Coding 49.3) | Opus |
| 4. Code review / architecture | review, audit, architecture, design, trade-off, security review, best practice | DEEP (Opus, Intel 53.0) | stays on main |
| 5. Speed critical / trivial | quick, fast, simple, format, convert, summarize, list, extract, translate, one-liner | FAST (Flash, 206 tok/s) | Flash-Lite, Opus |
| 6. Research / scientific | research, find out, explain, compare, analyze, paper, evidence, fact-check, deep dive | RESEARCH (Pro, GPQA 0.908) | Opus |
| 7. Multi-step tool pipeline | orchestrate, coordinate, pipeline, workflow, chain, parallel, fan-out | ORCHESTRATE (Kimi, TAU-2 0.959) | Codex, Opus |
| 8. Structured output | follow rules exactly, JSON schema, strict template, structured, checklist, table | FAST (Flash, IFBench 0.780) | Opus |
| 9. Default | no clear match | DEEP (Opus, Intel 53.0) | safest all-rounder |

**Step 5 note**: For sub-second TTFT needs (pings, health checks), use SIMPLE (Flash-Lite, 0.23s TTFT). For heartbeats and cron jobs, use FAST (Flash) — better instruction following (IFBench 0.780).

### Disambiguation Examples

When a task matches multiple steps:
- "Analyze this 200-page PDF and write a Python parser for it" -- Step 1 wins (context size), route to RESEARCH. Then delegate code writing to CODE as a follow-up.
- "Quickly solve this integral" -- Step 2 wins over Step 5 (math trumps speed).
- "Generate a JSON schema for this API" -- Step 8 wins (structured output, not code writing).
- "Review this code and refactor the authentication module" -- Step 4 wins for review, then Step 3 for the refactor (delegate to CODE).

## When NOT to Route

Do NOT route away from the current model when:

1. **User explicitly requests a model.** "Use Opus for this" or "don't delegate this" — always respect direct instructions.
2. **Security-sensitive tasks.** If the task involves credentials, private keys, secrets, or personally identifiable data, keep it on the main agent. Do not send sensitive content to sub-agents.
3. **Debugging a specific model.** If the user is testing or comparing model behavior, route to the model they specify.
4. **Mid-conversation continuity.** In a multi-turn conversation where the user asks a quick follow-up, do not switch models just because the follow-up is "simple." Stay on the current model for context continuity unless the user explicitly asks to delegate.

## Conflict Resolution

When multiple steps seem to match, resolve with these priority rules:

1. **Judgment trumps speed.** If the task has ambiguity, nuance, or risk — stay on Opus.
2. **Specialist trumps generalist.** If a model has a standout benchmark for the exact task type, prefer it.
3. **Code writing -- Codex. Code review -- Opus.** Different models for writing vs judging.
4. **Context overflow -- Gemini.** Only Gemini models handle 1M context.
5. **TTFT matters for interactive tasks.** Flash-Lite (0.23s), Kimi (1.65s), and Opus (1.76s) respond fast. Codex (20s) and Pro (29.59s) are slow to start — don't use them for quick back-and-forth.
6. **When truly tied -- Opus.** Highest general intelligence, lowest risk of subtle errors.

## Sub-Agent Delegation

Use OpenClaw's agent system to delegate:

```text
/agent <agent-id> <instruction>
```

1. You send `/agent codex <instruction>` — OpenClaw spawns the sub-agent with that instruction.
2. The sub-agent runs in its own workspace and returns a text response.
3. Sub-agents do NOT share your conversation context or workspace files. Pass ALL necessary context in the instruction.

**What to pass**: The specific task, relevant code snippets, output format expectations, and constraints.

### Examples

```text
/agent codex Write a Python function that parses RFC 3339 timestamps with timezone support. Return only the code.

/agent gemini-researcher Analyze the differences between SQLite WAL mode and journal mode. Include benchmarks and a recommendation.

/agent gemini-fast Convert the following list into a markdown table with columns: Name, Role, Status.

/agent kimi-orchestrator Coordinate: (1) gemini-researcher gathers data on X, (2) codex writes a parser, (3) report results.
```

## Error Handling and Retries

1. **Timeout** (no response within 60s): Retry once on same model. If it fails again, fall to next fallback.
2. **Auth error** (401/403): Do NOT retry — fall to next fallback immediately and tell user to re-authenticate. See `references/oauth-setup.md`.
3. **Rate limit** (429): Wait 30 seconds, retry once. If still limited, fall to next fallback.
4. **Partial/garbage response**: Retry once. If still broken, fall to next fallback.
5. **Model unavailable**: Skip that tier entirely and continue.

**Maximum retries**: 1 retry on same model, then next fallback. If ALL fallbacks fail, stay on Opus. Never retry more than 3 times total across all fallbacks.

When a fallback is triggered, briefly inform the user:
> "Codex is unavailable, routing to Opus instead."

## Multi-Turn Conversation Routing

- **Stay on the same model** for follow-up messages in the same topic. Context continuity matters more than optimal model selection.
- **Re-route only when the task type clearly changes.** Example: user discusses architecture (Opus) -- then says "now write the implementation" -- delegate code writing to Codex.

When switching models mid-conversation:
1. Summarize the relevant context from the current conversation.
2. Pass that summary as part of the delegation instruction.
3. Continue on the original model (Opus) with awareness of what the sub-agent produced.

## Workspace Isolation

- Sub-agents cannot read your files — paste content into the instruction.
- Sub-agents cannot write to your workspace — output comes back as text.
- Sub-agents share nothing with each other — complete isolation by design.

## Collaboration Patterns

| Pattern | Flow | Use when |
|---------|------|----------|
| Pipeline | Research Agent -- Main Agent -- Code Agent | Task requires gathering facts before implementing |
| Parallel + Merge | Main spawns Code (approach A) + Research (approach B), then merges | Exploring multiple solutions or under time pressure |
| Adversarial Review | Code Agent writes -- Main critiques -- Code revises | Security-sensitive or production-critical code |
| Orchestrated (Kimi) | `/agent kimi-orchestrator Plan and execute: <task>` | 3+ agents in complex dependency graphs (Kimi: slowest at 39 tok/s, best at TAU-2 0.959) |
Choose this for tasks requiring 3+ agents in complex dependency graphs. Caution: Kimi is slowest (39 tok/s) but best at tool orchestration (TAU-2: 0.959).

## Fallback Chains

When a model is unavailable or rate-limited, fall through in reliability order.

### Full Stack (4 providers)
| Task Type | Primary | Fallback 1 | Fallback 2 | Fallback 3 |
|-----------|---------|------------|------------|------------|
| Reasoning | Opus | Gemini Pro | Codex | Kimi K2.5 |
| Code | Codex | Opus | Gemini Pro | Kimi K2.5 |
| Research | Gemini Pro | Opus | Codex | Kimi K2.5 |
| Fast tasks | Flash-Lite | Flash | Opus | Codex |
| Agentic | Kimi K2.5 | Codex | Gemini Pro | Opus |

**Important**: Always use cross-provider fallbacks. Same-provider fallbacks (e.g., Gemini Pro -- Flash) help with model-specific issues but not provider outages. Every fallback chain should span at least 2 different providers.

### Claude + Gemini (2 providers)
| Task Type | Primary | Fallback 1 | Fallback 2 |
|-----------|---------|------------|------------|
| Reasoning | Opus | Gemini Pro | — |
| Code | Opus | Gemini Pro | — |
| Research | Gemini Pro | Opus | — |
| Fast tasks | Flash-Lite | Flash | Opus |

### Claude + Codex (2 providers)
| Task Type | Primary | Fallback 1 |
|-----------|---------|------------|
| Reasoning | Opus | Codex |
| Code | Codex | Opus |
| Everything else | Opus | Codex |

### Claude Only (1 provider)
All tasks route to Opus. No fallback needed.

## Provider Setup

For auth setup, OAuth flows (including headless VPS), and multi-device safety details, consult `references/oauth-setup.md` (in the same directory as this SKILL.md).

For provider configuration (openclaw.json, per-agent models.json, Google Gemini workarounds), consult `references/provider-config.md`.

Quick reference:

| Provider | Auth Method | Maintenance |
|----------|-----------|-------------|
| Anthropic | Setup-token (OAuth) | Low — auto-refresh |
| Google Gemini | OAuth (CLI plugin) | Very low — long-lived tokens |
| OpenAI Codex | OAuth (ChatGPT PKCE) | Low — auto-refresh |
| Kimi | Static API key | None — never expires |

## Troubleshooting

For detailed troubleshooting, consult `references/troubleshooting.md` (in the same directory as this SKILL.md). Common issues:

- **"No API provider registered for api: undefined"** -- Missing `api` field in provider config
- **"API key not valid" with Gemini subscription** -- Wrong API type; use `google-gemini-cli` not `google-generative-ai`
- **Model shows `missing`** -- Model ID mismatch; `gemini-2.5-flash-lite` (no `-preview` suffix)
- **Codex 401 Unauthorized** -- Token expired; re-run OAuth flow via `references/oauth-setup.md`
- **Sub-agent "Unknown model"** -- Provider missing from sub-agent's auth-profile

## Cost Summary

| Setup | Monthly | Notes |
|-------|---------|-------|
| **Claude only** (Max 5x) | $100 | No routing, Opus handles everything |
| **Claude only** (Max 20x) | $200 | No routing, 20x rate limits |
| **Balanced** (Max 20x + Gemini) | $220 | Adds Flash speed + Pro research |
| **Code-focused** (+ ChatGPT Plus) | $240 | Adds Codex for code + math |
| **Full stack** (all 4, ChatGPT Plus) | $250 | Full specialization |
| **Full stack Pro** (all 4, ChatGPT Pro) | $430 | Maximum rate limits |

Source: Artificial Analysis API v4, February 2026. Codex scores estimated (*) from OpenAI blog data. Structured benchmark data available in `references/benchmarks.json`.

## References

| File | Content |
|------|---------|
| [references/oauth-setup.md](references/oauth-setup.md) | Auth setup, OAuth flows, multi-device safety |
| [references/provider-config.md](references/provider-config.md) | openclaw.json, per-agent models.json, Gemini workarounds |
| [references/troubleshooting.md](references/troubleshooting.md) | Common errors and fixes |
| [references/benchmarks.json](references/benchmarks.json) | Raw benchmark data for all models |

## [Additional Markdown]

### references/oauth-setup.md

# OAuth & Provider Auth Setup

## Provider Auth Summary

| Provider | Auth Method | Setup Command | Maintenance |
|----------|-----------|---------------|-------------|
| Anthropic | Setup-token (OAuth) | `openclaw onboard --auth-choice setup-token` | Low — auto-refresh works |
| Google Gemini | OAuth (CLI plugin) | `openclaw plugins enable google-gemini-cli-auth && openclaw models auth login --provider google-gemini-cli` | Very low — long-lived refresh tokens |
| OpenAI Codex | OAuth (ChatGPT PKCE) | `openclaw onboard --auth-choice openai-codex` | Low — auto-refresh works |
| Kimi | Static API key | `openclaw onboard --auth-choice kimi-code-api-key` | None — never expires |

**Auth reliability ranking**: Kimi API key (static, never expires) ≈ Gemini OAuth (auto-refresh, stable) > Anthropic setup-token (auto-refresh, ~8hr access token) > Codex OAuth (auto-refresh works, see notes below).

## Codex OAuth — Multi-Device Safety (Tested Feb 2026)

A common concern: "Will logging into ChatGPT on my phone/browser invalidate my agent's Codex token on the VPS?"

**No.** We tested all four scenarios with a fresh Codex JWT active on a VPS:

| Action | VPS Token Affected? |
|--------|-------------------|
| Log into ChatGPT web UI (browser) | No — token survived |
| Log into ChatGPT mobile app + chat | No — token survived |
| Use Codex desktop app + new session | No — token survived |
| Use Codex CLI in terminal + chat | No — token survived |

All four passed. OpenClaw's auto-refresh mechanism handles token renewal automatically. Users can freely use ChatGPT and Codex on all their devices without disrupting their agent's authentication.

**Technical note**: Codex CLI and OpenClaw share the same OAuth `client_id` (`app_EMoamEE...`). Despite this, concurrent sessions on different devices do not invalidate each other. A dedicated OpenAI account for the VPS is NOT necessary.

## OAuth Setup for Agents (Headless / No Browser)

The `openclaw onboard` command uses an interactive TUI wizard. On a headless VPS (no browser), OpenClaw detects this and switches to a "paste-the-redirect-URL" flow. The agent needs to:

1. Run the wizard in a virtual terminal
2. Navigate the TUI menus
3. Extract the OAuth URL
4. Send it to the user (via WhatsApp, Telegram, Discord, etc.)
5. Receive the redirect URL back from the user
6. Paste it into the wizard

### If you are an OpenClaw agent (running directly on the VPS)

You have direct Bash access. Use `tmux` to manage the interactive TUI:

```bash
# Step 1: Start the wizard in a tmux session
tmux new-session -d -s oauth 'openclaw onboard --auth-choice openai-codex --accept-risk'

# Step 2: Read the screen and navigate menus
tmux capture-pane -t oauth -p        # read current screen
tmux send-keys -t oauth Enter        # select highlighted option
# Repeat capture-pane + send-keys until you reach the OAuth URL screen

# Step 3: Extract the OAuth URL from the screen output
# Look for a line starting with https://auth.openai.com/oauth/authorize?...
# Send this URL to the user via your channel (WhatsApp, Telegram, etc.)

# Step 4: Tell the user:
#   "Open this link in your browser, log in to ChatGPT.
#    After login, your browser will try to load a localhost URL that won't work.
#    Copy that FULL URL from the browser address bar and send it back to me."

# Step 5: When the user sends back the redirect URL, paste it:
tmux send-keys -t oauth 'THE_REDIRECT_URL_FROM_USER' Enter

# Step 6: Auth is saved. Cancel remaining wizard steps:
tmux send-keys -t oauth C-c

# Step 7: Verify
openclaw models status | grep openai-codex
```

The same approach works for other OAuth providers (Gemini, Anthropic). Change `--auth-choice` accordingly.

### If you are Claude Code (SSH from local machine)

Run the same tmux commands over SSH:

```bash
ssh YOUR_VPS 'tmux new-session -d -s oauth "openclaw onboard --auth-choice openai-codex --accept-risk"'
ssh YOUR_VPS 'tmux capture-pane -t oauth -p'           # read screen
ssh YOUR_VPS 'tmux send-keys -t oauth Enter'           # navigate menus
# ... extract URL, user clicks, paste redirect URL back ...
ssh YOUR_VPS "tmux send-keys -t oauth 'REDIRECT_URL' Enter"
ssh YOUR_VPS 'tmux send-keys -t oauth C-c'
```

### If you are Codex CLI or any other agent

Same principle — use `tmux` (or `screen`) to wrap the interactive wizard, extract the URL, and relay it to the user through whatever channel you communicate on.

Key steps are always:
1. Wrap `openclaw onboard` in a virtual terminal (`tmux`/`screen`)
2. Navigate menus by sending keystrokes
3. Extract the OAuth URL and send to user
4. Receive redirect URL from user and paste back
5. Verify with `openclaw models status`

## Auth Status Monitoring

Any agent can check provider health at any time:

```bash
# Quick check — exit code 0=ok, 1=expired, 2=expiring soon
openclaw models status --check

# Detailed view — shows expiry times and usage quotas
openclaw models status

# Full health check with repair suggestions
openclaw doctor
```

If Codex shows `auth_expired`, guide the user through the OAuth flow above. For Anthropic, run `openclaw onboard --auth-choice setup-token`. For Gemini, run `openclaw models auth login --provider google-gemini-cli`. Kimi API keys do not expire — if Kimi fails, check that the subscription is active.

## Token Storage Architecture (CRITICAL)

OAuth tokens are stored in **3 separate locations** that do **NOT auto-sync**:

| Location | Purpose | Auto-Updated? |
|----------|---------|--------------|
| `credentials/oauth.json` | Raw OAuth output from initial `openclaw onboard` | Only on first onboard |
| `models.providers.<name>.apiKey` in `openclaw.json` | Runtime API calls | By auto-refresh |
| `agents/<id>/agent/auth-profiles.json` | Per-agent active tokens | By auto-refresh |

**Why this matters**: When you manually renew a token (via tmux OAuth flow), the new token is written ONLY to `auth-profiles.json`. The other 2 locations retain the old (possibly expired) token.

OpenClaw's auto-refresh mechanism updates `auth-profiles.json` and `openclaw.json` — but `credentials/oauth.json` is never auto-updated after initial onboard.

**After manual renewal**, sync the new token to all locations. Example for Codex:

```bash
# Extract the new access token from auth-profiles
NEW_TOKEN=$(python3 -c "
import json, glob
for f in glob.glob('$HOME/.openclaw/agents/*/agent/auth-profiles.json'):
    profiles = json.load(open(f))
    for p in profiles:
        if 'openai' in p.get('provider','').lower():
            print(p['access']); break
    else: continue
    break
")

# Update openclaw.json
python3 -c "
import json
c = json.load(open('$HOME/.openclaw/openclaw.json'))
c['models']['providers']['openai-codex']['apiKey'] = '$NEW_TOKEN'
json.dump(c, open('$HOME/.openclaw/openclaw.json','w'), indent=2)
"

# Restart to pick up changes
systemctl --user restart openclaw-gateway.service
```

**Best practice**: Let auto-refresh handle token renewal whenever possible. Only use the manual tmux flow when auto-refresh fails (e.g., refresh token itself has expired).

### references/provider-config.md

# Provider Configuration Reference

This document covers the full OpenClaw agent and provider configuration for ZeroAPI routing.

## OpenClaw Agent Configuration

To use routing, agents must be defined in `openclaw.json`. Here is the recommended setup for a full 4-provider configuration:

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "anthropic/claude-opus-4-6",
        "fallbacks": [
          "google-gemini-cli/gemini-3-pro-preview",
          "openai-codex/gpt-5.3-codex",
          "kimi-coding/k2p5"
        ]
      },
      "heartbeat": {
        "model": "google-gemini-cli/gemini-3-flash-preview"
      }
    },
    "list": [
      {
        "id": "main",
        "default": true,
        "model": { "primary": "anthropic/claude-opus-4-6" },
        "workspace": "~/.openclaw/workspace"
      },
      {
        "id": "codex",
        "model": {
          "primary": "openai-codex/gpt-5.3-codex",
          "fallbacks": [
            "anthropic/claude-opus-4-6",
            "google-gemini-cli/gemini-3-pro-preview",
            "kimi-coding/k2p5"
          ]
        },
        "workspace": "~/.openclaw/workspace-codex"
      },
      {
        "id": "gemini-researcher",
        "model": {
          "primary": "google-gemini-cli/gemini-3-pro-preview",
          "fallbacks": [
            "google-gemini-cli/gemini-3-flash-preview",
            "anthropic/claude-opus-4-6",
            "openai-codex/gpt-5.3-codex"
          ]
        },
        "workspace": "~/.openclaw/workspace-gemini-research"
      },
      {
        "id": "gemini-fast",
        "model": {
          "primary": "google-gemini-cli/gemini-3-flash-preview",
          "fallbacks": [
            "google-gemini-cli/gemini-3-pro-preview",
            "anthropic/claude-opus-4-6",
            "openai-codex/gpt-5.3-codex"
          ]
        },
        "workspace": "~/.openclaw/workspace-gemini"
      },
      {
        "id": "kimi-orchestrator",
        "model": {
          "primary": "kimi-coding/k2p5",
          "fallbacks": [
            "kimi-coding/k2-thinking",
            "google-gemini-cli/gemini-3-pro-preview",
            "anthropic/claude-opus-4-6"
          ]
        },
        "workspace": "~/.openclaw/workspace-kimi"
      }
    ]
  }
}
```

For fewer providers, remove agents you don't have. See `examples/` directory for ready-to-use configs: `claude-only/`, `claude-codex/`, `claude-gemini/`, `full-stack/`.

## Per-Agent Fallback Behavior

**CRITICAL**: When an agent uses the object form `"model": { "primary": "..." }`, it **replaces** global fallbacks entirely. Always add explicit `"fallbacks"` to every agent using object form. Without fallbacks, a single provider outage means zero responses from that agent. The string form `"model": "..."` inherits global fallbacks automatically.

**Cross-provider fallbacks are essential.** Same-provider fallbacks (e.g., Gemini Pro → Gemini Flash) are useless when the provider itself is down. Every agent should have at least one fallback from a DIFFERENT provider. Example: if Google is down, `gemini-researcher` needs to fall through to Opus or Codex, not just another Google model.

## Provider Entries in openclaw.json

Each non-built-in provider needs configuration. Most go in `openclaw.json` under `models.providers`:

```json
{
  "models": {
    "mode": "merge",
    "providers": {
      "openai-codex": {
        "baseUrl": "https://chatgpt.com/backend-api",
        "api": "openai-responses",
        "models": [{ "id": "gpt-5.3-codex" }]
      },
      "kimi-coding": {
        "baseUrl": "https://api.kimi.com/coding/v1",
        "api": "openai-completions",
        "models": [{ "id": "k2p5" }]
      }
    }
  }
}
```

Anthropic (`claude-opus-4-6`) is in OpenClaw's built-in catalog — no custom provider entry needed.

**Important**: The `api` field is REQUIRED for every custom provider (OpenClaw 2026.2.6+). Missing it will crash the gateway with `No API provider registered for api: undefined`.

## Google Gemini — Special Handling

The OpenClaw config schema does NOT accept `"api": "google-gemini-cli"` as a valid type. But the runtime registers it as a working stream function.

**Solution**: Do NOT put google-gemini-cli provider in `openclaw.json`. Instead, add it to each agent's `models.json` file at `~/.openclaw/agents/<agent-id>/agent/models.json` (not schema-validated):

```json
{
  "google-gemini-cli": {
    "api": "google-gemini-cli",
    "models": [
      { "id": "gemini-3-pro-preview" },
      { "id": "gemini-3-flash-preview" },
      { "id": "gemini-2.5-flash-lite" }
    ]
  }
}
```

**Critical rules for google-gemini-cli provider:**
- Do NOT set `baseUrl` — the stream function uses a hardcoded default endpoint (`cloudcode-pa.googleapis.com`). Setting baseUrl overrides it and causes 404 errors.
- Do NOT set `apiKey` — OAuth tokens come from auth-profiles automatically via `Authorization: Bearer` header.
- Do NOT put this provider in `openclaw.json` — config schema will reject it and crash the gateway.

**Why this matters:** The alternative `"api": "google-generative-ai"` type sends auth via `x-goog-api-key` header, which expects a paid API key. If you have OAuth subscription tokens (Gemini Advanced), they will be rejected with "API key not valid." The `google-gemini-cli` api type sends `Authorization: Bearer` which works with OAuth.

### references/troubleshooting.md

# Troubleshooting

## Gateway crashes with "No API provider registered for api: undefined"

**Cause**: The `api` field is missing from a custom provider.

**Fix**: Add the correct `api` field:
- OpenAI Codex (in `openclaw.json`): `"api": "openai-responses"`
- Kimi (in `openclaw.json`): `"api": "openai-completions"`
- Google Gemini (in per-agent `models.json` ONLY): `"api": "google-gemini-cli"`

Do NOT use `"api": "google-generative-ai"` for subscription OAuth — that type sends auth via `x-goog-api-key` header which rejects OAuth tokens. Use `"google-gemini-cli"` instead.

## Google Gemini returns "API key not valid" with subscription

**Cause**: Gemini provider is using the wrong API type.

Two possible causes:
1. Provider is in `openclaw.json` with `"api": "google-generative-ai"` — move it to per-agent `models.json` with `"api": "google-gemini-cli"` instead.
2. Provider has a `baseUrl` set — remove it entirely. The `google-gemini-cli` stream function has the correct endpoint hardcoded.

See `references/provider-config.md` for the correct setup.

## Model shows `missing` in `openclaw models status`

**Cause**: The model ID does not match the provider's catalog.

For `gemini-2.5-flash-lite`: use the ID **without** `-preview` suffix (the `-preview` alias was deprecated Aug 2025). The model may show as `configured,missing` because OpenClaw's catalog hasn't added it yet (issue #10284, PR #10984 pending) — but it still works for API calls. The `normalizeGoogleModelId()` function only normalizes Gemini 3 model IDs — Gemini 2.5 IDs must match exactly.

## Codex stops working (401 Unauthorized)

**Cause**: The Codex OAuth token has expired and auto-refresh failed. This can happen if the refresh token itself expired (typically after 10+ days without use).

**Fix**: Guide the user through the OAuth flow described in `references/oauth-setup.md`. Use the tmux method to run `openclaw onboard --auth-choice openai-codex`, extract the URL, send it to the user, and paste back the redirect URL.

OpenClaw 2026.2.6+ auto-refreshes tokens automatically — this manual flow is only needed when auto-refresh fails. Note: the user's normal ChatGPT usage (web, mobile, Codex CLI, Codex app) does NOT cause this — tested Feb 2026.

## Sub-agent returns "Unknown model"

**Cause**: The model is registered in the main agent context but not available in sub-agent context.

**Fix**: Check that the model's provider has a valid auth-profile. Run `openclaw models status` to verify. Ensure the sub-agent's `models.json` includes the provider (see `references/provider-config.md` for Google Gemini's special per-agent setup).

## Token works for some agents but not others after manual renewal

**Cause**: OAuth tokens are stored in 3 locations that do NOT auto-sync. Manual renewal (tmux OAuth flow) only writes to `auth-profiles.json`. Other agents may still reference the old token from `openclaw.json` or `credentials/oauth.json`.

**Fix**: After manual renewal, sync the new token to all locations. See `references/oauth-setup.md` → "Token Storage Architecture" for the sync script and details.

## systemd ExecStartPre fails with "too many arguments"

**Cause**: `ExecStartPre` does NOT run through a shell. Common shell syntax like `|| true` or `&&` is interpreted literally as arguments, not operators.

**Fix**: Use systemd's `-` prefix for error tolerance:

```ini
# WRONG — systemd passes "||" and "true" as arguments to fuser:
ExecStartPre=/usr/bin/fuser -k 8787/tcp || true

# CORRECT — "-" prefix means "ignore exit code":
ExecStartPre=-/usr/bin/fuser -k 8787/tcp
```

Note: OpenClaw runs as a user service (`systemctl --user`), not a system service.

## MEMORY.md or skill content is silently truncated

**Cause**: OpenClaw has per-file and total bootstrap character limits. Files exceeding the limit are truncated without warning.

**Fix**: Adjust the bootstrap budget in `openclaw.json`:

```json
{
  "agents": {
    "defaults": {
      "bootstrapTotalMaxChars": 50000,
      "bootstrapMaxChars": 30000
    }
  }
}
```

- `bootstrapMaxChars`: Maximum characters per single file (default: 20000)
- `bootstrapTotalMaxChars`: Total budget across all bootstrap files (default: varies)

These count **characters**, not bytes. UTF-8 characters (Turkish İ, ş, ç etc.) are 1 character but 2 bytes. Requires OpenClaw 2026.2.14+.

**Tip**: Keep pre-MEMORY files small (AGENTS.md, TOOLS.md, etc.). Bootstrap load order: AGENTS → SOUL → TOOLS → IDENTITY → USER → HEARTBEAT → BOOTSTRAP → MEMORY. Earlier files consume budget first.

## Config shows "invalid" after editing openclaw.json

**Cause**: OpenClaw uses strict Zod schema validation. Any unrecognized key in `openclaw.json` causes the ENTIRE config to be rejected as invalid — not just the unknown field.

**Fix**:
1. Remove any keys not in the schema (e.g., `autoCapture` was mentioned in changelogs but has no schema key)
2. After editing, validate JSON syntax: `python3 -c "import json; json.load(open('openclaw.json'))"`
3. Hot-reload may reject keys from a newer OpenClaw version — do a full restart with the new binary instead
4. Always backup before editing: `cp openclaw.json openclaw.json.bak`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dorukardahan",
  "slug": "zeroapi",
  "displayName": "ZeroAPI Model Router",
  "latest": {
    "version": "3.1.0",
    "publishedAt": 1771467950662,
    "commit": "https://github.com/openclaw/skills/commit/01f71e5ff370ca696088c5e1198cd6c9ebcd86ab"
  },
  "history": [
    {
      "version": "2.3.0",
      "publishedAt": 1771152298917,
      "commit": "https://github.com/openclaw/skills/commit/c502e343b66ab86526c747d10925541dd942680d"
    },
    {
      "version": "2.1.1",
      "publishedAt": 1770904152667,
      "commit": "https://github.com/openclaw/skills/commit/bbdf00453d03e7434ecffb13a2c2dd3aa7657b66"
    },
    {
      "version": "2.1.0",
      "publishedAt": 1770733904179,
      "commit": "https://github.com/openclaw/skills/commit/db496ec49bcf2672323e36f9490e6b584b041858"
    }
  ]
}
```

### references/benchmarks.json

```json
{
  "version": "2.3.0",
  "source": "Artificial Analysis API v4",
  "date": "2026-02-15",
  "notes": "Codex scores marked 'estimated: true' are from OpenAI blog data, not independently verified.",
  "models": {
    "gemini-2.5-flash-lite": {
      "provider": "google-gemini-cli",
      "openclaw_id": "google-gemini-cli/gemini-2.5-flash-lite",
      "tier": "SIMPLE",
      "speed_tok_s": 495,
      "ttft_s": 0.23,
      "intelligence": 21.6,
      "context_window": 1048576,
      "best_at": ["low-latency pings", "trivial tasks", "format conversions"],
      "benchmarks": {
        "ifbench": null,
        "gpqa": null,
        "coding": null,
        "math": null,
        "tau2": null
      },
      "estimated": false
    },
    "gemini-3-flash-preview": {
      "provider": "google-gemini-cli",
      "openclaw_id": "google-gemini-cli/gemini-3-flash-preview",
      "tier": "FAST",
      "speed_tok_s": 206,
      "ttft_s": 12.75,
      "intelligence": 46.4,
      "context_window": 1048576,
      "best_at": ["instruction following", "structured output", "heartbeats", "cron jobs"],
      "benchmarks": {
        "ifbench": 0.780,
        "gpqa": null,
        "coding": null,
        "math": 0.970,
        "tau2": null
      },
      "estimated": false
    },
    "gemini-3-pro-preview": {
      "provider": "google-gemini-cli",
      "openclaw_id": "google-gemini-cli/gemini-3-pro-preview",
      "tier": "RESEARCH",
      "speed_tok_s": 131,
      "ttft_s": 29.59,
      "intelligence": 48.4,
      "context_window": 1048576,
      "best_at": ["scientific research", "long context analysis", "fact-checking"],
      "benchmarks": {
        "ifbench": null,
        "gpqa": 0.908,
        "coding": 35.1,
        "math": 0.957,
        "tau2": null
      },
      "estimated": false
    },
    "gpt-5.3-codex": {
      "provider": "openai-codex",
      "openclaw_id": "openai-codex/gpt-5.3-codex",
      "tier": "CODE",
      "speed_tok_s": 113,
      "ttft_s": 20.00,
      "intelligence": 51.5,
      "context_window": 200000,
      "best_at": ["code generation", "math", "debugging"],
      "benchmarks": {
        "ifbench": 0.590,
        "gpqa": 0.738,
        "coding": 49.3,
        "math": 0.990,
        "tau2": 0.811
      },
      "estimated": true
    },
    "claude-opus-4-6": {
      "provider": "anthropic",
      "openclaw_id": "anthropic/claude-opus-4-6",
      "tier": "DEEP",
      "speed_tok_s": 67,
      "ttft_s": 1.76,
      "intelligence": 53.0,
      "context_window": 200000,
      "best_at": ["reasoning", "planning", "judgment", "content"],
      "benchmarks": {
        "ifbench": 0.639,
        "gpqa": 0.769,
        "coding": 43.3,
        "math": 0.540,
        "tau2": 0.780
      },
      "estimated": false
    },
    "k2p5": {
      "provider": "kimi-coding",
      "openclaw_id": "kimi-coding/k2p5",
      "tier": "ORCHESTRATE",
      "speed_tok_s": 39,
      "ttft_s": 1.65,
      "intelligence": 46.7,
      "context_window": 131072,
      "best_at": ["multi-agent orchestration", "tool use pipelines"],
      "benchmarks": {
        "ifbench": null,
        "gpqa": null,
        "coding": null,
        "math": null,
        "tau2": 0.959
      },
      "estimated": false
    }
  },
  "tiers": {
    "SIMPLE": {
      "description": "Lowest latency, trivial tasks only",
      "primary": "gemini-2.5-flash-lite",
      "requires_provider": "google-gemini-cli"
    },
    "FAST": {
      "description": "Good speed with solid intelligence, instruction following",
      "primary": "gemini-3-flash-preview",
      "requires_provider": "google-gemini-cli"
    },
    "RESEARCH": {
      "description": "Scientific research, long context, math",
      "primary": "gemini-3-pro-preview",
      "requires_provider": "google-gemini-cli"
    },
    "CODE": {
      "description": "Code generation, debugging, math",
      "primary": "gpt-5.3-codex",
      "requires_provider": "openai-codex"
    },
    "DEEP": {
      "description": "General reasoning, planning, judgment (default)",
      "primary": "claude-opus-4-6",
      "requires_provider": "anthropic"
    },
    "ORCHESTRATE": {
      "description": "Multi-agent coordination, tool pipelines",
      "primary": "k2p5",
      "requires_provider": "kimi-coding"
    }
  }
}
```

