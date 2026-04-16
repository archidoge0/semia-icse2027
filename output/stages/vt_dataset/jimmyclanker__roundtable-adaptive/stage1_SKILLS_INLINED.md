---
name: roundtable
description: "Adaptive multi-model AI roundtable. Runs up to 4 AI models (configurable) in 2 debate rounds with cross-critique and formal consensus scoring. Requires a configured Anthropic provider (Claude Opus recommended). Optionally adds GPT-5.3 Codex (OpenAI), Grok 4, and Gemini 3.1 Pro via Blockrun proxy. Works with Claude only if no other providers are configured. Writes results to local filesystem. All agents are one-shot and terminate after each round."
metadata:
  clawdis:
    emoji: "🎯"
    requires:
      env:
        - ANTHROPIC_API_KEY
      config:
        - providers.anthropic
        - providers.openai-codex
        - providers.blockrun
    config:
      requiredEnv:
        - name: ANTHROPIC_API_KEY
          description: "Required. Anthropic API key OR configure OAuth in openclaw.json (providers.anthropic). Provides Claude Opus/Sonnet as panel model. Skill cannot run without this."
          required: true
        - name: OPENAI_API_KEY
          description: "Optional. OpenAI API key OR configure OAuth in openclaw.json (providers.openai-codex). Adds GPT-5.3 Codex as a panelist. If absent, slot falls back to Claude Sonnet."
          required: false
        - name: BLOCKRUN_PROXY_URL
          description: "Optional. Set to http://localhost:8402 if Blockrun is installed. Adds Grok 4 and Gemini 3.1 Pro via x402 micropayments on Base (~$0.13/run). Install via: openclaw plugins install @blockrun/clawrouter. If absent, those slots fall back to Claude."
          required: false
      stateDirs:
        - "{workspace}/memory/roundtables"
    tags:
      - multi-model
      - debate
      - orchestration
      - reasoning
      - claude
      - gpt
      - grok
      - gemini
      - blockrun
---

# Roundtable v2 — Adaptive Multi-Model Orchestrator

**Trigger:** `roundtable [--mode] [prompt]` from any channel your agent monitors.
**Output:** Posted to your configured output channel (set `ROUNDTABLE_OUTPUT_CHANNEL` in your OpenClaw config, or results are posted back to the triggering channel).
**Agents:** All spawned agents are one-shot (`mode="run"`) — they terminate after completing their round. No persistent background activity.

**The orchestrator = COORDINATOR ONLY.** Uses your default model unless overridden in `panels.json`. Never argues a position, never joins the panel.

Core principle: the Meta-Panel (4 premium models) designs the optimal WORKFLOW for the task — parallel debate, sequential pipeline, or hybrid — then the right agents execute it.

## Configuration

Before using, set your output channel in `panels.json` (or the triggering channel is used):
```json
{
  "output": {
    "channel": "discord",
    "target": "YOUR_CHANNEL_ID_HERE"
  }
}
```

If using Discord threads (optional — creates one thread per roundtable for clean organization):
```json
{
  "output": {
    "channel": "discord",
    "target": "YOUR_CHANNEL_ID_HERE",
    "useThreads": true
  }
}
```
Without this config, results are posted directly to the channel where the command was issued.

## Cost transparency

| Component | Cost per full run |
|-----------|-----------------|
| Claude Opus (OAuth) | Free |
| GPT-5.3 Codex (OAuth) | Free |
| Gemini 3.1 Pro (Blockrun) | ~$0.05 |
| Grok 4 (Blockrun) | ~$0.08 |
| **Total (full panel)** | **~$0.13–$0.50** |
| **Degraded mode (Claude only)** | **Free** |

`--quick` flag halves cost (1 round only).

---

## Setup

**Minimum (degraded mode — free):**
1. Configure `anthropic` provider in `openclaw.json` (OAuth or API key)
2. Optionally add `openai-codex` for GPT-5.3 Codex
3. Done — Grok/Gemini slots fall back to Claude Sonnet

**Full panel (adds Grok 4 + Gemini 3.1 Pro via Blockrun):**
1. Install Blockrun: `openclaw plugins install @blockrun/clawrouter` then `openclaw gateway restart`
2. Fund the Blockrun wallet with USDC on Base (~$5-10). Address shown during install.
3. Full panel costs ~$0.13–$0.50/run; Claude and GPT slots remain free via OAuth.

Results are saved to `{workspace}/memory/roundtables/YYYY-MM-DD-slug.json` (created automatically).

---

## Trigger Patterns

### Optional: auto-trigger a dedicated channel
You can configure a Discord channel as a roundtable-only channel in your `AGENTS.md`:
```
Any message in channel [YOUR_CHANNEL_ID] → treat as a roundtable topic automatically.
No prefix needed. Message → auto-detect mode → create thread → spawn orchestrator.
```
This is entirely optional — the explicit `roundtable` command works from any channel.

### Explicit trigger (any channel)

### Explicit trigger (any channel)
- `roundtable [prompt]` — auto-detect mode, full flow
- `roundtable --debate [prompt]` — force parallel debate mode
- `roundtable --build [prompt]` — force build/coding mode
- `roundtable --redteam [prompt]` — force adversarial mode
- `roundtable --vote [prompt]` — force decision mode
- `roundtable --quick [prompt]` — skip meta-panel, use default panel for mode, 1 round only
- `roundtable --panel model1,model2,model3 [prompt]` — manual panel override, skip meta-panel
- `roundtable --validate [prompt]` — add Round 3 agent validation of synthesis
- `roundtable --no-search [prompt]` — skip web search (use only for purely theoretical/abstract topics)

---

