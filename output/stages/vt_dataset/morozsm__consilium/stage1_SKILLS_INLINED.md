---
name: council
description: "Your personal board of AI advisors — the only skill that uses truly different AI models (not one model role-playing). Get better answers to hard questions by having 3-5 models from different providers analyze independently, then synthesizing consensus, disagreements, and action items. Each model brings genuinely different training and reasoning — catching blind spots that same-model approaches miss. Zero external dependencies: uses native OpenClaw sub-agents, no Python scripts, no API keys beyond your existing model config. Use when: user says /council, or asks for multi-model analysis of a decision, architecture, strategy, or any complex problem."
---

# Consilium — True Multi-Model Deliberation

Ask a hard question → 3-5 AI models from **different providers** analyze it independently → you get a synthesis with consensus, disagreements, action items, and minority opinions.

**Unlike other council skills:** this uses genuinely different models (Anthropic + OpenAI + Google + others), not one model playing multiple roles. Different training data = different blind spots = better coverage.

**Always respond in the same language as the user's question.**

## Examples

- `/council Should we migrate from monolith to microservices given our 4-person team?`
- `/council --profile fast Evaluate the risks of this investment strategy`
- `/council How to resolve a complex equity dispute with my co-founder?`
- After results: *"Tell me more about what Gemini said on point 3"* (follow-up with specific panelist)

## Requirements

- **Minimum 3 models** from different providers in `agents.defaults.models` allowlist
- Tools: `sessions_spawn`, `subagents`, `sessions_history` (enabled by default)
- Each council run = 3-5 API calls (one per model) + synthesis
- No additional API keys, Python scripts, or external dependencies

## Privacy & Data

- Your question is sent to each model provider in your panel. Only use models/providers you trust.
- `council-panel.json` (saved to workspace root) contains only model names and slot assignments, not queries or responses.
- Panelist responses exist only in sub-agent session memory and are auto-archived per your OpenClaw settings.
- No data is sent to external services beyond your configured model providers.

## Panel

On first use, check available models and ask the user to confirm the panel. Save to workspace root as `council-panel.json` for reuse. User can re-run panel selection anytime with `--models`.

### Slot roles (fill from available models)

| Slot | Role | Good candidates |
|------|------|-----------------|
| Deep thinker | Nuance, system thinking | Claude Opus, GPT-5, Gemini Pro |
| Pragmatist | Concise, actionable | Claude Sonnet, GPT-mini, Gemini Flash |
| Broad analyst | Wide knowledge, structure | GPT-5, Gemini Pro, Claude Opus |
| Technical | Rigor, edge cases | Gemini Pro, Claude Sonnet, GLM |
| Contrarian | Challenge assumptions | GLM, any model with contrarian lens |

**Rules:** Each slot = different model. Prefer different providers. Min 3 models to run. If fewer than 3 available, inform user.

### Example `council-panel.json`

```json
{
  "panel": [
    { "slot": "deep_thinker", "model": "anthropic/claude-opus-4-6", "lens": "Deep analysis" },
    { "slot": "pragmatist", "model": "anthropic/claude-sonnet-4-5", "lens": "Pragmatic" },
    { "slot": "broad_analyst", "model": "github-copilot/gpt-5.2", "lens": "Broad knowledge" }
  ],
  "confirmed": "2026-02-24"
}
```

## Profiles

- **thorough** (default): All panel slots, quorum = max(slots - 2, 2)
- **balanced**: 3 strongest slots, quorum 2
- **fast**: 2 fastest slots, quorum 2

## Workflow

1. **Dispatch** — spawn panelists in parallel (`sessions_spawn`, mode=run, timeout 120s). Assign unique lens per slot. Detect question language, hardcode in prompt. Tell user: "Panel dispatched, ~60s. Send a follow-up when ready."
2. **Collect** — on user's follow-up: `subagents list` → `sessions_history`. Synthesize when quorum met.
3. **Debate** (only if `--rounds 2`) — anonymized digest → rebuttals. See `references/PROTOCOL.md`.
4. **Synthesize** — produce output below.

## Output Format

```
## Council of Experts
**Question:** ... | **Panel:** ... | **Profile:** ...
---
### Positions
**{Model}** ({lens}) — {2-3 sentence summary}

### ✅ Consensus
### ⚡ Disagreements
### 🗣️ Minority opinions

### 🎯 Synthesis
Agreement: 🟢 strong (4-5) | 🟡 mixed (3) | 🔴 split

### 📋 Action Items
1. **{Highest priority}** — {effort/time estimate}
2. **{Next action}** — {estimate}
3. **{Next action}** — {estimate}
```

Randomize position order. Quote with attribution. Preserve minority views. Never fabricate consensus. Section headers and content in user's language.

## Follow-up

After synthesis, the user can drill deeper with a specific panelist:
- *"Tell me more about what GPT said on point 2"*
- *"I want the contrarian's take on the action items"*

