---
name: intelligent-router
description: Intelligent model routing for sub-agent task delegation. Choose the optimal model based on task complexity, cost, and capability requirements. Reduces costs by routing simple tasks to cheaper models while preserving quality for complex work.
version: 3.2.0
core: true
---

# Intelligent Router — Core Skill

> **CORE SKILL**: This skill is infrastructure, not guidance. Installation = enforcement.
> Run `bash skills/intelligent-router/install.sh` to activate.

## What It Does

Automatically classifies any task into a tier (SIMPLE/MEDIUM/COMPLEX/REASONING/CRITICAL)
and recommends the cheapest model that can handle it well.

**The problem it solves:** Without routing, every cron job and sub-agent defaults to Sonnet
(expensive). With routing, monitoring tasks use free local models, saving 80-95% on cost.

---

## MANDATORY Protocol (enforced via AGENTS.md)

### Before spawning any sub-agent:
```bash
python3 skills/intelligent-router/scripts/router.py classify "task description"
```

### Before creating any cron job:
```bash
python3 skills/intelligent-router/scripts/spawn_helper.py "task description"
# Outputs the exact model ID and payload snippet to use
```

### To validate a cron payload has model set:
```bash
python3 skills/intelligent-router/scripts/spawn_helper.py --validate '{"kind":"agentTurn","message":"..."}'
```

### ❌ VIOLATION (never do this):
```python
# Cron job without model = Sonnet default = expensive waste
{"kind": "agentTurn", "message": "check server..."}  # ← WRONG
```

### ✅ CORRECT:
```python
# Always specify model from router recommendation
{"kind": "agentTurn", "message": "check server...", "model": "ollama/glm-4.7-flash"}
```

---

## Tier System

| Tier | Use For | Primary Model | Cost |
|------|---------|---------------|------|
| 🟢 SIMPLE | Monitoring, heartbeat, checks, summaries | `anthropic-proxy-6/glm-4.7` (alt: proxy-4) | $0.50/M |
| 🟡 MEDIUM | Code fixes, patches, research, data analysis | `nvidia-nim/meta/llama-3.3-70b-instruct` | $0.40/M |
| 🟠 COMPLEX | Features, architecture, multi-file, debug | `anthropic/claude-sonnet-4-6` | $3/M |
| 🔵 REASONING | Proofs, formal logic, deep analysis | `nvidia-nim/moonshotai/kimi-k2-thinking` | $1/M |
| 🔴 CRITICAL | Security, production, high-stakes | `anthropic/claude-opus-4-6` | $5/M |

**SIMPLE fallback chain:** `anthropic-proxy-4/glm-4.7` → `nvidia-nim/qwen/qwen2.5-7b-instruct` ($0.15/M)

> ⚠️ **`ollama-gpu-server` is BLOCKED** for cron/spawn use. Ollama binds to `127.0.0.1` by default — unreachable over LAN from the OpenClaw host. The `router_policy.py` enforcer will reject any payload referencing it.

**Tier classification uses 4 capability signals (not cost alone):**
- `effective_params` (50%) — extracted from model ID or `known-model-params.json` for closed-source models
- `context_window` (20%) — larger = more capable
- `cost_input` (20%) — price as quality proxy (weak signal, last resort for unknown sizes)
- `reasoning_flag` (10%) — bonus for dedicated thinking specialists (R1, QwQ, Kimi-K2)

---

## Policy Enforcer (NEW in v3.2.0)

`router_policy.py` catches bad model assignments **before they are created**, not after they fail.

### Validate a cron payload before submitting
```bash
python3 skills/intelligent-router/scripts/router_policy.py check \
  '{"kind":"agentTurn","model":"ollama-gpu-server/glm-4.7-flash","message":"check server"}'
# Output: VIOLATION: Blocked model 'ollama-gpu-server/glm-4.7-flash'. Recommended: anthropic-proxy-6/glm-4.7
```

### Get enforced model recommendation for a task
```bash
python3 skills/intelligent-router/scripts/router_policy.py recommend "monitor alphastrike service"
# Output: Tier: SIMPLE  Model: anthropic-proxy-6/glm-4.7

python3 skills/intelligent-router/scripts/router_policy.py recommend "monitor alphastrike service" --alt
# Output: Tier: SIMPLE  Model: anthropic-proxy-4/glm-4.7  ← alternate key for load distribution
```

### Audit all existing cron jobs
```bash
python3 skills/intelligent-router/scripts/router_policy.py audit
# Scans all crons, reports any with blocked or missing models
```

### Show blocklist
```bash
python3 skills/intelligent-router/scripts/router_policy.py blocklist
```

### Policy rules enforced
1. **Model must be set** — no model field = Sonnet default = expensive waste
2. **No blocked models** — `ollama-gpu-server/*` and bare `ollama/*` are rejected for cron use
3. **CRITICAL tasks** — warns if using a non-Opus model for classified-critical work

---

## Installation (Core Skill Setup)

Run once to self-integrate into AGENTS.md:
```bash
bash skills/intelligent-router/install.sh
```

This patches AGENTS.md with the mandatory protocol so it's always in context.

---

## CLI Reference

```bash
# ── Policy enforcer (run before creating any cron/spawn) ──
python3 skills/intelligent-router/scripts/router_policy.py check '{"kind":"agentTurn","model":"...","message":"..."}'
python3 skills/intelligent-router/scripts/router_policy.py recommend "task description"
python3 skills/intelligent-router/scripts/router_policy.py recommend "task" --alt  # alternate proxy key
python3 skills/intelligent-router/scripts/router_policy.py audit     # scan all crons
python3 skills/intelligent-router/scripts/router_policy.py blocklist

# ── Core router ──
# Classify + recommend model
python3 skills/intelligent-router/scripts/router.py classify "task"

# Get model id only (for scripting)
python3 skills/intelligent-router/scripts/spawn_helper.py --model-only "task"

# Show spawn command
python3 skills/intelligent-router/scripts/spawn_helper.py "task"

# Validate cron payload has model set
python3 skills/intelligent-router/scripts/spawn_helper.py --validate '{"kind":"agentTurn","message":"..."}'

# List all models by tier
python3 skills/intelligent-router/scripts/router.py models

# Detailed scoring breakdown
python3 skills/intelligent-router/scripts/router.py score "task"

# Config health check
python3 skills/intelligent-router/scripts/router.py health

# Auto-discover working models (NEW)
python3 skills/intelligent-router/scripts/discover_models.py

# Auto-discover + update config
python3 skills/intelligent-router/scripts/discover_models.py --auto-update

# Test specific tier only
python3 skills/intelligent-router/scripts/discover_models.py --tier COMPLEX
```

---

## Scoring System

15-dimension weighted scoring (not just keywords):

1. **Reasoning markers** (0.18) — prove, theorem, derive
2. **Code presence** (0.15) — code blocks, file extensions
3. **Multi-step patterns** (0.12) — first...then, numbered lists
4. **Agentic task** (0.10) — run, fix, deploy, build
5. **Technical terms** (0.10) — architecture, security, protocol
6. **Token count** (0.08) — complexity from length
7. **Creative markers** (0.05) — story, compose, brainstorm
8. **Question complexity** (0.05) — multiple who/what/how
9. **Constraint count** (0.04) — must, require, exactly
10. **Imperative verbs** (0.03) — analyze, evaluate, audit
11. **Output format** (0.03) — json, table, markdown
12. **Simple indicators** (0.02) — check, get, show (inverted)
13. **Domain specificity** (0.02) — acronyms, dotted notation
14. **Reference complexity** (0.02) — "mentioned above"
15. **Negation complexity** (0.01) — not, never, except

Confidence: `1 / (1 + exp(-8 × (score - 0.5)))`

---

## Config

Models defined in `config.json`. Add new models there, router picks them up automatically.
Local Ollama models have zero cost — always prefer them for SIMPLE tasks.

---

## Auto-Discovery (Self-Healing)

The intelligent-router can **automatically discover working models** from all configured providers via **real live inference tests** (not config-existence checks).

### How It Works

1. **Provider Scanning:** Reads `~/.openclaw/openclaw.json` → finds all models
2. **Live Inference Test:** Sends `"hi"` to each model, checks it actually responds (catches auth failures, quota exhaustion, 404s, timeouts)
3. **OAuth Bypass:** Providers with `sk-ant-oat01-*` tokens (Anthropic OAuth) are skipped in raw HTTP — OpenClaw refreshes these transparently, so they're always marked available
4. **Thinking Model Support:** Models that return `content=None` + `reasoning_content` (GLM-4.7, Kimi-K2, Qwen3-thinking) are correctly detected as available
5. **Auto-Classification:** Tiers assigned via `tier_classifier.py` using 4 capability signals
6. **Config Update:** Removes unavailable models, rebuilds tier primaries from working set
7. **Cron:** Hourly refresh (cron id: `a8992c1f`) keeps model list current, alerts if availability changes by >2

### Usage

```bash
# One-time discovery
python3 skills/intelligent-router/scripts/discover_models.py

# Auto-update config with working models only
python3 skills/intelligent-router/scripts/discover_models.py --auto-update

# Set up hourly refresh cron
openclaw cron add --job '{
  "name": "Model Discovery Refresh",
  "schedule": {"kind": "every", "everyMs": 3600000},
  "payload": {
    "kind": "systemEvent",
    "text": "Run: bash skills/intelligent-router/scripts/auto_refresh_models.sh",
    "model": "ollama/glm-4.7-flash"
  }
}'
```

### Benefits

✅ **Self-healing:** Automatically removes broken models (e.g., expired OAuth)
✅ **Zero maintenance:** No manual model list updates
✅ **New models:** Auto-adds newly released models
✅ **Cost optimization:** Always uses cheapest working model per tier

### Discovery Output

Results saved to `skills/intelligent-router/discovered-models.json`:

```json
{
  "scan_timestamp": "2026-02-19T21:00:00",
  "total_models": 25,
  "available_models": 23,
  "unavailable_models": 2,
  "providers": {
    "anthropic": {
      "available": 2,
      "unavailable": 0,
      "models": [...]
    }
  }
}
```

### Pinning Models

To preserve a model even if it fails discovery:

```json
{
  "id": "special-model",
  "tier": "COMPLEX",
  "pinned": true  // Never remove during auto-update
}
```

## [Additional Markdown]

### AUTO_DISCOVERY.md

# Intelligent Router - Auto-Discovery Feature

## What It Does

Automatically discovers and validates working models from all OpenClaw providers, then updates the intelligent-router config with only the models that actually work.

## Why We Built This

**Problem:** Manual model maintenance breaks when:
- OAuth tokens expire (e.g., Gemini 3 Pro just stopped working)
- New models release (Gemini 4, Claude 5, etc.)
- Provider outages
- API key rotations

**Solution:** Auto-discovery scans providers hourly, tests each model, and removes broken ones.

---

## Quick Start

```bash
# One-time scan (read-only)
python3 skills/intelligent-router/scripts/discover_models.py

# Auto-update config with working models
python3 skills/intelligent-router/scripts/discover_models.py --auto-update

# Set up hourly auto-refresh
bash skills/intelligent-router/scripts/setup_discovery_cron.sh
```

---

## How It Works

### 1. Provider Scanning

Reads `~/.openclaw/openclaw.json` to find all configured providers:

```
models.providers:
  - anthropic (OAuth)
  - anthropic-proxy-1
  - anthropic-proxy-2
  - nvidia-nim
  - ollama
  - ollama-gpu-server
  ... (all providers)
```

### 2. Model Testing

For each model, sends a minimal test prompt:

```
Test prompt: "echo: hello"
Expected: "hello" (or similar)
Timeout: 30 seconds
```

Measures:
- **Availability:** Did it respond?
- **Latency:** How fast?
- **Error:** What went wrong?

### 3. Tier Classification

Auto-assigns tiers based on model metadata:

| Tier | Criteria |
|------|----------|
| 🟢 SIMPLE | Cost < $0.50/M, any capabilities |
| 🟡 MEDIUM | Cost $0.50-$2/M, has code/reasoning |
| 🟠 COMPLEX | Cost $2-$5/M, agentic + multi-tool |
| 🔵 REASONING | Has reasoning flag, any cost |
| 🔴 CRITICAL | Cost > $5/M, top-tier provider |

### 4. Config Update

Updates `skills/intelligent-router/config.json`:

```json
{
  "models": [
    {
      "id": "anthropic/claude-sonnet-4-6",
      "tier": "COMPLEX",
      "available": true,
      "last_check": "2026-02-19T21:00:00",
      "latency": 1.2
    }
  ],
  "last_discovery": "2026-02-19T21:00:00"
}
```

**Preserves:**
- Tier routing rules (SIMPLE/MEDIUM/etc.)
- Pinned models (manual overrides)
- Fallback chains

**Removes:**
- Unavailable models (e.g., broken OAuth)
- Models that timeout

---

## Output Files

### discovered-models.json

Full scan results with per-model status:

```json
{
  "scan_timestamp": "2026-02-19T21:00:00",
  "total_models": 25,
  "available_models": 23,
  "unavailable_models": 2,
  "providers": {
    "anthropic": {
      "name": "anthropic",
      "available": 2,
      "unavailable": 0,
      "models": [
        {
          "id": "anthropic/claude-sonnet-4-6",
          "name": "Claude Sonnet 4.6 (OAuth)",
          "available": true,
          "latency": 1.2,
          "tier": "COMPLEX",
          "capabilities": ["text", "code", "reasoning"],
          "cost": {"input": 3.0, "output": 15.0}
        }
      ]
    }
  }
}
```

### config.json (updated)

Router config with only working models:

```json
{
  "models": [
    // Only available models included
    // Unavailable models removed
  ],
  "routing_rules": {
    "COMPLEX": {
      "primary": "anthropic/claude-sonnet-4-6",
      "fallback_chain": [
        "anthropic-proxy-1/claude-sonnet-4-6",
        "nvidia-nim/nvidia/llama-3.1-nemotron-ultra-253b-v1"
      ]
    }
  },
  "last_discovery": "2026-02-19T21:00:00"
}
```

---

## Cron Integration

### Hourly Auto-Refresh

```bash
bash skills/intelligent-router/scripts/setup_discovery_cron.sh
```

Creates cron job:

```json
{
  "name": "Model Discovery Refresh",
  "schedule": {
    "kind": "every",
    "everyMs": 3600000  // 1 hour
  },
  "payload": {
    "kind": "systemEvent",
    "text": "Run: bash skills/intelligent-router/scripts/auto_refresh_models.sh",
    "model": "ollama/glm-4.7-flash"  // Free local model
  },
  "enabled": true
}
```

### On Model Failure

If discovery finds unavailable models:

1. Updates config (removes broken models)
2. Logs to `discovered-models.json`
3. Sends alert to main session:
   ```
   ⚠️ Model discovery alert: 2 model(s) failed health check
   - google-gemini-cli/gemini-3-pro-preview: OAuth token expired
   - anthropic-proxy-5/deepseek-chat: Connection timeout
   ```

---

## Advanced Usage

### Test Specific Tier

```bash
python3 skills/intelligent-router/scripts/discover_models.py --tier COMPLEX
```

Only tests models currently assigned to COMPLEX tier.

### Custom Output Path

```bash
python3 skills/intelligent-router/scripts/discover_models.py --output /tmp/my-scan.json
```

### Manual Model Pinning

To preserve a model even if it fails discovery:

```json
{
  "id": "experimental-model",
  "tier": "COMPLEX",
  "pinned": true,  // Never remove during auto-update
  "notes": "Testing new model, may be flaky"
}
```

---

## Performance

### Scan Duration

- **Small setups** (10 models): ~10-20 seconds
- **Large setups** (50+ models): ~30-60 seconds

### API Costs

Test prompts use minimal tokens:

- **Cost per scan:** ~$0.001-0.01 (1-10 tokens per model)
- **Hourly scans:** ~$0.03-0.30 per day
- **Worth it:** Eliminates manual maintenance

### Resource Usage

- **CPU:** Low (subprocess calls to `openclaw models test`)
- **Memory:** Minimal (JSON processing)
- **Network:** 1 HTTP request per model

---

## Troubleshooting

### Discovery Shows All Models Unavailable

**Cause:** `openclaw models test` command not working

**Fix:**
```bash
# Test manually
openclaw models test --provider anthropic --model anthropic/claude-sonnet-4-6 --prompt "hello"

# Check CLI version
openclaw --version

# Update OpenClaw
openclaw gateway update.run
```

### Discovery Timeout

**Cause:** Provider slow or unreachable

**Fix:** Increase timeout in `discover_models.py`:
```python
timeout=60  # Change from 30 to 60 seconds
```

### Config Not Updating

**Cause:** File permissions or path issues

**Fix:**
```bash
# Check file exists
ls -la skills/intelligent-router/config.json

# Check write permissions
chmod 664 skills/intelligent-router/config.json

# Manual update
python3 skills/intelligent-router/scripts/discover_models.py --auto-update
```

---

## Future Enhancements

**Planned features:**

1. **Smart tier assignment:** Use LLM to classify complex models
2. **Performance tracking:** Track model latency over time
3. **Cost optimization:** Auto-switch to cheaper models based on usage patterns
4. **A/B testing:** Compare models on same task, pick best performer
5. **Provider health:** Track provider uptime, auto-failover

**Contributions welcome!**

---

## Summary

✅ **Self-healing:** Removes broken models automatically
✅ **Zero maintenance:** No manual model list updates
✅ **Cost-effective:** Always uses cheapest working model per tier
✅ **Comprehensive:** Tests every provider, every model
✅ **Fast:** 10-60 seconds for full scan
✅ **Safe:** Preserves pinned models, tier rules

**Recommendation:** Enable hourly auto-refresh for production setups.

### README.md

# Intelligent Router

**Version:** 2.0.0  
**License:** MIT

An intelligent model routing system for AI agent task delegation. Optimize costs by routing simple tasks to cheaper models while preserving quality for complex work.

## Overview

The Intelligent Router helps AI agents make smart decisions about which LLM model to use for different tasks. By classifying tasks into four tiers (SIMPLE, MEDIUM, COMPLEX, CRITICAL) and routing them to appropriate models, you can reduce costs by 80-95% without sacrificing quality on important work.

**Key benefits:**
- 📉 **Massive cost savings** — Route simple tasks to cheap models
- 🎯 **Quality where it matters** — Use premium models for critical work
- 🚀 **Simple to use** — Clear tier system and CLI tools
- 🔧 **Fully customizable** — Bring your own models and pricing
- 📊 **Cost estimation** — Know before you spend

## Quick Start

### 1. Installation

```bash
# Via ClawHub (recommended)
clawhub install intelligent-router

# Or manually
cd skills/
git clone <this-repo> intelligent-router
```

### 2. Configuration

Edit `config.json` to define your available models:

```json
{
  "models": [
    {
      "id": "openai/gpt-4o-mini",
      "alias": "GPT-4o Mini",
      "tier": "MEDIUM",
      "provider": "openai",
      "input_cost_per_m": 0.15,
      "output_cost_per_m": 0.60,
      "context_window": 128000,
      "capabilities": ["text", "code", "vision"],
      "notes": "Great balance of cost and capability"
    }
  ]
}
```

**Required fields:**
- `id` — Model identifier (e.g., "provider/model-name")
- `alias` — Human-friendly name
- `tier` — One of: SIMPLE, MEDIUM, COMPLEX, CRITICAL
- `input_cost_per_m` — Cost per million input tokens (USD)
- `output_cost_per_m` — Cost per million output tokens (USD)

**Recommended:** Include at least one model per tier for full coverage.

### 3. Classify Tasks

Use the CLI to classify tasks and get model recommendations:

```bash
# Classify a task
python scripts/router.py classify "fix authentication bug"
# Output:
#   Classification: MEDIUM
#   Recommended Model: GPT-4o Mini
#   Cost: $0.15/$0.60 per M tokens

# Estimate cost
python scripts/router.py cost-estimate "build payment processing system"
# Output:
#   Tier: COMPLEX
#   Estimated cost: $0.060 USD

# List your models
python scripts/router.py models
# Output: All configured models grouped by tier

# Check configuration health
python scripts/router.py health
# Output: Validates config.json structure
```

### 4. Use in Your Agent

When spawning sub-agents, reference models from your config:

```python
# Simple task — use cheap model
sessions_spawn(
    task="Check server status and report",
    model="openai/gpt-4o-mini",  # Your SIMPLE tier model
    label="health-check"
)

# Complex task — use premium model
sessions_spawn(
    task="Build authentication system with JWT",
    model="anthropic/claude-sonnet-4",  # Your COMPLEX tier model
    label="auth-build"
)
```

## The Four-Tier System

| Tier | Use For | Model Characteristics | Example Cost |
|------|---------|----------------------|--------------|
| **🟢 SIMPLE** | Monitoring, checks, summaries | Fast, cheap, reliable | $0.10-$0.50/M |
| **🟡 MEDIUM** | Code fixes, research, analysis | Balanced cost/quality | $0.50-$3.00/M |
| **🟠 COMPLEX** | Multi-file builds, debugging | High-quality reasoning | $3.00-$5.00/M |
| **🔴 CRITICAL** | Security, production, financial | Best available | $5.00+/M |

### Tier Selection Heuristics

**Keywords that trigger each tier:**

- **SIMPLE**: check, monitor, fetch, status, list, summarize
- **MEDIUM**: fix, patch, research, analyze, review, test
- **COMPLEX**: build, create, debug, architect, design, integrate
- **CRITICAL**: security, production, deploy, financial, audit

**Examples:**

```
"Check GitHub notifications" → SIMPLE
"Fix bug in login.py" → MEDIUM
"Build authentication system" → COMPLEX
"Security audit of auth code" → CRITICAL
```

## Configuration Guide

### Model Selection Criteria

**SIMPLE Tier:**
- Cost under $0.50/M input tokens
- Good for repetitive, well-defined tasks
- Examples: GPT-4o Mini, Gemini Flash, local Ollama models

**MEDIUM Tier:**
- Cost $0.50-$3.00/M input tokens
- Good at code and general reasoning
- Examples: GPT-4o Mini, Claude Haiku, Llama 3.3 70B

**COMPLEX Tier:**
- Cost $3.00-$5.00/M input tokens
- Excellent code generation and reasoning
- Examples: Claude Sonnet, GPT-4o, Gemini Pro

**CRITICAL Tier:**
- Best available quality
- For high-stakes operations only
- Examples: Claude Opus, GPT-4, Gemini Ultra, o1/o3

### Example Configurations

**Budget-conscious setup:**
```json
{
  "models": [
    {"id": "local/ollama-qwen", "tier": "SIMPLE", "input_cost_per_m": 0.00, ...},
    {"id": "openai/gpt-4o-mini", "tier": "MEDIUM", "input_cost_per_m": 0.15, ...},
    {"id": "anthropic/claude-sonnet", "tier": "COMPLEX", "input_cost_per_m": 3.00, ...}
  ]
}
```

**Performance-focused setup:**
```json
{
  "models": [
    {"id": "openai/gpt-4o-mini", "tier": "SIMPLE", "input_cost_per_m": 0.15, ...},
    {"id": "anthropic/claude-sonnet", "tier": "MEDIUM", "input_cost_per_m": 3.00, ...},
    {"id": "anthropic/claude-opus", "tier": "CRITICAL", "input_cost_per_m": 15.00, ...}
  ]
}
```

## CLI Reference

### `router.py classify <task>`

Classify a task and recommend a model.

```bash
python scripts/router.py classify "debug race condition in worker threads"
```

**Output:**
```
Task: debug race condition in worker threads

Classification: COMPLEX
Reasoning: Multi-file development, debugging, or architectural work

Recommended Model:
  ID: anthropic/claude-sonnet-4
  Alias: Claude Sonnet
  Provider: anthropic
  Cost: $3.00/$15.00 per M tokens
  Notes: High-quality model for complex multi-file development
```

---

### `router.py models`

List all configured models grouped by tier.

```bash
python scripts/router.py models
```

**Output:**
```
Configured Models by Tier:

SIMPLE:
  • GPT-4o Mini (openai/gpt-4o-mini) - $0.15/$0.60/M

MEDIUM:
  • Claude Haiku (anthropic/claude-haiku) - $0.80/$4.00/M

COMPLEX:
  • Claude Sonnet (anthropic/claude-sonnet-4) - $3.00/$15.00/M

CRITICAL:
  • Claude Opus (anthropic/claude-opus-4) - $15.00/$75.00/M
```

---

### `router.py health`

Validate configuration file.

```bash
python scripts/router.py health
```

**Output:**
```
Configuration Health Check
Config: /path/to/config.json
Status: HEALTHY
Models: 4

✅ Configuration is valid
```

---

### `router.py cost-estimate <task>`

Estimate the cost of running a task.

```bash
python scripts/router.py cost-estimate "build payment processing system"
```

**Output:**
```
Task: build payment processing system

Cost Estimate:
  Tier: COMPLEX
  Model: Claude Sonnet
  Estimated Tokens: 5000 in / 3000 out
  Input Cost: $0.015000
  Output Cost: $0.045000
  Total Cost: $0.060000 USD
```

## Usage Patterns

### Pattern 1: Simple Routing

For straightforward tasks, just spawn with the appropriate model:

```python
# Classify task (mentally or via CLI)
# "Check server health" → SIMPLE tier

sessions_spawn(
    task="Check server health and report status",
    model="openai/gpt-4o-mini",  # Your SIMPLE tier model
    label="health-check"
)
```

### Pattern 2: Two-Phase Processing

For large tasks, use a cheap model for bulk work, then refine with a better model:

```python
# Phase 1: Extract with SIMPLE model
sessions_spawn(
    task="Extract key sections from research paper at /tmp/paper.pdf",
    model="{simple_model}",
    label="extract"
)

# Phase 2: Analyze with MEDIUM model (after extraction completes)
sessions_spawn(
    task="Analyze extracted sections at /tmp/sections.txt",
    model="{medium_model}",
    label="analyze"
)
```

**Savings:** ~80% cost reduction by processing bulk content with cheap model.

### Pattern 3: Tiered Escalation

Start with MEDIUM tier, escalate to COMPLEX if needed:

```python
# Try MEDIUM first
result = sessions_spawn(
    task="Debug authentication issue",
    model="{medium_model}",
    label="debug-attempt-1"
)

# If unsuccessful, escalate
if not result.successful:
    sessions_spawn(
        task="Deep debug of authentication (previous attempt incomplete)",
        model="{complex_model}",
        label="debug-attempt-2"
    )
```

### Pattern 4: Batch Processing

Group similar simple tasks together:

```python
checks = ["server1", "server2", "server3", "database", "cache"]

sessions_spawn(
    task=f"Health check these services: {', '.join(checks)}. Report any issues.",
    model="{simple_model}",
    label="batch-checks"
)
```

## Cost Optimization Tips

### 1. Profile Your Workload

Track which tasks are most frequent:
- High-frequency tasks → optimize aggressively (use SIMPLE tier)
- Low-frequency tasks → quality over cost (use COMPLEX/CRITICAL tier)

### 2. Measure Success Rates

