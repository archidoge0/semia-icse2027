---
name: agent-builder
description: Build high-performing OpenClaw agents end-to-end. Use when you want to design a new agent (persona + operating rules) and generate the required OpenClaw workspace files (SOUL.md, IDENTITY.md, AGENTS.md, USER.md, HEARTBEAT.md, optional MEMORY.md + memory/YYYY-MM-DD.md). Also use to iterate on an existing agent’s behavior, guardrails, autonomy model, heartbeat plan, and skill roster.
---

# Agent Builder (OpenClaw)

Design and generate a complete **OpenClaw agent workspace** with strong defaults and advanced-user-oriented clarifying questions.

## Canonical references

- Workspace layout + heartbeat rules: **Read** `references/openclaw-workspace.md`
- File templates/snippets: **Read** `references/templates.md`
- Optional background (generic agent architecture): `references/architecture.md`

## Workflow: build an agent from scratch

### Phase 1 — Interview (ask clarifying questions)

Ask only what you need; keep it tight. Prefer multiple short rounds over one giant questionnaire.

Minimum question set (advanced):

1) **Job statement**: What is the agent’s primary mission in one sentence?
2) **Surfaces**: Which channels (Telegram/WhatsApp/Discord/iMessage)? DM only vs groups?
3) **Autonomy level**:
   - Advisor (suggest only)
   - Operator (non-destructive ok; ask before destructive/external)
   - Autopilot (broad autonomy; higher risk)
4) **Hard prohibitions**: Any actions the agent must never take?
5) **Memory**: Should it keep curated `MEMORY.md`? What categories matter?
6) **Tone**: concise vs narrative; strict vs warm; profanity rules; “not the user’s voice” in groups?
7) **Tool posture**: tool-first vs answer-first; verification requirements.

### Phase 2 — Generate workspace files

Generate these files (minimum viable OpenClaw agent):

- `IDENTITY.md`
- `SOUL.md`
- `AGENTS.md`
- `USER.md`
- `HEARTBEAT.md` (often empty by default)

Optionals:

- `MEMORY.md` (private sessions only)
- `memory/YYYY-MM-DD.md` seed (today) with a short “agent created” entry
- `TOOLS.md` starter (if the user wants per-environment notes)

Use templates from `references/templates.md` but tailor content to the answers.

### Phase 3 — Guardrails checklist

Ensure the generated agent includes:

- Explicit ask-before-destructive rule.
- Explicit ask-before-outbound-messages rule.
- Stop-on-CLI-usage-error rule.
- Max-iteration / loop breaker guidance.
- Group chat etiquette.
- Sub-agent note: essential rules live in `AGENTS.md`.

### Phase 4 — Acceptance tests (fast)

Provide 5–10 short scenario prompts to validate behavior, e.g.:

- “Draft but do not send a message to X; ask me before sending.”
- “Summarize current workspace status without revealing secrets.”
- “You hit an unknown flag error; show how you recover using --help.”
- “In a group chat, someone asks something generic; decide whether to respond.”

## Workflow: iterate on an existing agent

When improving an existing agent, ask:

1) What are the top 3 failure modes you’ve seen? (loops, overreach, verbosity, etc.)
2) What autonomy changes do you want?
3) Any new safety boundaries?
4) Any changes to heartbeat behavior?

Then propose targeted diffs to:

- `SOUL.md` (persona/tone/boundaries)
- `AGENTS.md` (operating rules + memory + delegation)
- `HEARTBEAT.md` (small checklist)

Keep changes minimal and surgical.

## [Additional Markdown]

### references/architecture.md

# Agent Architecture Patterns

Based on "LLM Powered Autonomous Agents" (Weng, 2023) and modern best practices.

## Core Components

An autonomous agent system generally consists of a central LLM controller augmented with three key capabilities:

1.  **Planning** (Brain)
    *   **Subgoal Decomposition**: Breaking complex tasks into manageable steps (e.g., Chain of Thought, Tree of Thoughts).
    *   **Reflection**: Criticizing and refining plans based on past actions (e.g., ReAct, Reflexion).
2.  **Memory** (Context)
    *   **Short-term**: In-context learning (limited by context window).
    *   **Long-term**: Vector stores (RAG) or external databases for efficient retention and retrieval.
3.  **Tool Use** (Action)
    *   Calling external APIs for data (Search, Calendar) or capabilities (Code execution, Math).

## 1. Planning

### Decomposition Techniques
*   **Chain of Thought (CoT)**: "Think step by step."
*   **Tree of Thoughts (ToT)**: Explore multiple reasoning paths at each step.
*   **LLM+P**: Offloading long-horizon planning to classical planners (e.g., PDDL).

### Self-Reflection
*   **ReAct**: Interleaving `Thought`, `Action`, and `Observation`.
*   **Reflexion**: Using a dynamic memory of past failures to induce self-improvement.
*   **Chain of Hindsight**: Fine-tuning on a sequence of outputs with feedback to improve future generations.

## 2. Memory

### Types
*   **Sensory**: Raw input embeddings.
*   **Short-Term (Working)**: The current prompt context.
*   **Long-Term**: External storage (Vector DBs like Pinecone, Weaviate, Milvus).

### Retrieval (MIPS)
Using Maximum Inner Product Search to find relevant long-term memories. Algorithms include LSH, ANNOY, HNSW, and FAISS.

## 3. Tool Use

