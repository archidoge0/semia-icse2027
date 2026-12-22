---
name: iblai-router
description: Cost-optimizing model router for OpenClaw. Automatically routes each request to the cheapest capable Claude model (Haiku/Sonnet/Opus) using weighted scoring. Use when setting up smart model routing, reducing API costs, or configuring multi-tier LLM routing. Supports Anthropic models directly and OpenAI/Google models via OpenRouter.
---

# iblai-router

A zero-dependency proxy that sits between OpenClaw and the Anthropic API, routing each request to the cheapest capable model using a 14-dimension weighted scorer (<1ms overhead).

## Install

Run the install script to set up everything automatically:

```bash
bash "$(dirname "$0")/scripts/install.sh"
```

This will:
1. Copy `server.js` and `config.json` to `~/.openclaw/workspace/router/`
2. Create and start a systemd service (`iblai-router`) on port 8402
3. Register `iblai-router/auto` as an OpenClaw model provider

After install, `iblai-router/auto` is available anywhere OpenClaw accepts a model ID.

## Verify

```bash
curl -s http://127.0.0.1:8402/health | jq .
curl -s http://127.0.0.1:8402/stats | jq .
```

## Use

Set `iblai-router/auto` as the model for any scope:

| Scope | How |
|---|---|
| Cron job | Set `model` to `iblai-router/auto` in job config |
| Subagents | `agents.defaults.subagents.model = "iblai-router/auto"` |
| Per-session | `/model iblai-router/auto` |
| All sessions | `agents.defaults.model.primary = "iblai-router/auto"` |

**Tip:** Keep the main interactive session on a fixed model (e.g. Opus). Use the router for cron jobs, subagents, and background tasks where cost savings compound.

## Customize

All config lives in `~/.openclaw/workspace/router/config.json` and hot-reloads on save — no restart needed.

### Models

Change the models per tier:

```json
{
  "models": {
    "LIGHT":  "claude-3-5-haiku-20241022",
    "MEDIUM": "claude-sonnet-4-20250514",
    "HEAVY":  "claude-opus-4-20250514"
  }
}
```

### Non-Anthropic models (OpenAI, Google)

Set `apiBaseUrl` to route through OpenRouter:

```json
{
  "models": {
    "LIGHT":  "openai/gpt-4.1-mini",
    "MEDIUM": "openai/gpt-4.1",
    "HEAVY":  "openai/o3"
  },
  "apiBaseUrl": "https://openrouter.ai/api/v1"
}
```

Update the API key in the systemd service when switching providers, then `systemctl daemon-reload && systemctl restart iblai-router`.

### Scoring

Keyword lists control which tier handles a request:

- `simpleKeywords`, `relayKeywords` → push toward **LIGHT** (cheap)
- `imperativeVerbs`, `codeKeywords`, `agenticKeywords` → push toward **MEDIUM**
- `technicalKeywords`, `reasoningKeywords`, `domainKeywords` → push toward **HEAVY** (capable)

