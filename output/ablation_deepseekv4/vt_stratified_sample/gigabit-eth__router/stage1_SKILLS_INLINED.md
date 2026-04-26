---
name: switchboard
description: >
  Cost-optimize AI agent operations by routing tasks to appropriate models based on complexity.
  Use this skill when: (1) deciding which model to use for a task, (2) spawning sub-agents,
  (3) considering cost efficiency, (4) the current model feels like overkill for the task.
  Triggers: "model routing", "cost optimization", "which model", "too expensive", "spawn agent",
  "cheap model", "expensive", "tier 1", "tier 2", "tier 3".
---

# SwitchBoard

Route tasks to the cheapest model that can handle them. Most agent work is routine.

## Prerequisites

This skill requires an [OpenRouter](https://openrouter.ai/) API key for model routing. Add it to your OpenClaw user config:

```jsonc
// ~/.openclaw/openclaw.json
{
  "openrouter_api_key": "sk-or-v1-..."
}
```

Without this key, `/model` switching and `sessions_spawn` with non-default models will fail. Get a key at [openrouter.ai/keys](https://openrouter.ai/keys).

> **Privacy Note:** Some models listed in this skill (e.g., Aurora Alpha, Free Router) may log prompts and completions for provider training. **Do not route sensitive data** (API keys, passwords, private PII) through free or unmoderated models. Review model privacy policies at [openrouter.ai/docs](https://openrouter.ai/docs) before use.

## Core Principle

80% of agent tasks are janitorial. File reads, status checks, formatting, simple Q&A. These don't need expensive models. Reserve premium models for problems that actually require deep reasoning.

## Model Tiers

For OpenRouter-specific pricing and models, see [references/openrouter-models.md](references/openrouter-models.md).

### Tier 0: Free

| Model | Context | Tools | Best For |
|-------|---------|-------|----------|
| Aurora Alpha | 128K | ✅ | Zero-cost reasoning, cloaked community model |
| Free Router | 200K | ✅ | Auto-routes to best available free model |
| Step 3.5 Flash (free) | 256K | ✅ | Long-context reasoning at zero cost |

*Free models have rate limits and variable availability. Good for non-critical background tasks.*

### Tier 1: Cheap ($0.02-0.50/M tokens)

| Model | Input | Output | Context | Tools | Best For |
|-------|-------|--------|---------|-------|----------|
| Qwen3 Coder Next | $0.07 | $0.30 | 262K | ✅ | Agentic coding, MoE 80B/3B active |
| Gemini 2.0 Flash Lite | $0.07 | $0.30 | 1M | ✅ | High volume, massive context |
| Gemini 2.0 Flash | $0.10 | $0.40 | 1M | ✅ | General routine with long context |
| GPT-4o-mini | $0.15 | $0.60 | 128K | ✅ | Quick responses, reliable tool use |
| DeepSeek Chat | $0.30 | $1.20 | 164K | ✅ | General routine work |
| Claude 3 Haiku | $0.25 | $1.25 | 200K | ✅ | Fast tool use, structured output |
| Kimi K2.5 | $0.45 | $2.20 | 262K | ✅ | Multimodal, visual coding, agentic |

### Tier 2: Mid ($1-5/M tokens)

| Model | Input | Output | Context | Tools | Best For |
|-------|-------|--------|---------|-------|----------|
| o3-mini | $1.10 | $4.40 | 200K | ✅ | Reasoning on a budget |
| Gemini 2.5 Pro | $1.25 | $10.00 | 1M | ✅ | Long context, large codebase work |
| GPT-4o | $2.50 | $10.00 | 128K | ✅ | Multimodal tasks |
| Claude Sonnet | $3.00 | $15.00 | 1M | ✅ | Balanced performance, agentic |

### Tier 3: Premium ($5+/M tokens)

| Model | Input | Output | Context | Tools | Best For |
|-------|-------|--------|---------|-------|----------|
| Claude Opus 4.6 | $5.00 | $25.00 | 1M | ✅ | Complex reasoning, deep context |
| o1 | $15.00 | $60.00 | 200K | ✅ | Multi-step reasoning |
| GPT-4.5 | $75.00 | $150.00 | 128K | ✅ | Frontier tasks |

*Prices as of Feb 2026. Check provider docs for current rates. Context = max context window. Tools = function calling support.*

## Task Classification

Before executing any task, classify it:

### ROUTINE → Use Tier 1

**Characteristics:**
- Single-step operations
- Clear, unambiguous instructions
- No judgment required
- Deterministic output expected

**Examples:**
- File read/write operations
- Status checks and health monitoring
- Simple lookups (time, weather, definitions)
- Formatting and restructuring text
- List operations (filter, sort, transform)
- API calls with known parameters
- Heartbeat and cron tasks
- URL fetching and basic parsing

### MODERATE → Use Tier 2

**Characteristics:**
- Multi-step but well-defined
- Some synthesis required
- Standard patterns apply
- Quality matters but isn't critical

**Examples:**
- Code generation (standard patterns)
- Summarization and synthesis
- Draft writing (emails, docs, messages)
- Data analysis and transformation
- Multi-file operations
- Tool orchestration
- Code review (non-security)
- Search and research tasks

### COMPLEX → Use Tier 3

**Characteristics:**
- Novel problem solving required
- Multiple valid approaches
- Nuanced judgment calls
- High stakes or irreversible
- Previous attempts failed

**Examples:**
- Multi-step debugging
- Architecture and design decisions
- Security-sensitive code review
- Tasks where cheaper model already failed
- Ambiguous requirements needing interpretation
- Long-context reasoning (>50K tokens)
- Creative work requiring originality
- Adversarial or edge-case handling

## Decision Algorithm

```
function selectModel(task):
  # Rule 1: Escalation override
  if task.previousAttemptFailed:
    return nextTierUp(task.previousModel)

  # Rule 2: Hard constraints (filter before cost)
  candidates = ALL_MODELS
  if task.requiresToolUse:
    candidates = candidates.filter(m => m.supportsTools)
  if task.estimatedTokens > 128_000:
    candidates = candidates.filter(m => m.contextWindow >= task.estimatedTokens)
  if task.requiresMultimodal:
    candidates = candidates.filter(m => m.supportsImages)

  # Rule 3: Latency constraint
  if task.isRealTime or task.inAgentLoop:
    candidates = candidates.filter(m => m.latencyTier <= "fast")

  # Rule 4: Complexity classification
  if task.hasSignal("debug", "architect", "design", "security"):
    return cheapestIn(candidates, TIER_3)
  if task.hasSignal("summarize", "analyze", "refactor"):
    return cheapestIn(candidates, TIER_2)

  complexity = classifyTask(task)
  if complexity == ROUTINE:
    return cheapestIn(candidates, TIER_1)
  elif complexity == MODERATE:
    return cheapestIn(candidates, TIER_2)
  else:
    return cheapestIn(candidates, TIER_3)
```

> **Note:** "write", "read", "code" alone are poor routing signals — `"write a file"` is Tier 1: work, not Tier 2. Classify based on the *task structure*, not individual keywords.

## Latency Considerations

Cost isn't the only axis. For real-time agent loops, latency matters:

| Tier | Typical TTFT | Throughput | Use When |
|------|-------------|------------|----------|
| Free | 1-5s | Variable | Background tasks, not time-sensitive |
| Tier 1 | 200-800ms | 50-100 tok/s | Agent loops, real-time pipelines |
| Tier 2 | 500ms-2s | 30-80 tok/s | Interactive sessions, async work |
| Tier 3 | 1-10s | 10-40 tok/s | One-shot complex tasks, async only |

*TTFT = Time To First Token. Reasoning models (o1, o3-mini) have high TTFT due to thinking time but are worth it for hard problems.*

**Rule of thumb:** If the agent is waiting in a loop for a response before the next action, use Tier 1. If the task is fire-and-forget, cost matters more than speed.

## Behavioral Rules

### For Main Session

1. Default to Tier 2 for interactive work
2. Suggest downgrade when doing routine work: "This is routine - I can handle this on a cheaper model or spawn a sub-agent."
3. Request upgrade when stuck: "This needs more reasoning power. Switching to [premium model]."

### For Sub-Agents

1. Default to Tier 1 unless task is clearly moderate+
2. Batch similar tasks to amortize overhead
3. Report failures back to parent for escalation
4. Check context window limits before dispatching — don't send 200K tokens to a 32K model

### For Automated Tasks

1. Heartbeats/monitoring → Always Tier 1 (or Free if available)
2. Scheduled reports → Tier 1 or 2 based on complexity
3. Alert responses → Start Tier 2, escalate if needed
4. Background data fetching → Free tier when non-critical

## Communication Patterns

When suggesting model changes, use clear language:

**Downgrade suggestion:**
> "This looks like routine file work. Want me to spawn a sub-agent on DeepSeek for this? Same result, fraction of the cost."

**Upgrade request:**
> "I'm hitting the limits of what I can figure out here. This needs Opus-level reasoning. Switching up."

**Explaining hierarchy:**
> "I'm running the heavy analysis on Sonnet while sub-agents fetch the data on DeepSeek. Keeps costs down without sacrificing quality where it matters."

## Cost Impact

Assuming 100K tokens/day average usage:

| Strategy | Monthly Cost | Notes |
|----------|--------------|-------|
| Pure Opus 4.6 | ~$75 | Maximum capability, lower than old Opus |
| Pure Sonnet | ~$45 | Good default for most work |
| Pure DeepSeek | ~$9 | Cheap but limited on hard problems |
| Pure Qwen3 Coder | ~$2 | Cheapest viable for coding agents |
| Hierarchy (80/15/5) | ~$12 | Best of all worlds |
| With Free tier (85/10/4/1) | ~$8 | Aggressive optimization |

The 80/15/5 split:
- 80% routine tasks on Tier 1 (~$4)
- 15% moderate tasks on Tier 2 (~$5)
- 5% complex tasks on Tier 3 (~$3)

Result: 6-10x cost reduction vs pure premium, with equivalent quality on complex tasks.

## OpenClaw Integration

### Session Model Switching

```yaml
# config.yml - set your default session model
model: anthropic/claude-sonnet-4

# Mid-session, switch down for routine work
/model deepseek/deepseek-chat

# Switch up when you hit a wall
/model anthropic/claude-opus-4
```

### Spawning Sub-Agents

```yaml
# Batch routine tasks on cheap models
sessions_spawn:
  task: "Fetch and parse these 50 URLs"
  model: deepseek/deepseek-chat

# Use Qwen3 Coder for file-heavy agent work
sessions_spawn:
  task: "Refactor these test files to use the new helper"
  model: qwen/qwen3-coder-next

# Free tier for non-critical background jobs
sessions_spawn:
  task: "Check health of all endpoints and log status"
  model: openrouter/free
```

### Recommended OpenClaw Defaults

| Task Type | Model | Why |
|-----------|-------|-----|
| Main interactive session | `claude-sonnet-4` | Best balance of quality and cost |
| File ops, fetches, formatting | `deepseek/deepseek-chat` | Cheap, reliable |
| Agentic coding sub-tasks | `qwen/qwen3-coder-next` | $0.07/M, 262K context, tool use |
| Background monitoring | `openrouter/free` | Zero cost |
| Stuck / complex debugging | `anthropic/claude-opus-4` | Escalate only when needed |

## Anti-Patterns

**DON'T:**
- Leave your session on Opus when the task is clearly routine — `/model deepseek` exists for a reason
- Spawn sub-agents without specifying a model — they inherit the session model, which is usually Tier 2
- Use Tier 3 for `sessions_spawn` tasks like file parsing, URL fetching, or status checks
- Forget context window limits — spawning a 200K-token task on a 32K model will silently truncate
- Run recurring or scheduled tasks on anything above Tier 1

**DO:**
- Set `model: anthropic/claude-sonnet-4` as your `config.yml` default — good baseline
- Always set an explicit `model` field in `sessions_spawn` — default to `deepseek/deepseek-chat` or `qwen/qwen3-coder-next`
- `/model` switch down the moment you realize the current task is janitorial
- `/model` switch up the moment you're stuck — don't waste tokens retrying on a weak model
- Use `openrouter/free` for fire-and-forget background checks

## Extending This Skill

Optimize your switchboard over time:

1. **Track your actual spend** — review your OpenRouter dashboard weekly to see which models are burning tokens
2. **Add your own routing signals** — if your workflow has domain terms (e.g., "settlement", "pricing", "vault"), map them to tiers
3. **Tune the 80/15/5 split** — if you find yourself escalating more than 5% of tasks, your classification may be too aggressive
4. **Pin model versions** — when a cheap model works well for you, pin the version (e.g., `deepseek/deepseek-chat-v3.1`) so provider updates don't break your flow
5. **Set OpenRouter budget alerts** — catch runaway premium usage before it compounds

## [Additional Markdown]

### references/openrouter-models.md

# OpenRouter Models Reference

*Generated: February 2026*

*Total models: 340*

This file contains OpenRouter-specific model information for cost-optimized routing decisions.

## Pricing Format

All prices in USD per million tokens.

## Quick Picks by Use Case

### Cheapest for Routine Tasks (Tier 1)
- **File I/O, simple Q&A:** google/gemini-2.0-flash-lite-001 ($0.07/M)
- **Code snippets:** deepseek/deepseek-chat ($0.30/M)
- **Quick responses:** openai/gpt-4o-mini ($0.15/M)
- **Tool use:** anthropic/claude-3-haiku ($0.25/M)

### Balanced Performance (Tier 2)
- **General work:** anthropic/claude-sonnet-4 ($3.00/M)
- **Multimodal:** openai/gpt-4o ($2.50/M)
- **Long context:** google/gemini-2.5-pro ($1.25/M)

### Complex Reasoning (Tier 3)
- **Budget reasoning:** openai/o3-mini ($1.10/M input)
- **Best reasoning:** anthropic/claude-opus-4 ($15.00/M)
- **Frontier:** openai/gpt-4.5-preview ($75.00/M)

## Free Models

| Model ID | Input | Output | Context |
|----------|-------|--------|----------|
| openrouter/aurora-alpha | $0.00 | $0.00 | 128,000 |
| openrouter/free | $0.00 | $0.00 | 200,000 |
| stepfun/step-3.5-flash:free | $0.00 | $0.00 | 256,000 |
| ... and 28 more |

## Tier 1: Budget Models (<$0.50/M tokens)

| Model ID | Input | Output | Context |
|----------|-------|--------|----------|
| liquid/lfm2-8b-a1b | $0.01 | $0.02 | 32,768 |
| google/gemma-3-4b-it | $0.02 | $0.07 | 96,000 |
| meta-llama/llama-3.2-3b-instruct | $0.02 | $0.02 | 131,072 |
| deepseek/deepseek-r1-distill-llama-70b | $0.03 | $0.11 | 131,072 |
| openai/gpt-oss-120b | $0.04 | $0.19 | 131,072 |
| google/gemma-3-27b-it | $0.04 | $0.15 | 128,000 |
| meta-llama/llama-3.2-11b-vision-instruct | $0.05 | $0.05 | 131,072 |
| qwen/qwen-turbo | $0.05 | $0.20 | 131,072 |
| google/gemini-2.0-flash-lite-001 | $0.07 | $0.30 | 1,048,576 |
| meta-llama/llama-4-scout | $0.08 | $0.30 | 327,680 |
| stepfun/step-3.5-flash | $0.10 | $0.30 | 256,000 |
| google/gemini-2.0-flash-001 | $0.10 | $0.40 | 1,048,576 |
| meta-llama/llama-3.3-70b-instruct | $0.10 | $0.32 | 131,072 |
| deepseek/deepseek-chat-v3.1 | $0.15 | $0.75 | 32,768 |
| openai/gpt-4o-mini | $0.15 | $0.60 | 128,000 |
| deepseek/deepseek-chat | $0.30 | $1.20 | 163,840 |
| ... and 100+ more |

## Tier 2: Mid-Range Models ($0.50-5/M tokens)

| Model ID | Input | Output | Context |
|----------|-------|--------|----------|
| google/gemini-2.5-pro | $1.25 | $10.00 | 1,048,576 |
| openai/gpt-4o | $2.50 | $10.00 | 128,000 |
| anthropic/claude-sonnet-4 | $3.00 | $15.00 | 1,000,000 |
| openai/o3-mini | $1.10 | $4.40 | 200,000 |
| x-ai/grok-3 | $3.00 | $15.00 | 131,072 |
| ... and 80+ more |

## Tier 3: Premium Models ($5+/M tokens)

| Model ID | Input | Output | Context |
|----------|-------|--------|----------|
| anthropic/claude-3.5-sonnet | $6.00 | $30.00 | 200,000 |
| openai/o1 | $15.00 | $60.00 | 200,000 |
| anthropic/claude-opus-4 | $15.00 | $75.00 | 200,000 |
| openai/gpt-4.5-preview | $75.00 | $150.00 | 128,000 |
| openai/o1-pro | $150.00 | $600.00 | 200,000 |
| ... and 20+ more |

---

*For the complete list of all 340 models, see the accompanying `openrouter-models.json` file.*

*Prices per million tokens. Verify current rates at https://openrouter.ai/docs#models*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gigabit-eth",
  "slug": "router",
  "displayName": "SwitchBoard",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771229013916,
    "commit": "https://github.com/openclaw/skills/commit/a25ec5a9e0b67554a75a55d97cb6e30c0406eb6a"
  },
  "history": []
}
```

### manifest.json

```json
{
    "id": "switchboard",
    "name": "SwitchBoard",
    "version": "1.0.2",
    "description": "Cost-optimize AI agent operations by routing tasks to appropriate models based on complexity",
    "author": "digitalhustla",
    "homepage": "https://optionns.com",
    "repository": "https://github.com/optionnsprime/optionns-trader",
    "system_binaries": [],
    "environment": {
        "required": [
            {
                "name": "OPENROUTER_API_KEY",
                "description": "OpenRouter API key for model routing and sub-agent spawning (get at openrouter.ai/keys)",
                "config_path": "~/.openclaw/openclaw.json",
                "config_field": "openrouter_api_key"
            }
        ],
        "optional": []
    },
    "persistence": [],
    "network_endpoints": [
        "https://openrouter.ai/api/*"
    ],
    "privacy_notes": [
        "Some models listed in this skill (e.g., Aurora Alpha, Free Router) may log prompts and completions for provider training or improvement.",
        "Do not route sensitive data (API keys, passwords, private PII) through free or unmoderated models.",
        "Review the model privacy policies at openrouter.ai/docs before using."
    ],
    "files": [
        {
            "name": "SKILL.md",
            "path": "SKILL.md",
            "type": "file",
            "language": "markdown",
            "size": "11.9 KB",
            "description": "OpenClaw skill definition with model tiers, decision algorithm, and integration guide"
        },
        {
            "name": "skill.json",
            "path": "skill.json",
            "type": "file",
            "language": "json",
            "size": "2.0 KB",
            "description": "Package metadata and configuration"
        },
        {
            "name": "references",
            "path": "references",
            "type": "directory",
            "children": [
                {
                    "name": "openrouter-models.md",
                    "path": "references/openrouter-models.md",
                    "type": "file",
                    "language": "markdown",
                    "size": "3.2 KB",
                    "description": "Curated OpenRouter model reference by tier"
                },
                {
                    "name": "openrouter-models.json",
                    "path": "references/openrouter-models.json",
                    "type": "file",
                    "language": "json",
                    "size": "46.1 KB",
                    "description": "Full OpenRouter model catalog snapshot (340+ models)"
                }
            ]
        }
    ]
}
```

### references/openrouter-models.json

```json
{
  "data": [
    {
      "id": "minimax/minimax-m2.5",
      "canonical_slug": "minimax/minimax-m2.5-20260211",
      "hugging_face_id": "MiniMaxAI/MiniMax-M2.5",
      "name": "MiniMax: MiniMax M2.5",
      "created": 1770908502,
      "description": "MiniMax-M2.5 is a SOTA large language model designed for real-world productivity. Trained in a diverse range of complex real-world digital working environments, M2.5 builds upon the coding expertise of M2.1 to extend into general office work, reaching fluency in generating and operating Word, Excel, and Powerpoint files, context switching between diverse software environments, and working across different agent and human teams. Scoring 80.2% on SWE-Bench Verified, 51.3% on Multi-SWE-Bench, and 76.3% on BrowseComp, M2.5 is also more token efficient than previous generations, having been trained to optimize its actions and output through planning.",
      "context_length": 196608,
      "architecture": {
        "modality": "text->text",
        "input_modalities": [
          "text"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.0000002",
        "completion": "0.000001"
      },
      "top_provider": {
        "context_length": 196608,
        "max_completion_tokens": 131072,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "frequency_penalty",
        "include_reasoning",
        "logit_bias",
        "logprobs",
        "max_tokens",
        "presence_penalty",
        "reasoning",
        "repetition_penalty",
        "response_format",
        "seed",
        "stop",
        "structured_outputs",
        "temperature",
        "tool_choice",
        "tools",
        "top_k",
        "top_logprobs",
        "top_p"
      ],
      "default_parameters": {
        "temperature": 1,
        "top_p": 0.95,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "z-ai/glm-5",
      "canonical_slug": "z-ai/glm-5-20260211",
      "hugging_face_id": "zai-org/GLM-5",
      "name": "Z.ai: GLM 5",
      "created": 1770829182,
      "description": "GLM-5 is Z.ai’s flagship open-source foundation model engineered for complex systems design and long-horizon agent workflows. Built for expert developers, it delivers production-grade performance on large-scale programming tasks, rivaling leading closed-source models. With advanced agentic planning, deep backend reasoning, and iterative self-correction, GLM-5 moves beyond code generation to full-system construction and autonomous execution.",
      "context_length": 204800,
      "architecture": {
        "modality": "text->text",
        "input_modalities": [
          "text"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.00000075",
        "completion": "0.00000255"
      },
      "top_provider": {
        "context_length": 204800,
        "max_completion_tokens": 131072,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "frequency_penalty",
        "include_reasoning",
        "logit_bias",
        "logprobs",
        "max_tokens",
        "min_p",
        "presence_penalty",
        "reasoning",
        "repetition_penalty",
        "response_format",
        "seed",
        "stop",
        "structured_outputs",
        "temperature",
        "tool_choice",
        "tools",
        "top_k",
        "top_logprobs",
        "top_p"
      ],
      "default_parameters": {
        "temperature": 1,
        "top_p": 0.95,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "qwen/qwen3-max-thinking",
      "canonical_slug": "qwen/qwen3-max-thinking-20260123",
      "hugging_face_id": null,
      "name": "Qwen: Qwen3 Max Thinking",
      "created": 1770671901,
      "description": "Qwen3-Max-Thinking is the flagship reasoning model in the Qwen3 series, designed for high-stakes cognitive tasks that require deep, multi-step reasoning. By significantly scaling model capacity and reinforcement learning compute, it delivers major gains in factual accuracy, complex reasoning, instruction following, alignment with human preferences, and agentic behavior.",
      "context_length": 262144,
      "architecture": {
        "modality": "text->text",
        "input_modalities": [
          "text"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Qwen",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.0000012",
        "completion": "0.000006"
      },
      "top_provider": {
        "context_length": 262144,
        "max_completion_tokens": 65536,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "include_reasoning",
        "max_tokens",
        "presence_penalty",
        "reasoning",
        "response_format",
        "seed",
        "structured_outputs",
        "temperature",
        "tool_choice",
        "tools",
        "top_p"
      ],
      "default_parameters": {
        "temperature": null,
        "top_p": null,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "openrouter/aurora-alpha",
      "canonical_slug": "openrouter/aurora-alpha",
      "hugging_face_id": "",
      "name": "Aurora Alpha",
      "created": 1770611225,
      "description": "This is a cloaked model provided to the community to gather feedback. A reasoning model designed for speed. It is built for coding assistants, real-time conversational applications, and agentic workflows.\n\nDefault reasoning effort is set to medium for fast responses. For agentic coding use cases, we recommend changing effort to high. \n\nNote: All prompts and completions for this model are logged by the provider and may be used to improve the model.",
      "context_length": 128000,
      "architecture": {
        "modality": "text->text",
        "input_modalities": [
          "text"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0",
        "completion": "0",
        "request": "0",
        "image": "0",
        "web_search": "0",
        "internal_reasoning": "0"
      },
      "top_provider": {
        "context_length": 128000,
        "max_completion_tokens": 50000,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "include_reasoning",
        "max_tokens",
        "reasoning",
        "reasoning_effort",
        "response_format",
        "structured_outputs",
        "temperature",
        "tool_choice",
        "tools"
      ],
      "default_parameters": {
        "temperature": null,
        "top_p": null,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "anthropic/claude-opus-4.6",
      "canonical_slug": "anthropic/claude-4.6-opus-20260205",
      "hugging_face_id": "",
      "name": "Anthropic: Claude Opus 4.6",
      "created": 1770219050,
      "description": "Opus 4.6 is Anthropic’s strongest model for coding and long-running professional tasks. It is built for agents that operate across entire workflows rather than single prompts, making it especially effective for large codebases, complex refactors, and multi-step debugging that unfolds over time. The model shows deeper contextual understanding, stronger problem decomposition, and greater reliability on hard engineering tasks than prior generations.\n\nBeyond coding, Opus 4.6 excels at sustained knowledge work. It produces near-production-ready documents, plans, and analyses in a single pass, and maintains coherence across very long outputs and extended sessions. This makes it a strong default for tasks that require persistence, judgment, and follow-through, such as technical design, migration planning, and end-to-end project execution.\n\nFor users upgrading from earlier Opus versions, see our [official migration guide here](https://openrouter.ai/docs/guides/guides/model-migrations/claude-4-6-opus)\n",
      "context_length": 1000000,
      "architecture": {
        "modality": "text+image->text",
        "input_modalities": [
          "text",
          "image"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Claude",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.000005",
        "completion": "0.000025",
        "web_search": "0.01",
        "input_cache_read": "0.0000005",
        "input_cache_write": "0.00000625"
      },
      "top_provider": {
        "context_length": 1000000,
        "max_completion_tokens": 128000,
        "is_moderated": true
      },
      "per_request_limits": null,
      "supported_parameters": [
        "include_reasoning",
        "max_tokens",
        "reasoning",
        "response_format",
        "stop",
        "structured_outputs",
        "temperature",
        "tool_choice",
        "tools",
        "top_k",
        "top_p",
        "verbosity"
      ],
      "default_parameters": {
        "temperature": null,
        "top_p": null,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "qwen/qwen3-coder-next",
      "canonical_slug": "qwen/qwen3-coder-next-2025-02-03",
      "hugging_face_id": "Qwen/Qwen3-Coder-Next",
      "name": "Qwen: Qwen3 Coder Next",
      "created": 1770164101,
      "description": "Qwen3-Coder-Next is an open-weight causal language model optimized for coding agents and local development workflows. It uses a sparse MoE design with 80B total parameters and only 3B activated per token, delivering performance comparable to models with 10 to 20x higher active compute, which makes it well suited for cost-sensitive, always-on agent deployment.\n\nThe model is trained with a strong agentic focus and performs reliably on long-horizon coding tasks, complex tool usage, and recovery from execution failures. With a native 256k context window, it integrates cleanly into real-world CLI and IDE environments and adapts well to common agent scaffolds used by modern coding tools. The model operates exclusively in non-thinking mode and does not emit <think> blocks, simplifying integration for production coding agents.",
      "context_length": 262144,
      "architecture": {
        "modality": "text->text",
        "input_modalities": [
          "text"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Qwen",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.00000007",
        "completion": "0.0000003",
        "input_cache_read": "0.000000035"
      },
      "top_provider": {
        "context_length": 262144,
        "max_completion_tokens": 65536,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "frequency_penalty",
        "logit_bias",
        "max_tokens",
        "min_p",
        "presence_penalty",
        "repetition_penalty",
        "response_format",
        "seed",
        "stop",
        "structured_outputs",
        "temperature",
        "tool_choice",
        "tools",
        "top_k",
        "top_p"
      ],
      "default_parameters": {
        "temperature": 1,
        "top_p": 0.95,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "openrouter/free",
      "canonical_slug": "openrouter/free",
      "hugging_face_id": "",
      "name": "Free Models Router",
      "created": 1769917427,
      "description": "The simplest way to get free inference. openrouter/free is a router that selects free models at random from the models available on OpenRouter. The router smartly filters for models that support features needed for your request such as image understanding, tool calling, structured outputs and more. ",
      "context_length": 200000,
      "architecture": {
        "modality": "text+image->text",
        "input_modalities": [
          "text",
          "image"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Router",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0",
        "completion": "0"
      },
      "top_provider": {
        "context_length": null,
        "max_completion_tokens": null,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "frequency_penalty",
        "include_reasoning",
        "max_tokens",
        "min_p",
        "presence_penalty",
        "reasoning",
        "repetition_penalty",
        "response_format",
        "seed",
        "stop",
        "structured_outputs",
        "temperature",
        "tool_choice",
        "tools",
        "top_k",
        "top_p"
      ],
      "default_parameters": {
        "temperature": null,
        "top_p": null,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "stepfun/step-3.5-flash:free",
      "canonical_slug": "stepfun/step-3.5-flash",
      "hugging_face_id": "stepfun-ai/Step-3.5-Flash",
      "name": "StepFun: Step 3.5 Flash (free)",
      "created": 1769728337,
      "description": "Step 3.5 Flash is StepFun's most capable open-source foundation model. Built on a sparse Mixture of Experts (MoE) architecture, it selectively activates only 11B of its 196B parameters per token. It is a reasoning model that is incredibly speed efficient even at long contexts.",
      "context_length": 256000,
      "architecture": {
        "modality": "text->text",
        "input_modalities": [
          "text"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0",
        "completion": "0"
      },
      "top_provider": {
        "context_length": 256000,
        "max_completion_tokens": 256000,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "frequency_penalty",
        "include_reasoning",
        "max_tokens",
        "reasoning",
        "stop",
        "temperature",
        "tools",
        "top_p"
      ],
      "default_parameters": {
        "temperature": null,
        "top_p": null,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "stepfun/step-3.5-flash",
      "canonical_slug": "stepfun/step-3.5-flash",
      "hugging_face_id": "stepfun-ai/Step-3.5-Flash",
      "name": "StepFun: Step 3.5 Flash",
      "created": 1769728337,
      "description": "Step 3.5 Flash is StepFun's most capable open-source foundation model. Built on a sparse Mixture of Experts (MoE) architecture, it selectively activates only 11B of its 196B parameters per token. It is a reasoning model that is incredibly speed efficient even at long contexts.",
      "context_length": 256000,
      "architecture": {
        "modality": "text->text",
        "input_modalities": [
          "text"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.0000001",
        "completion": "0.0000003",
        "input_cache_read": "0.00000002"
      },
      "top_provider": {
        "context_length": 256000,
        "max_completion_tokens": 256000,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "frequency_penalty",
        "include_reasoning",
        "max_tokens",
        "reasoning",
        "stop",
        "temperature",
        "tools",
        "top_p"
      ],
      "default_parameters": {
        "temperature": null,
        "top_p": null,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "arcee-ai/trinity-large-preview:free",
      "canonical_slug": "arcee-ai/trinity-large-preview",
      "hugging_face_id": "arcee-ai/Trinity-Large-Preview",
      "name": "Arcee AI: Trinity Large Preview (free)",
      "created": 1769552670,
      "description": "Trinity-Large-Preview is a frontier-scale open-weight language model from Arcee, built as a 400B-parameter sparse Mixture-of-Experts with 13B active parameters per token using 4-of-256 expert routing. \n\nIt excels in creative writing, storytelling, role-play, chat scenarios, and real-time voice assistance, better than your average reasoning model usually can. But we’re also introducing some of our newer agentic performance. It was trained to navigate well in agent harnesses like OpenCode, Cline, and Kilo Code, and to handle complex toolchains and long, constraint-filled prompts. \n\nThe architecture natively supports very long context windows up to 512k tokens, with the Preview API currently served at 128k context using 8-bit quantization for practical deployment. Trinity-Large-Preview reflects Arcee’s efficiency-first design philosophy, offering a production-oriented frontier model with open weights and permissive licensing suitable for real-world applications and experimentation.",
      "context_length": 131000,
      "architecture": {
        "modality": "text->text",
        "input_modalities": [
          "text"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0",
        "completion": "0",
        "request": "0",
        "image": "0",
        "web_search": "0",
        "internal_reasoning": "0"
      },
      "top_provider": {
        "context_length": 131000,
        "max_completion_tokens": null,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "max_tokens",
        "response_format",
        "structured_outputs",
        "temperature",
        "tools",
        "top_k",
        "top_p"
      ],
      "default_parameters": {
        "temperature": 0.8,
        "top_p": 0.8,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "moonshotai/kimi-k2.5",
      "canonical_slug": "moonshotai/kimi-k2.5-0127",
      "hugging_face_id": "moonshotai/Kimi-K2.5",
      "name": "MoonshotAI: Kimi K2.5",
      "created": 1769487076,
      "description": "Kimi K2.5 is Moonshot AI's native multimodal model, delivering state-of-the-art visual coding capability and a self-directed agent swarm paradigm. Built on Kimi K2 with continued pretraining over approximately 15T mixed visual and text tokens, it delivers strong performance in general reasoning, visual coding, and agentic tool-calling.",
      "context_length": 262144,
      "architecture": {
        "modality": "text+image->text",
        "input_modalities": [
          "text",
          "image"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.00000045",
        "completion": "0.0000022",
        "input_cache_read": "0.000000225"
      },
      "top_provider": {
        "context_length": 262144,
        "max_completion_tokens": 65535,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "frequency_penalty",
        "include_reasoning",
        "logit_bias",
        "logprobs",
        "max_tokens",
        "min_p",
        "parallel_tool_calls",
        "presence_penalty",
        "reasoning",
        "reasoning_effort",
        "repetition_penalty",
        "response_format",
        "seed",
        "stop",
        "structured_outputs",
        "temperature",
        "tool_choice",
        "tools",
        "top_k",
        "top_logprobs",
        "top_p"
      ],
      "default_parameters": {
        "temperature": null,
        "top_p": null,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "upstage/solar-pro-3:free",
      "canonical_slug": "upstage/solar-pro-3",
      "hugging_face_id": "",
      "name": "Upstage: Solar Pro 3 (free)",
      "created": 1769481200,
      "description": "Solar Pro 3 is Upstage's powerful Mixture-of-Experts (MoE) language model. With 102B total parameters and 12B active parameters per forward pass, it delivers exceptional performance while maintaining computational efficiency. Optimized for Korean with English and Japanese support.",
      "context_length": 128000,
      "architecture": {
        "modality": "text->text",
        "input_modalities": [
          "text"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0",
        "completion": "0"
      },
      "top_provider": {
        "context_length": 128000,
        "max_completion_tokens": null,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "include_reasoning",
        "max_tokens",
        "reasoning",
        "response_format",
        "structured_outputs",
        "temperature",
        "tool_choice",
        "tools"
      ],
      "default_parameters": {
        "temperature": null,
        "top_p": null,
        "frequency_penalty": null
      },
      "expiration_date": "2026-03-02"
    },
    {
      "id": "minimax/minimax-m2-her",
      "canonical_slug": "minimax/minimax-m2-her-20260123",
      "hugging_face_id": "",
      "name": "MiniMax: MiniMax M2-her",
      "created": 1769177239,
      "description": "MiniMax M2-her is a dialogue-first large language model built for immersive roleplay, character-driven chat, and expressive multi-turn conversations. Designed to stay consistent in tone and personality, it supports rich message roles (user_system, group, sample_message_user, sample_message_ai) and can learn from example dialogue to better match the style and pacing of your scenario, making it a strong choice for storytelling, companions, and conversational experiences where natural flow and vivid interaction matter most.",
      "context_length": 65536,
      "architecture": {
        "modality": "text->text",
        "input_modalities": [
          "text"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.0000003",
        "completion": "0.0000012",
        "input_cache_read": "0.00000003"
      },
      "top_provider": {
        "context_length": 65536,
        "max_completion_tokens": 2048,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "max_tokens",
        "temperature",
        "top_p"
      ],
      "default_parameters": {
        "temperature": 1,
        "top_p": 0.95,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "writer/palmyra-x5",
      "canonical_slug": "writer/palmyra-x5-20250428",
      "hugging_face_id": "",
      "name": "Writer: Palmyra X5",
      "created": 1769003823,
      "description": "Palmyra X5 is Writer's most advanced model, purpose-built for building and scaling AI agents across the enterprise. It delivers industry-leading speed and efficiency on context windows up to 1 million tokens, powered by a novel transformer architecture and hybrid attention mechanisms. This enables faster inference and expanded memory for processing large volumes of enterprise data, critical for scaling AI agents.",
      "context_length": 1040000,
      "architecture": {
        "modality": "text->text",
        "input_modalities": [
          "text"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.0000006",
        "completion": "0.000006"
      },
      "top_provider": {
        "context_length": 1040000,
        "max_completion_tokens": 8192,
        "is_moderated": true
      },
      "per_request_limits": null,
      "supported_parameters": [
        "max_tokens",
        "stop",
        "temperature",
        "top_k",
        "top_p"
      ],
      "default_parameters": {
        "temperature": null,
        "top_p": null,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "liquid/lfm-2.5-1.2b-thinking:free",
      "canonical_slug": "liquid/lfm-2.5-1.2b-thinking-20260120",
      "hugging_face_id": "LiquidAI/LFM2.5-1.2B-Thinking",
      "name": "LiquidAI: LFM2.5-1.2B-Thinking (free)",
      "created": 1768927527,
      "description": "LFM2.5-1.2B-Thinking is a lightweight reasoning-focused model optimized for agentic tasks, data extraction, and RAG—while still running comfortably on edge devices. It supports long context (up to 32K tokens) and is designed to provide higher-quality “thinking” responses in a small 1.2B model.",
      "context_length": 32768,
      "architecture": {
        "modality": "text->text",
        "input_modalities": [
          "text"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0",
        "completion": "0"
      },
      "top_provider": {
        "context_length": 32768,
        "max_completion_tokens": null,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "frequency_penalty",
        "include_reasoning",
        "max_tokens",
        "min_p",
        "presence_penalty",
        "reasoning",
        "repetition_penalty",
        "seed",
        "stop",
        "temperature",
        "top_k",
        "top_p"
      ],
      "default_parameters": {
        "temperature": null,
        "top_p": null,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "liquid/lfm-2.5-1.2b-instruct:free",
      "canonical_slug": "liquid/lfm-2.5-1.2b-instruct-20260120",
      "hugging_face_id": "LiquidAI/LFM2.5-1.2B-Instruct",
      "name": "LiquidAI: LFM2.5-1.2B-Instruct (free)",
      "created": 1768927521,
      "description": "LFM2.5-1.2B-Instruct is a compact, high-performance instruction-tuned model built for fast on-device AI. It delivers strong chat quality in a 1.2B parameter footprint, with efficient edge inference and broad runtime support.",
      "context_length": 32768,
      "architecture": {
        "modality": "text->text",
        "input_modalities": [
          "text"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0",
        "completion": "0"
      },
      "top_provider": {
        "context_length": 32768,
        "max_completion_tokens": null,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "frequency_penalty",
        "max_tokens",
        "min_p",
        "presence_penalty",
        "repetition_penalty",
        "seed",
        "stop",
        "temperature",
        "top_k",
        "top_p"
      ],
      "default_parameters": {
        "temperature": null,
        "top_p": null,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "openai/gpt-audio",
      "canonical_slug": "openai/gpt-audio",
      "hugging_face_id": "",
      "name": "OpenAI: GPT Audio",
      "created": 1768862569,
      "description": "The gpt-audio model is OpenAI's first generally available audio model. The new snapshot features an upgraded decoder for more natural sounding voices and maintains better voice consistency. Audio is priced at $32 per million input tokens and $64 per million output tokens.",
      "context_length": 128000,
      "architecture": {
        "modality": "text+audio->text+audio",
        "input_modalities": [
          "text",
          "audio"
        ],
        "output_modalities": [
          "text",
          "audio"
        ],
        "tokenizer": "GPT",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.0000025",
        "completion": "0.00001",
        "audio": "0.000032"
      },
      "top_provider": {
        "context_length": 128000,
        "max_completion_tokens": 16384,
        "is_moderated": true
      },
      "per_request_limits": null,
      "supported_parameters": [
        "frequency_penalty",
        "logit_bias",
        "logprobs",
        "max_tokens",
        "presence_penalty",
        "response_format",
        "seed",
        "stop",
        "structured_outputs",
        "temperature",
        "top_logprobs",
        "top_p"
      ],
      "default_parameters": {
        "temperature": null,
        "top_p": null,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "openai/gpt-audio-mini",
      "canonical_slug": "openai/gpt-audio-mini",
      "hugging_face_id": "",
      "name": "OpenAI: GPT Audio Mini",
      "created": 1768859419,
      "description": "A cost-efficient version of GPT Audio. The new snapshot features an upgraded decoder for more natural sounding voices and maintains better voice consistency. Input is priced at $0.60 per million tokens and output is priced at $2.40 per million tokens.",
      "context_length": 128000,
      "architecture": {
        "modality": "text+audio->text+audio",
        "input_modalities": [
          "text",
          "audio"
        ],
        "output_modalities": [
          "text",
          "audio"
        ],
        "tokenizer": "GPT",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.0000006",
        "completion": "0.0000024",
        "audio": "0.0000006"
      },
      "top_provider": {
        "context_length": 128000,
        "max_completion_tokens": 16384,
        "is_moderated": true
      },
      "per_request_limits": null,
      "supported_parameters": [
        "frequency_penalty",
        "logit_bias",
        "logprobs",
        "max_tokens",
        "presence_penalty",
        "response_format",
        "seed",
        "stop",
        "structured_outputs",
        "temperature",
        "top_logprobs",
        "top_p"
      ],
      "default_parameters": {
        "temperature": null,
        "top_p": null,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "z-ai/glm-4.7-flash",
      "canonical_slug": "z-ai/glm-4.7-flash-20260119",
      "hugging_face_id": "zai-org/GLM-4.7-Flash",
      "name": "Z.ai: GLM 4.7 Flash",
      "created": 1768833913,
      "description": "As a 30B-class SOTA model, GLM-4.7-Flash offers a new option that balances performance and efficiency. It is further optimized for agentic coding use cases, strengthening coding capabilities, long-horizon task planning, and tool collaboration, and has achieved leading performance among open-source models of the same size on several current public benchmark leaderboards.",
      "context_length": 202752,
      "architecture": {
        "modality": "text->text",
        "input_modalities": [
          "text"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.00000006",
        "completion": "0.0000004",
        "input_cache_read": "0.0000000100000002"
      },
      "top_provider": {
        "context_length": 202752,
        "max_completion_tokens": null,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "frequency_penalty",
        "include_reasoning",
        "max_tokens",
        "min_p",
        "presence_penalty",
        "reasoning",
        "repetition_penalty",
        "response_format",
        "seed",
        "stop",
        "structured_outputs",
        "temperature",
        "tool_choice",
        "tools",
        "top_k",
        "top_p"
      ],
      "default_parameters": {
        "temperature": 1,
        "top_p": 0.95,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "openai/gpt-5.2-codex",
      "canonical_slug": "openai/gpt-5.2-codex-20260114",
      "hugging_face_id": "",
      "name": "OpenAI: GPT-5.2-Codex",
      "created": 1768409315,
      "description": "GPT-5.2-Codex is an upgraded version of GPT-5.1-Codex optimized for software engineering and coding workflows. It is designed for both interactive development sessions and long, independent execution of complex engineering tasks. The model supports building projects from scratch, feature development, debugging, large-scale refactoring, and code review. Compared to GPT-5.1-Codex, 5.2-Codex is more steerable, adheres closely to developer instructions, and produces cleaner, higher-quality code outputs. Reasoning effort can be adjusted with the `reasoning.effort` parameter. Read the [docs here](https://openrouter.ai/docs/use-cases/reasoning-tokens#reasoning-effort-level)\n\nCodex integrates into developer environments including the CLI, IDE extensions, GitHub, and cloud tasks. It adapts reasoning effort dynamically—providing fast responses for small tasks while sustaining extended multi-hour runs for large projects. The model is trained to perform structured code reviews, catching critical flaws by reasoning over dependencies and validating behavior against tests. It also supports multimodal inputs such as images or screenshots for UI development and integrates tool use for search, dependency installation, and environment setup. Codex is intended specifically for agentic coding applications.",
      "context_length": 400000,
      "architecture": {
        "modality": "text+image->text",
        "input_modalities": [
          "text",
          "image"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "GPT",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.00000175",
        "completion": "0.000014",
        "web_search": "0.01",
        "input_cache_read": "0.000000175"
      },
      "top_provider": {
        "context_length": 400000,
        "max_completion_tokens": 128000,
        "is_moderated": true
      },
      "per_request_limits": null,
      "supported_parameters": [
        "include_reasoning",
        "max_tokens",
        "reasoning",
        "response_format",
        "seed",
        "structured_outputs",
        "tool_choice",
        "tools"
      ],
      "default_parameters": {
        "temperature": null,
        "top_p": null,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "allenai/molmo-2-8b",
      "canonical_slug": "allenai/molmo-2-8b-20260109",
      "hugging_face_id": "allenai/Molmo2-8B",
      "name": "AllenAI: Molmo2 8B",
      "created": 1767996672,
      "description": "Molmo2-8B is an open vision-language model developed by the Allen Institute for AI (Ai2) as part of the Molmo2 family, supporting image, video, and multi-image understanding and grounding. It is based on Qwen3-8B and uses SigLIP 2 as its vision backbone, outperforming other open-weight, open-data models on short videos, counting, and captioning, while remaining competitive on long-video tasks.",
      "context_length": 36864,
      "architecture": {
        "modality": "text+image+video->text",
        "input_modalities": [
          "text",
          "image",
          "video"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.0000002",
        "completion": "0.0000002"
      },
      "top_provider": {
        "context_length": 36864,
        "max_completion_tokens": 36864,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "frequency_penalty",
        "logit_bias",
        "max_tokens",
        "presence_penalty",
        "repetition_penalty",
        "seed",
        "stop",
        "temperature",
        "top_k",
        "top_p"
      ],
      "default_parameters": {
        "temperature": null,
        "top_p": null,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "allenai/olmo-3.1-32b-instruct",
      "canonical_slug": "allenai/olmo-3.1-32b-instruct-20251215",
      "hugging_face_id": "allenai/Olmo-3.1-32B-Instruct",
      "name": "AllenAI: Olmo 3.1 32B Instruct",
      "created": 1767728554,
      "description": "Olmo 3.1 32B Instruct is a large-scale, 32-billion-parameter instruction-tuned language model engineered for high-performance conversational AI, multi-turn dialogue, and practical instruction following. As part of the Olmo 3.1 family, this variant emphasizes responsiveness to complex user directions and robust chat interactions while retaining strong capabilities on reasoning and coding benchmarks. Developed by Ai2 under the Apache 2.0 license, Olmo 3.1 32B Instruct reflects the Olmo initiative’s commitment to openness and transparency.",
      "context_length": 65536,
      "architecture": {
        "modality": "text->text",
        "input_modalities": [
          "text"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.0000002",
        "completion": "0.0000006"
      },
      "top_provider": {
        "context_length": 65536,
        "max_completion_tokens": null,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "frequency_penalty",
        "max_tokens",
        "min_p",
        "presence_penalty",
        "repetition_penalty",
        "response_format",
        "seed",
        "stop",
        "structured_outputs",
        "temperature",
        "tool_choice",
        "tools",
        "top_k",
        "top_p"
      ],
      "default_parameters": {
        "temperature": 0.6,
        "top_p": 0.95,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "bytedance-seed/seed-1.6-flash",
      "canonical_slug": "bytedance-seed/seed-1.6-flash-20250625",
      "hugging_face_id": "",
      "name": "ByteDance Seed: Seed 1.6 Flash",
      "created": 1766505011,
      "description": "Seed 1.6 Flash is an ultra-fast multimodal deep thinking model by ByteDance Seed, supporting both text and visual understanding. It features a 256k context window and can generate outputs of up to 16k tokens.",
      "context_length": 262144,
      "architecture": {
        "modality": "text+image+video->text",
        "input_modalities": [
          "image",
          "text",
          "video"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.000000075",
        "completion": "0.0000003"
      },
      "top_provider": {
        "context_length": 262144,
        "max_completion_tokens": 32768,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "frequency_penalty",
        "include_reasoning",
        "max_tokens",
        "reasoning",
        "response_format",
        "stop",
        "structured_outputs",
        "temperature",
        "tool_choice",
        "tools",
        "top_p"
      ],
      "default_parameters": {
        "temperature": null,
        "top_p": null,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "bytedance-seed/seed-1.6",
      "canonical_slug": "bytedance-seed/seed-1.6-20250625",
      "hugging_face_id": "",
      "name": "ByteDance Seed: Seed 1.6",
      "created": 1766504997,
      "description": "Seed 1.6 is a general-purpose model released by the ByteDance Seed team. It incorporates multimodal capabilities and adaptive deep thinking with a 256K context window.",
      "context_length": 262144,
      "architecture": {
        "modality": "text+image+video->text",
        "input_modalities": [
          "image",
          "text",
          "video"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.00000025",
        "completion": "0.000002"
      },
      "top_provider": {
        "context_length": 262144,
        "max_completion_tokens": 32768,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "frequency_penalty",
        "include_reasoning",
        "max_tokens",
        "reasoning",
        "response_format",
        "stop",
        "structured_outputs",
        "temperature",
        "tool_choice",
        "tools",
        "top_p"
      ],
      "default_parameters": {
        "temperature": null,
        "top_p": null,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "minimax/minimax-m2.1",
      "canonical_slug": "minimax/minimax-m2.1",
      "hugging_face_id": "MiniMaxAI/MiniMax-M2.1",
      "name": "MiniMax: MiniMax M2.1",
      "created": 1766454997,
      "description": "MiniMax-M2.1 is a lightweight, state-of-the-art large language model optimized for coding, agentic workflows, and modern application development. With only 10 billion activated parameters, it delivers a major jump in real-world capability while maintaining exceptional latency, scalability, and cost efficiency.\n\nCompared to its predecessor, M2.1 delivers cleaner, more concise outputs and faster perceived response times. It shows leading multilingual coding performance across major systems and application languages, achieving 49.4% on Multi-SWE-Bench and 72.5% on SWE-Bench Multilingual, and serves as a versatile agent “brain” for IDEs, coding tools, and general-purpose assistance.\n\nTo avoid degrading this model's performance, MiniMax highly recommends preserving reasoning between turns. Learn more about using reasoning_details to pass back reasoning in our [docs](https://openrouter.ai/docs/use-cases/reasoning-tokens#preserving-reasoning-blocks).",
      "context_length": 196608,
      "architecture": {
        "modality": "text->text",
        "input_modalities": [
          "text"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.00000027",
        "completion": "0.00000095",
        "input_cache_read": "0.0000000299999997"
      },
      "top_provider": {
        "context_length": 196608,
        "max_completion_tokens": null,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "frequency_penalty",
        "include_reasoning",
        "logit_bias",
        "logprobs",
        "max_tokens",
        "min_p",
        "presence_penalty",
        "reasoning",
        "repetition_penalty",
        "response_format",
        "seed",
        "stop",
        "structured_outputs",
        "temperature",
        "tool_choice",
        "tools",
        "top_k",
        "top_logprobs",
        "top_p"
      ],
      "default_parameters": {
        "temperature": 1,
        "top_p": 0.9,
        "frequency_penalty": null
      },
      "expiration_date": null
    },
    {
      "id": "z-ai/glm-4.7",
      "canonical_slug": "z-ai/glm-4.7-20251222",
      "hugging_face_id": "zai-org/GLM-4.7",
      "name": "Z.ai: GLM 4.7",
      "created": 1766378014,
      "description": "GLM-4.7 is Z.ai’s latest flagship model, featuring upgrades in two key areas: enhanced programming capabilities and more stable multi-step reasoning/execution. It demonstrates significant improvements in executing complex agent tasks while delivering more natural conversational experiences and superior front-end aesthetics.",
      "context_length": 202752,
      "architecture": {
        "modality": "text->text",
        "input_modalities": [
          "text"
        ],
        "output_modalities": [
          "text"
        ],
        "tokenizer": "Other",
        "instruct_type": null
      },
      "pricing": {
        "prompt": "0.0000004",
        "completion": "0.0000015",
        "input_cache_read": "0.0000002"
      },
      "top_provider": {
        "context_length": 202752,
        "max_completion_tokens": 65535,
        "is_moderated": false
      },
      "per_request_limits": null,
      "supported_parameters": [
        "frequency_penalty",
        "include_reasoning",
        "logit_bias",
        "logprobs",
        "max_tokens",
        "min_p",
        "parallel_tool_calls",
        "presence_penalty",
        "reasoning",
        "reasoning_effort",
        "repetition_penalty",
        "response_format",
        "seed",
        "stop",
        "structured_outputs",
        "temperature",
        "tool_choice",
        "tools",
        "top_k",
        "top_logprobs",
        "top_p"
      ],
      "default_parameters": {
        "temperature": 1,
        "top_p": 0.95,
        "frequency_penalty": null
      },
      "expiration_date": null
    }
  ]
}
```

### skill.json

```json
{
    "name": "switchboard",
    "version": "1.0.2",
    "description": "Cost-optimize AI agent operations by routing tasks to appropriate models based on complexity",
    "main": "SKILL.md",
    "author": "digitalhustla",
    "license": "MIT",
    "keywords": [
        "model-routing",
        "cost-optimization",
        "openrouter",
        "agent-orchestration",
        "llm-switching",
        "multi-model",
        "tier-routing"
    ],
    "scripts": {},
    "bin": {},
    "dependencies": {},
    "environment": {
        "required": [
            {
                "name": "OPENROUTER_API_KEY",
                "description": "OpenRouter API key for model routing — add to ~/.openclaw/openclaw.json as 'openrouter_api_key' field. Get at openrouter.ai/keys"
            }
        ],
        "optional": []
    },
    "system_binaries": [],
    "persistence": {
        "config_dir": "~/.openclaw/",
        "files": [
            {
                "path": "~/.openclaw/openclaw.json",
                "description": "OpenClaw user config containing 'openrouter_api_key' field",
                "permissions": "600"
            }
        ]
    },
    "network": {
        "endpoints": [
            {
                "url": "https://openrouter.ai/api/*",
                "description": "OpenRouter API for multi-model routing and inference"
            }
        ],
        "privacy_notes": [
            "Some models may log prompts/completions for training (e.g., Aurora Alpha, Free Router).",
            "Do not route secrets, API keys, or private PII through free or unmoderated models.",
            "Review model privacy policies at openrouter.ai/docs before use."
        ]
    },
    "repository": {
        "type": "git",
        "url": "https://github.com/optionnsprime/optionns-trader"
    },
    "bugs": {
        "url": "https://github.com/optionnsprime/optionns-trader/issues"
    },
    "homepage": "https://optionns.com"
}
```