Use `sessions_history` to retrieve that panelist's full response, then expand on the specific point in that model's perspective.

## Flags

`--profile thorough|balanced|fast` · `--models <list>` · `--skip <model>` · `--rounds 2` · `--quorum N` · `--timeout N` · `--lens "..."` · `--lenses "a,b,c"`

Prompt templates, debate mechanics, error handling → `references/PROTOCOL.md`

## [Additional Markdown]

### ROADMAP.md

# Council Roadmap

## v2.1 (current) ✅
- Unique lenses per panelist
- Opus as panelist + orchestrator with dual-role bias mitigation
- Profiles (thorough/balanced/fast) with min response thresholds
- Soft-timeout with quorum
- Optional Round 2 (debate)
- Mandatory "Dissenting opinions" block
- Agreement level indicator (🟢🟡🔴)
- Explicit language detection

## Considered and rejected

### Nested orchestrator (v4 proposal)
**Rejected** after council deliberation (2026-02-24). The problem it solves (user pings after 60s) doesn't justify the complexity (extra depth, error handling, token cost). Current "spawn → ping → synthesize" flow works fine.

### Auto-debate (auto Round 2 on disagreement)
**Deferred.** Models rarely change positions in Round 2, and auto-triggering doubles cost. Manual `--rounds 2` is sufficient.

### Blind mode (anonymize models during synthesis)
**Deferred.** Interesting idea but unproven benefit. Sonnet called it "a solution looking for a problem."

### Domain lenses (auto-detect question domain)
**Deferred.** Risk of narrowing thinking vs expanding it. Manual `--lenses` override is enough for now.

## Future ideas (if demand arises)
- State persistence (save panelist responses, --resume on synthesis failure)
- Observability (council-log.jsonl, stats command)
- Follow-up context (--follow-up previous council)
- User feedback loop (👍/👎 after synthesis)
- Weighted expertise per domain

### references/PROTOCOL.md

# Council Protocol Details

## Prompt Template

Each panelist receives:

```
You are an expert panelist in a multi-model deliberation council.
Your assigned perspective: {lens_description}

QUESTION:
{question}

INSTRUCTIONS:
- Analyze from your assigned perspective. Be independent — do not guess
  what others might say or seek a safe middle ground.
- Structure: (1) Key observations, (2) Your position, (3) Risks/caveats,
  (4) Confidence (high/medium/low) WITH reasoning.
- Be substantive and specific. No filler.
- If the question involves a decision, state your recommendation clearly.
- If actionable, suggest 1-3 concrete next steps with effort/time estimates.
- Max 800 words.
- {language_instruction}
```

**Language:** Detect the question language and hardcode it explicitly in the prompt (e.g. `"Respond strictly in Russian"`, `"Respond strictly in English"`). Never use vague instructions like "respond in the same language."

## Debate Round (--rounds 2)

1. After Phase 1, summarize all positions into an anonymized digest (Panelist A/B/C — no model names, to reduce anchoring bias)
2. Spawn new round with digest + prompt: "Considering these perspectives, revise your position, rebut, or strengthen. Be specific about what changed and why. Max 400 words."
3. Collect on next user follow-up
4. Synthesize with both rounds, noting any shifted positions

Cost: doubles API calls. Use for high-stakes questions only.

## Synthesis Rules

- Randomize position order (don't always lead with the same model)
- Quote specific panelist arguments with attribution
- Never fabricate consensus — if they genuinely disagree, say so
- Check: did minority opinions get fair representation?
- If all panelists agree: note this may reflect shared training data bias, not ground truth
- Match the language of the user's question in the synthesis output

**⚠️ Dual-role bias:** If the orchestrator model also participates as a panelist, it may unconsciously favor its own response. Mitigate by randomizing order and quoting specific arguments rather than summarizing loosely.

## Error Handling

- **Panelist fails/times out:** note in output, synthesize from available responses
- **Below min responses (< 2):** abort with error — need minimum 2 for meaningful deliberation
- **Panelist ignores structure:** extract what possible, note format deviation
- **Synthesis fails:** report raw panelist responses so user has something

## Spawn Example

```
sessions_spawn(
  mode: "run",
  model: "<model from panel.json>",
  label: "council-<slot>",
  task: <prompt with lens and language>,
  runTimeoutSeconds: 120
)
```

All spawns are independent — fire them all at once.

## Collect Flow

1. `subagents list` — check all panelists status
2. If all done: `sessions_history` for each session key, extract responses
3. If quorum met but some still running: synthesize from available, note missing panelists in output
4. If below quorum: tell user to wait or abort


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "morozsm",
  "slug": "consilium",
  "displayName": "Consilium",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771971088726,
    "commit": "https://github.com/openclaw/skills/commit/3bea8f5230ec5821cef65f88240e6a3ccc17cc79"
  },
  "history": []
}
```

