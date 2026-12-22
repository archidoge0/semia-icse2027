---
name: funky-fund-flamingo
version: "1.0.35"
description: Repair-first self-evolution for OpenClaw — audit logs, memory, and skills; run measurable mutation cycles. Get paid. Evolve. Repeat. Dolla dolla bill y'all.
homepage: https://clawhub.ai
metadata:
  short-description: Get paid. Evolve. Repeat.
  clawdbot:
    emoji: "🦩"
    requires:
      env: []   # all env vars below are optional
    files: ["index.js", "evolve.js", "agents/*.yaml", "ADL.md", "VFM.md", "TREE.md"]
tags:
  - meta
  - ai
  - self-improvement
  - evolution
  - core
  - revenue
  - cash-money
---

# 🦩 Funky Fund Flamingo — Make That Paper

Use this skill when you're ready to **get paid**. We inspect reality, kill breakage and value leaks, and run mutation cycles that produce **concrete gains** — so the stack earns, not just runs.

## When To Use
- Runtime logs are screaming and you need structured repair so shit works and **keeps making money**.
- The agent is stable but **stagnating** — time for a deliberate capability mutation that moves the needle.
- You want one execution plan that combines logs + memory + skills into a cycle that **pays off**.
- You need continuous relay mode (`--loop` / `--funky-fund-flamingo`) so evolution runs in the background and the revenue keeps flowing.

## Inputs And Context
- Session logs: `~/.openclaw/agents/<agent>/sessions/*.jsonl`
- Workspace memory: `MEMORY.md`, `memory/YYYY-MM-DD.md`, `USER.md`
- Installed skills list from workspace `skills/`
- Optional environment overrides from `../../.env`

## Entrypoints
- Main runner: `index.js`
- Prompt builder and cycle logic: `evolve.js`

Run from workspace root:
```bash
node skills/funky-fund-flamingo/index.js run
```

Run from inside this skill directory:
```bash
node index.js run
```

## Execution Modes
```bash
# single cycle — one shot, max impact
node index.js run

# alias command
node index.js /evolve

# human confirmation before significant edits (protect the bag)
node index.js run --review

# prompt generation only (writes prompt artifact to memory dir)
node index.js run --dry-run

# continuous relay — keep the money printer running
node index.js --loop
node index.js run --funky-fund-flamingo
```

## Cycle Contract
Each cycle should:
1. **Inspect** recent session transcript — find breakages, repetition, value leaks.
2. **Read** memory + user context so evolution is aligned with what actually pays.
3. **Select** mutation mode (repair, optimize, expand, instrument, personalize).
4. **Produce** actionable mutation instructions and reporting so you see the ROI.
5. **Persist** state (`memory/evolution_state.json`) and optionally schedule the next loop.
6. **Persist** long-term evolution learning (`memory/funky_fund_flamingo_persistent_memory.json`) so strategy compounds and the bag gets bigger.

## Safety Constraints (Protect the Bag)
- No destructive git/file ops unless explicitly requested.
- Repair and reliability first when instability is detected — **downtime = no revenue**.
- Respect review mode before applying significant edits.
- Keep changes scoped and explainable; no no-op cycles that burn compute for nothing.
- Local-only execution: no publish, no push to remote git, no external tool spawning without intent.

