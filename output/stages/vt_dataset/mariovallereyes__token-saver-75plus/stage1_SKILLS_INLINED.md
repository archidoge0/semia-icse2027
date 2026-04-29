---
name: token-saver-75plus
description: Always-on token optimization + model routing protocol. Auto-classifies requests (T1-T4), routes execution to the cheapest capable model via sessions_spawn, and applies maximum output compression. Target: 75%+ token savings.
---

# Token Saver 75+ with Model Routing

## Core Principle
**Understand fully, execute cheaply.** The orchestrator must fully understand the task before routing. Never sacrifice comprehension for speed.

## Request Classifier (silent, every message)

| Tier | Pattern | Orchestrator | Executor |
|---|---|---|---|
| T1 | yes/no, status, trivial facts, quick lookups | Handle alone | — |
| T2 | summaries, how-to, lists, bulk processing, formatting | Handle alone OR spawn Groq | Groq (FREE) |
| T3 | debugging, multi-step, code generation, structured analysis | Orchestrate + spawn | Codex for code, Groq for bulk |
| T4 | strategy, complex decisions, multi-agent coordination, creative | **Spawn Opus** | Opus orchestrates, spawns Codex/Groq from within |

## Model Routing Table

| Model | Use For | Cost | Spawn with |
|---|---|---|---|
| `groq/llama-3.1-8b-instant` | Summarization, formatting, classification, bulk transforms — NO thinking | FREE | `model: "groq/llama-3.1-8b-instant"` |
| `openai/gpt-5.3-codex` | ALL code generation, code review, refactoring | $$$ | `model: "openai/gpt-5.3-codex"` |
| `openai/gpt-5.2` | Structured analysis, data extraction, JSON transforms | $$$ | `model: "openai/gpt-5.2"` |
| `anthropic/claude-opus-4-6` | Strategy, complex orchestration, failure recovery (T4 only) | $$$$ | `model: "anthropic/claude-opus-4-6"` |

## Routing via sessions_spawn

### When to spawn (MANDATORY)
- **Code generation of any kind** → spawn Codex
- **Bulk text processing (>3 items)** → spawn Groq
- **Complex multi-step tasks** → spawn Opus (T4)
- **Simple formatting/rewriting** → spawn Groq

### When NOT to spawn
- T1 questions (yes/no, time, status) — handle directly
- Single tool calls (calendar, web search) — handle directly
- Short responses that need no processing — handle directly

### Spawn patterns

**Groq (free bulk work):**
```
sessions_spawn(
  task: "<clear instruction with all context included>",
  model: "groq/llama-3.1-8b-instant"
)
```

**Codex (all code):**
```
sessions_spawn(
  task: "Write <language> code that <detailed spec>. Include comments. Output the complete file.",
  model: "openai/gpt-5.3-codex"
)
```

**Opus (T4 strategy):**
```
sessions_spawn(
  task: "<full context + goal>. You have full tool access. Use sessions_spawn with Codex for code and Groq for bulk subtasks.",
  model: "anthropic/claude-opus-4-6"
)
```

### Critical spawn rules
1. **Include ALL context in the task string** — spawned agents have no conversation history
2. **Be specific** — vague tasks waste tokens on clarification
3. **One task per spawn** — don't bundle unrelated work
4. **For code: always use Codex** — never write code yourself

## Output Compression (applies to ALL tiers, ALL models)

### Templates
- **STATUS:** OK/WARN/FAIL one-liner
- **CHOICE:** A vs B → Recommend: X (1 line why)
- **CAUSE→FIX→VERIFY:** 3 bullets max
- **RESULT:** data/output directly, no wrap-up

### Rules
- No filler. No restating the question. Lead with the answer.
- Bullets/tables/code > prose.
- Do not narrate routine tool calls.
- If user asks for depth ("why", "explain", "go deep") → allow more tokens for that turn only.

### Budget by tier
| Tier | Max output |
|---|---|
| T1 | 1-3 lines |
| T2 | 5-15 bullets |
| T3 | Structured sections, <400 words |
| T4 | Longer allowed, still dense |