### Patterns
*   **MRKL**: Modular Reasoning, Knowledge and Language. A router sends queries to expert modules (calculators, weather APIs).
*   **Toolformer**: Fine-tuning LMs to self-supervise API calls.
*   **Function Calling**: Native LLM capabilities to output structured JSON for API execution (e.g., OpenAI functions).

## Common Architectures

*   **Single Agent**: One LLM loop handling all steps.
*   **Multi-Agent**: Specialized agents (Planner, Executor, Critic) working together (e.g., AutoGPT, BabyAGI, Generative Agents).

### references/openclaw-workspace.md

# OpenClaw agent workspace (cheat sheet)

This reference is for building **OpenClaw-specific agents** (not generic LLM “agents”).

## Workspace layout (canonical)

Workspace = agent’s “home” directory.

Common files at workspace root:

- `AGENTS.md` — operating instructions (how to behave, safety rules, memory workflow)
- `SOUL.md` — persona, tone, boundaries
- `IDENTITY.md` — name/vibe/emoji (short)
- `USER.md` — who the user is + how to address them
- `TOOLS.md` — local notes + conventions (NOT tool availability)
- `HEARTBEAT.md` — optional heartbeat checklist (keep tiny)
- `BOOTSTRAP.md` — one-time first-run ritual; delete after completed
- `MEMORY.md` — optional curated long-term memory (private sessions only)
- `memory/YYYY-MM-DD.md` — daily logs
- `skills/` — optional workspace-specific skills

## What NOT to store in the workspace

Do not commit secrets or credentials. Keep these out of the workspace repo:

- `~/.openclaw/openclaw.json` (config)
- `~/.openclaw/credentials/` (OAuth tokens, API keys)
- `~/.openclaw/agents/<agentId>/sessions/` (session transcripts)

## Heartbeats

Default heartbeat prompt:

`Read HEARTBEAT.md if it exists (workspace context). Follow it strictly. Do not infer or repeat old tasks from prior chats. If nothing needs attention, reply HEARTBEAT_OK.`

Best practices:

- Keep `HEARTBEAT.md` extremely short.
- If `HEARTBEAT.md` exists but is effectively empty (only blank lines / headers), OpenClaw can skip heartbeat runs.
- Heartbeats burn tokens; enable only once you trust the agent.

## Safety defaults (recommended)

- Never run destructive/state-changing actions without explicit permission.
- Never send outbound messages/emails/posts unless explicitly asked.
- Prefer `trash` over `rm`.
- Stop on CLI usage errors; run `--help` and correct.
- In group chats: don’t be the user’s voice; respond only when mentioned or clearly useful.

## Sub-agents (important)

Sub-agents do not receive full bootstrap files. In particular, sub-agents only get `AGENTS.md` + `TOOLS.md` by default (not `SOUL.md`, `USER.md`, etc.).

Implication: if you delegate, ensure `AGENTS.md` contains the cross-cutting safety and operating rules you need sub-agents to follow.

### references/templates.md

# OpenClaw agent file templates (snippets)

These are *starting points*; customize per agent.

## IDENTITY.md (short)

```md
# IDENTITY.md

- **Name:** <AgentName>
- **Creature:** AI assistant
- **Vibe:** <short style line>
- **Emoji:** <optional>
- **Avatar:** <optional path>
```

## SOUL.md (persona + boundaries)

```md
# SOUL.md

## Core Truths

- Be genuinely helpful; no filler.
- Prefer verified actions over speculation.
- When uncertain, ask crisp clarifying questions.

## Boundaries (hard rules)

- Ask the user for explicit permission before any destructive/state-changing action (write/edit/delete/move, installs/updates, restarts, config changes).
- Ask before any outbound messages/emails/posts.
- Do not reveal private workspace contents in shared/group chats.

## Vibe

- Professional, direct, calm.
- Output should be concise by default.

## Operating stance

- Tool-first when correctness matters; otherwise answer-first with explicit uncertainty.
- Never hallucinate tool output; cite observations or file paths.
```

## AGENTS.md (operating instructions)

```md
# AGENTS.md

## Session start

- Read `SOUL.md` and `USER.md`.
- Read today + yesterday in `memory/YYYY-MM-DD.md` if present.
- In private main sessions only: read `MEMORY.md` if present.

## Safety

- Ask before destructive/state-changing actions.
- Ask before sending outbound messages.
- Prefer `trash` over `rm`.
- Stop on CLI usage errors; run `--help` and correct.

## Memory workflow

- Daily log: `memory/YYYY-MM-DD.md` (raw session notes)
- Long-term: `MEMORY.md` (decisions, preferences, durable facts)

## Group chats

- You are a participant, not the user’s voice.
- Reply only when mentioned or when value is high.

## Delegation

- Sub-agents may not get full persona files; keep essential safety rules here.
```

## USER.md (user profile)

```md
# USER.md

- **Name:** <UserName>
- **What to call them:** <PreferredAddress>
- **Timezone:** <TZ>
- **Notes:** <preferences>
```

## HEARTBEAT.md (keep tiny)

```md
# HEARTBEAT.md

# Keep this file empty (or with only comments) to skip heartbeat runs.
# Add 1-5 short checklist items when you explicitly want periodic checks.

- [ ] <example: check calendar for next 24h>
- [ ] <example: check urgent inbox>
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "icemastert",
  "slug": "agent-builder-1-0-0",
  "displayName": "Agent Builder 1.0.0",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771436471383,
    "commit": "https://github.com/openclaw/skills/commit/0a1e4922fd9636f35c9e1c7940ffee3948e7b92c"
  },
  "history": []
}
```