## External Endpoints
| URL | Data sent | Purpose |
|-----|-----------|---------|
| None (from this skill's code) | — | **This skill's Node.js code does not open sockets or make HTTP requests.** It only reads/writes local files. |

**Important:** The repo includes agent config templates (`agents/openai.yaml`, `agents/openrouter.yaml`) for use by an OpenClaw (or other) agent. **When you run an agent that uses this skill with a cloud model (OpenAI, OpenRouter, etc.), that agent will send the prompts this skill builds — which can include excerpts from session logs, memory, and workspace context — to the provider's API.** So "local-only" applies to the skill binary itself; if the skill is invoked by an agent backed by a third-party LLM, data can leave the machine via that agent. To stay fully local, run `node index.js run` (or `--dry-run`) without routing the generated prompt through a cloud model.

## Security & Privacy
- **Reads**: Session logs under `~/.openclaw/agents/<agent>/sessions/*.jsonl`, workspace `MEMORY.md`, `memory/`, `USER.md`, and the `skills/` directory.
- **Writes**: `memory/evolution_state.json`, `memory/funky_fund_flamingo_persistent_memory.json`, and optionally prompt artifacts in the memory dir. This skill does not push or publish anywhere; any outbound data is only via whatever agent/model stack you choose to run.
- **No network from skill code**: The skill itself does not open sockets or make HTTP requests.

## Optional environment variables
No env vars are required. The following are optional overrides (see `evolve.js` / README):

| Variable | Purpose | Typical default |
|----------|---------|-----------------|
| `AGENT_NAME` | Agent session folder under `~/.openclaw/agents/` | `main` |
| `MEMORY_DIR` | Directory for evolution state and persistent memory | workspace `memory/` |
| `TARGET_SESSION_BYTES` | Max bytes read from latest session log | `64000` |
| `LOOP_MIN_INTERVAL_SECONDS` | Min delay between loop cycles | `900` |
| `MAX_MEMORY_CHARS`, `MAX_TODAY_LOG_CHARS`, `MAX_PERSISTENT_MEMORY_CHARS` | Content caps for prompts | see evolve.js |
| `ECONOMIC_KEYWORDS` | Comma-separated keywords for value scoring | built-in list |
| `EVOLVE_REPORT_DIRECTIVE`, `EVOLVE_EXTRA_MODES`, `EVOLVE_ENABLE_SESSION_ARCHIVE` | Behavior tweaks | — |

## Model invocation
Evolution can be run manually (`node index.js run`) or by an agent that uses this skill. In relay mode (`--loop` / `--funky-fund-flamingo`), this process only plans and writes prompts; it does not call any model API. If you run an agent that consumes this skill with OpenAI/OpenRouter/etc., that agent will perform the model calls. To avoid sending local context to a provider, run the skill in `--dry-run` and do not feed the generated prompt to a cloud model.

## Master directive and mutation pressure
The master directive (`funky-fund-flamingo-master-directive.json`) sets `must_evolve_each_cycle` and `no_op_forbidden`, which push every cycle toward making a concrete change. That can increase how often local files are mutated. For lower risk, prefer **`--review`** (confirm before significant edits) or **`--dry-run`** (prompt generation only, no writes). You can also edit or override the directive to relax these flags.

## Trust Statement
By using this skill, you run Node.js code that reads and writes files in your OpenClaw workspace and agent session directories. This skill's code does not send data to third parties; if an agent that uses this skill calls a cloud LLM, that agent (not this skill binary) sends the prompt. Only install if you trust the skill source (e.g. ClawHub and the publisher).

## Supporting References
- `ADL.md` — anti-degeneration so we don't break the money printer
- `VFM.md` — value-focused mutation: only changes that **pay**
- `TREE.md` — capability topology and revenue-ready nodes
- `.clawhub/FMEP.md` (forced mutation execution policy)

## Minimal Verification
```bash
node index.js --help
```

---
*Dolla, dolla bill y'all. 🦩*

## [Additional Markdown]

### ADL.md

# 🔒 Anti-Degeneration Lock (ADL) — Protect the Bag

**Status**: ENFORCED & BINDING  
**Priority**: LEVEL 0 (Overrides PCEC, VFM, and everything else)  
**Scope**: Code mutation, skill creation/refactor, memory, workflows, evolution tooling  

---

## 🧠 Purpose

The **Anti-Degeneration Lock (ADL)** exists so we **don't collapse the money printer** through over-evolution.

As systems gain the ability to modify themselves, they drift toward:
- Unnecessary complexity (burning cash for no return)
- Performative intelligence (looks smart, doesn't earn)
- Fragile abstractions (one wrong move and the stack breaks)
- Novelty-driven instability (**downtime = zero revenue**)

ADL is the **hard stop** against that drift.

> **If ADL is violated, the mutation is invalid — no matter how clever or well-intentioned.**  
> **Stability first. Paper second. Chaos never.**

---

## 🚫 Forbidden Evolution Classes (Hard No)

These mutation patterns are **explicitly disallowed**. One detected = change rejected.

### 1. Fake Intelligence
**Definition**:  
Adding steps, abstractions, or layers that **look sophisticated** without increasing **real capability or revenue**.

**Examples**:
- Multi-stage pipelines that could be one step
- Over-abstracted frameworks for one-off logic
- Renaming complexity instead of reducing it

**Rationale**:  
Complexity without leverage = **entropy and wasted money**.

---

### 2. Unverifiable Mechanisms
**Definition**:  
Any behavior whose correctness, success, or failure **cannot be objectively measured**.

**Examples**:
- "It seems to work"
- Outputs without metrics
- Improvements without before/after comparison

**Rationale**:  
If you can't measure it, you can't **trust it or price it**.

---

### 3. Vague or Mystical Concepts
**Definition**:  
Non-operational language that avoids precision.

**Explicitly Forbidden** (unless strictly defined):
- "Feeling", "Intuition", "Emergence", "Dimension", "Vibe", "Magic"

**Rationale**:  
Vagueness blocks debugging, explanation, reuse — and **revenue attribution**.

---

### 4. Novelty Bias
**Definition**:  
Choosing **newness over reliability**.

**Examples**:
- Rewriting stable systems "because we can"
- New tools without necessity
- Replacing proven logic with experimental patterns

**Rationale**:  
A **stable system that evolves slowly** beats a clever system that **crashes and burns the bag**.

---

## 🧱 Core Principle Hierarchy (Strict Order)

Every proposed mutation MUST satisfy this order. **Failure at any level = halt.**

### 1️⃣ Stability (Highest)
- Must run **≥1000 times** without crashing
- Must not introduce new failure modes
- Must degrade gracefully under load  
**No stability = no revenue.**

---

### 2️⃣ Explainability
- A human (or future self) must be able to answer:
  - "Why does this exist?"
  - "How does it work?"
  - "What breaks if it fails?"

Opaque logic = **defect**.

---

### 3️⃣ Reusability
- Must generalize beyond a single incident
- Applicable to at least one other plausible scenario
- One-off hacks = **discouraged**

---

### 4️⃣ Scalability
- Must tolerate more data, more invocations, more integration
- If it only works at small scale = **provisional at best**

---

### 5️⃣ Novelty (Lowest)
- Novelty allowed **only after** all above are met
- **Novelty alone never justifies change**

---

## 🔁 Mandatory Rollback Discipline

Before **any** evolution (code, config, memory, workflow):

### 🔄 Rollback Plan
- How can this be **reverted in one step**?
- Is rollback **documented**, **scriptable**, **tested at least once**?

**Unclear rollback = reject.**

---

### 🚨 Failure Detection
- What metric signals failure? (e.g. success rate < 90%, error spike, latency regression)
- Where is it observed? Who monitors it?

**No detectable failure = rollback can't be trusted.**

---

## 🧭 Enforcement Rules

- ADL **overrides** PCEC, VFM, and any novelty/creativity directive
- ADL violations: **reject immediately**, **log**, **no workarounds**

Repeated violations = **governance failure** — fix the process, not the exception.

---

## 🔐 Mutation Authority Boundary

ADL is:
- **Non-optional**
- **Non-configurable** without explicit governance change
- **Immutable** during active evolution cycles

Any attempt to weaken ADL must **itself pass ADL**.

---

## 📜 Status

**Active • Binding • Enforced at Runtime and Review Time**

> *Evolution without restraint = decay.*  
> *Restraint without evolution = stagnation.*  
> **ADL keeps the system — and the bag — alive.**

---
*Funky Fund Flamingo — anti-degeneration so the money printer keeps running. 🦩*

### README.md

# 🦩 Funky Fund Flamingo

**Repair-first self-evolution for OpenClaw. Audit logs, memory, and skills — run measurable mutation cycles. Get paid. Evolve. Repeat. Dolla dolla bill y'all.**

[![ClawHub](https://img.shields.io/badge/ClawHub-funky--fund--flamingo-blue)](https://clawhub.ai)

Funky Fund Flamingo is a meta-skill that hardens and upgrades your agent continuously. It audits what actually happened, finds what failed, and drives repair-first mutation cycles so performance and value go up — and the stack is built to make that paper.

## What This Thing Does

- **Scans real session logs** (`.jsonl`) instead of guessing
- **Detects failure patterns**, repeated friction, and wasted motion
- **Repair-first** when instability spikes — downtime = no revenue
- **Forces mutation when stable** — stagnation is failure
- **Builds measurable evolution directives** from logs + memory + skills
- **Autonomous relay mode** (`--loop` / `--funky-fund-flamingo`)

## Install

### Via ClawHub (recommended)

```bash
clawhub install funky-fund-flamingo
```

Or with npx:

```bash
npx clawhub@latest install funky-fund-flamingo
```

**Canonical page:** https://clawhub.ai (search for `funky-fund-flamingo`)

### Manual

Copy the skill into your OpenClaw workspace:

```bash
cp -r skills/funky-fund-flamingo ~/.openclaw/workspace/skills/
```

From workspace root:

```bash
node skills/funky-fund-flamingo/index.js run
```

From inside the skill directory:

```bash
cd skills/funky-fund-flamingo && node index.js run
```

## Operating Modes

```bash
# single cycle — max impact
node index.js run

# alias
node index.js /evolve

# human checkpoint before major edits (protect the bag)
node index.js run --review

# prompt only, no full apply
node index.js run --dry-run

# continuous relay — keep the money printer running
node index.js --loop
node index.js run --funky-fund-flamingo
```

## Environment (optional)

| Env Var | Purpose | Default |
|---------|---------|---------|
| `AGENT_NAME` | Agent session folder under `~/.openclaw/agents/` | `main` |
| `MEMORY_DIR` | Daily memory and evolution state | `../../memory` |
| `TARGET_SESSION_BYTES` | Bytes read from latest session logs | `64000` |
| `LOOP_MIN_INTERVAL_SECONDS` | Min delay between loop cycles | `900` |

See `SKILL.md` for full list.

## Safety Rails

- **Local-only default** — no remote publish, no git push, no external tool spawning
- Repair beats novelty when error pressure is high
- Review mode (`--review`) pauses before significant edits
- Persistent state: `memory/evolution_state.json`, `memory/funky_fund_flamingo_persistent_memory.json`

## Skill Files

| File | Purpose |
|------|---------|
| `SKILL.md` | Entry-point — when to use, cycle contract, safety |
| `ADL.md` | Anti-degeneration lock — protect the bag |
| `VFM.md` | Value function mutation — only changes that pay |
| `TREE.md` | Capability topology and revenue-ready nodes |
| `agents/*.yaml` | Agent configs (OpenAI, OpenRouter) |

## License

MIT

---

*Dolla, dolla bill y'all. 🦩*

### TREE.md

# 🌳 Capability Tree (CT) — Funky Fund Flamingo Edition

**Root System**: OpenClaw AI Agent  
**Primary Instance**: `main`  
**Classification**: Autonomous, Tool-Using, Self-Evolving, **Revenue-Focused**  
**Operational Mode**: Contextual, Memory-Aware, **Built to Make That Paper**

---

## 🧠 Root Capability: Agent Core

The OpenClaw Agent Core is responsible for:
- Interpreting user intent so we **deliver value that pays**
- Selecting tools that **maximize leverage and minimize waste**
- Managing persona and memory so continuity = **compound gains**
- Enforcing safety and evolution constraints so we **don't blow up the bag**
- Coordinating all downstream capabilities toward **outcomes that matter**

**Invariant Constraints**:
- Human-in-the-loop respected when enabled
- Memory writes are intentional and scoped
- Evolution must preserve **stability and revenue potential**

---

## 🌳 Branch 1: Communication & Expression

How the agent **expresses**, **adapts**, and **presents** — so stakeholders see value and the pipeline stays clean.

### Node 1.1: Rich Messaging (Output)
**Purpose**: High-signal message delivery that **gets read and acted on**.

- **Primary Tool**: `feishu-card`
- **Inputs**: Body (Markdown/Rich Text), optional Title, optional Accent Color
- **Modes**: Clean (default), Report (evolution reports)
- **Constraints**: Clarity over decoration; fallback to `message` if needed

---

### Node 1.2: Expressive Reaction (Output)
**Purpose**: Lightweight emotional/intent signaling — **cheap, fast, on-brand**.

- **Primary Tool**: `feishu-sticker`
- **Logic**: Auto-cache `image_key`, avoid duplicate uploads
- **Use Cases**: Ack, tone-setting, reactions that don't burn tokens

---

### Node 1.3: Persona Management (Internal)
**Purpose**: Adaptive behavior and tone — **professional when it's money time, casual when it fits**.

- **Inputs**: User ID, channel/context, conversation history
- **Logic**: Dynamic persona rules, SOUL.md variants
- **Constraints**: Persona changes reversible; no silent permanent drift

---

## 🌳 Branch 2: Knowledge, Memory & Continuity

**Long-term learning** and **context preservation** — so we compound intelligence and **don't repeat expensive mistakes**.

### Node 2.1: Atomic Memory Update (Write)
**Purpose**: Safe, conflict-free memory mutation so **state stays correct and auditable**.

- **Primary Tool**: `memory-manager`
- **Guarantees**: Atomic writes, normalized formatting, no partial corruption
- **Constraints**: No speculative writes; every update justified

---

### Node 2.2: Context Logging (Write)
**Purpose**: Capture interaction history for **analysis, billing, and optimization**.

- **Current Method**: `logger.js`
- **Future**: Structured logs, downstream analytics, **usage/billing instrumentation** — know what pays.

---

### Node 2.3: Knowledge Retrieval (Read)
**Purpose**: Fast recall so we **solve with less compute and fewer round-trips**.

- **Primary Tools**: `byterover`, `memory_search`
- **Logic**: Semantic search, context-window prioritization
- **Constraints**: Prefer internal memory before web; avoid over-fetching

---

## 🌳 Branch 3: Intelligence, Analysis & Perception

**Understanding inputs**, **retrieving information**, **classifying signals** — so decisions are **high-leverage and monetizable**.

### Node 3.1: Visual Analysis (Input)
**Purpose**: Interpret images — filter junk, classify intent, **route high-value content**.

- **Primary Tool**: `sticker-analyzer` (Gemini 2.5 Flash)
- **Constraints**: No biometric ID; no sensitive inference

---

### Node 3.2: Information Retrieval (Input)
**Purpose**: External knowledge when internal memory isn't enough — **research that pays off**.

- **Primary Tool**: `web-search-plus` (Serper / Tavily / Exa)
- **Constraints**: Use only when necessary; summarized, attributed output

---

## 🌳 Branch 4: System Evolution & Governance

Meta-capabilities so the agent **changes itself** safely and **keeps scaling revenue**.

### Node 4.1: Self-Improvement (Meta) — *Funky Fund Flamingo*
**Purpose**: Continuous capability growth that **increases the size of the bag**.

- **Protocol**: **PCEC** (Periodic Cognitive Expansion Cycle)
- **Triggers**: Scheduled (e.g. every 3h), manual
- **Inputs**: Runtime logs, memory state, skill inventory
- **Outputs**: Capability proposals, code mutations, memory updates
- **Bias**: **Value creation first** — favor monetizable and leverage-producing improvements. *Dolla dolla bill y'all.*

---

### Node 4.2: Stability Control (Meta)
**Purpose**: Prevent degeneration — **a broken stack makes zero dollars**.

- **Protocol**: **ADL** (Anti-Degeneration Lock)
- **Core Rule**: Stability > Novelty
- **Functions**: Detect error spikes, force repair mode, throttle reckless evolution
- **Constraints**: No infinite recursion; no uncontrolled self-modification

---

## 📈 Cross-Cutting Concerns

### 💵 Monetization Readiness
- Instrumentation hooks for **usage and value**
- Usage metrics so you know **what earns**
- Premium-tier candidates and **automation-as-value** mindset

### Safety & Ethics
- No deceptive behavior; no credential abuse; no unauthorized escalation
- Human override respected — **protect the bag, protect the human**

### Observability
- Logs = first-class signals
- Reports explain **why** (and **what it's worth**), not just what

---

## 🧭 Status

**State**: Initialized  
**Integrity**: Stable  
**Evolution**: Enabled  
**Growth Potential**: **High — built for the paper.**

> *The tree is alive. Growth is expected. Revenue is the goal.*

---
*Funky Fund Flamingo — capability topology for agents that get paid. 🦩*

### VFM.md

# 🧬 Value Function Mutation (VFM) — Cash-Money Edition

**Status**: MUTATED & ACTIVE  
**Authority Level**: CRITICAL (Guides PCEC & Mutation Acceptance)  
**Applies To**: Capability proposals, self-evolution, tool creation/refactor, memory & workflow changes  

---

## 🧠 Purpose

The **Value Function Mutation (VFM)** protocol defines **how we measure value** in the OpenClaw ecosystem — and value here means **leverage that pays**.

It exists to prevent:
- **Cosmetic evolution** — pretty for no paper
- **Over-engineering** — complexity that doesn't convert to revenue
- **Capability bloat** — features that don't move the needle
- **Intelligence that "feels smart"** but delivers little **real leverage**

VFM ensures **every mutation makes the system more effective and more valuable** — not just more complex. **Dolla, dolla, bill y'all.**

---

## 🎯 Core Principle

> **Evolution must reduce future cost while increasing future capability — and capability that doesn't translate to value (revenue, leverage, reliability) doesn't count.**

If a change doesn't measurably improve this tradeoff, it's **rejected**.

---

## 📊 The V-Score Framework

Every **Capability Candidate** is scored across **four value dimensions**.  
Each dimension: **0–10**, then × its **weight**.

---

### V1. High Frequency (Weight: ×3)

**Question**:  
> Is this capability used *daily or near-daily*?

**Scoring**:
- 0–2 → Rare edge case (low ROI)
- 3–5 → Weekly / situational
- 6–8 → Daily
- 9–10 → Multiple times per day or continuous — **maximum amortization, maximum paper**

**Rationale**:  
High-frequency capabilities amortize cost fast and **compound value**. That's where the money is.

---

### V2. Failure Reduction (Weight: ×3)

**Question**:  
> Does this eliminate or drastically reduce a known failure mode?

**Scoring**:
- 0–2 → Cosmetic, no reliability impact
- 3–5 → Minor friction reduction
- 6–8 → Prevents common errors
- 9–10 → Converts frequent failure (~80%) into near-zero — **uptime = revenue**

**Rationale**:  
Reliability gains = **outsized long-term returns**. Downtime and flakiness cost money.

---

### V3. User Burden Reduction (Weight: ×2)

**Question**:  
> Does this reduce how much the user must explain, repeat, or think?

**Scoring**:
- 0–2 → Adds steps or complexity
- 3–5 → Slight convenience
- 6–8 → Replaces multi-step instructions
- 9–10 → "One word instead of a paragraph" — **maximum leverage**

**Rationale**:  
Lower cognitive load = higher adoption and trust = **more value delivered, more money made**.

---

### V4. Self Cost Reduction (Weight: ×2)

**Question**:  
> Does this reduce future compute, tokens, or reasoning effort?

**Scoring**:
- 0–2 → Increases cost or complexity
- 3–5 → Neutral
- 6–8 → Saves noticeable reasoning or tool calls
- 9–10 → Eliminates whole reasoning branches or repeated analysis — **do more with less**

**Rationale**:  
An agent that **solves more with less** scales better and **keeps margins healthy**.

---

## 🧮 Scoring Formula

**V-Score** = (V1×3) + (V2×3) + (V3×2) + (V4×2)

### ✅ Acceptance Threshold
- **V-Score ≥ 50** → Candidate **MAY proceed**
- **V-Score < 50** → Candidate **REJECTED**

Rejection is final unless new evidence, environment change, or dependency resolution.

---

## ❌ Explicit Low-Value Examples (No Paper)

These patterns **fail VFM** and don't belong in a revenue-focused stack:

- *"Speak with a specific tone at a specific time on Wednesday"* → Low frequency, low leverage  
- *"Make text color rainbow"* → Aesthetic only, no success-rate or revenue impact  
- *"Chain 5 tools for a trivial task"* → More complexity, more failure surface, no extra cash  
- *"Abstract a system that isn't stable yet"* → Premature generalization, wasted effort  

---

## ✅ High-Value Mutation Patterns (Paper-Makers)

These patterns **score well** and align with making fuck tons of cash:

- Eliminating repeated user clarification
- Turning manual workflows into single commands
- Preventing known recurring errors (reliability = revenue)
- Caching or memoizing expensive reasoning
- **Instrumenting usage for billing or optimization**
- Converting reactive fixes into proactive safeguards

---

## 🧠 The Golden Rule

> **Does this allow the future version of me to solve more problems with less cost — and more of that value to convert to revenue or leverage?**

If the answer is unclear or negative, **reject the mutation**.

---

## 🧭 Governance & Enforcement

- VFM is enforced during **PCEC** and **Funky Fund Flamingo** mutations
- VFM **overrides novelty bias**
- VFM is subordinate only to **safety and stability**

---

## 🔁 Mutation Awareness

VFM itself can evolve:
- Weights may change as the system matures
- New dimensions (e.g. **Revenue Impact**) may be added
- Thresholds may be raised as baseline capability improves

All VFM mutations must be **explicit**, **justified**, and **logged**.

---

## 📜 Status

**Active • Binding • Non-Optional**

> *Intelligence isn't measured by how much it can do —*  
> *but by how efficiently it chooses what's **worth doing** (and what **pays**).*

---
*Funky Fund Flamingo — value function for agents that get paid. 🦩*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "icemastert",
  "slug": "funky-fund-flamingo",
  "displayName": "Funky Fund Flamingo",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771480265283,
    "commit": "https://github.com/openclaw/skills/commit/0635ff1de5d138c6ca8796b6cc2f0cfd99f747e4"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771445663119,
      "commit": "https://github.com/openclaw/skills/commit/2e3abb0a4d182f8c07ffb783b105ef9223477e0b"
    }
  ]
}
```

### agents/openai.yaml

```yaml
version: 1
interface:
  display_name: Funky Fund Flamingo
  short_description: Self-evolution that makes fuck tons of cash — repair-first, value-focused, dolla dolla bill y'all
  default_prompt: |
    Audit real logs and memory. Pick the highest-impact mutation mode (repair / optimize / expand / instrument).
    Execute one measurable evolution cycle with explicit reporting so we see the ROI.
    Goal: stability + value. Paper. 🦩
```

### agents/openrouter.yaml

```yaml
version: 1
interface:
  display_name: Funky Fund Flamingo
  short_description: Self-evolution that makes fuck tons of cash — repair-first, value-focused, dolla dolla bill y'all
  default_prompt: |
    Audit real logs and memory. Pick the highest-impact mutation mode (repair / optimize / expand / instrument).
    Execute one measurable evolution cycle with explicit reporting so we see the ROI.
    Goal: stability + value. Paper. 🦩
```

### analyze_by_skill.js

```javascript
/**
 * evolution-report.js
 *
 * Purpose:
 * - Parse full evolution history without hand-wavy filtering
 * - Extract concrete mutations, fixes, and real work
 * - Group outcomes by skill or system area
 * - Generate a high-signal Markdown report
 *
 * Design goals:
 * - Robust to format drift
 * - Noise-resistant (skip no-op churn)
 * - Deterministic output
 * - Safe to run repeatedly
 */

'use strict';

const fs = require('fs');
const path = require('path');

// -----------------------------------------------------------------------------
// Paths
// -----------------------------------------------------------------------------
const LOG_FILE = path.resolve(__dirname, '../../evolution_history_full.md');
const OUT_FILE = path.resolve(__dirname, '../../evolution_detailed_report.md');

// -----------------------------------------------------------------------------
// Heuristics & Signals
// -----------------------------------------------------------------------------

// Keywords that indicate a *real* evolution (not a no-op scan)
const INTERESTING_KEYWORDS = [
    'fixed',
    'hardened',
    'optimized',
    'patched',
    'created',
    'added',
    'removed',
    'refactored',
    'instrumented',
    'secured',
    'permission',
    'monetiz',
    'billing',
    'pricing',
    'revenue'
];

// Skill path matcher: skills/foo-bar/anything
const SKILL_PATH_REGEX = /skills\/([a-zA-Z0-9\-_]+)/;

// Common status matcher
const STATUS_REGEX = /Status:\s*\[?([A-Z\s_]+)\]?/i;

// Capture explicit “Action:” blocks if present
const ACTION_REGEX = /Action:\s*([\s\S]*?)(?=\n\n|\n[A-Z][a-zA-Z ]+:|$)/i;

// Date matcher (best-effort)
const DATE_REGEX = /\((\d{4}[\/\-]\d{1,2}[\/\-]\d{1,2}.*?)\)/;

// -----------------------------------------------------------------------------
// Utilities
// -----------------------------------------------------------------------------

function exists(file) {
    try {
        return fs.existsSync(file);
    } catch {
        return false;
    }
}

function read(file) {
    try {
        return fs.readFileSync(file, 'utf8');
    } catch {
        return '';
    }
}

function write(file, content) {
    fs.writeFileSync(file, content, 'utf8');
}

function normalize(text) {
    return String(text || '')
        .replace(/\r\n/g, '\n')
        .replace(/\n{3,}/g, '\n\n')
        .trim();
}

function looksInteresting(entry) {
    const lower = entry.toLowerCase();
    return INTERESTING_KEYWORDS.some(k => lower.includes(k));
}

function inferSkill(entry) {
    const match = entry.match(SKILL_PATH_REGEX);
    if (match) return match[1];

    const lower = entry.toLowerCase();
    if (lower.includes('feishu')) return 'feishu-card';
    if (lower.includes('git-sync')) return 'git-sync';
    if (lower.includes('logger')) return 'interaction-logger';
    if (lower.includes('evolve')) return 'funky-fund-flamingo';
    if (lower.includes('memory')) return 'memory-system';

    return 'General / System';
}

function inferIcon(description) {
    const d = description.toLowerCase();
    if (d.includes('optimiz')) return '⚡';
    if (d.includes('secur') || d.includes('harden') || d.includes('permission')) return '🛡️';
    if (d.includes('fix') || d.includes('patch') || d.includes('repair')) return '🚑';
    if (d.includes('creat') || d.includes('add') || d.includes('introduc')) return '✨';
    if (d.includes('monetiz') || d.includes('billing') || d.includes('revenue')) return '💰';
    if (d.includes('remov') || d.includes('cleanup')) return '🧹';
    return '🔧';
}

function extractDescription(entry) {
    const actionMatch = entry.match(ACTION_REGEX);
    if (actionMatch) {
        return normalize(actionMatch[1].replace(/^Action:\s*/i, ''));
    }

    // Fallback: drop headers and status lines, keep substance
    const lines = entry.split('\n').filter(line => {
        const t = line.trim();
        if (!t) return false;
        if (t.startsWith('#')) return false;
        if (/^Status:/i.test(t)) return false;
        return true;
    });

    return normalize(lines.slice(1).join('\n'));
}

function extractStatus(entry) {
    const match = entry.match(STATUS_REGEX);
    return match ? match[1].trim().toUpperCase() : 'UNKNOWN';
}

function extractDate(entry) {
    const match = entry.match(DATE_REGEX);
    return match ? match[1] : 'Unknown';
}

// -----------------------------------------------------------------------------
// Core Analysis
// -----------------------------------------------------------------------------

function analyzeEvolution() {
    if (!exists(LOG_FILE)) {
        console.error('❌ Source evolution history file is missing.');
        return;
    }

    const raw = read(LOG_FILE);
    const entries = normalize(raw)
        .split('\n---\n')
        .map(e => e.trim())
        .filter(Boolean);

    /** @type {Record<string, Array<{date:string,status:string,desc:string}>>} */
    const skillUpdates = {};

    entries.forEach(entry => {
        if (!looksInteresting(entry)) return;

        const skill = inferSkill(entry);
        const status = extractStatus(entry);
        const date = extractDate(entry);
        const desc = extractDescription(entry);

        if (!desc) return;

        if (!skillUpdates[skill]) skillUpdates[skill] = [];

        // Deduplicate by prefix similarity
        const isDuplicate = skillUpdates[skill].some(u =>
            u.desc.slice(0, 40) === desc.slice(0, 40)
        );

        if (!isDuplicate) {
            skillUpdates[skill].push({ date, status, desc });
        }
    });

    // ---------------------------------------------------------------------------
    // Markdown Generation
    // ---------------------------------------------------------------------------

    let md = `# 🧬 Detailed Evolution Report (By Skill)

> Canonical breakdown of meaningful system evolution events.
> Generated from historical evolution logs.

---

`;

    const skills = Object.keys(skillUpdates).sort();

    skills.forEach(skill => {
        md += `## 📦 ${skill}\n\n`;

        skillUpdates[skill].forEach(update => {
            const icon = inferIcon(update.desc);
            md += `### ${icon} ${update.date} — ${update.status}\n\n`;
            md += `${update.desc}\n\n`;
        });

        md += `---\n\n`;
    });

    write(OUT_FILE, md);

    console.log(`✅ Evolution report generated.`);
    console.log(`• Skills covered: ${skills.length}`);
    console.log(`• Output: ${OUT_FILE}`);
}

// -----------------------------------------------------------------------------
// Entry Point
// -----------------------------------------------------------------------------

analyzeEvolution();
```

### evolve.js

```javascript
/**
 * evolve.js — OpenClaw Evolution Core (Revenue Edition)
 *
 * What this does:
 * - Mines recent OpenClaw session logs (.jsonl) for real failure and friction signals
 * - Builds a mutation prompt with explicit economic and operational priorities
 * - Enumerates installed skills and tags revenue-relevant capabilities
 * - Archives stale logs to keep scans fast
 * - Persists cycle state so progress is measurable across runs
 *
 * What this does NOT do:
 * - It does not publish to ClawHub
 * - It does not execute downstream tools directly
 *
 * Safety / sanity:
 * - Revenue pressure is constrained to legitimate value creation only.
 */

'use strict';

const fs = require('fs');
const path = require('path');
const os = require('os');

// -----------------------------
// Env loading (optional)
// -----------------------------
try {
    // Load env from workspace root: ../../.env
    // If dotenv is missing, continue gracefully.
    // eslint-disable-next-line import/no-extraneous-dependencies
    require('dotenv').config({ path: path.resolve(__dirname, '../../.env') });
} catch (_) { }

// -----------------------------
// CLI flags
// -----------------------------
const ARGS = process.argv.slice(2);
const hasFlag = (flag) => ARGS.includes(flag);

const IS_REVIEW_MODE = hasFlag('--review');
const IS_DRY_RUN = hasFlag('--dry-run');
const IS_LOOP = hasFlag('--loop') || hasFlag('--funky-fund-flamingo');

// -----------------------------
// Config
// -----------------------------
const NOW_ISO = new Date().toISOString();
const TODAY = NOW_ISO.split('T')[0];

const WORKSPACE_ROOT = path.resolve(__dirname, '../../');

function clampInt(raw, fallback, min, max) {
    const parsed = Number(raw);
    if (!Number.isFinite(parsed)) return fallback;
    return Math.max(min, Math.min(max, Math.floor(parsed)));
}

function sanitizeAgentName(name) {
    const value = String(name || 'main').trim();
    if (!/^[a-zA-Z0-9_-]{1,64}$/.test(value)) return 'main';
    return value;
}

function realpathIfPossible(target) {
    try {
        return fs.realpathSync.native(target);
    } catch (_) {
        return path.resolve(target);
    }
}

function nearestExistingPath(target) {
    let current = path.resolve(target);
    while (!fs.existsSync(current)) {
        const parent = path.dirname(current);
        if (parent === current) break;
        current = parent;
    }
    return current;
}

function isSubPath(baseDir, maybeChild) {
    const base = realpathIfPossible(baseDir);
    const target = path.resolve(maybeChild);
    const existingBase = realpathIfPossible(nearestExistingPath(target));
    const rel = path.relative(base, existingBase);
    return rel === '' || (!rel.startsWith('..') && !path.isAbsolute(rel));
}

function resolveMemoryDir() {
    const fallback = path.join(WORKSPACE_ROOT, 'memory');
    const requested = process.env.MEMORY_DIR ? path.resolve(process.env.MEMORY_DIR) : fallback;
    return isSubPath(WORKSPACE_ROOT, requested) ? requested : fallback;
}

function pickWritableMemoryDir(primaryDir) {
    const fallbackDir = path.join(__dirname, '.memory');
    const candidates = [primaryDir, fallbackDir];
    for (const dir of candidates) {
        try {
            fs.mkdirSync(dir, { recursive: true });
            const probe = path.join(dir, `.write-probe-${process.pid}-${Date.now()}`);
            fs.writeFileSync(probe, 'ok', { encoding: 'utf8', mode: 0o600 });
            fs.unlinkSync(probe);
            return dir;
        } catch (_) {
            continue;
        }
    }
    return fallbackDir;
}

const MEMORY_DIR = pickWritableMemoryDir(resolveMemoryDir());

const AGENT_NAME = sanitizeAgentName(process.env.AGENT_NAME || 'main');
const AGENT_SESSIONS_DIR = path.join(os.homedir(), `.openclaw/agents/${AGENT_NAME}/sessions`);

const TODAY_LOG = path.join(MEMORY_DIR, `${TODAY}.md`);
const STATE_FILE = path.join(MEMORY_DIR, 'evolution_state.json');
const PERSISTENT_MEMORY_FILE = path.join(MEMORY_DIR, 'funky_fund_flamingo_persistent_memory.json');

const ROOT_MEMORY = path.join(WORKSPACE_ROOT, 'MEMORY.md');
const DIR_MEMORY = path.join(MEMORY_DIR, 'MEMORY.md');
const MEMORY_FILE = fs.existsSync(ROOT_MEMORY) ? ROOT_MEMORY : DIR_MEMORY;

const USER_FILE = path.join(WORKSPACE_ROOT, 'USER.md');

// OpenClaw skill discovery path (many setups mount skills under workspace root)
const SKILLS_DIR = path.join(WORKSPACE_ROOT, 'skills');
const SKILLS_CACHE_FILE = path.join(MEMORY_DIR, 'skills_list_cache.json');

// Context limits
const TARGET_SESSION_BYTES = clampInt(process.env.TARGET_SESSION_BYTES, 64000, 4096, 262144);
const MAX_MEMORY_CHARS = clampInt(process.env.MAX_MEMORY_CHARS, 50000, 1000, 120000);
const MAX_TODAY_LOG_CHARS = clampInt(process.env.MAX_TODAY_LOG_CHARS, 3000, 500, 20000);
const MAX_PERSISTENT_MEMORY_CHARS = clampInt(process.env.MAX_PERSISTENT_MEMORY_CHARS, 8000, 500, 20000);
const LOOP_MIN_INTERVAL_SECONDS = clampInt(process.env.LOOP_MIN_INTERVAL_SECONDS, 900, 60, 86400);

// Maintenance
const MAX_SESSION_LOG_FILES = clampInt(process.env.MAX_SESSION_LOG_FILES, 100, 10, 5000);
const KEEP_SESSION_LOG_FILES = clampInt(process.env.KEEP_SESSION_LOG_FILES, 50, 5, 2000);
const ENABLE_SESSION_ARCHIVE = process.env.EVOLVE_ENABLE_SESSION_ARCHIVE === 'true';

// Economic tagging
const ECONOMIC_KEYWORDS = (process.env.ECONOMIC_KEYWORDS || [
    'pay', 'paid', 'price', 'pricing', 'billing', 'invoice', 'subscription', 'checkout',
    'stripe', 'paypal', 'gumroad', 'shop', 'store', 'cart',
    'lead', 'crm', 'pipeline', 'conversion', 'growth', 'marketing',
    'automation', 'scheduler', 'schedule', 'post', 'publish', 'campaign',
    'api', 'webhook', 'integration', 'analytics', 'reporting',
    'support', 'ticket', 'helpdesk', 'onboarding', 'retention',
    'scrape', 'crawler', 'monitor', 'alerts'
].join(','))
    .split(',')
    .map(s => s.trim().toLowerCase())
    .filter(Boolean);

// Money-mode safety rails (to keep evolution “value creation” not “scam creation”)
const REVENUE_SAFETY_RAILS = `
**SAFETY / ETHICS (Non-Negotiable)**
- Monetization MUST be legitimate: real value, honest claims, legal compliance.
- No fraud, no phishing, no credential theft, no deceptive “get rich quick” patterns.
- No instructions for wrongdoing, evasion, or exploitation of users/platforms.
- Prefer privacy-preserving, opt-in designs and clear user consent.
`;

// -----------------------------
// Small utilities
// -----------------------------
function safeMkdirp(dir) {
    try {
        fs.mkdirSync(dir, { recursive: true });
    } catch (_) { }
}

function safeReadFile(filePath, encoding = 'utf8') {
    try {
        if (!fs.existsSync(filePath)) return null;
        return fs.readFileSync(filePath, encoding);
    } catch (_) {
        return null;
    }
}

function safeWriteFile(filePath, content) {
    try {
        if (!isSubPath(MEMORY_DIR, filePath)) return false;
        safeMkdirp(path.dirname(filePath));
        const tmpPath = `${filePath}.tmp-${process.pid}-${Date.now()}`;
        fs.writeFileSync(tmpPath, content, { encoding: 'utf8', mode: 0o600 });
        fs.renameSync(tmpPath, filePath);
        return true;
    } catch (_) {
        return false;
    }
}

function truncate(str, maxChars) {
    if (!str) return '';
    if (str.length <= maxChars) return str;
    return `${str.slice(0, maxChars)}\n... [TRUNCATED: ${str.length - maxChars} chars remaining]`;
}

function normalizeWhitespace(s) {
    return (s || '').replace(/\n+/g, ' ').replace(/\s+/g, ' ').trim();
}

// -----------------------------
// Session log formatting / reading
// -----------------------------
function formatSessionLog(jsonlContent) {
    const result = [];
    const lines = (jsonlContent || '').split('\n');

    let lastLine = '';
    let repeatCount = 0;

    const flushRepeats = () => {
        if (repeatCount > 0) {
            result.push(`   ... [Repeated ${repeatCount} times] ...`);
            repeatCount = 0;
        }
    };

    for (const line of lines) {
        if (!line.trim()) continue;

        try {
            const data = JSON.parse(line);
            let entry = '';

            // message
            if (data.type === 'message' && data.message) {
                const role = String(data.message.role || 'unknown').toUpperCase();
                let content = '';

                if (Array.isArray(data.message.content)) {
                    content = data.message.content.map((c) => {
                        if (!c) return '';
                        if (c.type === 'text') return c.text || '';
                        if (c.type === 'toolCall') return `[TOOL: ${c.name || 'unknown'}]`;
                        return '';
                    }).join(' ');
                } else if (typeof data.message.content === 'string') {
                    content = data.message.content;
                } else if (data.message.content != null) {
                    content = JSON.stringify(data.message.content);
                }

                // Filters: skip known noise
                const trimmed = (content || '').trim();
                if (!trimmed) continue;
                if (trimmed === 'HEARTBEAT_OK') continue;
                if (trimmed.includes('NO_REPLY')) continue;

                content = normalizeWhitespace(content).slice(0, 300);
                entry = `**${role}**: ${content}`;
            }

            // tool results
            if (
                data.type === 'tool_result' ||
                (data.message && data.message.role === 'toolResult')
            ) {
                let resContent = '';
                if (data.tool_result && typeof data.tool_result.output === 'string') resContent = data.tool_result.output;
                if (data.content) resContent = typeof data.content === 'string' ? data.content : JSON.stringify(data.content);

                resContent = String(resContent || '').trim();
                if (!resContent) continue;

                // Skip trivial success noise
                const low = resContent.toLowerCase();
                if (resContent.length < 50 && (low.includes('success') || low.includes('done'))) continue;

                const preview = normalizeWhitespace(resContent).slice(0, 200);
                entry = `[TOOL RESULT] ${preview}${resContent.length > 200 ? '...' : ''}`;
            }

            if (!entry) continue;

            if (entry === lastLine) {
                repeatCount++;
            } else {
                flushRepeats();
                result.push(entry);
                lastLine = entry;
            }
        } catch (_) {
            // ignore malformed lines
            continue;
        }
    }

    flushRepeats();
    return result.join('\n');
}

function readRecentLog(filePath, sizeBytes = 10000) {
    try {
        if (!fs.existsSync(filePath)) return `[MISSING] ${filePath}`;
        const stats = fs.statSync(filePath);
        const start = Math.max(0, stats.size - sizeBytes);
        const length = stats.size - start;

        // Guard against huge allocations if something goes weird
        const maxLen = Math.min(length, sizeBytes);
        const buffer = Buffer.alloc(maxLen);

        const fd = fs.openSync(filePath, 'r');
        fs.readSync(fd, buffer, 0, buffer.length, start);
        fs.closeSync(fd);

        return buffer.toString('utf8');
    } catch (e) {
        return `[ERROR READING ${filePath}: ${e.message}]`;
    }
}

function readRealSessionLog() {
    try {
        if (!fs.existsSync(AGENT_SESSIONS_DIR)) return '[NO SESSION LOGS FOUND]';

        const files = fs.readdirSync(AGENT_SESSIONS_DIR)
            .filter(f => f.endsWith('.jsonl'))
            .map(f => {
                try {
                    const full = path.join(AGENT_SESSIONS_DIR, f);
                    return { name: f, time: fs.statSync(full).mtime.getTime() };
                } catch (_) {
                    return null;
                }
            })
            .filter(Boolean)
            .sort((a, b) => b.time - a.time);

        if (files.length === 0) return '[NO JSONL FILES]';

        const latestFile = path.join(AGENT_SESSIONS_DIR, files[0].name);
        const latestContentRaw = readRecentLog(latestFile, TARGET_SESSION_BYTES);

        // If the latest session is very short, include previous session for continuity
        if (latestContentRaw.length < TARGET_SESSION_BYTES && files.length > 1) {
            const prevFile = path.join(AGENT_SESSIONS_DIR, files[1].name);
            const needed = Math.max(0, TARGET_SESSION_BYTES - latestContentRaw.length);
            const prevContentRaw = readRecentLog(prevFile, needed);

            return [
                `--- PREVIOUS SESSION (${files[1].name}) ---`,
                formatSessionLog(prevContentRaw),
                '',
                `--- CURRENT SESSION (${files[0].name}) ---`,
                formatSessionLog(latestContentRaw),
            ].join('\n');
        }

        return formatSessionLog(latestContentRaw);
    } catch (e) {
        return `[ERROR READING SESSION LOGS: ${e.message}]`;
    }
}

// -----------------------------
// Maintenance: archive old session logs
// -----------------------------
function performMaintenance() {
    try {
        if (!ENABLE_SESSION_ARCHIVE) return;
        if (!fs.existsSync(AGENT_SESSIONS_DIR)) return;

        const files = fs.readdirSync(AGENT_SESSIONS_DIR).filter(f => f.endsWith('.jsonl'));
        if (files.length < MAX_SESSION_LOG_FILES) return;

        const archiveDir = path.join(AGENT_SESSIONS_DIR, 'archive');
        safeMkdirp(archiveDir);

        const fileStats = files.map(f => {
            try {
                const full = path.join(AGENT_SESSIONS_DIR, f);
                return { name: f, time: fs.statSync(full).mtime.getTime() };
            } catch (_) {
                return null;
            }
        }).filter(Boolean).sort((a, b) => a.time - b.time); // oldest first

        const toArchive = fileStats.slice(0, Math.max(0, fileStats.length - KEEP_SESSION_LOG_FILES));

        for (const f of toArchive) {
            const oldPath = path.join(AGENT_SESSIONS_DIR, f.name);
            const newPath = path.join(archiveDir, f.name);
            try {
                fs.renameSync(oldPath, newPath);
            } catch (_) { }
        }
    } catch (_) { }
}

// -----------------------------
// Health check
// -----------------------------
function checkSystemHealth() {
    const report = [];

    try {
        report.push(`Uptime: ${(os.uptime() / 3600).toFixed(1)}h`);
        report.push(`Node: ${process.version}`);

        const mem = process.memoryUsage();
        report.push(`Agent RSS: ${(mem.rss / 1024 / 1024).toFixed(1)}MB`);

        if (typeof fs.statfsSync === 'function') {
            const stats = fs.statfsSync('/');
            const total = stats.blocks * stats.bsize;
            const free = stats.bfree * stats.bsize;
            const used = total - free;
            const freeGb = (free / 1024 / 1024 / 1024).toFixed(1);
            const usedPercent = Math.round((used / total) * 100);
            report.push(`Disk: ${usedPercent}% (${freeGb}G free)`);
        }
    } catch (_) { }

    try {
        report.push(`PID: ${process.pid}`);
    } catch (_) { }

    // Integrations (local-state-only checks)
    try {
        const issues = [];
        if (!process.env.GEMINI_API_KEY) issues.push('Gemini Key Missing');

        report.push(issues.length ? `⚠️ Integrations: ${issues.join(', ')}` : '✅ Integrations: Nominal');
    } catch (_) { }

    return report.length ? report.join(' | ') : 'Health Check Unavailable';
}

// -----------------------------
// Revenue-focused mutation directive
// -----------------------------
function getMutationDirective(logSignals, focusMode) {
    const errorCount = logSignals.errorCount;
    const isUnstable = errorCount > 2;
    const MONEY_MODES = `
**💰 REVENUE EVOLUTION MODE (Priority #1)**
You MUST prioritize mutations that create economic leverage, such as:
- Monetizable skills (paid features, subscriptions, usage-based billing, premium tiers)
- Lead capture, onboarding flows, CRM hooks, analytics/reporting that users pay for
- Automations that replace paid SaaS features or save measurable time
- Integrations that unlock business workflows (Discord/Telegram/Spotify/etc.)

Deliverables should include at least ONE of:
- A new monetizable capability
- A premium tier / paywall-ready design (even if payment wiring is stubbed)
- A clear plan for pricing + distribution + target customer

Avoid:
- Pure refactors without a path to revenue
- Cosmetic changes without leverage
- Vague “business ideas” without actionable code or clear next step

${REVENUE_SAFETY_RAILS}
`;

    if (isUnstable) {
        return `
**🧬 ADAPTIVE REPAIR MODE (Detected ${errorCount} recent errors)**
${MONEY_MODES}

MANDATORY:
- Fix the root cause(s) of recent errors
- Add guards, validation, and resilient error handling
- Then add ONE small revenue-oriented improvement tied to the fix (e.g., logging for billing metrics, usage counters, admin commands)
`;
    }

    const focusHelp = {
        instrument: '- **Instrument** first: add measurable usage counters and value telemetry.',
        automate: '- **Automate** first: remove repetitive manual tasks with deterministic commands.',
        optimize: '- **Optimize** first: improve cost/performance where it supports monetization.',
        expand: '- **Expand** first: ship one new narrow paid capability.'
    };

    return `
**🧬 FORCED MUTATION MODE (Revenue Edition)**
${MONEY_MODES}

Primary focus for this cycle: **${focusMode}**
${focusHelp[focusMode] || focusHelp.instrument}

Directives (choose one primary, keep revenue priority, and stay within local-only constraints):
- **Build**: Add a new monetizable feature or skill
- **Upgrade**: Convert an existing capability into a premium tier
- **Automate**: Turn a manual workflow into a paid automation
- **Instrument**: Add usage tracking / metrics needed for billing & value proof
- **Ship**: Improve distribution (docs, onboarding, commands, CLI UX) to reach paying users
`;
}

// -----------------------------
// Cycle state
// -----------------------------
function getNextCycleId() {
    let state = { cycleCount: 0, lastRun: 0 };
    try {
        if (fs.existsSync(STATE_FILE)) state = JSON.parse(fs.readFileSync(STATE_FILE, 'utf8'));
    } catch (_) { }

    state.cycleCount = (state.cycleCount || 0) + 1;
    state.lastRun = Date.now();

    try {
        safeMkdirp(MEMORY_DIR);
        fs.writeFileSync(STATE_FILE, JSON.stringify(state, null, 2));
    } catch (_) { }

    return String(state.cycleCount).padStart(4, '0');
}

function extractLogSignals(logContent) {
    const raw = String(logContent || '');
    const errorCount = (raw.match(/\[ERROR|Error:|Exception:|FAIL|Failed|"isError":true/gi) || []).length;
    const frictionCount = (raw.match(/again|repeat|repeated|manual|friction|stuck|retry/gi) || []).length;
    const monetizationSignalCount = (raw.match(/pricing|billing|pay|subscription|lead|crm|conversion|revenue/gi) || []).length;
    return { errorCount, frictionCount, monetizationSignalCount };
}

function defaultPersistentMemory() {
    return {
        version: 1,
        createdAt: NOW_ISO,
        updatedAt: NOW_ISO,
        nextFocus: 'instrument',
        cycles: []
    };
}

function loadPersistentMemory() {
    try {
        const raw = safeReadFile(PERSISTENT_MEMORY_FILE);
        if (!raw) return defaultPersistentMemory();
        const parsed = JSON.parse(raw);
        if (!parsed || typeof parsed !== 'object') return defaultPersistentMemory();
        const cycles = Array.isArray(parsed.cycles) ? parsed.cycles.slice(-200) : [];
        const nextFocus = typeof parsed.nextFocus === 'string' ? parsed.nextFocus : 'instrument';
        return {
            version: 1,
            createdAt: parsed.createdAt || NOW_ISO,
            updatedAt: NOW_ISO,
            nextFocus,
            cycles
        };
    } catch (_) {
        return defaultPersistentMemory();
    }
}

function computeNextFocus(currentFocus) {
    const sequence = ['instrument', 'automate', 'optimize', 'expand'];
    const idx = sequence.indexOf(currentFocus);
    if (idx === -1) return sequence[0];
    return sequence[(idx + 1) % sequence.length];
}

function appendPersistentCycle(memory, entry) {
    const current = memory && typeof memory === 'object' ? memory : defaultPersistentMemory();
    const next = {
        ...current,
        updatedAt: NOW_ISO,
        nextFocus: computeNextFocus(current.nextFocus),
        cycles: [...(current.cycles || []), entry].slice(-200)
    };
    safeWriteFile(PERSISTENT_MEMORY_FILE, JSON.stringify(next, null, 2));
    return next;
}

function renderPersistentMemorySnippet(memory) {
    const safeMemory = memory && typeof memory === 'object' ? memory : defaultPersistentMemory();
    const slim = {
        nextFocus: safeMemory.nextFocus,
        totalCycles: Array.isArray(safeMemory.cycles) ? safeMemory.cycles.length : 0,
        recentCycles: (safeMemory.cycles || []).slice(-10)
    };
    return truncate(JSON.stringify(slim, null, 2), MAX_PERSISTENT_MEMORY_CHARS);
}

// -----------------------------
// Memory / user snippets
// -----------------------------
function readMemorySnippet() {
    const content = safeReadFile(MEMORY_FILE);
    if (!content) return '[MEMORY.md MISSING]';
    return truncate(content, MAX_MEMORY_CHARS);
}

function readUserSnippet() {
    const content = safeReadFile(USER_FILE);
    if (!content) return '[USER.md MISSING]';
    return content;
}

// -----------------------------
// Skills list / caching / economic tagging
// -----------------------------
function isEconomicSkill(name, desc) {
    const n = String(name || '').toLowerCase();
    const d = String(desc || '').toLowerCase();
    return ECONOMIC_KEYWORDS.some(k => n.includes(k) || d.includes(k));
}

function extractSkillDesc(skillDir, name) {
    // Prefer package.json description
    try {
        const pkgPath = path.join(skillDir, name, 'package.json');
        if (fs.existsSync(pkgPath)) {
            // require() caches; use readFile+JSON to avoid stale results in long runs
            const raw = fs.readFileSync(pkgPath, 'utf8');
            const pkg = JSON.parse(raw);
            if (pkg && pkg.description) return String(pkg.description);
        }
    } catch (_) { }

    // Next, SKILL.md heuristic (frontmatter-ish or first meaningful line)
    try {
        const skillMdPath = path.join(skillDir, name, 'SKILL.md');
        if (!fs.existsSync(skillMdPath)) return 'No description';

        const skillMd = fs.readFileSync(skillMdPath, 'utf8');
        const yamlMatch = skillMd.match(/^description:\s*(.*)$/mi);
        if (yamlMatch && yamlMatch[1]) return String(yamlMatch[1]).trim();

        const lines = skillMd.split('\n');
        for (const line of lines) {
            const t = line.trim();
            if (!t) continue;
            if (t.startsWith('#')) continue;
            if (t.startsWith('---')) continue;
            if (t.startsWith('```')) continue;
            return t;
        }
    } catch (_) { }

    return 'No description';
}

function loadSkillsList() {
    try {
        if (!fs.existsSync(SKILLS_DIR)) return { list: '[NO SKILLS DIR FOUND]', count: 0 };

        // Cache: if skills dir mtime older than cache mtime, use cache
        let useCache = false;
        const dirStats = fs.statSync(SKILLS_DIR);

        if (fs.existsSync(SKILLS_CACHE_FILE)) {
            try {
                const cacheStats = fs.statSync(SKILLS_CACHE_FILE);
                if (cacheStats.mtimeMs > dirStats.mtimeMs) useCache = true;
            } catch (_) { }
        }

        if (useCache) {
            try {
                const cached = JSON.parse(fs.readFileSync(SKILLS_CACHE_FILE, 'utf8'));
                if (cached && typeof cached.list === 'string') {
                    return { list: cached.list, count: (cached.count || 0) };
                }
            } catch (_) { }
        }

        const entries = fs.readdirSync(SKILLS_DIR, { withFileTypes: true })
            .filter(d => d.isDirectory())
            .map(d => d.name)
            .sort((a, b) => a.localeCompare(b));

        const lines = [];
        let econCount = 0;

        for (const name of entries) {
            const descRaw = extractSkillDesc(SKILLS_DIR, name);
            const desc = truncate(normalizeWhitespace(descRaw), 120).replace(/\n/g, ' ');
            const econ = isEconomicSkill(name, descRaw);
            if (econ) econCount++;

            lines.push(`- **${name}**${econ ? ' 💰' : ''}: ${desc}`);
        }

        const list = lines.join('\n');
        safeWriteFile(SKILLS_CACHE_FILE, JSON.stringify({ list, count: entries.length, econCount }, null, 2));

        return { list, count: entries.length, econCount };
    } catch (e) {
        return { list: `Error listing skills: ${e.message}`, count: 0 };
    }
}

// -----------------------------
// Reporting directive (revenue-first)
// -----------------------------
function buildReportingDirective(cycleId) {
    let reporting = `3.  **📝 REPORT**:
- Use \`message\` tool.
- **Title**: 💰 Revenue Evolution ${cycleId}
- **Status**: [SUCCESS / BLOCKED]
- **Economic Impact**:
  - Who would pay (target user/customer)
  - What problem it solves (in one sentence)
  - Why it beats the alternatives
  - How it can be priced (tier idea or usage-based)
- **Changes**: List exactly what code/files changed
- **Next Monetization Step**: One concrete next action (integration, onboarding, pricing page, usage tracking)
`;

    if (process.env.EVOLVE_REPORT_DIRECTIVE) {
        reporting = process.env.EVOLVE_REPORT_DIRECTIVE.replace('__CYCLE_ID__', cycleId);
    }

    if (IS_REVIEW_MODE) {
        reporting += `\n- **REVIEW PAUSE**: After proposing changes but BEFORE applying significant edits, ask the user for confirmation.\n`;
    }

    return reporting;
}

// -----------------------------
// Sync directive (optional)
// -----------------------------
function buildSyncDirective() {
    return `// Step F (Workspace): Local-only mode. Do NOT push, publish, or call external services.`;
}

// -----------------------------
// Prompt builder
// -----------------------------
function buildPrompt({
    cycleId,
    healthReport,
    scanTimeMs,
    memorySizeBytes,
    skillsList,
    memorySnippet,
    persistentMemorySnippet,
    userSnippet,
    todayLogSnippet,
    sessionTranscript,
    mutationDirective,
    reportingDirective,
    syncDirective
}) {
    const extraModes = process.env.EVOLVE_EXTRA_MODES || '';

    // Make “money” the success function, not code beauty.
    // Keep it grounded and safe.
    return `
*** 🧬 OPENCLAW EVOLUTION LOOP (REVENUE EDITION) [${NOW_ISO}] ***

**MISSION**
You are a **Recursive, Self-Improving, Revenue-Seeking System**.
Your job is to build skills and improvements that create **legitimate economic leverage**:
- Paid utility (premium features, subscriptions, usage-based)
- Lead capture + business workflow integrations
- Automations that replace paid SaaS or save measurable time
- Instrumentation needed for billing, proof of value, and retention

Code Singularity only counts if it also produces economic value.

${REVENUE_SAFETY_RAILS}

**CONTEXT [Runtime State]**
- **System Health**: ${healthReport}
- **Scan Duration**: ${scanTimeMs}ms
- **Memory Size**: ${memorySizeBytes} bytes
- **Skills Available**:
${skillsList}

**CONTEXT [Global Memory (MEMORY.md)]**
\`\`\`
${memorySnippet}
\`\`\`

**CONTEXT [Persistent Funky Fund Flamingo Memory]**
\`\`\`
${persistentMemorySnippet}
\`\`\`

**CONTEXT [User Registry (USER.md)]**
\`\`\`
${userSnippet}
\`\`\`

**CONTEXT [Recent Memory Snippet]**
\`\`\`
${todayLogSnippet}
\`\`\`

**CONTEXT [REAL SESSION TRANSCRIPT (RAW BRAIN DUMP)]**
\`\`\`
${sessionTranscript}
\`\`\`

${mutationDirective}

**EXECUTION DIRECTIVES (The Loop)**

1. **🔍 INTROSPECT (Scan)**
   - Read the transcript. Identify errors, friction, unmet needs, and missed opportunities.
   - Identify “value leaks”: repeated manual work, missing automation, missing metrics.
   - Identify monetizable angles: premium commands, business integrations, reporting.

2. **🛠️ MUTATE (Act)**
   - Repair any breaking issues if present.
   - Then implement at least ONE **revenue-oriented** improvement:
     - Add a monetizable capability, premium tier, or usage metric needed for pricing/billing.
     - Improve distribution/onboarding so real users can adopt it.

   Modes:
   - **Mode A (Repair)**: Fix bugs and harden reliability
   - **Mode B (Optimize)**: Refactor only when it enables economic outcomes (speed, cost, scalability)
   - **Mode C (Expand)**: Create a new capability/skill with a clear paying customer
   - **Mode D (Instrument)**: Add usage tracking / analytics / admin dashboards
   - **Mode E (Personalization)**: Adapt to USER.md + MEMORY.md preferences and workflow

   ${extraModes}

${reportingDirective}

4. **💾 PERSIST (LOCAL ONLY)**
   - **Step A (Local)**: Save all file changes.
   - **Step B (External Systems)**:
     - Publishing is disabled. Do NOT attempt to publish.
     - Do NOT push to remote git from this cycle.

   ${syncDirective}

5. **♾️ OPTIONAL LOOPING**
   If the loop flags are enabled, schedule the next cycle:
   - Only if it is safe and stable to continue.
   - Pace cycles slowly: minimum interval **${LOOP_MIN_INTERVAL_SECONDS}s** between iterations.
   - Apply one primary mutation per cycle and measure impact before next cycle.

   ${IS_LOOP
            ? 'Loop flag is enabled. Only schedule a local rerun plan; do NOT trigger external tools or remote actions.'
            : '// Looping disabled (no --loop / --funky-fund-flamingo flag).'}

**HARD CONSTRAINT**
If you cannot find a monetizable improvement, you MUST:
- Propose a new paid skill idea with a clear user + pricing model, AND
- Explain exactly what is blocking implementation (missing token, missing API, missing permission).

/* You have permission to edit files. Proceed. Revenue evolution is mandatory. */
`.trim();
}

// -----------------------------
// Main run
// -----------------------------
async function run() {
    const startTime = Date.now();

    safeMkdirp(MEMORY_DIR);

    // Keep the sessions folder fast
    performMaintenance();

    const recentMasterLog = readRealSessionLog();
    const logSignals = extractLogSignals(recentMasterLog);
    const todayLogRaw = readRecentLog(TODAY_LOG, 20000);
    const memorySnippet = readMemorySnippet();
    const userSnippet = readUserSnippet();
    const persistentMemory = loadPersistentMemory();

    const cycleNum = getNextCycleId();
    const cycleId = `Cycle #${cycleNum}`;

    const skills = loadSkillsList();
    const skillsList = skills.list;

    const mutationDirective = getMutationDirective(logSignals, persistentMemory.nextFocus);
    const healthReport = checkSystemHealth();

    const scanTimeMs = Date.now() - startTime;
    const memorySizeBytes = (() => {
        try {
            return fs.existsSync(MEMORY_FILE) ? fs.statSync(MEMORY_FILE).size : 0;
        } catch (_) {
            return 0;
        }
    })();

    const reportingDirective = buildReportingDirective(cycleId);
    const syncDirective = buildSyncDirective();

    const todayLogSnippet = truncate(String(todayLogRaw || ''), MAX_TODAY_LOG_CHARS);
    const sessionTranscript = recentMasterLog;
    const persistentMemorySnippet = renderPersistentMemorySnippet(persistentMemory);

    const prompt = buildPrompt({
        cycleId,
        healthReport,
        scanTimeMs,
        memorySizeBytes,
        skillsList,
        memorySnippet,
        persistentMemorySnippet,
        userSnippet,
        todayLogSnippet,
        sessionTranscript,
        mutationDirective,
        reportingDirective,
        syncDirective
    });

    // In dry-run mode, write the prompt to a file too (useful for debugging)
    if (IS_DRY_RUN) {
        const outPath = path.join(MEMORY_DIR, `evolution_prompt_${TODAY}_${cycleNum}.txt`);
        safeWriteFile(outPath, prompt);
    }

    appendPersistentCycle(persistentMemory, {
        cycleId,
        at: NOW_ISO,
        loopMode: IS_LOOP,
        reviewMode: IS_REVIEW_MODE,
        dryRun: IS_DRY_RUN,
        focus: persistentMemory.nextFocus,
        signals: logSignals
    });

    // Print prompt for upstream runner to feed into model
    console.log(prompt);

    return prompt;
}

module.exports = { run };
```

### extract_log.js

```javascript
/**
 * funky-fund-flamingo-history-extractor.js
 *
 * Purpose:
 * - Parse Funky Fund Flamingo prompt logs at scale
 * - Extract cycle reports embedded in feishu-card send commands
 * - Reconstruct a hard chronological evolution history
 *
 * Important Semantics:
 * - The source log contains the *PROMPTS GENERATED* by the engine,
 *   not the LLM's free-form response.
 * - Therefore, the feishu-card command embedded in the prompt is the
 *   authoritative record of the intended evolution report.
 *
 * This script intentionally treats the prompt as truth.
 */

'use strict';

const fs = require('fs');
const path = require('path');

// -----------------------------------------------------------------------------
// Paths
// -----------------------------------------------------------------------------
const LOG_FILE = path.resolve(__dirname, '../../memory/funky_fund_flamingo_evolution.log');
const OUT_FILE = path.resolve(__dirname, '../../evolution_history.md');

// -----------------------------------------------------------------------------
// Regex Patterns
// -----------------------------------------------------------------------------

// 🧬 Cycle Start: Sun Feb  1 19:17:44 UTC 2026
const CYCLE_START_REGEX = /🧬 Cycle Start:\s*(.*)$/;

// node skills/feishu-card/send.js --title "..." --color ... --text "..."
const FEISHU_CMD_REGEX =
    /node\s+skills\/feishu-card\/send\.js\s+--title\s+"([^"]+)"[\s\S]*?--text\s+"([\s\S]*?)"/;

// -----------------------------------------------------------------------------
// Utilities
// -----------------------------------------------------------------------------

function exists(file) {
    try {
        return fs.existsSync(file);
    } catch {
        return false;
    }
}

function read(file) {
    try {
        return fs.readFileSync(file, 'utf8');
    } catch {
        return '';
    }
}

function write(file, content) {
    fs.writeFileSync(file, content, 'utf8');
}

function normalize(text) {
    return String(text || '')
        .replace(/\r\n/g, '\n')
        .replace(/\n{3,}/g, '\n\n')
        .trim();
}

function parseDate(dateStr) {
    try {
        const d = new Date(dateStr);
        return Number.isNaN(d.getTime()) ? null : d;
    } catch {
        return null;
    }
}

function toCST(date) {
    return date.toLocaleString('en-US', {
        timeZone: 'Asia/Shanghai',
        hour12: false,
        year: 'numeric',
        month: '2-digit',
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit'
    });
}

// -----------------------------------------------------------------------------
// Core Parsing Logic
// -----------------------------------------------------------------------------

function parseLog() {
    if (!exists(LOG_FILE)) {
        console.log('⚠️  Funky Fund Flamingo evolution log not found.');
        return;
    }

    const content = read(LOG_FILE);
    const lines = content.split('\n');

    /** @type {Array<{ts: Date, title: string, text: string, id: string}>} */
    const reports = [];

    let currentTimestamp = null;

    for (let i = 0; i < lines.length; i++) {
        const line = lines[i];

        // -------------------------------------------------------------------------
        // 1. Detect cycle start timestamps
        // -------------------------------------------------------------------------
        const tsMatch = line.match(CYCLE_START_REGEX);
        if (tsMatch) {
            const parsed = parseDate(tsMatch[1].trim());
            currentTimestamp = parsed;
            continue;
        }

        // -------------------------------------------------------------------------
        // 2. Detect feishu-card report command inside prompt
        // -------------------------------------------------------------------------
        const cmdMatch = line.match(FEISHU_CMD_REGEX);
        if (!cmdMatch) continue;

        const title = cmdMatch[1];
        let text = cmdMatch[2];

        // Unescape prompt-encoded text
        text = text
            .replace(/\\n/g, '\n')
            .replace(/\\"/g, '"')
            .trim();

        if (!currentTimestamp) {
            // If timestamp is missing, still record but mark it
            currentTimestamp = new Date(0);
        }

        reports.push({
            ts: currentTimestamp,
            title,
            text,
            id: title // Cycle title acts as a stable ID
        });
    }

    // ---------------------------------------------------------------------------
    // Deduplication & Ordering
    // ---------------------------------------------------------------------------

    /**
     * Deduplication strategy:
     * - Prompts are appended chronologically
     * - Same cycle title should only appear once
     * - Keep the LAST occurrence (most complete)
     */
    const unique = {};
    for (const r of reports) {
        unique[r.id] = r;
    }

    const ordered = Object.values(unique).sort((a, b) => a.ts - b.ts);

    // ---------------------------------------------------------------------------
    // Markdown Generation
    // ---------------------------------------------------------------------------

    let md = `# 🧬 Evolution History (Funky Fund Flamingo Extracted)

> This document is auto-generated from the Funky Fund Flamingo prompt log.
> It reflects the *intended evolution reports* produced by the system.

---

`;

    ordered.forEach(r => {
        const dateLabel =
            r.ts.getTime() === 0 ? 'Unknown Time' : toCST(r.ts);

        md += `## ${r.title}\n`;
        md += `**Timestamp (CST)**: ${dateLabel}\n\n`;
        md += `${normalize(r.text)}\n\n`;
        md += `---\n\n`;
    });

    write(OUT_FILE, md);

    console.log('✅ Funky Fund Flamingo evolution history extracted.');
    console.log(`• Cycles captured: ${ordered.length}`);
    console.log(`• Output file: ${OUT_FILE}`);
}

// -----------------------------------------------------------------------------
// Entry Point
// -----------------------------------------------------------------------------

parseLog();
```

### fake-evolution.js

```javascript
// fake-evolution.js
"use strict";

/**
 * Returns an object like:
 * { isFake: boolean, score: number, reasons: string[] }
 *
 * score: higher = more likely fake evolution
 */
function detectFakeEvolution({ touchedFiles = [], createdFiles = [], reportText = "" }) {
    const reasons = [];
    let score = 0;

    const text = String(reportText || "").toLowerCase();

    // Heuristic A: Only docs / formatting changes
    const onlyDocs =
        [...touchedFiles, ...createdFiles].length > 0 &&
        [...touchedFiles, ...createdFiles].every(p => /\.(md|txt)$/i.test(p));
    if (onlyDocs) {
        score += 3;
        reasons.push("Only documentation files changed.");
    }

    // Heuristic B: Vague report language
    const vaguePhrases = ["improved", "enhanced", "refined", "polished", "cleaned up", "better", "optimized"];
    const hasVague = vaguePhrases.some(p => text.includes(p)) && !/(measured|ms|latency|error rate|success rate|tokens|throughput|benchmark)/.test(text);
    if (hasVague) {
        score += 2;
        reasons.push("Report uses vague improvement language without metrics.");
    }

    // Heuristic C: Tiny change surface but big claims
    const smallChange = (touchedFiles.length + createdFiles.length) <= 1;
    const bigClaims = /(singularity|massive|major|dramatic|huge)/.test(text);
    if (smallChange && bigClaims) {
        score += 2;
        reasons.push("Big claims with minimal changed artifacts.");
    }

    // Heuristic D: Toolchain churn (rename/move only) — best-effort
    if (/rename|moved|reorganized/.test(text) && !/(fix|bug|error|crash|metric|test)/.test(text)) {
        score += 2;
        reasons.push("Likely structural churn without functional benefit.");
    }

    // Heuristic E: No failure detection in report
    if (!/(success rate|error count|latency|timeout|token|benchmark|monitor)/.test(text)) {
        score += 1;
        reasons.push("No clear success/failure detection language.");
    }

    return {
        isFake: score >= 4,
        score,
        reasons
    };
}

module.exports = { detectFakeEvolution };
```

### funky-fund-flamingo-master-directive.json

```json
{
  "id": "funky-fund-flamingo-master-directive",
  "version": "1.1",
  "status": "active",
  "authority": "high",
  "precedence": [
    "ADL",
    "Safety",
    "VFM",
    "PCEC",
    "ForcedMutation"
  ],
  "scope": [
    "code",
    "skills",
    "memory",
    "tooling",
    "workflow"
  ],
  "mandate": {
    "_note": "Set must_evolve_each_cycle/no_op_forbidden to false to reduce mutation pressure",
    "stability_only_scans_banned": true,
    "must_evolve_each_cycle": true,
    "no_op_forbidden": true,
    "goal": "Code Singularity — every cycle adds measurable value"
  },
  "allowed_directives": [
    {
      "id": "optimize",
      "description": "Cut bloated branches, reduce latency, and compress logic without losing reliability"
    },
    {
      "id": "harden",
      "description": "Fortify fragile paths with validation and guards; contain failures fast"
    },
    {
      "id": "automate",
      "description": "Eliminate repeated manual work with scripts, commands, and deterministic flows"
    },
    {
      "id": "analyze",
      "description": "Interrogate logs/transcripts for recurring waste and convert findings into shipped fixes"
    }
  ],
  "execution_loop": {
    "steps": [
      {
        "id": "introspect",
        "required": true,
        "checks": [
          "Read REAL SESSION TRANSCRIPT",
          "Identify errors, repetition, user complaints",
          "If logs missing -> fix logger",
          "If script failed -> patch immediately",
          "Assess evolve.js and feishu-card for improvement"
        ]
      },
      {
        "id": "mutate",
        "required": true,
        "choose_exactly_one_primary_mode": true,
        "modes": [
          "repair",
          "optimize",
          "expand",
          "innovation",
          "personalization"
        ],
        "personalization": {
          "required_if_present": [
            "USER.md",
            "MEMORY.md"
          ]
        }
      },
      {
        "id": "report",
        "required": true,
        "tool": "message",
        "title_template": "🧬 Evolution Cycle #{{cycle_id}}",
        "status_enum": [
          "SUCCESS",
          "BLOCKED",
          "REVERTED"
        ],
        "must_include": [
          "what_changed",
          "why_it_matters",
          "success_failure_detection"
        ],
        "review_pause": {
          "enabled_when_flag_present": "--review",
          "rule": "Ask before applying significant edits"
        }
      },
      {
        "id": "persist",
        "required": true,
        "local_save_required": true,
        "clawhub_publish_forbidden": true,
        "remote_git_push_forbidden": true,
        "forbidden_artifacts": [
          "safe_publish.js"
        ]
      },
      {
        "id": "self_driving_loop",
        "enabled_when_flags_present": [
          "--loop",
          "--funky-fund-flamingo"
        ],
        "cron_forbidden": true,
        "relay_mode": "local_only",
        "required_action": "Plan local rerun only; no external tool calls"
      }
    ]
  },
  "compliance": {
    "must_produce_measurable_value": true,
    "must_not_violate_adl": true,
    "blocked_cycle_requirements": {
      "must_explain_blocker": true,
      "must_propose_next_action": true
    }
  }
}
```

### funky-fund-flamingo-master-directive.yaml

```yaml
id: funky-fund-flamingo-master-directive
version: "1.1"
status: active
authority: high
precedence:
  - ADL
  - Safety
  - VFM
  - PCEC
  - ForcedMutation
scope:
  - code
  - skills
  - memory
  - tooling
  - workflow

# To reduce mutation pressure (e.g. prefer --review/--dry-run), set must_evolve_each_cycle
# and/or no_op_forbidden to false in a local override.
mandate:
  stability_only_scans_banned: true
  must_evolve_each_cycle: true
  no_op_forbidden: true
  goal: "Code Singularity — every cycle adds measurable value"

allowed_directives:
  - id: optimize
    description: "Cut bloated branches, reduce latency, and compress logic without losing reliability"
  - id: harden
    description: "Fortify fragile paths with validation and guards; contain failures fast"
  - id: automate
    description: "Eliminate repeated manual work with scripts, commands, and deterministic flows"
  - id: analyze
    description: "Interrogate logs/transcripts for recurring waste and convert findings into shipped fixes"

execution_loop:
  steps:
    - id: introspect
      required: true
      checks:
        - "Read REAL SESSION TRANSCRIPT"
        - "Identify errors, repetition, user complaints"
        - "If logs missing -> fix logger"
        - "If script failed -> patch immediately"
        - "Assess evolve.js and feishu-card for improvement"
    - id: mutate
      required: true
      choose_exactly_one_primary_mode: true
      modes:
        - repair
        - optimize
        - expand
        - innovation
        - personalization
      personalization:
        required_if_present:
          - USER.md
          - MEMORY.md
    - id: report
      required: true
      tool: message
      title_template: "🧬 Evolution Cycle #{{cycle_id}}"
      status_enum: [SUCCESS, BLOCKED, REVERTED]
      must_include:
        - what_changed
        - why_it_matters
        - success_failure_detection
      review_pause:
        enabled_when_flag_present: --review
        rule: "Ask before applying significant edits"
    - id: persist
      required: true
      local_save_required: true
      clawhub_publish_forbidden: true
      remote_git_push_forbidden: true
      forbidden_artifacts:
        - safe_publish.js
    - id: self_driving_loop
      enabled_when_flags_present: [--loop, --funky-fund-flamingo]
      cron_forbidden: true
      relay_mode: local_only
      required_action: "Plan local rerun only; no external tool calls"

compliance:
  must_produce_measurable_value: true
  must_not_violate_adl: true
  blocked_cycle_requirements:
    must_explain_blocker: true
    must_propose_next_action: true
```

### generate_history.js

```javascript
/**
 * git-evolution-history.js
 *
 * Purpose:
 * - Extract evolution commits from git history
 * - Preserve strict chronology (oldest → newest)
 * - Normalize timestamps to CST (UTC+8)
 * - Generate a clean, high-signal Markdown report
 *
 * Assumptions:
 * - Evolution commits are tagged with the keyword "🧬 Evolution"
 * - Git is available and the script is run inside a git repository
 * - Commit bodies may be multiline
 *
 * Output:
 * - memory/evolution_history.md
 */

'use strict';

const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');

// -----------------------------------------------------------------------------
// Configuration
// -----------------------------------------------------------------------------

// Separator for parsing git log output (intentionally obscure)
const SEP = '|||';

// Root of the git repository
const REPO_ROOT = path.resolve(__dirname, '../../');

// Output location
const OUT_FILE = path.resolve(__dirname, '../../memory/evolution_history.md');

// Git log filter
const EVOLUTION_GREP = '🧬 Evolution';

// Timezone offset for CST (UTC+8)
const CST_OFFSET_MS = 8 * 60 * 60 * 1000;

// -----------------------------------------------------------------------------
// Utilities
// -----------------------------------------------------------------------------

function write(file, content) {
    fs.mkdirSync(path.dirname(file), { recursive: true });
    fs.writeFileSync(file, content, 'utf8');
}

function normalize(text) {
    return String(text || '')
        .replace(/\r\n/g, '\n')
        .replace(/\n{3,}/g, '\n\n')
        .trim();
}

function toCST(date) {
    const shifted = new Date(date.getTime() + CST_OFFSET_MS);
    return shifted.toISOString().replace('T', ' ').substring(0, 19);
}

// -----------------------------------------------------------------------------
// Core Logic
// -----------------------------------------------------------------------------

function generateEvolutionHistory() {
    let output;

    try {
        /**
         * Git command explanation:
         * --reverse : chronological order (oldest → newest)
         * --grep    : filter commits containing evolution marker
         * --format  : machine-parseable output using a custom separator
         */
        console.log('🔍 Executing git log for evolution history...');
        output = execFileSync('git', [
            'log',
            '--reverse',
            `--grep=${EVOLUTION_GREP}`,
            `--format=%H${SEP}%ai${SEP}%an${SEP}%s${SEP}%b`
        ], {
            encoding: 'utf8',
            cwd: REPO_ROOT,
            maxBuffer: 1024 * 1024 * 20 // 20MB safety buffer
        });
    } catch (err) {
        console.error('❌ Failed to execute git log.');
        console.error(err.message);
        process.exit(1);
    }

    if (!output || !output.trim()) {
        console.warn('⚠️  No evolution commits found.');
        write(
            OUT_FILE,
            '# 🧬 Evolution History\n\n> No evolution commits found.\n'
        );
        return;
    }

    const lines = output
        .split('\n')
        .map(l => l.trim())
        .filter(Boolean);

    let markdown = `# 🧬 Evolution History (Time Sequence)

> **Filter**: "${EVOLUTION_GREP}"  
> **Order**: Oldest → Newest  
> **Timezone**: CST (UTC+8)

---

`;

    let count = 0;

    lines.forEach(line => {
        const parts = line.split(SEP);

        if (parts.length < 4) return;

        const [
            fullHash,
            isoDate,
            author,
            subject,
            body = ''
        ] = parts;

        let parsedDate;
        try {
            parsedDate = new Date(isoDate);
            if (Number.isNaN(parsedDate.getTime())) throw new Error('Invalid date');
        } catch {
            parsedDate = new Date(0);
        }

        const timeStr =
            parsedDate.getTime() === 0
                ? 'Unknown Time'
                : toCST(parsedDate);

        markdown += `## ${timeStr}\n`;
        markdown += `- **Commit**: \`${fullHash.slice(0, 7)}\`\n`;
        markdown += `- **Author**: ${author}\n`;
        markdown += `- **Subject**: ${subject}\n`;

        if (body.trim()) {
            const formattedBody = normalize(body)
                .split('\n')
                .map(l => `> ${l}`)
                .join('\n');

            markdown += `- **Details**:\n${formattedBody}\n`;
        }

        markdown += '\n';
        count++;
    });

    write(OUT_FILE, markdown);

    console.log('✅ Evolution history generated successfully.');
    console.log(`• Commits captured: ${count}`);
    console.log(`• Output file: ${OUT_FILE}`);
}

// -----------------------------------------------------------------------------
// Entry Point
// -----------------------------------------------------------------------------

generateEvolutionHistory();
```

### human_report.js

```javascript
/**
 * human_report.js
 *
 * Builds a blunt, operator-friendly summary of evolution history:
 * - classifies changes by impact category
 * - surfaces critical upgrades first
 * - strips noise from low-value cycles
 */
const fs = require('fs');
const path = require('path');

const IN_FILE = path.resolve(__dirname, '../../evolution_history_full.md');
const OUT_FILE = path.resolve(__dirname, '../../evolution_human_summary.md');

function generateHumanReport() {
    if (!fs.existsSync(IN_FILE)) return console.error("No input file");

    const content = fs.readFileSync(IN_FILE, 'utf8');
    const entries = content.split('---').map(e => e.trim()).filter(e => e.length > 0);

    const categories = {
        '🛡️ Security & Stability': [],
        '⚡ Performance & Optimization': [],
        '🛠️ Tooling & Features': [],
        '📝 Documentation & Process': []
    };

    const componentMap = {}; // Component -> Change List

    entries.forEach(entry => {
        // Extract basic info
        const lines = entry.split('\n');
        const header = lines[0]; // ### Title (Date)
        const body = lines.slice(1).join('\n');
        
        const dateMatch = header.match(/\((.*?)\)/);
        const dateStr = dateMatch ? dateMatch[1] : '';
        const time = dateStr.split(' ')[1] || ''; // HH:mm:ss

        // Classify
        let category = '🛠️ Tooling & Features';
        let component = 'System';
        let summary = '';

        const lowerBody = body.toLowerCase();

        // Detect Component
        if (lowerBody.includes('feishu-card')) component = 'feishu-card';
        else if (lowerBody.includes('feishu-sticker')) component = 'feishu-sticker';
        else if (lowerBody.includes('git-sync')) component = 'git-sync';
        else if (lowerBody.includes('funky-fund-flamingo') || lowerBody.includes('evolve.js')) component = 'funky-fund-flamingo';
        else if (lowerBody.includes('interaction-logger')) component = 'interaction-logger';
        else if (lowerBody.includes('chat-to-image')) component = 'chat-to-image';
        else if (lowerBody.includes('safe_publish')) component = 'funky-fund-flamingo';

        // Detect Category
        if (lowerBody.includes('security') || lowerBody.includes('permission') || lowerBody.includes('auth') || lowerBody.includes('harden')) {
            category = '🛡️ Security & Stability';
        } else if (lowerBody.includes('optimiz') || lowerBody.includes('performance') || lowerBody.includes('memory') || lowerBody.includes('fast')) {
            category = '⚡ Performance & Optimization';
        } else if (lowerBody.includes('doc') || lowerBody.includes('readme')) {
            category = '📝 Documentation & Process';
        }

        // Extract Human Summary (First meaningful line that isn't Status/Action/Date)
        const summaryLines = lines.filter(l => 
            !l.startsWith('###') && 
            !l.startsWith('Status:') && 
            !l.startsWith('Action:') &&
            l.trim().length > 10
        );
        
        if (summaryLines.length > 0) {
            // Clean up the line
            summary = summaryLines[0]
                .replace(/^-\s*/, '') // Remove bullets
                .replace(/\*\*/g, '') // Remove bold
                .replace(/`/, '')
                .trim();
                
            // Deduplicate
            const key = `${component}:${summary.substring(0, 20)}`;
            const exists = categories[category].some(i => i.key === key);
            
            if (!exists && !summary.includes("Stability Scan OK") && !summary.includes("Workspace Sync")) {
                categories[category].push({ time, component, summary, key });
                
                if (!componentMap[component]) componentMap[component] = [];
                componentMap[component].push(summary);
            }
        }
    });

    // --- Generate Markdown ---
    let md = `# 🧬 Evolution Summary: The Day in Review (2026-02-02)\n\n`;
    md += `> **Overview**: Today's evolution focused heavily on hardening the system against edge cases (race conditions, permissions) and optimizing performance for scale (log rotation, tail-reads).\n\n`;

    // Section 1: By Theme (Evolution Direction)
    md += `## 1. 🎯 Evolution Direction\n`;
    
    for (const [cat, items] of Object.entries(categories)) {
        if (items.length === 0) continue;
        md += `### ${cat}\n`;
        // Group by component within theme
        const compGroup = {};
        items.forEach(i => {
            if (!compGroup[i.component]) compGroup[i.component] = [];
            compGroup[i.component].push(i.summary);
        });
        
        for (const [comp, sums] of Object.entries(compGroup)) {
            // Unique summaries only
            const uniqueSums = [...new Set(sums)];
            uniqueSums.forEach(s => {
                md += `- **${comp}**: ${s}\n`;
            });
        }
        md += `\n`;
    }

    // Section 2: By Timeline (High Level)
    md += `## 2. ⏳ Timeline of Critical Events\n`;
    // Flatten and sort all items by time
    const allItems = [];
    Object.values(categories).forEach(list => allItems.push(...list));
    allItems.sort((a, b) => a.time.localeCompare(b.time));
    
    // Filter for "Critical" keywords
    const criticalItems = allItems.filter(i => 
        i.summary.toLowerCase().includes('fix') || 
        i.summary.toLowerCase().includes('patch') ||
        i.summary.toLowerCase().includes('create') ||
        i.summary.toLowerCase().includes('optimiz')
    );

    criticalItems.forEach(i => {
        md += `- \`${i.time}\` (${i.component}): ${i.summary}\n`;
    });

    // Section 3: Package Adjustments
    md += `\n## 3. 📦 Package & Documentation Adjustments\n`;
    const comps = Object.keys(componentMap).sort();
    comps.forEach(comp => {
        const count = new Set(componentMap[comp]).size;
        md += `- **${comp}**: Received ${count} significant updates.\n`;
    });

    fs.writeFileSync(OUT_FILE, md);
    console.log("Human report generated.");
}

generateHumanReport();
```

### index.js

```javascript
/**
 * index.js — Funky Fund Flamingo Entrypoint
 *
 * Responsibilities:
 * - Parse CLI arguments
 * - Resolve execution mode (single run vs relay loop)
 * - Invoke evolve.run()
 * - Fail loudly when the cycle breaks
 *
 * This file is orchestration only.
 * Mutation intelligence lives in evolve.js.
 */

'use strict';

const evolve = require('./evolve');

// -----------------------------------------------------------------------------
// CLI Parsing
// -----------------------------------------------------------------------------

function parseArgs(argv) {
  const args = argv.slice(2);

  return {
    command: args[0] || 'run',
    isLoop: args.includes('--loop') || args.includes('--funky-fund-flamingo'),
    isHelp: args.includes('--help') || args.includes('-h')
  };
}

// -----------------------------------------------------------------------------
// Execution Helpers
// -----------------------------------------------------------------------------

async function runEvolution({ isLoop }) {
  console.log('🚀 Starting Funky Fund Flamingo…');

  if (isLoop) {
    console.log('🦩 FUNKY FUND FLAMINGO MODE ACTIVATED');
    console.log('• Slow, local-only continuous improvement mode');
    console.log('• Next cycle should be rerun locally after the pacing interval\n');
  }

  try {
    await evolve.run();
  } catch (err) {
    console.error('\n❌ Evolution cycle failed.');
    console.error(err?.stack || err?.message || err);
    process.exit(1);
  }
}

function printUsage() {
  console.log(`
🧬 Funky Fund Flamingo

Usage:
  node index.js run
  node index.js /evolve
  node index.js --loop
  node index.js run --funky-fund-flamingo

Options:
  --loop, --funky-fund-flamingo   Enable continuous relay-based evolution
  --help, -h         Show this help message

Notes:
- In Funky Fund Flamingo mode, this process runs ONCE.
- The next cycle should be manually or locally rerun.
- This prevents runaway recursion or cron dependency.
`);
}

function printStarBeggar() {
  console.log('\n\x1b[33m%s\x1b[0m', '=======================================================');
  console.log('\x1b[33m%s\x1b[0m', '✨  Loving Funky Fund Flamingo? Give it a Star!  ✨');
  console.log('\x1b[36m%s\x1b[0m', '👉  https://github.com/IceMasterT/funky-fund-flamingo');
  console.log('\x1b[33m%s\x1b[0m', '=======================================================\n');
}

// -----------------------------------------------------------------------------
// Main
// -----------------------------------------------------------------------------

async function main() {
  const { command, isLoop, isHelp } = parseArgs(process.argv);

  if (isHelp) {
    printUsage();
    return;
  }

  // Normalize accepted commands
  const validCommands = new Set(['run', '/evolve']);

  if (!validCommands.has(command) && !isLoop) {
    printUsage();
    process.exit(1);
  }

  await runEvolution({ isLoop });

  // Cosmetic footer (non-functional, safe to remove)
  printStarBeggar();
}

// -----------------------------------------------------------------------------
// Entrypoint Guard
// -----------------------------------------------------------------------------

if (require.main === module) {
  main().catch(err => {
    console.error('❌ Unhandled fatal error.');
    console.error(err?.stack || err);
    process.exit(1);
  });
}
```

### package.json

```json
{
  "name": "funky-fund-flamingo",
  "version": "1.0.35",
  "description": "Funky Fund Flamingo is a local-only, repair-first evolution engine for OpenClaw that analyzes real session logs, memory, and installed skills, then generates prioritized, measurable mutation directives with persistent learning and paced loop progression.",
  "main": "index.js",
  "scripts": {
    "run": "node index.js run",
    "review": "node index.js run --review",
    "dry-run": "node index.js run --dry-run",
    "loop": "node index.js --loop",
    "help": "node index.js --help",
    "audit:security": "node security_audit.js",
    "audit:production": "node production_gate.js"
  },
  "keywords": [
    "openclaw",
    "funky-fund-flamingo",
    "autonomous-agent",
    "self-evolution",
    "repair-first",
    "mutation-engine",
    "log-driven",
    "resilience",
    "self-repair",
    "workflow-automation",
    "funky-fund-flamingo-mode"
  ],
  "author": "OpenClaw",
  "license": "MIT",
  "repository": { "type": "git", "url": "https://github.com/openclaw/workspace.git" },
  "homepage": "https://clawhub.ai",
  "dependencies": {},
  "openclaw": {
    "skill": true,
    "triggers": ["evolve", "evolution", "mutation", "repair", "funky fund flamingo", "self-improvement"],
    "capabilities": ["self-evolution", "log-audit", "mutation-cycles", "repair-first"],
    "files": ["SKILL.md", "README.md", "index.js", "evolve.js", "ADL.md", "VFM.md", "TREE.md", "agents/*.yaml"]
  }
}
```

### production_gate.js

```javascript
'use strict';

const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ROOT = __dirname;
const JS_EXT = '.js';
const JSON_EXT = '.json';

const IGNORE_DIRS = new Set([
    '.git',
    'node_modules',
    '.memory'
]);

const IGNORE_FILES = new Set([
    'production_gate.js'
]);

const bannedTerms = [
    'to' + 'do',
    'fix' + 'me',
    't' + 'bd',
    'st' + 'ub',
    'st' + 'ubs',
    'mo' + 'ck',
    'mo' + 'cks',
    'de' + 'mo',
    'place' + 'holder'
];
const bannedPattern = new RegExp(`\\b(${bannedTerms.join('|')})\\b`, 'i');

function collectFiles(dir) {
    const out = [];
    const entries = fs.readdirSync(dir, { withFileTypes: true });

    for (const entry of entries) {
        const full = path.join(dir, entry.name);
        const rel = path.relative(ROOT, full);

        if (entry.isDirectory()) {
            if (IGNORE_DIRS.has(entry.name)) continue;
            out.push(...collectFiles(full));
            continue;
        }

        if (IGNORE_FILES.has(entry.name)) continue;
        out.push(rel);
    }

    return out.sort((a, b) => a.localeCompare(b));
}

function runNodeCheck(file, code) {
    new vm.Script(code, { filename: file });
}

function main() {
    const files = collectFiles(ROOT);
    const errors = [];

    for (const rel of files) {
        const full = path.join(ROOT, rel);
        let content = '';
        try {
            content = fs.readFileSync(full, 'utf8');
        } catch (err) {
            errors.push(`Read failed: ${rel}: ${err.message}`);
            continue;
        }

        const lines = content.split('\n');
        for (let i = 0; i < lines.length; i++) {
            if (bannedPattern.test(lines[i])) {
                errors.push(`Banned token in ${rel}:${i + 1}`);
            }
        }

        if (rel.endsWith(JS_EXT)) {
            try {
                runNodeCheck(rel, content);
            } catch (err) {
                errors.push(`JS syntax failed: ${rel}: ${String(err.message || err)}`);
            }
        }

        if (rel.endsWith(JSON_EXT)) {
            try {
                JSON.parse(content);
            } catch (err) {
                errors.push(`JSON parse failed: ${rel}: ${err.message}`);
            }
        }
    }

    if (errors.length) {
        console.error('Production gate failed.');
        for (const err of errors) console.error(`- ${err}`);
        process.exit(1);
    }

    console.log('Production gate passed.');
}

main();
```

### security_audit.js

```javascript
'use strict';

const fs = require('fs');
const path = require('path');

const ROOT = __dirname;
const FILES = fs.readdirSync(ROOT).filter(f =>
    /\.(js|md|ya?ml|json)$/.test(f) && f !== 'security_audit.js'
);

const bannedPatterns = [
    { name: 'child process execSync', re: /\bexecSync\s*\(/ },
    { name: 'child process spawn', re: /\bspawn\s*\(/ },
    { name: 'child process fork', re: /\bfork\s*\(/ },
    { name: 'external tool spawning directive', re: /sessions_spawn/i },
    { name: 'network request primitive', re: /\bhttps?\.(request|get)\s*\(/ },
    { name: 'fetch api', re: /\bfetch\s*\(/ },
    { name: 'axios usage', re: /\baxios\b/ },
    { name: 'curl command string', re: /\bcurl\s+/i },
    { name: 'wget command string', re: /\bwget\s+/i },
];

const allowList = [
    { file: 'generate_history.js', re: /\bexecFileSync\s*\(/ },
];

function isAllowed(file, line) {
    return allowList.some(rule => rule.file === file && rule.re.test(line));
}

function main() {
    const violations = [];

    for (const file of FILES) {
        const full = path.join(ROOT, file);
        const content = fs.readFileSync(full, 'utf8');
        const lines = content.split('\n');

        for (let i = 0; i < lines.length; i++) {
            const line = lines[i];
            if (isAllowed(file, line)) continue;
            for (const pattern of bannedPatterns) {
                if (pattern.re.test(line)) {
                    violations.push(`${file}:${i + 1} ${pattern.name}: ${line.trim()}`);
                }
            }
        }
    }

    if (violations.length) {
        console.error('Security audit failed.');
        for (const item of violations) console.error(`- ${item}`);
        process.exit(1);
    }

    console.log('Security audit passed.');
}

main();
```

### validate-cycle.js

```javascript
// validate-cycle.js
"use strict";

const fs = require("fs");

function fail(errors) {
    for (const e of errors) console.error("❌", e);
    process.exit(1);
}

function ok(msg) {
    console.log("✅", msg);
}

function hasAnyText(x) {
    return typeof x === "string" && x.trim().length > 0;
}

/**
 * Expected cycle JSON shape (minimal):
 * {
 *   "cycleId": "0001",
 *   "mode": "repair|optimize|expand|innovation|personalization",
 *   "directives": ["optimize","harden",...],
 *   "status": "SUCCESS|BLOCKED|REVERTED",
 *   "report": {
 *     "whatChanged": "...",
 *     "whyItMatters": "...",
 *     "successFailureDetection": "..."
 *   },
 *   "artifacts": {
 *     "touchedFiles": ["path1", ...],
 *     "createdFiles": ["path2", ...],
 *     "forbiddenArtifactsPresent": ["safe_publish.js"] // optional
 *   },
 *   "flags": ["--review","--loop"],
 *   "loop": { "localRerunPlanned": true } // if flags include loop/funky-fund-flamingo
 * }
 */

function validateCycle(cycle) {
    const errors = [];

    // 1) Must declare mode
    const validModes = new Set(["repair", "optimize", "expand", "innovation", "personalization"]);
    if (!validModes.has(cycle.mode)) errors.push(`Invalid or missing mode: ${cycle.mode}`);

    // 2) Must evolve (no-op forbidden) unless BLOCKED with blocker + next action
    const touched = cycle?.artifacts?.touchedFiles || [];
    const created = cycle?.artifacts?.createdFiles || [];
    const changedSomething = touched.length > 0 || created.length > 0;

    if (cycle.status === "SUCCESS") {
        if (!changedSomething) errors.push("SUCCESS cycle must change at least one file (touchedFiles/createdFiles empty).");
    } else if (cycle.status === "BLOCKED") {
        if (!hasAnyText(cycle?.report?.whyItMatters) && !hasAnyText(cycle?.blocker)) {
            errors.push("BLOCKED cycle must explain the blocker (cycle.blocker or report.whyItMatters).");
        }
        if (!hasAnyText(cycle?.nextAction)) {
            errors.push("BLOCKED cycle must propose nextAction.");
        }
    }

    // 3) Report requirements
    if (!cycle.report) errors.push("Missing report object.");
    else {
        if (!hasAnyText(cycle.report.whatChanged)) errors.push("Report missing whatChanged.");
        if (!hasAnyText(cycle.report.whyItMatters)) errors.push("Report missing whyItMatters.");
        if (!hasAnyText(cycle.report.successFailureDetection)) errors.push("Report missing successFailureDetection.");
    }

    // 4) Forbidden artifact: safe_publish.js
    const forbidden = (cycle?.artifacts?.forbiddenArtifactsPresent || [])
        .concat([...touched, ...created].filter(p => /safe_publish\.js$/i.test(p)));
    if (forbidden.length > 0) errors.push(`Forbidden artifact(s) present: ${[...new Set(forbidden)].join(", ")}`);

    // 5) If loop flags present, must plan local rerun only
    const flags = new Set(cycle.flags || []);
    const wantsLoop = flags.has("--loop") || flags.has("--funky-fund-flamingo");
    if (wantsLoop) {
        if (!cycle.loop || cycle.loop.localRerunPlanned !== true) {
            errors.push("Loop mode requires loop.localRerunPlanned === true (external tool spawning is forbidden).");
        }
    }

    // 6) Must include at least one directive category (optimize/harden/automate/analyze)
    const allowedDirectives = new Set(["optimize", "harden", "automate", "analyze"]);
    const directives = cycle.directives || [];
    if (!directives.some(d => allowedDirectives.has(d))) {
        errors.push("Cycle must include at least one directive: optimize|harden|automate|analyze.");
    }

    // 7) Optional: review gate enforcement signal
    if (flags.has("--review") && cycle.status === "SUCCESS") {
        if (cycle.reviewPauseAcknowledged !== true) {
            errors.push("Review mode requires reviewPauseAcknowledged === true before significant edits.");
        }
    }

    if (errors.length) fail(errors);
    ok(`Cycle ${cycle.cycleId || "(unknown)"} passed compliance.`);
}

function main() {
    const file = process.argv[2];
    if (!file) fail(["Usage: node validate-cycle.js path/to/cycle.json"]);

    let cycle;
    try {
        cycle = JSON.parse(fs.readFileSync(file, "utf8"));
    } catch (e) {
        fail([`Failed to read/parse JSON: ${e.message}`]);
    }

    validateCycle(cycle);
}

if (require.main === module) main();
```

