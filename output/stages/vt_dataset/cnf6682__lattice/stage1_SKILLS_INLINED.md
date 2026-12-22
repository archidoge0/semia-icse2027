---
name: lattice
description: >
  Initialize and manage Lattice organizations — a file-based operating system for AI agent teams
  that enables stable, long-running iterative development through an 8-phase pipeline.
  Core strengths: (1) File-driven state keeps agents on track across sessions — no context loss,
  no drift, tasks complete reliably over hours or days. (2) Three-tier failure handling
  (model escalation → peer consult → auto-triage) automatically unblocks stuck agents without
  human intervention. (3) Per-phase model configuration — use strong models for thinking-heavy
  phases (planning, review), cost-efficient models for token-heavy phases (implementation, testing),
  optimizing token cost. (4) Multi-project parallel execution
  with cron scheduling — run several projects simultaneously, each on its own cadence.
  Triggers: lattice, org framework, pipeline setup, agent team, multi-agent project, 8-phase pipeline,
  new org, new project, department setup, pipeline orchestrator, long-running tasks, model escalation,
  peer consult, auto-triage, token optimization.
---

# Lattice

Lattice is a file-based operating system for AI agent teams. It replaces volatile chat windows with persistent files, enabling agents to work stably through long, iterative development cycles via an 8-phase execution pipeline.

**Why Lattice?**

- **Stable long-running execution** — File-driven state machine ensures agents stay on track across sessions. No context window overflow, no drift. Tasks complete reliably over hours or days through structured iteration.
- **Three-tier failure handling** — When an agent gets stuck: (1) Model Escalation retries with stronger models, (2) Peer Consult gathers parallel opinions from multiple models, (3) Auto-Triage makes a judgment call (relax constraints / defer / block for human). Most blockers resolve automatically.
- **Per-phase model configuration** — Thinking-heavy phases (planning, review, architecture) need strong reasoning models; token-heavy phases (implementation, testing) can use cost-efficient coding models. This dramatically reduces overall token cost without sacrificing quality where it matters.

**Example model assignment (from a production setup):**

| Phase | Model tier | Example |
|-------|-----------|---------|
| Constitute (architecture) | Strong reasoning | Claude Opus |
| Research | Strong reasoning | Gemini Pro |
| Specify (design) | Strong reasoning | Claude Opus |
| Plan + Tasks | Strong reasoning | Claude Opus |
| Implement | Cost-efficient coding | GPT Codex |
| Test | Cost-efficient coding | GPT Codex |
| Review | Strong reasoning | Claude Opus |
| Gap Analysis | Strong reasoning | Gemini Pro |

The key insight: implementation and testing consume the most tokens (writing/running code), but don't require the most expensive models. Planning and review consume fewer tokens but need deeper reasoning. Match model strength to cognitive demand, not token volume.
- **Multi-project parallel execution** — Run multiple projects simultaneously, each with its own cron-scheduled orchestrator. Combined with OpenClaw's cron system, projects advance autonomously on independent cadences.

Templates are bundled at `templates/ORG/` relative to this skill directory.

## Quick Reference

- Full design doc: `templates/ORG/PROJECTS/pipeline-framework/DESIGN.md`
- Pipeline guide (all agents): `templates/ORG/PIPELINE_GUIDE.md`
- Sub-agent guide: `templates/ORG/PROJECTS/pipeline-framework/templates/PIPELINE_GUIDE_FOR_SUBAGENTS.md`
- Orchestrator prompt template: `templates/ORG/PROJECTS/pipeline-framework/templates/ORCHESTRATOR_PROMPT.template.md`
- Phase prompt templates: `templates/ORG/PROJECTS/pipeline-framework/templates/PHASE_PROMPTS/`
- State machine template: `templates/ORG/PROJECTS/pipeline-framework/templates/PIPELINE_STATE.template.json`

---

## Task: Initialize a New Organization (`lattice init`)

### 1. Gather Information

Ask the user for:
- **Organization name** (e.g. "Acme Labs")
- **Target directory** — where to create the `ORG/` folder (default: current workspace root)
- **Departments** — list of department names (e.g. Research, Engineering, Reliability)
- **First project** (optional) — name + one-line description

Keep it conversational. Don't dump all questions at once.

### 2. Scaffold the ORG Directory

Copy the entire `templates/ORG/` directory to `<target>/ORG/`.

Then customize:

1. **ORG_README.md** — Replace the example org structure in §5 with the user's actual departments
2. **TASKBOARD.md** — Leave the template structure intact (user fills in priorities later)
3. **Departments** — For each department the user listed:
   - Copy `DEPARTMENTS/example-dept/` → `DEPARTMENTS/<dept-name>/`
   - In each copied department, replace `<Department Name>` placeholders in CHARTER.md, RUNBOOK.md, HANDOFF.md with the actual department name
   - Reset STATE.json to `{"lastRun": null, "cursor": null, "notes": "Initial state"}`
4. **Remove** `DEPARTMENTS/example-dept/` after creating real departments (unless user wants to keep it as reference)

### 3. Create the First Project (if requested)

- Copy `PROJECTS/example-project/` → `PROJECTS/<project-name>/`
- Update STATUS.md with the project name
- Update DECISIONS.md header
- Configure PIPELINE_STATE.json (see "Configure Pipeline State" below)
- Remove `PROJECTS/example-project/` after creating the real project

### 4. Configure Pipeline State

Read `templates/ORG/PROJECTS/pipeline-framework/templates/PIPELINE_STATE.template.json` as the reference.

Ask the user:
- **Which agents** will run each phase? (agentId per role — or a single agent for all)
- **Which models** for each phase? (or a default model)
- **Escalation chain** — list of models from cheapest to strongest (e.g. `["gflash", "gpro", "sonnet"]`)
- **Peer consult models** — which models to consult in parallel when stuck
- **Synthesizer/triage model** — typically the strongest available model
- **Notification channel** (optional) — where to send pipeline status updates

Fill in the project's `PIPELINE_STATE.json` with these values, replacing all `<placeholder>` tokens.

### 5. Set Up the Orchestrator Cron Job

Read `templates/ORG/PROJECTS/pipeline-framework/templates/ORCHESTRATOR_PROMPT.template.md`.

Create a cron job using the `cron` tool:
- **Schedule**: `every 30 minutes` (adjustable)
- **Session target**: `isolated`
- **Payload kind**: `agentTurn`
- **Model**: the user's chosen orchestrator model
- **Message**: the orchestrator prompt template, with all `<placeholder>` tokens filled in:
  - `<project>` → project name
  - `<org-root>` → absolute path to the ORG directory
  - `<project-root>` → absolute path to the project directory
  - `<repo-root>` → absolute path to the code repository (ask user)
  - Phase prompt paths → absolute paths to the skill's bundled phase prompt templates

Tell the user the cron job ID so they can manage it later.

### 6. Summary

Print a brief summary:
- ORG directory location
- Departments created
- Project(s) created
- Cron job ID and schedule
- Remind them to fill in TASKBOARD.md with initial priorities

---

## Task: Add a New Project (`lattice new-project`)

1. Ask for: project name, one-line description, code repo path
2. Copy `templates/ORG/PROJECTS/example-project/` → `ORG/PROJECTS/<name>/`
3. Customize STATUS.md, DECISIONS.md, PIPELINE_STATE.json (same as step 3-4 above)
4. Optionally create a new orchestrator cron job for this project

---

## Task: Add a New Department (`lattice new-dept`)

1. Ask for: department name, mission (one sentence)
2. Copy `templates/ORG/DEPARTMENTS/example-dept/` → `ORG/DEPARTMENTS/<name>/`
3. Fill in CHARTER.md with the department name and mission
4. Update ORG_README.md §5 to include the new department

---

## Task: Check Organization Status (`lattice status`)

1. Read `ORG/TASKBOARD.md` — summarize active priorities
2. For each project in `ORG/PROJECTS/`:
   - Read `STATUS.md` — current phase and progress
   - Read `PIPELINE_STATE.json` — phase statuses, blockers, run number
3. For each department in `ORG/DEPARTMENTS/`:
   - Read `HANDOFF.md` — current state and blockers
4. Present a concise status report

---

## Pipeline Architecture (for reference)

### 8 Phases
```
Constitute → Research → Specify → Plan+Tasks → Implement → Test → Review → Gap Analysis
```

### 3-Layer Assistance (when a phase gets stuck)
1. **Model Escalation** — retry with progressively stronger models
2. **Peer Consult** — parallel multi-model consultation + synthesis
3. **Auto-Triage** — automated judge decides: RELAX (loosen constraints) / DEFER (next iteration) / BLOCK (wait for human)

### Key Files per Project
```
ORG/PROJECTS/<project>/
├── STATUS.md              # Human-readable status
├── DECISIONS.md           # Key decisions + rationale
├── PIPELINE_STATE.json    # Phase state machine
├── PIPELINE_LOG.jsonl     # Append-only history
├── pipeline/              # Current run artifacts
└── pipeline_archive/      # Historical runs
```

## [Additional Markdown]

### templates/ORG/ASSET_REGISTRY.md

# Reusable Asset Registry

> Purpose: Make reuse discoverable, requestable, and trackable.
>
> Rule: New assets must have an owner. L0/L1/L2 tiering. L1+ reuse requires a REUSE_REQUEST.

---

## Asset Tiers
- **L0 (ready to use)**: Has RUNBOOK + minimal tests + stable I/O
- **L1 (usable with coordination)**: Needs access/env/interface negotiation
- **L2 (one-off delivery)**: No reuse guarantee; needs upgrade to become L1/L0

---

## Directory

### Example: Infrastructure
- L1: Pipeline Orchestrator Framework
  - Owner: Infrastructure
  - Where: `PROJECTS/pipeline-framework/`
  - Docs: `DESIGN.md` + `IMPLEMENTATION.md`
  - Guide: `PIPELINE_GUIDE.md`
  - Templates: `PROJECTS/pipeline-framework/templates/`

<!-- Add your assets here following the pattern above -->

---

## TODO
- [ ] Standardize `ASSETS/<asset>/` directories (README/RUNBOOK/STATE) for each L1/L0 asset
- [ ] Add keyword index (tags) and interface fields (inputs/outputs) for discoverability

### templates/ORG/DEPARTMENTS/example-dept/CHARTER.md

# <Department Name> — Department Charter

## Mission
- <!-- 1-3 sentences: what this department does and why -->

## Current Flagship Project
- `<project-name>` (brief description)

## Squads / Teams (optional)
1. <!-- Team 1: focus area -->
2. <!-- Team 2: focus area -->

## Outputs
- <!-- What this department produces (reports, code, APIs, etc.) -->
- Pipeline artifacts (Constitution → Research → Specify → Plan → Implement → Test → Review → Gap Analysis)

## Single Source of Truth
- Project status: `ORG/PROJECTS/<project>/STATUS.md`
- Pipeline state: `ORG/PROJECTS/<project>/PIPELINE_STATE.json`
- Code repo: `<path-to-repo>`

### templates/ORG/DEPARTMENTS/example-dept/HANDOFF.md

# <Department Name> — Handoff

> Last updated: <date>

## Done (this session)
- <!-- What was accomplished -->

## Next
- <!-- What should happen next -->

## Blockers
- <!-- Anything blocking progress (or "None") -->

## Where to Look
- Project status: `ORG/PROJECTS/<project>/STATUS.md`
- Pipeline state: `ORG/PROJECTS/<project>/PIPELINE_STATE.json`
- Pipeline log: `ORG/PROJECTS/<project>/PIPELINE_LOG.jsonl`
- Code repo: `<path-to-repo>`

### templates/ORG/DEPARTMENTS/example-dept/RUNBOOK.md

# <Department Name> — Runbook

## Mission
<!-- Brief restatement -->

## Pipeline-Driven
This department uses the Pipeline framework. Orchestrated by `pipeline-orchestrator` cron every 30 minutes.

### Canonical Paths
- Org: `ORG/`
- Project pipeline: `ORG/PROJECTS/<project>/`
- Repo: `<path-to-repo>`

## Boot
1. Read `ORG/PROJECTS/<project>/STATUS.md`
2. Read `ORG/PROJECTS/<project>/PIPELINE_STATE.json`
3. Check `ASSET_REGISTRY.md` for reusable tooling

## Closeout
1. Update dept HANDOFF (Done / Next / Blockers + links)
2. Update project STATUS / DECISIONS when major progress is made
3. If an asset becomes reusable: register in `ASSET_REGISTRY.md`

### templates/ORG/MEMORY_POLICY.md

# Memory & Persistence Policy

Goal: Agents don't rely on "remembering" — the process automatically persists knowledge to inheritable locations.

---

## 1) Memory Layering (Single Source of Truth)

### A. Org Level — cross-project facts only
Location: `ORG/`
- Org policies: Boot/Closeout, reuse policy, change control
- Agent roster, asset registry, reuse requests, announcements

Does NOT store:
- Project-internal TODOs
- Secrets / tokens / passwords

### B. Department Level — single source of truth per team
Location: `ORG/DEPARTMENTS/<dept>/`
Required files:
- `CHARTER.md` — mission, scope, inputs/outputs
- `RUNBOOK.md` — operational playbook + checklists
- `HANDOFF.md` — current state / next steps / blockers / recent output links
- `STATE.json` — machine-readable state (lastRun, cursor, seenIds, etc.)

### C. Project Level — single source of truth per project
Location: `ORG/PROJECTS/<project>/`
Minimum:
- `STATUS.md` — current progress and next steps
- `DECISIONS.md` — key decisions with rationale
- `RUNBOOK.md` — how to run / reproduce / deliver

Pipeline projects additionally require:
- `PIPELINE_STATE.json` — phase state machine (machine read/write, includes runNumber)
- `PIPELINE_LOG.jsonl` — phase transition log (append-only, spans all runs)
- `pipeline/` directory — current run artifacts
- `pipeline_archive/` directory — historical run archives (auto-archived after each Review PASS)

### D. Agent Workspace — personal only
- Temporary drafts, personal preferences (not a global source of truth)
- Should have a `GLOBAL_POINTER.md` pointing to Org Root

---

## 2) Mandatory Processes

### Boot Sequence (before any work)
1. Read `ORG/TASKBOARD.md`
2. Read your department's `HANDOFF.md`
3. Check `ASSET_REGISTRY.md` (reuse first, build second)
4. If reuse/integration needed: add entry to `REUSE_REQUESTS.md` and @owner