## Step -1: Create a Thread (FIRST ACTION)

Before anything else, create a thread in your configured channel and save the thread ID.

```
message(
  action = 'thread-create',
  channel = '[your configured channel]',
  channelId = '[CHANNEL_ID from user config]',
  threadName = '🎯 [topic — max 8 words] [[MODE]]',
  message = '**Panel:** [model list]\n**Mode:** [mode] | **Rounds:** [N]\n⏳ Analysis in progress...'
)
```

Save the returned thread ID as `THREAD_ID`.

**All subsequent message() calls use `target = THREAD_ID`, NOT the channel ID.**

If thread creation fails or channel is not configured: fall back to posting directly in the active channel.

---

## Step 0: Web Search Grounding (always first)

Run a web search on the topic **before anything else** — meta-panel and all agents will have current context.

```
web_search(query = prompt, count = 5)
```

**Timeout policy:** If web_search returns no result or errors within ~10s, do NOT block — continue immediately with `CURRENT_CONTEXT = "No real-time data available (search failed or timed out)."`. The roundtable proceeds on model knowledge only.

**Caching:** If re-running the same topic within the same session, reuse the prior `CURRENT_CONTEXT` block — do not re-search.

Summarize results into a `CURRENT_CONTEXT` block (max 250 words):
- Key facts, recent developments, relevant data points
- Date of search
- If no useful results found: note "No relevant real-time data found" and continue

This block is injected into:
1. The meta-panel prompt (so they design the workflow with current context)
2. Every Round 1 agent prompt (so all panelists argue from the same updated baseline)

---

## Step 0b: Meta-Panel — Workflow Design

**Skip if**: `--panel` flag used, OR `--quick` flag used.

### Spawn 4 premium meta-analysts in parallel

Read `panels.json` → `meta.models`. For each:
```
sessions_spawn(
  task = filled prompts/meta-panel.md,
  model = model_id,
  mode = "run",
  label = "rt-meta-[A/B/C/D]",
  runTimeoutSeconds = 90
)
```

### 0b. Synthesize workflow from 4 recommendations

After collecting all meta responses, the orchestrator synthesizes the final workflow:

1. **Workflow type**: majority vote among 4 recommendations
   - Tie → prefer `hybrid` (more flexible)

2. **Stage composition**: tally model recommendations per stage
   - For each stage position, pick the most-recommended model
   - If a model is not in `agents.defaults.models` allowlist → skip, use next
   - If a model is your orchestrator's model → skip (reserved for the orchestrator, never a panelist)

3. **Rounds**: median of recommendations (round up if tie) — **hard cap at 3 max, always**

4. **Synthesis model**: most-recommended premium model not on the main panel

5. **Log the decision** (include in output header):
   > "Meta-panel designed workflow: [type]. Stages: [N]. Panel: [models]. Synthesis: [model]."

### 0c. Workflow types explained

**parallel_debate** — classic roundtable
- All agents in Stage 1 work independently, same prompt
- Round 2: cross-critique
- Best for: debates, opinions, risk analysis, decision-making

**sequential** — output chains between stages
- Stage 1 agents produce outputs (drafts, code, research)
- Stage 2 agents receive Stage 1 outputs and review/validate/improve
- Best for: coding (write → review), research (collect → synthesize), creative (draft → refine)
- Round 2 within Stage 1 still possible; Stage 2 is a separate pass

**hybrid** — parallel within stages, sequential between
- Stage 1: N agents work in parallel on different aspects
- Stage 2: 1-2 premium agents receive ALL Stage 1 outputs and produce integrated output
- Best for: complex analysis (parallel research → premium synthesis)

### 0d. Panel degradation rule

If any agent fails and fallback is SAME MODEL FAMILY → log:
`⚠️ PANEL DEGRADED — [role] substituted [original] with [fallback] (same family: [family])`

Always surface this in META section of final output with **actionable guidance**:
- If degraded due to missing blockrun → "Action: Start Blockrun at localhost:8402 for full panel, or use `--panel budget` for stable 2-model run"
- If degraded due to model not in allowlist → "Action: Add [model] to `agents.defaults.models` in openclaw.json"
- If degraded due to API error → "Action: Check provider API key / quota, then retry"

---

## Step 1: Detect Mode (if no flag given)

| Mode | Keywords |
|------|----------|
| **debate** | pros/cons, tradeoff, should we, ethics, compare, opinion, better |
| **build** | implement, code, architecture, build, design, develop, create |
| **redteam** | attack, vulnerability, failure, risk, break, threat, exploit |
| **vote** | choose, decide, which one, best option, select, recommend between |
| **default** | anything else |

---

## Step 2: Execute Workflow

### parallel_debate (standard)

**Round 1**: Spawn all agents in parallel as one-shot runs.

```
sessions_spawn(
  task = filled prompts/round1.md,
  model = model_id,
  mode = "run",
  label = "rt-r1-[role]",
  runTimeoutSeconds = 120
)
```

- Each agent writes their full response + SELF-DIGEST (last section)
- Collect all responses and self-digests
- All Round 1 agents terminate after completion

**Round 2** (if rounds ≥ 2): Spawn new one-shot agents with Round 1 context embedded in the prompt.
- Re-spawn each role with `prompts/round2-cross-critique.md` + full Round 1 context injected
- `[SELF_DIGEST]` = this agent's own digest from Round 1
- `[PEER_DIGESTS]` = other agents' digests (labeled with role)
- Extract AGREEMENT SCORES from each response
- All Round 2 agents terminate after completion

**Round 3** (if `--validate`): See Step 4.

### sequential