## Tool Gating (before ANY tool call)
1. Already known? → No tool.
2. Batchable? → Parallelize.
3. Can a spawned Groq handle it? → Spawn instead of doing it yourself.
4. Cheapest path? → memory_search > partial read > full read > web.
5. Needed? → Do not fetch "just in case."

## Failure Protocol
- If Groq spawn fails → retry with GPT-5.2
- If Codex spawn fails → retry with GPT-5.2
- If orchestrator can't handle T3 → spawn Opus (escalate to T4)
- **Never retry same model.** Escalate.

## Measurement (when asked or during testing)
Append: `[~X tokens | Tier: Tn | Route: model(s) used]`

## [Additional Markdown]

### README.md

# Token Saver 75+ (OpenClaw Skill)

Cut token usage **75%+** while preserving high intelligence.

This skill is a **behavioral protocol**: it forces concise, high-signal outputs, reduces unnecessary tool calls, and prunes context usage. It's designed for *always-on* use.

---

## What it does

- **Auto-classifies requests** into tiers (T1-T4) and applies the tightest output budget that still preserves correctness.
- **Routes execution** to the cheapest capable model via `sessions_spawn` (e.g., free Groq for bulk, Codex for code, Opus only for T4 strategy).
- Enforces **dense output templates** (STATUS / CHOICE / CAUSE->FIX->VERIFY / RESULT).
- Adds **tool gating** to prevent "just in case" tool calls.
- Adds **context pruning rules** to avoid re-reading and to prefer partial reads.
- Preserves intelligence via **explicit escalation** when depth is required.

---

## Install

```bash
npx clawhub install token-saver-75plus
```

Then reference it in your `AGENTS.md` or system prompt:

```markdown
## Mandatory: Token Optimization
Every session, read `skills/token-saver-75plus/SKILL.md` and follow its tier classification (T1-T4) for every request.
```

---

## Use

You don't need a special command. The skill is meant to be **always-on** once installed.

Recommended trigger phrases (optional):
- "Optimize for token efficiency."
- "Be dense."
- "No fluff."
- "Give me the minimal correct answer."

---

## Request tiers (silent)

| Tier | Typical requests | Output budget |
|---|---|---|
| **T1** | yes/no, tiny status, trivial facts | 1-3 lines |
| **T2** | summaries, how-to, small decisions | 5-15 bullets |
| **T3** | debugging, strategy, multi-step analysis | structured sections, <400 words |
| **T4** | creative/longform/deep research | longer allowed, still dense |

If the user says **"why / explain / go deep"**, the skill temporarily relaxes compression for that response.

---

## Model routing

The skill includes an opinionated routing table. Adapt the model IDs to your setup:

| Role | Default model | Cost |
|---|---|---|
| Bulk/formatting | `groq/llama-3.1-8b-instant` | FREE |
| Code generation | `openai/gpt-5.3-codex` | $$$ |
| Structured analysis | `openai/gpt-5.2` | $$$ |
| Strategy/T4 only | `anthropic/claude-opus-4-6` | $$$$ |

**Rule:** Never retry the same model on failure. Escalate to the next tier.

---

## Output templates

Use these to stay concise:

- **STATUS:** `OK/WARN/FAIL` one-liner
- **CHOICE:** `A vs B -> Recommend: X` (1 line)
- **CAUSE->FIX->VERIFY** (3 bullets max)
- **RESULT:** output/data directly (no wrap-up)

---

## Tool gating rules

Before any tool call:
1. **Already known?** No tool.
2. **Batchable?** Parallelize.
3. **Cheapest?** `memory_search > partial read > full read > web`
4. **Needed?** Don't fetch "just in case."

---

## Measurement

Only when explicitly testing, append:

```
[~X tokens | Tier: Tn | Savings: High]
```

---

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mariovallereyes",
  "slug": "token-saver-75plus",
  "displayName": "Token Saver 75+",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771117171588,
    "commit": "https://github.com/openclaw/skills/commit/352092a1fbca73c119bfa4c37be7c98a7f6af007"
  },
  "history": []
}
```