If a cheaper model requires frequent retries, it's not actually cheaper:
- Track: `(cost per attempt) / (success rate)` = true cost
- If SIMPLE tier has <80% success rate, use MEDIUM tier instead

### 3. Use Local Models for SIMPLE Tier

If you have GPU access, run local models (Ollama, vLLM) for high-frequency simple tasks:
- Zero API costs
- Unlimited usage
- Privacy benefits

### 4. Enable Thinking Mode Selectively

Extended thinking can 2-5x the cost but dramatically improves quality:
- **Use for:** Architecture decisions, complex debugging, critical analysis
- **Avoid for:** Routine tasks, simple code fixes, monitoring

```python
# Thinking mode for hard problem
sessions_spawn(
    task="Design scalable architecture for real-time system",
    model="{complex_model}",
    thinking="on",  # Worth the extra cost
    label="architecture"
)
```

### 5. Batch When Possible

Instead of spawning 10 agents for 10 health checks, spawn 1 agent to do all 10.

**Savings example:**
- 10 separate calls: 10× overhead
- 1 batched call: 1× overhead = ~40% reduction in actual costs

## Real-World Savings

**Example daily workload:**

| Task | Frequency | Tier | Cost/day | If All COMPLEX |
|------|-----------|------|----------|----------------|
| Health checks | 48/day | SIMPLE | $0.005 | $2.40 |
| Monitoring | 12/day | SIMPLE | $0.002 | $0.60 |
| Code reviews | 5/day | MEDIUM | $0.01 | $0.25 |
| Bug fixes | 2/day | MEDIUM | $0.01 | $0.10 |
| Features | 1/day | COMPLEX | $0.05 | $0.05 |
| Security | 1/week | CRITICAL | $0.07 | $0.07 |
| **Total** | | | **$0.147** | **$3.47** |

**Monthly:** $4.40 with routing vs $104 without = **96% savings**

## Documentation

- **[SKILL.md](SKILL.md)** — Complete routing guide and usage patterns
- **[references/model-catalog.md](references/model-catalog.md)** — How to evaluate and select models
- **[references/examples.md](references/examples.md)** — Real-world routing examples
- **[config.json](config.json)** — Model configuration template

## Requirements

- **Python:** 3.8 or higher
- **Dependencies:** None (uses only standard library)
- **Platform:** Cross-platform (Linux, macOS, Windows)

## Contributing

Contributions welcome! Areas for improvement:
- Additional classification heuristics
- Support for more cost factors (latency, throughput, etc.)
- Model capability detection
- Provider-specific optimizations

## License

MIT License — see LICENSE file for details.

## Support

- **Issues:** Open a GitHub issue for bugs or questions
- **Documentation:** See SKILL.md for detailed usage guide
- **Examples:** See references/examples.md for real-world patterns

---

**Built for ClawHub** — Part of the OpenClaw skill ecosystem.

### references/examples.md

# Real-World Routing Examples

Practical examples of intelligent routing decisions for common agent tasks. Replace `{tier_model}` placeholders with actual model IDs from your `config.json`.

## Monitoring & Status Checks (SIMPLE Tier)

### Example 1: Heartbeat Checks
**Task**: "Check system status and report any anomalies"
**Classification**: SIMPLE (monitoring, status check)
**Model**: `{simple_model}`
**Reasoning**: Heartbeats are routine, low-complexity checks that don't require advanced reasoning. Use your cheapest reliable model.

**Code**:
```python
sessions_spawn(
    task="Run system heartbeat: check disk space, memory usage, and process status",
    model="{simple_model}",  # e.g., "local/ollama-qwen-1.5b" or "openai/gpt-4o-mini"
    label="heartbeat-check"
)
```

**Cost impact**: At ~500 tokens, this costs ~$0.0001 with a SIMPLE tier model vs $0.0025 with CRITICAL tier (25x savings)

---

### Example 2: GitHub Notification Check
**Task**: "Check GitHub for new notifications and summarize"
**Classification**: SIMPLE (API call, summarization)
**Model**: `{simple_model}`
**Reasoning**: Fetching and summarizing notifications is straightforward. No complex reasoning required.

**Code**:
```python
sessions_spawn(
    task="Fetch GitHub notifications via API, categorize by type (PRs, issues, comments), and summarize urgent items",
    model="{simple_model}",
    label="github-notifications"
)
```

**Frequency consideration**: If running hourly, SIMPLE tier could save $50-100/month vs MEDIUM tier

---

### Example 3: Log Monitoring
**Task**: "Parse logs and flag errors"
**Classification**: SIMPLE (pattern matching, extraction)
**Model**: `{simple_model}`
**Reasoning**: Log parsing is algorithmic, not requiring sophisticated reasoning.

**Code**:
```python
sessions_spawn(
    task="Parse application logs from /var/log/app.log, extract ERROR and CRITICAL entries, summarize patterns",
    model="{simple_model}",
    label="log-monitor"
)
```

---

## Development Tasks (MEDIUM Tier)

### Example 4: CI Lint Fix
**Task**: "Fix ESLint errors in the utils.js file"
**Classification**: MEDIUM (code fix < 50 lines)
**Model**: `{medium_model}`
**Reasoning**: Lint fixes are algorithmic and well-defined. MEDIUM tier provides good code understanding at reasonable cost.

**Code**:
```python
sessions_spawn(
    task="Fix all ESLint errors in src/utils.js: 15 errors involving arrow functions, variable declarations, and missing semicolons. Write corrected file.",
    model="{medium_model}",  # e.g., "openai/gpt-4o-mini" or "anthropic/claude-haiku"
    label="eslint-fix"
)
```

**Cost-benefit**: MEDIUM model (~$0.001 per fix) vs COMPLEX model (~$0.015 per fix) = 15x savings for routine fixes

---

### Example 5: Research Summary
**Task**: "Research latest React best practices and summarize"
**Classification**: MEDIUM (research, analysis)
**Model**: `{medium_model}`
**Reasoning**: Research requires good comprehension and synthesis. MEDIUM tier balances quality and cost.

**Code**:
```python
sessions_spawn(
    task="Research React 19 best practices, compare with React 18 patterns, and create a markdown summary document at /tmp/react-research.md",
    model="{medium_model}",
    label="react-research"
)
```

**Alternative approach**: Use SIMPLE tier to fetch docs, MEDIUM tier to analyze
```python
# Phase 1: Fetch
sessions_spawn(
    task="Fetch official React 19 documentation and save to /tmp/react19-docs.txt",
    model="{simple_model}",
    label="fetch-docs"
)
# Phase 2: Analyze (after fetch completes)
sessions_spawn(
    task="Analyze React docs at /tmp/react19-docs.txt and create summary",
    model="{medium_model}",
    label="analyze-docs"
)
```

---

### Example 6: Code Review
**Task**: "Review pull request for code quality issues"
**Classification**: MEDIUM (analysis, pattern recognition)
**Model**: `{medium_model}`
**Reasoning**: Code review requires understanding patterns but not deep architectural insight.

**Code**:
```python
sessions_spawn(
    task="Review PR #123: check for code style, obvious bugs, missing error handling. Generate review comments.",
    model="{medium_model}",
    label="pr-review"
)
```

**Escalation rule**: If PR is security-sensitive or touches critical systems, use CRITICAL tier instead

---

## Complex Development (COMPLEX Tier)

### Example 7: Feature Build
**Task**: "Build new authentication feature with JWT, middleware, and tests"
**Classification**: COMPLEX (multi-file feature build)
**Model**: `{complex_model}`
**Reasoning**: Multi-file architecture requires excellent code understanding. Don't delegate to cheaper models — the quality difference justifies cost.

**Code**:
```python
sessions_spawn(
    task="Build authentication system: JWT token generation/validation, Express middleware, user schema, unit tests. Create 5+ files with proper architecture in src/auth/",
    model="{complex_model}",  # e.g., "anthropic/claude-sonnet-4" or "openai/gpt-4o"
    label="auth-system"
)
```

**Why not MEDIUM tier**: Cheaper model + QA + revisions would cost MORE than using COMPLEX tier once

---

### Example 8: Debugging Complex Issue
**Task**: "Debug race condition in concurrent file processing"
**Classification**: COMPLEX (debugging, complex logic)
**Model**: `{complex_model}`
**Reasoning**: Debugging race conditions requires deep reasoning about concurrency and timing.

**Code**:
```python
sessions_spawn(
    task="Debug race condition: file processing workers sometimes skip files when running concurrently. Analyze code in src/workers/, identify the race, and propose fix with explanation.",
    model="{complex_model}",
    label="race-condition-debug"
)
```

**Optional: Enable thinking mode**
```python
sessions_spawn(
    task="Debug race condition in concurrent file processing...",
    model="{complex_model}",
    thinking="on",  # or thinking="budget_tokens:5000"
    label="race-condition-debug"
)
```

---

### Example 9: Architecture Design
**Task**: "Design microservices architecture for payment system"
**Classification**: COMPLEX (architecture, design)
**Model**: `{complex_model}`
**Reasoning**: Architectural decisions require careful reasoning about trade-offs, scalability, and maintainability.

**Code**:
```python
sessions_spawn(
    task="Design microservices architecture for payment processing: identify services, define APIs, plan data flow, consider failure modes. Output architecture doc to /tmp/payment-arch.md",
    model="{complex_model}",
    thinking="on",  # Thinking mode beneficial for architecture
    label="architecture-design"
)
```

---

### Example 10: Refactoring Legacy Code
**Task**: "Refactor legacy module for maintainability"
**Classification**: COMPLEX (multi-file refactoring)
**Model**: `{complex_model}`
**Reasoning**: Refactoring requires understanding code intent, patterns, and maintaining functionality.

**Code**:
```python
sessions_spawn(
    task="Refactor src/legacy/data-processor.js: split into smaller modules, add types, improve error handling, maintain backward compatibility. Write refactored code to src/processors/",
    model="{complex_model}",
    label="refactoring"
)
```

---

## Critical Operations (CRITICAL Tier)

### Example 11: Security Audit
**Task**: "Audit authentication code for security vulnerabilities"
**Classification**: CRITICAL (security-sensitive)
**Model**: `{critical_model}`
**Reasoning**: Security flaws can have severe consequences. Use best available model with thinking mode.

**Code**:
```python
sessions_spawn(
    task="Security audit of authentication system in src/auth/: check for SQL injection, JWT implementation flaws, session management issues, password handling vulnerabilities. Produce detailed security report.",
    model="{critical_model}",  # e.g., "anthropic/claude-opus-4" or "openai/o1"
    thinking="on",
    label="security-audit"
)
```

**Cost justification**: A single missed vulnerability could cost millions; $0.50 for thorough audit is trivial

---

### Example 12: Production Database Migration
**Task**: "Plan and execute production database schema migration"
**Classification**: CRITICAL (production deployment)
**Model**: `{critical_model}`
**Reasoning**: Production migrations carry high risk. Use most reliable model with careful reasoning.

**Code**:
```python
sessions_spawn(
    task="Plan zero-downtime migration for production database: add new columns to users table (email_verified, last_login), create migration script with rollback, identify risks, test strategy. Write migration plan to /tmp/migration-plan.md",
    model="{critical_model}",
    thinking="on",
    label="db-migration"
)
```

---

### Example 13: Financial Analysis
**Task**: "Analyze quarterly financial statements for investment recommendations"
**Classification**: CRITICAL (financial operations)
**Model**: `{critical_model}`
**Reasoning**: Financial decisions require careful, accurate analysis with attention to detail.

**Code**:
```python
sessions_spawn(
    task="Analyze Q3 financial statements at /tmp/q3-financials.pdf: calculate key ratios (P/E, debt-to-equity, ROE), identify trends, provide investment recommendation with risk assessment",
    model="{critical_model}",
    thinking="on",
    label="financial-analysis"
)
```

---

### Example 14: Compliance Review
**Task**: "Review code for GDPR compliance"
**Classification**: CRITICAL (compliance, legal)
**Model**: `{critical_model}`
**Reasoning**: Compliance violations have legal consequences. Requires thorough, careful analysis.

**Code**:
```python
sessions_spawn(
    task="GDPR compliance audit of user data handling in src/: check data collection consent, storage practices, deletion capabilities, data export, third-party sharing. Generate compliance report.",
    model="{critical_model}",
    thinking="on",
    label="gdpr-audit"
)
```

---

## Market & Financial Tasks (Variable Tier)

### Example 15: Market Monitoring
**Task**: "Monitor cryptocurrency markets and flag significant movements"
**Classification**: MEDIUM (data analysis, monitoring)
**Model**: `{medium_model}`
**Reasoning**: Pattern recognition in market data requires decent analysis but not frontier-model level. Volume is high (frequent checks), so cost matters.

**Code**:
```python
sessions_spawn(
    task="Monitor top 10 cryptocurrencies for >5% price movements in past hour via CoinGecko API, summarize trends and flag unusual patterns",
    model="{medium_model}",
    label="crypto-monitor"
)
```

**Frequency optimization**: Running every 15 minutes = 2,880 calls/month. MEDIUM vs COMPLEX tier saves ~$100/month

---

### Example 16: Trading Strategy Backtest
**Task**: "Backtest trading strategy on historical data"
**Classification**: COMPLEX (analysis, statistical reasoning)
**Model**: `{complex_model}`
**Reasoning**: Backtesting requires sophisticated analysis of patterns, edge cases, and statistical significance.

**Code**:
```python
sessions_spawn(
    task="Backtest momentum trading strategy on /tmp/historical-prices.csv: implement strategy logic, calculate returns, compare to buy-and-hold, assess statistical significance",
    model="{complex_model}",
    label="backtest-strategy"
)
```

---

## Cost-Saving Patterns

### Pattern 1: Two-Phase Processing
**Scenario**: Processing a large document
**Strategy**: Extract key sections with cheap model, analyze with better model

**Example: Research Paper Analysis**
```python
# Phase 1 (SIMPLE): Extract sections
sessions_spawn(
    task="Extract abstract, methodology, and conclusions from research paper at /tmp/paper.pdf. Save to /tmp/paper-sections.txt",
    model="{simple_model}",
    label="extract-sections"
)

# Wait for extraction to complete...

# Phase 2 (MEDIUM): Analyze extracted content
sessions_spawn(
    task="Analyze research findings from /tmp/paper-sections.txt, summarize methodology, evaluate conclusions, identify limitations",
    model="{medium_model}",
    label="analyze-paper"
)
```

**Savings**: Process 90% of tokens with cheap model, only 10% with more expensive model = ~80% cost reduction

---

### Pattern 2: Tiered Escalation
**Scenario**: Uncertain task complexity
**Strategy**: Start with MEDIUM tier, escalate to COMPLEX if inadequate

**Example: Bug Investigation**
```python
# First attempt: MEDIUM tier
sessions_spawn(
    task="Investigate bug #456: users report logout after 5 minutes. Check session handling in src/auth/session.js",
    model="{medium_model}",
    label="bug-investigation-1"
)

# If medium model can't solve it, escalate:
if investigation_incomplete:
    sessions_spawn(
        task="Deep investigation of session bug #456 (previous attempt with {medium_model} incomplete). Full analysis of session lifecycle, Redis interactions, timeout handling.",
        model="{complex_model}",
        label="bug-investigation-2"
    )
```

**Savings**: Only pay for COMPLEX tier when necessary (~70% of bugs solved by MEDIUM tier in practice)

---

### Pattern 3: Batch Processing
**Scenario**: Multiple similar simple tasks
**Strategy**: Group tasks together to reduce overhead

**Example: Multi-Service Health Check**
```python
# Instead of 10 separate agent spawns:
services = ["api", "database", "cache", "queue", "storage", ...]

# Batch them:
sessions_spawn(
    task=f"Check health of these services: {', '.join(services)}. For each, verify connectivity and response time. Report any issues.",
    model="{simple_model}",
    label="batch-health-check"
)
```

**Savings**: 1 agent call instead of 10 = reduced overhead and simpler orchestration

---

### Pattern 4: Coder + QA Review (Cost-Effective for Simple Code)
**Scenario**: Simple code changes that need validation
**Strategy**: Use MEDIUM tier for coding, SIMPLE tier for review

**Example: Multiple Lint Fixes**
```python
# Coder: MEDIUM tier
sessions_spawn(
    task="Fix all 23 lint errors in src/utils/ directory. Write corrected files.",
    model="{medium_model}",
    label="lint-fix-coder"
)

# Wait for coder to complete...

# QA: SIMPLE tier (cheaper model can spot obvious issues)
sessions_spawn(
    task="Review code changes in src/utils/. Check: (1) all lint errors fixed, (2) no new bugs introduced, (3) formatting consistent. Report pass/fail with details.",
    model="{simple_model}",
    label="lint-fix-qa"
)
```

**Cost check**: Only use this pattern if `(medium_cost + simple_cost) < complex_cost`
- Example: ($0.002 + $0.0003) < $0.015 ✓ Saves money
- If complex code: Coder+QA might cost more than COMPLEX tier alone ✗ Skip pattern

---

## Anti-Patterns: Common Mistakes to Avoid

### Mistake 1: Over-Engineering Simple Tasks
**Wrong**: Using CRITICAL tier for heartbeat checks

```python
# ❌ DON'T DO THIS
sessions_spawn(
    task="Check if server is responding",
    model="{critical_model}",  # $0.025 per check
    label="heartbeat"
)
```

**Right**: Use SIMPLE tier
```python
# ✅ DO THIS
sessions_spawn(
    task="Check if server is responding",
    model="{simple_model}",  # $0.0001 per check
    label="heartbeat"
)
```

**Impact**: 250x cost difference for identical output

---

### Mistake 2: Under-Engineering Critical Tasks
**Wrong**: Using SIMPLE tier for security audit

```python
# ❌ DON'T DO THIS
sessions_spawn(
    task="Security audit of authentication system",
    model="{simple_model}",  # Might miss subtle vulnerabilities
    label="security-audit"
)
```

**Right**: Use CRITICAL tier
```python
# ✅ DO THIS
sessions_spawn(
    task="Security audit of authentication system",
    model="{critical_model}",
    thinking="on",
    label="security-audit"
)
```

**Risk**: Missed vulnerabilities could cost millions; saving $0.50 is false economy

---

### Mistake 3: Ignoring Retry Costs
**Wrong**: Choosing cheapest model, requiring 3 retries

**Example calculation**:
- SIMPLE model: $0.0002 per attempt × 3 attempts = $0.0006
- MEDIUM model: $0.0015 per attempt × 1 attempt = $0.0015
- Looks like SIMPLE wins, but...
- **Hidden cost**: 3× the latency, 3× the orchestration overhead

**Right**: Consider success rate
```python
# For tasks where SIMPLE has <80% success rate, use MEDIUM
if task_requires_reasoning:
    model = "{medium_model}"  # Higher success rate = lower effective cost
else:
    model = "{simple_model}"
```

---

### Mistake 4: Not Using Thinking Mode for Complex Tasks
**Wrong**: COMPLEX tier without thinking on hard problem

```python
# ❌ SUBOPTIMAL
sessions_spawn(
    task="Design scalable architecture for real-time messaging system",
    model="{complex_model}",
    # Missing: thinking="on"
    label="architecture"
)
```

**Right**: Enable thinking for architectural decisions
```python
# ✅ BETTER
sessions_spawn(
    task="Design scalable architecture for real-time messaging system",
    model="{complex_model}",
    thinking="on",  # Worth the extra cost for quality
    label="architecture"
)
```

**Trade-off**: 2-3x cost increase, but significantly better architectural decisions

---

## Decision Flowchart

```
Receive Task
    │
    ↓
Classify Keywords
    │
    ├─→ "check/monitor/fetch" → SIMPLE
    │       └─→ Use {simple_model}
    │
    ├─→ "fix/patch/research" → MEDIUM
    │       └─→ Use {medium_model}
    │       └─→ (If code + QA needed: check cost vs COMPLEX)
    │
    ├─→ "build/debug/architect" → COMPLEX
    │       └─→ Use {complex_model}
    │       └─→ (Consider thinking="on" for hard problems)
    │
    └─→ "security/production/financial" → CRITICAL
            └─→ Use {critical_model} with thinking="on"
```

---

## Summary: Routing Heuristics

**Quick reference for common scenarios:**

| Task Type | Tier | Model | Thinking | Reasoning |
|-----------|------|-------|----------|-----------|
| Heartbeat check | SIMPLE | {simple_model} | No | Routine, high-frequency |
| Log parsing | SIMPLE | {simple_model} | No | Pattern matching |
| Lint fix | MEDIUM | {medium_model} | No | Algorithmic, well-defined |
| Code review | MEDIUM | {medium_model} | No | Pattern recognition |
| Feature build | COMPLEX | {complex_model} | Optional | Multi-file, architecture |
| Hard debugging | COMPLEX | {complex_model} | Yes | Deep reasoning needed |
| Security audit | CRITICAL | {critical_model} | Yes | High-stakes, thorough |
| Production deploy | CRITICAL | {critical_model} | Yes | Risk mitigation critical |

**Golden rules:**
1. **When uncertain**: Go one tier up — retries cost more than quality
2. **For code**: (coder + QA) only if cheaper than COMPLEX tier solo
3. **For critical tasks**: Never skimp — use best available with thinking mode
4. **For high-frequency**: Optimize cost aggressively, batch when possible

---

## Real-World Cost Examples

**Scenario: Daily agent workload**

| Task | Frequency | Tier | Cost/run | Daily Cost |
|------|-----------|------|----------|------------|
| Health checks | 48/day | SIMPLE | $0.0001 | $0.0048 |
| GitHub monitoring | 12/day | SIMPLE | $0.0002 | $0.0024 |
| Code reviews | 5/day | MEDIUM | $0.002 | $0.01 |
| Bug fixes | 2/day | MEDIUM | $0.005 | $0.01 |
| Feature work | 1/day | COMPLEX | $0.05 | $0.05 |
| Security checks | 1/week | CRITICAL | $0.50 | $0.07 |
| **TOTAL** | | | | **$0.147/day** |

**Monthly cost**: ~$4.40
**Without routing (all COMPLEX tier)**: ~$20/day = $600/month
**Savings**: 96% cost reduction with intelligent routing

**Key insight**: Most tasks (85%) are SIMPLE/MEDIUM tier. Routing these correctly drives massive savings while preserving quality where it matters.

### references/model-catalog.md

# Model Selection Guide

This guide helps you evaluate and select LLM models for each tier in the intelligent router system. Rather than prescribing specific models, it teaches you how to assess models for your own setup.

## Understanding the Tier System

### SIMPLE Tier — Efficiency First

**Purpose:** High-frequency, low-complexity operations where speed and cost matter more than sophistication.

**Ideal characteristics:**
- **Cost:** Under $0.50/M input tokens
- **Speed:** Fast response times (< 2 seconds)
- **Reliability:** Consistent output for routine tasks
- **Context:** 8K-32K context window sufficient

**Good for:**
- Status checks and monitoring
- API calls with minimal processing
- Simple summarization
- Data extraction and filtering
- Heartbeat operations

**Not good for:**
- Complex reasoning
- Creative writing
- Multi-step logic
- Code generation

**How to evaluate:**
Test your candidate model on these tasks:
```
Task: "Summarize this JSON: {simple_status_object}"
Task: "Extract error messages from this log"
Task: "Check if this API response indicates success"
```

If it handles these reliably without overthinking, it's SIMPLE tier material.

**Common model types:**
- Small parameter models (< 10B parameters)
- Distilled versions of larger models
- Provider "mini" or "fast" variants
- Local models optimized for speed

---

### MEDIUM Tier — Balanced Capability

**Purpose:** General-purpose work requiring moderate intelligence — the workhorse tier.

**Ideal characteristics:**
- **Cost:** $0.50-$3.00/M input tokens
- **Capabilities:** Good at code, reasoning, and analysis
- **Context:** 32K-128K context window
- **Quality:** Reliable output, minimal hallucination

**Good for:**
- Code fixes and refactoring
- Research and documentation
- Data analysis
- Testing and validation
- General Q&A

**Not good for:**
- Complex architecture decisions
- Security-critical operations
- Novel algorithm design
- Multi-file system builds

**How to evaluate:**
Test your candidate model on these tasks:
```
Task: "Fix the bug in this 20-line Python function"
Task: "Research and summarize recent developments in [topic]"
Task: "Review this code for obvious issues"
```

If it produces competent, correct results most of the time, it's MEDIUM tier material.

**Common model types:**
- Mid-size models (10B-70B parameters)
- Code-specialized models
- General-purpose frontier models from previous generations
- Cost-optimized variants of premium models

---

### COMPLEX Tier — High Quality

**Purpose:** Sophisticated work requiring deep reasoning, creativity, or technical expertise.

**Ideal characteristics:**
- **Cost:** $3.00-$5.00/M input tokens (quality justifies cost)
- **Capabilities:** Excellent code, strong reasoning, creative problem-solving
- **Context:** 100K+ context window
- **Quality:** Reliable on hard problems, minimal supervision needed

**Good for:**
- Feature development (multi-file)
- Complex debugging
- Architectural design
- Algorithm development
- Technical writing

**Not good for:**
- Routine monitoring (overkill)
- Simple repetitive tasks (wasteful)
- High-frequency operations (too expensive)

**How to evaluate:**
Test your candidate model on these tasks:
```
Task: "Design a caching layer for this API with Redis"
Task: "Debug this race condition in concurrent code"
Task: "Implement a new authentication flow with JWT"
```

If it produces production-quality results with minimal revision, it's COMPLEX tier material.

**Common model types:**
- Current-generation frontier models
- Large parameter models (70B-200B+)
- Models with extended reasoning capabilities
- Specialized code generation models

---

### CRITICAL Tier — Best Available

**Purpose:** High-stakes operations where failure has serious consequences.

**Ideal characteristics:**
- **Cost:** Secondary to quality and reliability
- **Capabilities:** State-of-the-art across all dimensions
- **Context:** Large context (200K-1M+) for thorough analysis
- **Quality:** Exceptional accuracy, careful reasoning, safety-aware

**Good for:**
- Security audits
- Production deployments
- Financial analysis
- Legal document review
- High-stakes decision support

**Not good for:**
- Routine operations (expensive overkill)
- Development/testing (use COMPLEX instead)
- High-volume tasks (cost prohibitive)

**How to evaluate:**
Test your candidate model on these tasks:
```
Task: "Audit this authentication code for security vulnerabilities"
Task: "Review this database migration for potential issues"
Task: "Analyze this financial data for compliance"
```

If it identifies subtle issues and provides thorough, careful analysis, it's CRITICAL tier material.

**Common model types:**
- Flagship frontier models (the "flagship" from each major provider)
- Models with extended thinking/reasoning modes
- Large context models (500K-1M+ tokens)
- Models marketed for enterprise/production use

---

## Capability Matrix

Different tiers need different capabilities. Use this matrix to match models to requirements:

| Capability | SIMPLE | MEDIUM | COMPLEX | CRITICAL |
|------------|--------|--------|---------|----------|
| **Text comprehension** | ✓ Basic | ✓✓ Good | ✓✓✓ Excellent | ✓✓✓ Excellent |
| **Code generation** | ✗ Limited | ✓✓ Good | ✓✓✓ Excellent | ✓✓✓ Excellent |
| **Reasoning** | ✓ Basic | ✓✓ Moderate | ✓✓✓ Deep | ✓✓✓ Deep + careful |
| **Vision** | ✗ Optional | ✓ Helpful | ✓✓ Useful | ✓✓ Important |
| **Function calling** | ✗ Rare | ✓ Useful | ✓✓ Important | ✓✓✓ Critical |
| **Context window** | 8K-32K | 32K-128K | 100K-200K | 200K-1M |
| **Extended thinking** | ✗ Not needed | ✗ Wasteful | ✓ Beneficial | ✓✓ Valuable |

**Key:**
- ✓ = Basic/sufficient
- ✓✓ = Good/recommended
- ✓✓✓ = Excellent/required
- ✗ = Not needed/wasteful

---

## Provider Landscape

Understanding different providers helps you build a well-rounded model portfolio.

### Major Cloud Providers

**Anthropic (Claude)**
- **Strengths:** Excellent reasoning, code quality, safety-focused
- **Tiers:** Haiku (SIMPLE/MEDIUM), Sonnet (COMPLEX), Opus (CRITICAL)
- **Cost range:** $0.25-$15/M input
- **Best for:** General purpose, code, careful reasoning

**OpenAI (GPT)**
- **Strengths:** Broad capabilities, function calling, good ecosystem
- **Tiers:** GPT-4o Mini (MEDIUM), GPT-4o (COMPLEX), o1/o3 (CRITICAL)
- **Cost range:** $0.15-$15/M input
- **Best for:** Function calling, multimodal tasks, integrations

**Google (Gemini)**
- **Strengths:** Large context windows, multimodal, good at code
- **Tiers:** Flash (MEDIUM), Pro (COMPLEX), Ultra (CRITICAL)
- **Cost range:** $0.075-$7/M input
- **Best for:** Long documents, multimodal tasks, context-heavy work

**Meta (Llama)**
- **Strengths:** Open weights, customizable, cost-effective
- **Tiers:** Llama 3.3 70B (MEDIUM/COMPLEX)
- **Cost range:** Free (self-hosted) or $0.40-$0.80/M via providers
- **Best for:** Cost optimization, self-hosting, customization

### Specialized Providers

**DeepSeek**
- **Strengths:** Excellent at code, math, reasoning
- **Cost:** Very competitive ($0.14-$0.55/M typically)
- **Best for:** Code-heavy workloads

**Cohere**
- **Strengths:** Optimized for retrieval, enterprise features
- **Best for:** RAG applications, search, embeddings

**Mistral**
- **Strengths:** European provider, open models, good performance
- **Best for:** Code, general purpose, privacy-conscious deployments

### Local/Self-Hosted

**Ollama**
- **Strengths:** Free, private, no API costs
- **Models:** Llama, Qwen, Mistral, etc.
- **Best for:** SIMPLE tier, development, privacy-sensitive tasks
- **Trade-off:** Slower, requires hardware, limited context

---

## Cost-Quality Trade-offs

Understanding when to spend more (or less) on model quality:

### When Cheaper is Smarter

- **High volume:** Running thousands of similar tasks daily
- **Well-defined:** Task has clear success criteria
- **Low stakes:** Mistakes are easily caught and fixed
- **Redundant:** Multiple checks/retries are acceptable
- **Examples:** Heartbeat monitoring, status checks, log parsing

### When Premium is Worth It

- **Low volume:** One-off or infrequent tasks
- **Ill-defined:** Task requires judgment and interpretation
- **High stakes:** Mistakes have serious consequences
- **One-shot:** No opportunity for retries or refinement
- **Examples:** Security audits, production code, financial analysis

### The Retry Paradox

**Key insight:** Sometimes the "expensive" model is cheaper overall.

**Example calculation:**
- **Cheap model:** $0.0005 per task, 70% success rate → avg $0.00071 per success (with retries)
- **Premium model:** $0.0050 per task, 98% success rate → $0.0051 per success
- **If time has value:** Premium model wins (no retry delays)

**Rule of thumb:** For critical tasks, calculate: `(cost per attempt) / (success rate)` to find true cost.

---

## Benchmarking Your Models

To properly assign tiers, benchmark candidates on representative tasks.

### SIMPLE Tier Benchmark Suite

```
1. Status check: "Parse this JSON and report the status field"
2. Summarization: "Summarize these 5 log entries in one sentence each"
3. Extraction: "Extract all error codes from this output"
4. Comparison: "Is value A greater than value B?"
5. Simple classification: "Is this message urgent, normal, or low priority?"
```

**Passing criteria:** ≥95% accuracy, <3s response time, no overthinking

### MEDIUM Tier Benchmark Suite

```
1. Code fix: "Fix the bug in this 30-line function"
2. Research: "Summarize recent developments in [technical topic]"
3. Analysis: "Identify performance bottlenecks in this code"
4. Documentation: "Write API documentation for this function"
5. Testing: "Generate unit tests for this module"
```

**Passing criteria:** ≥85% quality, good code understanding, reasonable cost

### COMPLEX Tier Benchmark Suite

```
1. Feature build: "Implement a caching layer with Redis"
2. Debugging: "Find and fix this race condition"
3. Architecture: "Design a microservices split for this monolith"
4. Algorithm: "Implement an efficient solution to [problem]"
5. Refactoring: "Refactor this module for better maintainability"
```

**Passing criteria:** Production-quality output, minimal revision needed, handles edge cases

### CRITICAL Tier Benchmark Suite

```
1. Security: "Audit this authentication flow for vulnerabilities"
2. Production: "Review this deployment script for risks"
3. Financial: "Analyze this transaction log for anomalies"
4. Compliance: "Check this code for GDPR compliance issues"
5. Architecture review: "Evaluate this system design for scalability and security"
```

**Passing criteria:** Exceptional thoroughness, identifies subtle issues, provides detailed reasoning

---

## Building Your Model Portfolio

**Ideal portfolio structure:**

1. **One reliable SIMPLE tier model** for high-frequency tasks
   - Optimize for cost and speed
   - Consider local/self-hosted if volume is very high

2. **One or two MEDIUM tier models** for everyday work
   - Balance cost and capability
   - Consider one code-specialized, one general-purpose

3. **One strong COMPLEX tier model** for sophisticated work
   - Current-generation frontier model
   - Excellent code and reasoning capabilities

4. **One CRITICAL tier model** (can be same as COMPLEX)
   - Best available quality
   - Use sparingly, only for high-stakes work

**Budget-conscious portfolio:**
- SIMPLE: Local Ollama model (free)
- MEDIUM: GPT-4o Mini or Gemini Flash ($0.15-$0.30/M)
- COMPLEX: Claude Sonnet or GPT-4o ($3-$5/M)
- CRITICAL: Use COMPLEX tier model, add extended thinking mode

**Performance-focused portfolio:**
- SIMPLE: GPT-4o Mini ($0.15/M)
- MEDIUM: Claude Sonnet ($3/M)
- COMPLEX: Claude Sonnet with thinking ($3-$9/M effective)
- CRITICAL: Claude Opus or GPT o1 ($15-$30/M)

---

## Updating Your Configuration

Model capabilities and pricing change frequently. Review quarterly:

1. **Check for new models** from your providers
2. **Review pricing changes** (often trending downward)
3. **Re-benchmark existing models** against new options
4. **Adjust tier assignments** if model capabilities have improved
5. **Update cost estimates** in your `config.json`

**Resources for updates:**
- Provider pricing pages
- Model release announcements
- Benchmark leaderboards (HumanEval, MMLU, etc.)
- Community discussions and reviews

---

## Summary: Model Selection Checklist

**For each model you're considering:**

- [ ] Identify which tier(s) it fits best
- [ ] Verify current pricing (input/output per million tokens)
- [ ] Check context window size
- [ ] List supported capabilities (vision, function-calling, etc.)
- [ ] Run benchmark tasks for target tier
- [ ] Document any limitations or quirks
- [ ] Add to `config.json` with appropriate metadata
- [ ] Validate with `python scripts/router.py health`