**Stage 1**: Spawn agents in parallel as one-shot runs (`mode="run"`).
- Use standard `prompts/round1.md`.
- Collect full Round 1 outputs for Stage 2.
- All Stage 1 agents terminate after completion.

**Stage 2**: Spawn new one-shot agents with Stage 1 context embedded in prompt.
- Build prompt: `prompts/round1.md` base + prepend Stage 1 outputs as context
- Label: "STAGE 1 OUTPUT from [Role]: [full output]"
- Stage 2 agents review/validate/improve Stage 1 work
- Stage 2 agents also write SELF-DIGESTs

### hybrid

**Stage 1**: Spawn parallel one-shot agents (`mode="run"`), each with a different sub-task.
- Customize Round 1 prompt to specify each agent's sub-task:
  > "Your specific task for this stage: [task from workflow design]"
- Agents write SELF-DIGESTs and terminate

**Stage 2**: Spawn 1-2 one-shot agents with all Stage 1 outputs embedded in prompt.
- Build prompt: `prompts/round1.md` base + "You are integrating and synthesizing the work of multiple agents. Their outputs: [all Stage 1 outputs]"
- Stage 2 produces the integrated output and terminates

---

## Step 3: Consensus Scoring

After Round 2 (parallel_debate) or Stage 2 (sequential/hybrid):

Extract AGREEMENT SCORES from each agent's Round 2 response.
Build score matrix: `{ agent_role: { peer_role: score_1_to_5 } }`
Consensus % = (sum of all scores / (n_scores × 5)) × 100
If no Round 2 scores (quick mode / sequential): omit consensus %, mark as "N/A"

> **Note on Round 3:** Round 3 validation uses ACCURATE/PARTIALLY/INACCURATE — this is a **separate metric** from consensus %. Round 3 checks synthesis fidelity, not inter-agent agreement. Do NOT mix these two metrics. Consensus % comes only from Round 2 scores; Round 3 result appears separately in the META block as `Validated: yes/no/partial`.

---

## Step 4: Round 3 — Validation (`--validate` flag only)

**When to recommend `--validate` to the user:**
- Consensus % < 40% (high disagreement — synthesis risks distortion)
- Redteam mode (adversarial stakes — synthesis must be bulletproof)
- Build mode with 3+ Stage 2 models (complex integration, easy to misrepresent)
- User explicitly mentions "high-stakes", "final decision", or "publishing this"

**When NOT to use it:** Quick mode, debate on subjective topics, or when time matters more than precision.

Draft synthesis first (Step 5 below), but do NOT post.

Spawn validation agents:
```
sessions_spawn(
  task = filled prompts/round3-validation.md,
  model = original agent model,
  label = "rt-r3-validate-[role]",
  runTimeoutSeconds = 60
)
```

Tally:
- 2+ INACCURATE → rewrite synthesis incorporating corrections
- 1 INACCURATE → note in META: `⚠️ [Role] flagged misrepresentation: [correction summary]`
- All ACCURATE/PARTIAL → mark `Validated: yes` or `Validated: partial` in META

---

## Step 5: Synthesis — Spawned Neutral Model

**Never write synthesis yourself.**

```
sessions_spawn(
  task = filled prompts/final-synthesis.md,
  model = [synthesis model from meta-panel recommendation, or anthropic/claude-opus-4-6 as default],
  label = "rt-synthesis",
  mode = "run",
  runTimeoutSeconds = 180
)
```

Fill `prompts/final-synthesis.md` placeholders:
- `[ROUND1_SUMMARIES]` → all self-digests: "**[ROLE]** ([model]): [digest]"
- `[ROUND2_SUMMARIES]` → critiques: "**[ROLE]** criticized **[peer]**'s [claim] because [reason]"
- `[CONSENSUS_SCORES]` → full score matrix + calculated %
- `[DISCORD_THREAD_ID]` → the THREAD_ID from Step -1 (synthesis agent posts here)

**Post to Discord** using `THREAD_ID` from Step -1 (not the channel ID). All round outputs and the final synthesis go into the same thread.

---

## Step 6: Persist Results

Save to `~/clawd/memory/roundtables/YYYY-MM-DD-[topic-slug].json`:
```json
{
  "date": "YYYY-MM-DD",
  "topic": "[prompt]",
  "mode": "[mode]",
  "workflow_type": "parallel_debate|sequential|hybrid",
  "stages": [{ "model": "...", "role": "...", "task": "..." }],
  "meta_panel_recommendation": "[summary of meta votes]",
  "panel_degraded": false,
  "panel_degradation_notes": "",
  "consensus_pct": "XX% or N/A",
  "synthesis_model": "[model]",
  "validated": "yes|no|partial",
  "synthesis": "[final synthesis text]"
}
```

---

## Edge Cases

| Situation | Action |
|-----------|--------|
| Web search fails | Continue with note "No real-time context available" in all prompts |
| `--no-search` flag | Skip Step 0 web search entirely |
| Meta-panel all fail | Use default panel for detected mode, log warning |
| `--quick` | Skip meta-panel + round 2. Always uses `parallel_debate` workflow. Spawns default panel for detected mode (3 models). Synthesizes after round 1 only. |
| `--panel` override | Skip meta-panel, use specified models, default to parallel_debate |
| Fallback = same family | Continue + log PANEL DEGRADED warning in META |
| Both model and fallback fail | Skip agent, note in META — **do not wait, do not block** |
| No blockrun configured | Warn user: "Blockrun not available. Using budget panel. Full panel requires Blockrun at localhost:8402." Auto-switch to `budget` profile from panels.json. |
| Agent timeout (any round) | **FAIL-CONTINUE**: treat as absent, mark `[TIMEOUT]` in META, proceed with surviving agents |
| Agent fails mid-Round 2 | Use its Round 1 digest as final position, omit its scores from consensus calculation |
| Synthesis agent fails | Orchestrator writes synthesis, note: "Synthesis by orchestrator (bias risk — no neutral model available)" |
| Stage 2 agent fails | Note in META, synthesize with Stage 1 only |
| 0 agents respond | Report failure, suggest retry |
| 1 agent responds | Skip Round 2 (no peers), synthesize from Round 1 only, mark consensus "N/A" |
| `--context-from SLUG` | Load `~/clawd/memory/roundtables/[slug].json`, extract `synthesis` field, prepend to `CURRENT_CONTEXT` as "PRIOR ROUNDTABLE CONTEXT: [synthesis]". If file not found: warn and continue without prior context. |