Tune boundaries and weights in `config.json` to match your workload. See the [full README](https://github.com/iblai/iblai-openclaw-router) for details.

## Uninstall

```bash
bash "$(dirname "$0")/scripts/uninstall.sh"
```

Stops the service, removes the systemd unit, and deletes router files. Reminder: switch any workloads using `iblai-router/auto` back to a direct model first.

## [Additional Markdown]

### README.md

<div align="center">

<a href="https://ibl.ai"><img src="https://ibl.ai/images/iblai-logo.png" alt="ibl.ai" width="300"></a>

# OpenClaw Router

Route every OpenClaw request to the cheapest Claude model that can handle it.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Node](https://img.shields.io/badge/node-%E2%89%A518-brightgreen.svg)](https://nodejs.org)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](#)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-compatible-orange.svg)](https://github.com/openclaw/openclaw)

</div>

---

## Local Cost-Optimizing Model Router for OpenClaw

A zero-dependency Node.js proxy that sits between OpenClaw and the Anthropic API, automatically routing each request to the cheapest Claude model capable of handling it. Inspired by [ClawRouter](https://github.com/BlockRunAI/ClawRouter)'s weighted scoring approach.

**Everything runs locally on your OpenClaw server.** No data is sent to ibl.ai or any third party — the router is a localhost proxy that forwards directly to your chosen LLM provider (Anthropic, OpenRouter, etc.) using your own API key.

**Install from your terminal:**

```bash
git clone https://github.com/iblai/iblai-openclaw-router.git router
cd router && bash scripts/install.sh
```

**Or just ask your OpenClaw agent:**

> Install iblai-router from https://github.com/iblai/iblai-openclaw-router

Your agent will clone the repo, run the install script, and register the model provider — all in one go.

That's it — `iblai-router/auto` is now available as a model. Typical savings: **~80%** vs always using the most expensive model. Uninstall anytime by telling your agent "uninstall iblai-router" or running `bash scripts/uninstall.sh`.

### Sample savings after 30 days

| | Without router | With router | Saved |
|---|---|---|---|
| Cron jobs (ops alerts, inbox checks) | $121.63 | $24.33 | $97.31 (80%) |
| Subagent tasks (issue triage, comms) | $58.20 | $11.64 | $46.56 (80%) |
| Deep reasoning (strategy, analysis) | $25.00 | $25.00 | $0.00 |
| **Total** | **$204.83** | **$60.97** | **$143.87 (70%)** |

> The router scores only user messages, not the system prompt — this is critical. OpenClaw sends a large, keyword-rich system prompt with every request, and scoring it inflates every request to the most expensive tier. With system prompt excluded, routine tasks correctly score low and route to cheaper models. Deep reasoning tasks still route to Opus based on their actual content.

**Check your savings anytime** — just ask your agent:

> What are my iblai-router cost savings?

Or from the command line:

```bash
curl -s http://127.0.0.1:8402/stats | python3 -m json.tool
```

## How It Works

```
OpenClaw  →  localhost:8402  →  api.anthropic.com
               │
               ▼
        14-dimension weighted scorer (<1ms)
        Extracts text from system prompt + last 3 messages
        Scores across: token count, code presence, reasoning markers,
        technical terms, creative markers, simple indicators, multi-step
        patterns, question complexity, imperative verbs, constraints,
        output format, domain specificity, agentic tasks, relay indicators
               │
               ▼
        Maps weighted score to tier via sigmoid confidence
               │
               ├── score < 0.0  → LIGHT  (Haiku)    $1/$5 per 1M tokens
               ├── 0.0 – 0.35  → MEDIUM (Sonnet)   $3/$15 per 1M tokens
               └── score > 0.35 → HEAVY  (Opus)     $15/$75 per 1M tokens
               │
               ▼
        Overrides:
        • 2+ reasoning keywords in user message → HEAVY (0.95 confidence)
        • >50K estimated tokens → HEAVY (large context)
        • Low confidence (ambiguous) → defaults to MEDIUM
               │
               ▼
        Replaces model field in request body → proxies to Anthropic
```

The proxy speaks native **Anthropic Messages API** format — it receives the exact same request OpenClaw would send to Anthropic, scores it, swaps the model, and forwards it. Streaming works transparently.

---

## Quick Start (OpenClaw)

### Option A: Ask your OpenClaw agent (easiest)

In your OpenClaw chat or TUI, just say:

> Install iblai-router from https://github.com/iblai/iblai-openclaw-router

Your agent will clone the repo, run the install script, and register `iblai-router/auto` as a model provider automatically.

### Option B: Install script

```bash
cd ~/.openclaw/workspace
git clone https://github.com/iblai/iblai-openclaw-router.git router
bash router/scripts/install.sh
```

Then register the model in your OpenClaw session:

```
/config set models.providers.iblai-router.baseUrl http://127.0.0.1:8402
/config set models.providers.iblai-router.api anthropic-messages
/config set models.providers.iblai-router.apiKey passthrough
/config set models.providers.iblai-router.models [{"id":"auto","name":"iblai-router (auto)","reasoning":true,"input":["text","image"],"contextWindow":200000,"maxTokens":8192}]
```

Done. Use `iblai-router/auto` as your model anywhere.

To uninstall: `bash router/scripts/uninstall.sh`

### Option C: Manual setup

Step-by-step if you prefer full control:

```bash
# 1. Clone into your workspace
cd ~/.openclaw/workspace
git clone https://github.com/iblai/iblai-openclaw-router.git router

# 2. Create the systemd service
sudo tee /etc/systemd/system/iblai-router.service > /dev/null << EOF
[Unit]
Description=iblai-router - Claude model routing
After=network.target

[Service]
Type=simple
ExecStart=$(which node) $HOME/.openclaw/workspace/router/server.js
Environment=ANTHROPIC_API_KEY=$(grep -o '"key": "[^"]*"' ~/.openclaw/agents/main/agent/auth-profiles.json 2>/dev/null | head -1 | cut -d'"' -f4 || echo "sk-ant-YOUR-KEY-HERE")
Environment=ROUTER_CONFIG=$HOME/.openclaw/workspace/router/config.json
Environment=ROUTER_PORT=8402
Environment=ROUTER_LOG=1
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
EOF

# 3. Start the router
sudo systemctl daemon-reload
sudo systemctl enable --now iblai-router

# 4. Verify it's running
curl -s http://127.0.0.1:8402/health | jq .

# 5. Register with OpenClaw
#    Paste the /config commands below into your OpenClaw chat or TUI,
#    or patch openclaw.json directly (see below).
```

In your OpenClaw session, run:

```
/config set models.providers.iblai-router.baseUrl http://127.0.0.1:8402
/config set models.providers.iblai-router.api anthropic-messages
/config set models.providers.iblai-router.apiKey passthrough
/config set models.providers.iblai-router.models [{"id":"auto","name":"iblai-router (auto)","reasoning":true,"input":["text","image"],"contextWindow":200000,"maxTokens":8192}]
```

Or patch your `openclaw.json` directly:

```json
{
  "models": {
    "providers": {
      "iblai-router": {
        "baseUrl": "http://127.0.0.1:8402",
        "api": "anthropic-messages",
        "apiKey": "passthrough",
        "models": [{
          "id": "auto",
          "name": "iblai-router (auto)",
          "reasoning": true,
          "input": ["text", "image"],
          "contextWindow": 200000,
          "maxTokens": 8192
        }]
      }
    }
  }
}
```

**Important: restart OpenClaw** after registering the provider. OpenClaw caches available models at startup — without a restart, cron jobs and subagents will fail with `model not allowed: iblai-router/auto`.

```bash
# Option 1: From your OpenClaw session (if commands.restart is enabled)
/restart

# Option 2: Enable restart first, then restart
# In openclaw.json, add: "commands": { "restart": true }
# Then /restart from your session

# Option 3: Restart the systemd service directly
sudo systemctl restart openclaw
```

### Verify the model is available

After restart, confirm `iblai-router/auto` is recognized:

```bash
# 1. Check the router is healthy
curl -s http://127.0.0.1:8402/health | jq .

# 2. Test a request through the router
curl -s http://127.0.0.1:8402/v1/messages \
  -H "Content-Type: application/json" \
  -H "x-api-key: test" \
  -H "anthropic-version: 2023-06-01" \
  -d '{"model":"auto","max_tokens":50,"messages":[{"role":"user","content":"Say hi"}]}' | jq .model

# 3. In your OpenClaw session, verify the model resolves
/model iblai-router/auto
```

If cron jobs were in error backoff before the restart, they'll resume on their next scheduled run. To force an immediate run:

```
/cron run <jobId>
```

Now use `iblai-router/auto` anywhere you'd use a model ID. Every request routes to Haiku/Sonnet/Opus based on complexity. Check savings anytime:

```bash
curl -s http://127.0.0.1:8402/stats | jq .
```

---

## 1. Adapting to Any OpenClaw Agent

All scoring config lives in `config.json` (not in server.js). Edit it to match your agent's domain. The server hot-reloads config changes — no restart needed.

Override the config path with: `ROUTER_CONFIG=/path/to/my-config.json`

### Change the models

```json
{
  "models": {
    "LIGHT":  "claude-3-5-haiku-20241022",
    "MEDIUM": "claude-sonnet-4-20250514",
    "HEAVY":  "claude-opus-4-20250514"
  }
}
```

Swap these for any Anthropic model IDs.

### Customize keyword lists

Each dimension has a keyword list that shifts the score. Add words relevant to your domain:

```json
{
  "scoring": {
    "simpleKeywords": ["order status", "tracking number", "return policy", "hours"],
    "relayKeywords": ["forward to agent", "escalate", "transfer to"],
    "technicalKeywords": ["refund api", "webhook", "stripe", "payment intent"],
    "reasoningKeywords": ["analyze", "compare", "synthesize", "methodology"],
    "domainKeywords": ["regression", "p-value", "confidence interval"]
  }
}
```

Each keyword list pushes the score in a direction. The score determines which model handles the request:

| Keyword list | Effect on score | Routes toward | Why |
|---|---|---|---|
| `simpleKeywords` | ↓ lowers score | **LIGHT** (Haiku) | Simple lookups, FAQs — any small model handles these fine |
| `relayKeywords` | ↓ lowers score | **LIGHT** (Haiku) | Pass-through tasks (send a message, check status) need no reasoning |
| `imperativeVerbs` | ↑ raises score slightly | **MEDIUM** (Sonnet) | Action verbs ("create", "update", "deploy") imply structured work |
| `codeKeywords` | ↑ raises score | **MEDIUM→HEAVY** | Code generation/review benefits from stronger models |
| `agenticKeywords` | ↑ raises score | **MEDIUM→HEAVY** | Multi-step workflows ("triage all", "audit", "investigate") need planning |
| `technicalKeywords` | ↑ raises score | **HEAVY** (Opus) | Domain-specific technical work needs deep understanding |
| `reasoningKeywords` | ↑↑ raises score strongly | **HEAVY** (Opus) | Analysis, synthesis, and complex reasoning need the strongest model |
| `domainKeywords` | ↑ raises score | **HEAVY** (Opus) | Specialized domain terms signal expert-level tasks |

The router combines all 14 dimensions (keyword lists + structural signals like token count, code presence, question complexity) into a single weighted score, then maps it to a tier:

```
score < 0.0   →  LIGHT   (fast, cheap — handles ~45% of typical agent traffic)
0.0 – 0.35    →  MEDIUM  (balanced — handles ~40%)
score > 0.35  →  HEAVY   (full power — handles ~15%)
```

**The key insight:** most agent workloads are simple relays or structured tasks. Only ~15% actually need the most capable (and expensive) model. The keyword lists help the router make that distinction in under 1ms.

### Adjust tier boundaries

```json
{
  "scoring": {
    "boundaries": {
      "lightMedium": 0.0,
      "mediumHeavy": 0.35
    }
  }
}
```

Raise `lightMedium` to send more traffic to LIGHT. Lower `mediumHeavy` to send more to HEAVY.

### Adjust confidence threshold

```json
{
  "scoring": {
    "confidenceThreshold": 0.70
  }
}
```

Lower = more decisive routing (fewer MEDIUM defaults). Higher = more conservative (more MEDIUM).

### Adjust dimension weights

Weights control how much each signal matters. They roughly sum to 1.0:

```json
{
  "scoring": {
    "weights": {
      "tokenCount":       0.08,
      "codePresence":     0.14,
      "reasoningMarkers": 0.18,
      "technicalTerms":   0.10,
      "simpleIndicators": 0.06,
      "relayIndicators":  0.05
    }
  }
}
```

Increase a weight to make that dimension more influential.

### Override thresholds

```json
{
  "scoring": {
    "overrides": {
      "reasoningKeywordMin": 2,
      "largeContextTokens": 50000
    }
  }
}
```

---

## 2. Where to Use It

Once registered, use `iblai-router/auto` anywhere OpenClaw accepts a model ID:

| Scope | Config |
|---|---|
| Default for all sessions | `agents.defaults.model.primary = "iblai-router/auto"` |
| Subagents only | `agents.defaults.subagents.model = "iblai-router/auto"` |
| Specific cron job | `"model": "iblai-router/auto"` in the cron job config |
| Per-session override | `/model iblai-router/auto` |

**Tip:** Keep your main interactive session on a fixed model (e.g. Opus) where latency and quality matter most. Use the router for cron jobs, subagents, and background tasks where cost savings compound.

---

## 3. Verifying Cost Savings

### Real-time: routing logs

```bash
journalctl -u iblai-router -f
```

Every request logs a line like:

```
[router] LIGHT  → haiku  | score=-0.112 conf=0.71 | scored     | -93% | what is 2+2? ...
[router] MEDIUM → sonnet | score=-0.040 conf=0.58 | ambiguous  | -80% | create an issue for the API bug ...
[router] HEAVY  → opus   | score=0.116  conf=0.95 | reasoning  |  -0% | prove sqrt(2) is irrational ...
```

The `-93%` / `-80%` / `-0%` is the savings vs always-Opus baseline for that request.

### Aggregate: stats endpoint

```bash
curl http://127.0.0.1:8402/stats
```

Returns:

```json
{
  "stats": {
    "total": 847,
    "byTier": { "LIGHT": 412, "MEDIUM": 340, "HEAVY": 95 },
    "estimatedCost": 0.0034,
    "baselineCost": 0.0189,
    "startedAt": "2026-02-16T20:36:34.000Z"
  }
}
```

- **`estimatedCost`**: what you actually spent (input tokens × model price)
- **`baselineCost`**: what Opus would have cost for the same traffic
- **Savings**: `1 - (estimatedCost / baselineCost)` → e.g. 82%

Note: these are input-cost estimates based on character count. Actual costs depend on output tokens too, which vary per response. For precise tracking, check your Anthropic dashboard.

### Expected savings profile

Based on typical agent workloads:

| Traffic mix | Tier | % of requests | Cost/M tokens |
|---|---|---|---|
| Simple queries, relays, alerts | LIGHT | ~45% | $1 |
| Issue creation, config, triage | MEDIUM | ~40% | $3 |
| Deep reasoning, architecture | HEAVY | ~15% | $15 |

**Blended average: ~$3.40/M** vs $15/M for always-Opus = **~77% savings**.

Actual savings depend on your workload. More relay/alert work = higher savings. More reasoning = lower savings.

### Cross-check with Anthropic billing

Compare your Anthropic usage dashboard before and after enabling the router. The model breakdown will show traffic shifting from a single model to a mix of Haiku/Sonnet/Opus.

---

## 4. Using Non-Anthropic Models

The router's scoring engine is model-agnostic — it classifies request complexity, not model capabilities. You can swap in models from any provider that speaks the Anthropic Messages API format (or use an adapter).

### OpenAI models via OpenRouter

[OpenRouter](https://openrouter.ai) exposes OpenAI, Google, and other models behind an Anthropic-compatible API. Point the router at OpenRouter instead of Anthropic:

```bash
# In iblai-router.service, change:
Environment=ANTHROPIC_API_KEY=sk-or-YOUR-OPENROUTER-KEY
```

Then update `config.json` with OpenRouter model IDs:

```json
{
  "models": {
    "LIGHT":  "openai/gpt-4.1-mini",
    "MEDIUM": "openai/gpt-4.1",
    "HEAVY":  "openai/o3"
  },
  "apiBaseUrl": "https://openrouter.ai/api/v1"
}
```

> **Note:** The `apiBaseUrl` field in config.json overrides the default `https://api.anthropic.com` target. The server will proxy requests to whichever base URL you specify.

### Google models via OpenRouter

```json
{
  "models": {
    "LIGHT":  "google/gemini-2.0-flash-lite",
    "MEDIUM": "google/gemini-2.5-flash",
    "HEAVY":  "google/gemini-2.5-pro"
  },
  "apiBaseUrl": "https://openrouter.ai/api/v1"
}
```

### Mixed-provider tiers

The most cost-effective setup often mixes providers. Use the cheapest model that handles each tier well:

```json
{
  "models": {
    "LIGHT":  "google/gemini-2.0-flash-lite",
    "MEDIUM": "anthropic/claude-sonnet-4-20250514",
    "HEAVY":  "openai/o3"
  },
  "apiBaseUrl": "https://openrouter.ai/api/v1"
}
```

When mixing providers via OpenRouter, all models must use OpenRouter model IDs (prefixed with provider name).

### Updating the systemd service

After changing providers, restart the router to pick up the new API key:

```bash
# Edit the service file with the new key
sudo systemctl daemon-reload
sudo systemctl restart iblai-router

# Verify routing targets
curl -s http://127.0.0.1:8402/health | jq .
```

The config.json changes (model IDs, apiBaseUrl) are hot-reloaded automatically — no restart needed for those.

---

## 5. Updating

When a new version is released, update your installation in one of three ways:

### Option A: Ask your OpenClaw agent (easiest)

> Update iblai-router to the latest version

Your agent will pull the latest code, restart the service, and confirm the new version is running.

### Option B: Git pull + restart

```bash
cd ~/.openclaw/workspace/router   # or wherever you cloned the repo
git pull origin main
sudo systemctl restart iblai-router
```

Verify the update:

```bash
curl -s http://127.0.0.1:8402/health | jq .
```

### Option C: Re-run the install script

```bash
cd ~/.openclaw/workspace/router
git pull origin main
bash scripts/install.sh
```

The install script is idempotent — it will update the systemd service, restart the router, and re-register the model provider if needed.

### What gets updated

- **`server.js`** — scoring engine, proxy logic, bug fixes
- **`config.json`** — new keywords, updated model IDs, tuned weights

> ⚠️ **If you've customized `config.json`** (added your own keywords, changed weights, swapped models), `git pull` will conflict. Either:
> - Stash your changes first: `git stash && git pull && git stash pop`
> - Or keep your config outside the repo: `ROUTER_CONFIG=/path/to/my-config.json` in the systemd service file. This way `git pull` never touches your config.

### Checking for updates

```bash
cd ~/.openclaw/workspace/router
git fetch origin
git log HEAD..origin/main --oneline
```

If there's output, a newer version is available. If empty, you're up to date.

### Release notes

Check [Releases](https://github.com/iblai/iblai-openclaw-router/releases) for changelogs and upgrade notes between versions.

---

## 6. Disabling the Router

### Temporarily (keep config, stop routing)

```bash
sudo systemctl stop iblai-router
```

Any OpenClaw workloads using `iblai-router/auto` will fail until you either restart the router or switch them to a direct model. To restart later:

```bash
sudo systemctl start iblai-router
```

### Switch specific workloads back to direct models

In your OpenClaw session:

```
# Revert a cron job to direct Sonnet
/cron update <jobId> model=anthropic/claude-sonnet-4-20250514

# Revert subagent default
/config set agents.defaults.subagents.model anthropic/claude-sonnet-4-20250514

# Revert main session
/model anthropic/claude-opus-4-20250514
```

### Fully remove

Ask your OpenClaw agent:

> Uninstall iblai-router

Or run it manually:

```bash
bash ~/.openclaw/workspace/router/scripts/uninstall.sh
```

Then remove the provider registration in your OpenClaw session:

```
/config unset models.providers.iblai-router
```

Make sure no cron jobs or agent configs still reference `iblai-router/auto` — they'll error on the next run.

---

## Files

```
├── server.js      # The proxy (~250 lines, zero deps)
├── config.json    # All scoring config (hot-reloaded on change)
└── README.md      # This file
```

## Troubleshooting

### `model not allowed: iblai-router/auto`

This usually means one of two things:

1. **Model allowlist**: If you have `agents.defaults.models` in your `openclaw.json` (used for cache settings or other per-model config), it acts as a **model allowlist**. You must add `iblai-router/auto` to it:

```json
{
  "agents": {
    "defaults": {
      "models": {
        "iblai-router/auto": {},
        "anthropic/claude-opus-4.6": { ... }
      }
    }
  }
}
```

2. **Restart required**: OpenClaw caches available models at startup. After adding the provider to `openclaw.json`, restart OpenClaw (see Quick Start above).

If you've done both and still see the error, verify the provider block is in your `openclaw.json` under `models.providers.iblai-router` with `"api": "anthropic-messages"` and at least one model with `"id": "auto"`.

### Cron jobs stuck in error backoff

After fixing a model error, cron jobs may be in exponential backoff (up to 1 hour between retries). Force an immediate run:

```
/cron run <jobId>
```

Or from the API: trigger a manual run via the cron management endpoint.

### Router is running but requests fail

```bash
# Check the service is actually listening
curl -s http://127.0.0.1:8402/health

# Check logs for errors (wrong API key, network issues)
journalctl -u iblai-router -n 20

# Verify your Anthropic API key works
curl -s https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "Content-Type: application/json" \
  -d '{"model":"claude-3-5-haiku-20241022","max_tokens":10,"messages":[{"role":"user","content":"hi"}]}' | jq .
```

### Config changes not taking effect

`config.json` changes (keywords, weights, boundaries, model IDs) are hot-reloaded — no restart needed. But changes to **environment variables** (API key, port) require a service restart:

```bash
sudo systemctl restart iblai-router
```

---

## Environment Variables

| Variable | Default | Description |
|---|---|---|
| `ANTHROPIC_API_KEY` | (required) | Your Anthropic API key |
| `ROUTER_PORT` | `8402` | Port to listen on |
| `ROUTER_LOG` | `1` | Set to `0` to disable per-request logging |
| `ROUTER_CONFIG` | `./config.json` | Path to scoring config file |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "neuralshift1",
  "slug": "iblai-openclaw-router",
  "displayName": "Iblai Openclaw Router",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771574949109,
    "commit": "https://github.com/openclaw/skills/commit/1720c3197beb54ceda6d99151779b8fc5c048b1b"
  },
  "history": []
}
```

### config.json

```json
{
  "models": {
    "LIGHT": "claude-3-5-haiku-20241022",
    "MEDIUM": "claude-sonnet-4-6",
    "HEAVY": "claude-opus-4-6"
  },
  "costs": {
    "claude-3-5-haiku-20241022": {
      "input": 1.0,
      "output": 5.0
    },
    "claude-sonnet-4-20250514": {
      "input": 3.0,
      "output": 15.0
    },
    "claude-opus-4-20250514": {
      "input": 15.0,
      "output": 75.0
    },
    "claude-sonnet-4-6": {
      "input": 3.0,
      "output": 15.0
    },
    "claude-opus-4-6": {
      "input": 15.0,
      "output": 75.0
    }
  },
  "scoring": {
    "tokenThresholds": {
      "simple": 80,
      "complex": 800
    },
    "codeKeywords": [
      "function",
      "class",
      "import",
      "def",
      "select",
      "async",
      "await",
      "const",
      "let",
      "var",
      "return",
      "```",
      "api",
      "endpoint",
      "sdk",
      "component",
      "module",
      "interface",
      "type ",
      "struct",
      "regex",
      "query",
      "mutation",
      "graphql",
      "rest api",
      "webhook",
      "middleware",
      "orm",
      "migration",
      "schema",
      "index",
      "join",
      "aggregate",
      "callback",
      "promise",
      "observable",
      "decorator",
      "annotation",
      "generic",
      "polymorphism",
      "inheritance",
      "refactor",
      "lint",
      "transpile",
      "bundle",
      "minify",
      "unit test",
      "integration test",
      "mock",
      "stub",
      "fixture",
      "git merge",
      "git rebase",
      "pull request",
      "code review"
    ],
    "reasoningKeywords": [
      "prove",
      "theorem",
      "derive",
      "step by step",
      "chain of thought",
      "formally",
      "mathematical",
      "proof",
      "logically",
      "analyze why",
      "root cause",
      "trade-off",
      "compare and contrast",
      "evaluate",
      "synthesize",
      "critically assess",
      "weigh the pros and cons",
      "what are the implications",
      "long-term impact",
      "second-order effects",
      "argue for and against",
      "devil's advocate",
      "counterargument",
      "why does this matter",
      "what would happen if",
      "thought experiment",
      "from first principles",
      "break down the reasoning",
      "causal analysis",
      "correlation vs causation",
      "what's the underlying assumption",
      "strategic analysis",
      "scenario planning",
      "risk assessment",
      "cost-benefit analysis",
      "decision matrix",
      "framework for thinking",
      "systems thinking",
      "feedback loop",
      "unintended consequences"
    ],
    "simpleKeywords": [
      "what is",
      "define",
      "translate",
      "hello",
      "yes or no",
      "capital of",
      "how old",
      "who is",
      "when was",
      "what time",
      "remind me",
      "heartbeat",
      "status check",
      "acknowledge",
      "react",
      "thumbs up",
      "thank you",
      "thanks",
      "ok",
      "got it",
      "sounds good",
      "sure",
      "what does",
      "meaning of",
      "synonym",
      "antonym",
      "spell",
      "how do you say",
      "convert",
      "how many",
      "how much",
      "how far",
      "what day",
      "what year",
      "timezone",
      "weather",
      "temperature",
      "open hours",
      "phone number",
      "address of",
      "directions to",
      "eta",
      "tracking number",
      "order status",
      "password reset",
      "where is my",
      "when does",
      "is it open",
      "business hours",
      "holiday schedule",
      "office location",
      "contact info"
    ],
    "technicalKeywords": [
      "algorithm",
      "optimize",
      "architecture",
      "distributed",
      "kubernetes",
      "microservice",
      "database",
      "infrastructure",
      "deploy",
      "pipeline",
      "ci/cd",
      "terraform",
      "docker",
      "nginx",
      "security",
      "firewall",
      "harden",
      "vulnerability",
      "config",
      "load balancer",
      "auto-scaling",
      "failover",
      "redundancy",
      "replication",
      "sharding",
      "caching",
      "redis",
      "elasticsearch",
      "kafka",
      "rabbitmq",
      "grpc",
      "protobuf",
      "service mesh",
      "istio",
      "envoy",
      "ssl",
      "tls",
      "certificate",
      "dns",
      "cdn",
      "cloudfront",
      "s3",
      "lambda",
      "serverless",
      "ecs",
      "fargate",
      "ec2",
      "gke",
      "aks",
      "prometheus",
      "grafana",
      "datadog",
      "splunk",
      "observability",
      "latency",
      "throughput",
      "p99",
      "sla",
      "slo",
      "sli",
      "incident response",
      "postmortem",
      "runbook",
      "playbook",
      "backup",
      "disaster recovery",
      "rpo",
      "rto",
      "high availability",
      "rate limiting",
      "circuit breaker",
      "retry",
      "exponential backoff",
      "blue-green",
      "canary deployment",
      "feature flag",
      "rollback",
      "data lake",
      "data warehouse",
      "etl",
      "dbt",
      "airflow",
      "spark",
      "machine learning",
      "model training",
      "inference",
      "embedding",
      "vector database",
      "rag",
      "fine-tuning",
      "prompt engineering"
    ],
    "creativeKeywords": [
      "story",
      "poem",
      "compose",
      "brainstorm",
      "creative",
      "imagine",
      "write a",
      "draft",
      "narrative",
      "blog post",
      "article",
      "essay",
      "newsletter",
      "press release",
      "pitch deck",
      "presentation",
      "speech",
      "talking points",
      "tagline",
      "slogan",
      "headline",
      "copy",
      "ad copy",
      "social media post",
      "tweet",
      "caption",
      "hook",
      "tone of voice",
      "brand voice",
      "messaging guide",
      "outline",
      "storyboard",
      "script",
      "dialogue"
    ],
    "multiStepPatterns": [
      "first.*then",
      "step \\d",
      "\\d\\.\\s",
      "after that",
      "once done",
      "and also",
      "next,?\\s",
      "followed by",
      "subsequently",
      "in sequence",
      "phase \\d",
      "stage \\d",
      "milestone",
      "workflow",
      "pipeline",
      "before we",
      "after we",
      "while we",
      "in parallel"
    ],
    "agenticKeywords": [
      "read file",
      "edit",
      "modify",
      "update the",
      "create file",
      "execute",
      "deploy",
      "install",
      "compile",
      "fix",
      "debug",
      "until it works",
      "keep trying",
      "iterate",
      "make sure",
      "verify",
      "triage all",
      "triage every",
      "broadcast",
      "assign to",
      "prioritize the",
      "prioritize all",
      "rank all",
      "summarize all",
      "review all",
      "audit",
      "investigate",
      "schedule",
      "automate",
      "set up a cron",
      "monitor",
      "scrape",
      "crawl",
      "extract from",
      "parse",
      "transform",
      "migrate",
      "sync",
      "backup",
      "restore",
      "archive",
      "onboard",
      "provision",
      "decommission",
      "rotate credentials",
      "generate report",
      "pull metrics",
      "dashboard",
      "file a ticket",
      "create issue",
      "open a bug",
      "submit pr",
      "merge",
      "release",
      "tag version",
      "changelog",
      "run tests",
      "check coverage",
      "benchmark",
      "profile",
      "scan for",
      "detect",
      "classify",
      "categorize",
      "label",
      "enrich",
      "deduplicate",
      "reconcile",
      "validate against",
      "cross-reference",
      "look up",
      "fetch from",
      "query the"
    ],
    "imperativeVerbs": [
      "build",
      "create",
      "implement",
      "design",
      "develop",
      "generate",
      "configure",
      "set up",
      "construct",
      "write",
      "rewrite",
      "refactor",
      "restructure",
      "reorganize",
      "plan",
      "outline",
      "map out",
      "diagram",
      "document",
      "research",
      "explore",
      "prototype",
      "experiment",
      "test",
      "launch",
      "ship",
      "deliver",
      "finalize",
      "publish",
      "clean up",
      "simplify",
      "consolidate",
      "standardize",
      "propose",
      "recommend",
      "suggest",
      "advise"
    ],
    "constraintKeywords": [
      "at most",
      "at least",
      "within",
      "no more than",
      "maximum",
      "minimum",
      "limit",
      "budget",
      "under ",
      "deadline",
      "by end of",
      "before",
      "no later than",
      "scope",
      "out of scope",
      "must have",
      "nice to have",
      "blocker",
      "dependency",
      "prerequisite",
      "requirement",
      "compliance",
      "regulation",
      "policy",
      "sla",
      "kpi",
      "target",
      "threshold",
      "benchmark",
      "baseline",
      "capacity",
      "headcount",
      "resource constraint"
    ],
    "formatKeywords": [
      "json",
      "yaml",
      "xml",
      "table",
      "csv",
      "markdown",
      "schema",
      "format as",
      "structured",
      "spreadsheet",
      "pdf",
      "docx",
      "slide deck",
      "powerpoint",
      "gantt chart",
      "org chart",
      "flowchart",
      "diagram",
      "template",
      "form",
      "checklist",
      "rubric",
      "scorecard",
      "report format",
      "executive summary",
      "one-pager",
      "brief"
    ],
    "domainKeywords": [
      "quantum",
      "fpga",
      "vlsi",
      "risc-v",
      "genomics",
      "proteomics",
      "homomorphic",
      "zero-knowledge",
      "lattice-based",
      "topological",
      "lms",
      "learning management",
      "scorm",
      "xapi",
      "tin can",
      "course catalog",
      "enrollment",
      "gradebook",
      "rubric",
      "learning outcome",
      "competency",
      "credential",
      "certificate",
      "transcript",
      "academic record",
      "degree audit",
      "prerequisite",
      "curriculum",
      "syllabus",
      "lesson plan",
      "module",
      "assessment",
      "quiz",
      "exam",
      "proctoring",
      "plagiarism",
      "student engagement",
      "retention",
      "completion rate",
      "dropout",
      "adaptive learning",
      "personalized learning",
      "learning path",
      "tutoring",
      "mentoring",
      "office hours",
      "academic advising",
      "accreditation",
      "title iv",
      "ferpa",
      "hipaa",
      "registrar",
      "admissions",
      "financial aid",
      "scholarship",
      "alumni",
      "endowment",
      "provost",
      "dean",
      "faculty",
      "erp",
      "crm",
      "hrm",
      "hris",
      "payroll",
      "accounts payable",
      "accounts receivable",
      "general ledger",
      "chart of accounts",
      "invoice",
      "purchase order",
      "procurement",
      "vendor management",
      "supply chain",
      "inventory",
      "logistics",
      "warehouse",
      "balance sheet",
      "income statement",
      "cash flow",
      "p&l",
      "revenue recognition",
      "depreciation",
      "amortization",
      "tax compliance",
      "audit trail",
      "sox",
      "gaap",
      "ifrs",
      "board meeting",
      "shareholder",
      "quarterly earnings",
      "10-k",
      "due diligence",
      "m&a",
      "valuation",
      "cap table",
      "equity",
      "seo",
      "sem",
      "ppc",
      "cpc",
      "ctr",
      "roas",
      "cac",
      "ltv",
      "conversion rate",
      "funnel",
      "attribution",
      "a/b test",
      "cohort analysis",
      "churn",
      "net promoter score",
      "nps",
      "brand awareness",
      "market research",
      "competitive analysis",
      "go-to-market",
      "product-market fit",
      "tam",
      "sam",
      "som",
      "content marketing",
      "inbound",
      "outbound",
      "drip campaign",
      "email sequence",
      "lead scoring",
      "mql",
      "sql",
      "pipeline",
      "sales forecast",
      "quota",
      "territory",
      "commission",
      "okr",
      "kpi",
      "sprint",
      "standup",
      "retrospective",
      "kanban",
      "agile",
      "scrum",
      "epic",
      "user story",
      "acceptance criteria",
      "roadmap",
      "backlog",
      "velocity",
      "burn down",
      "burn up",
      "project plan",
      "gantt",
      "critical path",
      "milestone",
      "stakeholder",
      "raci",
      "change management",
      "risk register",
      "escalation",
      "war room",
      "tiger team",
      "task force",
      "soc 2",
      "iso 27001",
      "gdpr",
      "ccpa",
      "pci dss",
      "penetration test",
      "vulnerability scan",
      "threat model",
      "access control",
      "rbac",
      "abac",
      "mfa",
      "sso",
      "saml",
      "oauth",
      "data classification",
      "dlp",
      "encryption at rest",
      "in transit",
      "incident management",
      "siem",
      "soar",
      "xdr",
      "devops",
      "sre",
      "platform engineering",
      "developer experience",
      "toil reduction",
      "error budget",
      "chaos engineering",
      "trunk-based development",
      "gitops",
      "infrastructure as code",
      "k-12",
      "higher ed",
      "edtech",
      "mooc",
      "cohort-based",
      "instructional design",
      "bloom's taxonomy",
      "backward design",
      "formative assessment",
      "summative assessment",
      "standards-based",
      "iep",
      "504 plan",
      "special education",
      "ell",
      "esl",
      "parent portal",
      "student information system",
      "sis",
      "class roster",
      "attendance",
      "discipline",
      "behavior",
      "school board",
      "superintendent",
      "principal",
      "counselor"
    ],
    "relayKeywords": [
      "send to",
      "post to",
      "forward to",
      "relay to",
      "ops alert",
      "healthcheck",
      "transcribe",
      "voice note",
      "check email",
      "check inbox",
      "new mail",
      "unread",
      "git pull",
      "git push",
      "git status",
      "git log",
      "ping ",
      "notify ",
      "tell ",
      "send message",
      "send slack",
      "send teams",
      "send whatsapp",
      "post in channel",
      "dm ",
      "reply to",
      "react with",
      "mark as read",
      "archive email",
      "label email",
      "flag email",
      "set reminder",
      "snooze",
      "mute",
      "unmute",
      "check calendar",
      "next meeting",
      "rsvp",
      "accept invite",
      "check notifications",
      "clear alerts",
      "ack",
      "acknowledge"
    ],
    "weights": {
      "tokenCount": 0.08,
      "codePresence": 0.14,
      "reasoningMarkers": 0.18,
      "technicalTerms": 0.1,
      "creativeMarkers": 0.05,
      "simpleIndicators": 0.06,
      "multiStep": 0.1,
      "questionCount": 0.04,
      "imperativeVerbs": 0.04,
      "constraints": 0.04,
      "outputFormat": 0.03,
      "domainSpecific": 0.03,
      "agenticTask": 0.06,
      "relayIndicators": 0.05
    },
    "boundaries": {
      "lightMedium": 0.0,
      "mediumHeavy": 0.35
    },
    "confidenceSteepness": 8,
    "confidenceThreshold": 0.7,
    "overrides": {
      "reasoningKeywordMin": 2,
      "largeContextTokens": 50000
    }
  }
}
```

### scripts/install.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
ROUTER_DIR="$HOME/.openclaw/workspace/router"
SERVICE_NAME="iblai-router"
PORT=8402

echo "⚡ Installing iblai-router..."

# 1. Copy router files
mkdir -p "$ROUTER_DIR"
cp "$SKILL_DIR/server.js" "$ROUTER_DIR/server.js"

# Only copy config if it doesn't exist (preserve user customizations)
if [ ! -f "$ROUTER_DIR/config.json" ]; then
  cp "$SKILL_DIR/config.json" "$ROUTER_DIR/config.json"
  echo "  ✓ Copied default config.json"
else
  echo "  ✓ config.json already exists — preserved"
fi
echo "  ✓ Copied server.js to $ROUTER_DIR"

# 2. Detect Anthropic API key
API_KEY=""
AUTH_FILE="$HOME/.openclaw/agents/main/agent/auth-profiles.json"
if [ -f "$AUTH_FILE" ]; then
  API_KEY=$(grep -o '"key": "[^"]*"' "$AUTH_FILE" 2>/dev/null | head -1 | cut -d'"' -f4 || true)
fi

if [ -z "$API_KEY" ]; then
  echo ""
  echo "  ⚠ Could not auto-detect Anthropic API key."
  echo "  Edit /etc/systemd/system/$SERVICE_NAME.service and set ANTHROPIC_API_KEY manually."
  API_KEY="sk-ant-YOUR-KEY-HERE"
fi

# 3. Create systemd service
NODE_BIN=$(which node)
sudo tee /etc/systemd/system/$SERVICE_NAME.service > /dev/null << EOF
[Unit]
Description=iblai-router - Cost-optimizing Claude model routing
After=network.target

[Service]
Type=simple
ExecStart=$NODE_BIN $ROUTER_DIR/server.js
Environment=ANTHROPIC_API_KEY=$API_KEY
Environment=ROUTER_CONFIG=$ROUTER_DIR/config.json
Environment=ROUTER_PORT=$PORT
Environment=ROUTER_LOG=1
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
EOF
echo "  ✓ Created systemd service"

# 4. Start the service
sudo systemctl daemon-reload
sudo systemctl enable --now "$SERVICE_NAME"
echo "  ✓ Service started on port $PORT"

# 5. Wait for it to be ready
sleep 1
if curl -sf "http://127.0.0.1:$PORT/health" > /dev/null 2>&1; then
  echo "  ✓ Health check passed"
else
  echo "  ⚠ Service started but health check failed — check: journalctl -u $SERVICE_NAME -f"
fi

# 6. Register with OpenClaw config
OPENCLAW_JSON="$HOME/.openclaw/openclaw.json"
if [ -f "$OPENCLAW_JSON" ] && command -v python3 &> /dev/null; then
  python3 - "$OPENCLAW_JSON" "$PORT" << 'PYEOF'
import json, sys

config_path, port = sys.argv[1], sys.argv[2]
with open(config_path) as f:
    cfg = json.load(f)

# Add model provider
providers = cfg.setdefault("models", {}).setdefault("providers", {})
if "iblai-router" not in providers:
    providers["iblai-router"] = {
        "baseUrl": f"http://127.0.0.1:{port}",
        "apiKey": "passthrough",
        "api": "anthropic-messages",
        "models": [{
            "id": "auto",
            "name": "iblai-router (auto)",
            "reasoning": True,
            "input": ["text", "image"],
            "cost": {"input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0},
            "contextWindow": 200000,
            "maxTokens": 8192
        }]
    }
    print("  ✓ Registered model provider in openclaw.json")
else:
    print("  ✓ Model provider already registered")

# Add to model allowlist (agents.defaults.models) if it exists
models_allowlist = cfg.get("agents", {}).get("defaults", {}).get("models")
if models_allowlist is not None and "iblai-router/auto" not in models_allowlist:
    models_allowlist["iblai-router/auto"] = {}
    print("  ✓ Added iblai-router/auto to model allowlist")

with open(config_path, "w") as f:
    json.dump(cfg, f, indent=2)
    f.write("\n")
PYEOF
  echo ""
  echo "  ⚠ Restart OpenClaw to pick up the new model provider:"
  echo "    openclaw gateway restart"
  echo "    # or: /config reload (from chat)"
  echo "    # or: kill -USR1 \$(pgrep -f 'openclaw.*gateway')"
else
  echo ""
  echo "  Now register the model in your OpenClaw session:"
  echo ""
  echo '  /config set models.providers.iblai-router.baseUrl http://127.0.0.1:'"$PORT"
  echo '  /config set models.providers.iblai-router.api anthropic-messages'
  echo '  /config set models.providers.iblai-router.apiKey passthrough'
  echo '  /config set models.providers.iblai-router.models [{"id":"auto","name":"iblai-router (auto)","reasoning":true,"input":["text","image"],"contextWindow":200000,"maxTokens":8192}]'
fi
echo ""
echo "  Then use: /model iblai-router/auto"
echo ""
echo "⚡ Done! Check stats: curl http://127.0.0.1:$PORT/stats"
```

### scripts/uninstall.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SERVICE_NAME="iblai-router"
ROUTER_DIR="$HOME/.openclaw/workspace/router"

echo "Removing iblai-router..."

# 1. Stop and disable service
if systemctl is-active --quiet "$SERVICE_NAME" 2>/dev/null; then
  sudo systemctl stop "$SERVICE_NAME"
  echo "  ✓ Service stopped"
fi

if systemctl is-enabled --quiet "$SERVICE_NAME" 2>/dev/null; then
  sudo systemctl disable "$SERVICE_NAME"
fi

# 2. Remove service file
if [ -f "/etc/systemd/system/$SERVICE_NAME.service" ]; then
  sudo rm "/etc/systemd/system/$SERVICE_NAME.service"
  sudo systemctl daemon-reload
  echo "  ✓ Systemd unit removed"
fi

# 3. Remove router files
if [ -d "$ROUTER_DIR" ]; then
  rm -rf "$ROUTER_DIR"
  echo "  ✓ Router files removed from $ROUTER_DIR"
fi

# 4. Clean up OpenClaw config
OPENCLAW_JSON="$HOME/.openclaw/openclaw.json"
if [ -f "$OPENCLAW_JSON" ] && command -v python3 &> /dev/null; then
  python3 - "$OPENCLAW_JSON" << 'PYEOF'
import json, sys

config_path = sys.argv[1]
with open(config_path) as f:
    cfg = json.load(f)

changed = False

# Remove model provider
providers = cfg.get("models", {}).get("providers", {})
if "iblai-router" in providers:
    del providers["iblai-router"]
    # Clean up empty parents
    if not providers:
        cfg["models"].pop("providers", None)
    if not cfg.get("models"):
        cfg.pop("models", None)
    changed = True
    print("  ✓ Removed model provider from openclaw.json")

# Remove from model allowlist
models_allowlist = cfg.get("agents", {}).get("defaults", {}).get("models", {})
if "iblai-router/auto" in models_allowlist:
    del models_allowlist["iblai-router/auto"]
    changed = True
    print("  ✓ Removed iblai-router/auto from model allowlist")

# Remove legacy smart-router provider if present
if "smart-router" in cfg.get("models", {}).get("providers", {}):
    del cfg["models"]["providers"]["smart-router"]
    changed = True
    print("  ✓ Removed legacy smart-router provider")

if changed:
    with open(config_path, "w") as f:
        json.dump(cfg, f, indent=2)
        f.write("\n")
else:
    print("  ✓ openclaw.json already clean")
PYEOF
fi

# 5. Clean up cached models.json
MODELS_JSON="$HOME/.openclaw/agents/main/agent/models.json"
if [ -f "$MODELS_JSON" ] && command -v python3 &> /dev/null; then
  python3 - "$MODELS_JSON" << 'PYEOF'
import json, sys

models_path = sys.argv[1]
with open(models_path) as f:
    data = json.load(f)

changed = False
providers = data.get("providers", {})
for key in ["iblai-router", "smart-router"]:
    if key in providers:
        del providers[key]
        changed = True

if changed:
    with open(models_path, "w") as f:
        json.dump(data, f, indent=2)
        f.write("\n")
    print("  ✓ Cleaned up cached models.json")
PYEOF
fi

echo ""
echo "  ⚠ Restart OpenClaw to apply changes:"
echo "    openclaw gateway restart"
echo ""
echo "  If any cron jobs or subagents used iblai-router/auto, switch them"
echo "  to a direct model (e.g. anthropic/claude-sonnet-4-20250514)."
echo ""
echo "Done."
```

### server.js

```javascript
#!/usr/bin/env node
/**
 * iblai-router — Local cost-optimizing proxy for Anthropic Claude models.
 *
 * Sits between OpenClaw and the Anthropic API, automatically routing each
 * request to the cheapest capable Claude model using weighted scoring.
 *
 * All scoring config lives in config.json (or ROUTER_CONFIG env path).
 * Zero dependencies — just Node.js standard library.
 *
 * Usage:
 *   ANTHROPIC_API_KEY=sk-ant-... node server.js
 */

const http = require("http");
const https = require("https");
const fs = require("fs");
const path = require("path");

// ─── Load Config ───

const CONFIG_PATH = process.env.ROUTER_CONFIG || path.join(__dirname, "config.json");

function loadConfig() {
  const raw = fs.readFileSync(CONFIG_PATH, "utf-8");
  const cfg = JSON.parse(raw);

  // Compile multiStepPatterns from strings to RegExp
  if (cfg.scoring.multiStepPatterns) {
    cfg.scoring.multiStepPatterns = cfg.scoring.multiStepPatterns.map(p =>
      p instanceof RegExp ? p : new RegExp(p, "i")
    );
  }

  return cfg;
}

let config = loadConfig();

// Watch for config changes (hot reload)
fs.watchFile(CONFIG_PATH, { interval: 2000 }, () => {
  try {
    config = loadConfig();
    console.log("[router] Config reloaded from", CONFIG_PATH);
  } catch (e) {
    console.error("[router] Config reload failed:", e.message);
  }
});

// ─── Environment ───

const PORT = parseInt(process.env.ROUTER_PORT || "8402", 10);
const ANTHROPIC_API_KEY = process.env.ANTHROPIC_API_KEY;
const LOG_ROUTING = process.env.ROUTER_LOG !== "0";

// ─── Dimension Scorers ───

function scoreTokenCount(tokens, thresholds) {
  if (tokens < thresholds.simple) return { score: -0.8, signal: `short(${tokens}t)` };
  if (tokens > thresholds.complex) return { score: 0.8, signal: `long(${tokens}t)` };
  return { score: 0, signal: null };
}

function scoreKeywords(text, keywords, threshLow, threshHigh, scoreLow, scoreHigh) {
  const matches = keywords.filter(kw => text.includes(kw.toLowerCase()));
  if (matches.length >= threshHigh) return { score: scoreHigh, signal: matches.slice(0, 3).join(",") };
  if (matches.length >= threshLow) return { score: scoreLow, signal: matches.slice(0, 2).join(",") };
  return { score: 0, signal: null };
}

function scorePatterns(text, patterns) {
  const hits = patterns.filter(p => p.test(text));
  if (hits.length > 0) return { score: 0.5, signal: "multi-step" };
  return { score: 0, signal: null };
}

function scoreQuestions(text) {
  const count = (text.match(/\?/g) || []).length;
  if (count > 3) return { score: 0.5, signal: `${count}q` };
  return { score: 0, signal: null };
}

// ─── Main Classifier ───

function classify(text, estimatedTokens) {
  const s = config.scoring;
  const lower = text.toLowerCase();

  const dims = {
    tokenCount:       scoreTokenCount(estimatedTokens, s.tokenThresholds),
    codePresence:     scoreKeywords(lower, s.codeKeywords, 1, 3, 0.5, 1.0),
    reasoningMarkers: scoreKeywords(lower, s.reasoningKeywords, 1, 2, 0.6, 1.0),
    technicalTerms:   scoreKeywords(lower, s.technicalKeywords, 2, 4, 0.5, 1.0),
    creativeMarkers:  scoreKeywords(lower, s.creativeKeywords, 1, 2, 0.4, 0.7),
    simpleIndicators: scoreKeywords(lower, s.simpleKeywords, 1, 2, -0.8, -1.0),
    multiStep:        scorePatterns(lower, s.multiStepPatterns),
    questionCount:    scoreQuestions(text),
    imperativeVerbs:  scoreKeywords(lower, s.imperativeVerbs, 1, 2, 0.3, 0.5),
    constraints:      scoreKeywords(lower, s.constraintKeywords, 1, 3, 0.3, 0.7),
    outputFormat:     scoreKeywords(lower, s.formatKeywords, 1, 2, 0.4, 0.7),
    domainSpecific:   scoreKeywords(lower, s.domainKeywords, 1, 2, 0.5, 0.8),
    agenticTask:      scoreKeywords(lower, s.agenticKeywords, 2, 4, 0.4, 0.8),
    relayIndicators:  scoreKeywords(lower, s.relayKeywords, 1, 2, -0.9, -1.0),
  };

  // Weighted score
  let score = 0;
  const signals = [];
  for (const [name, dim] of Object.entries(dims)) {
    const w = s.weights[name] || 0;
    score += dim.score * w;
    if (dim.signal) signals.push(`${name}:${dim.signal}`);
  }

  const models = config.models;
  const overrides = s.overrides || {};

  // Override: 2+ reasoning keywords → HEAVY
  const reasoningMin = overrides.reasoningKeywordMin || 2;
  const reasoningHits = s.reasoningKeywords.filter(kw => lower.includes(kw.toLowerCase()));
  if (reasoningHits.length >= reasoningMin) {
    return { model: models.HEAVY, tier: "HEAVY", score, confidence: 0.95, signals, reasoning: "reasoning-override" };
  }

  // Override: large context → HEAVY
  const largeCtx = overrides.largeContextTokens || 50000;
  if (estimatedTokens > largeCtx) {
    return { model: models.HEAVY, tier: "HEAVY", score, confidence: 0.95, signals, reasoning: "large-context" };
  }

  // Map score to tier
  const { lightMedium, mediumHeavy } = s.boundaries;
  let tier, distFromBoundary;

  if (score < lightMedium) {
    tier = "LIGHT";
    distFromBoundary = lightMedium - score;
  } else if (score < mediumHeavy) {
    tier = "MEDIUM";
    distFromBoundary = Math.min(score - lightMedium, mediumHeavy - score);
  } else {
    tier = "HEAVY";
    distFromBoundary = score - mediumHeavy;
  }

  // Sigmoid confidence
  const confidence = 1 / (1 + Math.exp(-s.confidenceSteepness * distFromBoundary));

  // Ambiguous → default MEDIUM
  if (confidence < s.confidenceThreshold) {
    return { model: models.MEDIUM, tier: "MEDIUM", score, confidence, signals, reasoning: "ambiguous→medium" };
  }

  const model = tier === "LIGHT" ? models.LIGHT : tier === "HEAVY" ? models.HEAVY : models.MEDIUM;
  return { model, tier, score, confidence, signals, reasoning: "scored" };
}

// ─── Extract scoring text from Anthropic messages format ───

function extractText(body) {
  let text = "";
  // Skip system prompt — it's the same for every request (OpenClaw's large
  // system prompt) and inflates every score to HEAVY. Score only user messages.
  if (Array.isArray(body.messages)) {
    const recent = body.messages.slice(-3);
    for (const msg of recent) {
      if (typeof msg.content === "string") text += msg.content + " ";
      else if (Array.isArray(msg.content)) {
        for (const block of msg.content) {
          if (block.type === "text") text += block.text + " ";
        }
      }
    }
  }
  return text;
}

// ─── Proxy to Anthropic ───

function proxyToAnthropic(req, res, body, routedModel, tier) {
  body.model = routedModel;

  // Haiku doesn't support thinking — strip it when routing to LIGHT tier
  if (tier === "LIGHT") {
    delete body.thinking;
    // Also strip thinking budget from anthropic-beta header
    if (req.headers["anthropic-beta"]) {
      const betas = req.headers["anthropic-beta"].split(",").map(s => s.trim())
        .filter(b => !b.startsWith("thinking") && !b.startsWith("extended-thinking"));
      if (betas.length > 0) {
        req.headers["anthropic-beta"] = betas.join(",");
      } else {
        delete req.headers["anthropic-beta"];
      }
    }
  }
  const payload = JSON.stringify(body);

  // Support custom API base URL from config (e.g. OpenRouter)
  const baseUrl = config.apiBaseUrl || "https://api.anthropic.com";
  const parsed = new URL(baseUrl);

  const options = {
    hostname: parsed.hostname,
    port: parsed.port || (parsed.protocol === "https:" ? 443 : 80),
    path: (parsed.pathname.replace(/\/$/, "") || "") + "/v1/messages",
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Content-Length": Buffer.byteLength(payload),
    },
  };

  // Use appropriate auth header based on target
  const isOpenRouter = parsed.hostname.includes("openrouter");
  if (isOpenRouter) {
    options.headers["Authorization"] = `Bearer ${ANTHROPIC_API_KEY}`;
    options.headers["HTTP-Referer"] = config.openRouterReferer || "https://github.com/iblai/iblai-openclaw-router";
  } else {
    options.headers["x-api-key"] = ANTHROPIC_API_KEY;
    options.headers["anthropic-version"] = req.headers["anthropic-version"] || "2023-06-01";
    if (req.headers["anthropic-beta"]) {
      options.headers["anthropic-beta"] = req.headers["anthropic-beta"];
    }
  }

  const transport = parsed.protocol === "https:" ? https : http;
  const upstream = transport.request(options, (upstreamRes) => {
    res.writeHead(upstreamRes.statusCode, upstreamRes.headers);
    upstreamRes.pipe(res);
  });

  upstream.on("error", (err) => {
    console.error("[router] upstream error:", err.message);
    if (!res.headersSent) {
      res.writeHead(502, { "Content-Type": "application/json" });
      res.end(JSON.stringify({ error: { type: "proxy_error", message: err.message } }));
    }
  });

  upstream.write(payload);
  upstream.end();
}

// ─── Stats ───

const stats = {
  total: 0,
  byTier: {},
  estimatedCost: 0,
  baselineCost: 0,
  startedAt: new Date().toISOString(),
};

// ─── HTTP Server ───

const server = http.createServer((req, res) => {
  if (req.method === "GET" && (req.url === "/health" || req.url === "/")) {
    res.writeHead(200, { "Content-Type": "application/json" });
    res.end(JSON.stringify({ status: "ok", models: config.models, port: PORT }));
    return;
  }

  if (req.method === "GET" && req.url === "/stats") {
    const savings = stats.baselineCost > 0
      ? ((1 - stats.estimatedCost / stats.baselineCost) * 100).toFixed(1) + "%"
      : "n/a";
    res.writeHead(200, { "Content-Type": "application/json" });
    res.end(JSON.stringify({ ...stats, savings }));
    return;
  }

  if (req.method !== "POST" || !req.url.startsWith("/v1/messages")) {
    res.writeHead(404, { "Content-Type": "application/json" });
    res.end(JSON.stringify({ error: "Not found. Use POST /v1/messages" }));
    return;
  }

  let chunks = [];
  req.on("data", (chunk) => chunks.push(chunk));
  req.on("end", () => {
    let body;
    try {
      body = JSON.parse(Buffer.concat(chunks).toString());
    } catch (e) {
      res.writeHead(400, { "Content-Type": "application/json" });
      res.end(JSON.stringify({ error: "Invalid JSON" }));
      return;
    }

    const text = extractText(body);
    const estimatedTokens = Math.ceil(text.length / 4);
    const decision = classify(text, estimatedTokens);

    // Track stats
    stats.total++;
    stats.byTier[decision.tier] = (stats.byTier[decision.tier] || 0) + 1;
    const cost = config.costs[decision.model] || { input: 0 };
    stats.estimatedCost += (estimatedTokens / 1_000_000) * cost.input;
    const opusCost = (estimatedTokens / 1_000_000) * (config.costs[config.models.HEAVY]?.input || 15);
    stats.baselineCost += opusCost;

    if (LOG_ROUTING) {
      const savings = opusCost > 0
        ? ((opusCost - (estimatedTokens / 1_000_000) * cost.input) / opusCost * 100).toFixed(0)
        : 0;
      console.log(
        `[router] ${decision.tier.padEnd(6)} → ${decision.model} ` +
        `| score=${decision.score.toFixed(3)} conf=${decision.confidence.toFixed(2)} ` +
        `| ${decision.reasoning} | -${savings}% | ${text.slice(0, 80).replace(/\n/g, " ")}...`
      );
    }

    proxyToAnthropic(req, res, body, decision.model, decision.tier);
  });
});

// ─── Start ───

if (!ANTHROPIC_API_KEY) {
  console.error("[router] ANTHROPIC_API_KEY not set. Exiting.");
  process.exit(1);
}

server.listen(PORT, "127.0.0.1", () => {
  console.log(`[router] iblai-router listening on http://127.0.0.1:${PORT}`);
  console.log(`[router] Config: ${CONFIG_PATH}`);
  console.log(`[router] Models: LIGHT=${config.models.LIGHT} MEDIUM=${config.models.MEDIUM} HEAVY=${config.models.HEAVY}`);
});
```