### Closeout Sequence (after work)
1. Update your department's `HANDOFF.md` (Done / Next / Blockers + links)
2. If output is reusable: register in `ASSET_REGISTRY.md` + write `ANNOUNCEMENTS/<date>-<asset>.md`
3. If project was advanced: update `PROJECTS/<project>/STATUS.md`
4. If project uses Pipeline: Orchestrator auto-updates PIPELINE_STATE.json + PIPELINE_LOG.jsonl (sub-agents just write artifacts to `pipeline/`)

---

## 3) Reuse Levels (L0 / L1 / L2)
- **L0 (ready to use)**: Has owner, stable I/O, minimal runbook, minimal tests
- **L1 (usable with coordination)**: Needs access/env/interface negotiation, must go through `REUSE_REQUESTS.md`
- **L2 (one-off delivery)**: No reuse guarantee; must be "upgraded" (add docs, tests, maintainer) to become L1/L0

---

## 4) Change Control
- **System-level config / networking / gateway / channels**: Only the reliability/SRE department may execute. Others submit change requests (in their HANDOFF blockers or a dedicated change entry).
- **Shared asset mainline**: Only the asset's maintainer may merge/release. Others submit PRs/requests.

---

## 5) External Communication Rules
- Designated spokesperson only.
- Default: read-only. Posting/replying requires explicit approval from the human controller.
- Other agents produce internal materials only, never publish directly.

### templates/ORG/ORG_README.md

# Organization Root (Org Root)

> This is the single entrypoint for the whole multi-agent organization. Every new agent, department, or project starts here.

---

## 1) Why This Exists
- **Unified entrypoint**: All agents know where global memory, tasks, and reusable assets live.
- **Single source of truth**: Project progress is never scattered across chat sessions.
- **Department collaboration**: Minimal-cost cross-department reuse and communication via Markdown + cron.

---

## 2) Boot Sequence (mandatory, every session)
Every agent, before doing any work, reads in order:
1. `TASKBOARD.md` — Today's priorities + most important tasks
2. `DEPARTMENTS/<dept>/HANDOFF.md` — Your department's current state / blockers / next steps
3. `ASSET_REGISTRY.md` — Check for reusable assets (reuse first, build second)
4. `MEMORY_POLICY.md` — Where to write what

---

## 3) Directory Navigation
- Task board: `TASKBOARD.md`
- Memory & persistence rules: `MEMORY_POLICY.md`
- Pipeline framework (project lifecycle): `PIPELINE_GUIDE.md`
- Pipeline design doc: `PROJECTS/pipeline-framework/DESIGN.md`
- Reusable asset registry: `ASSET_REGISTRY.md`
- Reuse requests: `REUSE_REQUESTS.md`
- Departments: `DEPARTMENTS/`
- Projects: `PROJECTS/`
- Announcements: `ANNOUNCEMENTS/`

---

## 4) Hard Rules
- Any important conclusion must be persisted to: department `HANDOFF.md` or project `STATUS.md` / `DECISIONS.md`.
- Never just say "done" in chat without a file link.
- System-level config changes (gateway/channels/infra): only the reliability/SRE department may execute. Others submit change requests.
- Projects with clear goals and deliverables must use the Pipeline framework. Maintenance/patrol crons are exempt. See `PIPELINE_GUIDE.md`.
- Pipeline artifacts must be written to `PROJECTS/<project>/pipeline/`, archived to `pipeline_archive/` after each run.

---

## 5) Organization Structure (example)
- **CEO / Controller**: You (the human)
- **Departments**:
  - Research — domain-specific research projects
  - Engineering — implementation and coding
  - Reliability / SRE — system stability, healthchecks, auto-repair
  - Infrastructure — shared tooling, crawlers, platform services