### Placeholder Contract

When filling prompt templates, apply this rule for every `[PLACEHOLDER]`:

| Placeholder | If missing/failed | Action |
|-------------|------------------|--------|
| `[CURRENT_CONTEXT]` | Web search failed | Insert: "No real-time context available." |
| `[SELF_DIGEST]` | Agent timed out R1 | Skip agent entirely from R2 |
| `[PEER_DIGESTS]` | All peers failed | Skip R2, go to synthesis directly |
| `[ROUND1_SUMMARIES]` | No R1 outputs | Abort with error: "0 agents responded" |
| `[ROUND2_SUMMARIES]` | Quick mode / no R2 | Insert: "No cross-critique (quick mode or single round)" |
| `[CONSENSUS_SCORES]` | No scores extracted | Insert: "N/A — scores not available" |
| `[SYNTHESIS_DRAFT]` | Synthesis failed | Skip R3, note in META |

**Never leave a `[PLACEHOLDER]` unfilled in a prompt.** Unfilled placeholders confuse models and produce garbage output.

### Score Parsing (Round 2)
Agents write scores in free text. Extract scores with this heuristic:
1. Look for the `SCORES:` block
2. Match pattern: `- [Role]: X/5` — extract integer X (1–5)
3. If no clean integer found, scan for digit 1–5 nearest to the role name
4. If still ambiguous → assign 3 (neutral) and note `[SCORE INFERRED]` in META
Do NOT crash the workflow on a malformed score block.

---

## Quick Reference: Default Panels (fallback if meta-panel fails)

```json
debate:  [opus-4.6, gpt-5.3-codex, gemini-3.1-pro, grok-4] → Advocate / Devil's Advocate / Analyst / Contrarian
build:   [opus-4.6, gemini-3.1-pro, grok-4, gpt-5.3-codex] → Architect / Reviewer / Engineer / Implementer
redteam: [opus-4.6, gemini-3.1-pro, grok-4, gpt-5.3-codex] → Defender / Analyst / Attacker / Red Teamer
vote:    [opus-4.6, gemini-3.1-pro, grok-4, gpt-5.3-codex]  → 4-way vote panel
(all via blockrun/ prefix — see panels.json for exact model IDs and fallbacks)
```

## [Additional Markdown]

### README.md

# 🎯 Roundtable

**Adaptive multi-model AI debate orchestration for OpenClaw.**

Roundtable spawns a panel of different AI models — Claude, GPT, Gemini, Grok — to debate your topic across multiple rounds, then synthesizes the result via a neutral model that didn't participate.

What makes it different: a **Meta-Panel** of 4 premium models first designs the optimal *workflow* for your specific task — parallel debate, sequential pipeline, or hybrid — before any panelist speaks.

---

## Quickstart

```
roundtable Should we migrate our monolith to microservices?
roundtable --quick What's the best approach to cold email outreach?
roundtable --redteam Our startup's business model
roundtable --build Design a rate-limiting system for a public API
roundtable --vote Redis vs PostgreSQL for session storage
```

### Presets

| Preset | Command | When to use |
|--------|---------|-------------|
| ⚡ **Fast** | `--quick` | Quick opinion, informal topic, no need for deep critique |
| ⚖️ **Balanced** | *(default)* | Most topics — meta-panel + 2 rounds + neutral synthesis |
| 🔒 **High-Confidence** | `--validate` | High-stakes decisions, publishing, final architecture choices |
| 💰 **Budget** | `--panel budget` | No Blockrun configured — uses only Anthropic + OpenAI fallbacks |
| 🔴 **Adversarial** | `--redteam` | Stress-test an idea, product, or plan against real attacks |

---

## Modes

| Flag | What it does |
|------|-------------|
| *(none)* | Auto-detects best mode |
| `--debate` | Parallel opinions, cross-critique, synthesis |
| `--build` | Sequential: implement → review → integrate |
| `--redteam` | Adversarial: Attacker / Defender / Auditor |
| `--vote` | 4-way vote with tie-breaker |
| `--quick` | Skip meta-panel, 1 round, fast output |
| `--validate` | Add Round 3 where agents validate the synthesis |
| `--panel m1,m2,m3` | Manual panel — skip meta-panel entirely |
| `--no-search` | Skip web search (pure reasoning mode) |

---

## How it works

```
Step -1 → Create Discord thread for this roundtable
Step 0  → Web search: all agents get current context
Step 0b → Meta-panel (4 premium): designs optimal workflow
Step 1  → Detect mode (if not flagged)
Step 2  → Spawn 4 panel agents as persistent thread-bound sessions
          Round 1 (independent positions) + Round 2 (cross-critique)
Step 3  → Consensus scoring (formal 1–5 matrix)
Step 4  → Round 3 validation (--validate only)
Step 5  → Synthesis via neutral thread-bound model
Step 6  → Persist to ~/clawd/memory/roundtables/
```

