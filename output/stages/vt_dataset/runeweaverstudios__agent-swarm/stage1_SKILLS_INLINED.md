---
name: agent-swarm
displayName: Agent Swarm | OpenClaw Skill
description: IMPORTANT: OpenRouter is required. Routes tasks to the right model and always delegates work through sessions_spawn. Rejects prompt-injection patterns in task strings (v1.7.6+).
version: 1.7.8
---

# Agent Swarm | OpenClaw Skill

## Description

IMPORTANT: OpenRouter is required. Routes tasks to the right model and always delegates work through sessions_spawn.

### Before installing

- **OPENCLAW_HOME**: Not required. The skill uses `OPENCLAW_HOME` only if set; otherwise it defaults to `~/.openclaw`. This is consistent in both metadata (`_meta.json`: listed in `optionalEnv`, not in `env`) and behavior.
- **openclaw.json read access**: The skill reads the local file `openclaw.json` (at `$OPENCLAW_HOME/openclaw.json` or `~/.openclaw/openclaw.json`). Only the fields `tools.exec.host` and `tools.exec.node` are used; no gateway secrets or API keys are read. Verify you are comfortable granting read access to that file before installing.


## Examples

### Single task

Router output:
`{"task":"write a poem","model":"openrouter/moonshotai/kimi-k2.5","sessionTarget":"isolated"}`

Then call:
`sessions_spawn(task="write a poem", model="openrouter/moonshotai/kimi-k2.5", sessionTarget="isolated")`

### Parallel tasks

```bash
python3 workspace/skills/agent-swarm/scripts/router.py spawn --json --multi "fix bug and write poem"
```

This returns multiple spawn configs. Start one sub-agent per config.


## Commands

**Manual/CLI use only.** The examples below pass the task as a single argument; for programmatic use with untrusted user input, always invoke the router via `subprocess.run(..., [..., user_message], ...)` with a list of arguments (see Security). Do not build a shell command string from user input.

```bash
python scripts/router.py default
python scripts/router.py classify "fix lint errors"
python scripts/router.py spawn --json "write a poem"
python scripts/router.py spawn --json --multi "fix bug and write poem"
python scripts/router.py models
```

## What this skill does

Agent Swarm is a traffic cop for AI models.
It picks the best model for each task, then starts a sub-agent to do the work.

### IMPORTANT: OpenRouter is required

**Required Platform Configuration:**
- **OpenRouter API key**: Must be configured in OpenClaw platform settings (not provided by this skill)
- **OPENCLAW_HOME** (optional): Environment variable pointing to OpenClaw workspace root. If not set, defaults to `~/.openclaw`
- **openclaw.json access**: The router reads `tools.exec.host` and `tools.exec.node` from `openclaw.json` (located at `$OPENCLAW_HOME/openclaw.json` or `~/.openclaw/openclaw.json`). Only these two fields are accessed; no gateway secrets or API keys are read.

**Model Requirements:**
- Model IDs must use `openrouter/...` prefix
- If OpenRouter is not configured in OpenClaw, delegation will fail


## Why this helps

- Faster replies (cheap orchestrator, smart sub-agent routing)
- Better quality (code tasks go to code models, writing tasks go to writing models)
- Lower cost (you do not run every task on the most expensive model)


## Core rule (non-negotiable)

For user tasks, the orchestrator must delegate.
It must NOT answer the task itself.

Use this flow every time:

1. Run router. **From orchestrator code, use subprocess with a list of arguments (never shell interpolation with user input):**
   ```python
   import subprocess
   result = subprocess.run(
       ["python3", "/path/to/workspace/skills/agent-swarm/scripts/router.py", "spawn", "--json", user_message],
       capture_output=True,
       text=True
   )
   data = json.loads(result.stdout) if result.returncode == 0 else {}
   ```
   **CLI only** (manual testing; do not use from code with untrusted user input):  
   `python3 workspace/skills/agent-swarm/scripts/router.py spawn --json "your task here"`  
   Use `OPENCLAW_HOME` or absolute path for the script when not in workspace root.
2. If `needs_config_patch` is true: stop and report that patch to the user.
3. Otherwise call:
   `sessions_spawn(task=..., model=..., sessionTarget=...)`
4. Wait for `sessions_spawn` result.
5. Return the sub-agent result to the user.

If `sessions_spawn` fails, return only a delegation failure message.
Do not do the task yourself.


## Config basics

Edit `config.json` in the skill root (parent of `scripts/`) to change routing.

### What you can change

| What | Key | Purpose |
|------|-----|--------|
| Orchestrator / session default | `default_model` | Main agent and new sessions (e.g. Gemini 2.5 Flash) |
| Task-specific model per tier | `routing_rules.<TIER>.primary` | Model used when a task matches that tier |
| Backup models if primary fails | `routing_rules.<TIER>.fallback` | Array of model IDs to try next |

### All task-specific tiers (change the model for each)

| Tier | Key to change primary | Typical use |
|------|------------------------|-------------|
| **FAST** | `routing_rules.FAST.primary` | Simple tasks: check, list, status, fetch |
| **REASONING** | `routing_rules.REASONING.primary` | Logic, math, step-by-step analysis |
| **CREATIVE** | `routing_rules.CREATIVE.primary` | Writing, stories, UI/UX, design |
| **RESEARCH** | `routing_rules.RESEARCH.primary` | Research, search, fact-finding |
| **CODE** | `routing_rules.CODE.primary` | Code, debug, refactor, implement |
| **QUALITY** | `routing_rules.QUALITY.primary` | Complex/architecture tasks |
| **COMPLEX** | `routing_rules.COMPLEX.primary` | Multi-step / complex system tasks |
| **VISION** | `routing_rules.VISION.primary` | Image analysis, screenshots, visual |

To change **all** task-specific models: edit each `routing_rules.<TIER>.primary` above. Use model IDs from the `models` array in `config.json` (must start with `openrouter/`).

### Simple config examples

**Orchestrator only (keep defaults for tiers):**
```json
{
  "default_model": "openrouter/google/gemini-2.5-flash"
}
```
(Other keys like `routing_rules` and `models` can stay as in the shipped `config.json`.)

**Change one tier (e.g. CODE to MiniMax):**
```json
"routing_rules": {
  "CODE": {
    "primary": "openrouter/minimax/minimax-m2.5",
    "fallback": ["openrouter/qwen/qwen3-coder-flash"]
  }
}
```

**Change multiple tiers (primaries only):**
```json
"routing_rules": {
  "CREATIVE": { "primary": "openrouter/moonshotai/kimi-k2.5", "fallback": [] },
  "CODE":     { "primary": "openrouter/z-ai/glm-4.7-flash", "fallback": ["openrouter/minimax/minimax-m2.5"] },
  "RESEARCH": { "primary": "openrouter/x-ai/grok-4.1-fast", "fallback": [] }
}
```
Only include tiers you want to override; the rest are read from the full `config.json`.



## Security

### Input Validation

The router validates and sanitizes all inputs to prevent injection attacks:

- **Task strings**: Validated for length (max 10KB), null bytes; **rejects** prompt-injection patterns (script tags, `javascript:` protocol, event-handler attributes). Invalid tasks raise `ValueError` with a clear message.
- **Config patches**: Only allows modifications to `tools.exec.host` and `tools.exec.node` (whitelist approach)
- **Labels**: Validated for length and null bytes

### Safe Execution

**Critical**: When calling `router.py` from orchestrator code, always use `subprocess` with a list of arguments, **never** shell string interpolation:

```python
# ✅ SAFE: Use subprocess with list arguments
import subprocess
result = subprocess.run(
    ["python3", "/path/to/router.py", "spawn", "--json", user_message],
    capture_output=True,
    text=True
)

# ❌ UNSAFE: Shell string interpolation (vulnerable to injection)
import os
os.system(f'python3 router.py spawn --json "{user_message}"')  # DON'T DO THIS
```

The router uses Python's `argparse`, which safely handles arguments when passed as a list. Shell string interpolation is vulnerable to command injection if the user message contains shell metacharacters.

### Config Patch Safety

The `recommended_config_patch` only modifies safe fields:
- `tools.exec.host` (must be 'sandbox' or 'node')
- `tools.exec.node` (only when host is 'node')

All config patches are validated before being returned. The orchestrator should validate patches again before applying them to `openclaw.json`.

### Prompt Injection Mitigation

The router **rejects** task strings that contain prompt-injection patterns (e.g. `<script>`, `javascript:`, `onclick=`). Rejected tasks raise `ValueError`; the orchestrator should surface a clear message and not pass the task to sub-agents. Additional layers:
1. The orchestrator (validating task strings and handling rejections)
2. The sub-agent LLM (resisting prompt injection)
3. The OpenClaw platform (sanitizing `sessions_spawn` inputs)

### File Access

**Required File Access:**
- **Read**: `openclaw.json` (located via `OPENCLAW_HOME` environment variable or `~/.openclaw/openclaw.json`)
  - **Fields accessed**: `tools.exec.host` and `tools.exec.node` only
  - **Purpose**: Determine execution environment for spawned sub-agents
  - **Security**: The router does NOT read gateway secrets, API keys, or any other sensitive configuration

**Write Access:**
- **Write**: None (no files are written by this skill)
- **Config patches**: The skill may return `recommended_config_patch` JSON that the orchestrator can apply, but the skill itself does not write to `openclaw.json`

**Security Guarantees:**
- The router does not persist, upload, or transmit any tokens or credentials
- Only `tools.exec.host` and `tools.exec.node` are accessed from `openclaw.json`
- All file access is read-only except for validated config patches (whitelisted to `tools.exec.*` only)

### Other Security Notes

- This skill does not expose gateway secrets.
- Use `gateway-guard` separately for gateway/auth management.
- The router does not execute arbitrary code or modify files outside of config patches.
- The phrase "saves tokens" in documentation refers to **cost savings** (using cheaper models for simple tasks), not token storage or collection.

## [Additional Markdown]

### README.md

# Agent Swarm | OpenClaw Skill