**Remember:** The "best" model configuration depends on your specific workload, budget, and quality requirements. Start conservative, measure results, and adjust based on real-world performance.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bowen31337",
  "slug": "intelligent-router",
  "displayName": "Intelligent Router",
  "latest": {
    "version": "3.2.0",
    "publishedAt": 1772051840378,
    "commit": "https://github.com/openclaw/skills/commit/3af2fc4cd663376436ef2cb9f76ae1b4de3474c7"
  },
  "history": [
    {
      "version": "3.1.0",
      "publishedAt": 1771535609130,
      "commit": "https://github.com/openclaw/skills/commit/7f55d6bbb6bdafb782f5d6625b4a9b8f064c771d"
    },
    {
      "version": "2.2.0",
      "publishedAt": 1771024183865,
      "commit": "https://github.com/openclaw/skills/commit/fd06167f10c52d6ceb89693dcd250fffe508186d"
    },
    {
      "version": "2.0.0",
      "publishedAt": 1770722496977,
      "commit": "https://github.com/openclaw/skills/commit/018ced52f4a241294204ed3b6aeb403390cae0d9"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770530882971,
      "commit": "https://github.com/openclaw/skills/commit/1392e54bc70a36e5c2a8fefe04595f07dbeeff6b"
    }
  ]
}
```

### config.json

```json
{
  "_comment": "Intelligent Router \u2014 Updated 2026-02-23 23:00. NIM models DISABLED from routing. GLM-4.7 (proxy-4/6) primary for ALL tiers. No NIM in routing chains.",
  "models": [
    {
      "id": "qwen2.5:1.5b",
      "alias": "Qwen-2.5-1.5B",
      "tier": "SIMPLE",
      "provider": "ollama",
      "input_cost_per_m": 0,
      "output_cost_per_m": 0,
      "context_window": 32768,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:34:15.582080"
    },
    {
      "id": "z-ai/glm4.7",
      "alias": "GLM-4.7-(NVIDIA-NIM)",
      "tier": "MEDIUM",
      "provider": "nvidia-nim",
      "input_cost_per_m": 0.5,
      "output_cost_per_m": 1.5,
      "context_window": 131072,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:34:16.631376"
    },
    {
      "id": "qwen/qwen2.5-7b-instruct",
      "alias": "Qwen-2.5-7B-(NIM)",
      "tier": "SIMPLE",
      "provider": "nvidia-nim",
      "input_cost_per_m": 0.15,
      "output_cost_per_m": 0.6,
      "context_window": 32768,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:34:17.398112"
    },
    {
      "id": "meta/llama-3.1-70b-instruct",
      "alias": "Llama-3.1-70B-(NIM)",
      "tier": "MEDIUM",
      "provider": "nvidia-nim",
      "input_cost_per_m": 0.7,
      "output_cost_per_m": 0.9,
      "context_window": 128000,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:34:17.901169"
    },
    {
      "id": "meta/llama-3.3-70b-instruct",
      "alias": "Llama-3.3-70B-(NIM)",
      "tier": "MEDIUM",
      "provider": "nvidia-nim",
      "input_cost_per_m": 0.4,
      "output_cost_per_m": 0.4,
      "context_window": 131072,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:34:18.349511"
    },
    {
      "id": "nvidia/llama-3.1-nemotron-ultra-253b-v1",
      "alias": "Nemotron-Ultra-253B-(NIM)",
      "tier": "COMPLEX",
      "provider": "nvidia-nim",
      "input_cost_per_m": 2.5,
      "output_cost_per_m": 5,
      "context_window": 131072,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:34:49.118092"
    },
    {
      "id": "deepseek-ai/deepseek-r1-distill-qwen-14b",
      "alias": "DeepSeek-R1-Distill-Qwen-14B-(NIM)",
      "tier": "REASONING",
      "provider": "nvidia-nim",
      "input_cost_per_m": 0.3,
      "output_cost_per_m": 1,
      "context_window": 131072,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:34:51.235359"
    },
    {
      "id": "qwen/qwq-32b",
      "alias": "QwQ-32B-(NIM)",
      "tier": "REASONING",
      "provider": "nvidia-nim",
      "input_cost_per_m": 0.6,
      "output_cost_per_m": 1.5,
      "context_window": 131072,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:34:52.033396"
    },
    {
      "id": "qwen/qwen3-next-80b-a3b-thinking",
      "alias": "Qwen3-Next-80B-Thinking-(NIM)",
      "tier": "REASONING",
      "provider": "nvidia-nim",
      "input_cost_per_m": 1.2,
      "output_cost_per_m": 3,
      "context_window": 131072,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:34:52.702157"
    },
    {
      "id": "microsoft/phi-4-mini-flash-reasoning",
      "alias": "Phi-4-Mini-Flash-Reasoning-(NIM)",
      "tier": "REASONING",
      "provider": "nvidia-nim",
      "input_cost_per_m": 0.2,
      "output_cost_per_m": 0.8,
      "context_window": 128000,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:35:23.664892"
    },
    {
      "id": "mistralai/mistral-large-3-675b-instruct-2512",
      "alias": "Mistral-Large-3-675B-(NIM)",
      "tier": "COMPLEX",
      "provider": "nvidia-nim",
      "input_cost_per_m": 4.5,
      "output_cost_per_m": 11,
      "context_window": 131072,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:35:55.306384"
    },
    {
      "id": "nvidia/llama-3.3-nemotron-super-49b-v1.5",
      "alias": "Nemotron-Super-49B-v1.5-(NIM)",
      "tier": "MEDIUM",
      "provider": "nvidia-nim",
      "input_cost_per_m": 1.8,
      "output_cost_per_m": 3.5,
      "context_window": 131072,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:35:55.768405"
    },
    {
      "id": "meta/llama-3.2-11b-vision-instruct",
      "alias": "NIM-Vision-Model-1",
      "tier": "MEDIUM",
      "provider": "nvidia-nim",
      "input_cost_per_m": 0.2,
      "output_cost_per_m": 0.8,
      "context_window": 128000,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:35:56.910661"
    },
    {
      "id": "microsoft/phi-3.5-vision-instruct",
      "alias": "NIM-Vision-Model-2",
      "tier": "SIMPLE",
      "provider": "nvidia-nim",
      "input_cost_per_m": 0.15,
      "output_cost_per_m": 0.6,
      "context_window": 128000,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:35:57.636484"
    },
    {
      "id": "z-ai/glm5",
      "alias": "GLM-5-744B-MoE",
      "tier": "COMPLEX",
      "provider": "nvidia-nim",
      "input_cost_per_m": 0,
      "output_cost_per_m": 0,
      "context_window": 131072,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:36:01.447212"
    },
    {
      "id": "minimaxai/minimax-m2.1",
      "alias": "MiniMax-M2.1-456B",
      "tier": "COMPLEX",
      "provider": "nvidia-nim",
      "input_cost_per_m": 0,
      "output_cost_per_m": 0,
      "context_window": 1000000,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:36:13.969743"
    },
    {
      "id": "minimaxai/minimax-m2",
      "alias": "MiniMax-M2-456B",
      "tier": "COMPLEX",
      "provider": "nvidia-nim",
      "input_cost_per_m": 0,
      "output_cost_per_m": 0,
      "context_window": 1000000,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:36:14.648550"
    },
    {
      "id": "claude-opus-4-6",
      "alias": "Claude-Opus-4.6-(Proxy-1)",
      "tier": "CRITICAL",
      "provider": "anthropic-proxy-1",
      "input_cost_per_m": 5,
      "output_cost_per_m": 25,
      "context_window": 1000000,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:36:14.649713"
    },
    {
      "id": "claude-sonnet-4-6",
      "alias": "Claude-Sonnet-4.6-(Proxy-1)",
      "tier": "COMPLEX",
      "provider": "anthropic-proxy-1",
      "input_cost_per_m": 3,
      "output_cost_per_m": 15,
      "context_window": 200000,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:36:14.650652"
    },
    {
      "id": "glm-4.7",
      "alias": "GLM-4.7-(z.ai-Key-2)",
      "tier": "MEDIUM",
      "provider": "anthropic-proxy-4",
      "input_cost_per_m": 0.5,
      "output_cost_per_m": 1.5,
      "context_window": 131072,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:36:18.096497"
    },
    {
      "id": "deepseek-chat",
      "alias": "Provider-5-Model",
      "tier": "COMPLEX",
      "provider": "anthropic-proxy-5",
      "input_cost_per_m": 3,
      "output_cost_per_m": 15,
      "context_window": 200000,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:36:19.726729"
    },
    {
      "id": "claude-opus-4-6",
      "alias": "Claude-Opus-4.6-(OAuth)",
      "tier": "CRITICAL",
      "provider": "anthropic",
      "input_cost_per_m": 5,
      "output_cost_per_m": 25,
      "context_window": 1000000,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:36:19.727943"
    },
    {
      "id": "claude-sonnet-4-5",
      "alias": "Claude-Sonnet-4.5-(OAuth)",
      "tier": "COMPLEX",
      "provider": "anthropic",
      "input_cost_per_m": 3,
      "output_cost_per_m": 15,
      "context_window": 200000,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:36:19.728867"
    },
    {
      "id": "claude-opus-4-5",
      "alias": "Claude-Opus-4.5-(OAuth)",
      "tier": "CRITICAL",
      "provider": "anthropic",
      "input_cost_per_m": 15,
      "output_cost_per_m": 75,
      "context_window": 200000,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:36:19.729788"
    },
    {
      "id": "claude-sonnet-4-6",
      "alias": "Claude-Sonnet-4.6-(OAuth)",
      "tier": "COMPLEX",
      "provider": "anthropic",
      "input_cost_per_m": 3,
      "output_cost_per_m": 15,
      "context_window": 200000,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:36:19.730699"
    },
    {
      "id": "glm-4.7",
      "alias": "GLM-4.7-(z.ai-Key-1)",
      "tier": "MEDIUM",
      "provider": "anthropic-proxy-6",
      "input_cost_per_m": 0.5,
      "output_cost_per_m": 1.5,
      "context_window": 131072,
      "capabilities": [],
      "agentic": false,
      "notes": "Auto-discovered 2026-02-24T22:36:38.620987"
    }
  ],
  "routing_rules": {
    "SIMPLE": {
      "primary": "nvidia-nim/qwen/qwen2.5-7b-instruct",
      "fallback_chain": [
        "ollama/qwen2.5:1.5b",
        "nvidia-nim/microsoft/phi-3.5-vision-instruct"
      ],
      "use_for": [
        "monitoring",
        "status checks",
        "summarization",
        "simple API calls",
        "memory consolidation",
        "tweet monitoring",
        "price alerts",
        "heartbeat"
      ]
    },
    "MEDIUM": {
      "primary": "nvidia-nim/meta/llama-3.3-70b-instruct",
      "fallback_chain": [
        "anthropic-proxy-4/glm-4.7",
        "anthropic-proxy-6/glm-4.7",
        "nvidia-nim/meta/llama-3.1-70b-instruct",
        "nvidia-nim/nvidia/llama-3.3-nemotron-super-49b-v1.5",
        "nvidia-nim/z-ai/glm4.7"
      ],
      "use_for": [
        "code fixes",
        "research",
        "data analysis",
        "API integration",
        "documentation",
        "general QA",
        "moderate complexity"
      ]
    },
    "COMPLEX": {
      "primary": "anthropic/claude-sonnet-4-6",
      "fallback_chain": [
        "nvidia-nim/minimaxai/minimax-m2.1",
        "nvidia-nim/minimaxai/minimax-m2",
        "anthropic/claude-sonnet-4-5",
        "anthropic-proxy-1/claude-sonnet-4-6",
        "nvidia-nim/mistralai/mistral-large-3-675b-instruct-2512"
      ],
      "use_for": [
        "feature development",
        "architecture",
        "debugging",
        "code review",
        "multi-step reasoning",
        "trading strategy"
      ]
    },
    "REASONING": {
      "primary": "nvidia-nim/qwen/qwq-32b",
      "fallback_chain": [
        "nvidia-nim/qwen/qwen3-next-80b-a3b-thinking",
        "nvidia-nim/deepseek-ai/deepseek-r1-distill-qwen-14b",
        "nvidia-nim/microsoft/phi-4-mini-flash-reasoning"
      ],
      "use_for": [
        "formal logic",
        "mathematical proofs",
        "deep analysis",
        "long-horizon planning",
        "algorithmic design"
      ]
    },
    "CRITICAL": {
      "primary": "anthropic/claude-opus-4-6",
      "fallback_chain": [
        "anthropic/claude-opus-4-5",
        "anthropic-proxy-1/claude-opus-4-6"
      ],
      "use_for": [
        "security review",
        "production decisions",
        "financial operations",
        "high-stakes analysis"
      ]
    }
  },
  "tiers": {
    "SIMPLE": {
      "description": "Monitoring, heartbeat, summaries \u2014 free/tiny/cheap models",
      "primary": "anthropic-proxy-6/glm-4.7",
      "fallbacks": [
        "anthropic-proxy-4/glm-4.7",
        "nvidia-nim/qwen/qwen2.5-7b-instruct",
        "ollama/qwen2.5:7b"
      ],
      "use_for": [
        "monitoring",
        "status checks",
        "summaries",
        "alerts",
        "heartbeat",
        "tweet monitoring",
        "price alerts",
        "memory consolidation"
      ],
      "note": "Cloud-only: proxy-4/6 alternate for load distribution."
    },
    "MEDIUM": {
      "description": "Code fixes, research, data analysis \u2014 capable mid-range",
      "primary": "nvidia-nim/meta/llama-3.3-70b-instruct",
      "fallbacks": [
        "anthropic-proxy-4/glm-4.7",
        "anthropic-proxy-6/glm-4.7",
        "nvidia-nim/meta/llama-3.1-70b-instruct",
        "nvidia-nim/nvidia/llama-3.3-nemotron-super-49b-v1.5",
        "nvidia-nim/z-ai/glm4.7",
        "nvidia-nim/meta/llama-3.2-11b-vision-instruct"
      ],
      "use_for": [
        "code fixes",
        "research",
        "API integration",
        "docs",
        "general QA",
        "data analysis",
        "moderate tasks"
      ]
    },
    "COMPLEX": {
      "description": "Features, architecture, debugging \u2014 high quality models",
      "primary": "anthropic/claude-sonnet-4-6",
      "fallbacks": [
        "anthropic-proxy-1/claude-sonnet-4-6",
        "nvidia-nim/deepseek-ai/deepseek-v3.2"
      ],
      "use_for": [
        "feature development",
        "architecture",
        "debugging",
        "code review",
        "multi-file changes",
        "trading strategy"
      ]
    },
    "REASONING": {
      "description": "Formal logic, deep analysis, math \u2014 dedicated thinking models",
      "primary": "nvidia-nim/qwen/qwq-32b",
      "fallbacks": [
        "nvidia-nim/qwen/qwen3-next-80b-a3b-thinking",
        "nvidia-nim/deepseek-ai/deepseek-r1-distill-qwen-14b",
        "nvidia-nim/microsoft/phi-4-mini-flash-reasoning"
      ],
      "use_for": [
        "formal proofs",
        "deep analysis",
        "math",
        "algorithmic design",
        "long-horizon planning",
        "complex logical chains"
      ]
    },
    "CRITICAL": {
      "description": "Security, production, high-stakes \u2014 flagship models only",
      "primary": "anthropic/claude-opus-4-6",
      "fallbacks": [
        "anthropic/claude-opus-4-5",
        "anthropic-proxy-1/claude-opus-4-6"
      ],
      "use_for": [
        "security review",
        "production decisions",
        "financial ops",
        "high-stakes analysis",
        "strategic planning"
      ]
    }
  },
  "tier_overrides": {
    "COMPLEX": {
      "forced_primary": "anthropic/claude-sonnet-4-6",
      "reason": "Bowen: always use Sonnet 4.6 for coding/complex tasks (2026-02-21)"
    }
  },
  "nim_disabled": true,
  "nim_disabled_reason": "NIM models unstable \u2014 frequent timeouts (2026-02-23, Bowen instruction: don't use NIM)",
  "skip_nim_in_routing": true,
  "max_fallback_attempts": 3,
  "last_updated": "2026-02-23T23:00:00",
  "last_discovery": "2026-02-24T22:34:15.449183",
  "version": "3.2.0",
  "policy": {
    "blocked_models": [
      "ollama-gpu-server/glm-4.7-flash",
      "ollama-gpu-server/qwen2.5:7b"
    ],
    "blocked_reason": "ollama-gpu-server binds to 127.0.0.1 by default \u2014 unreachable over LAN",
    "enforce_model_in_cron": true,
    "cron_safe_tiers": {
      "SIMPLE": "anthropic-proxy-6/glm-4.7",
      "SIMPLE_alt": "anthropic-proxy-4/glm-4.7"
    }
  }
}
```

### discovered-models.json

```json
{
  "scan_timestamp": "2026-02-24T22:34:15.449183",
  "total_models": 40,
  "available_models": 26,
  "unavailable_models": 14,
  "providers": {
    "ollama": {
      "name": "ollama",
      "models": [
        {
          "id": "llama3.2-vision:11b",
          "name": "Llama 3.2 Vision 11B",
          "provider": "ollama",
          "tier": "SIMPLE",
          "capabilities": [],
          "cost": {
            "input": 0,
            "output": 0,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 128000,
          "agentic": false,
          "available": false,
          "latency": 0.002,
          "error": "HTTP 404: {\"error\":{\"message\":\"model 'llama3.2-vision:11b' not found\",\"type\":\"api_error\",\"param\":null,\"code\":null}}\n",
          "response_preview": null,
          "timestamp": "2026-02-24T22:34:15.461073"
        },
        {
          "id": "llama3.2:3b",
          "name": "Llama 3.2 3B",
          "provider": "ollama",
          "tier": "SIMPLE",
          "capabilities": [],
          "cost": {
            "input": 0,
            "output": 0,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 128000,
          "agentic": false,
          "available": false,
          "latency": 0.0,
          "error": "HTTP 404: {\"error\":{\"message\":\"model 'llama3.2:3b' not found\",\"type\":\"api_error\",\"param\":null,\"code\":null}}\n",
          "response_preview": null,
          "timestamp": "2026-02-24T22:34:15.461774"
        },
        {
          "id": "qwen2.5:1.5b",
          "name": "Qwen 2.5 1.5B",
          "provider": "ollama",
          "tier": "SIMPLE",
          "capabilities": [],
          "cost": {
            "input": 0,
            "output": 0,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 32768,
          "agentic": false,
          "available": true,
          "latency": 0.12,
          "error": null,
          "response_preview": "Hello! It seems like",
          "timestamp": "2026-02-24T22:34:15.582080"
        },
        {
          "id": "qwen2.5:32b",
          "name": "Qwen 2.5 32B",
          "provider": "ollama",
          "tier": "SIMPLE",
          "capabilities": [],
          "cost": {
            "input": 0,
            "output": 0,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 32768,
          "agentic": false,
          "available": false,
          "latency": 0.001,
          "error": "HTTP 404: {\"error\":{\"message\":\"model 'qwen2.5:32b' not found\",\"type\":\"api_error\",\"param\":null,\"code\":null}}\n",
          "response_preview": null,
          "timestamp": "2026-02-24T22:34:15.582889"
        },
        {
          "id": "llama3.3",
          "name": "Llama 3.3",
          "provider": "ollama",
          "tier": "SIMPLE",
          "capabilities": [],
          "cost": {
            "input": 0,
            "output": 0,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 128000,
          "agentic": false,
          "available": false,
          "latency": 0.001,
          "error": "HTTP 404: {\"error\":{\"message\":\"model 'llama3.3' not found\",\"type\":\"api_error\",\"param\":null,\"code\":null}}\n",
          "response_preview": null,
          "timestamp": "2026-02-24T22:34:15.583597"
        },
        {
          "id": "qwen2-vl:7b",
          "name": "Qwen 2 VL 7B",
          "provider": "ollama",
          "tier": "SIMPLE",
          "capabilities": [],
          "cost": {
            "input": 0,
            "output": 0,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 32768,
          "agentic": false,
          "available": false,
          "latency": 0.0,
          "error": "HTTP 404: {\"error\":{\"message\":\"model 'qwen2-vl:7b' not found\",\"type\":\"api_error\",\"param\":null,\"code\":null}}\n",
          "response_preview": null,
          "timestamp": "2026-02-24T22:34:15.584276"
        }
      ],
      "available": 1,
      "unavailable": 5
    },
    "nvidia-nim": {
      "name": "nvidia-nim",
      "models": [
        {
          "id": "z-ai/glm4.7",
          "name": "GLM-4.7 (NVIDIA NIM)",
          "provider": "nvidia-nim",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 0.5,
            "output": 1.5,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 1.047,
          "error": null,
          "response_preview": "Let me consider how to",
          "timestamp": "2026-02-24T22:34:16.631376"
        },
        {
          "id": "qwen/qwen2.5-7b-instruct",
          "name": "Qwen 2.5 7B (NIM)",
          "provider": "nvidia-nim",
          "tier": "SIMPLE",
          "capabilities": [],
          "cost": {
            "input": 0.15,
            "output": 0.6,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 32768,
          "agentic": false,
          "available": true,
          "latency": 0.766,
          "error": null,
          "response_preview": "Hello! How can I",
          "timestamp": "2026-02-24T22:34:17.398112"
        },
        {
          "id": "meta/llama-3.1-70b-instruct",
          "name": "Llama 3.1 70B (NIM)",
          "provider": "nvidia-nim",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 0.7,
            "output": 0.9,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 128000,
          "agentic": false,
          "available": true,
          "latency": 0.502,
          "error": null,
          "response_preview": "How's it going?",
          "timestamp": "2026-02-24T22:34:17.901169"
        },
        {
          "id": "meta/llama-3.3-70b-instruct",
          "name": "Llama 3.3 70B (NIM)",
          "provider": "nvidia-nim",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 0.4,
            "output": 0.4,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 0.448,
          "error": null,
          "response_preview": "Hello! How can I",
          "timestamp": "2026-02-24T22:34:18.349511"
        },
        {
          "id": "deepseek-ai/deepseek-v3.2",
          "name": "DeepSeek V3.2 (NIM)",
          "provider": "nvidia-nim",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {
            "input": 0.4,
            "output": 1.3,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": false,
          "latency": 30.255,
          "error": "The read operation timed out",
          "response_preview": null,
          "timestamp": "2026-02-24T22:34:48.604282"
        },
        {
          "id": "nvidia/llama-3.1-nemotron-ultra-253b-v1",
          "name": "Nemotron Ultra 253B (NIM)",
          "provider": "nvidia-nim",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {
            "input": 2.5,
            "output": 5,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 0.513,
          "error": null,
          "response_preview": "It seems like you might",
          "timestamp": "2026-02-24T22:34:49.118092"
        },
        {
          "id": "deepseek-ai/deepseek-r1-distill-qwen-32b",
          "name": "DeepSeek R1 Distill Qwen 32B (NIM)",
          "provider": "nvidia-nim",
          "tier": "REASONING",
          "capabilities": [],
          "cost": {
            "input": 0.6,
            "output": 1.5,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": false,
          "latency": 0.653,
          "error": "HTTP 500: {\"error\":\"Error during inference of request chat-339b026009774f8291abc678d25158f8 -- Encountered an error in forwardAsyn",
          "response_preview": null,
          "timestamp": "2026-02-24T22:34:49.770941"
        },
        {
          "id": "deepseek-ai/deepseek-r1-distill-qwen-14b",
          "name": "DeepSeek R1 Distill Qwen 14B (NIM)",
          "provider": "nvidia-nim",
          "tier": "REASONING",
          "capabilities": [],
          "cost": {
            "input": 0.3,
            "output": 1,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 1.463,
          "error": null,
          "response_preview": "Hello",
          "timestamp": "2026-02-24T22:34:51.235359"
        },
        {
          "id": "qwen/qwq-32b",
          "name": "QwQ 32B (NIM)",
          "provider": "nvidia-nim",
          "tier": "REASONING",
          "capabilities": [],
          "cost": {
            "input": 0.6,
            "output": 1.5,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 0.796,
          "error": null,
          "response_preview": "Okay, the user said",
          "timestamp": "2026-02-24T22:34:52.033396"
        },
        {
          "id": "qwen/qwen3-next-80b-a3b-thinking",
          "name": "Qwen3 Next 80B Thinking (NIM)",
          "provider": "nvidia-nim",
          "tier": "REASONING",
          "capabilities": [],
          "cost": {
            "input": 1.2,
            "output": 3,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 0.667,
          "error": null,
          "response_preview": "Okay, the user said",
          "timestamp": "2026-02-24T22:34:52.702157"
        },
        {
          "id": "moonshotai/kimi-k2-thinking",
          "name": "Kimi K2 Thinking (NIM)",
          "provider": "nvidia-nim",
          "tier": "REASONING",
          "capabilities": [],
          "cost": {
            "input": 1,
            "output": 2.5,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": false,
          "latency": 30.25,
          "error": "The read operation timed out",
          "response_preview": null,
          "timestamp": "2026-02-24T22:35:22.953469"
        },
        {
          "id": "microsoft/phi-4-mini-flash-reasoning",
          "name": "Phi-4 Mini Flash Reasoning (NIM)",
          "provider": "nvidia-nim",
          "tier": "REASONING",
          "capabilities": [],
          "cost": {
            "input": 0.2,
            "output": 0.8,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 128000,
          "agentic": false,
          "available": true,
          "latency": 0.71,
          "error": null,
          "response_preview": "(thinking model)",
          "timestamp": "2026-02-24T22:35:23.664892"
        },
        {
          "id": "meta/llama-4-maverick-17b-128e-instruct",
          "name": "Llama 4 Maverick 17B (NIM)",
          "provider": "nvidia-nim",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 0.4,
            "output": 1,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": false,
          "latency": 30.265,
          "error": "The read operation timed out",
          "response_preview": null,
          "timestamp": "2026-02-24T22:35:53.931116"
        },
        {
          "id": "meta/llama-4-scout-17b-16e-instruct",
          "name": "Llama 4 Scout 17B (NIM)",
          "provider": "nvidia-nim",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 0.4,
            "output": 1,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": false,
          "latency": 0.444,
          "error": "HTTP 404: {\"status\":404,\"title\":\"Not Found\",\"detail\":\"Function 'b6bb6e01-780e-4ba0-a5b8-379f00ed9b1c': Not found for account 'TTxq",
          "response_preview": null,
          "timestamp": "2026-02-24T22:35:54.375489"
        },
        {
          "id": "mistralai/mistral-large-3-675b-instruct-2512",
          "name": "Mistral Large 3 675B (NIM)",
          "provider": "nvidia-nim",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {
            "input": 4.5,
            "output": 11,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 0.931,
          "error": null,
          "response_preview": "Hello! \ud83d\ude0a",
          "timestamp": "2026-02-24T22:35:55.306384"
        },
        {
          "id": "nvidia/llama-3.3-nemotron-super-49b-v1.5",
          "name": "Nemotron Super 49B v1.5 (NIM)",
          "provider": "nvidia-nim",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 1.8,
            "output": 3.5,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 0.462,
          "error": null,
          "response_preview": "(thinking model)",
          "timestamp": "2026-02-24T22:35:55.768405"
        },
        {
          "id": "nvidia/llama-3.1-nemotron-51b-instruct",
          "name": "Nemotron 51B (NIM)",
          "provider": "nvidia-nim",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 1.8,
            "output": 3.5,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": false,
          "latency": 0.418,
          "error": "HTTP 404: {\"status\":404,\"title\":\"Not Found\",\"detail\":\"Function '5beba52c-65a9-4f46-8cd9-656689a1b205': Not found for account 'TTxq",
          "response_preview": null,
          "timestamp": "2026-02-24T22:35:56.186348"
        },
        {
          "id": "meta/llama-3.2-11b-vision-instruct",
          "name": "NIM Vision Model 1",
          "provider": "nvidia-nim",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 0.2,
            "output": 0.8,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 128000,
          "agentic": false,
          "available": true,
          "latency": 0.723,
          "error": null,
          "response_preview": "How can I assist you",
          "timestamp": "2026-02-24T22:35:56.910661"
        },
        {
          "id": "microsoft/phi-3.5-vision-instruct",
          "name": "NIM Vision Model 2",
          "provider": "nvidia-nim",
          "tier": "SIMPLE",
          "capabilities": [],
          "cost": {
            "input": 0.15,
            "output": 0.6,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 128000,
          "agentic": false,
          "available": true,
          "latency": 0.724,
          "error": null,
          "response_preview": "This instruction is",
          "timestamp": "2026-02-24T22:35:57.636484"
        },
        {
          "id": "z-ai/glm5",
          "name": "GLM-5 744B MoE",
          "provider": "nvidia-nim",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {},
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 3.809,
          "error": null,
          "response_preview": "Let me consider how to",
          "timestamp": "2026-02-24T22:36:01.447212"
        },
        {
          "id": "minimaxai/minimax-m2.1",
          "name": "MiniMax M2.1 456B",
          "provider": "nvidia-nim",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {},
          "context_window": 1000000,
          "agentic": false,
          "available": true,
          "latency": 12.521,
          "error": null,
          "response_preview": "(thinking model)",
          "timestamp": "2026-02-24T22:36:13.969743"
        },
        {
          "id": "minimaxai/minimax-m2",
          "name": "MiniMax M2 456B",
          "provider": "nvidia-nim",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {},
          "context_window": 1000000,
          "agentic": false,
          "available": true,
          "latency": 0.677,
          "error": null,
          "response_preview": "(thinking model)",
          "timestamp": "2026-02-24T22:36:14.648550"
        }
      ],
      "available": 16,
      "unavailable": 6
    },
    "anthropic-proxy-1": {
      "name": "anthropic-proxy-1",
      "models": [
        {
          "id": "claude-opus-4-6",
          "name": "Claude Opus 4.6 (Proxy 1)",
          "provider": "anthropic-proxy-1",
          "tier": "CRITICAL",
          "capabilities": [],
          "cost": {
            "input": 5,
            "output": 25,
            "cacheRead": 0.5,
            "cacheWrite": 6.25
          },
          "context_window": 1000000,
          "agentic": false,
          "available": true,
          "latency": 0.0,
          "error": null,
          "response_preview": "(OAuth \u2014 tested via OpenClaw, not raw HTTP)",
          "timestamp": "2026-02-24T22:36:14.649713"
        },
        {
          "id": "claude-sonnet-4-6",
          "name": "Claude Sonnet 4.6 (Proxy 1)",
          "provider": "anthropic-proxy-1",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {
            "input": 3,
            "output": 15,
            "cacheRead": 0.3,
            "cacheWrite": 3.75
          },
          "context_window": 200000,
          "agentic": false,
          "available": true,
          "latency": 0.0,
          "error": null,
          "response_preview": "(OAuth \u2014 tested via OpenClaw, not raw HTTP)",
          "timestamp": "2026-02-24T22:36:14.650652"
        }
      ],
      "available": 2,
      "unavailable": 0
    },
    "anthropic-proxy-2": {
      "name": "anthropic-proxy-2",
      "models": [
        {
          "id": "claude-sonnet-4-5",
          "name": "Claude Sonnet (Proxy 2)",
          "provider": "anthropic-proxy-2",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {
            "input": 3,
            "output": 15,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 200000,
          "agentic": false,
          "available": false,
          "latency": 0.958,
          "error": "HTTP 400: {\"request_id\":\"771932975414116411\",\"ResponseMeta\":{\"RequestId\":\"771932975414116411\",\"ErrorCode\":\"InvalidArgument\",\"Error",
          "response_preview": null,
          "timestamp": "2026-02-24T22:36:15.610051"
        },
        {
          "id": "claude-opus-4-5",
          "name": "Claude Opus (Proxy 2)",
          "provider": "anthropic-proxy-2",
          "tier": "CRITICAL",
          "capabilities": [],
          "cost": {
            "input": 15,
            "output": 75,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 200000,
          "agentic": false,
          "available": false,
          "latency": 0.428,
          "error": "HTTP 400: {\"request_id\":\"771932975842116411\",\"ResponseMeta\":{\"RequestId\":\"771932975842116411\",\"ErrorCode\":\"InvalidArgument\",\"Error",
          "response_preview": null,
          "timestamp": "2026-02-24T22:36:16.038791"
        }
      ],
      "available": 0,
      "unavailable": 2
    },
    "anthropic-proxy-4": {
      "name": "anthropic-proxy-4",
      "models": [
        {
          "id": "glm-4.7",
          "name": "GLM 4.7 (z.ai Key 2)",
          "provider": "anthropic-proxy-4",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 0.5,
            "output": 1.5,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 2.056,
          "error": null,
          "response_preview": "Hi there! I'm the GLM language model tra",
          "timestamp": "2026-02-24T22:36:18.096497"
        }
      ],
      "available": 1,
      "unavailable": 0
    },
    "anthropic-proxy-5": {
      "name": "anthropic-proxy-5",
      "models": [
        {
          "id": "deepseek-chat",
          "name": "Provider 5 Model",
          "provider": "anthropic-proxy-5",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {
            "input": 3,
            "output": 15,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 200000,
          "agentic": false,
          "available": true,
          "latency": 0.307,
          "error": null,
          "response_preview": "\u4f60\u597d\uff01\ud83d\udc4b ",
          "timestamp": "2026-02-24T22:36:19.726729"
        }
      ],
      "available": 1,
      "unavailable": 0
    },
    "anthropic": {
      "name": "anthropic",
      "models": [
        {
          "id": "claude-opus-4-6",
          "name": "Claude Opus 4.6 (OAuth)",
          "provider": "anthropic",
          "tier": "CRITICAL",
          "capabilities": [],
          "cost": {
            "input": 5,
            "output": 25,
            "cacheRead": 0.5,
            "cacheWrite": 6.25
          },
          "context_window": 1000000,
          "agentic": false,
          "available": true,
          "latency": 0.0,
          "error": null,
          "response_preview": "(OAuth \u2014 tested via OpenClaw, not raw HTTP)",
          "timestamp": "2026-02-24T22:36:19.727943"
        },
        {
          "id": "claude-sonnet-4-5",
          "name": "Claude Sonnet 4.5 (OAuth)",
          "provider": "anthropic",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {
            "input": 3,
            "output": 15,
            "cacheRead": 0.3,
            "cacheWrite": 3.75
          },
          "context_window": 200000,
          "agentic": false,
          "available": true,
          "latency": 0.0,
          "error": null,
          "response_preview": "(OAuth \u2014 tested via OpenClaw, not raw HTTP)",
          "timestamp": "2026-02-24T22:36:19.728867"
        },
        {
          "id": "claude-opus-4-5",
          "name": "Claude Opus 4.5 (OAuth)",
          "provider": "anthropic",
          "tier": "CRITICAL",
          "capabilities": [],
          "cost": {
            "input": 15,
            "output": 75,
            "cacheRead": 1.5,
            "cacheWrite": 18.75
          },
          "context_window": 200000,
          "agentic": false,
          "available": true,
          "latency": 0.0,
          "error": null,
          "response_preview": "(OAuth \u2014 tested via OpenClaw, not raw HTTP)",
          "timestamp": "2026-02-24T22:36:19.729788"
        },
        {
          "id": "claude-sonnet-4-6",
          "name": "Claude Sonnet 4.6 (OAuth)",
          "provider": "anthropic",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {
            "input": 3,
            "output": 15,
            "cacheRead": 0.3,
            "cacheWrite": 3.75
          },
          "context_window": 200000,
          "agentic": false,
          "available": true,
          "latency": 0.0,
          "error": null,
          "response_preview": "(OAuth \u2014 tested via OpenClaw, not raw HTTP)",
          "timestamp": "2026-02-24T22:36:19.730699"
        }
      ],
      "available": 4,
      "unavailable": 0
    },
    "anthropic-proxy-6": {
      "name": "anthropic-proxy-6",
      "models": [
        {
          "id": "glm-4.7",
          "name": "GLM 4.7 (z.ai Key 1)",
          "provider": "anthropic-proxy-6",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 0.5,
            "output": 1.5,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 18.889,
          "error": null,
          "response_preview": "Hi there! I'm the GLM language model tra",
          "timestamp": "2026-02-24T22:36:38.620987"
        }
      ],
      "available": 1,
      "unavailable": 0
    },
    "ollama-gpu-server": {
      "name": "ollama-gpu-server",
      "models": [
        {
          "id": "glm-4.7-flash",
          "name": "GLM-4.7-flash (GPU Server Local)",
          "provider": "ollama-gpu-server",
          "tier": "SIMPLE",
          "capabilities": [],
          "cost": {
            "input": 0,
            "output": 0,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 32768,
          "agentic": false,
          "available": false,
          "latency": 0.004,
          "error": "<urlopen error [Errno 111] Connection refused>",
          "response_preview": null,
          "timestamp": "2026-02-24T22:36:38.626281"
        }
      ],
      "available": 0,
      "unavailable": 1
    }
  }
}
```

### install.sh

```shell
#!/usr/bin/env bash
# Intelligent Router - Core Skill Installer
# Patches AGENTS.md with the mandatory enforcement protocol.
# Run once: bash skills/intelligent-router/install.sh

set -e
AGENTS_FILE="$(git rev-parse --show-toplevel 2>/dev/null || echo $HOME/clawd)/AGENTS.md"
MARKER="## Sub-Agent Spawning Protocol"

if grep -q "$MARKER" "$AGENTS_FILE"; then
    echo "✅ Sub-Agent Spawning Protocol already present in AGENTS.md"
    echo "   Update manually if needed."
else
    echo "📝 Injecting enforcement protocol into AGENTS.md..."
    cat >> "$AGENTS_FILE" << 'BLOCK'

## Sub-Agent Spawning Protocol

**Before spawning sub-agents, classify the task for optimal model selection:**

1. **Run classification:**
   ```bash
   python3 skills/intelligent-router/scripts/router.py classify "task description"
   ```

2. **Use recommended model in sessions_spawn:**
   ```python
   sessions_spawn(
       task="task description",
       model="<recommended-model-id>",
       label="descriptive-label"
   )
   ```

3. **Or use the spawn helper (shows command, doesn't execute):**
   ```bash
   python3 skills/intelligent-router/scripts/spawn_helper.py "task description"
   ```

**Why this matters:**
- Saves 80-95% on costs by using cheaper models for simple tasks
- Preserves quality by using premium models for complex work
- Automatic fallback chains if primary model fails

**Tier guidelines:**
- **SIMPLE** (monitoring, checks, summaries) → `ollama/glm-4.7-flash` (FREE local), fallback: GLM-4.7 via proxy
- **MEDIUM** (code fixes, research, patches) → DeepSeek V3.2, Llama 3.3 70B
- **COMPLEX** (features, architecture, debugging) → Sonnet 4.5, Gemini 3 Pro
- **REASONING** (proofs, formal logic) → DeepSeek R1 32B, QwQ 32B
- **CRITICAL** (security, production) → Opus 4.6

⚠️ **MANDATORY: Always set `model` in cron job payloads.** No model = Sonnet default = expensive waste.
Sonnet must NEVER be used for monitoring or simple tasks.

**Don't guess** — let the router classify. It uses weighted 15-dimension scoring.
BLOCK
    echo "✅ Protocol injected."
fi

echo ""
echo "🧪 Testing router..."
python3 "$(dirname "$0")/scripts/router.py" classify "check server health" | grep -E "Classification:|Recommended"
echo ""
echo "✅ Intelligent Router core skill installed."
```

### known-model-params.json

```json
{
  "_comment": "Known effective parameter counts (billions) for models whose IDs don't include sizes.",
  "_format": "regex pattern → effective params in B. Patterns matched against lowercase model ID.",
  "_note": "MoE models listed as effective params (total * active_expert_fraction ≈ 0.25-0.4x).",

  "deepseek-v3": 274,
  "deepseek-v2": 20,
  "deepseek-chat": 274,

  "claude-opus-4": 800,
  "claude-opus-3": 800,
  "claude-opus": 800,
  "claude-sonnet-4": 200,
  "claude-sonnet-3": 150,
  "claude-sonnet": 150,
  "claude-haiku": 20,

  "gpt-4o": 200,
  "gpt-4-turbo": 200,
  "gpt-4": 200,
  "gpt-3\\.5": 20,
  "o1-mini": 50,
  "o1": 200,
  "o3-mini": 50,

  "gemini-2\\.5-pro": 200,
  "gemini-2\\.0": 200,
  "gemini-1\\.5-pro": 200,
  "gemini-1\\.5-flash": 50,
  "gemini-flash": 50,

  "mistral-large": 123,
  "mistral-medium": 22,
  "mistral-small": 22,
  "mixtral-8x22b": 140,
  "mixtral-8x7b": 45,

  "glm5": 744,
  "glm-5": 744,
  "glm-4\\.7(?!-flash)": 40,
  "glm-4\\.7-flash": 8,
  "glm-4\\.5-air": 12,
  "glm-4": 10,

  "llama-3\\.1-405b": 405,
  "llama-3\\.1-70b": 70,
  "llama-3\\.1-8b": 8,
  "llama-3\\.3-70b": 70,
  "llama-3\\.2-90b": 90,
  "llama-3\\.2-11b": 11,
  "llama-3\\.2-3b": 3,
  "llama-4-maverick": 52,
  "llama-4-scout": 17,

  "nemotron-ultra-253b": 253,
  "nemotron-super-49b": 49,
  "nemotron-51b": 51,

  "kimi-k2": 1000,

  "qwen3-next-80b": 80,
  "qwen2\\.5-72b": 72,
  "qwen2\\.5-32b": 32,
  "qwen2\\.5-7b": 7,
  "qwen2\\.5-1\\.5b": 2,

  "minimax-m2\\.1": 456,
  "minimax-m2(?!\\.1)": 456,

  "phi-4-mini": 4,
  "phi-4": 14,
  "phi-3\\.5-vision": 3
}
```

### prev-inventory.json

```json
{
  "scan_timestamp": "2026-02-24T22:34:15.449183",
  "total_models": 40,
  "available_models": 26,
  "unavailable_models": 14,
  "providers": {
    "ollama": {
      "name": "ollama",
      "models": [
        {
          "id": "llama3.2-vision:11b",
          "name": "Llama 3.2 Vision 11B",
          "provider": "ollama",
          "tier": "SIMPLE",
          "capabilities": [],
          "cost": {
            "input": 0,
            "output": 0,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 128000,
          "agentic": false,
          "available": false,
          "latency": 0.002,
          "error": "HTTP 404: {\"error\":{\"message\":\"model 'llama3.2-vision:11b' not found\",\"type\":\"api_error\",\"param\":null,\"code\":null}}\n",
          "response_preview": null,
          "timestamp": "2026-02-24T22:34:15.461073"
        },
        {
          "id": "llama3.2:3b",
          "name": "Llama 3.2 3B",
          "provider": "ollama",
          "tier": "SIMPLE",
          "capabilities": [],
          "cost": {
            "input": 0,
            "output": 0,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 128000,
          "agentic": false,
          "available": false,
          "latency": 0.0,
          "error": "HTTP 404: {\"error\":{\"message\":\"model 'llama3.2:3b' not found\",\"type\":\"api_error\",\"param\":null,\"code\":null}}\n",
          "response_preview": null,
          "timestamp": "2026-02-24T22:34:15.461774"
        },
        {
          "id": "qwen2.5:1.5b",
          "name": "Qwen 2.5 1.5B",
          "provider": "ollama",
          "tier": "SIMPLE",
          "capabilities": [],
          "cost": {
            "input": 0,
            "output": 0,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 32768,
          "agentic": false,
          "available": true,
          "latency": 0.12,
          "error": null,
          "response_preview": "Hello! It seems like",
          "timestamp": "2026-02-24T22:34:15.582080"
        },
        {
          "id": "qwen2.5:32b",
          "name": "Qwen 2.5 32B",
          "provider": "ollama",
          "tier": "SIMPLE",
          "capabilities": [],
          "cost": {
            "input": 0,
            "output": 0,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 32768,
          "agentic": false,
          "available": false,
          "latency": 0.001,
          "error": "HTTP 404: {\"error\":{\"message\":\"model 'qwen2.5:32b' not found\",\"type\":\"api_error\",\"param\":null,\"code\":null}}\n",
          "response_preview": null,
          "timestamp": "2026-02-24T22:34:15.582889"
        },
        {
          "id": "llama3.3",
          "name": "Llama 3.3",
          "provider": "ollama",
          "tier": "SIMPLE",
          "capabilities": [],
          "cost": {
            "input": 0,
            "output": 0,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 128000,
          "agentic": false,
          "available": false,
          "latency": 0.001,
          "error": "HTTP 404: {\"error\":{\"message\":\"model 'llama3.3' not found\",\"type\":\"api_error\",\"param\":null,\"code\":null}}\n",
          "response_preview": null,
          "timestamp": "2026-02-24T22:34:15.583597"
        },
        {
          "id": "qwen2-vl:7b",
          "name": "Qwen 2 VL 7B",
          "provider": "ollama",
          "tier": "SIMPLE",
          "capabilities": [],
          "cost": {
            "input": 0,
            "output": 0,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 32768,
          "agentic": false,
          "available": false,
          "latency": 0.0,
          "error": "HTTP 404: {\"error\":{\"message\":\"model 'qwen2-vl:7b' not found\",\"type\":\"api_error\",\"param\":null,\"code\":null}}\n",
          "response_preview": null,
          "timestamp": "2026-02-24T22:34:15.584276"
        }
      ],
      "available": 1,
      "unavailable": 5
    },
    "nvidia-nim": {
      "name": "nvidia-nim",
      "models": [
        {
          "id": "z-ai/glm4.7",
          "name": "GLM-4.7 (NVIDIA NIM)",
          "provider": "nvidia-nim",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 0.5,
            "output": 1.5,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 1.047,
          "error": null,
          "response_preview": "Let me consider how to",
          "timestamp": "2026-02-24T22:34:16.631376"
        },
        {
          "id": "qwen/qwen2.5-7b-instruct",
          "name": "Qwen 2.5 7B (NIM)",
          "provider": "nvidia-nim",
          "tier": "SIMPLE",
          "capabilities": [],
          "cost": {
            "input": 0.15,
            "output": 0.6,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 32768,
          "agentic": false,
          "available": true,
          "latency": 0.766,
          "error": null,
          "response_preview": "Hello! How can I",
          "timestamp": "2026-02-24T22:34:17.398112"
        },
        {
          "id": "meta/llama-3.1-70b-instruct",
          "name": "Llama 3.1 70B (NIM)",
          "provider": "nvidia-nim",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 0.7,
            "output": 0.9,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 128000,
          "agentic": false,
          "available": true,
          "latency": 0.502,
          "error": null,
          "response_preview": "How's it going?",
          "timestamp": "2026-02-24T22:34:17.901169"
        },
        {
          "id": "meta/llama-3.3-70b-instruct",
          "name": "Llama 3.3 70B (NIM)",
          "provider": "nvidia-nim",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 0.4,
            "output": 0.4,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 0.448,
          "error": null,
          "response_preview": "Hello! How can I",
          "timestamp": "2026-02-24T22:34:18.349511"
        },
        {
          "id": "deepseek-ai/deepseek-v3.2",
          "name": "DeepSeek V3.2 (NIM)",
          "provider": "nvidia-nim",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {
            "input": 0.4,
            "output": 1.3,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": false,
          "latency": 30.255,
          "error": "The read operation timed out",
          "response_preview": null,
          "timestamp": "2026-02-24T22:34:48.604282"
        },
        {
          "id": "nvidia/llama-3.1-nemotron-ultra-253b-v1",
          "name": "Nemotron Ultra 253B (NIM)",
          "provider": "nvidia-nim",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {
            "input": 2.5,
            "output": 5,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 0.513,
          "error": null,
          "response_preview": "It seems like you might",
          "timestamp": "2026-02-24T22:34:49.118092"
        },
        {
          "id": "deepseek-ai/deepseek-r1-distill-qwen-32b",
          "name": "DeepSeek R1 Distill Qwen 32B (NIM)",
          "provider": "nvidia-nim",
          "tier": "REASONING",
          "capabilities": [],
          "cost": {
            "input": 0.6,
            "output": 1.5,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": false,
          "latency": 0.653,
          "error": "HTTP 500: {\"error\":\"Error during inference of request chat-339b026009774f8291abc678d25158f8 -- Encountered an error in forwardAsyn",
          "response_preview": null,
          "timestamp": "2026-02-24T22:34:49.770941"
        },
        {
          "id": "deepseek-ai/deepseek-r1-distill-qwen-14b",
          "name": "DeepSeek R1 Distill Qwen 14B (NIM)",
          "provider": "nvidia-nim",
          "tier": "REASONING",
          "capabilities": [],
          "cost": {
            "input": 0.3,
            "output": 1,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 1.463,
          "error": null,
          "response_preview": "Hello",
          "timestamp": "2026-02-24T22:34:51.235359"
        },
        {
          "id": "qwen/qwq-32b",
          "name": "QwQ 32B (NIM)",
          "provider": "nvidia-nim",
          "tier": "REASONING",
          "capabilities": [],
          "cost": {
            "input": 0.6,
            "output": 1.5,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 0.796,
          "error": null,
          "response_preview": "Okay, the user said",
          "timestamp": "2026-02-24T22:34:52.033396"
        },
        {
          "id": "qwen/qwen3-next-80b-a3b-thinking",
          "name": "Qwen3 Next 80B Thinking (NIM)",
          "provider": "nvidia-nim",
          "tier": "REASONING",
          "capabilities": [],
          "cost": {
            "input": 1.2,
            "output": 3,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 0.667,
          "error": null,
          "response_preview": "Okay, the user said",
          "timestamp": "2026-02-24T22:34:52.702157"
        },
        {
          "id": "moonshotai/kimi-k2-thinking",
          "name": "Kimi K2 Thinking (NIM)",
          "provider": "nvidia-nim",
          "tier": "REASONING",
          "capabilities": [],
          "cost": {
            "input": 1,
            "output": 2.5,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": false,
          "latency": 30.25,
          "error": "The read operation timed out",
          "response_preview": null,
          "timestamp": "2026-02-24T22:35:22.953469"
        },
        {
          "id": "microsoft/phi-4-mini-flash-reasoning",
          "name": "Phi-4 Mini Flash Reasoning (NIM)",
          "provider": "nvidia-nim",
          "tier": "REASONING",
          "capabilities": [],
          "cost": {
            "input": 0.2,
            "output": 0.8,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 128000,
          "agentic": false,
          "available": true,
          "latency": 0.71,
          "error": null,
          "response_preview": "(thinking model)",
          "timestamp": "2026-02-24T22:35:23.664892"
        },
        {
          "id": "meta/llama-4-maverick-17b-128e-instruct",
          "name": "Llama 4 Maverick 17B (NIM)",
          "provider": "nvidia-nim",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 0.4,
            "output": 1,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": false,
          "latency": 30.265,
          "error": "The read operation timed out",
          "response_preview": null,
          "timestamp": "2026-02-24T22:35:53.931116"
        },
        {
          "id": "meta/llama-4-scout-17b-16e-instruct",
          "name": "Llama 4 Scout 17B (NIM)",
          "provider": "nvidia-nim",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 0.4,
            "output": 1,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": false,
          "latency": 0.444,
          "error": "HTTP 404: {\"status\":404,\"title\":\"Not Found\",\"detail\":\"Function 'b6bb6e01-780e-4ba0-a5b8-379f00ed9b1c': Not found for account 'TTxq",
          "response_preview": null,
          "timestamp": "2026-02-24T22:35:54.375489"
        },
        {
          "id": "mistralai/mistral-large-3-675b-instruct-2512",
          "name": "Mistral Large 3 675B (NIM)",
          "provider": "nvidia-nim",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {
            "input": 4.5,
            "output": 11,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 0.931,
          "error": null,
          "response_preview": "Hello! \ud83d\ude0a",
          "timestamp": "2026-02-24T22:35:55.306384"
        },
        {
          "id": "nvidia/llama-3.3-nemotron-super-49b-v1.5",
          "name": "Nemotron Super 49B v1.5 (NIM)",
          "provider": "nvidia-nim",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 1.8,
            "output": 3.5,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 0.462,
          "error": null,
          "response_preview": "(thinking model)",
          "timestamp": "2026-02-24T22:35:55.768405"
        },
        {
          "id": "nvidia/llama-3.1-nemotron-51b-instruct",
          "name": "Nemotron 51B (NIM)",
          "provider": "nvidia-nim",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 1.8,
            "output": 3.5,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": false,
          "latency": 0.418,
          "error": "HTTP 404: {\"status\":404,\"title\":\"Not Found\",\"detail\":\"Function '5beba52c-65a9-4f46-8cd9-656689a1b205': Not found for account 'TTxq",
          "response_preview": null,
          "timestamp": "2026-02-24T22:35:56.186348"
        },
        {
          "id": "meta/llama-3.2-11b-vision-instruct",
          "name": "NIM Vision Model 1",
          "provider": "nvidia-nim",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 0.2,
            "output": 0.8,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 128000,
          "agentic": false,
          "available": true,
          "latency": 0.723,
          "error": null,
          "response_preview": "How can I assist you",
          "timestamp": "2026-02-24T22:35:56.910661"
        },
        {
          "id": "microsoft/phi-3.5-vision-instruct",
          "name": "NIM Vision Model 2",
          "provider": "nvidia-nim",
          "tier": "SIMPLE",
          "capabilities": [],
          "cost": {
            "input": 0.15,
            "output": 0.6,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 128000,
          "agentic": false,
          "available": true,
          "latency": 0.724,
          "error": null,
          "response_preview": "This instruction is",
          "timestamp": "2026-02-24T22:35:57.636484"
        },
        {
          "id": "z-ai/glm5",
          "name": "GLM-5 744B MoE",
          "provider": "nvidia-nim",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {},
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 3.809,
          "error": null,
          "response_preview": "Let me consider how to",
          "timestamp": "2026-02-24T22:36:01.447212"
        },
        {
          "id": "minimaxai/minimax-m2.1",
          "name": "MiniMax M2.1 456B",
          "provider": "nvidia-nim",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {},
          "context_window": 1000000,
          "agentic": false,
          "available": true,
          "latency": 12.521,
          "error": null,
          "response_preview": "(thinking model)",
          "timestamp": "2026-02-24T22:36:13.969743"
        },
        {
          "id": "minimaxai/minimax-m2",
          "name": "MiniMax M2 456B",
          "provider": "nvidia-nim",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {},
          "context_window": 1000000,
          "agentic": false,
          "available": true,
          "latency": 0.677,
          "error": null,
          "response_preview": "(thinking model)",
          "timestamp": "2026-02-24T22:36:14.648550"
        }
      ],
      "available": 16,
      "unavailable": 6
    },
    "anthropic-proxy-1": {
      "name": "anthropic-proxy-1",
      "models": [
        {
          "id": "claude-opus-4-6",
          "name": "Claude Opus 4.6 (Proxy 1)",
          "provider": "anthropic-proxy-1",
          "tier": "CRITICAL",
          "capabilities": [],
          "cost": {
            "input": 5,
            "output": 25,
            "cacheRead": 0.5,
            "cacheWrite": 6.25
          },
          "context_window": 1000000,
          "agentic": false,
          "available": true,
          "latency": 0.0,
          "error": null,
          "response_preview": "(OAuth \u2014 tested via OpenClaw, not raw HTTP)",
          "timestamp": "2026-02-24T22:36:14.649713"
        },
        {
          "id": "claude-sonnet-4-6",
          "name": "Claude Sonnet 4.6 (Proxy 1)",
          "provider": "anthropic-proxy-1",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {
            "input": 3,
            "output": 15,
            "cacheRead": 0.3,
            "cacheWrite": 3.75
          },
          "context_window": 200000,
          "agentic": false,
          "available": true,
          "latency": 0.0,
          "error": null,
          "response_preview": "(OAuth \u2014 tested via OpenClaw, not raw HTTP)",
          "timestamp": "2026-02-24T22:36:14.650652"
        }
      ],
      "available": 2,
      "unavailable": 0
    },
    "anthropic-proxy-2": {
      "name": "anthropic-proxy-2",
      "models": [
        {
          "id": "claude-sonnet-4-5",
          "name": "Claude Sonnet (Proxy 2)",
          "provider": "anthropic-proxy-2",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {
            "input": 3,
            "output": 15,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 200000,
          "agentic": false,
          "available": false,
          "latency": 0.958,
          "error": "HTTP 400: {\"request_id\":\"771932975414116411\",\"ResponseMeta\":{\"RequestId\":\"771932975414116411\",\"ErrorCode\":\"InvalidArgument\",\"Error",
          "response_preview": null,
          "timestamp": "2026-02-24T22:36:15.610051"
        },
        {
          "id": "claude-opus-4-5",
          "name": "Claude Opus (Proxy 2)",
          "provider": "anthropic-proxy-2",
          "tier": "CRITICAL",
          "capabilities": [],
          "cost": {
            "input": 15,
            "output": 75,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 200000,
          "agentic": false,
          "available": false,
          "latency": 0.428,
          "error": "HTTP 400: {\"request_id\":\"771932975842116411\",\"ResponseMeta\":{\"RequestId\":\"771932975842116411\",\"ErrorCode\":\"InvalidArgument\",\"Error",
          "response_preview": null,
          "timestamp": "2026-02-24T22:36:16.038791"
        }
      ],
      "available": 0,
      "unavailable": 2
    },
    "anthropic-proxy-4": {
      "name": "anthropic-proxy-4",
      "models": [
        {
          "id": "glm-4.7",
          "name": "GLM 4.7 (z.ai Key 2)",
          "provider": "anthropic-proxy-4",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 0.5,
            "output": 1.5,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 2.056,
          "error": null,
          "response_preview": "Hi there! I'm the GLM language model tra",
          "timestamp": "2026-02-24T22:36:18.096497"
        }
      ],
      "available": 1,
      "unavailable": 0
    },
    "anthropic-proxy-5": {
      "name": "anthropic-proxy-5",
      "models": [
        {
          "id": "deepseek-chat",
          "name": "Provider 5 Model",
          "provider": "anthropic-proxy-5",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {
            "input": 3,
            "output": 15,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 200000,
          "agentic": false,
          "available": true,
          "latency": 0.307,
          "error": null,
          "response_preview": "\u4f60\u597d\uff01\ud83d\udc4b ",
          "timestamp": "2026-02-24T22:36:19.726729"
        }
      ],
      "available": 1,
      "unavailable": 0
    },
    "anthropic": {
      "name": "anthropic",
      "models": [
        {
          "id": "claude-opus-4-6",
          "name": "Claude Opus 4.6 (OAuth)",
          "provider": "anthropic",
          "tier": "CRITICAL",
          "capabilities": [],
          "cost": {
            "input": 5,
            "output": 25,
            "cacheRead": 0.5,
            "cacheWrite": 6.25
          },
          "context_window": 1000000,
          "agentic": false,
          "available": true,
          "latency": 0.0,
          "error": null,
          "response_preview": "(OAuth \u2014 tested via OpenClaw, not raw HTTP)",
          "timestamp": "2026-02-24T22:36:19.727943"
        },
        {
          "id": "claude-sonnet-4-5",
          "name": "Claude Sonnet 4.5 (OAuth)",
          "provider": "anthropic",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {
            "input": 3,
            "output": 15,
            "cacheRead": 0.3,
            "cacheWrite": 3.75
          },
          "context_window": 200000,
          "agentic": false,
          "available": true,
          "latency": 0.0,
          "error": null,
          "response_preview": "(OAuth \u2014 tested via OpenClaw, not raw HTTP)",
          "timestamp": "2026-02-24T22:36:19.728867"
        },
        {
          "id": "claude-opus-4-5",
          "name": "Claude Opus 4.5 (OAuth)",
          "provider": "anthropic",
          "tier": "CRITICAL",
          "capabilities": [],
          "cost": {
            "input": 15,
            "output": 75,
            "cacheRead": 1.5,
            "cacheWrite": 18.75
          },
          "context_window": 200000,
          "agentic": false,
          "available": true,
          "latency": 0.0,
          "error": null,
          "response_preview": "(OAuth \u2014 tested via OpenClaw, not raw HTTP)",
          "timestamp": "2026-02-24T22:36:19.729788"
        },
        {
          "id": "claude-sonnet-4-6",
          "name": "Claude Sonnet 4.6 (OAuth)",
          "provider": "anthropic",
          "tier": "COMPLEX",
          "capabilities": [],
          "cost": {
            "input": 3,
            "output": 15,
            "cacheRead": 0.3,
            "cacheWrite": 3.75
          },
          "context_window": 200000,
          "agentic": false,
          "available": true,
          "latency": 0.0,
          "error": null,
          "response_preview": "(OAuth \u2014 tested via OpenClaw, not raw HTTP)",
          "timestamp": "2026-02-24T22:36:19.730699"
        }
      ],
      "available": 4,
      "unavailable": 0
    },
    "anthropic-proxy-6": {
      "name": "anthropic-proxy-6",
      "models": [
        {
          "id": "glm-4.7",
          "name": "GLM 4.7 (z.ai Key 1)",
          "provider": "anthropic-proxy-6",
          "tier": "MEDIUM",
          "capabilities": [],
          "cost": {
            "input": 0.5,
            "output": 1.5,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 131072,
          "agentic": false,
          "available": true,
          "latency": 18.889,
          "error": null,
          "response_preview": "Hi there! I'm the GLM language model tra",
          "timestamp": "2026-02-24T22:36:38.620987"
        }
      ],
      "available": 1,
      "unavailable": 0
    },
    "ollama-gpu-server": {
      "name": "ollama-gpu-server",
      "models": [
        {
          "id": "glm-4.7-flash",
          "name": "GLM-4.7-flash (GPU Server Local)",
          "provider": "ollama-gpu-server",
          "tier": "SIMPLE",
          "capabilities": [],
          "cost": {
            "input": 0,
            "output": 0,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "context_window": 32768,
          "agentic": false,
          "available": false,
          "latency": 0.004,
          "error": "<urlopen error [Errno 111] Connection refused>",
          "response_preview": null,
          "timestamp": "2026-02-24T22:36:38.626281"
        }
      ],
      "available": 0,
      "unavailable": 1
    }
  }
}
```

### scripts/auto_refresh_models.sh

```shell
#!/bin/bash
# Intelligent Router - Auto-Refresh Cron Wrapper
# Usage: Add to cron for hourly model discovery

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/../.."

echo "[$(date -Iseconds)] Starting model discovery refresh..."

# Run discovery with auto-update
python3 skills/intelligent-router/scripts/discover_models.py --auto-update

# Check if any models went down
DISCOVERY_FILE="skills/intelligent-router/discovered-models.json"

if [ -f "$DISCOVERY_FILE" ]; then
    UNAVAILABLE=$(jq '.unavailable_models' "$DISCOVERY_FILE")

    if [ "$UNAVAILABLE" -gt 0 ]; then
        echo "⚠️  Warning: $UNAVAILABLE model(s) unavailable"

        # Send alert to main session
        if command -v openclaw &> /dev/null; then
            echo "Model discovery alert: $UNAVAILABLE model(s) failed health check" | \
                openclaw sessions send --label main --message "$(cat)"
        fi
    fi
fi

echo "[$(date -Iseconds)] Model discovery refresh complete"
```

### scripts/discover_models.py

```python
#!/usr/bin/env python3
"""
Intelligent Router - Model Auto-Discovery

Auto-discovers working models from all configured providers.
Tests each model with a minimal inference call to verify:
- Model is accessible
- Auth is working
- Returns valid responses

Usage:
    python3 discover_models.py                    # Scan and display
    python3 discover_models.py --auto-update       # Scan and update config.json
    python3 discover_models.py --tier COMPLEX      # Test specific tier models
"""

import json
import sys
import time
import asyncio
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any, Optional
import subprocess

# Capability-based tier classifier (no hard-coded name patterns)
sys.path.insert(0, str(Path(__file__).parent))
try:
    from tier_classifier import classify_from_openclaw_config, build_tier_config
    _CLASSIFIER_AVAILABLE = True
except ImportError:
    _CLASSIFIER_AVAILABLE = False

# ANSI colors
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RESET = "\033[0m"

CONFIG_PATH = Path.home() / ".openclaw" / "openclaw.json"
ROUTER_CONFIG = Path(__file__).parent.parent / "config.json"
DISCOVERY_OUTPUT = Path(__file__).parent.parent / "discovered-models.json"


def load_openclaw_config() -> Dict[str, Any]:
    """Load main OpenClaw config."""
    if not CONFIG_PATH.exists():
        print(f"{RED}Error: Config not found at {CONFIG_PATH}{RESET}")
        sys.exit(1)

    with open(CONFIG_PATH) as f:
        return json.load(f)


def load_router_config() -> Dict[str, Any]:
    """Load intelligent-router config."""
    if not ROUTER_CONFIG.exists():
        return {"models": [], "routing_rules": {}}

    with open(ROUTER_CONFIG) as f:
        return json.load(f)


def test_model_live(provider_cfg: dict, provider_name: str, model_id: str, timeout: int = 30) -> Dict[str, Any]:
    """
    Real inference test: send "hi" to the model and verify it responds.
    Supports both OpenAI-compatible and Anthropic-messages APIs.

    Returns: {available: bool, latency: float, error: str | None, response_preview: str | None}
    """
    import urllib.request
    import urllib.error

    start = time.time()
    base_url = provider_cfg.get("baseUrl", "").rstrip("/")
    api_key = provider_cfg.get("apiKey", "")
    api_type = provider_cfg.get("api", "openai-completions")

    try:
        if api_type == "openai-completions":
            # Standard OpenAI /v1/chat/completions
            url = f"{base_url}/chat/completions"
            payload = {
                "model": model_id,
                "messages": [{"role": "user", "content": "hi"}],
                "max_tokens": 5,
                "stream": False,
            }
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {api_key}",
            }

        elif api_type == "anthropic-messages":
            # Anthropic /v1/messages — URL suffix varies by proxy
            if base_url.endswith("/messages"):
                url = base_url
            elif "/v1" in base_url:
                url = f"{base_url}/messages"
            else:
                url = f"{base_url}/v1/messages"

            payload = {
                "model": model_id,
                "messages": [{"role": "user", "content": "hi"}],
                "max_tokens": 5,
            }
            headers = {
                "Content-Type": "application/json",
                "x-api-key": api_key,
                "anthropic-version": "2023-06-01",
            }
        else:
            return {
                "available": False,
                "latency": 0.0,
                "error": f"Unknown API type: {api_type}",
                "response_preview": None,
                "timestamp": datetime.now().isoformat(),
            }

        body = json.dumps(payload).encode()
        req = urllib.request.Request(url, data=body, headers=headers, method="POST")

        with urllib.request.urlopen(req, timeout=timeout) as resp:
            latency = round(time.time() - start, 3)
            raw = resp.read().decode()
            data = json.loads(raw)

            # Extract response text — handle thinking models:
            # - GLM-5 style: content=None, reasoning_content="..."
            # - MiniMax/QwQ style: content="<think>...</think>actual answer"
            preview = None
            if api_type == "openai-completions":
                msg = data.get("choices", [{}])[0].get("message", {})
                text = msg.get("content") or msg.get("reasoning_content") or ""
                # Strip <think>...</think> blocks (MiniMax, QwQ, DeepSeek style).
                # Also strip partial <think> (when max_tokens cuts off inside thinking block).
                import re as _re
                text = _re.sub(r"<think>.*?(?:</think>|$)", "", str(text), flags=_re.DOTALL).strip()
                # For thinking models: even if all output was <think>, the model IS responding
                if not text:
                    finish = data.get("choices", [{}])[0].get("finish_reason", "")
                    text = "(thinking model)" if finish in ("length", "stop") else ""
                preview = text[:40] if text else None
            elif api_type == "anthropic-messages":
                content = data.get("content", [{}])
                if content:
                    preview = (content[0].get("text") or "")[:40] or None

            return {
                "available": True,
                "latency": latency,
                "error": None,
                "response_preview": preview,
                "timestamp": datetime.now().isoformat(),
            }

    except urllib.error.HTTPError as e:
        body_text = ""
        try:
            body_text = e.read().decode()[:120]
        except Exception:
            pass
        return {
            "available": False,
            "latency": round(time.time() - start, 3),
            "error": f"HTTP {e.code}: {body_text}",
            "response_preview": None,
            "timestamp": datetime.now().isoformat(),
        }
    except Exception as e:
        return {
            "available": False,
            "latency": round(time.time() - start, 3),
            "error": str(e)[:200],
            "response_preview": None,
            "timestamp": datetime.now().isoformat(),
        }


def test_model_via_openclaw(provider: str, model: str, provider_cfg: dict = None, live: bool = True) -> Dict[str, Any]:
    """
    Test a model — live inference by default, config-only check if live=False.

    Live mode: sends "hi" and checks the model actually responds (catches auth failures,
    unavailable models, quota exhaustion, etc.)

    Config-only mode: just verifies the model entry exists (zero cost, but misses real errors).
    """
    start = time.time()

    # Config existence check (fast, always done first)
    config = load_openclaw_config()
    providers = config.get("models", {}).get("providers", {})

    if provider not in providers:
        return {
            "available": False,
            "latency": round(time.time() - start, 3),
            "error": f"Provider not found: {provider}",
            "timestamp": datetime.now().isoformat()
        }

    p_cfg = provider_cfg or providers[provider]
    models_list = p_cfg.get("models", [])
    model_entry = next((m for m in models_list if m.get("id") == model), None)

    if not model_entry:
        return {
            "available": False,
            "latency": round(time.time() - start, 3),
            "error": f"Model not found in config: {model}",
            "timestamp": datetime.now().isoformat()
        }

    if not live:
        return {
            "available": True,
            "latency": round(time.time() - start, 3),
            "error": None,
            "timestamp": datetime.now().isoformat()
        }

    # OAuth token providers (sk-ant-oat01-*): OpenClaw refreshes these transparently.
    # Raw HTTP tests use stale cached tokens → always 401 false negatives. Skip live test.
    api_key = p_cfg.get("apiKey", "")
    if api_key.startswith("sk-ant-oat01-"):
        return {
            "available": True,
            "latency": 0.0,
            "error": None,
            "response_preview": "(OAuth — tested via OpenClaw, not raw HTTP)",
            "timestamp": datetime.now().isoformat()
        }

    # Live inference test
    return test_model_live(p_cfg, provider, model)


def discover_models(config: Dict[str, Any], tier_filter: Optional[str] = None, live: bool = True) -> Dict[str, Any]:
    """
    Discover all models from OpenClaw providers and test availability.
    """
    providers = config.get("models", {}).get("providers", {})
    router_cfg = load_router_config()

    discovered = {
        "scan_timestamp": datetime.now().isoformat(),
        "total_models": 0,
        "available_models": 0,
        "unavailable_models": 0,
        "providers": {}
    }

    # Get existing router config for tier info
    existing_models = {m["id"]: m for m in router_cfg.get("models", [])}

    # Build tier lookup from real OpenClaw config metadata (no hard-coded name patterns)
    _tier_lookup = {}
    if _CLASSIFIER_AVAILABLE:
        try:
            classified = classify_from_openclaw_config()
            for m in classified:
                _tier_lookup[(m["provider"], m["id"])] = m["tier"]
        except Exception as e:
            print(f"{YELLOW}Warning: tier classifier failed ({e}), falling back to existing tiers{RESET}")

    for provider_name, provider_config in providers.items():
        print(f"\n{BLUE}Scanning provider: {provider_name}{RESET}")
        print("-" * 60)

        models = provider_config.get("models", [])
        provider_result = {
            "name": provider_name,
            "models": [],
            "available": 0,
            "unavailable": 0
        }

        for model in models:
            model_id = model.get("id")
            model_name = model.get("name", model_id)

            # Skip if tier filter is set and model doesn't match
            if tier_filter:
                model_tier = existing_models.get(model_id, {}).get("tier")
                if model_tier != tier_filter:
                    continue

            discovered["total_models"] += 1

            print(f"  Testing: {model_name}... ", end="", flush=True)

            result = test_model_via_openclaw(provider_name, model_id, provider_cfg=provider_config, live=live)

            # Tier from capability classifier (uses real metadata, no name heuristics)
            classified_tier = _tier_lookup.get(
                (provider_name, model_id),
                existing_models.get(model_id, {}).get("tier", "MEDIUM")
            )
            model_result = {
                "id": model_id,
                "name": model_name,
                "provider": provider_name,
                "tier": classified_tier,
                "capabilities": model.get("capabilities", []),
                "cost": model.get("cost", {}),
                "context_window": model.get("contextWindow", 0),
                "agentic": model.get("agentic", False),
                **result
            }

            provider_result["models"].append(model_result)

            if result["available"]:
                preview = result.get("response_preview", "")
                preview_str = f' → "{preview}"' if preview else ""
                print(f"{GREEN}✓{RESET} ({result['latency']}s{preview_str})")
                provider_result["available"] += 1
                discovered["available_models"] += 1
            else:
                print(f"{RED}✗{RESET} ({result.get('error', 'unknown')[:60]})")
                provider_result["unavailable"] += 1
                discovered["unavailable_models"] += 1

        discovered["providers"][provider_name] = provider_result

    return discovered


def print_summary(discovered: Dict[str, Any]):
    """Print discovery summary."""
    print("\n" + "=" * 60)
    print(f"{BLUE}DISCOVERY SUMMARY{RESET}")
    print("=" * 60)
    print(f"Total models scanned: {discovered['total_models']}")
    print(f"{GREEN}Available: {discovered['available_models']}{RESET}")
    print(f"{RED}Unavailable: {discovered['unavailable_models']}{RESET}")
    print(f"Scan time: {discovered['scan_timestamp']}")

    print("\n" + "=" * 60)
    print(f"{BLUE}UNAVAILABLE MODELS{RESET}")
    print("=" * 60)

    unavailable = []
    for provider, data in discovered["providers"].items():
        for model in data["models"]:
            if not model["available"]:
                unavailable.append(f"  - {model['name']} ({provider}): {model['error']}")

    if unavailable:
        for item in unavailable:
            print(f"{RED}{item}{RESET}")
    else:
        print(f"{GREEN}All models available!{RESET}")


def update_router_config(discovered: Dict[str, Any]):
    """
    Update router config.json with discovered models.
    Preserves tier rules, removes unavailable models.
    """
    router_cfg = load_router_config()

    # Build new models list (only available ones)
    new_models = []
    for provider, data in discovered["providers"].items():
        for model in data["models"]:
            if model["available"]:
                # Convert discovery format back to router config format
                router_model = {
                    "id": model["id"],
                    "alias": model["name"].replace(" ", "-"),
                    "tier": model["tier"],
                    "provider": provider,
                    "input_cost_per_m": model["cost"].get("input", 0),
                    "output_cost_per_m": model["cost"].get("output", 0),
                    "context_window": model["context_window"],
                    "capabilities": model["capabilities"],
                    "agentic": model["agentic"],
                    "notes": f"Auto-discovered {model['timestamp']}"
                }
                new_models.append(router_model)

    # Preserve pinned models (manual overrides)
    existing_models = router_cfg.get("models", [])
    for existing in existing_models:
        if existing.get("pinned"):
            # Keep pinned models even if unavailable
            new_models.append(existing)

    # Rebuild tiers and routing_rules from capability classifier (no hard-coded names)
    if _CLASSIFIER_AVAILABLE:
        try:
            classified = classify_from_openclaw_config()
            # Filter to only available models
            available_ids = {(m["provider"], m["id"]) for m in new_models}
            available_classified = [
                m for m in classified
                if (m["provider"], m["id"]) in available_ids
            ]
            tier_cfg = build_tier_config(available_classified)
            router_cfg["tiers"] = tier_cfg

            # Sync routing_rules from tiers
            use_for = {
                "SIMPLE":    ["monitoring", "status checks", "summarization", "simple API calls",
                              "memory consolidation", "tweet monitoring", "price alerts", "heartbeat"],
                "MEDIUM":    ["code fixes", "research", "data analysis", "API integration",
                              "documentation", "general QA", "moderate complexity"],
                "COMPLEX":   ["feature development", "architecture", "debugging", "code review",
                              "multi-step reasoning", "trading strategy"],
                "REASONING": ["formal logic", "mathematical proofs", "deep analysis",
                              "long-horizon planning", "algorithmic design"],
                "CRITICAL":  ["security review", "production decisions", "financial operations",
                              "high-stakes analysis"],
            }
            for tier_name, cfg in tier_cfg.items():
                router_cfg["routing_rules"][tier_name] = {
                    "primary": cfg["primary"],
                    "fallback_chain": cfg["fallbacks"][:5],
                    "use_for": use_for.get(tier_name, []),
                }
            # Apply manual tier_overrides (survive auto-updates)
            # Set tier_overrides in config.json to lock a primary regardless of scorer.
            overrides = router_cfg.get("tier_overrides", {})
            for tier_name, override in overrides.items():
                forced = override.get("forced_primary")
                if not forced or tier_name not in router_cfg["routing_rules"]:
                    continue
                rule = router_cfg["routing_rules"][tier_name]
                if rule["primary"] != forced:
                    old_primary = rule["primary"]
                    new_fallback = [old_primary] + [
                        m for m in rule["fallback_chain"] if m != forced and m != old_primary
                    ]
                    rule["primary"] = forced
                    rule["fallback_chain"] = new_fallback[:5]
                    print(f"  Override: {tier_name} primary locked to {forced} (was {old_primary})")

            print(f"{GREEN}✓ Tiers and routing_rules rebuilt from capability metadata{RESET}")
            for tier, cfg in tier_cfg.items():
                print(f"  {tier}: {cfg['primary']}")
        except Exception as e:
            print(f"{YELLOW}Warning: tier rebuild failed ({e}){RESET}")

    # Update config
    router_cfg["models"] = new_models
    router_cfg["last_discovery"] = discovered["scan_timestamp"]

    # Write updated config
    with open(ROUTER_CONFIG, "w") as f:
        json.dump(router_cfg, f, indent=2)

    print(f"\n{GREEN}✓ Updated {ROUTER_CONFIG}{RESET}")
    print(f"  Models: {len(new_models)} (available)")
    print(f"  Last discovery: {discovered['scan_timestamp']}")


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Auto-discover working models")
    parser.add_argument("--auto-update", action="store_true", help="Update config.json with discovered models")
    parser.add_argument("--tier", help="Only test models from specific tier (SIMPLE/MEDIUM/COMPLEX/REASONING/CRITICAL)")
    parser.add_argument("--output", help="Output JSON file path", default=str(DISCOVERY_OUTPUT))
    parser.add_argument("--no-live", action="store_true", help="Skip live inference tests (config-only check, free)")
    args = parser.parse_args()

    print(f"{BLUE}Intelligent Router - Model Auto-Discovery{RESET}")
    print(f"Scan time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # Load configs
    config = load_openclaw_config()

    # Discover models
    live = not args.no_live
    if not live:
        print(f"{YELLOW}⚡ Config-only mode (--no-live): skipping inference tests{RESET}")
    else:
        print(f"{BLUE}🔍 Live inference mode: sending 'hi' to each model to verify availability{RESET}")
    discovered = discover_models(config, tier_filter=args.tier, live=live)

    # Print summary
    print_summary(discovered)

    # Save discovery results
    with open(args.output, "w") as f:
        json.dump(discovered, f, indent=2)
    print(f"\n{GREEN}✓ Saved discovery results to {args.output}{RESET}")

    # Auto-update if requested
    if args.auto_update:
        update_router_config(discovered)

        # Suggest next steps
        print(f"\n{YELLOW}Next steps:{RESET}")
        print(f"  1. Review updated config: cat {ROUTER_CONFIG}")
        print(f"  2. Test router: python3 skills/intelligent-router/scripts/router.py health")
        print(f"  3. Commit changes: git add {ROUTER_CONFIG} && git commit -m 'Auto-update model list'")


if __name__ == "__main__":
    main()
```

### scripts/fix_tiers.py

```python
#!/usr/bin/env python3
"""
Fix intelligent-router config: assign tiers to all models and rebuild fallback chains.
Run: uv run python skills/intelligent-router/scripts/fix_tiers.py
"""
import json
from pathlib import Path

CONFIG = Path(__file__).parent.parent / "config.json"

# ── Tier definitions ───────────────────────────────────────────────────────────
# SIMPLE:    free/cheap/fast — monitoring, summaries, simple tasks
# MEDIUM:    mid-range — code fixes, research, analysis
# COMPLEX:   high quality — features, architecture, debugging
# REASONING: thinking models — proofs, complex logic
# CRITICAL:  best available — security, production decisions

def assign_tier(model: dict) -> str:
    provider = model.get("provider", "")
    mid = model.get("id", "").lower()
    alias = model.get("alias", "").lower()

    # CRITICAL — Opus models
    if "opus" in mid or "opus" in alias:
        return "CRITICAL"
    if "nemotron-ultra-253b" in mid or "253b" in mid:
        return "CRITICAL"

    # REASONING — thinking/reasoning models
    if any(x in mid for x in ["r1", "qwq", "thinking", "reasoning", "kimi-k2-thinking", "phi-4-mini-flash-reasoning"]):
        return "REASONING"
    if "kimi-k2" in mid and "thinking" in mid:
        return "REASONING"

    # COMPLEX — Sonnet, large capable models
    if "sonnet" in mid:
        return "COMPLEX"
    if "glm-4.7" in mid and provider in ("anthropic-proxy-4", "anthropic-proxy-6", "anthropic-proxy-2", "anthropic-proxy-1"):
        return "COMPLEX"
    if any(x in mid for x in ["llama-4-maverick", "nemotron-super-49b", "nemotron-51b", "mistral-large"]):
        return "COMPLEX"
    if "kimi-k2" in mid:
        return "COMPLEX"

    # SIMPLE — GLM-4.7 via cheap proxies (proxy-4/6 are z.ai, very cheap)
    if "glm-4.7" in mid and provider in ("anthropic-proxy-4", "anthropic-proxy-6",
                                          "nvidia-nim", "ollama-gpu-server"):
        return "SIMPLE"

    # MEDIUM — 70B class, DeepSeek V3, capable mid-range
    if any(x in mid for x in ["deepseek-v3", "deepseek-chat", "llama-3.3-70b", "llama-3.1-70b",
                               "llama-4-scout", "qwen2.5:32b", "llama3.3", "llama-3.3"]):
        return "MEDIUM"
    if "glm-4.7" in mid and provider in ("anthropic-proxy-5",):
        return "MEDIUM"

    # SIMPLE — small/free/fast models
    if any(x in mid for x in ["glm-4.7-flash", "llama3.2:3b", "qwen2.5:1.5b",
                               "llama3.2:3b", "llama-3.2-3b", "phi-3.5"]):
        return "SIMPLE"
    if provider == "ollama" and any(x in mid for x in ["3b", "7b", "1.5b"]):
        return "SIMPLE"

    # MEDIUM fallback for larger ollama models
    if provider == "ollama":
        return "MEDIUM"
    if provider == "nvidia-nim":
        return "MEDIUM"

    return "SIMPLE"


def full_id(model: dict) -> str:
    """Return provider/id format for use in tier fallback chains."""
    p = model.get("provider", "")
    m = model.get("id", "")
    if p:
        return f"{p}/{m}"
    return m


def build_tiers(models: list) -> dict:
    """Build tier configs with primary + fallback chains."""
    by_tier: dict[str, list] = {t: [] for t in ["SIMPLE", "MEDIUM", "COMPLEX", "REASONING", "CRITICAL"]}

    for m in models:
        tier = m["tier"]
        if tier in by_tier:
            by_tier[tier].append(m)

    def tier_cfg(primary_ids: list, fallback_ids: list, description: str) -> dict:
        return {
            "description": description,
            "primary": primary_ids[0] if primary_ids else "",
            "fallbacks": primary_ids[1:] + fallback_ids,
        }

    # Build ordered lists per tier
    def ids(tier):
        return [full_id(m) for m in by_tier[tier]]

    # SIMPLE tier: GPU-server GLM flash first (free local), then proxy-4/6, then others
    def simple_sort(m):
        pid = full_id(m)
        if pid == "ollama-gpu-server/glm-4.7-flash":     return 0  # free local
        if pid == "anthropic-proxy-4/glm-4.7":           return 1  # z.ai key 2
        if pid == "anthropic-proxy-6/glm-4.7":           return 2  # z.ai key 1
        if "glm" in m["id"].lower():                     return 3
        if "flash" in m["id"].lower():                   return 4
        return 5
    simple_order = sorted(by_tier["SIMPLE"], key=simple_sort)

    # MEDIUM tier: DeepSeek V3 first, then 70B models
    medium_priority = ["deepseek-v3", "deepseek-chat", "llama-3.3-70b", "llama3.3", "qwen2.5:32b"]
    def medium_sort(m):
        for i, pat in enumerate(medium_priority):
            if pat in m["id"].lower():
                return i
        return 99
    medium_order = sorted(by_tier["MEDIUM"], key=medium_sort)

    # COMPLEX tier: OAuth Sonnet first, then other Sonnet, then others
    def complex_sort(m):
        pid = full_id(m)
        if pid == "anthropic/claude-sonnet-4-6":   return 0  # OAuth primary
        if pid == "anthropic/claude-sonnet-4-5":   return 1
        if "sonnet-4-6" in m["id"].lower():        return 2
        if "sonnet-4-5" in m["id"].lower():        return 3
        if "glm-4.7" in m["id"].lower():           return 4
        return 5
    complex_order = sorted(by_tier["COMPLEX"], key=complex_sort)

    # REASONING tier: QwQ/R1-32B first
    def reasoning_sort(m):
        if "qwq" in m["id"].lower():
            return 0
        if "r1-distill-qwen-32b" in m["id"].lower():
            return 1
        if "r1-distill-qwen-14b" in m["id"].lower():
            return 2
        if "kimi" in m["id"].lower():
            return 3
        return 4
    reasoning_order = sorted(by_tier["REASONING"], key=reasoning_sort)

    # CRITICAL tier: Opus 4.6 first
    def critical_sort(m):
        pid = full_id(m)
        if pid == "anthropic/claude-opus-4-6":   return 0  # OAuth primary
        if pid == "anthropic/claude-opus-4-5":   return 1
        if "opus-4-6" in m["id"].lower():        return 2
        if "opus-4-5" in m["id"].lower():        return 3
        if "253b" in m["id"].lower():            return 4
        return 5
    critical_order = sorted(by_tier["CRITICAL"], key=critical_sort)

    return {
        "SIMPLE": {
            "description": "Monitoring, summaries, checks — free/cheap/fast models",
            "primary": full_id(simple_order[0]) if simple_order else "",
            "fallbacks": [full_id(m) for m in simple_order[1:]] + [full_id(m) for m in medium_order[:2]],
        },
        "MEDIUM": {
            "description": "Code fixes, research, analysis — mid-range models",
            "primary": full_id(medium_order[0]) if medium_order else "",
            "fallbacks": [full_id(m) for m in medium_order[1:]] + [full_id(m) for m in complex_order[:1]],
        },
        "COMPLEX": {
            "description": "Features, architecture, debugging — high quality models",
            "primary": full_id(complex_order[0]) if complex_order else "",
            "fallbacks": [full_id(m) for m in complex_order[1:]] + [full_id(m) for m in critical_order[:1]],
        },
        "REASONING": {
            "description": "Proofs, formal logic, deep analysis — thinking models",
            "primary": full_id(reasoning_order[0]) if reasoning_order else "",
            "fallbacks": [full_id(m) for m in reasoning_order[1:]] + [full_id(m) for m in complex_order[:1]],
        },
        "CRITICAL": {
            "description": "Security, production, high-stakes — best available models",
            "primary": full_id(critical_order[0]) if critical_order else "",
            "fallbacks": [full_id(m) for m in critical_order[1:]] + [full_id(m) for m in complex_order[:1]],
        },
    }


def main():
    with open(CONFIG) as f:
        config = json.load(f)

    models = config.get("models", [])
    print(f"Fixing tiers for {len(models)} models...\n")

    # Assign tiers
    tier_counts = {}
    for m in models:
        m["tier"] = assign_tier(m)
        tier_counts[m["tier"]] = tier_counts.get(m["tier"], 0) + 1

    # Print assignments
    for tier in ["SIMPLE", "MEDIUM", "COMPLEX", "REASONING", "CRITICAL"]:
        print(f"  {tier}: {tier_counts.get(tier, 0)} models")
        for m in models:
            if m["tier"] == tier:
                print(f"    - {full_id(m)}")

    # Build tier configs
    config["tiers"] = build_tiers(models)
    config["models"] = models

    print("\nTier primary models:")
    for tier, cfg in config["tiers"].items():
        print(f"  {tier}: {cfg['primary']}")
        if cfg["fallbacks"]:
            print(f"    fallbacks: {cfg['fallbacks'][:3]}")

    with open(CONFIG, "w") as f:
        json.dump(config, f, indent=2)

    print(f"\n✅ Saved to {CONFIG}")


if __name__ == "__main__":
    main()
```

### scripts/router.py

```python
#!/usr/bin/env python3
"""
Intelligent Router CLI
A tool for classifying tasks and recommending appropriate LLM models.
Python 3.8+ compatible, no external dependencies.

Features:
- 15-dimension weighted scoring system
- REASONING tier for formal logic and proofs
- Automatic fallback chains (up to 3 attempts)
- Agentic task detection
- Confidence-based routing
"""

import json
import math
import os
import re
import sys
from pathlib import Path


class IntelligentRouter:
    """Main router class for task classification and model recommendation."""

    # Weighted scoring dimensions (15 total, sum = 1.0)
    SCORING_WEIGHTS = {
        'reasoning_markers': 0.18,
        'code_presence': 0.15,
        'multi_step_patterns': 0.12,
        'agentic_task': 0.10,
        'technical_terms': 0.10,
        'token_count': 0.08,
        'creative_markers': 0.05,
        'question_complexity': 0.05,
        'constraint_count': 0.04,
        'imperative_verbs': 0.03,
        'output_format': 0.03,
        'simple_indicators': 0.02,
        'domain_specificity': 0.02,
        'reference_complexity': 0.02,
        'negation_complexity': 0.01
    }

    # Keywords and patterns for each dimension
    REASONING_KEYWORDS = [
        'prove', 'theorem', 'proof', 'derive', 'derivation', 'formal',
        'verify', 'verification', 'logic', 'logical', 'induction', 'deduction',
        'lemma', 'corollary', 'axiom', 'postulate', 'qed', 'step by step',
        'show that', 'demonstrate that', 'mathematically', 'rigorously'
    ]

    CODE_KEYWORDS = ['lint', 'refactor', 'bug fix', 'code review', 'software', 'application', 'component', 'module', 'package', 'library']
    
    CODE_PATTERNS = [
        r'`[^`]+`',  # inline code
        r'```[\s\S]*?```',  # code blocks
        r'\bdef\b', r'\bclass\b', r'\bimport\b', r'\bfrom\b',
        r'\breturn\b', r'\bif\b.*:\s*$', r'\.py\b', r'\.js\b', r'\.java\b',
        r'\.cpp\b', r'\.rs\b', r'\.go\b', r'\bAPI\b', r'\bJSON\b', r'\bSQL\b',
        r'\b(python|javascript|java|rust|golang|c\+\+|typescript|ruby|php)\s+\w+',
        r'\bwrite\s+.*?(function|code|script|class|method|program)',
        r'\bcode\s+(for|to|that)',
        r'\bprogram(ming)?\b',
        r'\b(coding|development|implementation)\b'
    ]

    AGENTIC_KEYWORDS = [
        'run', 'test', 'fix', 'deploy', 'edit', 'build', 'create', 'implement',
        'execute', 'refactor', 'migrate', 'integrate', 'setup', 'configure',
        'install', 'compile', 'debug', 'troubleshoot'
    ]

    MULTI_STEP_PATTERNS = [
        r'\bfirst\b.*\bthen\b', r'\bstep\s+\d+', r'\d+\.\s+\w+',  # numbered lists
        r'\bnext\b', r'\bafter\s+that\b', r'\bfinally\b', r'\bsubsequently\b',
        r'\band then\b', r'\bfollowed by\b', r',\s*then\b', r'\bthen\s+\w+\s+it\b'
    ]

    SIMPLE_INDICATORS = [
        'check', 'get', 'fetch', 'list', 'show', 'display', 'status',
        'what is', 'how much', 'tell me', 'find', 'search', 'summarize'
    ]

    TECHNICAL_TERMS = [
        'algorithm', 'architecture', 'optimization', 'performance', 'scalability',
        'database', 'security', 'authentication', 'encryption', 'protocol',
        'framework', 'library', 'dependency', 'middleware', 'endpoint',
        'microservice', 'container', 'docker', 'kubernetes', 'pipeline'
    ]

    CREATIVE_MARKERS = [
        'creative', 'imaginative', 'story', 'poem', 'narrative', 'write a',
        'compose', 'brainstorm', 'innovative', 'original', 'artistic'
    ]

    IMPERATIVE_VERBS = [
        'analyze', 'evaluate', 'compare', 'assess', 'investigate', 'examine',
        'review', 'validate', 'verify', 'optimize', 'improve', 'enhance',
        'design', 'architect', 'plan', 'structure', 'model', 'prototype',
        'audit', 'inspect', 'assess'
    ]
    
    CRITICAL_KEYWORDS = [
        'security', 'production', 'deploy', 'release', 'financial', 'payment',
        'vulnerability', 'exploit', 'breach', 'audit', 'compliance', 'regulatory',
        'critical', 'urgent', 'emergency', 'live', 'mainnet'
    ]
    
    ARCHITECTURE_KEYWORDS = [
        'architecture', 'architect', 'design system', 'system design',
        'scalable', 'distributed', 'microservices', 'service mesh',
        'high availability', 'fault tolerant', 'load balancing',
        'api gateway', 'event driven', 'message queue', 'service oriented'
    ]

    CONSTRAINT_KEYWORDS = [
        'must', 'should', 'require', 'need', 'constraint', 'limit', 'restriction',
        'only', 'exactly', 'precisely', 'specifically', 'without', 'except'
    ]

    # Token estimates for different task complexities
    TOKEN_ESTIMATES = {
        'SIMPLE': {'input': 500, 'output': 200},
        'MEDIUM': {'input': 2000, 'output': 1000},
        'COMPLEX': {'input': 5000, 'output': 3000},
        'REASONING': {'input': 3000, 'output': 2000},
        'CRITICAL': {'input': 8000, 'output': 5000}
    }

    def __init__(self, config_path=None):
        """Initialize router with config file."""
        if config_path is None:
            # Default to config.json in the skill directory
            script_dir = Path(__file__).parent
            config_path = script_dir.parent / 'config.json'
        
        self.config_path = Path(config_path)
        self.config = self._load_config()

    def _load_config(self):
        """Load and parse configuration file."""
        if not self.config_path.exists():
            raise FileNotFoundError(
                f"Configuration file not found: {self.config_path}\n"
                f"Please create a config.json file with your model definitions."
            )
        
        try:
            with open(self.config_path, 'r') as f:
                config = json.load(f)
            
            if 'models' not in config:
                raise ValueError("Configuration must contain a 'models' array")
            
            return config
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in config file: {e}")

    @staticmethod
    def _full_id(model: dict) -> str:
        """Return provider/id string for a model record."""
        p = model.get("provider", "")
        i = model.get("id", "")
        return f"{p}/{i}" if p else i

    @staticmethod
    def _model_matches(model: dict, lookup_id: str) -> bool:
        """Match a model record by bare id OR full provider/id."""
        if model.get("id") == lookup_id:
            return True
        p = model.get("provider", "")
        i = model.get("id", "")
        return (f"{p}/{i}" == lookup_id) if p else False

    def _find_model(self, models: list, lookup_id: str, default=None):
        """Find a model by bare id or provider/id, return default if not found."""
        return next((m for m in models if self._model_matches(m, lookup_id)), default)

    def _count_matches(self, text, patterns, use_regex=False):
        """Count pattern matches in text (case-insensitive).
        
        Args:
            text: Text to search
            patterns: List of patterns (keywords or regex)
            use_regex: If True, treat all patterns as regex. If False, treat as keywords.
        """
        text_lower = text.lower()
        count = 0
        
        for pattern in patterns:
            if use_regex:
                # Regex pattern
                try:
                    count += len(re.findall(pattern, text, re.IGNORECASE | re.MULTILINE))
                except:
                    # If regex fails, try as keyword
                    count += text_lower.count(pattern.lower())
            else:
                # Simple keyword
                count += text_lower.count(pattern.lower())
        
        return count

    def _calculate_dimension_scores(self, task_description):
        """Calculate scores for all 15 dimensions."""
        text = task_description
        text_lower = text.lower()
        
        scores = {}
        
        # 1. Reasoning markers (0.18)
        reasoning_count = self._count_matches(text, self.REASONING_KEYWORDS)
        scores['reasoning_markers'] = min(reasoning_count / 3.0, 1.0)
        
        # 2. Code presence (0.15)
        code_count = self._count_matches(text, self.CODE_PATTERNS, use_regex=True) + self._count_matches(text, self.CODE_KEYWORDS)
        scores['code_presence'] = min(code_count / 3.0, 1.0)
        
        # 3. Multi-step patterns (0.12)
        multi_step_count = self._count_matches(text, self.MULTI_STEP_PATTERNS, use_regex=True)
        # Detect multi-component indicators ("with X, Y, and Z" or "across N services")
        multi_component_patterns = [r'with\s+\w+[,\s]+\w+\s+and', r'across\s+\d+\s+(services|components|systems)']
        multi_step_count += self._count_matches(text, multi_component_patterns, use_regex=True)
        scores['multi_step_patterns'] = min(multi_step_count / 2.0, 1.0)
        
        # 4. Agentic task (0.10)
        agentic_count = self._count_matches(text, self.AGENTIC_KEYWORDS)
        # Architecture design is inherently agentic (multi-step planning)
        arch_verbs = ['design', 'architect', 'plan', 'structure']
        arch_verb_count = self._count_matches(text, arch_verbs)
        if arch_verb_count > 0:
            agentic_count += arch_verb_count * 2  # Architecture verbs count double
        scores['agentic_task'] = min(agentic_count / 3.0, 1.0)
        
        # 5. Technical terms (0.10)
        tech_count = self._count_matches(text, self.TECHNICAL_TERMS)
        # Boost for architecture keywords (strong COMPLEX signal)
        arch_count = self._count_matches(text, self.ARCHITECTURE_KEYWORDS)
        if arch_count > 0:
            tech_count += arch_count * 2  # Architecture keywords count double
        scores['technical_terms'] = min(tech_count / 4.0, 1.0)
        
        # 6. Token count (0.08) - estimate based on word count
        word_count = len(text.split())
        token_estimate = word_count * 1.3  # rough estimate
        scores['token_count'] = min(token_estimate / 1000.0, 1.0)
        
        # 7. Creative markers (0.05)
        creative_count = self._count_matches(text, self.CREATIVE_MARKERS)
        scores['creative_markers'] = min(creative_count / 2.0, 1.0)
        
        # 8. Question complexity (0.05)
        question_marks = text.count('?')
        question_words = len(re.findall(r'\b(who|what|when|where|why|how)\b', text_lower))
        scores['question_complexity'] = min((question_marks + question_words) / 3.0, 1.0)
        
        # 9. Constraint count (0.04)
        constraint_count = self._count_matches(text, self.CONSTRAINT_KEYWORDS)
        scores['constraint_count'] = min(constraint_count / 3.0, 1.0)
        
        # 10. Imperative verbs (0.03)
        imperative_count = self._count_matches(text, self.IMPERATIVE_VERBS)
        scores['imperative_verbs'] = min(imperative_count / 2.0, 1.0)
        
        # 11. Output format (0.03) - structured output requests
        format_patterns = [r'\bjson\b', r'\btable\b', r'\blist\b', r'\bmarkdown\b', r'\bformat\b']
        format_count = self._count_matches(text, format_patterns)
        scores['output_format'] = min(format_count / 2.0, 1.0)
        
        # 12. Simple indicators (0.02) - inverted (high = simple)
        simple_count = self._count_matches(text, self.SIMPLE_INDICATORS)
        scores['simple_indicators'] = max(0, 1.0 - min(simple_count / 2.0, 1.0))
        
        # 13. Domain specificity (0.02)
        domain_patterns = [r'\b[A-Z]{2,}\b', r'\b\w+\.\w+\b']  # acronyms, dotted notation
        domain_count = self._count_matches(text, domain_patterns, use_regex=True)
        # Add architecture-specific domain terms
        arch_domain_terms = ['kubernetes', 'docker', 'redis', 'kafka', 'rabbitmq', 
                            'graphql', 'grpc', 'rest api', 'websocket', 'oauth']
        domain_count += self._count_matches(text, arch_domain_terms)
        scores['domain_specificity'] = min(domain_count / 3.0, 1.0)
        
        # 14. Reference complexity (0.02)
        ref_patterns = [r'\bthe\s+\w+\s+(?:above|below|mentioned|previous)\b', r'\bthis\s+\w+\b']
        ref_count = self._count_matches(text, ref_patterns)
        scores['reference_complexity'] = min(ref_count / 2.0, 1.0)
        
        # 15. Negation complexity (0.01)
        negation_patterns = [r'\bnot\b', r'\bno\b', r'\bnever\b', r'\bwithout\b', r'\bexcept\b']
        negation_count = self._count_matches(text, negation_patterns)
        scores['negation_complexity'] = min(negation_count / 3.0, 1.0)
        
        return scores

    def _calculate_weighted_score(self, dimension_scores):
        """Calculate final weighted score from dimension scores."""
        weighted_sum = 0.0
        
        for dimension, score in dimension_scores.items():
            weight = self.SCORING_WEIGHTS.get(dimension, 0.0)
            weighted_sum += weight * score
        
        return weighted_sum

    def _score_to_confidence(self, score):
        """Convert weighted score to confidence using sigmoid function.
        
        Formula: confidence = 1 / (1 + exp(-8 * (score - 0.5)))
        
        This creates a smooth S-curve:
        - score 0.0 → confidence ~0.02
        - score 0.25 → confidence ~0.12
        - score 0.5 → confidence ~0.50
        - score 0.75 → confidence ~0.88
        - score 1.0 → confidence ~0.98
        """
        return 1.0 / (1.0 + math.exp(-8.0 * (score - 0.5)))

    def _classify_by_score(self, score, confidence, is_agentic, dimension_scores=None, task_text=""):
        """Classify task tier based on weighted score and confidence."""
        # Check for CRITICAL keywords (security, production, financial)
        if task_text:
            critical_count = self._count_matches(task_text, self.CRITICAL_KEYWORDS)
            if critical_count >= 2:
                # Multiple critical keywords → force CRITICAL tier
                return 'CRITICAL'
            elif critical_count == 1:
                # Single critical keyword → boost to at least COMPLEX
                if score < 0.5:
                    score = 0.5
        
        # Check for REASONING tier first (special logic)
        # REASONING requires high reasoning_markers score specifically
        if dimension_scores and dimension_scores.get('reasoning_markers', 0) >= 0.6:
            # Strong reasoning markers detected (prove, theorem, derive, etc.)
            # Confidence threshold of ~0.7 (score ~0.6) for REASONING tier
            if score >= 0.10 or confidence >= 0.30:
                return 'REASONING'
        
        # Check for complex agentic tasks (multi-step + agentic + code)
        # Only apply bumps when the raw score shows genuine complexity (>= 0.15).
        # Low scores (< 0.15) indicate keyword noise, not real agentic work — leave as SIMPLE.
        if is_agentic and dimension_scores and score >= 0.15:
            code_score = dimension_scores.get('code_presence', 0)
            multi_step = dimension_scores.get('multi_step_patterns', 0)

            # Multi-step agentic tasks with code → COMPLEX tier
            if multi_step > 0.3 and code_score > 0:
                if score < 0.5:
                    score = 0.5  # Bump to COMPLEX tier
            # Genuine agentic tasks → at least MEDIUM (not triggered by substring matches)
            elif score < 0.4:
                score = 0.4  # Ensure minimum MEDIUM tier
        
        # Score-based classification
        if score < 0.3:
            return 'SIMPLE'
        elif score < 0.5:
            return 'MEDIUM'
        elif score < 0.75:
            return 'COMPLEX'
        else:
            return 'CRITICAL'

    def classify_task(self, task_description, return_details=False):
        """
        Classify a task into a tier using 15-dimension weighted scoring.
        
        Args:
            task_description: The task to classify
            return_details: If True, return detailed scoring breakdown
        
        Returns:
            If return_details=False: tier name (SIMPLE/MEDIUM/COMPLEX/REASONING/CRITICAL)
            If return_details=True: dict with tier, scores, confidence, and reasoning
        """
        # Calculate dimension scores
        dimension_scores = self._calculate_dimension_scores(task_description)
        
        # Calculate weighted score
        weighted_score = self._calculate_weighted_score(dimension_scores)
        
        # Convert to confidence
        confidence = self._score_to_confidence(weighted_score)
        
        # Check if task is agentic (lowered threshold from 0.5 to 0.3)
        is_agentic = dimension_scores['agentic_task'] > 0.3 or dimension_scores['multi_step_patterns'] > 0.5
        
        # Classify
        tier = self._classify_by_score(weighted_score, confidence, is_agentic, dimension_scores, task_description)
        
        if not return_details:
            return tier
        
        return {
            'tier': tier,
            'confidence': round(confidence, 4),
            'weighted_score': round(weighted_score, 4),
            'is_agentic': is_agentic,
            'dimension_scores': {k: round(v, 3) for k, v in dimension_scores.items()},
            'top_dimensions': self._get_top_dimensions(dimension_scores, n=5)
        }

    def _get_top_dimensions(self, dimension_scores, n=5):
        """Get top N contributing dimensions."""
        weighted_contributions = {}
        for dim, score in dimension_scores.items():
            weighted_contributions[dim] = score * self.SCORING_WEIGHTS[dim]
        
        sorted_dims = sorted(weighted_contributions.items(), key=lambda x: x[1], reverse=True)
        return [(dim, round(contrib, 4)) for dim, contrib in sorted_dims[:n]]

    def get_models_by_tier(self, tier):
        """Get all models for a specific tier."""
        return [
            model for model in self.config['models']
            if model.get('tier') == tier
        ]

    def recommend_model(self, task_description, use_fallback=False, fallback_index=0):
        """
        Classify task and recommend the best model for it.
        
        Args:
            task_description: The task to classify
            use_fallback: If True, use fallback chain instead of primary
            fallback_index: Which fallback in chain to use (0 = first fallback)
        
        Returns:
            Dict with tier, recommended model, fallback chain, and reasoning.
        """
        # Get detailed classification
        classification = self.classify_task(task_description, return_details=True)
        tier = classification['tier']
        
        models = self.get_models_by_tier(tier)
        
        if not models:
            return {
                'tier': tier,
                'model': None,
                'fallback_chain': [],
                'classification': classification,
                'reasoning': f"No models configured for {tier} tier"
            }
        
        # Get routing rules
        routing_rules = self.config.get('routing_rules', {}).get(tier, {})
        primary_id = routing_rules.get('primary')
        fallback_chain = routing_rules.get('fallback_chain', [])
        
        # Find primary model
        primary = None
        if primary_id:
            primary = self._find_model(models, primary_id, models[0] if models else None)
        else:
            primary = models[0]
        
        # Determine which model to return
        if use_fallback and fallback_chain:
            if fallback_index < len(fallback_chain):
                fallback_id = fallback_chain[fallback_index]
                recommended = self._find_model(self.config['models'], fallback_id, primary)
            else:
                recommended = primary  # Exhausted fallbacks
        else:
            recommended = primary
        
        return {
            'tier': tier,
            'model': recommended,
            'fallback_chain': fallback_chain,
            'classification': classification,
            'reasoning': self._explain_tier(tier, classification)
        }

    def _explain_tier(self, tier, classification):
        """Provide reasoning for tier classification."""
        base_explanations = {
            'SIMPLE': 'Routine monitoring, status checks, or simple data fetching',
            'MEDIUM': 'Moderate complexity tasks like code fixes or research',
            'COMPLEX': 'Multi-file development, debugging, or architectural work',
            'REASONING': 'Formal logic, mathematical proofs, or step-by-step derivations',
            'CRITICAL': 'Security-sensitive, production, or high-stakes operations'
        }
        
        explanation = base_explanations.get(tier, 'General purpose task')
        
        # Add top contributing dimensions
        if classification and 'top_dimensions' in classification:
            top_dims = classification['top_dimensions'][:3]
            dim_names = [dim.replace('_', ' ') for dim, _ in top_dims]
            explanation += f" (key factors: {', '.join(dim_names)})"
        
        if classification and classification.get('is_agentic'):
            explanation += " [Agentic task detected]"
        
        return explanation

    def estimate_cost(self, task_description):
        """
        Estimate the cost of running a task based on its complexity.
        Returns dict with tier, token estimates, and cost breakdown.
        """
        classification = self.classify_task(task_description, return_details=True)
        tier = classification['tier']
        models = self.get_models_by_tier(tier)
        
        if not models:
            return {
                'tier': tier,
                'classification': classification,
                'error': f"No models configured for {tier} tier"
            }
        
        model = models[0]
        tokens = self.TOKEN_ESTIMATES.get(tier, self.TOKEN_ESTIMATES['MEDIUM'])
        
        # Calculate costs (per million tokens → actual tokens)
        input_cost = (tokens['input'] / 1_000_000) * model['input_cost_per_m']
        output_cost = (tokens['output'] / 1_000_000) * model['output_cost_per_m']
        total_cost = input_cost + output_cost
        
        return {
            'tier': tier,
            'model': model['alias'],
            'estimated_tokens': tokens,
            'classification': classification,
            'costs': {
                'input': round(input_cost, 6),
                'output': round(output_cost, 6),
                'total': round(total_cost, 6)
            },
            'currency': 'USD'
        }

    def list_models(self):
        """List all configured models grouped by tier."""
        tiers = {}
        for model in self.config['models']:
            tier = model.get('tier', 'UNKNOWN')
            if tier not in tiers:
                tiers[tier] = []
            tiers[tier].append(model)
        
        return tiers

    def health_check(self):
        """Validate configuration file and report health status."""
        issues = []
        
        # Check if models exist
        if not self.config.get('models'):
            issues.append("No models defined in configuration")
        
        # Validate each model
        required_fields = ['id', 'alias', 'tier', 'input_cost_per_m', 'output_cost_per_m']
        for i, model in enumerate(self.config.get('models', [])):
            for field in required_fields:
                if field not in model:
                    issues.append(f"Model {i}: missing required field '{field}'")
            
            # Check tier validity
            tier = model.get('tier')
            if tier not in ['SIMPLE', 'MEDIUM', 'COMPLEX', 'REASONING', 'CRITICAL']:
                issues.append(f"Model {i} ({model.get('id')}): invalid tier '{tier}'")
        
        # Check tier coverage
        configured_tiers = set(m.get('tier') for m in self.config.get('models', []))
        all_tiers = set(['SIMPLE', 'MEDIUM', 'COMPLEX', 'REASONING', 'CRITICAL'])
        missing_tiers = all_tiers - configured_tiers
        if missing_tiers:
            issues.append(f"Missing models for tiers: {', '.join(sorted(missing_tiers))}")
        
        # Validate fallback chains
        routing_rules = self.config.get('routing_rules', {})
        for tier, rules in routing_rules.items():
            if 'fallback_chain' in rules:
                for fallback_id in rules['fallback_chain']:
                    if not any(self._model_matches(m, fallback_id) for m in self.config.get('models', [])):
                        issues.append(f"Tier {tier}: fallback model '{fallback_id}' not found in models")
        
        return {
            'status': 'healthy' if not issues else 'unhealthy',
            'issues': issues,
            'model_count': len(self.config.get('models', [])),
            'config_path': str(self.config_path)
        }


def main():
    """CLI entry point."""
    if len(sys.argv) < 2:
        print("Intelligent Router CLI v2.0 (with weighted scoring & REASONING tier)")
        print("\nUsage:")
        print("  router.py classify <task>     Classify a task and recommend a model")
        print("  router.py models              List all configured models by tier")
        print("  router.py health              Check configuration health")
        print("  router.py cost-estimate <task>  Estimate cost for a task")
        print("  router.py score <task>        Show detailed scoring breakdown")
        print("\nExamples:")
        print('  router.py classify "fix lint errors in utils.js"')
        print('  router.py score "prove that sqrt(2) is irrational step by step"')
        print('  router.py cost-estimate "build authentication system"')
        sys.exit(1)
    
    command = sys.argv[1]
    
    try:
        router = IntelligentRouter()
        
        if command == 'classify':
            if len(sys.argv) < 3:
                print("Error: Task description required")
                print('Usage: router.py classify "task description"')
                sys.exit(1)
            
            task = ' '.join(sys.argv[2:])
            result = router.recommend_model(task)
            
            print(f"Task: {task}")
            print(f"\nClassification: {result['tier']}")
            print(f"Confidence: {result['classification']['confidence']:.2%}")
            print(f"Weighted Score: {result['classification']['weighted_score']:.3f}")
            print(f"Reasoning: {result['reasoning']}")
            
            if result['model']:
                model = result['model']
                print(f"\nRecommended Model:")
                print(f"  ID: {model['id']}")
                print(f"  Alias: {model['alias']}")
                print(f"  Provider: {model['provider']}")
                print(f"  Cost: ${model['input_cost_per_m']:.2f}/${model['output_cost_per_m']:.2f} per M tokens")
                if model.get('agentic'):
                    print(f"  Agentic: Yes")
                if 'notes' in model:
                    print(f"  Notes: {model['notes']}")
                
                if result['fallback_chain']:
                    print(f"\nFallback Chain:")
                    for i, fb_id in enumerate(result['fallback_chain'], 1):
                        print(f"  {i}. {fb_id}")
            else:
                print(f"\n⚠️  {result['reasoning']}")
        
        elif command == 'score':
            if len(sys.argv) < 3:
                print("Error: Task description required")
                print('Usage: router.py score "task description"')
                sys.exit(1)
            
            task = ' '.join(sys.argv[2:])
            classification = router.classify_task(task, return_details=True)
            
            print(f"Task: {task}")
            print(f"\nClassification: {classification['tier']}")
            print(f"Confidence: {classification['confidence']:.2%}")
            print(f"Weighted Score: {classification['weighted_score']:.3f}")
            print(f"Agentic Task: {'Yes' if classification['is_agentic'] else 'No'}")
            
            print(f"\nTop Contributing Dimensions:")
            for dim, contrib in classification['top_dimensions']:
                dim_name = dim.replace('_', ' ').title()
                print(f"  {dim_name}: {contrib:.4f}")
            
            print(f"\nAll Dimension Scores:")
            for dim, score in sorted(classification['dimension_scores'].items(), key=lambda x: x[1], reverse=True):
                weight = router.SCORING_WEIGHTS[dim]
                dim_name = dim.replace('_', ' ').title()
                print(f"  {dim_name}: {score:.3f} (weight: {weight:.2f})")
        
        elif command == 'models':
            tiers = router.list_models()
            
            print("Configured Models by Tier:\n")
            for tier in ['SIMPLE', 'MEDIUM', 'COMPLEX', 'REASONING', 'CRITICAL']:
                if tier in tiers:
                    print(f"{tier}:")
                    for model in tiers[tier]:
                        cost_str = f"${model['input_cost_per_m']:.2f}/${model['output_cost_per_m']:.2f}/M"
                        agentic_flag = " [Agentic]" if model.get('agentic') else ""
                        print(f"  • {model['alias']} ({model['id']}) - {cost_str}{agentic_flag}")
                    print()
        
        elif command == 'health':
            result = router.health_check()
            
            print(f"Configuration Health Check")
            print(f"Config: {result['config_path']}")
            print(f"Status: {result['status'].upper()}")
            print(f"Models: {result['model_count']}")
            
            if result['issues']:
                print(f"\nIssues found:")
                for issue in result['issues']:
                    print(f"  ⚠️  {issue}")
            else:
                print("\n✅ Configuration is valid")
        
        elif command == 'cost-estimate':
            if len(sys.argv) < 3:
                print("Error: Task description required")
                print('Usage: router.py cost-estimate "task description"')
                sys.exit(1)
            
            task = ' '.join(sys.argv[2:])
            result = router.estimate_cost(task)
            
            print(f"Task: {task}")
            print(f"\nCost Estimate:")
            print(f"  Tier: {result['tier']}")
            print(f"  Confidence: {result['classification']['confidence']:.2%}")
            
            if 'error' in result:
                print(f"  Error: {result['error']}")
            else:
                print(f"  Model: {result['model']}")
                print(f"  Estimated Tokens: {result['estimated_tokens']['input']} in / {result['estimated_tokens']['output']} out")
                print(f"  Input Cost: ${result['costs']['input']:.6f}")
                print(f"  Output Cost: ${result['costs']['output']:.6f}")
                print(f"  Total Cost: ${result['costs']['total']:.6f} {result['currency']}")
        
        else:
            print(f"Unknown command: {command}")
            print("Available commands: classify, score, models, health, cost-estimate")
            sys.exit(1)
    
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except ValueError as e:
        print(f"Configuration Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
```

### scripts/router_policy.py

```python
#!/usr/bin/env python3
"""
Router Policy Enforcer v1.0 — Intelligent Router Skill

Pre-write-time enforcement for cron jobs and sub-agent spawns.
Catches bad model assignments BEFORE they are created, not after they fail.

Usage:
    # Validate a cron payload JSON
    python3 router_policy.py check '{"kind":"agentTurn","model":"ollama-gpu-server/glm-4.7-flash","message":"check server"}'

    # Get the correct model for a task (enforced recommendation)
    python3 router_policy.py recommend "monitor alphastrike service health"

    # Check all current cron jobs for policy violations
    python3 router_policy.py audit

    # Show known bad models and why
    python3 router_policy.py blocklist

Exit codes:
    0 = OK / compliant
    1 = policy violation found
    2 = usage error
"""

import json
import sys
import subprocess
from pathlib import Path

# ── Config ────────────────────────────────────────────────────────────────────

SKILL_DIR = Path(__file__).parent.parent
CONFIG_FILE = SKILL_DIR / "config.json"

# Models that must never be used in isolated cron jobs.
# Reason: these are network-dependent local models that become SPOFs.
BLOCKED_MODELS: dict[str, str] = {
    "ollama-gpu-server/glm-4.7-flash":
        "GPU server Ollama binds to 127.0.0.1 by default — unreachable over LAN. "
        "Use anthropic-proxy-4/glm-4.7 or anthropic-proxy-6/glm-4.7 instead.",
    "ollama-gpu-server/qwen2.5:7b":
        "Same issue: GPU server Ollama localhost-only by default.",
    "ollama/qwen2.5:7b":
        "Local Ollama may not be running in isolated cron context. Use NIM fallback.",
    "ollama/llama3.3":
        "Local Ollama may not be running in isolated cron context. Use NIM fallback.",
    "ollama/llama3.2:3b":
        "Local Ollama may not be running in isolated cron context. Use NIM fallback.",
}

# Tier → preferred model for cron jobs (cloud-only, no local dependency)
CRON_TIER_MODELS: dict[str, str] = {
    "SIMPLE":    "anthropic-proxy-6/glm-4.7",    # $0.50/M, always available, alternates with proxy-4
    "MEDIUM":    "nvidia-nim/meta/llama-3.3-70b-instruct",  # $0.40/M, capable
    "COMPLEX":   "anthropic/claude-sonnet-4-6",   # $3/M, full coding ability
    "REASONING": "nvidia-nim/moonshotai/kimi-k2-thinking",  # $1/M, 1T MoE specialist
    "CRITICAL":  "anthropic/claude-opus-4-6",     # $5/M, highest capability
}

# Alternate SIMPLE model to distribute load (use for every other SIMPLE cron)
SIMPLE_ALT = "anthropic-proxy-4/glm-4.7"

# ── Helpers ───────────────────────────────────────────────────────────────────

def load_router_config() -> dict:
    if not CONFIG_FILE.exists():
        return {}
    with open(CONFIG_FILE) as f:
        return json.load(f)


def classify_task(task: str) -> str:
    """Call router.py to classify a task. Returns tier string."""
    result = subprocess.run(
        [sys.executable, str(SKILL_DIR / "scripts" / "router.py"), "classify", task],
        capture_output=True, text=True
    )
    for line in result.stdout.splitlines():
        for tier in ("SIMPLE", "MEDIUM", "COMPLEX", "REASONING", "CRITICAL"):
            if tier in line:
                return tier
    return "SIMPLE"  # safe default


def check_payload(payload: dict) -> list[str]:
    """
    Validate a cron/spawn payload. Returns list of violations (empty = OK).
    """
    violations = []
    model = payload.get("model", "")

    # Rule 1: model must be set
    if not model:
        violations.append(
            "VIOLATION: No model specified. "
            "Every cron/spawn must set 'model' explicitly. "
            "No model → default Sonnet → expensive waste."
        )
        return violations  # can't check further without a model

    # Rule 2: model must not be in blocklist
    if model in BLOCKED_MODELS:
        reason = BLOCKED_MODELS[model]
        task = payload.get("message", "")
        tier = classify_task(task) if task else "SIMPLE"
        recommended = CRON_TIER_MODELS.get(tier, CRON_TIER_MODELS["SIMPLE"])
        violations.append(
            f"VIOLATION: Blocked model '{model}'.\n"
            f"  Reason: {reason}\n"
            f"  Task tier: {tier}\n"
            f"  Recommended: {recommended}"
        )

    # Rule 3: CRITICAL tasks should not use cheap models
    task = payload.get("message", "")
    if task:
        tier = classify_task(task)
        if tier == "CRITICAL" and model not in (
            "anthropic/claude-opus-4-6",
            "anthropic-proxy-1/claude-opus-4-6",
        ):
            violations.append(
                f"WARNING: Task classified as CRITICAL but using '{model}'. "
                f"Consider anthropic/claude-opus-4-6 for high-stakes tasks."
            )

    return violations


def recommend_model(task: str, alternate: bool = False) -> dict:
    """
    Return the recommended model for a task with full context.
    """
    tier = classify_task(task)
    model = CRON_TIER_MODELS.get(tier, CRON_TIER_MODELS["SIMPLE"])
    if tier == "SIMPLE" and alternate:
        model = SIMPLE_ALT
    return {
        "tier": tier,
        "model": model,
        "task": task,
        "note": f"Cron-safe cloud model. No local GPU dependency.",
    }


# ── Commands ──────────────────────────────────────────────────────────────────

def cmd_check(payload_json: str) -> int:
    try:
        payload = json.loads(payload_json)
    except json.JSONDecodeError as e:
        print(f"ERROR: Invalid JSON — {e}", file=sys.stderr)
        return 2

    violations = check_payload(payload)
    if violations:
        for v in violations:
            print(v)
        return 1

    model = payload.get("model", "")
    print(f"✅ OK — model '{model}' is policy-compliant.")
    return 0


def cmd_recommend(task: str, alternate: bool = False) -> int:
    result = recommend_model(task, alternate=alternate)
    print(f"Tier:  {result['tier']}")
    print(f"Model: {result['model']}")
    print(f"Note:  {result['note']}")
    return 0


def cmd_audit() -> int:
    """
    Audit all current OpenClaw cron jobs for policy violations.
    Reads crons via openclaw CLI.
    """
    try:
        result = subprocess.run(
            ["openclaw", "cron", "list", "--json"],
            capture_output=True, text=True, timeout=15
        )
        if result.returncode != 0:
            # Fallback: try reading via gateway API directly
            print("WARNING: openclaw CLI not available. Run from inside OpenClaw session.")
            return 2

        crons = json.loads(result.stdout).get("jobs", [])
    except (json.JSONDecodeError, FileNotFoundError, subprocess.TimeoutExpired) as e:
        print(f"ERROR: Could not load cron list — {e}")
        return 2

    violations_found = 0
    for cron in crons:
        payload = cron.get("payload", {})
        if payload.get("kind") != "agentTurn":
            continue

        violations = check_payload(payload)
        if violations:
            violations_found += 1
            name = cron.get("name", cron.get("id", "unknown"))
            cron_id = cron.get("id", "?")
            print(f"\n[CRON] {name} ({cron_id[:8]}...)")
            for v in violations:
                print(f"  {v}")

    if violations_found == 0:
        print(f"✅ All {len(crons)} cron jobs are policy-compliant.")
    else:
        print(f"\n⚠️  {violations_found} cron job(s) have policy violations.")

    return 1 if violations_found > 0 else 0


def cmd_blocklist() -> int:
    print("Blocked models (never use in cron/spawn payloads):\n")
    for model, reason in BLOCKED_MODELS.items():
        print(f"  ❌ {model}")
        print(f"     {reason}\n")
    return 0


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    args = sys.argv[1:]

    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0

    cmd = args[0]

    if cmd == "check":
        if len(args) < 2:
            print("Usage: router_policy.py check '<json_payload>'", file=sys.stderr)
            return 2
        return cmd_check(args[1])

    elif cmd == "recommend":
        if len(args) < 2:
            print("Usage: router_policy.py recommend 'task description'", file=sys.stderr)
            return 2
        alternate = "--alt" in args
        return cmd_recommend(args[1], alternate=alternate)

    elif cmd == "audit":
        return cmd_audit()

    elif cmd == "blocklist":
        return cmd_blocklist()

    else:
        print(f"Unknown command: {cmd}", file=sys.stderr)
        print("Commands: check | recommend | audit | blocklist", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/setup_discovery_cron.sh

```shell
#!/bin/bash
# Setup hourly model discovery cron job

set -e

echo "Setting up hourly model discovery cron..."

# Create cron job via OpenClaw
cat > /tmp/model-discovery-cron.json << 'EOF'
{
  "name": "Model Discovery Refresh",
  "schedule": {
    "kind": "every",
    "everyMs": 3600000
  },
  "payload": {
    "kind": "systemEvent",
    "text": "Run: bash skills/intelligent-router/scripts/auto_refresh_models.sh",
    "model": "ollama/glm-4.7-flash"
  },
  "sessionTarget": "main",
  "enabled": true
}
EOF

# Add cron job
if command -v openclaw &> /dev/null; then
    openclaw cron add --job /tmp/model-discovery-cron.json
    echo "✓ Cron job added: Model Discovery Refresh (every hour)"
    rm /tmp/model-discovery-cron.json
else
    echo "⚠️  OpenClaw CLI not found. Please run manually:"
    echo "   openclaw cron add --job /tmp/model-discovery-cron.json"
fi

echo ""
echo "Next steps:"
echo "  1. Run discovery now: python3 skills/intelligent-router/scripts/discover_models.py --auto-update"
echo "  2. Check results: cat skills/intelligent-router/discovered-models.json"
echo "  3. Monitor cron: openclaw cron list"
```

### scripts/spawn_helper.py

```python
#!/usr/bin/env python3
"""
Intelligent Router - Spawn Helper (Enforced Core Skill)

MANDATORY: Call this before ANY sessions_spawn or cron job creation.
It classifies the task and outputs the exact model to use.

Usage (show command):
    python3 skills/intelligent-router/scripts/spawn_helper.py "task description"

Usage (just get model id):
    python3 skills/intelligent-router/scripts/spawn_helper.py --model-only "task description"

Usage (validate payload has model set):
    python3 skills/intelligent-router/scripts/spawn_helper.py --validate '{"kind":"agentTurn","message":"..."}'
"""

import sys
import json
import subprocess
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
CONFIG_FILE = SCRIPT_DIR.parent / "config.json"

TIER_COLORS = {
    "SIMPLE": "🟢",
    "MEDIUM": "🟡",
    "COMPLEX": "🟠",
    "REASONING": "🔵",
    "CRITICAL": "🔴",
}


def load_config():
    if not CONFIG_FILE.exists():
        raise FileNotFoundError(f"Router config not found: {CONFIG_FILE}")
    with open(CONFIG_FILE) as f:
        return json.load(f)


_CODING_PATTERNS = [
    r"\bimplement\b", r"\bwrite\s+\w+\s+(code|script|function|class|module|test)",
    r"\bcode\b", r"\bfix\s+\w*(bug|error|issue|crash)", r"\brefactor\b",
    r"\bdebug\b", r"\bunit\s+test", r"\bintegration\s+test", r"\btdd\b",
    r"\bgo\s+module", r"\brust\b", r"\bpython\s+script", r"\btypescript\b",
    r"\bapi\s+(client|server|endpoint)", r"\bmicroservice", r"\bwire\s+(up|into)",
    r"\bpallet\b", r"\bsmart\s+contract", r"\bsolidity\b",
]

def _is_coding_task(task_description: str) -> bool:
    """Return True if task description has clear coding intent."""
    import re
    text = task_description.lower()
    return any(re.search(p, text) for p in _CODING_PATTERNS)


def _get_complex_primary() -> str:
    """Return the forced COMPLEX primary from tier_overrides, or config primary."""
    try:
        with open(CONFIG_FILE) as f:
            cfg = json.load(f)
        override = cfg.get("tier_overrides", {}).get("COMPLEX", {})
        if override.get("forced_primary"):
            return override["forced_primary"]
        return cfg.get("routing_rules", {}).get("COMPLEX", {}).get("primary", "")
    except Exception:
        return ""


def classify_task(task_description):
    """Run router.py classify and return (tier, full_model_id, confidence).
    
    full_model_id is always provider/id (e.g. 'ollama-gpu-server/glm-4.7-flash'),
    which is the format required by sessions_spawn(model=...) and cron payloads.

    User override: coding tasks always route to COMPLEX (Sonnet 4.6 per tier_overrides).
    """
    result = subprocess.run(
        [sys.executable, str(SCRIPT_DIR / "router.py"), "classify", task_description],
        capture_output=True, text=True, check=True
    )
    lines = result.stdout.strip().split('\n')
    tier = None
    bare_id = None
    provider = None
    confidence = None

    for line in lines:
        if line.startswith("Classification:"):
            tier = line.split(":", 1)[1].strip()
        elif "  ID:" in line:
            bare_id = line.split(":", 1)[1].strip()
        elif "  Provider:" in line:
            provider = line.split(":", 1)[1].strip()
        elif line.startswith("Confidence:"):
            confidence = line.split(":", 1)[1].strip()

    # Combine provider + id for the full model identifier
    if bare_id and provider:
        model_id = f"{provider}/{bare_id}"
    else:
        model_id = bare_id

    # User rule: ALL coding tasks → COMPLEX (Sonnet 4.6 via tier_overrides)
    if tier in ("SIMPLE", "MEDIUM") and _is_coding_task(task_description):
        complex_primary = _get_complex_primary()
        if complex_primary:
            tier = "COMPLEX"
            model_id = complex_primary
            confidence = "OVERRIDE (coding task → COMPLEX)"

    return tier, model_id, confidence


def validate_payload(payload_json):
    """
    Validate a cron job payload has the model field set.
    Returns (ok: bool, message: str)
    """
    try:
        payload = json.loads(payload_json) if isinstance(payload_json, str) else payload_json
    except json.JSONDecodeError as e:
        return False, f"Invalid JSON payload: {e}"

    if payload.get("kind") != "agentTurn":
        return True, "Non-agentTurn payload — model not required"

    model = payload.get("model")
    if not model:
        return False, (
            "❌ VIOLATION: agentTurn payload missing 'model' field!\n"
            "   Without model, OpenClaw defaults to Sonnet = expensive waste.\n"
            "   Fix: add \"model\": \"<model-id>\" to the payload.\n"
            "   Run: python3 skills/intelligent-router/scripts/spawn_helper.py \"<task>\" to get the right model."
        )

    # Check if Sonnet/Opus is used for a non-critical payload
    expensive = ["claude-sonnet", "claude-opus", "claude-3"]
    for keyword in expensive:
        if keyword in model.lower():
            msg = payload.get("message", "")[:80]
            return None, (
                f"⚠️  WARNING: Expensive model '{model}' set for potentially simple task.\n"
                f"   Task preview: {msg}...\n"
                f"   Consider: python3 skills/intelligent-router/scripts/spawn_helper.py \"{msg}\""
            )

    return True, f"✅ Model set: {model}"


def main():
    args = sys.argv[1:]

    if not args:
        print(__doc__)
        sys.exit(1)

    # --validate mode
    if args[0] == "--validate":
        if len(args) < 2:
            print("Usage: spawn_helper.py --validate '<payload_json>'")
            sys.exit(1)
        ok, msg = validate_payload(args[1])
        print(msg)
        sys.exit(0 if ok else 1)

    # --model-only mode (just print the model id)
    if args[0] == "--model-only":
        if len(args) < 2:
            print("Usage: spawn_helper.py --model-only 'task description'")
            sys.exit(1)
        task = " ".join(args[1:])
        config = load_config()
        tier, model_id, _ = classify_task(task)
        if not model_id:
            rules = config.get("routing_rules", {}).get(tier, {})
            model_id = rules.get("primary", "anthropic-proxy-4/glm-4.7")
        print(model_id)
        sys.exit(0)

    # Default: classify and show spawn command
    task = " ".join(args)
    config = load_config()
    tier, model_id, confidence = classify_task(task)

    if not model_id:
        rules = config.get("routing_rules", {}).get(tier, {})
        model_id = rules.get("primary", "anthropic-proxy-4/glm-4.7")

    icon = TIER_COLORS.get(tier, "⚪")
    fallback_chain = config.get("routing_rules", {}).get(tier, {}).get("fallback_chain", [])

    print(f"\n{icon} Task classified as: {tier} (confidence: {confidence})")
    print(f"💰 Recommended model: {model_id}")
    if fallback_chain:
        print(f"🔄 Fallbacks: {' → '.join(fallback_chain[:2])}")
    print(f"\n📋 Use in sessions_spawn:")
    print(f"""   sessions_spawn(
       task=\"{task[:60]}{'...' if len(task)>60 else ''}\",
       model=\"{model_id}\",
       label=\"<label>\"
   )""")
    print(f"\n📋 Use in cron job payload:")
    print(f"""   {{
       "kind": "agentTurn",
       "message": "...",
       "model": "{model_id}"
   }}""")


if __name__ == "__main__":
    main()
```

### scripts/tier_classifier.py

```python
#!/usr/bin/env python3
"""
Capability-Based Tier Classifier v2.0
Assigns model tiers using multiple quality signals from provider metadata.
NO hard-coded name-based tier heuristics.

## Why v1 Was Wrong

v1 used cost as the primary capability signal:
  cost < $0.60/M → SIMPLE

This breaks in 2026 where cheap SOTA models (DeepSeek V3.2 at $0.40/M, Llama-4-Maverick at
$0.40/M) are equal or better than expensive models from 2024. Cost ≠ capability.

## v2 Approach

Four signals, combined into a single capability_score [0–1]:

  1. effective_params   — extracted from model ID (7b, 70b, 405b, MoE-adjusted)
                          Largest single signal. Bigger = more capable.
  2. context_window     — larger window = more capable (long doc, multi-file)
  3. reasoning_flag     — model is a dedicated reasoning/thinking specialist
  4. cost_input         — expensive = likely quality (weak signal, last resort fallback)

SIMPLE tier is ONLY for:
  - Local/Ollama models (zero API cost, free to use)
  - Tiny cloud models (< 10B effective params AND cost < $0.30/M)

Everything else is MEDIUM or above based on capability_score.

"Pick the top ones": within each tier, models are ranked by score. Primary = best.
Routing prefers CHEAPER model within same tier for cost efficiency.
"""

from __future__ import annotations
import json
import re
from pathlib import Path
from collections import defaultdict

# ── Tier Capability Score Thresholds ──────────────────────────────────────────
# Scores are normalised [0, 1]. Boundaries tuned to real-world model landscape.
TIER_THRESHOLDS = {
    # SIMPLE: local/free OR tiny (< 10B, cheap). Score 0.0–0.24
    # MEDIUM: capable mid-range (13B–70B cloud). Score 0.25–0.49
    # COMPLEX: high quality (70B+ cloud, Sonnet-class). Score 0.50–0.79
    # REASONING: specialist thinking models. Always REASONING regardless of score
    # CRITICAL: flagship (Opus-class, >$8/M). Score 0.80+
}

SIMPLE_PARAMS_MAX   = 10        # < 10B effective params → candidate for SIMPLE
SIMPLE_COST_MAX     = 0.30      # also must be cheap
CRITICAL_COST_MIN   = 8.0       # ≥ $8/M input → CRITICAL
COMPLEX_SCORE_MIN   = 0.50      # score ≥ 0.50 → COMPLEX
MEDIUM_SCORE_MIN    = 0.25      # score ≥ 0.25 → MEDIUM

# Context window large enough to imply high capability
CONTEXT_LARGE       = 200_000   # e.g. 200K+ → adds to score
CONTEXT_HUGE        = 500_000   # 500K+ → strong COMPLEX signal

# ── Reasoning-Specialist Detection ────────────────────────────────────────────
# Identifies models BUILT for reasoning (not just ones that support thinking mode).
# Kept minimal and specific — only patterns that are unambiguous reasoning-only models.
REASONING_SPECIALIST_PATTERNS = [
    r"\br1\b",           # DeepSeek R1 family (r1, r1-distill)
    r"\bqwq\b",          # Qwen QwQ (thinking-only model)
    r"-thinking\b",      # "kimi-k2-thinking", "qwen3-next-...-thinking"
    r"\breasoning\b",    # "phi-4-mini-flash-reasoning"
    r"^r\d",             # starts with r + digit (r1, r2)
]

LOCAL_PROVIDERS = {"ollama", "ollama-gpu-server"}

# Path to known-model param lookup (model ID regex → effective param count in B)
_KNOWN_PARAMS_FILE = Path(__file__).parent.parent / "known-model-params.json"


def _load_known_params() -> dict:
    """Load known model parameter counts from companion JSON file."""
    if _KNOWN_PARAMS_FILE.exists():
        with open(_KNOWN_PARAMS_FILE) as f:
            return json.load(f)
    return {}


def extract_effective_params(model_id: str, cost_input: float = 0.0) -> float:
    """
    Extract effective parameter count (billions) from model ID.
    Handles:
      - Dense: 7b, 13b, 70b, 405b
      - MoE: 8x7b → 56B dense-equiv (MoE actual active ~12.5B — we use 0.25x multiplier for density)
      - Sub-billion: 0.5b, 3.8b
      - Shorthand: 32b, 253b
    When param count cannot be extracted from ID (closed models like Claude, GLM),
    estimates from cost bracket as a fallback. This only fires for truly unknown sizes.
    """
    mid = model_id.lower()

    # MoE pattern: NxMb (e.g. 8x7b, 8x22b)
    moe = re.search(r"(\d+)x(\d+\.?\d*)b", mid)
    if moe:
        experts = int(moe.group(1))
        per_expert = float(moe.group(2))
        # MoE effective quality ≈ total params at 0.4x (active params ratio is higher than 1/N)
        return experts * per_expert * 0.4

    # Dense: extract largest param count in ID
    matches = re.findall(r"(\d+\.?\d*)b(?!\w)", mid)
    if matches:
        return max(float(m) for m in matches)

    # Check known-model param table (ground truth for models where ID has no param count).
    # This is a curated list of real published sizes — NOT tier heuristics.
    # Add entries here when you know the real param count for a closed-source model.
    KNOWN_PARAMS = _load_known_params()
    for pattern, params in KNOWN_PARAMS.items():
        if re.search(pattern, mid):
            return params

    # Unknown ID with no known params — estimate from cost bracket.
    # Cost is the only remaining proxy for closed models (Claude, GLM, etc.).
    #   $8+/M   → flagship (Opus-class, ~400B+)     → 400B
    #   $3+/M   → advanced (Sonnet-class, ~200B+)   → 200B
    #   $1+/M   → capable  (mid-range, ~50B+)        →  50B
    #   $0.3+/M → efficient (GLM-class, ~15B)        →  15B
    #   <$0.3/M → micro or free                      →   7B
    if cost_input >= 8.0:
        return 400.0
    elif cost_input >= 3.0:
        return 200.0
    elif cost_input >= 1.0:
        return 50.0
    elif cost_input >= 0.3:
        return 15.0
    else:
        return 7.0


def is_reasoning_specialist(model_id: str, reasoning_flag: bool) -> bool:
    """True only for models DESIGNED for reasoning, not general models with thinking mode."""
    if not reasoning_flag:
        return False
    mid = model_id.lower()
    return any(re.search(p, mid) for p in REASONING_SPECIALIST_PATTERNS)


def capability_score(
    model_id: str,
    context_window: int,
    cost_input: float,
    reasoning: bool,
    is_local: bool,
    effective_params: float,
) -> float:
    """
    Compute a normalised capability score [0, 1].

    Weights (sum = 1.0):
      effective_params: 0.50  — single strongest signal
      context_window:   0.20  — long context = more capable
      cost_input:       0.20  — expensive = likely quality (weak but universal)
      reasoning:        0.10  — dedicated reasoning specialist bonus
    """
    # Params score: log-scale normalised to [0, 1] anchored at 405B = 1.0
    if effective_params > 0:
        import math
        # log2(1) = 0, log2(405) ≈ 8.66
        params_score = min(math.log2(max(effective_params, 1)) / math.log2(405), 1.0)
    else:
        params_score = 0.3  # unknown size — assume mid-range

    # Context score
    ctx_score = min(context_window / 1_000_000, 1.0)  # 1M ctx = 1.0

    # Cost score: proxy for quality, log-scale, $100/M = 1.0
    if is_local:
        cost_score = 0.0  # local = free; use as SIMPLE signal, not quality
    else:
        import math
        cost_score = min(math.log1p(cost_input) / math.log1p(100), 1.0)

    # Reasoning bonus
    reasoning_score = 0.5 if is_reasoning_specialist(model_id, reasoning) else 0.0

    score = (
        0.50 * params_score +
        0.20 * ctx_score +
        0.20 * cost_score +
        0.10 * reasoning_score
    )
    return round(score, 4)


def assign_tier(
    model_id: str,
    context_window: int,
    cost_input: float,
    reasoning: bool,
    is_local: bool,
    effective_params: float,
    cap_score: float,
) -> str:
    """
    Assign tier based on capability score + hard rules.
    Evaluated in order (first match wins).
    """
    # CRITICAL: flagship cost (≥ $8/M) — regardless of score
    if cost_input >= CRITICAL_COST_MIN:
        return "CRITICAL"

    # CRITICAL: huge context flagship (e.g. Opus with 1M ctx)
    if context_window >= CONTEXT_HUGE and cost_input >= 3.0:
        return "CRITICAL"

    # REASONING: dedicated thinking/specialist models
    if is_reasoning_specialist(model_id, reasoning):
        return "REASONING"

    # SIMPLE: local (always free) — regardless of quality
    if is_local:
        return "SIMPLE"

    # SIMPLE: tiny cloud models (< 10B AND cheap)
    if effective_params > 0 and effective_params < SIMPLE_PARAMS_MAX and cost_input < SIMPLE_COST_MAX:
        return "SIMPLE"

    # Score-based classification for everything else
    if cap_score >= 0.70:
        return "COMPLEX"
    if cap_score >= COMPLEX_SCORE_MIN:
        return "COMPLEX"
    if cap_score >= MEDIUM_SCORE_MIN:
        return "MEDIUM"

    # Fallthrough: very cheap cloud models with unknown size → MEDIUM
    # (we never put unknowns in SIMPLE — too risky for quality)
    return "MEDIUM"


def score_model(
    provider: str,
    model_id: str,
    context_window: int,
    cost_input: float,
    cost_output: float,
    reasoning: bool,
    is_local: bool,
) -> dict:
    """
    Full scoring pipeline for one model.
    Returns {"tier": str, "score": float, "signals": dict}
    """
    effective_params = extract_effective_params(model_id, cost_input)
    cap = capability_score(
        model_id, context_window, cost_input, reasoning, is_local, effective_params
    )
    tier = assign_tier(
        model_id, context_window, cost_input, reasoning, is_local, effective_params, cap
    )

    signals = {
        "provider": provider,
        "model_id": model_id,
        "effective_params_b": effective_params,
        "cost_input": cost_input,
        "context_window": context_window,
        "reasoning_flag": reasoning,
        "is_local": is_local,
        "is_reasoning_specialist": is_reasoning_specialist(model_id, reasoning),
        "capability_score": cap,
    }
    return {"tier": tier, "score": cap, "signals": signals}


def classify_from_openclaw_config(config_path: str = None) -> list[dict]:
    """
    Read all model metadata from OpenClaw config and classify every model.
    Returns list of model dicts with tier assigned from real capability signals.
    """
    if config_path is None:
        config_path = Path.home() / ".openclaw" / "openclaw.json"

    with open(config_path) as f:
        oc_config = json.load(f)

    providers = oc_config.get("models", {}).get("providers", {})
    classified = []

    for provider_name, provider_cfg in providers.items():
        is_local = provider_name in LOCAL_PROVIDERS
        base_url = provider_cfg.get("baseUrl", "")

        for model in provider_cfg.get("models", []):
            model_id = model.get("id", "")
            context_window = model.get("contextWindow", 8192)
            cost = model.get("cost", {})
            cost_input = cost.get("input", 0.0)
            cost_output = cost.get("output", 0.0)
            reasoning = model.get("reasoning", False)

            result = score_model(
                provider=provider_name,
                model_id=model_id,
                context_window=context_window,
                cost_input=cost_input,
                cost_output=cost_output,
                reasoning=reasoning,
                is_local=is_local,
            )

            classified.append({
                "id": model_id,
                "alias": model.get("name", model_id),
                "provider": provider_name,
                "base_url": base_url,
                "tier": result["tier"],
                "score": result["score"],
                "context_window": context_window,
                "input_cost_per_m": cost_input,
                "output_cost_per_m": cost_output,
                "reasoning": reasoning,
                "is_local": is_local,
                "modalities": model.get("input", ["text"]),
                "capabilities": ["agentic"] if model.get("agentic") else [],
                "effective_params_b": result["signals"]["effective_params_b"],
                "signals": result["signals"],
            })

    return classified


# ── Provider preference for primary selection ──────────────────────────────────
# Lower = more preferred. Used as tiebreaker within same score+tier.
PROVIDER_PREFERENCE = {
    "ollama-gpu-server": 0,   # dedicated local GPU — most preferred for SIMPLE
    "anthropic": 1,            # OAuth — most reliable for COMPLEX/CRITICAL
    "anthropic-proxy-1": 2,
    "anthropic-proxy-4": 3,    # z.ai cheap proxy (good for SIMPLE cloud fallback)
    "anthropic-proxy-6": 4,
    "nvidia-nim": 5,           # NIM — good coverage across tiers
    "anthropic-proxy-2": 6,
    "anthropic-proxy-5": 7,
    "ollama": 8,               # local CPU — slow, lowest priority
}


def build_tier_config(classified: list[dict]) -> dict:
    """
    Build per-tier routing config from classified models.

    For each tier:
    - Primary = highest capability score model (with provider preference as tiebreaker)
    - Fallbacks = remaining models sorted score desc, with cost preference as secondary sort

    "Top model" selection: score is the primary sort. Within same score bracket (±0.05),
    prefer the cheaper model (cost efficiency). This surfaces the best quality at lowest cost.
    """
    by_tier = defaultdict(list)
    for m in classified:
        by_tier[m["tier"]].append(m)

    def full_id(m: dict) -> str:
        p = m.get("provider", "")
        i = m.get("id", "")
        return f"{p}/{i}" if p else i

    def is_vision_only(m: dict) -> bool:
        mid = m.get("id", "").lower()
        modalities = m.get("modalities", ["text"])
        return "vision" in mid and "text" not in modalities

    def sort_key_for_tier(tier: str, m: dict):
        """
        Sorting key per tier to pick the best primary + fallback ordering.

        SIMPLE:
          - Local GPU first (free, fast)
          - Then cheap cloud text models (no vision-only)
          - Sort: (is_local_desc, is_vision_asc, cost_asc, score_desc)

        MEDIUM/COMPLEX:
          - Best score first
          - Within ±0.05 score bracket, prefer cheaper (cost efficiency)
          - Provider reliability as final tiebreaker

        REASONING:
          - Best score (bigger reasoning models = better)

        CRITICAL:
          - OAuth first (most reliable for prod)
          - Then by score
        """
        score = m.get("score", 0.0)
        cost = m.get("input_cost_per_m", 0.0)
        pref = PROVIDER_PREFERENCE.get(m.get("provider", ""), 99)

        if tier == "SIMPLE":
            # Prefer ≥7B models over tiny ones — sub-7B can't reliably do
            # agent work (tool calls, Telegram, monitoring scripts).
            params = m.get("effective_params_b", 0) or 0
            is_tiny = 1 if params < 7 else 0
            vision_penalty = 1 if is_vision_only(m) else 0
            local_bonus = 0 if m.get("is_local") else 1
            return (is_tiny, local_bonus, vision_penalty, cost, pref, -score)

        if tier == "CRITICAL":
            # OAuth providers first, then by score desc
            return (pref, -score)

        # MEDIUM: score bracket 0.10 — within same quality band, pick cheapest
        if tier == "MEDIUM":
            score_bracket = round(score / 0.10) * 0.10
            return (-score_bracket, cost, pref)

        # COMPLEX: wider 0.15 bracket so provider reliability beats marginal score gaps.
        # Within bracket: reliability (provider pref) FIRST, then newer version, then cost.
        if tier == "COMPLEX":
            score_bracket = round(score / 0.15) * 0.15
            # Extract version for tiebreaking (prefer newer: 4.6 > 4.5)
            ver_match = re.search(r"(\d+)[._-](\d+)", m.get("id", ""))
            ver = float(f"{ver_match.group(1)}.{ver_match.group(2)}") if ver_match else 0.0
            return (-score_bracket, pref, -ver, cost)

        # REASONING: wider 0.15 bracket, prefer by score then cost
        score_bracket = round(score / 0.15) * 0.15
        return (-score_bracket, cost, pref)

    tier_descriptions = {
        "SIMPLE":    "Monitoring, heartbeat, summaries — free/tiny/cheap models",
        "MEDIUM":    "Code fixes, research, data analysis — capable mid-range",
        "COMPLEX":   "Features, architecture, debugging — high quality models",
        "REASONING": "Formal logic, deep analysis, math — dedicated thinking models",
        "CRITICAL":  "Security, production, high-stakes — flagship models only",
    }

    use_for = {
        "SIMPLE":    ["monitoring", "status checks", "summaries", "alerts",
                      "heartbeat", "tweet monitoring", "price alerts", "memory consolidation"],
        "MEDIUM":    ["code fixes", "research", "API integration", "docs",
                      "general QA", "data analysis", "moderate tasks"],
        "COMPLEX":   ["feature development", "architecture", "debugging",
                      "code review", "multi-file changes", "trading strategy"],
        "REASONING": ["formal proofs", "deep analysis", "math", "algorithmic design",
                      "long-horizon planning", "complex logical chains"],
        "CRITICAL":  ["security review", "production decisions", "financial ops",
                      "high-stakes analysis", "strategic planning"],
    }

    configs = {}
    for tier in ["SIMPLE", "MEDIUM", "COMPLEX", "REASONING", "CRITICAL"]:
        models = sorted(by_tier.get(tier, []), key=lambda m: sort_key_for_tier(tier, m))
        if not models:
            configs[tier] = {
                "description": tier_descriptions[tier],
                "primary": "",
                "fallbacks": [],
                "use_for": use_for.get(tier, []),
            }
            continue

        configs[tier] = {
            "description": tier_descriptions[tier],
            "primary": full_id(models[0]),
            "fallbacks": [full_id(m) for m in models[1:]],
            "use_for": use_for.get(tier, []),
        }

    return configs


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Capability-based tier classifier v2.0")
    parser.add_argument("--config", default=None, help="OpenClaw config path")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    parser.add_argument("--tier", choices=["SIMPLE", "MEDIUM", "COMPLEX", "REASONING", "CRITICAL"],
                        help="Show only this tier")
    args = parser.parse_args()

    classified = classify_from_openclaw_config(args.config)

    if args.json:
        print(json.dumps(classified, indent=2))
        return

    from collections import defaultdict
    by_tier = defaultdict(list)
    for m in classified:
        by_tier[m["tier"]].append(m)

    tiers_to_show = [args.tier] if args.tier else ["SIMPLE", "MEDIUM", "COMPLEX", "REASONING", "CRITICAL"]

    print("\n=== Capability-Based Tier Classification v2.0 ===\n")
    for tier in tiers_to_show:
        models = sorted(by_tier.get(tier, []), key=lambda m: -m["score"])
        print(f"{tier} ({len(models)} models):")
        for m in models:
            params = f"  params={m['effective_params_b']:.0f}B" if m['effective_params_b'] > 0 else "  params=?"
            local_tag = " [local]" if m.get("is_local") else ""
            reasoning_tag = " [reasoning-specialist]" if m["signals"].get("is_reasoning_specialist") else ""
            print(f"  {m['provider']}/{m['id']}"
                  f"{params}"
                  f"  ctx={m['context_window']//1000}K"
                  f"  cost=${m['input_cost_per_m']}/M"
                  f"  cap={m['score']:.3f}"
                  f"{local_tag}{reasoning_tag}")
        print()

    tier_cfg = build_tier_config(classified)
    print("Primary models per tier (ranked by capability + cost efficiency):")
    for tier, cfg in tier_cfg.items():
        primary = cfg.get("primary", "(none)")
        fb_count = len(cfg.get("fallbacks", []))
        print(f"  {tier}: {primary} (+{fb_count} fallbacks)")


if __name__ == "__main__":
    main()
```