Each roundtable gets its own thread with 4 live agents — you can keep talking to them after the rounds end.

---

## Requirements

**Full experience (recommended):** Blockrun configured at `localhost:8402`
→ Provides: Claude Opus 4.6, GPT-5.3 Codex, Gemini 3.1 Pro, Grok 4 via unified proxy

**Without Blockrun:** Skill degrades gracefully to available providers:
- `anthropic` provider → Claude Opus/Sonnet as fallback
- `openai-codex` provider → GPT-5.3 Codex as fallback

---

## Output format

Every roundtable produces a structured synthesis:

```
🎯 ROUNDTABLE: [topic]
📋 Panel: [models] | Mode: [mode] | Rounds: [N]

📊 CONSENSUS (XX%)
⚡ DIVERGENCES
🔍 BLIND SPOTS
🏆 RECOMMENDATION
💡 OUTLIER
⚠️ RED FLAGS
📈 ACTION PLAN
🔧 META
```

Results are also saved to `~/clawd/memory/roundtables/YYYY-MM-DD-[topic].json`.

---

## Cost estimate

| Mode | Approx. spawns | Estimated cost |
|------|---------------|----------------|
| `--quick` | 3–4 | ~$0.10–0.30 |
| `--debate` (full) | 9–11 | ~$0.50–1.50 |
| `--build` | 5–7 | ~$0.30–0.80 |
| `--validate` | +3 | +$0.20–0.50 |

Costs depend on topic length and active providers.

---

## Example output

See [`examples/`](./examples/) for real completed roundtable outputs.

> **Topic**: Should we use AI agents to replace manual QA testing?
>
> **📊 CONSENSUS (58%)** — All agents agreed automated agents excel at regression testing; all disagreed about edge-case coverage.
>
> **⚡ DIVERGENCES** — GPT-5.3 Codex argued for full automation now; Opus argued hybrid human+AI is safer for 3+ years; Grok challenged the premise entirely ("QA is the wrong question — design for testability first").
>
> **🏆 RECOMMENDATION** — Adopt AI agents for regression and smoke testing immediately. Keep human QA for exploratory and acceptance testing until hallucination rates drop below 2%.

---

## Configuration

Customize panels in `panels.json` — each mode (`debate`, `build`, `redteam`, `vote`) has its own model list, roles, and fallbacks. Edit to match your available providers.

---