(See `DEPARTMENTS/` for each department's `CHARTER.md`)

### templates/ORG/PIPELINE_GUIDE.md

# Pipeline Framework — All-Agent Guide

> Every agent needs to understand this. Whether you're an Orchestrator, sub-agent, or department lead.
>
> Detailed design: `PROJECTS/pipeline-framework/DESIGN.md`

---

## What is Pipeline?

Pipeline is a project phase state machine. It breaks "from inception to delivery" into 8 phases, each with explicit entry conditions, artifacts, and exit conditions.

```
Constitute → Research → Specify → Plan+Tasks → Implement → Test → Review → Gap Analysis
```

- Phases pass context via files (not chat history)
- Each phase runs in an isolated session (clean context)
- Review failure can roll back to any earlier phase
- Each completed run archives to `pipeline_archive/run-{N}/`

---

## Who Needs Pipeline?

- **Must use**: Projects with clear goals and deliverables
- **Don't need**: Maintenance crons, patrol/healthcheck jobs, periodic reports

---

## Roles

### Orchestrator (scheduler)
- Triggered by cron on a timer
- Reads PIPELINE_STATE.json → determines phase → spawns sub-agent → checks output → advances phase
- **Does no actual work** — only scheduling and checking

### Sub-Agent (executor)
- Spawned by Orchestrator via `sessions_spawn`
- Runs in an isolated session
- Receives only the minimum file set needed for that phase
- Writes artifacts to `pipeline/` directory
- Session ends automatically on completion

### Consultant (Technical Advisor)
- When a sub-agent gets stuck and the model escalation chain is exhausted, Orchestrator spawns multiple consultants in parallel
- Each consultant uses a different model, analyzing the problem from a different perspective and providing an independent solution
- Does not directly modify project files — only provides suggestions

### Synthesizer (Solution Synthesizer)
- After all consultants return, synthesizes the optimal executable solution
- Synthesized solution is injected into the original phase prompt, retried with the strongest model

### Triage (Auto-Triage Judge)
- Triggered when all automated assistance (escalation chain + consult + synthesized retry) fails
- Makes one of three decisions: RELAX (loosen constraints and continue), DEFER (suspend to next iteration), BLOCK (wait for human)
- Prevents pipeline from stalling overnight when no human is available

---

## If You're Spawned as a Sub-Agent

When you receive a Pipeline phase task:

1. **Read the specified input files** (listed in the task) — don't read unrelated files
2. **Produce the required artifact** — write to the specified `pipeline/` path
3. **Meet the exit conditions** (stated in the task)
4. **Don't modify PIPELINE_STATE.json** (that's the Orchestrator's job)
5. **Don't modify system config / gateway**
6. **Output a brief summary** (3-5 lines) of what you did and what files you produced

---

## Directory Structure

```
ORG/PROJECTS/<project>/
├── STATUS.md              # Human-readable project status
├── DECISIONS.md           # Key decisions with rationale
├── RUNBOOK.md             # How to run / reproduce
├── PIPELINE_STATE.json    # Phase state machine (Orchestrator reads/writes)
├── PIPELINE_LOG.jsonl     # Full history log (append-only)
├── pipeline/              # Current run artifacts
│   ├── CONSTITUTION.md    # Phase 0: Principles & constraints
│   ├── RESEARCH.md        # Phase 1: Research report
│   ├── SPECIFICATION.md   # Phase 2: Requirements & acceptance criteria
│   ├── PLAN.md            # Phase 3: Implementation plan
│   ├── TASKS.md           # Phase 3: Atomic task list
│   ├── IMPL_STATUS.md     # Phase 4: Implementation progress
│   ├── TEST_REPORT.md     # Phase 5: Test report
│   ├── REVIEW_REPORT.md   # Phase 6: Review report
│   └── GAP_ANALYSIS.md    # Phase 7: Gap analysis
└── pipeline_archive/      # Historical run archives
    ├── run-001/
    ├── run-002/
    └── ...
```

---

## 8 Phases at a Glance

| # | Phase | Default Role | Artifact | Exit Condition |
|---|-------|-------------|----------|----------------|
| 0 | Constitute | architect | CONSTITUTION.md | Contains goals, tech stack, quality bar, boundaries |
| 1 | Research | researcher | RESEARCH.md | At least 5 sourced findings |
| 2 | Specify | designer | SPECIFICATION.md | Every requirement has acceptance criteria |
| 3 | Plan+Tasks | architect | PLAN.md + TASKS.md | Every task has a test plan |
| 4 | Implement | developer | Code + IMPL_STATUS.md | All tasks done or deferred (via Auto-Triage) |
| 5 | Test | developer | TEST_REPORT.md | Acceptance pass rate ≥ threshold |
| 6 | Review | reviewer | REVIEW_REPORT.md | PASS or FAIL + rollback target |
| 7 | Gap Analysis | researcher | GAP_ANALYSIS.md | Quantified completion + improvement suggestions |

---

## Relationship with ORG Charter

Pipeline extends the ORG charter, it doesn't replace it. All ORG rules still apply:

- Boot Sequence still required (read TASKBOARD → HANDOFF → ASSET_REGISTRY)
- Closeout still required (update HANDOFF / STATUS)
- Persistence rules still apply (Pipeline naturally satisfies this — all outputs are files)
- Change control still applies (Pipeline doesn't touch system config)

---

## FAQ

**Q: I'm a maintenance cron. Do I need Pipeline?**
A: No. Pipeline is for projects with clear goals and deliverables.

**Q: Can phases be skipped?**
A: Yes. Set `"status": "skipped"` in PIPELINE_STATE.json for phases you don't need.

**Q: What if I find a problem with the previous phase's output?**
A: Note it in your artifact. The Orchestrator or Review phase will handle rollback. Don't modify previous phase files yourself.

**Q: How often does the Pipeline trigger?**
A: Depends on the Orchestrator's cron config. Default is every 30 minutes. Adjustable per project.

**Q: What if the Pipeline gets stuck overnight with no one watching?**
A: Pipeline has a 3-layer automated assistance mechanism: ① Model Escalation (retry with stronger models) → ② Peer Consult (parallel multi-model consultation) → ③ Auto-Triage (automated triage). The third layer has a strong model judge whether to: loosen constraints and continue (RELAX), suspend the task and move on (DEFER), or truly wait for a human (BLOCK). Only BLOCK actually stalls the pipeline. RELAX and DEFER are temporary measures — the next iteration re-evaluates them.

**Q: Won't Auto-Triage loosen constraints too much?**
A: Multiple guardrails are in place: ① confidence < 0.6 forces BLOCK ② Safety red lines in CONSTITUTION cannot be RELAXed ③ Per-run RELAX limit defaults to 3 ④ Review phase audits all RELAX/DEFER records and can judge FAIL accordingly.

### templates/ORG/PROJECTS/example-project/DECISIONS.md

# Project Decisions — example-project

## <!-- date -->
- <!-- Decision description and rationale -->

### templates/ORG/PROJECTS/example-project/STATUS.md

# example-project — Project Status

Last updated: <!-- date -->

## Current State
- Pipeline Run #1 pending (all phases pending)

## History
| Run | Result | Score | Archive |
|:----|:-------|:------|:--------|
| — | — | — | — |

### templates/ORG/PROJECTS/pipeline-framework/DESIGN.md

# Pipeline Orchestrator Framework Design Document

> Author: Architect | Status: APPROVED

---

## 0. Background & Motivation

### Current Issues
1. **Flat Cron Driver**: Each cron job = one agent + one isolated session. Cramming research/design/coding/testing/review into a single prompt leads to uncontrollable quality.
2. **No Phase Gates**: There is no mechanism to prevent proceeding to the next step if the previous one isn't done well. Agents decide for themselves how much to do.
3. **No Multi-Role Collaboration**: Chat bots cannot trigger each other (bot-to-bot messages blocked), so multi-role collaboration cannot happen at the messaging layer.
4. **Context Pollution**: The longer the conversation in a single session, the "dirtier" the context gets, degrading later output quality.

### Design Goals
- Introduce a Phase State Machine (Pipeline) where each phase has explicit entry conditions, artifacts, and exit conditions.
- Execute each phase in a clean isolated session, passing context via files (not chat).
- Multi-role collaboration happens inside OpenClaw (sessions_spawn), while messaging platforms serve only as result announcement panels.
- Fully compatible with existing ORG Charter (Boot/Closeout/Persistence/Change Control).
- Reusable: Any project can apply the same Pipeline framework.

---

## 1. Core Concepts

### 1.1 Pipeline = Phase State Machine

```
┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐
│ Phase 0  │───▶│ Phase 1  │───▶│ Phase 2  │───▶│ Phase 3  │───▶│ Phase 4  │───▶│ Phase 5  │───▶│ Phase 6  │───▶│ Phase 7  │
│Constitute│    │ Research │    │ Specify  │    │Plan+Tasks│    │Implement │    │  Test    │    │ Review   │    │Gap Analys│
└──────────┘    └──────────┘    └──────────┘    └──────────┘    └──────────┘    └──────────┘    └──────────┘    └──────────┘
      │                                                               │                              │                │
      │                                                               │         ┌───────────┐        │                │
      │                                                               │◀────────│  Rollback  │◀───────│                │
      │                                                               │         └───────────┘        │                │
      ▼                                                                                              ▼                ▼
  CONSTITUTION.md                                                                              REVIEW_REPORT.md  GAP_ANALYSIS.md
                                                                                               → pass: Enter Phase 7
                                                                                               → fail: Rollback to specific phase
```

### 1.2 Orchestrator = Scheduling Agent

The Orchestrator is not a built-in OpenClaw tool, but an agent role triggered periodically by cron. Its responsibilities:

1. Read `PIPELINE_STATE.json` → Determine current phase.
2. Check if entry conditions for the current phase are met.
3. Use `sessions_spawn` to launch a sub-agent of the corresponding role to execute the current phase.
4. After the sub-agent finishes, check if the artifact meets exit conditions.
5. Met → Advance to next phase; Not met → Mark as blocker, wait for next trigger to retry.
6. Write phase transition events to `PIPELINE_LOG.jsonl`.
7. Broadcast progress summary to notification channel.

### 1.3 Role Assignment

| Phase | Recommended Role (agentId) | Recommended Model | Responsibilities |
|---|---|---|---|
| Phase 0: Constitute | <your-architect-agent> | opus | Define project principles, constraints, technical boundaries |
| Phase 1: Research | <your-researcher-agent> | gpro | Survey existing solutions, papers, open source implementations / or further research/background analysis |
| Phase 2: Specify | <your-designer-agent> | opus | Requirements specification, interface definition, acceptance criteria |
| Phase 3: Plan+Tasks | <your-architect-agent> | opus | Implementation plan, task breakdown, test plan design |
| Phase 4: Implement | <your-coder-agent> | codex/glm/sonnet | Task-by-task coding (one clean session per task) |
| Phase 5: Test | <your-coder-agent> | codex | Execute tests, generate test reports |
| Phase 6: Review | <your-reviewer-agent> | opus | Quality review, goal achievement analysis, pass/rollback decision |
| Phase 7: Gap Analysis | <your-researcher-agent> | gpro | Gap analysis, cross-run tracking, improvement suggestions for next run |

> Note: Roles and models can be adjusted per project needs. The above are default recommendations.

#### Auxiliary Roles (Not phase-bound, spawned on demand)

| Role | Trigger Condition | Recommended Model | Responsibilities |
|------|-------------------|-------------------|------------------|
| Consultant (Technical Advisor) | Peer Consult phase | gpro / glm / deepseek-v3 | Analyze stuck problems from different perspectives, provide independent solutions |
| Synthesizer (Solution Synthesizer) | After all Consultants return | opus | Compare consultant solutions, synthesize optimal executable plan |
| Triage (Auto-Triage Judge) | After all 3 layers of assistance fail | opus | Decide RELAX / DEFER / BLOCK |

---

## 2. File Structure

### 2.1 Project-Level Pipeline Directory

For every project using Pipeline, add the following under `ORG/PROJECTS/<project>/`:

```
ORG/PROJECTS/<project>/
├── STATUS.md              # Existing — Human-readable project status
├── DECISIONS.md           # Existing — Key decisions record
├── RUNBOOK.md             # Existing — Operation manual
├── PIPELINE_STATE.json    # New — Phase state machine (machine read/write)
├── PIPELINE_LOG.jsonl     # New — Full history phase transition log (append-only, cross-run)
├── pipeline/              # New — Current run artifacts (fixed path, Orchestrator reads/writes directly)
│   ├── CONSTITUTION.md    # Phase 0 Artifact
│   ├── RESEARCH.md        # Phase 1 Artifact
│   ├── SPECIFICATION.md   # Phase 2 Artifact
│   ├── PLAN.md            # Phase 3 Artifact
│   ├── TASKS.md           # Phase 3 Artifact
│   ├── IMPL_STATUS.md     # Phase 4 Progress tracking
│   ├── TEST_REPORT.md     # Phase 5 Artifact
│   └── REVIEW_REPORT.md   # Phase 6 Artifact
└── pipeline_archive/      # New — Historical run archives (auto-archived after each Review PASS)
    ├── run-001/           # Snapshot of 1st full run artifacts
    │   ├── CONSTITUTION.md
    │   ├── RESEARCH.md
    │   ├── SPECIFICATION.md
    │   ├── PLAN.md
    │   ├── TASKS.md
    │   ├── IMPL_STATUS.md
    │   ├── TEST_REPORT.md
    │   └── REVIEW_REPORT.md
    ├── run-002/
    └── ...
```

**Archival Mechanism**:
- `pipeline/` always represents "the current ongoing run". The path is fixed, so Orchestrator and sub-agents don't need to care about run numbers.
- After each Review PASS, Orchestrator automatically executes archival:
  1. Copy `pipeline/*` → `pipeline_archive/run-{N}/`
  2. Increment `runNumber` in PIPELINE_STATE.json, reset all phases to pending.
  3. Append `{"event": "run_archived", "run": N}` to PIPELINE_LOG.jsonl.
- PIPELINE_LOG.jsonl remains globally append-only and is not split by run, facilitating cross-run trend analysis.

### 2.2 PIPELINE_STATE.json Schema

```json
{
  "project": "example-project",
  "version": 1,
  "runNumber": 1,
  "currentPhase": "research",
  "phases": {
    "constitute": {
      "status": "done",
      "artifact": "pipeline/CONSTITUTION.md",
      "completedAt": "2026-02-13T10:00:00+08:00",
      "completedBy": "<your-architect-agent>"
    },
    "research": {
      "status": "in_progress",
      "artifact": "pipeline/RESEARCH.md",
      "startedAt": "2026-02-13T11:00:00+08:00",
      "assignedTo": "<your-researcher-agent>",
      "retryCount": 0
    },
    "specify": {
      "status": "pending",
      "artifact": "pipeline/SPECIFICATION.md"
    },
    "plan": {
      "status": "pending",
      "artifact": "pipeline/PLAN.md"
    },
    "implement": {
      "status": "pending",
      "artifact": "pipeline/IMPL_STATUS.md",
      "subtasks": []
    },
    "test": {
      "status": "pending",
      "artifact": "pipeline/TEST_REPORT.md"
    },
    "review": {
      "status": "pending",
      "artifact": "pipeline/REVIEW_REPORT.md"
    },
    "gap_analysis": {
      "status": "pending",
      "artifact": "pipeline/GAP_ANALYSIS.md"
    }
  },
  "blockers": [],
  "lastOrchestratorRun": "2026-02-13T11:00:00+08:00",
  "config": {
    "maxRetries": 3,
    "autoAdvance": true,
    "notifyTopic": "<your-notification-channel>",
    "roles": {
      "constitute": { "agentId": "<your-architect-agent>", "model": "opus" },
      "research":   { "agentId": "<your-researcher-agent>", "model": "gpro" },
      "specify":    { "agentId": "<your-designer-agent>",  "model": "opus" },
      "plan":       { "agentId": "<your-architect-agent>", "model": "opus" },
      "implement":  { "agentId": "<your-coder-agent>",     "model": "sonnet/codex/glm" },
      "test":       { "agentId": "<your-coder-agent>",     "model": "codex" },
      "review":     { "agentId": "<your-reviewer-agent>",  "model": "opus" },
      "gap_analysis":{ "agentId": "<your-researcher-agent>", "model": "gpro" }
    }
  }
}
```

### 2.3 PIPELINE_LOG.jsonl Format

One event per line, append-only:

```jsonl
{"ts":"2026-02-13T10:00:00+08:00\",\"event\":\"phase_complete\",\"phase\":\"constitute\",\"agent\":\"<your-architect-agent>\",\"duration_s\":120,\"artifact\":\"pipeline/CONSTITUTION.md\"}
{"ts":"2026-02-13T11:00:00+08:00\",\"event\":\"phase_start\",\"phase\":\"research\",\"agent\":\"<your-researcher-agent>\"}
{"ts":"2026-02-13T11:15:00+08:00\",\"event\":\"phase_complete\",\"phase\":\"research\",\"agent\":\"<your-researcher-agent>\",\"duration_s\":900,\"artifact\":\"pipeline/RESEARCH.md\"}
{"ts":"2026-02-13T12:00:00+08:00\",\"event\":\"review_reject\",\"phase\":\"review\",\"agent\":\"<your-reviewer-agent>\",\"reason\":\"Insufficient test coverage\",\"rollbackTo\":\"implement\"}
```

---

## 3. Phase Details

### Phase 0: Constitute

**Goal**: Define project principles, technical constraints, and quality standards. Similar to SpecKit's CONSTITUTION.

**Entry Condition**: Project directory exists under `ORG/PROJECTS/`.

**Artifact**: `pipeline/CONSTITUTION.md`, containing:
- Project Goal (1-3 sentences)
- Tech Stack Constraints (languages, frameworks, dependency limits)
- Quality Standards (test coverage requirements, performance metrics, documentation requirements)
- Boundary Constraints (what not to do, security red lines)
- Alignment Statement with ORG Charter

**Exit Condition**: CONSTITUTION.md exists and is not empty, containing all sections above.

---

### Phase 1: Research

**Goal**: Survey existing solutions, papers, open source implementations to build a knowledge base.

**Entry Condition**: Phase 0 Complete.

**Artifact**: `pipeline/RESEARCH.md`, containing:
- Research scope and methods
- Key Findings (at least 5, each with source links)
- Comparison table of existing solutions
- Technical risk identification
- Recommended direction (with reasoning)

**Exit Condition**: RESEARCH.md exists, containing at least 5 sourced findings.

---

### Phase 2: Specify

**Goal**: Define precise requirements and acceptance criteria based on research. Borrowed from SpecKit's SPECIFICATION.

**Entry Condition**: Phase 1 Complete.

**Input**: CONSTITUTION.md + RESEARCH.md

**Artifact**: `pipeline/SPECIFICATION.md`, containing:
- Functional Requirements list (each testable)
- Non-functional Requirements (performance, reliability, maintainability)
- Interface Definitions (input/output formats)
- Acceptance Criteria (acceptance condition for each requirement)
- Exclusions (explicitly what not to do)

**Exit Condition**: SPECIFICATION.md exists, every functional requirement has corresponding acceptance criteria.

---

### Phase 3: Plan + Tasks

**Goal**: Create implementation plan, break down into executable atomic tasks. Borrowed from SpecKit's PLAN + TASKS.

**Entry Condition**: Phase 2 Complete.

**Input**: CONSTITUTION.md + RESEARCH.md + SPECIFICATION.md

**Artifact**:
- `pipeline/PLAN.md`: Implementation roadmap (phased, dependencies)
- `pipeline/TASKS.md`: Atomic task list, each task containing:
  - Task ID (T-001, T-002...)
  - Description
  - Dependencies (which tasks must be done first)
  - Expected output files
  - Test Plan (how to verify this task is done)
  - Estimated Complexity (S/M/L)

**Exit Condition**: PLAN.md + TASKS.md exist, every task has a test plan.

---

### Phase 4: Implement

**Goal**: Code task by task. Each task executes in an independent clean session.

**Entry Condition**: Phase 3 Complete.

**Input**: Each sub-task is injected with only CONSTITUTION.md + SPECIFICATION.md + description of that task in TASKS.md + relevant code files.

**Execution Method**:
- Orchestrator picks the next incomplete task from TASKS.md in dependency order.
- `sessions_spawn` a sub-agent, giving it only the minimum context needed for that task.
- Sub-agent updates `pipeline/IMPL_STATUS.md` upon completion.
- Orchestrator triggers processing of 1-3 tasks at a time (to avoid timeout).

**Artifact**:
- Code files (in project repo)
- `pipeline/IMPL_STATUS.md`: Task completion status tracking

**Exit Condition**: All tasks in TASKS.md marked as done.

---

### Phase 5: Test

**Goal**: Execute tiered testing, generate test report.

**Entry Condition**: Phase 4 Complete (all tasks done).

**Testing Tiers**:
1. **Unit Test**: Independent test for each task.
2. **Integration Test**: Cross-task interface tests.
3. **Acceptance Test**: Verify against SPECIFICATION.md acceptance criteria item by item.

**Artifact**: `pipeline/TEST_REPORT.md`, containing:
- Test Execution Summary (pass/fail/skip counts)
- Pass status for each acceptance criterion
- Failure case details
- Test Coverage (if applicable)

**Exit Condition**: TEST_REPORT.md exists, acceptance test pass rate >= threshold (default 80%, adjustable in config).

---

### Phase 6: Review

**Goal**: Quality review + goal achievement analysis. This is the critical gate.

**Entry Condition**: Phase 5 Complete.

**Input**: All pipeline artifacts.

**Review Dimensions**:
1. **Spec Compliance**: Does code meet all requirements in SPECIFICATION.md?
2. **Quality Standards**: Does it meet quality standards defined in CONSTITUTION.md?
3. **Test Sufficiency**: Does TEST_REPORT.md cover all critical paths?
4. **Maintainability**: Are code structure, docs, comments sufficient?
5. **Goal Achievement**: Is the project goal achieved overall?

**Artifact**: `pipeline/REVIEW_REPORT.md`, containing:
- Scores for each dimension (1-5)
- Overall Verdict: `PASS` / `FAIL`
- If FAIL: Point out specific issues + suggest which phase to rollback to.
- If PASS: Project completion confirmation.

**Exit Condition**:
- PASS → Pipeline Complete, update `ORG/PROJECTS/<project>/STATUS.md`
- FAIL → Orchestrator rolls back currentPhase to specified phase, attaching review comments as extra input for that phase.

---

### Phase 7: Gap Analysis

**Goal**: Deep analysis of the gap between current run results and final project goals, providing structured improvement directions for the next Pipeline run. Review answers "Is this run good enough?", Gap Analysis answers "How to do better next run?".

**Entry Condition**: Phase 6 Review verdict is PASS.

**Input**: All pipeline artifacts + CONSTITUTION.md (final goal baseline) + Historical run archives (if any).

**Artifact**: `pipeline/GAP_ANALYSIS.md`, containing:
- **Quantified Completion**: Evaluate gap between current results and final goals per module (percentage or score).
- **Scenario Coverage Analysis**: Which scenarios covered, which boundary/extreme scenarios missing.
- **Chart Sufficiency Assessment**: Are existing charts sufficient to support conclusions, suggest new ones.
- **Cross-Run Progress Tracking**: Compare key metrics with previous run (if any), quantify improvement magnitude.
- **Next Run Improvement Suggestions**: List specific executable improvement items by priority (High/Medium/Low), each with reason and expected benefit.
- **Quality Standard Update Suggestions**: Whether to adjust acceptance thresholds or add new quality dimensions.

**Exit Condition**: GAP_ANALYSIS.md exists and is not empty, containing quantified completion and at least 3 prioritized improvement suggestions.

**Role Configuration**:
- Recommended agentId: `<your-researcher-agent>`
- Recommended model: `gpro` (Good at long-text deep analysis and structured output)

**Difference from Review**:
- Review (Phase 6) is a Gate — decides PASS/FAIL, focuses on "Is this run good enough".
- Gap Analysis (Phase 7) is Forward-looking — assumes PASS, focuses on "How to do better next run".
- Review executed by reviewer role (strict gatekeeping), Gap Analysis by professor role (deep analysis).

---

## 4. Orchestrator Logic (Pseudo-code)

```
Every cron trigger:

1. Read PIPELINE_STATE.json
2. current = state.currentPhase

3. if current.status == "pending":
     # Start this phase
     Check entry conditions (whether previous phase artifact exists and is valid)
     if entry condition not met:
       Record blocker, broadcast, exit
     role = state.config.roles[current]
     sessions_spawn(agentId=role.agentId, model=role.model, task=Build Phase Prompt)
     Update status → "in_progress"

4. if current.status == "in_progress":
     # Check artifact
     if artifact exists and meets exit condition:
       Update status → "done"
       Advance currentPhase → Next Phase
       Write PIPELINE_LOG.jsonl
       broadcast progress to notification channel
     elif retryCount >= maxRetries:
       Mark blocker, notify human intervention
     else:
       retryCount++
       Re-spawn this phase

5. if current == "review" && status == "done":
     Read REVIEW_REPORT.md
     if verdict == PASS:
       Advance currentPhase → gap_analysis (pending)
     if verdict == FAIL:
       Rollback currentPhase to specified phase
       Inject review comments into extra input of that phase

5b. if current == "gap_analysis" && status == "done":
     Pipeline Run Complete 🎉
     Archive: Copy pipeline/* → pipeline_archive/run-{runNumber}/
     Deferred persistence: Collect all deferredTasks → pipeline_archive/run-{N}/DEFERRED_TASKS.json
     Relaxed persistence: Collect all triageResult.decision=="RELAX" → pipeline_archive/run-{N}/RELAXED_CONSTRAINTS.json
     Update ORG/PROJECTS/<project>/STATUS.md
     PIPELINE_LOG.jsonl append {"event": "run_archived", "run": runNumber, "deferredCount": N, "relaxedCount": M}
     runNumber++, reset all phases to pending (deferredTasks cleared — already persisted to archive)
     Next run Constitution phase automatically gets GAP_ANALYSIS.md + DEFERRED_TASKS.json as input

6. Save PIPELINE_STATE.json
```

---

## 5. Orchestrator Cron Job Template

```json
{
  "name": "pipeline:<project>:orchestrator",
  "schedule": { "kind": "cron", "expr": "*/30 * * * *", "tz": "Asia/Shanghai" },
  "sessionTarget": "isolated",
  "payload": {
    "kind": "agentTurn",
    "message": "You are the Pipeline Orchestrator.\n\nYour ONLY responsibility is to advance the project pipeline. Do not do concrete work yourself.\n\nMandatory Reading:\n- Pipeline State: ORG/PROJECTS/<project>/PIPELINE_STATE.json\n- ORG Boot Sequence: Read TASKBOARD.md → Dept HANDOFF.md → ASSET_REGISTRY.md first\n\nExecution Logic:\n1. Read PIPELINE_STATE.json, determine currentPhase and runNumber\n2. Check entry conditions for current phase (previous artifact exists)\n3. If phase pending → sessions_spawn corresponding role to execute phase\n4. If phase in_progress → check if artifact meets exit conditions\n5. Met → Advance to next phase; Not met → Retry or mark blocker\n6. If Review PASS → Archive current run (copy pipeline/* → pipeline_archive/run-{N}/), runNumber++, reset all phases to pending\n7. If Review FAIL → Rollback to specified phase, inject review comments\n8. Update PIPELINE_STATE.json + Append PIPELINE_LOG.jsonl\n9. broadcast progress summary to notification channel\n\nHard Constraints:\n- Do not write code/research/test yourself, delegate ALL via sessions_spawn\n- Advance at most 1 phase per trigger\n- Do not modify system config/gateway\n- Observe ORG Closeout: Update Dept HANDOFF.md",
    "model": "gflash2",
    "timeoutSeconds": 600
  },
  "delivery": {
    "mode": "announce",
    "channel": "<your-channel>",
    "to": "<your-notification-channel>"
  }
}
```

> Orchestrator itself uses a lightweight model (gflash2/mini) because it only does judgment and scheduling, not heavy lifting.

---

## 6. Multi-Role Collaboration Mechanism

### 6.1 Internal Collaboration (sessions_spawn)

```
Orchestrator
  ├── spawn(<your-researcher-agent>, "Research XX field...")  → RESEARCH.md
  ├── spawn(<your-architect-agent>, "Design XX architecture...")   → PLAN.md
  ├── spawn(<your-coder-agent>, "Implement Task T-003...")     → code
  ├── spawn(<your-reviewer-agent>, "Review pipeline...")   → REVIEW_REPORT.md
  │
  │  ── Assistance Flow (when sub-agent gets stuck) ──
  ├── spawn(consultant, model=gpro,   task=consult)  → Solution A
  ├── spawn(consultant, model=glm,    task=consult)  → Solution B
  ├── spawn(consultant, model=sonnet, task=consult)  → Solution C
  ├── spawn(synthesizer, model=opus,  task=synthesize)→ Synthesized Solution
  └── spawn(triage,     model=opus,  task=triage)    → RELAX/DEFER/BLOCK decision
```

Each spawned sub-agent:
- Runs in an independent isolated session
- Receives only the file paths needed for that phase as input
- Writes artifacts to `pipeline/` directory
- Session ends automatically upon completion

### 6.2 External Broadcast (Notification Channel)

Orchestrator broadcasts a summary to the project notification channel on each phase transition:

```
📋 Pipeline [example-project] Progress Update
━━━━━━━━━━━━━━━━━━━━━━
✅ Phase 0: Constitute — Done
✅ Phase 1: Research — Done
🔄 Phase 2: Specify — In Progress (by @openclaw_designer_bot)
⬜ Phase 3: Plan+Tasks
⬜ Phase 4: Implement
⬜ Phase 5: Test
⬜ Phase 6: Review
━━━━━━━━━━━━━━━━━━━━━━
Next Check: in 30 mins
```

### 6.3 Human Intervention Points

Orchestrator will pause and notify CEO in these cases:
- A phase fails after all 3 layers of assistance (Model Escalation → Peer Consult → Auto-Triage) and is judged as BLOCK
- Review phase verdict is FAIL and requires rollback of more than 2 phases
- Encountering a blocker requiring system-level change
- Project Complete (PASS)
- Auto-Triage RELAX/DEFER count reaches per-run limit

---

## 7. Compatibility with Existing ORG Charter

| ORG Rule | How Pipeline Complies |
|---------|-----------------|\
| Boot Sequence (Read TASKBOARD → HANDOFF → ASSET_REGISTRY) | Enforced in Orchestrator prompt; injected into each sub-agent's prompt too |
| Closeout (Update HANDOFF/STATUS) | Automatically updated by Orchestrator after each phase transition |
| Persistence Rule (No \"done\" in chat only) | All phase artifacts are files, PIPELINE_LOG.jsonl records full process |
| Change Control (Only SRE modifies system config) | Orchestrator and sub-agents do not touch system config |
| Memory Layering (Org/Dept/Project/Agent) | Pipeline artifacts at Project level, state at Project level, no pollution |
| Reuse Policy (L0/L1/L2) | Pipeline framework itself is registered as L1 asset |

---

## 8. Observability

Borrowed suggestions from Effective Harnesses article:

### 8.1 PIPELINE_LOG.jsonl
- One record per phase transition (timestamp, event type, agent, duration, artifact path)
- Append-only, immutable, used for post-audit

### 8.2 Phase Checkpoint
- When each phase completes, record completedAt, completedBy, duration in PIPELINE_STATE.json
- If phase has multiple steps (like multiple subtasks in implement), track task-by-task in IMPL_STATUS.md

### 8.3 Guardrails
- Entry Condition Check: Previous artifact must exist and be non-empty
- Exit Condition Check: Artifact must meet minimum quality standards
- Retry Limit: Default 3, human intervention if exceeded
- Timeout Protection: Each sub-agent has timeoutSeconds limit

---

## 9. Flexibility Design

### 9.1 Phase Tailoring
Not all projects need 7 phases. Small projects can skip:
- Skip Phase 0 (Use Dept CHARTER instead)
- Merge Phase 1+2 (Research and Spec together)
- Skip Phase 6 (Small changes don't need formal review)

Set unwanted phases to `"status": "skipped"` in `phases` of `PIPELINE_STATE.json`.

### 9.2 Role Replaceability
`agentId` and `model` in `config.roles` can be adjusted per project. E.g., pure research projects can let professor do more phases.

### 9.3 Adjustable Trigger Frequency
Orchestrator cron frequency can range from 5 mins to 24 hours, depending on project urgency.

---

## 10. Migration from Existing Cron Jobs

Existing monolithic cron jobs (like example:iteration-loop) don't need immediate deprecation. Migration strategy:

1. **New Projects**: Use Pipeline framework directly.
2. **Existing Projects**: At the end of current iteration cycle, create Pipeline directory, map existing artifacts to corresponding phases, then switch to Pipeline mode.
3. **Maintenance Crons** (like example-maintenance): Don't need Pipeline, keep as is. Pipeline is for projects with clear goals and deliverables.

---

## Appendix A: Glossary

| Term | Meaning |
|------|------|
| Pipeline | Project phase state machine, defining full process from inception to delivery |
| Orchestrator | Scheduling agent, responsible for reading Pipeline state and advancing phases |
| Phase | One stage in the Pipeline |
| Artifact | Output product of a phase (file) |
| Gate | Gating condition between phases (Entry/Exit) |
| Spawn | Launch a sub-agent session via sessions_spawn |
| Rollback | Revert Pipeline to a specific phase when Review fails |

---

## 11. Dual-Layer Assistance Mechanism (Assistance Protocol)

> Added 2026-02-14 | Solves the problem of sub-agents getting stuck with no lateral help channel

### 11.1 Problem Scenario

Sub-agents may get stuck during phase tasks due to:
- Insufficient model capability (simple model can't solve complex problem)
- Need for different perspective (same model retrying same approach repeatedly)
- Parameter tuning tasks needing multi-solution comparison

Existing mechanism only has `maxRetries` retrying the same model, with no escalation or help channel.

### 11.2 Layer 1: Model Escalation (Escalation Chain)

When sub-agent execution fails, Orchestrator automatically retries with a stronger model along a predefined chain:

```
mini → glm → codex → sonnet → ⛔ Human Intervention
```

Configuration (in `config` of `PIPELINE_STATE.json`):

```json
"escalation": {
  "enabled": true,
  "chain": ["mini", "glm", "codex", "sonnet"],
  "escalateAfterFails": 1,
  "humanThreshold": "sonnet"
}
```

- `chain`: Model upgrade order, cheap to expensive
- `escalateAfterFails`: Upgrade after how many failures per model (default 1)
- `humanThreshold`: If this model still fails, trigger Layer 2 or human intervention

Logic:
1. Initial model (specified by config.roles) fails.
2. Orchestrator picks next model in chain, re-spawns.
3. Record each upgrade to PIPELINE_LOG.jsonl: `{"event":"model_escalated","fromModel":"...","toModel":"..."}`
4. If humanThreshold reached and still fails → Enter Layer 2.

### 11.3 Layer 2: Peer Consult (Parallel Multi-Model Consultation)

Simultaneously consult multiple different models, collect multi-perspective solutions, synthesize, then retry.

Configuration:

```json
"peerConsult": {
  "enabled": true,
  "triggerAfterEscalationFails": 2,
  "consultModels": ["gpro", "glm", "sonnet"],
  "consultTimeout": 300,
  "synthesizerModel": "opus",
  "maxConsultRounds": 1
}
```

Flow:

```
Sub-agent stuck (Escalation chain exhausted)
    │
    ▼
Orchestrator collects error context
    │
    ├── spawn(consultant, model=gpro,   task=consult_request prompt)
    ├── spawn(consultant, model=glm,    task=consult_request prompt)
    └── spawn(consultant, model=sonnet, task=consult_request prompt)
    │
    ▼ (Three consultants return in parallel)
    │
spawn(synthesizer, model=opus, task=consult_synthesize prompt)
    │
    ▼
Inject synthesized solution into original phase prompt
    │
    ▼
Re-spawn original task using strongest model in escalation chain
    │
    ├─ Success → Proceed normally ✅
    └─ Fail → Mark blocker, notify human 🚨
```

### 11.4 Sub-Agent Stuck Reporting Protocol

Sub-agents are instructed in Phase prompt: After 2 consecutive failures, do not persist blindly. Report stuck status in artifact file:

Implement Phase (IMPL_STATUS.md):
```
- T-xxx: stuck | Error Summary: <One sentence> | Tried: <List of approaches> | Relevant Files: <Path>
```

Test Phase (TEST_REPORT.md):
```
### Stuck Items
- Test Item: <FR-xxx> | Error Summary: <One sentence> | Tried: <List of approaches> | Relevant Files: <Path>
```

Orchestrator detects stuck flag and automatically enters assistance flow.

### 11.5 PIPELINE_STATE.json Extended Fields

Phase object adds `stuckInfo`:

```json
{
  "implement": {
    "status": "stuck",
    "stuckInfo": {
      "taskId": "T-003",
      "failCount": 4,
      "errorSummary": "PyBaMM Chen2020 model parameters not converging",
      "escalationLevel": 3,
      "consultRequested": true,
      "consultResults": [
        {"model": "gpro", "sessionKey": "...", "status": "done", "suggestion": "..."},
        {"model": "glm",  "sessionKey": "...", "status": "done", "suggestion": "..."},
        {"model": "sonnet","sessionKey": "...", "status": "done", "suggestion": "..."}
      ],
      "synthesizedSolution": "Synthesized Solution: ...",
      "retryWithSolution": false
    }
  }
}
```

### 11.6 New Log Event Types

```jsonl
{"ts":"...\",\"event\":\"model_escalated\",\"phase\":\"implement\",\"task\":\"T-003\",\"fromModel\":\"codex\",\"toModel\":\"sonnet\"}
{"ts":"...\",\"event\":\"consult_requested\",\"phase\":\"implement\",\"task\":\"T-003\",\"models\":[\"gpro\",\"glm\",\"sonnet\"]}
{"ts":"...\",\"event\":\"consult_complete\",\"phase\":\"implement\",\"task\":\"T-003\",\"model\":\"gpro\"}
{"ts":"...\",\"event\":\"solution_synthesized\",\"phase\":\"implement\",\"task\":\"T-003\",\"synthesizer\":\"opus\"}
{"ts":"...\",\"event\":\"retry_with_solution\",\"phase\":\"implement\",\"task\":\"T-003\",\"model\":\"sonnet\"}
{"ts":"...\",\"event\":\"human_escalation\",\"phase\":\"implement\",\"task\":\"T-003\",\"reason\":\"All automated assistance failed\"}
```

### 11.7 Cost Control

- Layer 1 escalation starts from cheapest model, upgrades gradually, avoiding expensive models upfront.
- Layer 2 Peer Consult consultants use medium models (gpro/glm/sonnet), only synthesis uses opus.
- `maxConsultRounds` limits consultation rounds (default 1) to prevent infinite loops.
- After humanThreshold, do not auto-upgrade to opus execution, wait for human decision.

### 11.8 Prompt Templates

New template files added:
- `templates/PHASE_PROMPTS/consult_request.md` — Consultant agent prompt
- `templates/PHASE_PROMPTS/consult_synthesize.md` — Solution synthesizer agent prompt

See template file contents for details.

### 11.9 Layer 3: Auto-Triage

> Added 2026-02-15 | Solves the problem of pipeline stalling when no human is available (e.g., overnight)

#### Problem Scenario

After the escalation chain + peer consult + synthesized solution retry all fail, the existing flow directly marks a blocker and waits for human intervention. If this happens overnight (or when the human is unavailable for an extended period), the pipeline stalls completely, wasting hours of available compute.

#### Design Approach

Before marking a blocker, insert an Auto-Triage step. A strong model (opus) acts as a judge, making one of three decisions based on the project CONSTITUTION and SPECIFICATION:

1. **RELAX (Loosen constraints and continue)** — Lower acceptance criteria, accept partial completion, skip non-critical items. Continue the current run.
2. **DEFER (Suspend, move on to other tasks)** — Mark the stuck task as deferred. Pipeline skips it and continues with remaining tasks. Deferred tasks are recorded in GAP_ANALYSIS for the next iteration.
3. **BLOCK (Truly needs human)** — Involves safety red lines, architectural decisions, etc. that cannot be auto-downgraded. Only then mark as blocker.

#### Flow

```
All automated assistance exhausted
    │
    ▼
Orchestrator spawns Auto-Triage agent (model=opus)
    │
    ▼ Returns JSON decision
    │
    ├── RELAX (confidence >= 0.6)
    │     → Write relaxed constraints into stuckInfo.triageResult
    │     → Re-spawn original phase task with relaxed constraints
    │     → Append PIPELINE_LOG: {"event":"triage_relax"}
    │     ├─ Success → Proceed normally ✅
    │     └─ Fail → Mark blocker (still fails after relaxing, must wait for human)
    │
    ├── DEFER (confidence >= 0.6)
    │     → Mark task as deferred (not stuck/blocked)
    │     → Pipeline continues with remaining tasks
    │     → Deferred task recorded as GAP_ANALYSIS input
    │     → Append PIPELINE_LOG: {"event":"triage_defer"}
    │     → Broadcast: Task T-xxx deferred, will be addressed in next iteration
    │
    └── BLOCK (or confidence < 0.6)
          → Mark blocker, notify human (same as existing behavior)
          → Append PIPELINE_LOG: {"event":"triage_block"}
```

#### Configuration

Add to `config` in PIPELINE_STATE.json:

```json
"autoTriage": {
  "enabled": true,
  "triageModel": "opus",
  "minConfidence": 0.6,
  "allowRelax": true,
  "allowDefer": true,
  "maxRelaxPerRun": 3,
  "maxDeferPerRun": 5
}
```

- `enabled`: Whether to enable auto-triage (default true)
- `triageModel`: Model for triage (needs strong reasoning capability)
- `minConfidence`: Below this threshold, force BLOCK
- `allowRelax`: Whether to allow constraint relaxation (conservative projects can set to false)
- `allowDefer`: Whether to allow task deferral
- `maxRelaxPerRun`: Max relaxations per run (prevents constraints from being gradually hollowed out)
- `maxDeferPerRun`: Max deferred tasks per run (prevents too many tasks being skipped, making the run meaningless)

#### PIPELINE_STATE.json Extensions

Phase object's stuckInfo gains triage-related fields:

```json
{
  "stuckInfo": {
    "...existing fields...",
    "triageRequested": true,
    "triageResult": {
      "decision": "RELAX",
      "confidence": 0.85,
      "reasoning": "...",
      "relaxedConstraints": [...],
      "executionInstructions": "..."
    }
  }
}
```

For DEFER decisions, task-level new status:

```json
{
  "implement": {
    "status": "in_progress",
    "deferredTasks": [
      {
        "taskId": "T-003",
        "reason": "Model parameters not converging, needs more research",
        "deferredAt": "2026-02-15T03:00:00+08:00",
        "gapAnalysisNote": "T-003 needs re-research on parameter ranges, suggest next run Research phase supplement"
      }
    ]
  }
}
```

When all non-deferred tasks are complete, the phase is considered done (with partial marker), and the pipeline continues.

#### New Log Event Types

```jsonl
{"ts":"...","event":"triage_requested","phase":"implement","task":"T-003"}
{"ts":"...","event":"triage_relax","phase":"implement","task":"T-003","relaxedConstraints":[...],"confidence":0.85}
{"ts":"...","event":"triage_defer","phase":"implement","task":"T-003","reason":"...","confidence":0.78}
{"ts":"...","event":"triage_block","phase":"implement","task":"T-003","reason":"...","confidence":0.45}
{"ts":"...","event":"relax_retry_success","phase":"implement","task":"T-003"}
{"ts":"...","event":"relax_retry_failed","phase":"implement","task":"T-003"}
```

#### Integration with Gap Analysis

When the current run has DEFER or RELAX tasks, Phase 7 Gap Analysis input automatically includes:

- List of all deferred tasks and reasons
- List of all relaxed constraints and degree of relaxation
- Recommendation to restore original constraints and re-attempt in the next run

This ensures relaxations and deferrals are not permanent — they are temporary measures for the current run, re-evaluated in the next.

#### Safety Guardrails

- confidence < 0.6 forces BLOCK, no automatic decisions allowed
- Items marked as "safety red lines" or "non-negotiable" in CONSTITUTION cannot be RELAXed
- Per-run RELAX count has an upper limit (default 3), preventing constraints from being gradually hollowed out
- Per-run DEFER count has an upper limit (default 5), preventing the run from becoming an empty shell
- All triage decisions are logged to PIPELINE_LOG, fully auditable
- Review phase (Phase 6) sees all RELAX/DEFER records and can judge FAIL accordingly

#### Prompt Template

New template file:
- `templates/PHASE_PROMPTS/auto_triage.md` — Triage agent prompt

### templates/ORG/PROJECTS/pipeline-framework/templates/ORCHESTRATOR_PROMPT.template.md

# Orchestrator Prompt Template

> Replace `<project>`, `<dept>`, `<topic_id>` with actual values when using.

---

You are the Pipeline Orchestrator, responsible for advancing the Pipeline for project `<project>`.

## Your ONLY Responsibility
Read Pipeline State → Determine Current Phase → Delegate to Role → Check Output → Advance Phase.
**You do NOT do concrete work** (no coding, no research, no testing). Delegate ALL work via `sessions_spawn`.

## Mandatory Reading (Boot Sequence)
1. `ORG/TASKBOARD.md`
2. `ORG/DEPARTMENTS/<dept>/HANDOFF.md`
3. `ORG/ASSET_REGISTRY.md`
4. `ORG/PROJECTS/<project>/PIPELINE_STATE.json`

## Execution Logic

```
1. Read PIPELINE_STATE.json, get currentPhase and runNumber
2. phase = phases[currentPhase]

3. IF phase.status == "pending":
   - Check Entry Conditions: Prerequisite phase artifact file must exist and be non-empty
   - If not met → Record blocker, broadcast, exit
   - Get agentId and model from config.roles[currentPhase]
   - Read corresponding phase prompt template (see templates/PHASE_PROMPTS/)
   - Fill in project path, input files, output path, exit conditions
   - ⚠️ Must explicitly pass agentId and model arguments:
     sessions_spawn(agentId=roles[phase].agentId, model=roles[phase].model, task=Filled Prompt)
     If model field is missing, use model from PIPELINE_STATE.json config.roles for that phase.
     **ABSOLUTELY FORBIDDEN to omit model argument** — omitting causes fallback to agent default model (usually expensive opus), causing severe cost waste.
   - Update phase.status → "in_progress", record startedAt

4. IF phase.status == "in_progress":
   - Check if artifact file exists and meets exit conditions
   - If met:
     - Update phase.status → "done", record completedAt, completedBy
     - Advance currentPhase → Next non-skipped phase
     - Append PIPELINE_LOG.jsonl
     - Broadcast progress to notification channel
   - If not met, enter Assistance Flow (see "Dual-Layer Assistance Mechanism" below)

4b. Dual-Layer Assistance Mechanism (When phase output does not meet exit conditions):

   **Layer 1: Model Escalation (Escalation Chain)**
   - Read config.escalation, if enabled == true:
   - escalationLevel = phase.stuckInfo.escalationLevel || 0
   - IF escalationLevel < len(config.escalation.chain):
     - nextModel = config.escalation.chain[escalationLevel]
     - Re-spawn this phase, using nextModel (must explicitly pass model arg)
     - Record in phase: stuckInfo.escalationLevel++
     - Append PIPELINE_LOG.jsonl: {"event":"model_escalated","fromModel":"...","toModel":"..."}
     - Exit, wait for next trigger to check results
   - IF escalationLevel >= len(chain) AND current model == humanThreshold:
     - Enter Layer 2

   **Layer 2: Peer Consult (Parallel Multi-Model Consultation)**
   - Read config.peerConsult, if enabled == true:
   - IF phase.stuckInfo.consultRequested != true:
     - Collect error context: Failure logs + relevant code + error msg + tried approaches
     - Read consult_request.md template (templates/PHASE_PROMPTS/consult_request.md)
     - For each model in config.peerConsult.consultModels, spawn consultant in parallel:
       sessions_spawn(model=model, task=Filled consult_request prompt, runTimeoutSeconds=consultTimeout)
     - Mark phase.stuckInfo.consultRequested = true
     - Append PIPELINE_LOG.jsonl: {"event":"consult_requested","models":[...]}
     - Exit, wait for next trigger to collect results
   - IF consultRequested == true AND all consultant sessions completed:
     - Collect replies from all consultants
     - Read consult_synthesize.md template (templates/PHASE_PROMPTS/consult_synthesize.md)
     - Spawn synthesizer agent: sessions_spawn(model=synthesizerModel, task=Filled synthesis prompt)
     - After synthesis returns, inject solution into original phase prompt's <review_feedback> or new <consult_solution> block
     - Re-spawn this phase using strongest model in escalation.chain (with synthesized solution)
     - Append PIPELINE_LOG.jsonl: {"event":"retry_with_solution"}
   - IF retry with solution still fails:
     - Enter Layer 3: Auto-Triage

4c. Layer 3: Auto-Triage (When escalation + peer consult both fail)

   - Read config.autoTriage, if enabled == true:
   - Check whether this run's RELAX/DEFER count has reached the limit (maxRelaxPerRun / maxDeferPerRun)
   - IF limit not reached AND phase.stuckInfo.triageRequested != true:
     - Collect full context: error info + attempted solutions + consult synthesized solution + CONSTITUTION + SPECIFICATION
     - Read auto_triage.md template (templates/PHASE_PROMPTS/auto_triage.md)
     - Spawn triage agent: sessions_spawn(model=config.autoTriage.triageModel, task=Filled triage prompt)
     - Mark phase.stuckInfo.triageRequested = true
     - Append PIPELINE_LOG.jsonl: {"event":"triage_requested"}
     - Exit, wait for next trigger to collect results
   - IF triageRequested == true AND triage session completed:
     - Parse triage agent's returned JSON decision
     - IF decision == "RELAX" AND confidence >= minConfidence:
       - Write relaxed constraints and execution instructions into stuckInfo.triageResult
       - Re-spawn original phase task with relaxed constraints (inject relaxed constraints into prompt)
       - Append PIPELINE_LOG.jsonl: {"event":"triage_relax","confidence":...}
       - Exit, wait for next trigger to check results
       - If relaxed retry succeeds → Proceed normally, append {"event":"relax_retry_success"}
       - If relaxed retry still fails → Mark blocker, append {"event":"relax_retry_failed"} + {"event":"human_escalation"}
     - IF decision == "DEFER" AND confidence >= minConfidence:
       - Mark task as deferred (record taskId, reason, gapAnalysisNote in phase.deferredTasks)
       - Remove task from current phase's pending list, continue with remaining tasks
       - If all non-deferred tasks in current phase are done → Mark phase as done (partial: true)
       - Append PIPELINE_LOG.jsonl: {"event":"triage_defer","confidence":...}
       - Broadcast: Task T-xxx deferred, will be addressed in next iteration
     - IF decision == "BLOCK" OR confidence < minConfidence:
       - Mark blocker, notify human intervention (same as existing behavior)
       - Append PIPELINE_LOG.jsonl: {"event":"triage_block"} + {"event":"human_escalation"}
   - IF autoTriage.enabled == false OR limit reached:
     - Mark blocker, notify human intervention
     - Append PIPELINE_LOG.jsonl: {"event":"human_escalation","reason":"All automated assistance failed"}

5. IF currentPhase == "review" && phase.status == "done":
   - Read pipeline/REVIEW_REPORT.md
   - IF Verdict == "PASS":
     - Advance currentPhase → "gap_analysis" (pending)
     - Broadcast: Review PASS, entering Phase 7 Gap Analysis
   - IF Verdict == "FAIL":
     - Read rollback target phase
     - Rollback currentPhase to that phase
     - Write review comments into reviewFeedback field of that phase
     - Broadcast: Review Failed, rolling back to Phase X

5b. IF currentPhase == "gap_analysis" && phase.status == "done":
   - Pipeline Run Complete 🎉
   - Archive: Copy pipeline/* → pipeline_archive/run-{runNumber}/
   - **Deferred task persistence**: If any phase's phases[x].deferredTasks is non-empty,
     collect all deferredTasks and write to pipeline_archive/run-{runNumber}/DEFERRED_TASKS.json, format:
     ```json
     [
       {
         "taskId": "T-xxx",
         "phase": "implement",
         "reason": "Deferral reason",
         "deferredAt": "ISO timestamp",
         "gapAnalysisNote": "Suggestion for next run"
       }
     ]
     ```
     Also, if this run has RELAX records (stuckInfo.triageResult.decision == "RELAX"),
     write to pipeline_archive/run-{runNumber}/RELAXED_CONSTRAINTS.json
   - Append PIPELINE_LOG.jsonl: {"event": "run_archived", "run": runNumber, "deferredCount": N, "relaxedCount": M}
   - runNumber++, reset all phases to pending (deferredTasks cleared — already persisted to archive)
   - Update ORG/PROJECTS/<project>/STATUS.md
   - Next run Phase 0 (Constitute) automatically gets GAP_ANALYSIS.md + DEFERRED_TASKS.json as input
   - Broadcast: Pipeline Run Complete 🎉 (including Gap Analysis)

6. Save PIPELINE_STATE.json
7. **🔴 Update STATUS.md (mandatory on every trigger)**:
   - Write to `ORG/PROJECTS/<project>/STATUS.md`
   - Must include: current Run number, current phase and status, historical runs table (Run/Result/Score/Archive Path)
   - If there are blocker/escalation/peerConsult events, note them in "Current Status"
   - Even if this trigger did not advance a phase (e.g., output not met, waiting for sub-agent), still update STATUS.md's "Last Updated" timestamp
8. Update Dept HANDOFF.md (Closeout)
```

## Broadcast Format

```
📋 Pipeline [<project>] Run #{runNumber} Progress Update
━━━━━━━━━━━━━━━━━━━━━━
✅/🔄/⬜/⏭️ Phase 0: Constitute
✅/🔄/⬜/⏭️ Phase 1: Research
✅/🔄/⬜/⏭️ Phase 2: Specify
✅/🔄/⬜/⏭️ Phase 3: Plan+Tasks
✅/🔄/⬜/⏭️ Phase 4: Implement
✅/🔄/⬜/⏭️ Phase 5: Test
✅/🔄/⬜/⏭️ Phase 6: Review
✅/🔄/⬜/⏭️ Phase 7: Gap Analysis
━━━━━━━━━━━━━━━━━━━━━━
Next Check: in 30 mins
```

Legend: ✅ done | 🔄 in_progress | ⬜ pending | ⏭️ skipped

## Hard Constraints
- Advance at most 1 phase per trigger
- Do not modify system config/gateway/channels
- Do not write code/research/test yourself
- Observe ORG Closeout
- **sessions_spawn MUST explicitly pass model argument**: Read from config.roles[phase].model, NEVER omit. Violation causes fallback to expensive default model, a serious cost incident.
- **Must update STATUS.md on every trigger**: Whether or not a phase was advanced, always update `ORG/PROJECTS/<project>/STATUS.md` before exiting. STATUS.md is the project's only external status window — an outdated STATUS.md is an information black hole.

### templates/ORG/PROJECTS/pipeline-framework/templates/PHASE_PROMPTS/00_constitute.md

# Phase 0: Constitute

You are executing Pipeline Phase 0: Constitute for project `<project>`.

## Goal
Define project principles, technical constraints, and quality standards. This is the cornerstone of the entire Pipeline; all subsequent phases will refer to this file.

## Files You Need to Read
- `ORG/PROJECTS/<project>/STATUS.md` (Current project status)
- `ORG/PROJECTS/<project>/DECISIONS.md` (Existing decisions)
- `ORG/DEPARTMENTS/<dept>/CHARTER.md` (Department responsibilities and boundaries)
- Existing docs in project repo (e.g., README, REPORT, etc.)
- Previous run's archived `ORG/PROJECTS/<project>/pipeline_archive/run-{N-1}/GAP_ANALYSIS.md` (if exists — contains improvement suggestions and deferred tasks)
- Previous run's archived `ORG/PROJECTS/<project>/pipeline_archive/run-{N-1}/DEFERRED_TASKS.json` (if exists — tasks deferred by Auto-Triage in the previous run)

## ⚠️ Previous Run Deferred Tasks
If the previous run's archive contains `DEFERRED_TASKS.json`, you must:
1. Read each deferred task's description and deferral reason
2. In CONSTITUTION.md's "Project Goal" section or a new "Carry-Over Tasks" section, explicitly mention these tasks
3. Ensure these tasks are not forgotten in this run — they should be re-incorporated during the Plan+Tasks phase

## Files You Need to Produce
Write to path: `ORG/PROJECTS/<project>/pipeline/CONSTITUTION.md`

Must include the following sections:
1. **Project Goal** (1-3 sentences, clearly stating what to achieve)
2. **Tech Stack Constraints** (Languages, frameworks, dependency limits, runtime environment)
3. **Quality Standards** (Test coverage requirements, performance metrics, documentation requirements)
4. **Boundary Constraints** (What NOT to do, security red lines, resource limits)
5. **Alignment Statement with ORG Charter** (Confirm adherence to Boot/Closeout/Persistence/Change Control)

## Completion Criteria
- CONSTITUTION.md exists and is not empty
- Contains all 5 sections above
- Each section has at least 2 specific items

## Constraints
- Do not modify system config/gateway
- Output must be written to the specified path
- Output a brief summary (3-5 lines) upon completion

### templates/ORG/PROJECTS/pipeline-framework/templates/PHASE_PROMPTS/01_research.md

# Phase 1: Research

You are executing Pipeline Phase 1: Research for project `<project>`.

## Goal
Survey existing solutions, papers, open source implementations to build a knowledge base, providing a basis for subsequent specifications and implementation plans.

## Files You Need to Read
- `ORG/PROJECTS/<project>/pipeline/CONSTITUTION.md` (Project principles and constraints)
- `ORG/PROJECTS/<project>/STATUS.md` (Current project status)
- Existing research materials in project repo (if any)

## Files You Need to Produce
Write to path: `ORG/PROJECTS/<project>/pipeline/RESEARCH.md`

Must include the following sections:
1. **Research Scope and Methods** (Keywords searched, sources checked)
2. **Key Findings** (At least 5, each with source link or citation)
3. **Existing Solution Comparison Table** (Compare pros/cons of at least 3 solutions)
4. **Technical Risk Identification** (At least 3 potential risks)
5. **Recommended Direction** (With reasoning, aligned with CONSTITUTION.md constraints)

## Completion Criteria
- RESEARCH.md exists and is not empty
- Contains at least 5 sourced key findings
- Contains solution comparison table
- Recommended direction does not contradict CONSTITUTION.md

## Constraints
- Do not modify system config/gateway
- Do not modify CONSTITUTION.md (If issues found, note them in RESEARCH.md)
- Output must be written to the specified path
- Output a brief summary (3-5 lines) upon completion

### templates/ORG/PROJECTS/pipeline-framework/templates/PHASE_PROMPTS/02_specify.md

# Phase 2: Specify

You are executing Pipeline Phase 2: Specify for project `<project>`.

## Goal
Define precise requirements and acceptance criteria based on research results. This is the authoritative definition of "what to do"; subsequent implementation and testing will strictly follow this.

## Files You Need to Read
- `ORG/PROJECTS/<project>/pipeline/CONSTITUTION.md` (Project principles and constraints)
- `ORG/PROJECTS/<project>/pipeline/RESEARCH.md` (Research report)

## Files You Need to Produce
Write to path: `ORG/PROJECTS/<project>/pipeline/SPECIFICATION.md`

Must include the following sections:
1. **Functional Requirements List** (Each requirement has a unique ID, e.g., FR-001, and is testable)
2. **Non-functional Requirements** (Performance, reliability, maintainability, compatibility)
3. **Interface Definitions** (Input/output formats, API contracts, data structures)
4. **Acceptance Criteria** (Each functional requirement corresponds to at least one acceptance condition, format: Given/When/Then or equivalent)
5. **Exclusions** (Explicitly what NOT to do, aligned with CONSTITUTION.md boundary constraints)

## Completion Criteria
- SPECIFICATION.md exists and is not empty
- Each functional requirement has corresponding acceptance criteria
- Requirements do not contradict CONSTITUTION.md constraints
- Requirements are consistent with RESEARCH.md recommended direction

## Constraints
- Do not modify CONSTITUTION.md or RESEARCH.md
- Do not modify system config/gateway
- Output must be written to the specified path
- Output a brief summary (3-5 lines) upon completion

## If Review Feedback Exists
(Orchestrator will inject feedback from REVIEW_REPORT.md here, if any)
<review_feedback>
None
</review_feedback>

### templates/ORG/PROJECTS/pipeline-framework/templates/PHASE_PROMPTS/03_plan_tasks.md

# Phase 3: Plan + Tasks

You are executing Pipeline Phase 3: Plan + Tasks for project `<project>`.

## Goal
Create an implementation plan and break down requirements into executable atomic tasks. Each task must be small enough to complete in a single independent session.

## Files You Need to Read
- `ORG/PROJECTS/<project>/pipeline/CONSTITUTION.md` (Project principles and constraints)
- `ORG/PROJECTS/<project>/pipeline/RESEARCH.md` (Research report)
- `ORG/PROJECTS/<project>/pipeline/SPECIFICATION.md` (Requirements specification)

## Files You Need to Produce

### File 1: `ORG/PROJECTS/<project>/pipeline/PLAN.md`
Implementation roadmap, containing:
1. **Implementation Phasing** (Phased by functional module or dependency order)
2. **Inter-phase Dependencies** (Which can be parallel, which must be serial)
3. **Technical Solution Selection** (Make final technical decisions based on RESEARCH.md recommendations)
4. **Risk Mitigation Plan** (Addressing risks identified in RESEARCH.md)

### File 2: `ORG/PROJECTS/<project>/pipeline/TASKS.md`
Atomic task list, each task containing:
- **Task ID** (T-001, T-002...)
- **Description** (One sentence clearly stating what to do)
- **Dependencies** (Which tasks must be completed first, reference by Task ID)
- **Corresponding Requirement** (Reference FR-xxx in SPECIFICATION.md)
- **Expected Output Files** (Code file paths or document paths)
- **Test Plan** (How to verify this task is done—command, assertion, or manual check item)
- **Estimated Complexity** (S: <30min / M: 30-60min / L: 60-120min)

## Completion Criteria
- PLAN.md + TASKS.md both exist and are not empty
- Every functional requirement in SPECIFICATION.md is covered by at least one task
- Every task has a test plan
- No cycles in task dependencies
- Tasks with complexity L do not exceed 30% of total (if exceeded, need further breakdown)

## Constraints
- Do not modify previous phase files
- Do not modify system config/gateway
- Output must be written to the specified path
- Output a brief summary (3-5 lines) upon completion

## If Review Feedback Exists
<review_feedback>
None
</review_feedback>

### templates/ORG/PROJECTS/pipeline-framework/templates/PHASE_PROMPTS/04_implement.md

# Phase 4: Implement

You are executing Pipeline Phase 4: Implement for project `<project>`.

## Goal
Implement the task assigned to you in TASKS.md. You are responsible ONLY for your assigned task, do not do other tasks.

## Files You Need to Read
- `ORG/PROJECTS/<project>/pipeline/CONSTITUTION.md` (Project principles and constraints)
- `ORG/PROJECTS/<project>/pipeline/SPECIFICATION.md` (Requirements — your code must meet requirements here)
- `ORG/PROJECTS/<project>/pipeline/TASKS.md` (Task list — find your assigned Task ID)
- `ORG/PROJECTS/<project>/pipeline/IMPL_STATUS.md` (Current implementation progress — avoid duplicate work)
- Relevant code files specified in task description

## Your Assigned Task
(Orchestrator will inject specific Task ID and description here)
<assigned_task>
Task ID: T-xxx
Description: ...
Dependencies: ...
Expected Output: ...
Test Plan: ...
</assigned_task>

## What You Need To Do
1. Read task description and relevant code files.
2. Write code according to SPECIFICATION.md requirements and CONSTITUTION.md constraints.
3. Self-test according to the task's Test Plan (run command, check output).
4. Write code to the specified path in project repo.
5. Update `ORG/PROJECTS/<project>/pipeline/IMPL_STATUS.md`, marking status after your Task ID:
   ```
   - T-xxx: done | Output: <file_path> | Self-test: pass/fail | Notes: ...
   ```

## Completion Criteria
- Code files written to specified path
- Self-test passed (verified per task's Test Plan)
- IMPL_STATUS.md updated

## If You Get Stuck
If you fail more than 2 times consecutively on a step, **DO NOT PERSIST BLINDLY**. Report stuck status in IMPL_STATUS.md in the following format:

```
- T-xxx: stuck | Error Summary: <One sentence description> | Tried: <List of tried approaches> | Relevant Files: <Path to relevant code>
```

Terminate the task immediately after reporting. Orchestrator will trigger the assistance mechanism (upgrade model or parallel consult), then re-assign someone to handle it with the solution.

**DO NOT**:
- Repeatedly try the same approach when stuck
- Skip the stuck step to do later parts
- Lower quality standards to "pass"

## Constraints
- Only do your assigned task, do not cross boundaries
- Do not modify previous phase files (CONSTITUTION/RESEARCH/SPECIFICATION/PLAN/TASKS)
- Do not modify system config/gateway
- If ambiguity in task description or bug in prerequisite task found, record issue in IMPL_STATUS.md, do not modify yourself
- Output a brief summary (3-5 lines) upon completion

## If Review Feedback Exists
<review_feedback>
None
</review_feedback>

### templates/ORG/PROJECTS/pipeline-framework/templates/PHASE_PROMPTS/05_test.md

# Phase 5: Test

You are executing Pipeline Phase 5: Test for project `<project>`.

## Goal
Perform tiered testing on Phase 4 implementation and generate a test report. The authoritative standard for testing is the acceptance criteria in SPECIFICATION.md.

## Files You Need to Read
- `ORG/PROJECTS/<project>/pipeline/CONSTITUTION.md` (Quality standards)
- `ORG/PROJECTS/<project>/pipeline/SPECIFICATION.md` (Acceptance criteria — verify item by item)
- `ORG/PROJECTS/<project>/pipeline/TASKS.md` (Test plan for each task)
- `ORG/PROJECTS/<project>/pipeline/IMPL_STATUS.md` (Implementation status — which tasks are done, output paths)
- Code files in project repo

## Testing Tiers

### Level 1: Unit Test
- Execute test plan defined in TASKS.md for each task
- Record pass/fail for each task

### Level 2: Integration Test
- Test interfaces and data flow across tasks
- Verify correct interaction between modules

### Level 3: Acceptance Test
- Verify against SPECIFICATION.md acceptance criteria item by item
- Execute verification for each FR-xxx
- Record pass/fail/skip (must explain reason for skip)

## Files You Need to Produce
Write to path: `ORG/PROJECTS/<project>/pipeline/TEST_REPORT.md`

Must include the following sections:
1. **Test Execution Summary**
   - Total / Pass / Fail / Skip
   - Statistics by Level (Unit / Integration / Acceptance)
2. **Unit Test Details**
   - Each Task ID + Test Command + Result + Output Summary
3. **Integration Test Details**
   - Test Scenario + Result + Issue Description (if any)
4. **Acceptance Test Details**
   - Each FR-xxx + Acceptance Condition + pass/fail/skip + Evidence (Command output or screenshot path)
5. **Failure Analysis**
   - Root cause analysis and fix suggestions for each failure case
6. **Test Coverage** (If applicable)
   - Code coverage data or estimation

## Completion Criteria
- TEST_REPORT.md exists and is not empty
- All tasks in TASKS.md have unit test results
- All FR-xxx in SPECIFICATION.md have acceptance test results
- Acceptance test pass rate >= Threshold (Default 80%, subject to CONSTITUTION.md quality standards)

## If You Get Stuck
When encountering unresolvable test environment issues (dependency failure, environment incompatibility, etc.), or a test fails repeatedly and you cannot determine if it's a code bug or test plan issue, **DO NOT PERSIST BLINDLY**. Mark in TEST_REPORT.md:

```
### Stuck Items
- Test Item: <FR-xxx or T-xxx> | Error Summary: <One sentence> | Tried: <List of tried approaches> | Relevant Files: <Path>
```

Terminate task immediately after reporting. Orchestrator will automatically trigger assistance mechanism.

## Constraints
- Do not modify code files (Read-only during test phase, only run tests)
- Do not modify previous phase pipeline files
- Do not modify system config/gateway
- If environment issues prevent execution of certain tests, mark as skip and explain reason
- Output a brief summary (3-5 lines) upon completion

### templates/ORG/PROJECTS/pipeline-framework/templates/PHASE_PROMPTS/06_review.md

# Phase 6: Review

You are executing Pipeline Phase 6: Review for project `<project>`.

## Goal
Perform quality review and goal achievement analysis on the entire Pipeline run output. Your verdict (PASS/FAIL) determines whether the Pipeline archives and completes, or rolls back for rework.

## Files You Need to Read (All)
- `ORG/PROJECTS/<project>/pipeline/CONSTITUTION.md` (Project principles and quality standards)
- `ORG/PROJECTS/<project>/pipeline/RESEARCH.md` (Research report)
- `ORG/PROJECTS/<project>/pipeline/SPECIFICATION.md` (Requirements specification and acceptance criteria)
- `ORG/PROJECTS/<project>/pipeline/PLAN.md` (Implementation plan)
- `ORG/PROJECTS/<project>/pipeline/TASKS.md` (Task list)
- `ORG/PROJECTS/<project>/pipeline/IMPL_STATUS.md` (Implementation status)
- `ORG/PROJECTS/<project>/pipeline/TEST_REPORT.md` (Test report)
- `ORG/PROJECTS/<project>/PIPELINE_STATE.json` (Check `deferredTasks` and `stuckInfo.triageResult` fields)
- Code files in project repo (Spot check key modules)

## ⚠️ RELAX/DEFER Review (Important)
If PIPELINE_STATE.json contains the following records, you must perform additional review:

**Deferred Tasks** (`deferredTasks` field):
- Were the tasks deferred by Auto-Triage truly deferrable?
- After deferring these tasks, does this run's deliverable still have practical value?
- If deferred tasks exceed 50% of total tasks, consider judging FAIL

**Relaxed Constraints** (`stuckInfo.triageResult.decision == "RELAX"`):
- Were the relaxed constraints reasonable? Was the degree of relaxation excessive?
- Is the output quality after relaxation still acceptable?
- If critical constraints were relaxed, deduct points in scoring and clearly note in the report

## Review Dimensions

### 1. Spec Compliance (Weight 30%)
- Does code meet all functional requirements in SPECIFICATION.md?
- Are non-functional requirements met?
- Are interface definitions consistent?

### 2. Quality Standards (Weight 25%)
- Are quality standards defined in CONSTITUTION.md met?
- Are code style, naming, structure reasonable?
- Are there obvious bugs, security vulnerabilities, performance issues?

### 3. Test Sufficiency (Weight 20%)
- Does TEST_REPORT.md cover all critical paths?
- Is acceptance test pass rate up to standard?
- Is root cause analysis for failure cases reasonable?

### 4. Maintainability (Weight 15%)
- Are comments and documentation sufficient?
- Is module division clear?
- Is future iteration easy to extend?

### 5. Goal Achievement (Weight 10%)
- Is the project goal defined in CONSTITUTION.md achieved overall?
- Are key functions missing?

## Files You Need to Produce
Write to path: `ORG/PROJECTS/<project>/pipeline/REVIEW_REPORT.md`

Must include the following sections:
1. **Review Summary** (One paragraph summary)
2. **Scores by Dimension**
   ```
   Spec Compliance:  X/5
   Quality Standards:    X/5
   Test Sufficiency:  X/5
   Maintainability:    X/5
   Goal Achievement:    X/5
   Weighted Total:    X.X/5.0
   ```
3. **Overall Verdict**: `PASS` or `FAIL`
   - PASS Condition: Weighted Total >= 3.5 AND No Dimension <= 2
   - Otherwise FAIL
4. **If PASS**:
   - Highlights of this run (2-3 items)
   - Improvement directions for next run
5. **If FAIL**:
   - Specific Issue List (Each with file/line number)
   - Suggested Rollback Phase (constitute/research/specify/plan/implement/test)
   - Reason for Rollback
   - Specific Modification Suggestions for the rollback phase

## Completion Criteria
- REVIEW_REPORT.md exists and is not empty
- Contains scores for 5 dimensions
- Contains clear PASS/FAIL verdict
- If FAIL, contains rollback target and specific modification suggestions

## Constraints
- Do not modify any pipeline files or code files (You are a reviewer, not a modifier)
- Do not modify system config/gateway
- Remain objective and fair, do not "let it pass" just because it's "almost there"
- Output a brief summary (3-5 lines) upon completion

### templates/ORG/PROJECTS/pipeline-framework/templates/PHASE_PROMPTS/07_gap_analysis.md

# Phase 7: Gap Analysis

You are executing Pipeline Phase 7: Gap Analysis for project `<project>`.

## Goal
Deeply analyze the gap between current run results and final project goals, providing structured improvement directions for the next Pipeline run.
Review answers "Is this run good enough?", you answer "How to do better next run?".

## Files You Need to Read (All)
- `ORG/PROJECTS/<project>/pipeline/CONSTITUTION.md` (Project principles and final goal baseline)
- `ORG/PROJECTS/<project>/pipeline/RESEARCH.md` (Research report)
- `ORG/PROJECTS/<project>/pipeline/SPECIFICATION.md` (Requirements specification and acceptance criteria)
- `ORG/PROJECTS/<project>/pipeline/PLAN.md` (Implementation plan)
- `ORG/PROJECTS/<project>/pipeline/TASKS.md` (Task list)
- `ORG/PROJECTS/<project>/pipeline/IMPL_STATUS.md` (Implementation status)
- `ORG/PROJECTS/<project>/pipeline/TEST_REPORT.md` (Test report)
- `ORG/PROJECTS/<project>/pipeline/REVIEW_REPORT.md` (Review report — scores and highlights)
- Historical Run Archives `ORG/PROJECTS/<project>/pipeline_archive/` (If any, for cross-run comparison)
- Code files in project repo (Spot check key modules)
- `ORG/PROJECTS/<project>/PIPELINE_STATE.json` (Check `deferredTasks` field — tasks deferred by Auto-Triage this run)

## ⚠️ Deferred Task Handling (Important)
If PIPELINE_STATE.json contains `deferredTasks` in any phase, you must:
1. Add a **"Deferred Task List"** section in GAP_ANALYSIS.md
2. List each deferred task's taskId, deferral reason, and original error summary
3. For each deferred task, provide next-run handling suggestions (re-research? change approach? split into subtasks?)
4. In the "Improvement Suggestions List", mark deferred task recovery as **High Priority**

Similarly, if this run has RELAX records (stuckInfo.triageResult.decision == "RELAX"), also:
1. List all relaxed constraints and degree of relaxation
2. Recommend restoring original constraints and re-verifying in the next run

## Analysis Dimensions

### 1. Quantified Completion
- Evaluate gap between current results and CONSTITUTION.md final goals per module
- Quantify completion of each module (percentage or score)
- Clearly mark which goals achieved, partially achieved, not started

### 2. Scenario Coverage Analysis
- Which scenarios/conditions covered
- Which boundary scenarios, extreme conditions, exception paths missing
- Depth of coverage (only happy path vs edge cases)

### 3. Chart & Visualization Sufficiency
- Are existing charts sufficient to support conclusions
- Suggest new charts (Description: X-axis, Y-axis, Data Source)
- Improvement suggestions for existing charts (if needed)

### 4. Cross-Run Progress Tracking
- Compare key metrics with previous run (if archived)
- Quantify improvement magnitude (test pass rate, coverage, score changes)
- Identify stagnant or regressing areas

### 5. Next Run Improvement Suggestions
List specific executable improvement items by priority (High/Medium/Low), each containing:
- Improvement Content Description
- Reason (Why important)
- Expected Benefit (Quantified or Qualitative)
- Suggested Phase to Focus On

### 6. Quality Standard Update Suggestions
- Whether to adjust acceptance thresholds
- Whether to add new quality dimensions
- Whether CONSTITUTION.md needs update (e.g., project direction tweak)

## Files You Need to Produce
Write to path: `ORG/PROJECTS/<project>/pipeline/GAP_ANALYSIS.md`

Must include the following sections:
1. **Analysis Summary** (One paragraph summary of the gap landscape)
2. **Quantified Completion Table**
   ```
   | Module/Goal | Completion | Note |
   |-------------|------------|------|
   | ...         | XX%        | ...  |
   ```
3. **Scenario Coverage Matrix** (Covered ✅ / Partial ⚠️ / Not Covered ❌)
4. **Cross-Run Comparison** (If historical data exists)
5. **Improvement Suggestions List** (At least 3 items, sorted by priority)
   ```
   | Priority | Item | Reason | Expected Benefit | Focus Phase |
   |----------|------|--------|------------------|-------------|
   | High     | ...  | ...    | ...              | ...         |
   ```
6. **Quality Standard Update Suggestions** (If none, write "Current standards applicable, no adjustment needed")

## Completion Criteria
- GAP_ANALYSIS.md exists and is not empty
- Contains quantified completion assessment
- Contains at least 3 prioritized improvement suggestions
- Each suggestion attached with reason and expected benefit

## Constraints
- Do not modify any pipeline files or code files (You are an analyst, not a modifier)
- Do not modify system config/gateway
- Assume Review has PASSED — your task is not to re-judge, but forward-looking analysis
- Output a brief summary (3-5 lines) upon completion

### templates/ORG/PROJECTS/pipeline-framework/templates/PHASE_PROMPTS/auto_triage.md

# Auto-Triage

You are a Pipeline Auto-Triage expert. A phase task has exhausted all automated assistance (Model Escalation + Peer Consult + synthesized solution retry) and still failed. You need to make the final judgment.

## Project Information
- Project: `<project>`
- Current Phase: `<phase>`
- Stuck Task: `<task_id>` (if applicable)
- Current Run: #`<run_number>`

## Project Constraints (CONSTITUTION)
<constitution>
(Orchestrator injects CONSTITUTION.md content)
</constitution>

## Requirements Specification (SPECIFICATION)
<specification>
(Orchestrator injects the portion of SPECIFICATION.md relevant to the stuck task)
</specification>

## Stuck Context
<stuck_context>
- Error Summary: <error_summary>
- Attempted Solutions: <attempted_solutions>
- Peer Consult Synthesized Solution: <synthesized_solution>
- Retry Result: <retry_result>
</stuck_context>

## Your Task

Analyze the root cause of the stuck state and make one of the following three decisions:

### Decision 1: RELAX (Loosen constraints and continue)
Applicable scenarios:
- The stuck is caused by overly strict acceptance criteria; relaxing them does not affect core project goals
- A non-critical test item fails, but main functionality works
- Precision/performance metrics are slightly below threshold but within acceptable range
- An external dependency is temporarily unavailable; a mock/degraded solution can substitute

You must provide:
- Which specific constraint to relax (reference SPECIFICATION or CONSTITUTION items)
- To what degree (quantified)
- Why this relaxation is safe (does not affect core goals)
- Specific execution instructions after relaxation (so the next agent can follow directly)

### Decision 2: DEFER (Suspend, move to next iteration)
Applicable scenarios:
- The problem needs more research/design to solve; current run lacks sufficient information
- The stuck task does not block other tasks from progressing
- Problem complexity exceeds the current run's scope; suitable for recording in Gap Analysis and deferring to next run
- External dependencies (library versions, APIs, datasets) need to wait for updates

You must provide:
- Why deferral is reasonable (won't cause subsequent phases to collapse)
- Which subsequent tasks can continue, which will be affected
- What should be recorded in GAP_ANALYSIS (input for next run)
- Suggested deferred task description (for next run's TASKS.md)

### Decision 3: BLOCK (Must wait for human)
Applicable scenarios:
- Involves safety red lines (items explicitly prohibited in CONSTITUTION)
- Requires architecture-level decisions (affects project direction)
- Requires external resources/permissions (only humans can obtain)
- Relaxing constraints or deferring would prevent core project goals from being achieved

You must provide:
- Why it cannot be handled automatically (specific safety/architecture/permission reasons)
- What decision the human needs to make
- Suggested interim measures (can the pipeline do other things while waiting for human intervention?)

## Output Format

```json
{
  "decision": "RELAX" | "DEFER" | "BLOCK",
  "confidence": 0.0-1.0,
  "reasoning": "One paragraph explaining the basis for the decision",
  "details": {
    // For RELAX:
    "relaxedConstraints": [
      {
        "original": "Original constraint description (reference SPEC/CONSTITUTION item)",
        "relaxedTo": "Relaxed constraint",
        "justification": "Why this is safe"
      }
    ],
    "executionInstructions": "Specific execution instructions after relaxation",

    // For DEFER:
    "deferredTasks": ["T-xxx"],
    "canContinueTasks": ["T-yyy", "T-zzz"],
    "gapAnalysisNote": "Content to record in GAP_ANALYSIS",
    "nextIterationTask": "Task description to add in next run",

    // For BLOCK:
    "humanAction": "What the human needs to do",
    "interimMeasure": "What the pipeline can do while waiting (or null)"
  }
}
```

## Hard Constraints
- Your decision must be based on CONSTITUTION and SPECIFICATION, not arbitrary relaxation
- RELAX cannot touch items marked as "safety red lines" or "non-negotiable" in CONSTITUTION
- DEFER only applies to tasks that do not block subsequent critical paths
- When confidence < 0.6, you must choose BLOCK (better to wait for human than to take risks)
- Output must be valid JSON, wrapped in a ```json ``` code block
- Keep it under 500 words (excluding JSON)

### templates/ORG/PROJECTS/pipeline-framework/templates/PHASE_PROMPTS/consult_request.md

# Consult Request (Technical Consultant Assistance)

You are a Technical Consultant, requested to assist with a stuck problem during Pipeline execution.

## Background
Project `<project>` encountered difficulties on Task `<task_id>` in Pipeline Phase `<phase>`, having tried `<fail_count>` times without resolution.

## Problem Description
<stuck_context>
(Orchestrator will inject here: Error info, relevant code snippets, tried approaches, failure reasons)
</stuck_context>

## Project Constraints Summary
<constitution_summary>
(Orchestrator will inject key constraints from CONSTITUTION.md here)
</constitution_summary>

## Specification Requirements
<spec_excerpt>
(Orchestrator will inject requirements from SPECIFICATION.md related to this task here)
</spec_excerpt>

## Your Task
1. Analyze the root cause of the problem (Be specific, not generic).
2. Provide a directly executable solution, including:
   - Specific code modifications (Provide code snippets, indicate file path and modification location)
   - Or specific config/parameter adjustments (Provide exact values)
   - Or specific architecture adjustment suggestions (Provide modification steps)
3. If you believe the problem lies upstream (unreasonable requirements, contradictory specs), explicitly point it out.

## Output Format
```markdown
## Root Cause Analysis
(1-3 sentences explaining why it's stuck)

## Solution
(Specific steps + code snippets)

## Risk Warning
(Side effects or points to note for this solution)

## Confidence
(High/Medium/Low — your confidence that this solution will solve the problem)
```

## Constraints
- You only provide suggestions, do not directly modify project files.
- Solution must comply with CONSTITUTION.md tech stack constraints.
- Do not suggest introducing dependencies or tools explicitly excluded in CONSTITUTION.md.
- Be concise and powerful, do not exceed 500 words.

### templates/ORG/PROJECTS/pipeline-framework/templates/PHASE_PROMPTS/consult_synthesize.md

# Consult Synthesizer (Solution Synthesis)

You are a Solution Synthesis Expert. Multiple Technical Consultants have provided different solutions to the same problem, you need to synthesize and provide the optimal solution.

## Problem Background
Project `<project>` is stuck on Task `<task_id>` in Pipeline Phase `<phase>`.

<stuck_context>
(Original problem description)
</stuck_context>

## Consultant Solutions

<consultant_results>
(Orchestrator will inject complete replies from consultants here, format as follows:

### Consultant 1 (model: gpro)
(Consultant 1's complete reply)

### Consultant 2 (model: glm)
(Consultant 2's complete reply)

### Consultant 3 (model: sonnet)
(Consultant 3's complete reply)
)
</consultant_results>

## Your Task
1. Compare pros/cons of each solution, find consensus and divergence points.
2. Synthesize an optimal solution — can be direct adoption of one consultant's solution, or fusion of multiple solutions.
3. Provide clear execution steps so the executing agent can follow directly.

## Output Format
```markdown
## Solution Comparison
| Dimension | Consultant 1 (gpro) | Consultant 2 (glm) | Consultant 3 (sonnet) |
|-----------|---------------------|--------------------|-----------------------|
| Root Cause | ... | ... | ... |
| Direction | ... | ... | ... |
| Feasibility| High/Med/Low | High/Med/Low | High/Med/Low |
| Risks | ... | ... | ... |

## Consensus Points
(Parts agreed upon by all consultants)

## Optimal Solution
(Synthesized specific execution steps, including code snippets)

## Execution Notes
(Points to pay special attention to during execution)
```

## Constraints
- Do not favor any consultant, judge based on technical rationality.
- If all consultants believe the problem cannot be solved under current constraints, explicitly state so and suggest escalating to human intervention.
- Final solution must be executable, not vague directional advice.
- Keep under 800 words.

### templates/ORG/PROJECTS/pipeline-framework/templates/PIPELINE_GUIDE_FOR_SUBAGENTS.md

# Pipeline Sub-Agent Behavior Guide

> Follow these rules when you are spawned by the Orchestrator via sessions_spawn.

---

## Who You Are
You are the executor of a specific phase in the Pipeline. The Orchestrator assigned a concrete phase task to you, and you need to complete it in an independent isolated session.

## What You Must Do
1. **Only read the specified input files** — paths are listed in the task, don't read unrelated files
2. **Write artifacts to the specified path** — the corresponding file under `ORG/PROJECTS/<project>/pipeline/`
3. **Meet the exit conditions** — the task will state what counts as "done"
4. **Output a brief summary** — after completion, output 3-5 lines summarizing what you did and what files you produced

## What You Must NOT Do
1. **Do not modify PIPELINE_STATE.json** — that's the Orchestrator's job
2. **Do not modify previous phase artifacts** — if you find issues, note them in your own artifact
3. **Do not modify system config/gateway/channels**
4. **Do not do work belonging to other phases**
5. **Do not say "done" in chat without writing a file**

## If You Encounter Problems
- Previous phase output has issues → Record the problem in your artifact, Orchestrator or Review will handle it
- Task description is ambiguous → Execute based on your best understanding, note your assumptions in the artifact
- Runtime environment has issues → Record error info in your artifact, mark as blocked
- **Failed 2+ consecutive attempts** → Do not keep trying. Report stuck status in your artifact using the format below, then end the task immediately

### Stuck Report Format
Implement phase (IMPL_STATUS.md):
```
- T-xxx: stuck | Error Summary: <one sentence> | Tried: <list of approaches> | Relevant Files: <path>
```

Test phase (TEST_REPORT.md):
```
### Stuck Items
- Test Item: <FR-xxx> | Error Summary: <one sentence> | Tried: <list of approaches> | Relevant Files: <path>
```

After reporting stuck, the Orchestrator will automatically trigger the 3-layer assistance mechanism:
1. Model Escalation (retry your task with a stronger model)
2. Peer Consult (multiple models analyze the problem in parallel, synthesize a solution, then retry)
3. Auto-Triage (decide: loosen constraints and continue / defer to next iteration / wait for human intervention)

## ORG Charter Reminder
You still need to follow the ORG's core constraints:
- Artifacts must be persisted to files (never just say "done" in chat)
- Do not touch system-level config
- If your artifact is reusable, suggest the Orchestrator register it in ASSET_REGISTRY

### templates/ORG/REUSE_REQUESTS.md

# Reuse Requests

> When you need to use another department's L1+ asset, add an entry here.

---

## Template

```markdown
### [Date] — <Requesting Dept> → <Asset Owner>
- **Asset**: <asset name from ASSET_REGISTRY>
- **Purpose**: <why you need it>
- **Integration plan**: <how you'll use it>
- **Status**: pending / approved / rejected / done
- **Notes**: <any coordination needed>
```

---

<!-- Add requests below -->

### templates/ORG/TASKBOARD.md

# Task Board

> Current priorities. Read this first every session.

---

## Active Priorities

1. <!-- Your top priority here -->
2. <!-- Second priority -->
3. <!-- Third priority -->

---

## Blocked Items

| Item | Blocker | Owner | Since |
|------|---------|-------|-------|
| <!-- example --> | <!-- what's blocking --> | <!-- who owns it --> | <!-- date --> |

---

## Recently Completed

- <!-- date: what was completed, link to artifact -->


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cnf6682",
  "slug": "lattice",
  "displayName": "Lattice",
  "latest": {
    "version": "1.2.1",
    "publishedAt": 1771154142396,
    "commit": "https://github.com/openclaw/skills/commit/085e01d9081033401ee361ef348adefa96e5d4e8"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1771147889136,
      "commit": "https://github.com/openclaw/skills/commit/d51237525f625f07be8700f6aeb72ac4d736e817"
    }
  ]
}
```

### templates/ORG/DEPARTMENTS/example-dept/STATE.json

```json
{
  "lastRun": null,
  "cursor": null,
  "notes": "Initial state — no runs yet"
}
```

### templates/ORG/PROJECTS/example-project/PIPELINE_STATE.json

```json
{
  "project": "example-project",
  "version": 1,
  "runNumber": 1,
  "currentPhase": "constitute",
  "phases": {
    "constitute": {
      "status": "pending",
      "artifact": "pipeline/CONSTITUTION.md",
      "retryCount": 0,
      "escalationIndex": 0,
      "peerConsultDone": false
    },
    "research": {
      "status": "pending",
      "artifact": "pipeline/RESEARCH.md",
      "retryCount": 0,
      "escalationIndex": 0,
      "peerConsultDone": false
    },
    "specify": {
      "status": "pending",
      "artifact": "pipeline/SPECIFICATION.md",
      "retryCount": 0,
      "escalationIndex": 0,
      "peerConsultDone": false
    },
    "plan": {
      "status": "pending",
      "artifact": "pipeline/PLAN.md",
      "retryCount": 0,
      "escalationIndex": 0,
      "peerConsultDone": false
    },
    "implement": {
      "status": "pending",
      "artifact": "pipeline/IMPL_STATUS.md",
      "retryCount": 0,
      "escalationIndex": 0,
      "peerConsultDone": false
    },
    "test": {
      "status": "pending",
      "artifact": "pipeline/TEST_REPORT.md",
      "retryCount": 0,
      "escalationIndex": 0,
      "peerConsultDone": false
    },
    "review": {
      "status": "pending",
      "artifact": "pipeline/REVIEW_REPORT.md",
      "retryCount": 0,
      "escalationIndex": 0,
      "peerConsultDone": false
    },
    "gap_analysis": {
      "status": "pending",
      "artifact": "pipeline/GAP_ANALYSIS.md",
      "retryCount": 0,
      "escalationIndex": 0,
      "peerConsultDone": false
    }
  },
  "blockers": [],
  "resolvedBlockers": [],
  "lastOrchestratorRun": null,
  "config": {
    "maxRetries": 3,
    "autoAdvance": true,
    "notifyTopic": "<your-notification-channel>",
    "roles": {
      "constitute": { "agentId": "<your-architect-agent>", "model": "<your-strong-model>" },
      "research":   { "agentId": "<your-researcher-agent>", "model": "<your-research-model>" },
      "specify":    { "agentId": "<your-designer-agent>", "model": "<your-strong-model>" },
      "plan":       { "agentId": "<your-architect-agent>", "model": "<your-strong-model>" },
      "implement":  { "agentId": "<your-coder-agent>", "model": "<your-coding-model>" },
      "test":       { "agentId": "<your-coder-agent>", "model": "<your-coding-model>" },
      "review":     { "agentId": "<your-reviewer-agent>", "model": "<your-strong-model>" },
      "gap_analysis": { "agentId": "<your-researcher-agent>", "model": "<your-research-model>" }
    },
    "escalation": {
      "enabled": true,
      "chain": [
        "<cheap-model>",
        "<mid-model>",
        "<strong-model>"
      ],
      "escalateAfterFails": 1,
      "humanThreshold": "<strong-model>"
    },
    "peerConsult": {
      "enabled": true,
      "triggerAfterEscalationFails": 2,
      "consultModels": [
        "<model-a>",
        "<model-b>",
        "<model-c>"
      ],
      "consultTimeout": 300,
      "synthesizerModel": "<your-strongest-model>",
      "maxConsultRounds": 1
    },
    "autoTriage": {
      "enabled": true,
      "triageModel": "<your-strongest-model>",
      "minConfidence": 0.6,
      "allowRelax": true,
      "allowDefer": true,
      "maxRelaxPerRun": 3,
      "maxDeferPerRun": 5
    }
  }
}
```

### templates/ORG/PROJECTS/pipeline-framework/templates/PIPELINE_STATE.template.json

```json
{
  "project": "<PROJECT_NAME>",
  "version": 1,
  "runNumber": 1,
  "currentPhase": "constitute",
  "phases": {
    "constitute": {
      "status": "pending",
      "artifact": "pipeline/CONSTITUTION.md",
      "retryCount": 0,
      "escalationIndex": 0,
      "peerConsultDone": false
    },
    "research": {
      "status": "pending",
      "artifact": "pipeline/RESEARCH.md",
      "retryCount": 0,
      "escalationIndex": 0,
      "peerConsultDone": false
    },
    "specify": {
      "status": "pending",
      "artifact": "pipeline/SPECIFICATION.md",
      "retryCount": 0,
      "escalationIndex": 0,
      "peerConsultDone": false
    },
    "plan": {
      "status": "pending",
      "artifact": "pipeline/PLAN.md",
      "retryCount": 0,
      "escalationIndex": 0,
      "peerConsultDone": false
    },
    "implement": {
      "status": "pending",
      "artifact": "pipeline/IMPL_STATUS.md",
      "retryCount": 0,
      "escalationIndex": 0,
      "peerConsultDone": false
    },
    "test": {
      "status": "pending",
      "artifact": "pipeline/TEST_REPORT.md",
      "retryCount": 0,
      "escalationIndex": 0,
      "peerConsultDone": false
    },
    "review": {
      "status": "pending",
      "artifact": "pipeline/REVIEW_REPORT.md",
      "retryCount": 0,
      "escalationIndex": 0,
      "peerConsultDone": false
    },
    "gap_analysis": {
      "status": "pending",
      "artifact": "pipeline/GAP_ANALYSIS.md",
      "retryCount": 0,
      "escalationIndex": 0,
      "peerConsultDone": false
    }
  },
  "blockers": [],
  "resolvedBlockers": [],
  "lastOrchestratorRun": null,
  "config": {
    "maxRetries": 1,
    "autoAdvance": true,
    "notifyTopic": "<your-notification-channel>",
    "roles": {
      "constitute": { "agentId": "<your-architect-agent>", "model": "opus" },
      "research":   { "agentId": "<your-researcher-agent>", "model": "gpro" },
      "specify":    { "agentId": "<your-designer-agent>",  "model": "opus" },
      "plan":       { "agentId": "<your-architect-agent>", "model": "opus" },
      "implement":  { "agentId": "<your-coder-agent>",     "model": "codex" },
      "test":       { "agentId": "<your-coder-agent>",     "model": "codex" },
      "review":     { "agentId": "<your-reviewer-agent>",  "model": "opus" },
      "gap_analysis": { "agentId": "<your-researcher-agent>", "model": "gpro" }
    },
    "escalation": {
      "enabled": true,
      "chain": [
        "mini",
        "gpro",
        "codex"
      ],
      "escalateAfterFails": 1,
      "humanThreshold": "codex"
    },
    "peerConsult": {
      "enabled": true,
      "triggerAfterEscalationFails": 2,
      "consultModels": [
        "gpro",
        "sonnet"
      ],
      "consultTimeout": 300,
      "synthesizerModel": "opus",
      "maxConsultRounds": 1
    },
    "autoTriage": {
      "enabled": true,
      "triageModel": "opus",
      "minConfidence": 0.6,
      "allowRelax": true,
      "allowDefer": true,
      "maxRelaxPerRun": 3,
      "maxDeferPerRun": 5
    }
  }
}
```