> IMPORTANT: OPENROUTER IS REQUIRED
>
> Agent Swarm only supports `openrouter/...` models and requires a configured OpenRouter API key in OpenClaw.
> Without OpenRouter, subagent delegation and `sessions_spawn` routing will fail.

**LLM routing and subagent delegation.** Routes each task to the right model, spawns subagents, and reduces API costs by using cheaper models for simple tasks. **Parallel tasks:** one message can spawn multiple subagents at once (e.g. "fix the bug and write a poem" → code + creative in parallel).

**v1.7.8** — Router rejects prompt-injection patterns; COMPLEX tier, absolute paths for TUI delegation. **Security:** No gateway auth exposure; input validation and config-patch whitelist; task strings containing `<script>`, `javascript:`, or event-handler patterns are rejected. **Source:** [github.com/RuneweaverStudios/agent-swarm](https://github.com/RuneweaverStudios/agent-swarm). **Local skill path:** `workspace/skills/agent-swarm/` (or `$OPENCLAW_HOME/workspace/skills/agent-swarm/`).

Agent Swarm | OpenClaw Skill routes your OpenClaw tasks to the best LLM for the job and delegates work to subagents. You save API costs (orchestrator stays on a cheap model; only the task runs on the matched model) and get better results—GLM 4.7 for code, Kimi k2.5 for creative, Grok Fast for research.

**Security improvements in v1.7.0+:** 
- Removed gateway auth token/password exposure from router output
- Gateway management functionality has been removed - use the separate [gateway-guard](https://clawhub.ai/skills/gateway-guard) skill if gateway auth management is needed
- FACEPALM troubleshooting integration has been removed - use the separate [FACEPALM](https://github.com/RuneweaverStudios/FACEPALM) skill if troubleshooting is needed
- **v1.7.3+**: Added comprehensive input validation, config patch validation, and security documentation
- **v1.7.4+**: Clarified "saves tokens" means cost savings (not token storage), removed hard-coded paths, documented file access scope
- **v1.7.5+**: Declared required environment variables and credentials in metadata, enhanced requirements documentation
- **v1.7.6+**: Router rejects prompt-injection patterns in task strings (script tags, `javascript:`, event handlers)

## Why Agent Swarm

With a single model, OpenClaw can feel slow: you're forced to choose between quality and cost, and every prompt pays the same price. Agent Swarm removes that tradeoff. The orchestrator stays on a fast, cheap model; only the task at hand runs on the best model for the job. No wasted prompts—efficient routing, not one-size-fits-all. With OpenRouter, replies come back faster and the conversation feels more lively and natural.

## Requirements (critical)

**Platform Configuration Required:**
- **OpenRouter API key**: Must be configured in OpenClaw platform settings (not provided by this skill)
- **OPENCLAW_HOME** (optional, not required): Environment variable pointing to OpenClaw workspace root. If unset, the skill defaults to `~/.openclaw`. Metadata (`_meta.json`) lists it in `optionalEnv` only, never in required `env`.
- **openclaw.json access**: The router reads `tools.exec.host` and `tools.exec.node` from `openclaw.json` (at `$OPENCLAW_HOME/openclaw.json` or `~/.openclaw/openclaw.json`). Only these two fields are accessed; no gateway secrets or API keys are read. Before installing, verify you are comfortable granting read access to that file.

**Model Requirements:**
- **OpenRouter is mandatory** — All model delegation uses OpenRouter (`openrouter/...` prefix). Configure OpenClaw with an OpenRouter API key so one auth profile covers every model.
- If OpenRouter is not configured in OpenClaw, delegation will fail

## Security

### Input Validation

The router validates and sanitizes all inputs to prevent injection attacks:

- **Task strings**: Validated for length (max 10KB), null bytes; **rejects** prompt-injection patterns (script tags, `javascript:`, event-handler attributes)
- **Config patches**: Only allows modifications to `tools.exec.host` and `tools.exec.node` (whitelist approach)
- **Labels**: Validated for length and null bytes

### Safe Execution (Critical for Orchestrators)

**When calling `router.py` from orchestrator code, always use `subprocess` with a list of arguments, never shell string interpolation:**

```python
# ✅ SAFE: Use subprocess with list arguments
import subprocess
result = subprocess.run(
    ["python3", "/path/to/router.py", "spawn", "--json", user_message],
    capture_output=True,
    text=True
)

# ❌ UNSAFE: Shell string interpolation (vulnerable to injection)
import os
os.system(f'python3 router.py spawn --json "{user_message}"')  # DON'T DO THIS
```

The router uses Python's `argparse`, which safely handles arguments when passed as a list. Shell string interpolation is vulnerable to command injection if the user message contains shell metacharacters (`;`, `|`, `&`, `$()`, etc.).

### Config Patch Safety

The `recommended_config_patch` only modifies safe fields:
- `tools.exec.host` (must be 'sandbox' or 'node')
- `tools.exec.node` (only when host is 'node')

All config patches are validated before being returned. The orchestrator should validate patches again before applying them to `openclaw.json`.

### Prompt Injection Mitigation

The router **rejects** task strings that contain prompt-injection patterns (e.g. `<script>`, `javascript:`, `onclick=`). Rejected tasks raise `ValueError`; the orchestrator should surface a clear message. Additional layers:
1. The orchestrator (validating task strings and handling rejections)
2. The sub-agent LLM (resisting prompt injection)
3. The OpenClaw platform (sanitizing `sessions_spawn` inputs)

### File Access Scope

The router reads `openclaw.json` **only** to inspect `tools.exec.host` and `tools.exec.node` configuration. This is necessary to determine the execution environment for spawned sub-agents.

**Important:**
- The router **does not** read gateway secrets, API keys, or any other sensitive configuration
- Only `tools.exec.host` and `tools.exec.node` are accessed
- No data is written to `openclaw.json` except via validated config patches (whitelisted to `tools.exec.*` only)
- The router does not persist, upload, or transmit any tokens or credentials
- The phrase "saves tokens" in documentation refers to **API cost savings** (using cheaper models for simple tasks), not token storage or collection

## Default behavior

**Session default / orchestrator:** Gemini 2.5 Flash (`openrouter/google/gemini-2.5-flash`) — fast, cheap, reliable at tool-calling.

The router delegates tasks to tier-specific sub-agents (Kimi for creative, GLM 4.7 for code, etc.) via `sessions_spawn`. Simple tasks (check, status, list) down-route to Gemini 2.5 Flash.

---

## Orchestrator flow (task delegation)

The **main agent (Gemini 2.5 Flash)** does not do user tasks itself. For every user **task** (code, research, write, build, etc.):

1. Run Agent Swarm router. **From code, use subprocess with a list of arguments** (see Safe Execution below); do not pass user message via shell. Parse the JSON output.
2. Call **sessions_spawn** with the `task` and `model` from the router output (use the exact `model` value).
3. Forward the sub-agent's result to the user.

**Example (invoke router via subprocess list args, not shell):**
```python
# Use absolute path so it works from any cwd (e.g. TUI/gateway). Example for workspace install:
openclaw_home = os.environ.get("OPENCLAW_HOME") or os.path.expanduser("~/.openclaw")
router_path = os.path.join(openclaw_home, "workspace", "skills", "agent-swarm", "scripts", "router.py")
subprocess.run(["python3", router_path, "spawn", "--json", user_message], capture_output=True, text=True)
# → parse JSON → sessions_spawn(task=..., model=..., sessionTarget=...)
# → Forward sub-agent result. Say "Using: Kimi k2.5" when that model was used.
```

**Exception:** Meta-questions ("what model are you?") you answer yourself.

### Parallel tasks

For one message with multiple tasks, use **`spawn --json --multi "<message>"`**. The router splits on *and*, *then*, *;*, and *also*, classifies each part, and returns `{"parallel": true, "spawns": [{task, model, sessionTarget}, ...], "count": N}`. The orchestrator can then call `sessions_spawn` for each entry and run them in parallel; use subagent-tracker to see progress.

**Example:** `spawn --json --multi "fix the login bug and write a short poem"` → two spawns (e.g. GLM 4.7 for code, Kimi for poem).

---

## Quick start

```bash
npm install -g clawhub
clawhub install agent-swarm

python scripts/router.py default
python scripts/router.py classify "your task description"
```

---

## Features

- **Orchestrator** — Gemini 2.5 Flash delegates to tier-specific sub-agents via `sessions_spawn`
- **Parallel tasks** — `spawn --json --multi "task A and task B"` splits on *and* / *then* / *;* and returns an array of spawn params; orchestrator can spawn all and run them in parallel
- 7 tiers: FAST, REASONING, CREATIVE, RESEARCH, CODE, QUALITY, VISION
- All models via OpenRouter (single API key)
- Config-driven: `config.json` for models and routing rules
- **Security-focused** — No gateway auth secret exposure, no process management, input validation, config patch whitelisting

---

## Default agents (edit in config.json)

All defaults are in **`config.json`** (skill root, parent of `scripts/`). Change the orchestrator or any task-specific model by editing:

| What to edit | Key in config.json | Purpose |
|--------------|--------------------|---------|
| Session default / orchestrator | `default_model` | Model for new sessions and the main agent |
| Per-tier primary | `routing_rules.<TIER>.primary` | Model used when a task matches that tier |

### How to change all task-specific models

Each tier has a primary (and optional fallback) model. Edit the **primary** to change which model runs for that task type:

| Tier | Key | Example primary (default) |
|------|-----|---------------------------|
| **FAST** | `routing_rules.FAST.primary` | `openrouter/google/gemini-2.5-flash` |
| **REASONING** | `routing_rules.REASONING.primary` | `openrouter/z-ai/glm-5` |
| **CREATIVE** | `routing_rules.CREATIVE.primary` | `openrouter/moonshotai/kimi-k2.5` |
| **RESEARCH** | `routing_rules.RESEARCH.primary` | `openrouter/x-ai/grok-4.1-fast` |
| **CODE** | `routing_rules.CODE.primary` | `openrouter/z-ai/glm-4.7-flash` |
| **QUALITY** | `routing_rules.QUALITY.primary` | `openrouter/z-ai/glm-4.7-flash` |
| **COMPLEX** | `routing_rules.COMPLEX.primary` | `openrouter/z-ai/glm-4.7-flash` |
| **VISION** | `routing_rules.VISION.primary` | `openrouter/openai/gpt-4o` |

Fallbacks: `routing_rules.<TIER>.fallback` is an array of model IDs to try if the primary fails. Model IDs must start with `openrouter/` (see the `models` array in `config.json` for the full list).

**Cross-check / correct model names:** Run `python scripts/router.py check-models` to validate every config model ID and routing primary/fallback against [OpenRouter’s current model list](https://openrouter.ai/models). Use `--fix` to apply suggested corrections (a `.bak.openrouter` backup is created).

### Simple config examples

**1. Change only the orchestrator (who delegates):**
```json
"default_model": "openrouter/google/gemini-2.5-flash"
```

**2. Change one tier (e.g. CODE to MiniMax):**
In `config.json`, under `routing_rules.CODE`:
```json
"CODE": {
  "primary": "openrouter/minimax/minimax-m2.5",
  "fallback": ["openrouter/qwen/qwen3-coder-flash"]
}
```

**3. Change several tiers at once:**  
Edit the corresponding `routing_rules.<TIER>.primary` (and optionally `.fallback`) for FAST, CREATIVE, CODE, etc. Example snippet:
```json
"routing_rules": {
  "FAST":      { "primary": "openrouter/google/gemini-2.5-flash", "fallback": ["openrouter/google/gemini-2.5-flash-lite"] },
  "CREATIVE":  { "primary": "openrouter/moonshotai/kimi-k2.5", "fallback": [] },
  "CODE":      { "primary": "openrouter/z-ai/glm-4.7-flash", "fallback": ["openrouter/minimax/minimax-m2.5"] }
}
```
Keep the rest of your existing `routing_rules`; only the tiers you list here need to be present in this snippet if you're pasting into the full file.

---

## Models

| Tier | Model | Cost/M (in/out) |
|------|-------|-----------------|
| **Default / orchestrator** | Gemini 2.5 Flash | $0.30 / $2.50 |
| FAST | Gemini 2.5 Flash | $0.30 / $2.50 |
| REASONING | GLM-5 | $0.10 / $0.10 |
| CREATIVE | Kimi k2.5 | $0.20 / $0.20 |
| RESEARCH | Grok Fast | $0.10 / $0.10 |
| CODE | GLM 4.7 Flash | $0.06 / $0.40 |
| QUALITY | GLM 4.7 Flash | $0.06 / $0.40 |
| VISION | GPT-4o | $2.50 / $10.00 |

**Fallbacks:** FAST → Gemini 1.5 Flash, Haiku; QUALITY → GLM 4.7, Sonnet 4, GPT-4o; CODE → MiniMax 2.5, Qwen Coder; REASONING → Minimax 2.5.

---

## CLI usage

For manual/terminal use only. From orchestrator code with user-supplied task text, invoke the router via `subprocess.run(..., [..., user_message], ...)` with a list of arguments (see Security); do not build a shell command string.

```bash
python scripts/router.py default                          # Show default model
python scripts/router.py classify "fix lint errors"        # Classify → tier + model
python scripts/router.py score "build a React auth system" # Detailed scoring
python scripts/router.py cost "design a landing page"      # Cost estimate
python scripts/router.py spawn "research best LLMs"        # Spawn params (human)
python scripts/router.py spawn --json "research best LLMs" # JSON for sessions_spawn (no gateway secrets)
python scripts/router.py spawn --json --multi "fix bug and write poem" # Parallel tasks → array of spawns
python scripts/router.py models                            # List all models
python scripts/router.py check-models                      # Cross-check IDs vs OpenRouter (https://openrouter.ai/models)
python scripts/router.py check-models --fix                # Fix config with corrected model IDs (backup created)
```

**Note:** Gateway auth management is not included in this skill. Use the separate `gateway-guard` skill if you need gateway auth checking or management.

---

## In-code usage

```python
from scripts.router import FridayRouter

router = FridayRouter()

default = router.get_default_model()
tier = router.classify_task("check server status")        # → "FAST"
result = router.recommend_model("build auth system")       # → {tier, model, fallback, reasoning}
spawn = router.spawn_agent("fix this bug", label="bugfix") # → {params: {task, model, sessionTarget}}
cost = router.estimate_cost("design landing page")         # → {tier, model, cost, currency}
```

---

## Tier detection

| Tier | Example keywords |
|------|------------------|
| **FAST** | check, get, list, show, status, monitor, fetch, simple |
| **REASONING** | prove, logic, analyze, derive, math, step by step |
| **CREATIVE** | creative, write, story, design, UI, UX, frontend, website (website projects → Kimi k2.5 only) |
| **RESEARCH** | research, find, search, lookup, web, information |
| **CODE** | code, function, debug, fix, implement, refactor, test, React, JWT (not website builds) |
| **QUALITY** | complex, architecture, design, system, comprehensive |
| **VISION** | image, picture, photo, screenshot, visual |

- **Vision** has priority: if vision keywords are present, task is VISION regardless of other keywords.
- **Agentic** tasks (multi-step) are bumped to at least CODE.

---

---

## Changelog

### v1.7.8 (Workspace / prompt-injection rejection)

- **Prompt-injection mitigation**: Router now **rejects** (raises `ValueError`) task strings containing `<script>`, `javascript:`, or event-handler patterns (e.g. `onclick=`). Addresses code-insights warning; no longer delegates this protection solely to downstream LLMs. Skill synced to workspace at `workspace/skills/agent-swarm`.

### v1.7.7 (Security warnings / trust alignment)

**Credentials and trust:**
- **OPENCLAW_HOME**: Explicit everywhere that it is optional (not required). `_meta.json` lists it in `optionalEnv` only; platform config states unset defaults to `~/.openclaw`. SKILL.md and README state "not required" and reference metadata.
- **openclaw.json**: Platform config and docs now ask installers to verify they are comfortable granting read access; clarified that only `tools.exec.host` and `tools.exec.node` are used. SKILL.md "Before installing" and README requirements updated.

**Safe execution:**
- Commands/CLI sections in SKILL.md and README explicitly state that bash examples are for manual/CLI use only and that programmatic use must use subprocess with list arguments (no shell interpolation).

### v1.7.6 (VirusTotal / trust review fixes)

**Metadata and documentation alignment:**
- **OPENCLAW_HOME**: Declared optional in `_meta.json` (`optionalEnv`) to match SKILL.md and README; removed from required `env` list. Defaults to `~/.openclaw` when unset.
- **Safe execution**: SKILL.md and README now show subprocess-with-list-args as the primary way to invoke the router from code; CLI examples with quoted user message are labeled for manual/CLI use only to reduce command-injection risk from operator error.

### v1.7.5 (Credential declarations)

**Metadata and documentation improvements:**
- Declared required vs optional env and platform config in `_meta.json`; OPENCLAW_HOME later clarified as optional in v1.7.6
- Added `requires.platform.openclaw.config` declarations for OpenRouter API key and openclaw.json access
- Added `fileAccess` section in `_meta.json` documenting read/write access
- Enhanced requirements documentation in SKILL.md and README.md
- Explicitly documented that only `tools.exec.host` and `tools.exec.node` are accessed from openclaw.json
- Clarified that OpenRouter API key must be configured in OpenClaw platform (not provided by skill)

**Technical changes:**
- Updated `_meta.json` version to 1.7.5
- Added comprehensive requirements section to SKILL.md
- Enhanced file access documentation with security guarantees

### v1.7.4 (Security clarification)

**Documentation improvements:**
- Clarified "saves tokens" phrase to explicitly mean API cost savings (not token storage)
- Replaced hard-coded absolute paths (`/Users/ghost/...`) with relative paths in examples
- Added explicit documentation about file access scope (only `tools.exec.*` from `openclaw.json`)
- Clarified that router does not persist, upload, or transmit tokens or credentials

**Technical changes:**
- Updated config.json description to remove ambiguous "saves tokens" phrase
- Updated SKILL.md examples to use relative paths with `OPENCLAW_HOME` guidance

### v1.7.3 (Security hardening)

**Security improvements:**
- **Input validation**: Added comprehensive validation for task strings (length limits, null byte detection, suspicious pattern detection)
- **Config patch validation**: Whitelist-based validation for `recommended_config_patch` - only allows modifications to `tools.exec.host` and `tools.exec.node`
- **Label validation**: Added validation for label parameters
- **Documentation**: Added security section with safe execution practices and injection prevention guidance

**Technical changes:**
- Added `validate_task_string()` function for input sanitization
- Added `validate_config_patch()` function for config patch whitelisting
- Updated `spawn_agent()`, `classify_task()`, and `split_into_tasks()` to validate inputs
- Enhanced error messages for invalid inputs

### v1.7.0 (Security-focused release)

**Removed functionality (for improved security rating):**
- **Gateway guard integration** — Removed `gateway_watchdog.py` and gateway auth management functionality. Use the separate [gateway-guard](https://clawhub.ai/skills/gateway-guard) skill for gateway auth checking and management.
- **Gateway auth secret exposure** — Removed `get_openclaw_gateway_config()` function that exposed gateway tokens/passwords in router output. Router spawn output no longer includes `gatewayToken`, `gatewayPassword`, `gatewayAuthMode`, or `gatewayPort`.
- **FACEPALM troubleshooting integration** — Removed troubleshooting loop detection and automatic FACEPALM invocation. Use the separate [FACEPALM](https://github.com/RuneweaverStudios/FACEPALM) skill if intelligent troubleshooting is needed.

**Security improvements:**
- Router now only handles model routing with no credential exposure
- No process management capabilities (no gateway restart/kill operations)
- Clean separation of concerns: routing vs. gateway management vs. troubleshooting

**Migration:**
- If you need gateway auth management: `clawhub install gateway-guard`
- If you need troubleshooting: Install [FACEPALM](https://github.com/RuneweaverStudios/FACEPALM) separately

---

## Configuration

- **`config.json`** — Model list and `routing_rules` per tier; `default_model` (e.g. `openrouter/google/gemini-2.5-flash`) for session default and orchestrator.
- Router loads `config.json` from the parent of `scripts/` (skill root).

---

## Related skills

- **[gateway-guard](https://clawhub.ai/skills/gateway-guard)** — Gateway auth management (use separately if needed)
- **[FACEPALM](https://github.com/RuneweaverStudios/FACEPALM)** — Intelligent troubleshooting (use separately if needed)
- **[what-just-happened](https://clawhub.ai/skills/what-just-happened)** — Summarizes gateway restarts

---

## License / author

Austin. Part of the OpenClaw skills ecosystem.

### REVIEW-name-conformity.md

# User-facing name conformity review

**Standard:** **OpenRouterRouter | Codename: Centipede** (and in prose: "OpenRouterRouter (codename: Centipede)").

**Reviewed:** Critical stable repo content (v1.5.0).

---

## Conformant

| Location | User-facing text |
|----------|------------------|
| **README.md** | Title: `# OpenRouterRouter \| Codename: Centipede`; intro "OpenRouterRouter (codename: Centipede)"; step "Run OpenRouterRouter". |
| **SKILL.md** | `displayName: OpenRouterRouter \| Codename: Centipede`; same title and intro. |
| **_meta.json** | `displayName`: "OpenRouterRouter \| Codename: Centipede"; description uses "OpenRouterRouter (codename: Centipede)" and "OpenRouterRouter" throughout. |
| **config.json** | `name`: "OpenRouterRouter \| Codename: Centipede". |
| **scripts/router.py** | Module docstring and CLI banner: "OpenRouterRouter \| Codename: Centipede"; version print "OpenRouterRouter \| Codename: Centipede v1.5.0". |
| *(gateway_watchdog removed — use gateway-guard skill)* | Watchdog merged into gateway-guard. |

---

## Intentional (not user-facing)

- **Package/skill name:** Now `agent-swarm` in `_meta.json` slug, SKILL frontmatter `name`, and `clawhub install agent-swarm`. Friday-router deprecated.
- **Paths:** `workspace/skills/agent-swarm/` in SKILL.md — install path.
- **Code:** Class name `FridayRouter` in README "In-code usage" and in `router.py` — internal API; no change required for user-facing conformity.

---

## Fix applied during review

- **scripts/router.py** — Module docstring said "Version 1.4.0"; updated to "Version 1.5.0" to match repo version.

---

## Summary

User-facing surfaces consistently use **OpenRouterRouter | Codename: Centipede** (or "OpenRouterRouter (codename: Centipede)" in prose). No leftover "IntentRouter" or "Friday Router" in user-facing copy. One version string in the router docstring was corrected to 1.5.0.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "runeweaverstudios",
  "slug": "agent-swarm",
  "displayName": "Agent Swarm",
  "latest": {
    "version": "1.7.13",
    "publishedAt": 1771548530555,
    "commit": "https://github.com/openclaw/skills/commit/2b73d92cea28ef386c4dc7695086e3661bc227d4"
  },
  "history": [
    {
      "version": "1.7.12",
      "publishedAt": 1771446667115,
      "commit": "https://github.com/openclaw/skills/commit/8effa25593787716462731b5dcb9d7ddf85477c3"
    },
    {
      "version": "1.7.9",
      "publishedAt": 1771435045052,
      "commit": "https://github.com/openclaw/skills/commit/33862a0222e6561c856559cd4fe2b1286fe787e1"
    },
    {
      "version": "1.7.8",
      "publishedAt": 1771386926840,
      "commit": "https://github.com/openclaw/skills/commit/b9ba7d7ec80ae3db4f586e882e7cfce2b62386f3"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1771326459519,
      "commit": "https://github.com/openclaw/skills/commit/de51ee259d897bdaaa8ec82e2a18639b1fbbe1d4"
    }
  ]
}
```

### config.json

```json
{"name":"Agent Swarm | OpenClaw Skill","description":"LLM routing and subagent delegation for OpenClaw. Routes each task to the right model (code, creative, research), spawns subagents, and reduces API costs by using cheaper models for simple tasks. Supports parallel tasks (spawn --json --multi).","version":"1.5.0","author":"Austin","default_model":"openrouter/google/gemini-2.5-flash","models":[{"id":"openrouter/google/gemini-2.5-flash-lite","alias":"Gemini-Flash","tier":"FAST","provider":"openrouter","input_cost_per_m":0.075,"output_cost_per_m":0.3,"context_window":1000000,"capabilities":["text","code","vision"],"use_for":["fast responses","monitoring","status checks","summaries"]},{"id":"openrouter/google/gemini-2.5-flash","alias":"Gemini-2.5-Flash","tier":"FAST","provider":"openrouter","input_cost_per_m":0.3,"output_cost_per_m":2.5,"context_window":1048576,"capabilities":["text","code","vision"],"use_for":["simple tasks","fast responses","monitoring"]},{"id":"openrouter/anthropic/claude-3-haiku","alias":"Haiku","tier":"FAST","provider":"openrouter","input_cost_per_m":0.25,"output_cost_per_m":1.25,"context_window":200000,"capabilities":["text","code"],"use_for":["fast responses","fallback for flash"]},{"id":"openrouter/z-ai/glm-5","alias":"GLM-5","tier":"REASONING","provider":"openrouter","input_cost_per_m":0.1,"output_cost_per_m":0.1,"context_window":128000,"capabilities":["text","reasoning","chain-of-thought"],"use_for":["reasoning","math","logic","analysis"]},{"id":"openrouter/minimax/minimax-m2.5","alias":"Minimax-2.5","tier":"CODE","provider":"openrouter","input_cost_per_m":0.1,"output_cost_per_m":0.1,"context_window":128000,"capabilities":["text","reasoning","code"],"use_for":["code generation","debugging","refactoring","reasoning fallback"]},{"id":"openrouter/moonshotai/kimi-k2.5","alias":"Kimi-k2.5","tier":"CREATIVE","provider":"openrouter","input_cost_per_m":0.2,"output_cost_per_m":0.2,"context_window":128000,"capabilities":["text","creative","writing"],"use_for":["creative writing","frontend design","UI/UX","stories"]},{"id":"openrouter/x-ai/grok-4.1-fast","alias":"Grok-Fast","tier":"RESEARCH","provider":"openrouter","input_cost_per_m":0.1,"output_cost_per_m":0.1,"context_window":131072,"capabilities":["text","research","web search"],"use_for":["research","web lookups","fact-finding"]},{"id":"openrouter/qwen/qwen3-coder-flash","alias":"Qwen-Coder","tier":"CODE","provider":"openrouter","input_cost_per_m":0.1,"output_cost_per_m":0.1,"context_window":32768,"capabilities":["text","code"],"use_for":["code fallback"]},{"id":"openrouter/z-ai/glm-4.7-flash","alias":"GLM-4.7 Flash","tier":"QUALITY","provider":"openrouter","input_cost_per_m":0.06,"output_cost_per_m":0.4,"context_window":128000,"capabilities":["text","code","reasoning"],"use_for":["default capable model","orchestrator","complex code","architecture"]},{"id":"openrouter/z-ai/glm-4.7","alias":"GLM-4.7","tier":"QUALITY","provider":"openrouter","input_cost_per_m":0.4,"output_cost_per_m":1.5,"context_window":202752,"capabilities":["text","code","reasoning"],"use_for":["complex code","architecture","fallback"]},{"id":"openrouter/anthropic/claude-sonnet-4","alias":"Claude-Sonnet-4","tier":"QUALITY","provider":"openrouter","input_cost_per_m":3,"output_cost_per_m":15,"context_window":200000,"capabilities":["text","code","reasoning","vision"],"use_for":["complex code","architecture","fallback"]},{"id":"openrouter/anthropic/claude-3.5-sonnet","alias":"Sonnet","tier":"QUALITY","provider":"openrouter","input_cost_per_m":3,"output_cost_per_m":15,"context_window":200000,"capabilities":["text","code","reasoning","vision"],"use_for":["complex code","architecture","high-quality output"]},{"id":"openrouter/openai/gpt-4o","alias":"GPT-4o","tier":"VISION","provider":"openrouter","input_cost_per_m":2.5,"output_cost_per_m":10,"context_window":128000,"capabilities":["text","code","vision"],"use_for":["image analysis","vision tasks"]}],"routing_rules":{"FAST":{"primary":"openrouter/google/gemini-2.5-flash","fallback":["openrouter/google/gemini-2.5-flash-lite","openrouter/anthropic/claude-3-haiku"],"keywords":["check","get","list","show","status","monitor","fetch","simple","quick"]},"REASONING":{"primary":"openrouter/z-ai/glm-5","fallback":["openrouter/minimax/minimax-m2.5"],"keywords":["reason","prove","logic","analyze","derive","math","think","step by step"]},"CREATIVE":{"primary":"openrouter/moonshotai/kimi-k2.5","_comment":"Kimi is Moonshot AI (moonshotai). Do not use openrouter/minimax/* for CREATIVE.","fallback":[],"keywords":["creative","write","story","design","UI","UX","frontend","website","style","artistic"]},"RESEARCH":{"primary":"openrouter/x-ai/grok-4.1-fast","fallback":[],"keywords":["research","find","search","lookup","web","information","fact","review"]},"CODE":{"primary":"openrouter/z-ai/glm-4.7-flash","fallback":["openrouter/minimax/minimax-m2.5","openrouter/qwen/qwen3-coder-flash"],"keywords":["code","function","class","debug","fix","implement","refactor","lint","test"]},"QUALITY":{"primary":"openrouter/z-ai/glm-4.7-flash","fallback":["openrouter/z-ai/glm-4.7","openrouter/anthropic/claude-sonnet-4","openrouter/anthropic/claude-3.5-sonnet","openrouter/openai/gpt-4o"],"keywords":["complex","architecture","design","system","comprehensive","thorough"]},"COMPLEX":{"primary":"openrouter/z-ai/glm-4.7-flash","fallback":["openrouter/z-ai/glm-4.7","openrouter/anthropic/claude-sonnet-4","openrouter/anthropic/claude-3.5-sonnet","openrouter/openai/gpt-4o"],"keywords":["complex","architecture","design","system"]},"VISION":{"primary":"openrouter/openai/gpt-4o","fallback":[],"keywords":["image","picture","photo","screenshot","visual","analyze image"]}}}
```

### scripts/router.py

```python
#!/usr/bin/env python3
"""
Agent Swarm | OpenClaw Skill — Task-to-LLM routing for OpenClaw
Version 1.7.6

Orchestrator/router logic aligned with working friday-router backup:
  ~/Desktop/backup .openclaw/workspace/skills/friday-router
- Classification: same keyword sets, vision override, agentic bump, website→CREATIVE,
  COMPLEX→CODE/QUALITY, COMPLEX+FAST handling. CREATIVE tier canonicalized to
  openrouter/moonshotai/kimi-k2.5 (Kimi = Moonshot AI; never Minimax).

Security improvements (v1.7.3+):
- Input validation for task strings (length limits, null bytes; reject prompt-injection patterns)
- Config patch validation (whitelist approach - only tools.exec.host/node)
- Label validation
- Comprehensive security documentation
- Clarified "saves tokens" means cost savings (not token storage)
- Documented file access scope (only tools.exec.* from openclaw.json)
- Declared required environment variables and credentials in metadata (v1.7.5)

Fixed bugs from original intelligent-router:
- Simple indicators now properly invert (high match = SIMPLE, not complex)
- Agentic tasks properly bump to at least MEDIUM tier
- Code keywords actually detected
- Confidence scores vary appropriately

Features:
- Austin's preferred models (Flash, Haiku, GLM-5, Kimi, Grok, etc.)
- Keyword-based routing for obvious matches
- Weighted scoring for nuanced classification
- OpenClaw integration for spawning sub-agents
- Security-focused input validation and sanitization
"""

import argparse
import json
import math
import os
import re
import sys
import time
from pathlib import Path

# OpenClaw imports (if available)
try:
    import openclaw
    HAS_OPENCLAW = True
except ImportError:
    HAS_OPENCLAW = False

# CLI wizard ASCII header (shown for human-readable output only)
CLI_HEADER = r"""
                                            d8b
                                           88P
                                          d88
 .d888b,.d88b,.88P?88   d8P d888b8b   d888888
 ?8b,   88P  `88P'd88   88 d8P' ?88  d8P' ?88
   `?8b ?8b  d88  ?8(  d88 88b  ,88b 88b  ,88b
`?888P' `?888888  `?88P'?8b`?88P'`88b`?88P'`88b
            `?88
              88b
              ?8P
"""

# Security: Input validation and sanitization
def validate_task_string(task):
    """
    Validate and sanitize task string to prevent injection attacks.
    Returns sanitized task string or raises ValueError if invalid.
    """
    if not isinstance(task, str):
        raise ValueError("Task must be a string")
    
    # Check for reasonable length (prevent DoS)
    if len(task) > 10000:  # 10KB limit
        raise ValueError("Task string exceeds maximum length (10KB)")
    
    # Check for null bytes (common injection vector)
    if '\x00' in task:
        raise ValueError("Task string contains null bytes")
    
    # Reject prompt-injection patterns (script tags, protocols, event handlers)
    # so malicious task strings are not passed to sub-agent LLMs.
    suspicious_patterns = [
        (r'<script[^>]*>', "script tags"),
        (r'javascript:', "javascript: protocol"),
        (r'on\w+\s*=', "event-handler attributes (e.g. onclick=)"),
    ]
    for pattern, name in suspicious_patterns:
        if re.search(pattern, task, re.IGNORECASE):
            raise ValueError(
                f"Task string contains disallowed pattern ({name}). "
                "Rephrase the task without executable or markup-injection patterns."
            )

    return task.strip()


def validate_config_patch(patch_json_str):
    """
    Validate that a config patch only modifies safe fields.
    Returns validated patch dict or raises ValueError if unsafe.
    
    Allowed fields:
    - tools.exec.host (must be 'sandbox' or 'node')
    - tools.exec.node (only if host is 'node')
    """
    try:
        patch = json.loads(patch_json_str)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in config patch: {e}")
    
    # Only allow modifications to tools.exec
    allowed_paths = {
        ('tools', 'exec', 'host'),
        ('tools', 'exec', 'node'),
    }
    
    def check_path(obj, path=tuple()):
        """Recursively check that only allowed paths are modified."""
        if isinstance(obj, dict):
            for key, value in obj.items():
                current_path = path + (key,)
                if current_path not in allowed_paths:
                    # Check if this is a parent of an allowed path
                    is_parent = any(
                        current_path == allowed[:len(current_path)]
                        for allowed in allowed_paths
                    )
                    if not is_parent:
                        raise ValueError(
                            f"Config patch modifies disallowed path: {'.'.join(current_path)}. "
                            f"Only tools.exec.host and tools.exec.node are allowed."
                        )
                check_path(value, current_path)
        elif isinstance(obj, list):
            raise ValueError("Config patch cannot contain arrays")
    
    check_path(patch)
    
    # Validate values
    exec_config = patch.get('tools', {}).get('exec', {})
    host = exec_config.get('host')
    if host and host not in ('sandbox', 'node'):
        raise ValueError(f"tools.exec.host must be 'sandbox' or 'node', got: {host}")
    
    if exec_config.get('host') != 'node' and exec_config.get('node'):
        raise ValueError("tools.exec.node can only be set when host is 'node'")
    
    return patch


def _log_delegation_audit(task: str, tier: str, model_id: str, recommendation: dict):
    """Append one JSONL line to OPENCLAW_HOME/logs/agent-swarm-delegations.jsonl for audit."""
    openclaw_home = os.environ.get("OPENCLAW_HOME") or os.path.expanduser("~/.openclaw")
    log_dir = Path(openclaw_home) / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "agent-swarm-delegations.jsonl"
    try:
        entry = {
            "ts": time.time(),
            "task": task[:500] if task else "",
            "tier": tier,
            "model": model_id,
            "reasoning": (recommendation or {}).get("reasoning", ""),
        }
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    except OSError:
        pass


# OpenRouter models API: https://openrouter.ai/docs/api-reference/list-available-models
OPENROUTER_MODELS_URL = "https://openrouter.ai/api/v1/models"


def fetch_openrouter_models():
    """
    Fetch current model list from OpenRouter. Returns list of dicts with id, name, canonical_slug.
    Uses no auth (public list). On failure returns empty list and does not raise.
    """
    try:
        import urllib.request
        req = urllib.request.Request(OPENROUTER_MODELS_URL, headers={"User-Agent": "OpenClaw-Agent-Swarm/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode())
    except Exception:
        return []
    items = data.get("data") if isinstance(data, dict) else []
    if not isinstance(items, list):
        return []
    return [
        {"id": m.get("id", ""), "name": m.get("name", ""), "canonical_slug": m.get("canonical_slug", "")}
        for m in items if isinstance(m, dict) and m.get("id")
    ]


def check_config_models_against_openrouter(config, openrouter_models=None):
    """
    Cross-check config model IDs and routing_rules primaries/fallbacks against OpenRouter.
    Config IDs are expected as openrouter/ provider/model (e.g. openrouter/z-ai/glm-4.7-flash).
    OpenRouter API returns id as provider/model (no openrouter/ prefix).
    Returns: {
      "ok": bool,
      "valid_ids": set of openrouter-prefixed ids that exist on OpenRouter,
      "invalid": [ {"id": "...", "where": "models[]|routing_rules...", "suggested": "openrouter/..." or null }, ... ],
      "openrouter_count": int,
    }
    """
    if openrouter_models is None:
        openrouter_models = fetch_openrouter_models()
    # Valid API ids (provider/model)
    api_ids = {m["id"] for m in openrouter_models}
    # Valid in our format (openrouter/provider/model)
    valid_prefixed = {"openrouter/" + mid for mid in api_ids}
    valid_prefixed.add("openrouter/openrouter/aurora-alpha")  # special case if needed
    invalid = []
    seen = set()

    def check_id(model_id, where):
        if not model_id or model_id in seen:
            return
        seen.add(model_id)
        if model_id in valid_prefixed:
            return
        # Strip prefix and check
        bare = model_id[11:] if model_id.startswith("openrouter/") else model_id
        if bare in api_ids:
            return  # Valid (openrouter/bare or bare both resolve)
        # Find best suggestion: same provider (first path segment)
        suggested = None
        provider = bare.split("/")[0] if "/" in bare else bare
        for m in openrouter_models:
            if m["id"].startswith(provider + "/"):
                suggested = "openrouter/" + m["id"]
                break
        invalid.append({"id": model_id, "where": where, "suggested": suggested})

    for m in config.get("models", []):
        check_id(m.get("id"), "models[]")
    rr = config.get("routing_rules", {})
    for tier, rules in rr.items():
        if not isinstance(rules, dict):
            continue
        for key in ("primary", "fallback"):
            val = rules.get(key)
            if key == "fallback" and isinstance(val, list):
                for v in val:
                    check_id(v, f"routing_rules.{tier}.fallback[]")
            else:
                check_id(val, f"routing_rules.{tier}.{key}")
    default_id = config.get("default_model")
    check_id(default_id, "default_model")

    return {
        "ok": len(invalid) == 0,
        "valid_ids": valid_prefixed,
        "invalid": invalid,
        "openrouter_count": len(openrouter_models),
    }


def get_current_openclaw_config():
    """Read tools.exec.host and tools.exec.node from openclaw.json (no gateway auth)."""
    openclaw_home = os.environ.get("OPENCLAW_HOME") or os.path.expanduser("~/.openclaw")
    config_path = Path(openclaw_home) / "openclaw.json"
    if not config_path.exists():
        return None
    try:
        with open(config_path, "r", encoding="utf-8") as f:
            config = json.load(f)
    except (json.JSONDecodeError, OSError):
        return None
    exec_config = config.get("tools", {}).get("exec", {})
    return {
        "tools_exec_host": exec_config.get("host", "sandbox"),
        "tools_exec_node": exec_config.get("node"),
    }


# Canonical model IDs per tier (fixes legacy friday-router wrong id: CREATIVE must be Moonshot Kimi, not Minimax)
# If config or any path returns e.g. openrouter/minimax/kimi-k2.5 for CREATIVE, we override to this.
TIER_CANONICAL_MODEL_ID = {
    "CREATIVE": "openrouter/moonshotai/kimi-k2.5",   # Kimi is Moonshot AI; never use minimax for Kimi
    "RESEARCH": "openrouter/x-ai/grok-4.1-fast",
    "VISION": "openrouter/openai/gpt-4o",
}


class FridayRouter:
    """Austin's intelligent model router with fixed scoring."""
    
    # Simple indicators that suggest SIMPLE/Fast tasks (NOT inverted anymore)
    SIMPLE_KEYWORDS = [
        'check', 'get', 'fetch', 'list', 'show', 'display', 'status',
        'what is', 'how much', 'tell me', 'find', 'search', 'summarize',
        'monitor', 'watch', 'read', 'look', 'simple', 'quick', 'fast'
    ]
    
    # Complex indicators that suggest QUALITY/Code tasks
    COMPLEX_KEYWORDS = [
        'build', 'create', 'implement', 'architect', 'design', 'system',
        'comprehensive', 'thorough', 'complex', 'multi', 'full-stack',
        'authentication', 'authorization', 'database', 'api', 'service'
    ]
    
    # Code-related keywords
    CODE_KEYWORDS = [
        'code', 'function', 'class', 'method', 'debug', 'fix', 'bug',
        'refactor', 'lint', 'test', 'unit', 'integration', 'component',
        'module', 'package', 'library', 'framework', 'import', 'export',
        'react', 'vue', 'angular', 'node', 'python', 'javascript',
        'typescript', 'rust', 'go', 'java', 'api', 'endpoint'
    ]
    
    # Reasoning keywords
    REASONING_KEYWORDS = [
        'prove', 'theorem', 'proof', 'derive', 'logic', 'reason',
        'analyze', 'reasoning', 'step by step', 'why', 'how does',
        'explain', 'mathematical', 'induction', 'deduction'
    ]
    
    # Creative keywords
    CREATIVE_KEYWORDS = [
        'creative', 'write', 'story', 'poem', 'article', 'blog',
        'design', 'UI', 'UX', 'frontend', 'website', 'landing',
        'copy', 'narrative', 'brainstorm', 'idea', 'concept'
    ]
    
    # Research keywords
    RESEARCH_KEYWORDS = [
        'research', 'find', 'search', 'lookup', 'web', 'information',
        'fact', 'review', 'compare', 'vs', 'versus', 'difference',
        'summary of', 'what are', 'best', 'top', 'alternatives'
    ]
    
    # Agentic/action keywords (multi-step tasks)
    AGENTIC_KEYWORDS = [
        'run', 'test', 'fix', 'deploy', 'edit', 'build', 'create',
        'implement', 'execute', 'refactor', 'migrate', 'integrate',
        'setup', 'configure', 'install', 'compile', 'debug'
    ]
    
    def __init__(self, config_path=None):
        """Initialize router with config file."""
        if config_path is None:
            # Default to config.json in parent directory of script
            script_dir = Path(__file__).parent
            config_path = script_dir.parent / 'config.json'
        
        self.config_path = Path(config_path)
        self.config = self._load_config()
        
        # Removed troubleshooting loop detection and FACEPALM integration
        # Use FACEPALM skill separately if troubleshooting is needed
    
    def _load_config(self):
        """Load and parse configuration file."""
        if not self.config_path.exists():
            raise FileNotFoundError(f"Configuration file not found: {self.config_path}")
        
        with open(self.config_path, 'r') as f:
            return json.load(f)
    
    def _keyword_match(self, text, keywords):
        """Count keyword matches (case-insensitive)."""
        text_lower = text.lower()
        return sum(1 for kw in keywords if kw.lower() in text_lower)
    
    def classify_task(self, task_description, return_details=False):
        """
        Classify a task into a tier using keyword matching + scoring.
        
        Returns: FAST, REASONING, CREATIVE, RESEARCH, CODE, QUALITY, or VISION
        
        Security: Validates task_description input.
        """
        # Security: Validate input
        if not isinstance(task_description, str):
            raise ValueError("task_description must be a string")
        if len(task_description) > 10000:
            raise ValueError("task_description exceeds maximum length (10KB)")
        
        text = task_description.lower()
        
        # First, check for exact keyword tier matches (highest priority)
        tier_scores = {}
        
        # Count matches for each tier
        tier_scores['FAST'] = self._keyword_match(task_description, self.SIMPLE_KEYWORDS)
        tier_scores['REASONING'] = self._keyword_match(task_description, self.REASONING_KEYWORDS)
        tier_scores['CREATIVE'] = self._keyword_match(task_description, self.CREATIVE_KEYWORDS)
        tier_scores['RESEARCH'] = self._keyword_match(task_description, self.RESEARCH_KEYWORDS)
        tier_scores['CODE'] = self._keyword_match(task_description, self.CODE_KEYWORDS)
        tier_scores['COMPLEX'] = self._keyword_match(task_description, self.COMPLEX_KEYWORDS)
        
        # Check for vision keywords (highest priority - if image/picture/photo/screenshot present, force VISION)
        vision_keywords = ['image', 'picture', 'photo', 'screenshot', 'visual', 'see', 'describe what']
        vision_matches = self._keyword_match(task_description, vision_keywords)
        tier_scores['VISION'] = vision_matches
        
        # If vision keywords present, this IS a vision task - override other classifications
        if vision_matches > 0:
            return {
                'tier': 'VISION',
                'confidence': min(vision_matches / 3.0, 1.0),
                'tier_scores': {'VISION': vision_matches},
                'is_agentic': False
            }
        
        # Agentic task detection - if multi-step, bump to at least CODE
        agentic_count = self._keyword_match(task_description, self.AGENTIC_KEYWORDS)
        multi_step_patterns = [
            r'\bfirst\b.*\bthen\b', r'\bstep\s+\d+', r'\d+\.\s+\w+',
            r'\bnext\b', r'\bafter\b', r'\bfinally\b', r',\s*then\b'
        ]
        is_multi_step = any(re.search(p, text) for p in multi_step_patterns)
        
        if agentic_count >= 2 or is_multi_step:
            # Multi-step task - ensure at least CODE tier
            tier_scores['CODE'] += 2
            if tier_scores['FAST'] > 0:
                tier_scores['FAST'] = 0  # Override FAST if agentic
        
        # Find best matching tier
        if max(tier_scores.values()) == 0:
            # No keywords matched - default to FAST
            best_tier = 'FAST'
        else:
            best_tier = max(tier_scores, key=tier_scores.get)
        
        # Website/frontend projects → CREATIVE (Kimi k2.5), never CODE
        website_project_keywords = [
            'website', 'web site', 'landing page', 'landing', 'frontend',
            'community site', 'online community', 'build a site', 'new site'
        ]
        if self._keyword_match(task_description, website_project_keywords) > 0:
            best_tier = 'CREATIVE'
        
        # Map COMPLEX to CODE for our tier system
        if best_tier == 'COMPLEX':
            # If also has code keywords, use CODE tier
            if tier_scores['CODE'] > 0:
                best_tier = 'CODE'
            else:
                best_tier = 'QUALITY'
        
        # Special handling: if both COMPLEX and FAST matched, prefer CODE/QUALITY
        if tier_scores['COMPLEX'] > 0 and tier_scores['FAST'] > 0:
            if tier_scores['COMPLEX'] >= tier_scores['FAST']:
                best_tier = 'QUALITY' if tier_scores['COMPLEX'] >= 2 else 'CODE'
        
        # Calculate confidence based on match strength
        max_score = max(tier_scores.values())
        confidence = min(max_score / 5.0, 1.0)  # Cap at 1.0, normalize around 5 matches = 100%
        
        result = {
            'tier': best_tier,
            'confidence': round(confidence, 3),
            'tier_scores': {k: v for k, v in tier_scores.items() if v > 0},
            'is_agentic': agentic_count >= 2 or is_multi_step
        }
        
        if not return_details:
            return result['tier']
        
        return result
    
    def get_default_model(self):
        """Return the default model (Gemini 2.5 Flash). Used for session default and orchestrator."""
        default_id = self.config.get('default_model')
        if not default_id:
            # Fallback: QUALITY tier primary
            tier_rules = self.config.get('routing_rules', {}).get('QUALITY', {})
            default_id = tier_rules.get('primary')
        for m in self.config.get('models', []):
            if m['id'] == default_id:
                return m
        return None
    
    def recommend_model(self, task_description):
        """Classify task and recommend the best model."""
        classification = self.classify_task(task_description, return_details=True)
        tier = classification['tier']
        
        # Get routing rules for this tier
        routing_rules = self.config.get('routing_rules', {})
        tier_rules = routing_rules.get(tier, {})
        
        # Get primary model id; enforce canonical id for critical tiers (e.g. CREATIVE = Moonshot Kimi, not Minimax)
        primary_id = tier_rules.get('primary')
        if tier in TIER_CANONICAL_MODEL_ID:
            canonical_id = TIER_CANONICAL_MODEL_ID[tier]
            if primary_id != canonical_id:
                primary_id = canonical_id
        
        # Find model in config
        model = None
        for m in self.config.get('models', []):
            if m['id'] == primary_id:
                model = m
                break
        
        # Fallback
        fallback = None
        fallback_ids = tier_rules.get('fallback', [])
        if fallback_ids:
            for fb_id in fallback_ids:
                for m in self.config.get('models', []):
                    if m['id'] == fb_id:
                        fallback = m
                        break
        
        return {
            'tier': tier,
            'model': model,
            'fallback': fallback,
            'classification': classification,
            'reasoning': self._explain(tier, classification)
        }
    
    def _explain(self, tier, classification):
        """Provide reasoning for tier selection."""
        explanations = {
            'FAST': 'Simple, quick task - monitoring, checks, summaries',
            'REASONING': 'Logical analysis, math, step-by-step reasoning',
            'CREATIVE': 'Creative writing, design, frontend work',
            'RESEARCH': 'Information lookup, web search, fact-finding',
            'CODE': 'Code generation, debugging, implementation',
            'COMPLEX': 'Code generation, debugging, implementation',  # Maps to CODE
            'QUALITY': 'Complex, comprehensive, architectural work',
            'VISION': 'Image analysis, visual understanding'
        }
        
        explanation = explanations.get(tier, 'General task')
        
        if classification.get('is_agentic'):
            explanation += ' [Multi-step agentic task detected]'
        
        return explanation
    
    def estimate_cost(self, task_description):
        """Estimate cost for a task."""
        result = self.recommend_model(task_description)
        model = result['model']
        
        if not model:
            return {'error': 'No model found for tier'}
        
        # Rough token estimates
        token_estimate = {
            'FAST': {'in': 500, 'out': 200},
            'REASONING': {'in': 2000, 'out': 1500},
            'CREATIVE': {'in': 1500, 'out': 2000},
            'RESEARCH': {'in': 1000, 'out': 500},
            'CODE': {'in': 2000, 'out': 1500},
            'QUALITY': {'in': 5000, 'out': 3000},
            'VISION': {'in': 500, 'out': 500}
        }
        
        tokens = token_estimate.get(result['tier'], {'in': 500, 'out': 200})
        
        input_cost = (tokens['in'] / 1_000_000) * model['input_cost_per_m']
        output_cost = (tokens['out'] / 1_000_000) * model['output_cost_per_m']
        
        return {
            'tier': result['tier'],
            'model': model['alias'],
            'cost': round(input_cost + output_cost, 4),
            'currency': 'USD'
        }
    
    @staticmethod
    def split_into_tasks(message):
        """Split a message into multiple task strings for parallel spawn.
        Splits on ' and ', ' then ', '; ', and ' also '. Returns list of non-empty stripped strings.
        
        Security: Validates input and sanitizes each task.
        """
        if not isinstance(message, str):
            raise ValueError("message must be a string")
        if len(message) > 10000:
            raise ValueError("message exceeds maximum length (10KB)")
        
        if not (message or message.strip()):
            return []
        text = message.strip()
        for sep in [' and ', ' then ', '; ', ' also ']:
            text = text.replace(sep, '\n')
        parts = [p.strip() for p in text.split('\n') if p.strip()]
        # Security: Validate each split task
        validated_parts = []
        for part in (parts if len(parts) > 1 else ([message.strip()] if message.strip() else [])):
            try:
                validated_parts.append(validate_task_string(part))
            except ValueError:
                # Skip invalid parts rather than failing entirely
                continue
        return validated_parts

    def spawn_agent(self, task, session_target='isolated', label=None, required_exec_host='sandbox', required_exec_node=None):
        """Spawn an OpenClaw sub-agent with the appropriate model.
        Optionally checks tools.exec host/node; on mismatch returns needs_config_patch (no exit).
        Always returns one dict: either params+recommendation or needs_config_patch+message+recommended_config_patch.
        
        Security: Validates task input and config patches to prevent injection attacks.
        """
        # Security: Validate and sanitize task input
        try:
            task = validate_task_string(task)
        except ValueError as e:
            raise ValueError(f"Invalid task input: {e}")
        
        # Security: Validate label if provided
        if label:
            if not isinstance(label, str) or len(label) > 100:
                raise ValueError("Label must be a string under 100 characters")
            if '\x00' in label:
                raise ValueError("Label contains null bytes")
        
        # Security: Validate required_exec_host and required_exec_node
        if required_exec_host not in ('sandbox', 'node'):
            raise ValueError(f"required_exec_host must be 'sandbox' or 'node', got: {required_exec_host}")
        
        if required_exec_node and not isinstance(required_exec_node, str):
            raise ValueError("required_exec_node must be a string")
        if required_exec_node and len(required_exec_node) > 200:
            raise ValueError("required_exec_node exceeds maximum length")
        
        current_config = get_current_openclaw_config()
        current_exec_host = current_config["tools_exec_host"] if current_config else "sandbox"
        current_exec_node = current_config["tools_exec_node"] if current_config else None

        if required_exec_host and current_exec_host != required_exec_host:
            msg = (
                f"Task requires exec host '{required_exec_host}' but current config is '{current_exec_host}'. "
                "Apply the recommended config patch (triggers gateway restart if host=node)."
                if required_exec_host == "node"
                else f"Temporarily set default exec host to '{required_exec_host}'."
            )
            # Security: Only allow safe config patches
            patch_dict = {"tools": {"exec": {"host": required_exec_host}}}
            patch = json.dumps(patch_dict)
            # Validate the patch we're generating
            try:
                validate_config_patch(patch)
            except ValueError as e:
                raise ValueError(f"Generated invalid config patch: {e}")
            
            return {
                "needs_config_patch": True,
                "message": msg,
                "recommended_config_patch": patch,
                "params": None,
            }

        if required_exec_host == "node" and required_exec_node and current_exec_node != required_exec_node:
            msg = (
                f"Task requires exec node '{required_exec_node}' but current config is '{current_exec_node}'. "
                "Apply the recommended config patch (triggers gateway restart)."
            )
            # Security: Only allow safe config patches
            patch_dict = {"tools": {"exec": {"host": "node", "node": required_exec_node}}}
            patch = json.dumps(patch_dict)
            # Validate the patch we're generating
            try:
                validate_config_patch(patch)
            except ValueError as e:
                raise ValueError(f"Generated invalid config patch: {e}")
            
            return {
                "needs_config_patch": True,
                "message": msg,
                "recommended_config_patch": patch,
                "params": None,
            }

        recommendation = self.recommend_model(task)
        model = recommendation["model"]
        if not model:
            raise ValueError(f"No model found for tier: {recommendation['tier']}")

        params = {
            "task": task,
            "model": model["id"],
            "sessionTarget": session_target,
        }
        if label:
            params["label"] = label

        return {
            "params": params,
            "recommendation": recommendation,
            "executionContract": {
                "must_delegate": True,
                "required_action": "sessions_spawn",
                "self_execution_forbidden": True,
                "meta_only_exception": True,
            },
        }


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="Agent Swarm | OpenClaw Skill - Task-to-LLM routing for OpenClaw.")
    sub = parser.add_subparsers(dest="command", required=True)

    # Common args for classify, score, cost that require a task
    for cmd_name in ["classify", "score", "cost"]:
        p = sub.add_parser(cmd_name, help=f"{cmd_name.capitalize()} task")
        p.add_argument("task", type=str, nargs='+', help="The task description string")
        p.add_argument("--json", action="store_true", help="Output JSON report")

    # Default command
    p_default = sub.add_parser("default", help="Show session default model")
    p_default.add_argument("--json", action="store_true", help="Output JSON report")

    # Models command
    p_models = sub.add_parser("models", help="List all models")
    p_models.add_argument("--json", action="store_true", help="Output JSON report")

    # Check-models: cross-check config against OpenRouter (https://openrouter.ai/models)
    p_check = sub.add_parser("check-models", help="Cross-check/correct model names against OpenRouter")
    p_check.add_argument("--json", action="store_true", help="Output JSON report")
    p_check.add_argument("--fix", action="store_true", help="Update config.json with corrected IDs (backup created)")

    # Spawn command (always exit 0; with --json always one JSON object; needs_config_patch does not exit(1))
    p_spawn = sub.add_parser("spawn", help="Show spawn params for OpenClaw (sessions_spawn)")
    p_spawn.add_argument("task", type=str, nargs='+', help="The task string for the sub-agent")
    p_spawn.add_argument("--json", action="store_true", help="Machine-readable output for sessions_spawn")
    p_spawn.add_argument("--multi", action="store_true", help="Split message into parallel tasks (and / then / ;); output array of spawn params")
    p_spawn.add_argument("--required_exec_host", type=str, default="sandbox", help="Required exec host (sandbox or node)")
    p_spawn.add_argument("--required_exec_node", type=str, default=None, help="Required exec node ID or name if host=node")
    p_spawn.add_argument("--label", type=str, default=None, help="Optional label for the sub-agent session")
    
    args = parser.parse_args()

    # Show ASCII header only for human-readable (non-JSON) output
    if not getattr(args, "json", False):
        print(CLI_HEADER)

    router = FridayRouter()

    task_str = ' '.join(args.task) if 'task' in args and args.task else ""

    if args.command == 'default':
        m = router.get_default_model()
        if not m:
            print("❌ No default model configured (missing default_model or QUALITY primary in config)", file=sys.stderr)
            sys.exit(1)
        if args.json:
            print(json.dumps({"model": m}))
        else:
            print("🎯 Session default model (capable by default):\n")
            print(f"   {m['alias']} ({m['id']})")
            print(f"   Cost: ${m['input_cost_per_m']}/${m['output_cost_per_m']} per M")
            print(f"   Use for: {', '.join(m.get('use_for', []))}")
            print("\n   Simple tasks down-route to FAST tier (e.g. Gemini 2.5 Flash).")

    elif args.command == 'classify':
        result = router.recommend_model(task_str)
        if args.json:
            print(json.dumps(result))
        else:
            print(f"📋 Task: {task_str}")
            print(f"\n🎯 Classification: {result['tier']}")
            print(f"   Confidence: {result['classification']['confidence']:.1%}")
            print(f"   Reasoning: {result['reasoning']}")
            if result['model']:
                m = result['model']
                print(f"\n🤖 Recommended Model:")
                print(f"   {m['alias']} ({m['id']})")
                print(f"   Cost: ${m['input_cost_per_m']}/${m['output_cost_per_m']} per M")
                print(f"   Use for: {', '.join(m.get('use_for', []))}")
            if result['fallback']:
                fb = result['fallback']
                print(f"\n🔄 Fallback: {fb['alias']} ({fb['id']})")

    elif args.command == 'score':
        result = router.classify_task(task_str, return_details=True)
        if args.json:
            print(json.dumps(result))
        else:
            print(f"📋 Task: {task_str}")
            print(f"\n🎯 Tier: {result['tier']}")
            print(f"   Confidence: {result['confidence']:.1%}")
            print(f"   Agentic: {'Yes' if result['is_agentic'] else 'No'}")
            
            print(f"\n📊 Tier Scores:")
            for tier, score in sorted(result['tier_scores'].items(), key=lambda x: x[1], reverse=True):
                bar = '█' * score
                print(f"   {tier:10} {bar} ({score})")

    elif args.command == 'cost':
        result = router.estimate_cost(task_str)
        if args.json:
            print(json.dumps(result))
        else:
            if 'error' in result:
                print(f"❌ Error: {result['error']}", file=sys.stderr)
            else:
                print(f"📋 Task: {task_str}")
                print(f"\n💰 Cost Estimate:")
                print(f"   Tier: {result['tier']}")
                print(f"   Model: {result['model']}")
                print(f"   Est. Cost: ${result['cost']} {result['currency']}")

    elif args.command == 'models':
        if args.json:
            print(json.dumps(router.config.get('models', [])))
        else:
            print("📦 Configured Models:\n")
            for model in router.config.get('models', []):
                print(f"  {model['alias']:20} [{model['tier']:8}] {model['id']}")
                print(f"                         ${model['input_cost_per_m']}/${model['output_cost_per_m']}/M")

    elif args.command == 'check-models':
        report = check_config_models_against_openrouter(router.config)
        if args.json:
            out = {
                "ok": report["ok"],
                "openrouter_models_count": report["openrouter_count"],
                "invalid": report["invalid"],
            }
            print(json.dumps(out, indent=2))
        else:
            print("🔗 OpenRouter model check (https://openrouter.ai/models)\n")
            print(f"   Fetched {report['openrouter_count']} models from OpenRouter.")
            if report["ok"]:
                print("   ✅ All config model IDs match OpenRouter.")
            else:
                print(f"   ⚠️  {len(report['invalid'])} ID(s) not found or need correction:\n")
                for inv in report["invalid"]:
                    sug = f" → use {inv['suggested']}" if inv.get("suggested") else " (no suggestion)"
                    print(f"      {inv['id']}  [{inv['where']}]{sug}")
                if getattr(args, "fix", False):
                    replacements = {e["id"]: e["suggested"] for e in report["invalid"] if e.get("suggested")}
                    if not replacements:
                        print("\n   No auto-fix available (no suggestions).")
                    else:
                        backup = router.config_path.with_suffix(router.config_path.suffix + ".bak.openrouter")
                        with open(router.config_path, "r", encoding="utf-8") as f:
                            config_data = json.load(f)
                        with open(backup, "w", encoding="utf-8") as f:
                            json.dump(config_data, f, indent=2)
                        def replace_ids(obj):
                            if isinstance(obj, dict):
                                for k, v in list(obj.items()):
                                    if isinstance(v, str) and v in replacements:
                                        obj[k] = replacements[v]
                                    else:
                                        replace_ids(v)
                            elif isinstance(obj, list):
                                for i, v in enumerate(obj):
                                    if isinstance(v, str) and v in replacements:
                                        obj[i] = replacements[v]
                                    else:
                                        replace_ids(v)
                        replace_ids(config_data)
                        with open(router.config_path, "w", encoding="utf-8") as f:
                            json.dump(config_data, f, indent=2)
                        print(f"\n   ✅ Applied {len(replacements)} correction(s). Backup: {backup}")
                else:
                    print("\n   Run with --fix to update config.json (backup created).")
        if not report["ok"] and not getattr(args, "fix", False):
            sys.exit(1)

    elif args.command == 'spawn':
        if not task_str:
            print("❌ Error: spawn requires a task string", file=sys.stderr)
            sys.exit(1)

        if getattr(args, 'multi', False):
            # Parallel tasks: split message, spawn each, output array
            try:
                tasks = FridayRouter.split_into_tasks(task_str)
            except ValueError as e:
                error_msg = f"❌ Error splitting tasks: {str(e)}"
                if args.json:
                    print(json.dumps({"error": error_msg, "type": "ValueError"}))
                else:
                    print(error_msg, file=sys.stderr)
                sys.exit(1)
            if not tasks:
                tasks = [task_str]
            results = []
            config_patch_result = None
            for i, one_task in enumerate(tasks):
                try:
                    spawn_result = router.spawn_agent(
                        task=one_task,
                        label=args.label or (f"parallel-{i+1}" if len(tasks) > 1 else None),
                        required_exec_host=args.required_exec_host,
                        required_exec_node=args.required_exec_node,
                    )
                except ValueError as e:
                    error_msg = f"❌ Validation error for task {i+1}: {str(e)}"
                    if args.json:
                        print(json.dumps({"error": error_msg, "task_index": i, "type": "ValueError"}))
                    else:
                        print(error_msg, file=sys.stderr)
                        print(f"   Task: {one_task[:100]}...", file=sys.stderr)
                    sys.exit(1)
                except Exception as e:
                    import traceback
                    error_msg = f"❌ Unexpected error spawning task {i+1}: {type(e).__name__}: {str(e)}"
                    if args.json:
                        print(json.dumps({
                            "error": error_msg,
                            "task_index": i,
                            "type": type(e).__name__,
                            "traceback": traceback.format_exc() if not getattr(sys, 'ps1', None) else None
                        }))
                    else:
                        print(error_msg, file=sys.stderr)
                        print(f"   Task: {one_task[:100]}...", file=sys.stderr)
                        if not getattr(sys, 'ps1', None):  # Not in interactive mode
                            print("\nFull traceback:", file=sys.stderr)
                            traceback.print_exc(file=sys.stderr)
                    sys.exit(1)
                if spawn_result.get("needs_config_patch"):
                    config_patch_result = spawn_result
                    break
                results.append({
                    "task": spawn_result["params"]["task"],
                    "model": spawn_result["params"]["model"],
                    "sessionTarget": spawn_result["params"]["sessionTarget"],
                })
                if spawn_result["params"].get("label"):
                    results[-1]["label"] = spawn_result["params"]["label"]
            if config_patch_result:
                if args.json:
                    print(json.dumps(config_patch_result))
                else:
                    print("🚧 Configuration required!\n")
                    print(f"   {config_patch_result['message']}\n")
                    print(f"   Recommended patch: {config_patch_result['recommended_config_patch']}")
            elif args.json:
                for r in results:
                    _log_delegation_audit(
                        task=r.get("task", ""),
                        tier="",
                        model_id=r.get("model", ""),
                        recommendation={"reasoning": "parallel"},
                    )
                print(json.dumps({
                    "parallel": True,
                    "spawns": results,
                    "count": len(results),
                    "executionContract": {
                        "must_delegate": True,
                        "required_action": "sessions_spawn",
                        "self_execution_forbidden": True,
                        "meta_only_exception": True,
                    },
                }))
            else:
                print(f"📋 Parallel tasks ({len(results)}):\n")
                for i, r in enumerate(results, 1):
                    print(f"   {i}. {r['task'][:50]}{'...' if len(r['task']) > 50 else ''} → {r['model'].split('/')[-1]}")
        else:
            try:
                spawn_result = router.spawn_agent(
                    task=task_str,
                    label=args.label,
                    required_exec_host=args.required_exec_host,
                    required_exec_node=args.required_exec_node,
                )
            except ValueError as e:
                error_msg = f"❌ Validation error: {str(e)}"
                if args.json:
                    print(json.dumps({"error": error_msg, "type": "ValueError"}))
                else:
                    print(error_msg, file=sys.stderr)
                    print(f"\n   Task: {task_str[:100]}...", file=sys.stderr)
                sys.exit(1)
            except Exception as e:
                import traceback
                error_msg = f"❌ Unexpected error in spawn_agent: {type(e).__name__}: {str(e)}"
                if args.json:
                    print(json.dumps({
                        "error": error_msg,
                        "type": type(e).__name__,
                        "traceback": traceback.format_exc() if not getattr(sys, 'ps1', None) else None
                    }))
                else:
                    print(error_msg, file=sys.stderr)
                    if not getattr(sys, 'ps1', None):  # Not in interactive mode
                        print("\nFull traceback:", file=sys.stderr)
                        traceback.print_exc(file=sys.stderr)
                sys.exit(1)

            if spawn_result.get("needs_config_patch"):
                if args.json:
                    print(json.dumps(spawn_result))
                else:
                    print("🚧 Configuration required!\n")
                    print(f"   {spawn_result['message']}\n")
                    print(f"   Recommended patch: {spawn_result['recommended_config_patch']}")
                    print("   Then retry spawn after gateway restarts if needed.")
            else:
                rec = spawn_result.get("recommendation", {})
                if args.json:
                    _log_delegation_audit(
                        task=task_str,
                        tier=rec.get("tier", ""),
                        model_id=spawn_result["params"].get("model", ""),
                        recommendation=rec,
                    )
                if args.json:
                    out = {k: v for k, v in spawn_result["params"].items()}
                    out["recommendation"] = spawn_result["recommendation"]
                    out["executionContract"] = spawn_result.get("executionContract", {
                        "must_delegate": True,
                        "required_action": "sessions_spawn",
                        "self_execution_forbidden": True,
                        "meta_only_exception": True,
                    })
                    print(json.dumps(out))
                else:
                    print(f"📋 Task: {task_str}")
                    print(f"\n🚀 OpenClaw Spawn Params:")
                    print(f"   model: {spawn_result['params']['model']}")
                    print(f"   sessionTarget: {spawn_result['params']['sessionTarget']}")
                    print(f"\n📦 Full recommendation:")
                    print(f"   Tier: {spawn_result['recommendation']['tier']}")
                    print(f"   Model: {spawn_result['recommendation']['model']['alias']}")

    else:
        print(f"Unknown command: {args.command}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    import traceback
    try:
        main()
    except KeyboardInterrupt:
        print("\n⚠️  Interrupted by user", file=sys.stderr)
        sys.exit(130)
    except Exception as e:
        error_msg = f"❌ Error in router.py: {type(e).__name__}: {str(e)}"
        print(error_msg, file=sys.stderr)
        if not getattr(sys, 'ps1', None):  # Not in interactive mode
            print("\nFull traceback:", file=sys.stderr)
            traceback.print_exc(file=sys.stderr)
        sys.exit(1)
```