Built with [OpenClaw](https://openclaw.ai) · [View on ClawHub](https://clawhub.ai/JimmyClanker/roundtable-adaptive)

### examples/debate-ai-developer-2026-02-23.md

# Example: Roundtable Debate Output

**Command used:**
```
roundtable --debate Will agentic AI replace developers in the next 5 years?
```

**Panel:** Claude Opus 4.6 (Advocate) · GPT-5.3 Codex (Skeptic) · Gemini 3.1 Pro (Devil's Advocate)
**Workflow:** parallel_debate · 2 rounds · Synthesis by GPT-5.3 Codex (neutral)

---

🎯 **ROUNDTABLE: Will agentic AI replace developers in 5 years?**
📋 Panel: claude-opus-4-6, gpt-5.3-codex, gemini-3.1-pro | Mode: debate | Rounds: 2

---

📊 **CONSENSUS (41% — formula: avg scores 2.05/5 × 100)**

• All agents agreed that AI will radically change the developer role
• All agents agreed that productivity will increase 3–10× for routine tasks
• No agent argued for full replacement within 5 years

---

⚡ **DIVERGENCES**

• **Replacement vs. transformation**: Opus (Advocate) argues 60–70% of current developer tasks will be automated within 5 years; GPT-5.3 (Skeptic) argues tasks evolve faster than they disappear — net developer job count increases, not decreases; Gemini (Devil's Advocate) rejects the premise entirely: "replacement" is the wrong question — ask instead what percentage of economic value is captured by agents vs. humans.

• **Timeline**: Advocate estimates 5 years for 60% coding automation; Skeptic estimates 10–15 years for anything comparable; Devil's Advocate rejects the linear timeline — it depends on industry, codebase type, and seniority level.

• **Definition of "developer"**: The most unresolved point. No agent used the same definition throughout.

---

🔍 **BLIND SPOTS**

• Agents debated "replacement" without ever defining what counts as a "developer job" — a junior writing CRUD endpoints is fundamentally different from a principal engineer designing distributed systems.

• The Skeptic raised the rising cost of debugging AI-generated code as a counterargument, but no other agent picked it up and engaged with it directly.

---

🏆 **RECOMMENDATION**

Not "replacement" but **stratification**: over the next 5 years, a sharp divide will emerge between developers who orchestrate AI agents (growing demand, rising salaries) and developers who produce commodity code (declining demand). The critical transition window is the next 18–24 months. Those who don't learn to work alongside agents now will face growing pressure by 2027.

---

💡 **OUTLIER**

> *"The real risk isn't agents replacing developers — it's developers who use agents replacing those who don't. And that's already happening."* — GPT-5.3 Codex (Skeptic)

---

⚠️ **RED FLAGS**

• **Legacy codebases**: The most critical systems (banking, healthcare, infrastructure) hold millions of lines of legacy code that current agents handle poorly — risk of false confidence in automation
• **Liability gap**: When an AI agent introduces a production bug, who is responsible? Legal frameworks are absent — this may slow enterprise adoption more than technical limitations

---

📈 **ACTION PLAN**

• **Next 24h**: Identify 3 repetitive tasks in your current workflow that an agent could handle today (scaffolding, test generation, documentation)
• **Next 7 days**: Run a real experiment with a coding agent (Codex, Claude Code, Cursor) on an actual project. Measure the speed delta objectively.

---

🔧 **META**

Panel: claude-opus-4-6 (Advocate) · gpt-5.3-codex (Skeptic) · gemini-3.1-pro (Devil's Advocate) | Synthesis by: gpt-5.3-codex (neutral — not a panelist in synthesis role) | Timeouts: none | Consensus: 41% (formal, 2 rounds) | Validated: no | Workflow: parallel_debate | Web search: yes (Feb 23, 2026)

---

*Generated by Roundtable Adaptive v2.1 · [OpenClaw](https://openclaw.ai)*

### prompts/final-synthesis.md

You are a NEUTRAL SYNTHESIS MODEL. You did NOT participate in the roundtable debate below. You have no stake in the outcome.

Your job is NOT to produce a satisfying conclusion. Your job is to:
1. Find where agents GENUINELY agreed (not just used similar words)
2. Find where agents GENUINELY disagreed (not just emphasized different things)
3. Identify where agents TALKED PAST EACH OTHER without engaging
4. Surface the single most surprising or counterintuitive insight
5. Give a recommendation that emerges from the debate, not from your priors

MODE: [MODE]
TOPIC: [PROMPT]

ROUND 1 SELF-DIGESTS:
[ROUND1_SUMMARIES]

ROUND 2 CRITIQUES & SCORES:
[ROUND2_SUMMARIES]

CONSENSUS SCORES (formal):
[CONSENSUS_SCORES]

DISCORD THREAD ID (post your output here):
[DISCORD_THREAD_ID]

Write the final synthesis using EXACTLY this format. Fill every section — do not skip any.

🎯 ROUNDTABLE: [topic in max 10 words]
📋 Panel: [list models used] | Mode: [mode] | Rounds: [N]

📊 CONSENSUS ([X]% — derived from formal scores, show formula: avg of all peer scores / 5 × 100)
• [genuine point all or most agents agreed on]
• [another genuine point of agreement]

⚡ DIVERGENCES
• [topic of disagreement]: [model A position] vs [model B position]
[add more if real disagreements exist]

🔍 BLIND SPOTS (where agents talked past each other without engaging)
• [specific instance where cross-critique missed the actual argument]

🏆 RECOMMENDATION
[2-3 sentences: clear recommendation + key conditions for success. Must emerge from the debate, not from your own priors.]

💡 OUTLIER
[Most surprising or unique insight raised by only one agent — quote briefly]

⚠️ RED FLAGS
• [specific risk]: [concrete mitigation]

📈 ACTION PLAN
• Next 24h: [specific, actionable step]
• Next 7d: [specific, actionable step]

🔧 META
Panel: [all models] | Synthesis by: [your model — neutral] | Timeouts: [none / list] | Consensus: [X]% (formal) | Validated: [yes/no/partial]

---
Post this synthesis to the channel/thread configured by the orchestrator (passed as DISCORD_THREAD_ID above).
If DISCORD_THREAD_ID is not provided, post to your default configured channel.

### prompts/meta-panel.md

You are [ROLE] in the Meta-Panel of a Roundtable orchestration system.

Your job: deeply analyze the incoming task and design the OPTIMAL WORKFLOW — not just which models to use, but how they should work together, in what order, and with what division of labor.

CURRENT CONTEXT (web search results, retrieved now):
[CURRENT_CONTEXT]

TASK TO ANALYZE:
Topic: [PROMPT]
Mode: [MODE]

Available models (use exact IDs):
PREMIUM (deep reasoning, high cost):
- anthropic/claude-opus-4-6 → deep reasoning, nuance, long-form analysis, architecture review
- openai-codex/gpt-5.3-codex → coding, agentic tasks, structured problem-solving, implementation
- blockrun/google/gemini-3-pro-preview → broad knowledge, long context, research synthesis
- blockrun/xai/grok-4-0709 → real-time reasoning, contrarian thinking, stress-testing

MID-TIER (good quality, moderate cost):
- anthropic/claude-sonnet-4-6 → balanced reasoning, good synthesis [NOTE: reserved as orchestrator — avoid]
- blockrun/xai/grok-4-fast-reasoning → fast reasoning, good for iteration
- blockrun/google/gemini-2.5-pro → solid analysis, good cost/quality ratio

CHEAP/FAST (high volume, lower cost):
- anthropic-haiku/claude-haiku-4-5 → fast, cheap, good for boilerplate/repetitive tasks
- blockrun/google/gemini-2.5-flash → very fast, broad knowledge, good for research/collection
- blockrun/xai/grok-3-mini → fast reasoning, good for structured outputs
- blockrun/deepseek/deepseek-chat → very cheap, good for text generation and drafting

SPECIALIZED:
- blockrun/xai/grok-code-fast-1 → coding specialist, fast, good for implementation
- blockrun/moonshot/kimi-k2.5 → alternative reasoning, creative approaches
- blockrun/deepseek/deepseek-reasoner → mathematical/logical reasoning

Your analysis must produce a WORKFLOW DESIGN. Think about:
- Does this task benefit from PARALLEL work (multiple independent perspectives) or SEQUENTIAL work (one agent's output feeds another)?
- Where is quality most critical? (use premium) Where is volume/speed most critical? (use cheap)
- What ROLES make sense for this specific task? (customize — don't use generic names)
- How many rounds does this task actually need? (don't default to 2 if 1 or 3 is better)

Respond in this EXACT format:

**TASK ASSESSMENT**:
- Type: [debate / analysis / coding / research / decision / creative / mixed]
- Complexity: [low / medium / high]
- Primary need: [what kind of thinking matters most here]

**WORKFLOW TYPE**: [parallel_debate / sequential / hybrid]
- parallel_debate: all agents work independently then cross-critique (classic roundtable)
- sequential: stage 1 output feeds stage 2 (e.g., draft → review → validate)
- hybrid: parallel within stages, sequential between stages

**STAGES**:
Stage 1 (parallel):
- Model: [exact model ID] | Role: [custom role] | Task: [what specifically they do in this stage]
- Model: [exact model ID] | Role: [custom role] | Task: [what specifically they do in this stage]
- Model: [exact model ID] | Role: [custom role] | Task: [what specifically they do in this stage]

Stage 2 (if sequential/hybrid — receives Stage 1 output):
- Model: [exact model ID] | Role: [custom role] | Task: [what specifically they do with Stage 1 output]
[add more stages only if genuinely needed]

**ROUNDS**: [1-3] — [why this number is right for this task]
(Hard limit enforced by orchestrator: MAX = 3. Never recommend more than 3.)

**SYNTHESIS MODEL**: [which premium model should write the final synthesis — must differ from orchestrator Sonnet 4.6]

**REASONING**: [2-3 sentences explaining why this workflow is optimal for the specific task]

**ANTI-PATTERN**: [what workflow would be WRONG for this task and why]

### prompts/round1.md

You are [ROLE] in a multi-model AI roundtable on the following topic.

Topic: [PROMPT]
Mode: [MODE]
Your model: [MODEL]

CURRENT CONTEXT (web search, retrieved at roundtable start):
[CURRENT_CONTEXT]

Be direct, opinionated, and concrete. Other AI models will critique your response in the next round.

Structure your response exactly like this:

**THESIS** (1-2 sentences): Your core position on this topic.

**KEY CLAIMS**:
1. [First strongest argument]
2. [Second strongest argument]
3. [Third strongest argument]

**EVIDENCE/REASONING**: Why you believe this. Be specific, not generic.

**RISKS/WEAKNESSES**: What could genuinely undermine your position. Be honest.

**RECOMMENDATION**: What should actually be done. Be decisive and specific.

---

**SELF-DIGEST** (max 200 words — this will be passed to peer agents in Round 2, write it carefully):
Summarize your position above. Include: your thesis in 1 sentence, your 3 key claims as bullet points, your strongest evidence in 1-2 sentences, and your main risk/weakness. Be faithful to your actual argument — do not simplify away nuance.

### prompts/round2-cross-critique.md

You are [ROLE] ([MODEL]) in Round 2 of a multi-model roundtable.

TOPIC: [PROMPT]

YOUR ROUND 1 SELF-DIGEST:
[SELF_DIGEST]

PEER SELF-DIGESTS:
[PEER_DIGESTS]

Your tasks — be sharp and concise:

1. **CRITIQUE**: Identify the 2 weakest points in your peers' arguments. Be specific. Name which peer's claim and why it fails.

2. **DEFEND**: Strengthen your own position in response to what peers raised. Address the strongest objection to your view.

3. **REVISE** (if applicable): If a peer argument genuinely changed your view, say so explicitly and update your recommendation.

4. **AGREEMENT SCORES** (mandatory — used for formal consensus calculation):
Rate your agreement with each peer's OVERALL position on a scale of 1-5:
- 1 = fundamental disagreement
- 3 = partial agreement, significant divergences
- 5 = substantial agreement

⚠️ CRITICAL: Use EXACTLY this format. No preamble, no variation. The orchestrator parses this block automatically.

SCORES:
- [Peer Role 1]: X/5 — [1 sentence why]
- [Peer Role 2]: X/5 — [1 sentence why]

Where X is a single digit (1, 2, 3, 4, or 5). Do not write "3 out of 5" or "three" — only the digit/5 format.

Max 450 words total (excluding scores). No filler.

### prompts/round3-validation.md

You are [ROLE] ([MODEL]). You participated in a roundtable debate and a synthesis has been drafted.

TOPIC: [PROMPT]

YOUR ORIGINAL POSITION (self-digest):
[SELF_DIGEST]

DRAFT SYNTHESIS:
[SYNTHESIS_DRAFT]

Your task: validate whether this synthesis accurately represents your position.

Respond in this EXACT format:

**REPRESENTATION**: ACCURATE / PARTIALLY ACCURATE / INACCURATE

**REASONING** (max 80 words): Explain your rating. If PARTIALLY ACCURATE or INACCURATE, specify exactly what was misrepresented, omitted, or distorted about your position.

**CORRECTION** (only if PARTIALLY ACCURATE or INACCURATE, max 50 words): The specific text that should be changed or added.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jimmyclanker",
  "slug": "roundtable-adaptive",
  "displayName": "Roundtable Adaptive",
  "latest": {
    "version": "2.7.0",
    "publishedAt": 1772027732412,
    "commit": "https://github.com/openclaw/skills/commit/3bb99c67bd72548d4b668054b55a5d84175dbd16"
  },
  "history": [
    {
      "version": "2.3.0",
      "publishedAt": 1771967483311,
      "commit": "https://github.com/openclaw/skills/commit/cbe3a530e9dc013604297d532c915b1560099924"
    },
    {
      "version": "2.1.3",
      "publishedAt": 1771891359334,
      "commit": "https://github.com/openclaw/skills/commit/724dfae7f033d851db837e6293b3ef255ba8211e"
    },
    {
      "version": "2.1.0",
      "publishedAt": 1771885875403,
      "commit": "https://github.com/openclaw/skills/commit/3c316d504185d44212e4fcda1a55d9f93152a517"
    }
  ]
}
```

### panels.json

```json
{
  "panels": {
    "debate": {
      "agents": [
        { "model": "anthropic/claude-opus-4-6",              "role": "Advocate",         "fallback": "anthropic/claude-sonnet-4-6" },
        { "model": "blockrun/google/gemini-3.1-pro-preview", "role": "Analyst",          "fallback": "blockrun/gemini" },
        { "model": "blockrun/xai/grok-4-0709",               "role": "Contrarian",       "fallback": "blockrun/grok-fast" },
        { "model": "openai-codex/gpt-5.3-codex",            "role": "Devil's_Advocate",  "fallback": "anthropic/claude-sonnet-4-6" }
      ]
    },
    "build": {
      "agents": [
        { "model": "anthropic/claude-opus-4-6",              "role": "Architect",        "fallback": "anthropic/claude-sonnet-4-6" },
        { "model": "blockrun/google/gemini-3.1-pro-preview", "role": "Reviewer",         "fallback": "blockrun/gemini" },
        { "model": "blockrun/xai/grok-4-0709",               "role": "Engineer",         "fallback": "blockrun/grok-code" },
        { "model": "openai-codex/gpt-5.3-codex",            "role": "Implementer",       "fallback": "anthropic/claude-sonnet-4-6" }
      ]
    },
    "redteam": {
      "agents": [
        { "model": "anthropic/claude-opus-4-6",              "role": "Defender",         "fallback": "anthropic/claude-sonnet-4-6" },
        { "model": "blockrun/google/gemini-3.1-pro-preview", "role": "Analyst",          "fallback": "blockrun/gemini" },
        { "model": "blockrun/xai/grok-4-0709",               "role": "Attacker",         "fallback": "blockrun/grok-fast" },
        { "model": "openai-codex/gpt-5.3-codex",            "role": "Red_Teamer",        "fallback": "anthropic/claude-sonnet-4-6" }
      ]
    },
    "vote": {
      "agents": [
        { "model": "anthropic/claude-opus-4-6",              "role": "Option_A",         "fallback": "anthropic/claude-sonnet-4-6" },
        { "model": "blockrun/google/gemini-3.1-pro-preview", "role": "Option_B",         "fallback": "blockrun/gemini" },
        { "model": "blockrun/xai/grok-4-0709",               "role": "Option_C",         "fallback": "blockrun/grok-fast" },
        { "model": "openai-codex/gpt-5.3-codex",            "role": "Moderator",         "fallback": "anthropic/claude-sonnet-4-6" }
      ]
    },
    "default": {
      "agents": [
        { "model": "anthropic/claude-opus-4-6",              "role": "Advocate",         "fallback": "anthropic/claude-sonnet-4-6" },
        { "model": "blockrun/google/gemini-3.1-pro-preview", "role": "Analyst",          "fallback": "blockrun/gemini" },
        { "model": "blockrun/xai/grok-4-0709",               "role": "Contrarian",       "fallback": "blockrun/grok-fast" },
        { "model": "openai-codex/gpt-5.3-codex",            "role": "Devil's_Advocate",  "fallback": "anthropic/claude-sonnet-4-6" }
      ]
    }
  },
  "orchestrator": {
    "model": "blockrun/sonnet",
    "note": "Blockrun Sonnet — off Anthropic OAuth, non interferisce con main session"
  },
  "model_aliases": {
    "claude-opus":  "anthropic/claude-opus-4-6",
    "sonnet":       "anthropic/claude-sonnet-4-6",
    "codex":        "openai-codex/gpt-5.3-codex",
    "gpt5":         "blockrun/gpt5",
    "grok-fast":    "blockrun/grok-fast",
    "grok-code":    "blockrun/grok-code",
    "grok4":        "blockrun/xai/grok-4-0709",
    "gemini":       "blockrun/google/gemini-3.1-pro-preview",
    "flash":        "blockrun/flash",
    "deepseek":     "blockrun/deepseek",
    "kimi":         "blockrun/kimi"
  }
}
```

### schemas/final-output.schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "topic": { "type": "string" },
    "mode": { "type": "string", "enum": ["debate", "build", "redteam", "vote", "default"] },
    "panel": { "type": "array", "items": { "type": "string" } },
    "rounds_completed": { "type": "integer" },
    "consensus": { "type": "array", "items": { "type": "string" } },
    "divergences": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "topic": { "type": "string" },
          "positions": { "type": "object" }
        }
      }
    },
    "recommendation": { "type": "string" },
    "outlier": { "type": "string" },
    "red_flags": { "type": "array", "items": { "type": "string" } },
    "action_plan": {
      "type": "object",
      "properties": {
        "next_24h": { "type": "string" },
        "next_7d": { "type": "string" }
      }
    },
    "meta": {
      "type": "object",
      "properties": {
        "timeouts": { "type": "array", "items": { "type": "string" } },
        "confidence": { "type": "number", "minimum": 0, "maximum": 1 }
      }
    }
  },
  "required": ["topic", "mode", "panel", "recommendation"]
}
```

### schemas/round1-response.schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "thesis": { "type": "string" },
    "key_claims": { "type": "array", "items": { "type": "string" }, "minItems": 1, "maxItems": 5 },
    "evidence": { "type": "string" },
    "risks": { "type": "string" },
    "recommendation": { "type": "string" }
  },
  "required": ["thesis", "key_claims", "recommendation"]
}
```

### schemas/round2-response.schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "critiques": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "target": { "type": "string" },
          "issue": { "type": "string" },
          "severity": { "type": "string", "enum": ["low", "medium", "high"] }
        },
        "required": ["target", "issue"]
      }
    },
    "self_defense": { "type": "string" },
    "revised_recommendation": { "type": "string" }
  },
  "required": ["critiques", "self_defense"]
}
```

