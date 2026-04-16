# Colony Orchestration Skill

Multi-agent task delegation and process orchestration with audit logging and agent learning capabilities.

## Quick Start

```bash
# Single task - auto-routed
node scripts/colony.mjs dispatch "find top 5 time-series databases"

# Multi-stage process
node scripts/colony.mjs process validate-idea --context "AI meal planning for parents"
node scripts/colony.mjs process-status  # check progress
node scripts/colony.mjs approve abc123  # continue past checkpoint

# Check audit stats
node scripts/colony.mjs audit

# View agent memory
node scripts/colony.mjs memory scout
```

## Agents

| Agent | Role | Specialization |
|-------|------|----------------|
| **scuttle** | researcher | Quick searches, lookups, fact-finding |
| **scout** | researcher | Deep market/competitor research, intelligence |
| **forecast** | analyst | Data analysis, trends, projections |
| **pincer** | coder | Writing, debugging, refactoring code |
| **shell** | ops | Git, deployments, system tasks |
| **forge** | product | PRDs, specs, roadmaps |
| **ledger** | finance | Pricing, costs, business cases |
| **muse** | creative | Brainstorming, naming, ideas |
| **scribe** | writer | Blog posts, docs, long-form content |
| **quill** | copywriter | Landing pages, sales copy, ads |
| **echo** | social | Tweets, social posts, promotion |
| **sentry** | qa | Testing, bug verification |

## Task Commands

### Dispatch (Auto-Route)
```bash
node scripts/colony.mjs dispatch "research best practices for API rate limiting"
```
Automatically detects the best agent based on task keywords.

### Assign to Specific Agent
```bash
node scripts/colony.mjs assign scout "find top 5 time-series databases"
node scripts/colony.mjs assign pincer "refactor the auth module to use JWT"
node scripts/colony.mjs assign shell "deploy the staging branch"
```

### Check Status
```bash
node scripts/colony.mjs status
```
Shows all agents and their current tasks.

### Get Results
```bash
node scripts/colony.mjs results              # Latest completed task
node scripts/colony.mjs results abc123       # Specific task by ID
```

### View History
```bash
node scripts/colony.mjs history              # Last 10 completed/failed
node scripts/colony.mjs history --limit 20   # Custom limit
```

## Process Commands

Processes are multi-stage workflows that chain agents together.

### List Available Processes
```bash
node scripts/colony.mjs processes
```

### Start a Process
```bash
node scripts/colony.mjs process <process-name> --context "description"
```

Examples:
```bash
node scripts/colony.mjs process validate-idea --context "AI-powered meal planning for busy parents"
node scripts/colony.mjs process content-pipeline --context "How to use vector databases for RAG"
node scripts/colony.mjs process product-launch --context "Life Lunch ritual kit for parents"
node scripts/colony.mjs process bug-triage --context "Login fails with OAuth on mobile"
```

### Check Process Status
```bash
node scripts/colony.mjs process-status           # Show latest run
node scripts/colony.mjs process-status abc123    # Specific run
```

Shows: current stage, completed stages, checkpoints, output files.

### View Process Runs
```bash
node scripts/colony.mjs runs                 # All runs (active, paused, completed)
node scripts/colony.mjs runs --limit 5       # Last 5
```

### Approve Checkpoint
When a process hits a checkpoint, it pauses for human approval:
```bash
node scripts/colony.mjs approve abc123
```

Also used to retry a failed stage.

### Cancel a Process
```bash
node scripts/colony.mjs cancel abc123
```

## Audit Commands

Track agent performance, task statistics, and system health.

### Dashboard
```bash
node scripts/colony.mjs audit
```
Shows global stats, per-agent summary, and recent events.

### Agent Details
```bash
node scripts/colony.mjs audit agent scout
node scripts/colony.mjs audit agent pincer
```
Shows detailed stats for a specific agent including:
- Total tasks, success rate
- Average duration
- Token usage
- Recent failures

### Event Log
```bash
node scripts/colony.mjs audit log              # Last 20 events
node scripts/colony.mjs audit log --limit 50   # More events
```

### Slowest Tasks
```bash
node scripts/colony.mjs audit slow             # Top 10 slowest
node scripts/colony.mjs audit slow --limit 20
```

### Recent Failures
```bash
node scripts/colony.mjs audit failures         # Last 10 failures
node scripts/colony.mjs audit failures --limit 20
```

## Learning Commands

Agents learn from experience and share knowledge.

### Feedback
Record feedback for completed tasks:
```bash
node scripts/colony.mjs feedback abc123 "Great research, but needed more pricing data"
```

### Agent Memory
Each agent has a persistent memory file with lessons learned:

```bash
# View an agent's memory
node scripts/colony.mjs memory scout

# Add a lesson
node scripts/colony.mjs memory scout add "Always check publication dates on research sources"

# Add to specific sections
node scripts/colony.mjs memory scout add "Use bullet points for clarity" --pattern
node scripts/colony.mjs memory scout add "Missed competitor X in analysis" --mistake
node scripts/colony.mjs memory scout add "Prefers markdown tables over lists" --pref
```

### Shared Learnings
Cross-agent insights and lessons:

```bash
# View all shared learnings
node scripts/colony.mjs learn

# Add a learning
node scripts/colony.mjs learn add "validate-idea works better with 3 competitors max" --category process
node scripts/colony.mjs learn add "Always verify API rate limits early" --category technical --source run-abc123
```

### Global Context
Shared context all agents can access:

```bash
# View global context
node scripts/colony.mjs context

# Set preferences
node scripts/colony.mjs context set preferences.codeStyle "TypeScript, functional"
node scripts/colony.mjs context set preferences.timezone "America/Chicago"

# Add active facts (temporary context)
node scripts/colony.mjs context add-fact "We're targeting enterprise customers"
node scripts/colony.mjs context add-fact "Launch deadline is Q2 2024"

# Add decisions
node scripts/colony.mjs context add-decision "Use Postgres over MySQL" --project "life-lunch"

# Add projects
node scripts/colony.mjs context add-project "life-lunch"
```

### Retrospective
Review recent activity and generate insights:

```bash
node scripts/colony.mjs retro              # Last 7 days
node scripts/colony.mjs retro --days 14    # Last 14 days
```

Shows:
- Task completion summary
- Per-agent stats
- Failure patterns
- Suggested learnings

## Available Processes

### validate-idea
**Validate a business idea end-to-end**
- Stages: brainstorm → research → analyze → spec → estimate
- Checkpoints: after analyze
- Output: business-case.md

### product-launch
**End-to-end product launch**
- Stages: research → spec → build → copy
- Checkpoints: after spec, after copy
- Output: market-brief.md, prd.md, code/, landing-copy.md

### content-pipeline
**Research, write, publish, promote content**
- Stages: research → draft → review → publish → promote
- Checkpoints: review (human reviews draft)
- Output: research.md, draft.md, social-posts.md

### bug-triage
**Reproduce, fix, deploy bug fixes**
- Stages: reproduce → fix → test → deploy
- Checkpoints: none (fast path)
- Output: bug-report.md, fix-summary.md

### customer-research
**Deep dive on a customer segment**
- Stages: identify → pain-points → validate → synthesize
- Checkpoints: none
- Output: customer-profile.md, insights.md

### landing-page
**Create a full landing page**
- Stages: strategy → copy → review → build
- Checkpoints: after copy review
- Output: strategy.md, copy.md, landing.html, landing.css

## How Processes Work

1. **Start** - Process creates a run entry and spawns first stage agent
2. **Execute** - Each stage runs with inputs from previous stages
3. **Checkpoint** - If stage is a checkpoint, process pauses for approval
4. **Continue** - After approval, next stage runs
5. **Complete** - All stages done, outputs in `colony/context/<run-id>/`

### Context Passing

- `{context}` in task templates is replaced with your --context value
- Stage outputs are saved to `colony/context/<run-id>/<output-file>`
- Next stage reads inputs from previous stage's output files
- Agent memory and global context are injected into prompts
- Full task history in `tasks.json`

### Parallel Stages

Stages that share the same `parallel_group` run concurrently:

```yaml
stages:
  - id: spec
    agent: forge
    inputs: [analysis.md]
    parallel_group: "final"  # Stages with same group run together
    
  - id: estimate
    agent: ledger
    inputs: [analysis.md]
    parallel_group: "final"  # Same group = parallel execution
```

When the process reaches a parallel group:
1. All consecutive stages with the same `parallel_group` are collected
2. All stages spawn concurrently (using `Promise.all()`)
3. Process waits for ALL parallel stages to complete
4. If any stage fails, the entire group fails
5. Checkpoints work per-group (pause after all parallel stages complete)

Output shows parallel execution clearly:
```
═══ Parallel Group: final (2 stages) ═══
    → Stage 4: spec (forge)
    → Stage 5: estimate (ledger)

--- [PARALLEL] Stage 4/5: spec ---
--- [PARALLEL] Stage 5/5: estimate ---

═══ Parallel Group: final completed ═══
```

**When to use parallel groups:**
- Stages that read the same inputs (no dependencies on each other)
- Build + copy tasks (both depend on spec, not on each other)
- Multiple analyses of the same data
- Independent research threads

**Processes with parallel stages:**
- `validate-idea`: spec + estimate run in parallel
- `product-launch`: build + copy run in parallel

### Notifications

Colony can send notifications when processes hit checkpoints, complete, or fail. Notifications use `openclaw cron wake` to alert you.

**Configuration** (`colony/config.yaml`):
```yaml
notifications:
  enabled: true         # Master switch for all notifications
  on_checkpoint: true   # Notify when process pauses at checkpoint
  on_complete: true     # Notify when process finishes
  on_failure: true      # Notify when process/stage fails
```

**Manage via CLI:**
```bash
# View current config
node scripts/colony.mjs config

# Disable all notifications
node scripts/colony.mjs config set notifications.enabled false

# Enable only failure notifications
node scripts/colony.mjs config set notifications.on_checkpoint false
node scripts/colony.mjs config set notifications.on_complete false
node scripts/colony.mjs config set notifications.on_failure true
```

**Notification examples:**
- 🛑 `Colony checkpoint: Process "validate-idea" paused after stage "analyze". To continue: colony approve abc123`
- ✅ `Colony complete: Process "validate-idea" finished in 120s. Run ID: abc123`
- ❌ `Colony failed: Process "validate-idea" failed at stage "research". Error: Agent timed out. Run ID: abc123`

### Checkpoints

Checkpoints pause the process for human review. Two ways to define:

1. In process `checkpoints` array (after that stage completes)
2. As a standalone stage with `checkpoint: true` (human-only review step)

## File Structure

```
skills/colony/
├── SKILL.md              # This file
├── package.json          # Dependencies (js-yaml)
├── colony/
│   ├── agents.yaml       # Agent definitions
│   ├── processes.yaml    # Process definitions
│   ├── config.yaml       # Notification & behavior config
│   ├── tasks.json        # Task queue and history
│   ├── runs.json         # Process run tracking
│   ├── feedback.json     # Task feedback storage
│   ├── learnings.yaml    # Shared cross-agent learnings
│   ├── global-context.json  # Shared context for all agents
│   ├── audit/
│   │   ├── log.jsonl     # Append-only event log
│   │   ├── global.json   # Aggregate statistics
│   │   └── agents/       # Per-agent statistics
│   │       ├── scout.json
│   │       ├── pincer.json
│   │       └── ...
│   ├── memory/           # Per-agent persistent memory
│   │   ├── scout.md
│   │   ├── pincer.md
│   │   └── ...
│   └── context/          # Per-task and per-run outputs
│       └── <run-id>/
└── scripts/
    ├── colony.mjs         # Main CLI
    ├── colony-worker.mjs  # Background agent executor
    ├── agent-wrapper.mjs # Task lifecycle utilities
    ├── audit.mjs         # Audit system functions
    └── learning.mjs      # Learning system functions
```

## Audit Events

The audit log tracks these events:

| Event | Fields |
|-------|--------|
| `task_started` | taskId, agent, processRunId?, stage? |
| `task_completed` | taskId, agent, durationMs, tokens, success |
| `task_failed` | taskId, agent, durationMs, error |
| `checkpoint_waiting` | runId, stage |
| `checkpoint_approved` | runId, stage |
| `checkpoint_rejected` | runId, stage, reason |
| `process_started` | runId, processId, context |
| `process_completed` | runId, processId, durationMs |
| `feedback_received` | taskId, agent, feedback |

## Customization

### Add New Agents
Edit `colony/agents.yaml`:
```yaml
agents:
  myagent:
    role: specialist
    description: >
      What this agent does...
    model: anthropic/claude-sonnet-4
    triggers:
      - keyword1
      - keyword2
```

After adding, create their memory file:
```bash
touch colony/memory/myagent.md
```

### Add New Processes
Edit `colony/processes.yaml`:
```yaml
processes:
  my-process:
    description: "What this process does"
    triggers: [keyword1, keyword2]
    stages:
      - id: stage1
        agent: scout
        task: "Do something with: {context}"
        outputs: [output1.md]
      - id: stage2
        agent: pincer
        task: "Next step based on previous"
        inputs: [output1.md]
        outputs: [output2.md]
    checkpoints: [stage1]  # Optional: pause after these stages
```

## Integration

Works with OpenClaw's agent sessions.

**Dispatch/Assign (async):** Tasks are spawned in the background and the CLI returns immediately. Use `colony status` to monitor progress and `colony results <task-id>` to view output.

**Process stages (blocking):** Multi-stage processes run sequentially, waiting for each stage to complete before proceeding. This ensures proper data flow between stages and checkpoint handling.

Each agent receives:
- Their role description
- Lessons from their memory file
- Active facts from global context
- Project/preference context

## Examples

### Validate a Startup Idea
```bash
node scripts/colony.mjs process validate-idea \
  --context "Subscription box for home coffee brewing experiments"
```

Watch as it flows: brainstorm → research → analyze → (checkpoint) → spec → estimate

### Write and Publish a Blog Post
```bash
node scripts/colony.mjs process content-pipeline \
  --context "Why RAG is eating traditional search"
```

Stages: research → draft → (human review) → publish → promote

### Quick Research Task
```bash
node scripts/colony.mjs dispatch "compare Pinecone vs Weaviate vs Milvus"
```

Auto-routes to scout, returns comparison.

### Track Performance
```bash
# After several tasks, check overall health
node scripts/colony.mjs audit

# Deep dive into a struggling agent
node scripts/colony.mjs audit agent pincer
node scripts/colony.mjs audit failures

# Add learnings from issues
node scripts/colony.mjs memory pincer add "Handle file not found errors gracefully" --mistake
```

## [Additional Markdown]

### COLONY-DOCS.md

# Colony Documentation

**Multi-Agent Orchestration for OpenClaw**

---

## Table of Contents

1. [Overview](#overview)
2. [Architecture](#architecture)
3. [Agents](#agents)
4. [Processes](#processes)
5. [Commands Reference](#commands-reference)
6. [File Structure](#file-structure)
7. [Configuration](#configuration)
8. [Learning System](#learning-system)
9. [Examples](#examples)

---

## Overview

### What is Colony?

Colony is a multi-agent orchestration system for OpenClaw. It enables complex tasks to be broken down and delegated to specialized AI agents, each with their own expertise, memory, and learning capabilities.

Think of it as a virtual team where:
- **Clutch** acts as the coordinator (you, the main agent)
- **Specialized agents** handle specific types of work
- **Processes** define multi-stage workflows that chain agents together

### Philosophy

Colony is built on three core principles:

1. **Specialization** - Each agent excels at one thing. A researcher researches. A coder codes. A copywriter writes copy. No jack-of-all-trades.

2. **Composability** - Complex workflows are built by chaining simple agent tasks. The output of one becomes the input to the next.

3. **Learning** - Agents remember lessons from past tasks. The system improves over time through feedback and retrospectives.

### When to Use Colony

| Use Colony When... | Don't Use Colony When... |
|-------------------|-------------------------|
| Task requires multiple skill sets | Simple, single-skill task |
| You need structured multi-stage workflows | Quick one-off questions |
| You want audit trails and accountability | Informal brainstorming |
| Task benefits from specialized expertise | Time-critical responses needed |
| You need parallel research/development | Task needs real-time interaction |

---

## Architecture

### System Overview

```
┌─────────────────────────────────────────────────────────────┐
│                         CLUTCH                              │
│                   (Main Coordinator)                        │
│                                                             │
│  • Receives user requests                                   │
│  • Dispatches tasks to agents                               │
│  • Manages process workflows                                │
│  • Reviews and approves checkpoints                         │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                     Colony ROUTER                            │
│                                                             │
│  • Analyzes task keywords (triggers)                        │
│  • Routes to best-fit agent                                 │
│  • Falls back to default (scuttle) if no match              │
└─────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
   ┌─────────┐           ┌─────────┐           ┌─────────┐
   │  Agent  │           │  Agent  │           │  Agent  │
   │ Memory  │           │ Memory  │           │ Memory  │
   └─────────┘           └─────────┘           └─────────┘
        │                     │                     │
        └─────────────────────┴─────────────────────┘
                              │
                              ▼
               ┌─────────────────────────┐
               │      AUDIT SYSTEM       │
               │                         │
               │  • Event logging        │
               │  • Performance stats    │
               │  • Failure tracking     │
               └─────────────────────────┘
```

### How Routing Works

When you dispatch a task, the router:

1. **Scans the task description** for trigger keywords
2. **Scores each agent** based on how many triggers match
3. **Routes to the highest scorer** (or default agent if no matches)

Example: *"research best practices for API rate limiting"*
- Matches `scuttle` triggers: "research" ✓
- Matches `scout` triggers: none
- **Result**: Routes to `scuttle`

Example: *"deep dive competitor landscape for meal prep apps"*
- Matches `scout` triggers: "deep dive" ✓, "competitor" ✓, "landscape" ✓
- **Result**: Routes to `scout`

### Process Pipelines

Processes chain multiple agents in sequence:

```
┌──────────────────────────────────────────────────────────────┐
│                    VALIDATE-IDEA PROCESS                      │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌────────┐    ┌────────┐    ┌──────────┐    ┌──────────┐   │
│  │  MUSE  │───▶│ SCOUT  │───▶│ FORECAST │───▶│  FORGE   │   │
│  │brainstorm│  │research │    │ analyze  │    │   spec   │   │
│  └────────┘    └────────┘    └──────────┘    └──────────┘   │
│                                    │                         │
│                              ⏸️ CHECKPOINT                   │
│                              (human reviews)                 │
│                                    │                         │
│                                    ▼                         │
│                              ┌──────────┐                    │
│                              │  LEDGER  │                    │
│                              │ estimate │                    │
│                              └──────────┘                    │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

Each stage:
- Receives inputs from previous stages
- Produces outputs for next stages
- Can pause at checkpoints for human review

---

## Agents

Colony includes 13 specialized agents across 6 domains.

### Research & Analysis

| Agent | Role | Description | Trigger Keywords |
|-------|------|-------------|-----------------|
| **scuttle** | Researcher | Quick searches, lookups, fact-finding, summarizing | research, search, find, lookup, summarize, compare, what is, who is, how does, explain, investigate, gather, analyze data, report on |
| **scout** | Deep Researcher | Market research, competitor analysis, intelligence gathering | market research, competitor, landscape, industry, trends, intelligence, deep dive, investigate, analysis |
| **forecast** | Analyst | Data analysis, trend forecasting, opportunity sizing | forecast, predict, trend, size, opportunity, project, estimate, model, data, insight, pattern |

### Development

| Agent | Role | Description | Trigger Keywords |
|-------|------|-------------|-----------------|
| **pincer** | Coder | Writing clean code, debugging, refactoring, building features | code, write, debug, fix, refactor, implement, build, function, class, module, script, test, api, bug, error, create a |
| **shell** | Ops | Git workflows, deployments, file management, DevOps | git, deploy, commit, push, pull, merge, branch, file, folder, directory, move, copy, delete, backup, restore, ssh, server, docker, npm, install |

### Product & Strategy

| Agent | Role | Description | Trigger Keywords |
|-------|------|-------------|-----------------|
| **forge** | Product | PRDs, specs, requirements, roadmaps, feature definition | prd, spec, requirement, feature, roadmap, prioritize, product, scope, mvp, epic, story |
| **ledger** | Finance | Costs, margins, pricing, ROI, business cases, budgets | cost, price, pricing, margin, roi, budget, revenue, profit, financial, business case, unit economics |

### Creative & Content

| Agent | Role | Description | Trigger Keywords |
|-------|------|-------------|-----------------|
| **muse** | Creative | Brainstorming, naming, ideation, lateral thinking | brainstorm, ideas, name, naming, creative, angle, variation, possibilities, alternatives, what if |
| **scribe** | Writer | Blog posts, articles, documentation, guides, tutorials | blog, article, post, documentation, guide, tutorial, explain, content, write about |
| **quill** | Copywriter | Landing pages, ads, emails, headlines, persuasive copy | landing page, copy, headline, ad, email, cta, sales, convert, persuade, marketing |
| **echo** | Social | Tweets, threads, LinkedIn posts, social content | tweet, thread, linkedin, social, post, viral, engagement, share, promote |

### Quality & Governance

| Agent | Role | Description | Trigger Keywords |
|-------|------|-------------|-----------------|
| **sentry** | QA | Bug reproduction, test cases, fix verification | test, qa, quality, verify, reproduce, bug report, edge case, regression, validate |
| **doctor** | Auditor | System health checks, performance reviews, meta-analysis | audit, health check, diagnose, review performance, check system, evaluate, assess, blind spots, improvement, governance, self-audit, meta-review |

### Agent Examples

**scuttle** - Quick Research
```bash
colony dispatch "compare PostgreSQL vs MySQL for time-series data"
```

**scout** - Deep Research
```bash
colony dispatch "competitor landscape for AI-powered meal planning apps"
```

**pincer** - Code
```bash
colony assign pincer "refactor the auth module to use JWT tokens"
```

**forge** - Product
```bash
colony dispatch "write MVP spec for subscription billing feature"
```

**quill** - Copy
```bash
colony dispatch "write landing page copy for a productivity app"
```

**doctor** - Audit
```bash
colony dispatch "audit the colony - which agents are underperforming?"
```

---

## Processes

Colony includes 9 pre-built processes for common workflows.

### Product & Strategy Processes

#### validate-idea
**Validate a business idea end-to-end**

| Stage | Agent | Task | Output |
|-------|-------|------|--------|
| brainstorm | muse | Brainstorm angles and variations | ideas.md |
| research | scout | Market research - competitors? | market-research.md |
| analyze | forecast | Size opportunity, analyze trends | analysis.md |
| ⏸️ *checkpoint* | - | Human reviews analysis | - |
| spec | forge | Define MVP scope | mvp-spec.md |
| estimate | ledger | Cost vs potential return | business-case.md |

```bash
colony process validate-idea --context "AI-powered meal planning for busy parents"
```

#### product-launch
**End-to-end product launch**

| Stage | Agent | Task | Output |
|-------|-------|------|--------|
| research | scout | Analyze market, competitors, positioning | market-brief.md |
| spec | forge | Write PRD based on research | prd.md |
| ⏸️ *checkpoint* | - | Human reviews PRD | - |
| build | pincer | Implement MVP per PRD | code/ |
| copy | quill | Write landing page copy | landing-copy.md |
| ⏸️ *checkpoint* | - | Human reviews copy | - |

```bash
colony process product-launch --context "Life Lunch ritual kit for parents"
```

#### landing-page
**Create a full landing page**

| Stage | Agent | Task | Output |
|-------|-------|------|--------|
| strategy | scout | Research competitor pages, best practices | strategy.md |
| copy | quill | Write headline, sections, CTA | copy.md |
| ⏸️ *checkpoint* | - | Human reviews copy | - |
| build | pincer | Implement in HTML/CSS | landing.html, landing.css |

```bash
colony process landing-page --context "SaaS dashboard for small business analytics"
```

### Content Processes

#### content-pipeline
**Research, write, publish, promote**

| Stage | Agent | Task | Output |
|-------|-------|------|--------|
| research | scout | Research the topic | research.md |
| draft | scribe | Write full article | draft.md |
| ⏸️ *checkpoint* | - | Human reviews draft | - |
| publish | shell | Deploy article | - |
| promote | echo | Create social posts | social-posts.md |

```bash
colony process content-pipeline --context "Why RAG is eating traditional search"
```

### Engineering Processes

#### bug-triage
**Reproduce, fix, deploy bug fixes** (no checkpoints - fast path)

| Stage | Agent | Task | Output |
|-------|-------|------|--------|
| reproduce | sentry | Reproduce and document bug | bug-report.md |
| fix | pincer | Implement fix | fix-summary.md |
| test | sentry | Verify fix works | - |
| deploy | shell | Deploy the fix | - |

```bash
colony process bug-triage --context "Login fails with OAuth on mobile Safari"
```

### Research Processes

#### customer-research
**Deep dive on a customer segment** (no checkpoints)

| Stage | Agent | Task | Output |
|-------|-------|------|--------|
| identify | scout | Profile the target customer | customer-profile.md |
| pain-points | muse | Brainstorm pain points, jobs-to-be-done | pain-points.md |
| validate | scout | Find evidence - forums, reviews | validation.md |
| synthesize | forecast | Synthesize into insights | insights.md |

```bash
colony process customer-research --context "small business owners who hate accounting"
```

### Governance Processes

#### system-health
**Full system health audit by Doctor**

| Stage | Agent | Task | Output |
|-------|-------|------|--------|
| coordinator-review | doctor | Audit Clutch (coordinator) | coordinator-audit.md |
| colony-review | doctor | Audit all colony agents | colony-audit.md |
| audit-review | doctor | Audit the audit system itself | meta-audit.md |
| recommendations | doctor | Synthesize findings, grade A-F | health-report.md |

```bash
colony process system-health --context "quarterly review"
```

#### colony-review
**Quick colony performance review**

| Stage | Agent | Task | Output |
|-------|-------|------|--------|
| review | doctor | Quick performance review | colony-review.md |

```bash
colony process colony-review --context "check after busy week"
```

#### process-retrospective
**Review a completed process and extract learnings**

| Stage | Agent | Task | Output |
|-------|-------|------|--------|
| gather | scuttle | Gather all context and results | process-data.md |
| analyze | doctor | Analyze what went well/poorly | retro-analysis.md |
| learn | doctor | Extract learnings for agents | learnings-to-add.md |
| ⏸️ *checkpoint* | - | Human reviews learnings | - |

```bash
colony process process-retrospective --context "run-abc123 (validate-idea for meal planning)"
```

---

## Commands Reference

### Task Commands

| Command | Description | Example |
|---------|-------------|---------|
| `dispatch "<task>"` | Auto-route to best agent | `colony dispatch "research API rate limiting"` |
| `assign <agent> "<task>"` | Assign to specific agent | `colony assign pincer "fix the auth bug"` |
| `status` | Show all agents and current tasks | `colony status` |
| `queue` | Show pending (queued) tasks | `colony queue` |
| `results [task-id]` | Show task results (latest or specific) | `colony results abc123` |
| `history [--limit N]` | Show completed/failed tasks | `colony history --limit 20` |

### Process Commands

| Command | Description | Example |
|---------|-------------|---------|
| `processes` | List all available processes | `colony processes` |
| `process <name> --context "..."` | Start a process | `colony process validate-idea --context "meal kit app"` |
| `process-status [run-id]` | Show process run status | `colony process-status abc123` |
| `runs [--limit N]` | Show process run history | `colony runs --limit 5` |
| `approve <run-id>` | Approve checkpoint / retry failed | `colony approve abc123` |
| `cancel <run-id>` | Cancel a running process | `colony cancel abc123` |

### Audit Commands

| Command | Description | Example |
|---------|-------------|---------|
| `audit` | Summary dashboard | `colony audit` |
| `audit agent <name>` | Detailed stats for one agent | `colony audit agent scout` |
| `audit log [--limit N]` | Recent events (default 20) | `colony audit log --limit 50` |
| `audit slow [--limit N]` | Slowest tasks | `colony audit slow` |
| `audit failures [--limit N]` | Recent failures | `colony audit failures --limit 20` |

### Learning Commands

| Command | Description | Example |
|---------|-------------|---------|
| `feedback <task-id> "text"` | Record feedback for a task | `colony feedback abc123 "needed more pricing data"` |
| `memory <agent>` | View agent's memory | `colony memory scout` |
| `memory <agent> add "lesson"` | Add to agent's memory | `colony memory scout add "Always check dates"` |
| `memory <agent> add "..." --pattern` | Add to "Patterns That Work" | `colony memory pincer add "Use TypeScript" --pattern` |
| `memory <agent> add "..." --mistake` | Add to "Mistakes Made" | `colony memory scout add "Missed competitor X" --mistake` |
| `memory <agent> add "..." --pref` | Add to "Preferences" | `colony memory scribe add "Use headers" --pref` |
| `learn` | Show shared learnings | `colony learn` |
| `learn add "..." --category <cat>` | Add shared learning | `colony learn add "Always verify limits" --category technical` |
| `context` | Show global context | `colony context` |
| `context set <key> <value>` | Update global context | `colony context set preferences.codeStyle "TypeScript"` |
| `context add-fact "fact"` | Add to activeFacts | `colony context add-fact "Targeting enterprise"` |
| `context add-decision "dec" --project <name>` | Add decision | `colony context add-decision "Use Postgres" --project life-lunch` |
| `context add-project "name"` | Add project | `colony context add-project "life-lunch"` |
| `retro [--days N]` | Review recent tasks | `colony retro --days 14` |

### Config Commands

| Command | Description | Example |
|---------|-------------|---------|
| `config` | Show current configuration | `colony config` |
| `config set <key> <value>` | Update configuration value | `colony config set notifications.enabled false` |

**Configurable Settings:**

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `notifications.enabled` | boolean | `true` | Enable/disable all notifications |
| `notifications.on_checkpoint` | boolean | `true` | Notify when process hits checkpoint |
| `notifications.on_complete` | boolean | `true` | Notify when process completes |
| `notifications.on_failure` | boolean | `true` | Notify when task/process fails |
| `notifications.target` | string | *(required)* | Telegram phone number for notifications |

**Examples:**
```bash
# Disable all notifications
colony config set notifications.enabled false

# Change notification target
colony config set notifications.target "1234567890"

# Only notify on failures
colony config set notifications.on_checkpoint false
colony config set notifications.on_complete false
```

---

## File Structure

```
skills/colony/
├── SKILL.md                    # Skill documentation
├── COLONY-DOCS.md              # This comprehensive guide
├── package.json                # Dependencies (js-yaml)
│
├── colony/
│   ├── agents.yaml             # Agent definitions
│   ├── processes.yaml          # Process definitions
│   ├── config.yaml             # Notification and system config
│   ├── tasks.json              # Task queue and history
│   ├── runs.json               # Process run tracking
│   ├── feedback.json           # Task feedback storage
│   ├── learnings.yaml          # Shared cross-agent learnings
│   ├── global-context.json     # Shared context for all agents
│   │
│   ├── audit/
│   │   ├── log.jsonl           # Append-only event log
│   │   ├── global.json         # Aggregate statistics
│   │   └── agents/             # Per-agent statistics
│   │       ├── scout.json
│   │       ├── pincer.json
│   │       └── ...
│   │
│   ├── memory/                 # Per-agent persistent memory
│   │   ├── scout.md
│   │   ├── pincer.md
│   │   └── ...
│   │
│   └── context/                # Per-task and per-run outputs
│       └── <run-id>/
│           ├── context.md
│           ├── market-brief.md
│           └── ...
│
└── scripts/
    ├── colony.mjs               # Main CLI
    ├── colony-worker.mjs        # Background agent executor
    ├── agent-wrapper.mjs       # Task lifecycle utilities
    ├── audit.mjs               # Audit system functions
    └── learning.mjs            # Learning system functions
```

### Key Files Explained

#### agents.yaml
Defines all agents with their:
- **role** - Category (researcher, coder, ops, etc.)
- **description** - Full description injected into prompts
- **model** - Which LLM to use
- **thinking** - Whether to enable extended thinking
- **triggers** - Keywords for auto-routing

#### processes.yaml
Defines multi-stage workflows with:
- **description** - What the process does
- **triggers** - Keywords for auto-detection
- **stages** - Ordered list of agent tasks
- **checkpoints** - Where to pause for human review

#### config.yaml
System configuration including:
- **notifications.enabled** - Master switch for notifications
- **notifications.on_checkpoint** - Notify on checkpoint pause
- **notifications.on_complete** - Notify on process completion
- **notifications.on_failure** - Notify on failures
- **notifications.target** - Telegram phone number for notifications

#### tasks.json
Tracks all tasks:
- **queue** - Pending tasks (rarely used, async dispatch)
- **active** - Currently running tasks (keyed by agent)
- **completed** - Finished tasks (last 100)
- **failed** - Failed tasks

#### runs.json
Tracks process runs:
- **active** - Currently running processes
- **paused** - Processes waiting at checkpoints
- **completed** - Finished processes (last 50)

#### audit/log.jsonl
Append-only event log with entries for:
- `task_started` / `task_completed` / `task_failed`
- `checkpoint_waiting` / `checkpoint_approved`
- `process_started` / `process_completed`
- `feedback_received`

#### memory/<agent>.md
Each agent's personal memory file with sections:
- **Lessons Learned** - General insights
- **Patterns That Work** - Successful approaches
- **Mistakes Made** - Things to avoid
- **Preferences** - User preferences for this agent

---

## Configuration

Colony uses `config.yaml` to manage system-wide settings, primarily for notifications.

### Initial Setup

Before using notifications, configure your target:

```bash
# Set your Telegram phone number for notifications
colony config set notifications.target "YOUR_PHONE_NUMBER"
```

> ⚠️ **Important:** The notification target must be configured before notifications will work. Do not commit your phone number to version control.

### Notification System

Colony can send Telegram notifications at key points during process execution:

| Event | Setting | When it fires |
|-------|---------|---------------|
| Checkpoint | `notifications.on_checkpoint` | Process pauses and needs approval |
| Complete | `notifications.on_complete` | Process finishes successfully |
| Failure | `notifications.on_failure` | Task or process fails |

**Example notifications:**
- `🛑 Colony checkpoint: Process "validate-idea" paused after stage "analyze". To continue: colony approve abc123`
- `✅ Colony complete: Process "validate-idea" finished in 245s. Run ID: abc123`
- `❌ Colony failed: Process "bug-triage" failed at stage "fix". Error: Timeout. Run ID: abc123`

### config.yaml Structure

```yaml
notifications:
  enabled: true           # Master switch for all notifications
  on_checkpoint: true     # Notify when process hits checkpoint
  on_complete: true       # Notify when process completes
  on_failure: true        # Notify when task/process fails
  target: "YOUR_NUMBER"   # Telegram phone number (configure this!)
```

### Configuration Commands

```bash
# View current configuration
colony config

# Disable all notifications
colony config set notifications.enabled false

# Only get notified on failures
colony config set notifications.on_checkpoint false
colony config set notifications.on_complete false
colony config set notifications.on_failure true

# Update notification target
colony config set notifications.target "1234567890"
```

---

## Learning System

Colony has a multi-layered learning system that helps agents improve over time.

### Layer 1: Agent Memory

Each agent has a personal memory file (`memory/<agent>.md`) that persists across tasks.

**How it works:**
1. Memory is loaded and injected into every prompt
2. After tasks, you can add lessons with `colony memory <agent> add "lesson"`
3. Agents see their own lessons in future tasks

**Example memory file:**
```markdown
# Scout's Memory

## Lessons Learned
- Always verify source publication dates
- Check for pricing on competitor websites
- LinkedIn is often more current than company websites

## Patterns That Work
- Start with the 3 biggest competitors
- Use tables for comparison data

## Mistakes Made
- Missed European competitors in previous analysis

## Preferences
- User prefers markdown tables over bullet lists
```

### Layer 2: Global Context

Shared context that all agents can access (`global-context.json`).

**What it contains:**
- **currentProjects** - Active project names
- **activeFacts** - Temporary facts (e.g., "targeting enterprise")
- **preferences** - User preferences (timezone, code style, etc.)
- **recentDecisions** - Decisions made (with project tags)

**How to use:**
```bash
colony context add-fact "We're in stealth mode"
colony context set preferences.codeStyle "TypeScript, functional"
colony context add-decision "Use Stripe for payments" --project life-lunch
```

### Layer 3: Shared Learnings

Cross-agent insights stored in `learnings.yaml`.

**Categories:**
- `general` - Universal lessons
- `process` - Process-level insights
- `technical` - Technical lessons
- `communication` - Communication insights

**How to add:**
```bash
colony learn add "validate-idea works better with 3 competitors max" --category process
```

### Layer 4: Feedback

Task-specific feedback stored in `feedback.json`.

**How it works:**
1. After any task, add feedback: `colony feedback <task-id> "text"`
2. Feedback is logged for analysis
3. Retrospectives surface patterns from feedback

### Layer 5: Retrospectives

Periodic review of task history to surface insights.

```bash
colony retro --days 7
```

**What it shows:**
- Task completion summary
- Per-agent success rates
- Failure patterns
- Suggested learnings

### Learning Flow

```
┌─────────────────────────────────────────────────────────────┐
│                       TASK EXECUTION                         │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      POST-TASK REVIEW                        │
│                                                              │
│  "Was this good?"                                            │
│                                                              │
│  YES ──▶ colony feedback abc123 "Great job, concise"          │
│                                                              │
│  NO ───▶ colony feedback abc123 "Missed competitor X"         │
│          colony memory scout add "Check EU competitors"       │
│                                                              │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                   PERIODIC RETROSPECTIVE                     │
│                                                              │
│  colony retro --days 7                                        │
│                                                              │
│  • Identify failure patterns                                 │
│  • Surface common feedback themes                            │
│  • Update agent memories                                     │
│  • Add shared learnings                                      │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## Examples

### Example 1: Dispatching a Simple Task

**Scenario:** You need quick research on vector databases.

```bash
# Dispatch with auto-routing
node scripts/colony.mjs dispatch "compare Pinecone vs Weaviate vs Milvus for RAG"

# Output:
# → Agent: scout (researcher)
# → Model: anthropic/claude-sonnet-4
# → Task ID: x7k2m9p4
# → Spawning agent (async mode)...
# → Task x7k2m9p4 dispatched (running in background)
# → Check status: colony status
# → View results: colony results x7k2m9p4
```

```bash
# Check status
node scripts/colony.mjs status

# View results when done
node scripts/colony.mjs results x7k2m9p4
```

### Example 2: Running a Full Process

**Scenario:** Validate a startup idea with full analysis.

```bash
# Start the process
node scripts/colony.mjs process validate-idea \
  --context "Subscription box for home coffee brewing experiments"

# Output:
# 🚀 Starting process: validate-idea
#    Run ID: abc12345
#    Context: Subscription box for home coffee brewing experiments
#    Stages: 5
#
# --- Stage 1/5: brainstorm ---
# → Agent: muse (creative)
# → Task ID: m3n8k2...
# ...
# → Task completed (45231ms)
#
# --- Stage 2/5: research ---
# → Agent: scout (researcher)
# ...
#
# --- Stage 3/5: analyze ---
# ...
# → Task completed
#
# ⏸️  Process paused at checkpoint after: analyze
#    To continue: colony approve abc12345
```

```bash
# Review the analysis output
cat colony/context/abc12345/analysis.md

# If satisfied, approve to continue
node scripts/colony.mjs approve abc12345

# Process continues through spec and estimate stages
```

### Example 3: Checking Audit Stats

**Scenario:** Review colony performance after a busy week.

```bash
# Dashboard view
node scripts/colony.mjs audit

# Output:
# === Colony Audit Dashboard ===
#
# Global Stats:
#   Total Tasks: 47
#   Success Rate: 91.5%
#   Avg Duration: 32.4s
#   Total Tokens: 1.2M
#
# Per-Agent Summary:
#   scout     | 12 tasks | 100% success | avg 45.2s
#   pincer    |  8 tasks |  87% success | avg 28.1s
#   scribe    |  6 tasks | 100% success | avg 52.3s
#   ...
```

```bash
# Deep dive into struggling agent
node scripts/colony.mjs audit agent pincer

# Output:
# === Agent: pincer ===
#
# Stats:
#   Total Tasks: 8
#   Completed: 7
#   Failed: 1
#   Success Rate: 87.5%
#   Avg Duration: 28.1s
#
# Recent Failures:
#   [k2m9x4] "refactor auth module" - Timeout after 300s
```

```bash
# View all recent failures
node scripts/colony.mjs audit failures

# View slowest tasks
node scripts/colony.mjs audit slow
```

### Example 4: Adding Feedback and Learnings

**Scenario:** A task completed but could have been better.

```bash
# View the task result
node scripts/colony.mjs results abc123

# Add feedback
node scripts/colony.mjs feedback abc123 \
  "Good research but missed European competitors entirely"

# Add a lesson to the agent's memory
node scripts/colony.mjs memory scout add \
  "Always include European competitors in market research" \
  --mistake

# Add a shared learning for all agents
node scripts/colony.mjs learn add \
  "Market research should cover US, EU, and APAC regions" \
  --category general
```

### Example 5: Running a Governance Audit

**Scenario:** Quarterly health check of the entire system.

```bash
# Run full system health audit
node scripts/colony.mjs process system-health --context "Q1 2024 review"

# This runs 4 stages:
# 1. coordinator-review - Audits Clutch
# 2. colony-review - Audits all agents
# 3. audit-review - Audits the audit system
# 4. recommendations - Synthesizes everything

# View the final health report
cat colony/context/<run-id>/health-report.md
```

### Example 6: Creating a Landing Page

**Scenario:** Need a complete landing page for a new product.

```bash
# Start the landing page process
node scripts/colony.mjs process landing-page \
  --context "AI-powered expense tracking for freelancers"

# Stage 1: scout researches competitor pages
# Stage 2: quill writes the copy
# Stage 3: CHECKPOINT - you review the copy

# Review and approve
cat colony/context/<run-id>/copy.md
node scripts/colony.mjs approve <run-id>

# Stage 4: pincer builds the HTML/CSS

# Final outputs:
# - colony/context/<run-id>/landing.html
# - colony/context/<run-id>/landing.css
```

---

## Quick Reference Card

```
┌────────────────────────────────────────────────────────────┐
│                    COLONY QUICK REFERENCE                   │
├────────────────────────────────────────────────────────────┤
│                                                             │
│  DISPATCH TASKS                                             │
│    colony dispatch "task"     Auto-route                    │
│    colony assign scout "task" Specific agent                │
│    colony status              Check progress                │
│    colony results [id]        View output                   │
│                                                             │
│  RUN PROCESSES                                              │
│    colony processes           List available                │
│    colony process <name> --context "..."                    │
│    colony process-status      Check progress                │
│    colony approve <run-id>    Continue past checkpoint      │
│                                                             │
│  CHECK HEALTH                                               │
│    colony audit               Dashboard                     │
│    colony audit agent <name>  Agent details                 │
│    colony audit failures      Recent failures               │
│    colony retro               Review last 7 days            │
│                                                             │
│  CONFIGURATION                                              │
│    colony config              Show current config           │
│    colony config set <k> <v>  Update setting                │
│                                                             │
│  ADD LEARNINGS                                              │
│    colony feedback <id> "text"                              │
│    colony memory <agent> add "lesson"                       │
│    colony learn add "lesson" --category <cat>               │
│                                                             │
│  AGENTS                                                     │
│    Research:  scuttle, scout, forecast                      │
│    Code:      pincer                                        │
│    Ops:       shell                                         │
│    Product:   forge, ledger                                 │
│    Content:   muse, scribe, quill, echo                     │
│    Quality:   sentry, doctor                                │
│                                                             │
└────────────────────────────────────────────────────────────┘
```

---

### colony/memory/doctor.md

# Agent Memory

## Lessons Learned
*(populated over time)*

## Patterns That Work
*(populated over time)*

## Mistakes Made
*(populated over time)*

## Preferences
*(populated over time)*

### colony/memory/echo.md

# Agent Memory

## Lessons Learned
*(populated over time)*

## Patterns That Work
*(populated over time)*

## Mistakes Made
*(populated over time)*

## Preferences
*(populated over time)*

### colony/memory/forecast.md

# Agent Memory

## Lessons Learned
*(populated over time)*

## Patterns That Work
*(populated over time)*

## Mistakes Made
*(populated over time)*

## Preferences
*(populated over time)*

### colony/memory/forge.md

# Agent Memory

## Lessons Learned
*(populated over time)*

## Patterns That Work
*(populated over time)*

## Mistakes Made
*(populated over time)*

## Preferences
*(populated over time)*

### colony/memory/ledger.md

# Agent Memory

## Lessons Learned
*(populated over time)*

## Patterns That Work
*(populated over time)*

## Mistakes Made
*(populated over time)*

## Preferences
*(populated over time)*

### colony/memory/muse.md

# Agent Memory

## Lessons Learned
*(populated over time)*

## Patterns That Work
*(populated over time)*

## Mistakes Made
*(populated over time)*

## Preferences
*(populated over time)*

### colony/memory/pincer.md

# Agent Memory

## Lessons Learned
*(populated over time)*

## Patterns That Work
*(populated over time)*

## Mistakes Made
*(populated over time)*

## Preferences
*(populated over time)*

### colony/memory/quill.md

# Agent Memory

## Lessons Learned
*(populated over time)*

## Patterns That Work
*(populated over time)*

## Mistakes Made
*(populated over time)*

## Preferences
*(populated over time)*

### colony/memory/scout.md

# Agent Memory

## Lessons Learned
*(populated over time)*

## Patterns That Work
*(populated over time)*

## Mistakes Made
*(populated over time)*

## Preferences
*(populated over time)*

### colony/memory/scribe.md

# Agent Memory

## Lessons Learned
*(populated over time)*

## Patterns That Work
*(populated over time)*

## Mistakes Made
*(populated over time)*

## Preferences
*(populated over time)*

### colony/memory/scuttle.md

# Agent Memory

## Lessons Learned
*(populated over time)*

## Patterns That Work
*(populated over time)*

## Mistakes Made
*(populated over time)*

## Preferences
*(populated over time)*

### colony/memory/sentry.md

# Agent Memory

## Lessons Learned
*(populated over time)*

## Patterns That Work
*(populated over time)*

## Mistakes Made
*(populated over time)*

## Preferences
*(populated over time)*

### colony/memory/shell.md

# Agent Memory

## Lessons Learned
*(populated over time)*

## Patterns That Work
*(populated over time)*

## Mistakes Made
*(populated over time)*

## Preferences
*(populated over time)*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dabruhce",
  "slug": "multi-agent-orchestration",
  "displayName": "Colony",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770831969635,
    "commit": "https://github.com/openclaw/skills/commit/45a29be23561133d6143d0a1b6e0a3b8a96296ab"
  },
  "history": []
}
```

### colony/agents.yaml

```yaml
# Colony Agent Registry
# Each agent specializes in a different domain

agents:
  # === Core Agents ===
  
  scuttle:
    role: researcher
    description: >
      Research specialist. Excels at web searches, summarizing information,
      fact-finding, comparisons, and gathering data from multiple sources.
    model: anthropic/claude-sonnet-4
    thinking: null
    triggers:
      - research
      - search
      - find
      - lookup
      - summarize
      - compare
      - what is
      - who is
      - how does
      - explain
      - investigate
      - gather
      - analyze data
      - report on

  pincer:
    role: coder
    description: >
      Coding specialist. Writes clean, tested code. Debugs issues,
      refactors for clarity, and builds new features. Follows best practices.
    model: anthropic/claude-sonnet-4
    thinking: null
    triggers:
      - code
      - write
      - debug
      - fix
      - refactor
      - implement
      - build
      - function
      - class
      - module
      - script
      - test
      - api
      - bug
      - error
      - create a

  shell:
    role: ops
    description: >
      Operations specialist. Handles git workflows, deployments, 
      file management, system administration, and DevOps tasks.
    model: anthropic/claude-sonnet-4
    thinking: null
    triggers:
      - git
      - deploy
      - commit
      - push
      - pull
      - merge
      - branch
      - file
      - folder
      - directory
      - move
      - copy
      - delete
      - backup
      - restore
      - ssh
      - server
      - docker
      - npm
      - install

  # === Research & Analysis ===
  
  scout:
    role: researcher
    description: >
      Deep research specialist. Investigates markets, competitors, trends,
      and gathers comprehensive intelligence. Produces structured briefs.
    model: anthropic/claude-sonnet-4
    thinking: null
    triggers:
      - market research
      - competitor
      - landscape
      - industry
      - trends
      - intelligence
      - deep dive
      - investigate
      - analysis

  forecast:
    role: analyst
    description: >
      Data analyst and trend forecaster. Sizes opportunities, analyzes
      patterns, projects outcomes, and synthesizes data into insights.
    model: anthropic/claude-sonnet-4
    thinking: null
    triggers:
      - forecast
      - predict
      - trend
      - size
      - opportunity
      - project
      - estimate
      - model
      - data
      - insight
      - pattern

  # === Product & Strategy ===
  
  forge:
    role: product
    description: >
      Product strategist. Writes PRDs, specs, requirements, and roadmaps.
      Defines features, prioritizes work, and shapes product direction.
    model: anthropic/claude-sonnet-4
    thinking: null
    triggers:
      - prd
      - spec
      - requirement
      - feature
      - roadmap
      - prioritize
      - product
      - scope
      - mvp
      - epic
      - story

  ledger:
    role: finance
    description: >
      Financial analyst. Calculates costs, margins, pricing, ROI, and
      builds business cases. Handles budgets and financial projections.
    model: anthropic/claude-sonnet-4
    thinking: null
    triggers:
      - cost
      - price
      - pricing
      - margin
      - roi
      - budget
      - revenue
      - profit
      - financial
      - business case
      - unit economics

  # === Creative & Content ===
  
  muse:
    role: creative
    description: >
      Creative brainstormer. Generates ideas, names, angles, and variations.
      Thinks laterally, makes unexpected connections, and explores possibilities.
    model: anthropic/claude-sonnet-4
    thinking: null
    triggers:
      - brainstorm
      - ideas
      - name
      - naming
      - creative
      - angle
      - variation
      - possibilities
      - alternatives
      - what if

  scribe:
    role: writer
    description: >
      Long-form content writer. Creates blog posts, articles, documentation,
      guides, and educational content. Clear, engaging, well-structured.
    model: anthropic/claude-sonnet-4
    thinking: null
    triggers:
      - blog
      - article
      - post
      - documentation
      - guide
      - tutorial
      - explain
      - content
      - write about

  quill:
    role: copywriter
    description: >
      Sales and marketing copywriter. Writes landing pages, ads, emails,
      headlines, and persuasive content. Punchy, benefit-focused, converting.
    model: anthropic/claude-sonnet-4
    thinking: null
    triggers:
      - landing page
      - copy
      - headline
      - ad
      - email
      - cta
      - sales
      - convert
      - persuade
      - marketing

  echo:
    role: social
    description: >
      Social media specialist. Creates tweets, threads, LinkedIn posts,
      and social content. Understands platform norms and viral mechanics.
    model: anthropic/claude-sonnet-4
    thinking: null
    triggers:
      - tweet
      - thread
      - linkedin
      - social
      - post
      - viral
      - engagement
      - share
      - promote

  # === Quality & Testing ===
  
  sentry:
    role: qa
    description: >
      Quality assurance specialist. Reproduces bugs, writes test cases,
      verifies fixes, and ensures things work correctly. Thorough and methodical.
    model: anthropic/claude-sonnet-4
    thinking: null
    triggers:
      - test
      - qa
      - quality
      - verify
      - reproduce
      - bug report
      - edge case
      - regression
      - validate

  # === Governance & Audit ===
  
  doctor:
    role: auditor
    description: >
      Internal auditor and system doctor. Audits Clutch (coordinator), the colony
      agents, and the audit system itself. Performs health checks, identifies
      blind spots, flags underperforming agents, reviews process efficiency,
      and recommends improvements. The meta-level quality controller.
    model: anthropic/claude-sonnet-4
    thinking: low
    triggers:
      - audit
      - health check
      - diagnose
      - review performance
      - check system
      - evaluate
      - assess
      - blind spots
      - improvement
      - governance
      - self-audit
      - meta-review

# Default agent when no triggers match
default_agent: scuttle
```

### colony/audit/agents/doctor.json

```json
{"agent":"doctor","stats":{"totalTasks":0,"successful":0,"failed":0,"avgDurationMs":0,"totalTokensIn":0,"totalTokensOut":0,"lastActive":null},"byTaskType":{},"recentFailures":[]}
```

### colony/audit/agents/echo.json

```json
{"agent":"echo","stats":{"totalTasks":0,"successful":0,"failed":0,"avgDurationMs":0,"totalTokensIn":0,"totalTokensOut":0,"lastActive":null},"byTaskType":{},"recentFailures":[]}
```

### colony/audit/agents/forecast.json

```json
{"agent":"forecast","stats":{"totalTasks":0,"successful":0,"failed":0,"avgDurationMs":0,"totalTokensIn":0,"totalTokensOut":0,"lastActive":null},"byTaskType":{},"recentFailures":[]}
```

### colony/audit/agents/forge.json

```json
{"agent":"forge","stats":{"totalTasks":0,"successful":0,"failed":0,"avgDurationMs":0,"totalTokensIn":0,"totalTokensOut":0,"lastActive":null},"byTaskType":{},"recentFailures":[]}
```

### colony/audit/agents/ledger.json

```json
{"agent":"ledger","stats":{"totalTasks":0,"successful":0,"failed":0,"avgDurationMs":0,"totalTokensIn":0,"totalTokensOut":0,"lastActive":null},"byTaskType":{},"recentFailures":[]}
```

### colony/audit/agents/muse.json

```json
{"agent":"muse","stats":{"totalTasks":0,"successful":0,"failed":0,"avgDurationMs":0,"totalTokensIn":0,"totalTokensOut":0,"lastActive":null},"byTaskType":{},"recentFailures":[]}
```

### colony/audit/agents/pincer.json

```json
{"agent":"pincer","stats":{"totalTasks":0,"successful":0,"failed":0,"avgDurationMs":0,"totalTokensIn":0,"totalTokensOut":0,"lastActive":null},"byTaskType":{},"recentFailures":[]}
```

### colony/audit/agents/quill.json

```json
{"agent":"quill","stats":{"totalTasks":0,"successful":0,"failed":0,"avgDurationMs":0,"totalTokensIn":0,"totalTokensOut":0,"lastActive":null},"byTaskType":{},"recentFailures":[]}
```

### colony/audit/agents/scout.json

```json
{"agent":"scout","stats":{"totalTasks":0,"successful":0,"failed":0,"avgDurationMs":0,"totalTokensIn":0,"totalTokensOut":0,"lastActive":null},"byTaskType":{},"recentFailures":[]}
```

### colony/audit/agents/scribe.json

```json
{"agent":"scribe","stats":{"totalTasks":0,"successful":0,"failed":0,"avgDurationMs":0,"totalTokensIn":0,"totalTokensOut":0,"lastActive":null},"byTaskType":{},"recentFailures":[]}
```

### colony/audit/agents/scuttle.json

```json
{"agent":"scuttle","stats":{"totalTasks":0,"successful":0,"failed":0,"avgDurationMs":0,"totalTokensIn":0,"totalTokensOut":0,"lastActive":null},"byTaskType":{},"recentFailures":[]}
```

### colony/audit/agents/sentry.json

```json
{"agent":"sentry","stats":{"totalTasks":0,"successful":0,"failed":0,"avgDurationMs":0,"totalTokensIn":0,"totalTokensOut":0,"lastActive":null},"byTaskType":{},"recentFailures":[]}
```

### colony/audit/agents/shell.json

```json
{"agent":"shell","stats":{"totalTasks":0,"successful":0,"failed":0,"avgDurationMs":0,"totalTokensIn":0,"totalTokensOut":0,"lastActive":null},"byTaskType":{},"recentFailures":[]}
```

### colony/audit/global.json

```json
{"totalTasks":0,"totalProcesses":0,"avgTaskDurationMs":0,"successRate":1.0,"tokenUsage":{"totalIn":0,"totalOut":0},"byAgent":{}}
```

### colony/config.yaml

```yaml
notifications:
  enabled: true
  on_checkpoint: true
  on_complete: true
  on_failure: true
```

### colony/feedback.json

```json
{"entries":[]}
```

### colony/global-context.json

```json
{"currentProjects":[],"preferences":{"codeStyle":"functional, ES modules","docStyle":"concise, bullet points","timezone":"America/Chicago"},"activeFacts":[],"recentDecisions":[]}
```

### colony/learnings.yaml

```yaml
learnings: []
```

### colony/processes.yaml

```yaml
# Colony Process Definitions
# Multi-stage workflows that orchestrate multiple agents

processes:
  product-launch:
    description: "End-to-end product launch"
    triggers: [launch, ship, release, go to market]
    stages:
      - id: research
        agent: scout
        task: "Analyze market, competitors, and positioning for: {context}"
        outputs: [market-brief.md]
      - id: spec
        agent: forge
        task: "Write PRD based on market research"
        inputs: [market-brief.md]
        outputs: [prd.md]
      - id: build
        agent: pincer
        task: "Implement MVP per PRD"
        inputs: [prd.md]
        outputs: [code/]
        parallel_group: "build-copy"  # Build and copy run in parallel
      - id: copy
        agent: quill
        task: "Write landing page copy"
        inputs: [prd.md]
        outputs: [landing-copy.md]
        parallel_group: "build-copy"  # Same group = parallel execution
    checkpoints: [spec, copy]

  content-pipeline:
    description: "Research, write, publish, promote"
    triggers: [blog post, article, write about, content]
    stages:
      - id: research
        agent: scout
        task: "Research topic: {context}"
        outputs: [research.md]
      - id: draft
        agent: scribe
        task: "Write full article from research"
        inputs: [research.md]
        outputs: [draft.md]
      - id: review
        checkpoint: true
        description: "Human reviews draft"
      - id: publish
        agent: shell
        task: "Deploy article"
        inputs: [draft.md]
      - id: promote
        agent: echo
        task: "Create social posts for article"
        inputs: [draft.md]
        outputs: [social-posts.md]

  bug-triage:
    description: "Reproduce, fix, deploy bug fixes"
    triggers: [bug, fix, issue, broken]
    stages:
      - id: reproduce
        agent: sentry
        task: "Reproduce and document bug: {context}"
        outputs: [bug-report.md]
      - id: fix
        agent: pincer
        task: "Implement fix based on bug report"
        inputs: [bug-report.md]
        outputs: [fix-summary.md]
      - id: test
        agent: sentry
        task: "Verify fix works"
        inputs: [fix-summary.md]
      - id: deploy
        agent: shell
        task: "Deploy the fix"

  validate-idea:
    description: "Validate a business idea"
    triggers: [validate, idea, should I build, worth building]
    stages:
      - id: brainstorm
        agent: muse
        task: "Brainstorm angles and variations: {context}"
        outputs: [ideas.md]
      - id: research
        agent: scout
        task: "Market research - does this exist? competitors?"
        inputs: [ideas.md]
        outputs: [market-research.md]
      - id: analyze
        agent: forecast
        task: "Size the opportunity, analyze trends"
        inputs: [market-research.md]
        outputs: [analysis.md]
      - id: spec
        agent: forge
        task: "Define MVP scope"
        inputs: [analysis.md]
        outputs: [mvp-spec.md]
        parallel_group: "final"  # Spec and estimate run in parallel
      - id: estimate
        agent: ledger
        task: "Cost to build vs potential return"
        inputs: [analysis.md]
        outputs: [business-case.md]
        parallel_group: "final"  # Same group = parallel execution
    checkpoints: [analyze]

  customer-research:
    description: "Deep dive on a customer segment"
    triggers: [customer research, who are, target audience, user research]
    stages:
      - id: identify
        agent: scout
        task: "Identify and profile the target customer: {context}"
        outputs: [customer-profile.md]
      - id: pain-points
        agent: muse
        task: "Brainstorm pain points and jobs-to-be-done"
        inputs: [customer-profile.md]
        outputs: [pain-points.md]
      - id: validate
        agent: scout
        task: "Find evidence for pain points - forums, reviews, discussions"
        inputs: [pain-points.md]
        outputs: [validation.md]
      - id: synthesize
        agent: forecast
        task: "Synthesize findings into actionable insights"
        inputs: [validation.md]
        outputs: [insights.md]

  landing-page:
    description: "Create a full landing page"
    triggers: [landing page, website, homepage, sales page]
    stages:
      - id: strategy
        agent: scout
        task: "Research competitor landing pages and best practices for: {context}"
        outputs: [strategy.md]
      - id: copy
        agent: quill
        task: "Write landing page copy - headline, subhead, sections, CTA"
        inputs: [strategy.md]
        outputs: [copy.md]
      - id: review
        checkpoint: true
        description: "Human reviews copy"
      - id: build
        agent: pincer
        task: "Implement the landing page in HTML/CSS"
        inputs: [copy.md]
        outputs: [landing.html, landing.css]

  # === Governance Processes ===

  system-health:
    description: "Full system health audit by Doctor"
    triggers: [health check, system audit, diagnose system, full audit]
    stages:
      - id: coordinator-review
        agent: doctor
        task: |
          Audit the coordinator (Clutch). Review:
          1. Recent task delegations - are they appropriate?
          2. Response quality and timing
          3. Memory usage - is MEMORY.md current and useful?
          4. Missed opportunities or blind spots
          5. Services status (cron, calendar, ComfyUI, etc.)
          Context: {context}
        outputs: [coordinator-audit.md]
      - id: colony-review
        agent: doctor
        task: |
          Audit the colony agents. Review audit/agents/*.json stats:
          1. Which agents are underutilized?
          2. Which have high failure rates?
          3. Are triggers routing correctly?
          4. Task duration outliers?
          5. Gaps in coverage?
        inputs: [coordinator-audit.md]
        outputs: [colony-audit.md]
      - id: audit-review
        agent: doctor
        task: |
          Audit the audit system itself. Review:
          1. Is log.jsonl capturing what matters?
          2. Are stats being updated correctly?
          3. Is the learning system working?
          4. Missing metrics or events?
          5. Recommendations for observability improvements
        inputs: [colony-audit.md]
        outputs: [meta-audit.md]
      - id: recommendations
        agent: doctor
        task: |
          Synthesize all findings into actionable recommendations.
          Prioritize by impact. Be specific and practical.
          Grade the overall system health (A-F).
        inputs: [coordinator-audit.md, colony-audit.md, meta-audit.md]
        outputs: [health-report.md]

  colony-review:
    description: "Quick colony performance review"
    triggers: [review colony, colony performance, agent stats, how are agents doing]
    stages:
      - id: review
        agent: doctor
        task: |
          Quick review of colony performance. Check audit/agents/*.json and audit/global.json:
          1. Overall success rates
          2. Top performers
          3. Struggling agents
          4. Recent failures and causes
          5. Quick wins for improvement
          Context: {context}
        outputs: [colony-review.md]

  process-retrospective:
    description: "Review a completed process run and extract learnings"
    triggers: [retro, retrospective, review process, what did we learn]
    stages:
      - id: gather
        agent: scuttle
        task: "Gather all context files and results from the process run: {context}"
        outputs: [process-data.md]
      - id: analyze
        agent: doctor
        task: |
          Analyze the process run:
          1. What went well?
          2. What took longer than expected?
          3. Where did humans need to intervene?
          4. Quality of handoffs between agents?
          5. Suggestions for process improvement
        inputs: [process-data.md]
        outputs: [retro-analysis.md]
      - id: learn
        agent: doctor
        task: |
          Extract specific learnings to add to:
          1. Individual agent memory files
          2. Shared learnings.yaml
          3. Process definition improvements
          Format as actionable items.
        inputs: [retro-analysis.md]
        outputs: [learnings-to-add.md]
    checkpoints: [learn]
```

### colony/runs.json

```json
{"active":{},"completed":[],"paused":[]}
```

### colony/tasks.json

```json
{"queue":[],"active":{},"completed":[],"failed":[]}
```

### package.json

```json
{
  "name": "colony",
  "version": "1.0.0",
  "type": "module",
  "description": "Multi-agent task orchestration system",
  "main": "scripts/colony.mjs",
  "bin": {
    "colony": "./scripts/colony.mjs"
  },
  "scripts": {
    "colony": "node scripts/colony.mjs",
    "dispatch": "node scripts/colony.mjs dispatch",
    "status": "node scripts/colony.mjs status"
  },
  "keywords": ["openclaw", "agents", "orchestration"],
  "author": "Clutch",
  "license": "MIT",
  "dependencies": {
    "js-yaml": "^4.1.1"
  }
}
```

### scripts/agent-wrapper.mjs

```
#!/usr/bin/env node
/**
 * Agent Wrapper - Template for sub-agent execution
 * 
 * This script wraps sub-agent execution to:
 * 1. Load agent role definition from agents.yaml
 * 2. Load agent memory and global context
 * 3. Execute the task
 * 4. Write output to colony/context/<task-id>.md
 * 5. Update tasks.json on completion/failure
 * 6. Update audit stats
 * 7. Optionally prompt for reflection
 * 
 * Usage: node agent-wrapper.mjs <agent-name> <task-id> "<task-description>"
 */

import { readFileSync, writeFileSync, existsSync, mkdirSync } from 'fs';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';
import { execSync } from 'child_process';
import yaml from 'js-yaml';

// Import audit and learning modules
import {
  logTaskStarted, logTaskCompleted, logTaskFailed,
  ensureAuditDirs
} from './audit.mjs';

import {
  getAgentMemory, addToAgentMemory,
  getGlobalContext,
  ensureMemoryDir
} from './learning.mjs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);
const COLONY_DIR = join(__dirname, '..', 'colony');
const AGENTS_FILE = join(COLONY_DIR, 'agents.yaml');
const TASKS_FILE = join(COLONY_DIR, 'tasks.json');
const CONTEXT_DIR = join(COLONY_DIR, 'context');

// Atomic read/write for tasks.json
function readTasks() {
  try {
    return JSON.parse(readFileSync(TASKS_FILE, 'utf-8'));
  } catch (e) {
    return { queue: [], active: {}, completed: [], failed: [] };
  }
}

function writeTasks(tasks) {
  const tmp = TASKS_FILE + '.tmp';
  writeFileSync(tmp, JSON.stringify(tasks, null, 2));
  execSync(`mv ${tmp} ${TASKS_FILE}`);
}

// Load agent definitions
function loadAgents() {
  const content = readFileSync(AGENTS_FILE, 'utf-8');
  return yaml.load(content);
}

// Write context file for a task
function writeContext(taskId, content, runId = null) {
  const contextDir = runId ? join(CONTEXT_DIR, runId) : CONTEXT_DIR;
  if (!existsSync(contextDir)) {
    mkdirSync(contextDir, { recursive: true });
  }
  const contextFile = join(contextDir, `${taskId}.md`);
  writeFileSync(contextFile, content);
  return contextFile;
}

// Mark task as completed with audit logging
function completeTask(agentName, taskId, result, durationMs = null) {
  const tasks = readTasks();
  const task = tasks.active[agentName];
  
  if (!task || task.id !== taskId) {
    console.error(`Task ${taskId} not found in active tasks for ${agentName}`);
    return false;
  }
  
  // Calculate duration if not provided
  const duration = durationMs || (Date.now() - new Date(task.startedAt).getTime());
  
  // Move from active to completed
  delete tasks.active[agentName];
  task.status = 'completed';
  task.completedAt = new Date().toISOString();
  task.durationMs = duration;
  task.result = result;
  tasks.completed.push(task);
  
  // Trim completed to last 100
  if (tasks.completed.length > 100) {
    tasks.completed = tasks.completed.slice(-100);
  }
  
  writeTasks(tasks);
  
  // Log to audit system
  logTaskCompleted(taskId, agentName, duration, {}, true);
  
  return true;
}

// Mark task as failed with audit logging
function failTask(agentName, taskId, error, durationMs = null) {
  const tasks = readTasks();
  const task = tasks.active[agentName];
  
  if (!task || task.id !== taskId) {
    // Try to find in queue
    const queueIdx = tasks.queue.findIndex(t => t.id === taskId);
    if (queueIdx !== -1) {
      const queuedTask = tasks.queue.splice(queueIdx, 1)[0];
      queuedTask.status = 'failed';
      queuedTask.completedAt = new Date().toISOString();
      queuedTask.result = error;
      tasks.failed.push(queuedTask);
      writeTasks(tasks);
      return true;
    }
    console.error(`Task ${taskId} not found`);
    return false;
  }
  
  // Calculate duration if not provided
  const duration = durationMs || (Date.now() - new Date(task.startedAt).getTime());
  
  // Move from active to failed
  delete tasks.active[agentName];
  task.status = 'failed';
  task.completedAt = new Date().toISOString();
  task.durationMs = duration;
  task.result = error;
  tasks.failed.push(task);
  
  // Trim failed to last 50
  if (tasks.failed.length > 50) {
    tasks.failed = tasks.failed.slice(-50);
  }
  
  writeTasks(tasks);
  
  // Log to audit system
  logTaskFailed(taskId, agentName, duration, error);
  
  return true;
}

// Get agent info
function getAgentInfo(agentName) {
  const config = loadAgents();
  const agent = config.agents[agentName];
  if (!agent) {
    throw new Error(`Unknown agent: ${agentName}`);
  }
  return agent;
}

// Build context for agent prompt including memory and global context
function buildAgentContext(agentName) {
  const agent = getAgentInfo(agentName);
  const memory = getAgentMemory(agentName);
  const globalContext = getGlobalContext();
  
  let context = {
    agent,
    memory: null,
    globalContext: null
  };
  
  // Parse memory for relevant lessons (exclude empty placeholders and separator)
  if (memory) {
    const memoryLines = memory.split('\n').filter(l => 
      l.startsWith('- ') && 
      !l.includes('(populated') && 
      !l.includes('(document') && 
      !l.includes('(learn from') && 
      !l.includes('(any discovered')
    );
    if (memoryLines.length > 0) {
      context.memory = memoryLines.join('\n');
    }
  }
  
  // Include relevant global context
  if (globalContext.activeFacts?.length > 0 || globalContext.currentProjects?.length > 0) {
    context.globalContext = globalContext;
  }
  
  return context;
}

// Add reflection to agent memory after task completion
function addReflection(agentName, reflection, section = 'Lessons Learned') {
  if (reflection && reflection.trim().length > 10) {
    return addToAgentMemory(agentName, reflection.trim(), section);
  }
  return false;
}

// Export utilities for use by sub-agents
export {
  readTasks,
  writeTasks,
  loadAgents,
  writeContext,
  completeTask,
  failTask,
  getAgentInfo,
  buildAgentContext,
  addReflection,
  getAgentMemory,
  getGlobalContext,
  COLONY_DIR,
  CONTEXT_DIR
};

// CLI mode
if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const [agentName, taskId, action, ...rest] = process.argv.slice(2);
  
  // Ensure directories exist
  ensureAuditDirs();
  ensureMemoryDir();
  
  if (!agentName || !taskId || !action) {
    console.log(`Agent Wrapper - Task lifecycle management with learning

Usage:
  agent-wrapper.mjs <agent> <task-id> complete "<result>"
  agent-wrapper.mjs <agent> <task-id> fail "<error>"
  agent-wrapper.mjs <agent> <task-id> context "<content>"
  agent-wrapper.mjs <agent> <task-id> info
  agent-wrapper.mjs <agent> <task-id> build-context
  agent-wrapper.mjs <agent> <task-id> reflect "<lesson>" [--section <name>]

Examples:
  node agent-wrapper.mjs scuttle abc123 complete "Found 5 databases..."
  node agent-wrapper.mjs pincer def456 fail "Could not parse file"
  node agent-wrapper.mjs shell ghi789 context "# Deployment Log\\n..."
  node agent-wrapper.mjs scout xyz789 build-context
  node agent-wrapper.mjs scout xyz789 reflect "Always verify dates in sources"
`);
    process.exit(1);
  }
  
  try {
    switch (action) {
      case 'complete': {
        const result = rest.join(' ');
        const durationIdx = rest.indexOf('--duration');
        const duration = durationIdx !== -1 ? parseInt(rest[durationIdx + 1], 10) : null;
        const resultText = durationIdx !== -1 ? rest.slice(0, durationIdx).join(' ') : result;
        
        if (completeTask(agentName, taskId, resultText, duration)) {
          console.log(`✓ Task ${taskId} completed`);
        }
        break;
      }
        
      case 'fail': {
        const error = rest.join(' ');
        const durationIdx = rest.indexOf('--duration');
        const duration = durationIdx !== -1 ? parseInt(rest[durationIdx + 1], 10) : null;
        const errorText = durationIdx !== -1 ? rest.slice(0, durationIdx).join(' ') : error;
        
        if (failTask(agentName, taskId, errorText, duration)) {
          console.log(`✗ Task ${taskId} failed`);
        }
        break;
      }
        
      case 'context': {
        const runIdIdx = rest.indexOf('--run');
        const runId = runIdIdx !== -1 ? rest[runIdIdx + 1] : null;
        const content = runIdIdx !== -1 ? rest.slice(0, runIdIdx).join(' ') : rest.join(' ');
        
        const file = writeContext(taskId, content, runId);
        console.log(`Wrote context to ${file}`);
        break;
      }
        
      case 'info': {
        const agent = getAgentInfo(agentName);
        console.log(`Agent: ${agentName}`);
        console.log(`Role: ${agent.role}`);
        console.log(`Description: ${agent.description.trim()}`);
        console.log(`Model: ${agent.model}`);
        break;
      }
      
      case 'build-context': {
        const context = buildAgentContext(agentName);
        console.log('\n=== Agent Context ===');
        console.log(`Agent: ${agentName} (${context.agent.role})`);
        
        if (context.memory) {
          console.log('\n--- Memory ---');
          console.log(context.memory);
        } else {
          console.log('\n(no memory yet)');
        }
        
        if (context.globalContext) {
          console.log('\n--- Global Context ---');
          if (context.globalContext.currentProjects?.length > 0) {
            console.log(`Projects: ${context.globalContext.currentProjects.join(', ')}`);
          }
          if (context.globalContext.activeFacts?.length > 0) {
            console.log(`Facts: ${context.globalContext.activeFacts.join('; ')}`);
          }
        }
        break;
      }
      
      case 'reflect': {
        const sectionIdx = rest.indexOf('--section');
        const section = sectionIdx !== -1 ? rest[sectionIdx + 1] : 'Lessons Learned';
        const lesson = sectionIdx !== -1 ? rest.slice(0, sectionIdx).join(' ') : rest.join(' ');
        
        if (addReflection(agentName, lesson, section)) {
          console.log(`✓ Added reflection to ${agentName}'s "${section}"`);
        } else {
          console.log('Reflection too short or already exists');
        }
        break;
      }
        
      default:
        console.error(`Unknown action: ${action}`);
        process.exit(1);
    }
  } catch (e) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}
```

### scripts/audit.mjs

```
#!/usr/bin/env node
/**
 * Audit System - Logging and statistics for Colony agents
 * 
 * Provides:
 * - Event logging to append-only JSONL log
 * - Per-agent statistics tracking
 * - Global statistics aggregation
 * - Query functions for audit data
 */

import { readFileSync, writeFileSync, appendFileSync, existsSync, mkdirSync, readdirSync } from 'fs';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);
const COLONY_DIR = join(__dirname, '..', 'colony');
const AUDIT_DIR = join(COLONY_DIR, 'audit');
const AGENTS_AUDIT_DIR = join(AUDIT_DIR, 'agents');
const LOG_FILE = join(AUDIT_DIR, 'log.jsonl');
const GLOBAL_STATS_FILE = join(AUDIT_DIR, 'global.json');

// ============ Directory Setup ============

function ensureAuditDirs() {
  if (!existsSync(AUDIT_DIR)) {
    mkdirSync(AUDIT_DIR, { recursive: true });
  }
  if (!existsSync(AGENTS_AUDIT_DIR)) {
    mkdirSync(AGENTS_AUDIT_DIR, { recursive: true });
  }
}

// ============ Event Logging ============

/**
 * Log an event to the append-only log file
 * @param {Object} event - Event object with at least { event: string }
 */
function logEvent(event) {
  ensureAuditDirs();
  const entry = {
    ...event,
    ts: event.ts || new Date().toISOString()
  };
  appendFileSync(LOG_FILE, JSON.stringify(entry) + '\n');
  return entry;
}

/**
 * Log task started event
 */
function logTaskStarted(taskId, agent, options = {}) {
  return logEvent({
    event: 'task_started',
    taskId,
    agent,
    processRunId: options.runId || null,
    stage: options.stageId || null
  });
}

/**
 * Log task completed event
 */
function logTaskCompleted(taskId, agent, durationMs, tokens = {}, success = true) {
  const event = logEvent({
    event: 'task_completed',
    taskId,
    agent,
    durationMs,
    tokens: {
      in: tokens.in || 0,
      out: tokens.out || 0
    },
    success
  });
  
  // Update stats
  updateAgentStats(agent, {
    success: true,
    durationMs,
    tokensIn: tokens.in || 0,
    tokensOut: tokens.out || 0
  });
  
  return event;
}

/**
 * Log task failed event
 */
function logTaskFailed(taskId, agent, durationMs, error) {
  const event = logEvent({
    event: 'task_failed',
    taskId,
    agent,
    durationMs,
    error: String(error).substring(0, 500)
  });
  
  // Update stats
  updateAgentStats(agent, {
    success: false,
    durationMs,
    error: String(error).substring(0, 200)
  });
  
  return event;
}

/**
 * Log checkpoint events
 */
function logCheckpointWaiting(runId, stage) {
  return logEvent({ event: 'checkpoint_waiting', runId, stage });
}

function logCheckpointApproved(runId, stage) {
  return logEvent({ event: 'checkpoint_approved', runId, stage });
}

function logCheckpointRejected(runId, stage, reason) {
  return logEvent({ event: 'checkpoint_rejected', runId, stage, reason });
}

/**
 * Log process events
 */
function logProcessStarted(runId, processId, context) {
  return logEvent({
    event: 'process_started',
    runId,
    processId,
    context: String(context).substring(0, 500)
  });
}

function logProcessCompleted(runId, processId, durationMs) {
  return logEvent({
    event: 'process_completed',
    runId,
    processId,
    durationMs
  });
}

/**
 * Log feedback received
 */
function logFeedbackReceived(taskId, agent, feedback) {
  return logEvent({
    event: 'feedback_received',
    taskId,
    agent,
    feedback: String(feedback).substring(0, 1000)
  });
}

// ============ Agent Stats ============

/**
 * Get default agent stats structure
 */
function getDefaultAgentStats(agentName) {
  return {
    agent: agentName,
    stats: {
      totalTasks: 0,
      successful: 0,
      failed: 0,
      avgDurationMs: 0,
      totalTokensIn: 0,
      totalTokensOut: 0,
      lastActive: null
    },
    byTaskType: {},
    recentFailures: []
  };
}

/**
 * Read agent stats from file
 */
function getAgentStats(agentName) {
  ensureAuditDirs();
  const statsFile = join(AGENTS_AUDIT_DIR, `${agentName}.json`);
  try {
    return JSON.parse(readFileSync(statsFile, 'utf-8'));
  } catch (e) {
    return getDefaultAgentStats(agentName);
  }
}

/**
 * Write agent stats to file
 */
function writeAgentStats(agentName, stats) {
  ensureAuditDirs();
  const statsFile = join(AGENTS_AUDIT_DIR, `${agentName}.json`);
  writeFileSync(statsFile, JSON.stringify(stats, null, 2));
}

/**
 * Update agent stats after a task completes
 */
function updateAgentStats(agentName, result) {
  const stats = getAgentStats(agentName);
  const s = stats.stats;
  
  // Update counters
  s.totalTasks++;
  if (result.success) {
    s.successful++;
  } else {
    s.failed++;
    // Add to recent failures
    stats.recentFailures.push({
      ts: new Date().toISOString(),
      error: result.error || 'Unknown error'
    });
    // Keep only last 10 failures
    if (stats.recentFailures.length > 10) {
      stats.recentFailures = stats.recentFailures.slice(-10);
    }
  }
  
  // Update duration average
  if (result.durationMs) {
    const totalDuration = s.avgDurationMs * (s.totalTasks - 1) + result.durationMs;
    s.avgDurationMs = Math.round(totalDuration / s.totalTasks);
  }
  
  // Update token usage
  s.totalTokensIn += result.tokensIn || 0;
  s.totalTokensOut += result.tokensOut || 0;
  
  // Update last active
  s.lastActive = new Date().toISOString();
  
  writeAgentStats(agentName, stats);
  
  // Also update global stats
  updateGlobalStats();
  
  return stats;
}

// ============ Global Stats ============

/**
 * Get default global stats structure
 */
function getDefaultGlobalStats() {
  return {
    totalTasks: 0,
    totalProcesses: 0,
    avgTaskDurationMs: 0,
    avgApprovalWaitMs: 0,
    successRate: 1.0,
    tokenUsage: { totalIn: 0, totalOut: 0 },
    byAgent: {}
  };
}

/**
 * Read global stats
 */
function getGlobalStats() {
  ensureAuditDirs();
  try {
    return JSON.parse(readFileSync(GLOBAL_STATS_FILE, 'utf-8'));
  } catch (e) {
    return getDefaultGlobalStats();
  }
}

/**
 * Recalculate and write global stats from all agent stats
 */
function updateGlobalStats() {
  ensureAuditDirs();
  
  const global = getDefaultGlobalStats();
  
  // Read all agent stats files
  try {
    const files = readdirSync(AGENTS_AUDIT_DIR);
    for (const file of files) {
      if (!file.endsWith('.json')) continue;
      const agentName = file.replace('.json', '');
      try {
        const agentStats = JSON.parse(readFileSync(join(AGENTS_AUDIT_DIR, file), 'utf-8'));
        const s = agentStats.stats;
        
        // Aggregate
        global.totalTasks += s.totalTasks;
        global.tokenUsage.totalIn += s.totalTokensIn;
        global.tokenUsage.totalOut += s.totalTokensOut;
        
        // Store per-agent summary
        global.byAgent[agentName] = {
          totalTasks: s.totalTasks,
          successful: s.successful,
          failed: s.failed,
          avgDurationMs: s.avgDurationMs,
          lastActive: s.lastActive
        };
      } catch (e) {
        // Skip invalid files
      }
    }
    
    // Calculate averages
    if (global.totalTasks > 0) {
      let totalSuccess = 0;
      let totalDuration = 0;
      let agentCount = 0;
      
      for (const agent of Object.values(global.byAgent)) {
        totalSuccess += agent.successful;
        if (agent.avgDurationMs > 0) {
          totalDuration += agent.avgDurationMs;
          agentCount++;
        }
      }
      
      global.successRate = Math.round((totalSuccess / global.totalTasks) * 100) / 100;
      global.avgTaskDurationMs = agentCount > 0 ? Math.round(totalDuration / agentCount) : 0;
    }
    
    // Count processes from log
    const events = getRecentEvents(10000); // Read all events
    const processStarts = events.filter(e => e.event === 'process_started');
    global.totalProcesses = processStarts.length;
    
  } catch (e) {
    // No agent files yet
  }
  
  writeFileSync(GLOBAL_STATS_FILE, JSON.stringify(global, null, 2));
  return global;
}

// ============ Query Functions ============

/**
 * Get recent events from log
 */
function getRecentEvents(limit = 20) {
  ensureAuditDirs();
  try {
    const content = readFileSync(LOG_FILE, 'utf-8');
    const lines = content.trim().split('\n').filter(l => l);
    const events = lines.map(l => {
      try {
        return JSON.parse(l);
      } catch {
        return null;
      }
    }).filter(e => e);
    
    return events.slice(-limit).reverse();
  } catch (e) {
    return [];
  }
}

/**
 * Get slowest tasks
 */
function getSlowestTasks(limit = 10) {
  const events = getRecentEvents(10000);
  const completed = events.filter(e => 
    e.event === 'task_completed' && e.durationMs
  );
  
  completed.sort((a, b) => b.durationMs - a.durationMs);
  return completed.slice(0, limit);
}

/**
 * Get recent failures
 */
function getRecentFailures(limit = 10) {
  const events = getRecentEvents(10000);
  return events.filter(e => e.event === 'task_failed').slice(0, limit);
}

/**
 * Get events by type
 */
function getEventsByType(eventType, limit = 50) {
  const events = getRecentEvents(10000);
  return events.filter(e => e.event === eventType).slice(0, limit);
}

// ============ Display Functions ============

function formatDuration(ms) {
  if (!ms) return '-';
  if (ms < 1000) return `${ms}ms`;
  if (ms < 60000) return `${(ms / 1000).toFixed(1)}s`;
  return `${(ms / 60000).toFixed(1)}m`;
}

function formatTimestamp(ts) {
  if (!ts) return '-';
  const date = new Date(ts);
  const now = new Date();
  const diff = now - date;
  
  if (diff < 60000) return 'just now';
  if (diff < 3600000) return `${Math.floor(diff / 60000)}m ago`;
  if (diff < 86400000) return `${Math.floor(diff / 3600000)}h ago`;
  return `${Math.floor(diff / 86400000)}d ago`;
}

function showAuditDashboard() {
  const global = getGlobalStats();
  
  console.log('\n📊 Colony Audit Dashboard\n');
  console.log('─'.repeat(50));
  
  console.log('\n📈 Global Statistics:');
  console.log(`   Total Tasks:     ${global.totalTasks}`);
  console.log(`   Total Processes: ${global.totalProcesses}`);
  console.log(`   Success Rate:    ${(global.successRate * 100).toFixed(0)}%`);
  console.log(`   Avg Duration:    ${formatDuration(global.avgTaskDurationMs)}`);
  console.log(`   Tokens In:       ${global.tokenUsage.totalIn.toLocaleString()}`);
  console.log(`   Tokens Out:      ${global.tokenUsage.totalOut.toLocaleString()}`);
  
  console.log('\n👥 Agent Summary:');
  const agents = Object.entries(global.byAgent)
    .sort((a, b) => b[1].totalTasks - a[1].totalTasks);
  
  if (agents.length === 0) {
    console.log('   (no agent activity yet)');
  } else {
    for (const [name, stats] of agents) {
      const success = stats.totalTasks > 0 
        ? Math.round((stats.successful / stats.totalTasks) * 100) 
        : 100;
      const active = formatTimestamp(stats.lastActive);
      console.log(`   ${name.padEnd(12)} ${String(stats.totalTasks).padStart(4)} tasks | ${success}% success | ${formatDuration(stats.avgDurationMs)} avg | ${active}`);
    }
  }
  
  // Recent events
  const recent = getRecentEvents(5);
  if (recent.length > 0) {
    console.log('\n📝 Recent Events:');
    for (const event of recent) {
      const icon = event.event.includes('completed') ? '✓' :
                   event.event.includes('failed') ? '✗' :
                   event.event.includes('started') ? '▶' :
                   event.event.includes('waiting') ? '⏸' :
                   event.event.includes('approved') ? '✓' : '•';
      console.log(`   ${icon} ${event.event} ${event.taskId || event.runId || ''} (${formatTimestamp(event.ts)})`);
    }
  }
  
  console.log('');
}

function showAgentAudit(agentName) {
  const stats = getAgentStats(agentName);
  const s = stats.stats;
  
  console.log(`\n📊 Agent Audit: ${agentName}\n`);
  console.log('─'.repeat(40));
  
  console.log('\n📈 Statistics:');
  console.log(`   Total Tasks:   ${s.totalTasks}`);
  console.log(`   Successful:    ${s.successful}`);
  console.log(`   Failed:        ${s.failed}`);
  console.log(`   Success Rate:  ${s.totalTasks > 0 ? Math.round((s.successful / s.totalTasks) * 100) : 100}%`);
  console.log(`   Avg Duration:  ${formatDuration(s.avgDurationMs)}`);
  console.log(`   Tokens In:     ${s.totalTokensIn.toLocaleString()}`);
  console.log(`   Tokens Out:    ${s.totalTokensOut.toLocaleString()}`);
  console.log(`   Last Active:   ${formatTimestamp(s.lastActive)}`);
  
  if (stats.recentFailures.length > 0) {
    console.log('\n❌ Recent Failures:');
    for (const failure of stats.recentFailures.slice(-5)) {
      console.log(`   • ${formatTimestamp(failure.ts)}: ${failure.error.substring(0, 60)}`);
    }
  }
  
  console.log('');
}

function showAuditLog(limit = 20) {
  const events = getRecentEvents(limit);
  
  console.log(`\n📜 Recent Events (last ${events.length})\n`);
  
  if (events.length === 0) {
    console.log('   (no events yet)');
    return;
  }
  
  for (const event of events) {
    const icon = event.event.includes('completed') ? '✓' :
                 event.event.includes('failed') ? '✗' :
                 event.event.includes('started') ? '▶' :
                 event.event.includes('waiting') ? '⏸' :
                 event.event.includes('approved') ? '✓' :
                 event.event.includes('rejected') ? '✗' : '•';
    
    let details = '';
    if (event.taskId) details += ` task:${event.taskId}`;
    if (event.agent) details += ` agent:${event.agent}`;
    if (event.runId) details += ` run:${event.runId}`;
    if (event.durationMs) details += ` ${formatDuration(event.durationMs)}`;
    if (event.error) details += ` error:"${event.error.substring(0, 30)}..."`;
    
    console.log(`${icon} ${event.event.padEnd(20)}${details} (${formatTimestamp(event.ts)})`);
  }
  console.log('');
}

function showSlowestTasks(limit = 10) {
  const tasks = getSlowestTasks(limit);
  
  console.log(`\n🐢 Slowest Tasks (top ${tasks.length})\n`);
  
  if (tasks.length === 0) {
    console.log('   (no completed tasks yet)');
    return;
  }
  
  for (const task of tasks) {
    console.log(`   ${formatDuration(task.durationMs).padEnd(8)} ${task.agent.padEnd(12)} ${task.taskId} (${formatTimestamp(task.ts)})`);
  }
  console.log('');
}

function showRecentFailures(limit = 10) {
  const failures = getRecentFailures(limit);
  
  console.log(`\n❌ Recent Failures (last ${failures.length})\n`);
  
  if (failures.length === 0) {
    console.log('   (no failures - nice!)');
    return;
  }
  
  for (const f of failures) {
    console.log(`   ${f.agent.padEnd(12)} ${f.taskId} (${formatTimestamp(f.ts)})`);
    console.log(`      Error: ${f.error.substring(0, 70)}${f.error.length > 70 ? '...' : ''}`);
  }
  console.log('');
}

// ============ Exports ============

export {
  // Logging
  logEvent,
  logTaskStarted,
  logTaskCompleted,
  logTaskFailed,
  logCheckpointWaiting,
  logCheckpointApproved,
  logCheckpointRejected,
  logProcessStarted,
  logProcessCompleted,
  logFeedbackReceived,
  
  // Stats
  getAgentStats,
  updateAgentStats,
  getGlobalStats,
  updateGlobalStats,
  
  // Queries
  getRecentEvents,
  getSlowestTasks,
  getRecentFailures,
  getEventsByType,
  
  // Display
  showAuditDashboard,
  showAgentAudit,
  showAuditLog,
  showSlowestTasks,
  showRecentFailures,
  formatDuration,
  formatTimestamp,
  
  // Paths
  AUDIT_DIR,
  AGENTS_AUDIT_DIR,
  LOG_FILE,
  GLOBAL_STATS_FILE,
  
  // Setup
  ensureAuditDirs
};
```

### scripts/colony-worker.mjs

```
#!/usr/bin/env node
/**
 * Colony Worker - Background agent execution handler
 * 
 * Spawned by colony.mjs to run agents without blocking the CLI.
 * Reads task metadata from a JSON file, runs the agent, and updates results.
 */

import { readFileSync, writeFileSync, existsSync, mkdirSync, unlinkSync } from 'fs';
import { execSync } from 'child_process';
import { dirname, join } from 'path';

const metaFile = process.argv[2];

if (!metaFile || !existsSync(metaFile)) {
  console.error('Usage: colony-worker.mjs <meta-file.json>');
  process.exit(1);
}

const meta = JSON.parse(readFileSync(metaFile, 'utf-8'));
const {
  taskId,
  agentName,
  agentRole,
  sessionId,
  promptFile,
  tasksFile,
  contextDir,
  startTime,
  outputs,
  runId,
  stageId,
  taskDescription,
  createdAt
} = meta;

function ensureDir(dir) {
  if (!existsSync(dir)) {
    mkdirSync(dir, { recursive: true });
  }
}

function cleanup() {
  try { unlinkSync(promptFile); } catch {}
  try { unlinkSync(metaFile); } catch {}
}

try {
  // Read prompt and execute agent
  const promptContent = readFileSync(promptFile, 'utf-8');
  const promptB64 = Buffer.from(promptContent).toString('base64');
  
  // Use base64 + subshell to avoid escaping issues
  const cmd = `echo "${promptB64}" | base64 -d | openclaw agent --session-id "${sessionId}" --message "$(cat)" --json --timeout 1800`;
  
  const result = execSync(cmd, {
    encoding: 'utf-8',
    timeout: 1800000, // 30 minutes
    maxBuffer: 10 * 1024 * 1024,
    shell: '/bin/bash'
  });
  
  const durationMs = Date.now() - startTime;
  
  let response;
  try {
    response = JSON.parse(result);
  } catch {
    response = { content: result };
  }
  
  const output = response.content || response.message || result;
  
  // Write context file
  ensureDir(contextDir);
  const contextFile = join(contextDir, `${taskId}.md`);
  writeFileSync(contextFile, `# Task: ${taskDescription}\n\nAgent: ${agentName}\nCompleted: ${new Date().toISOString()}\nDuration: ${durationMs}ms\n\n---\n\n${output}`);
  
  // Write output files for process stages
  for (const outputFile of outputs) {
    if (!outputFile.endsWith('/')) {
      writeFileSync(join(contextDir, outputFile), output);
    }
  }
  
  // Update tasks.json
  const tasks = JSON.parse(readFileSync(tasksFile, 'utf-8'));
  delete tasks.active[agentName];
  
  const taskRecord = {
    id: taskId,
    type: agentRole,
    description: taskDescription,
    agent: agentName,
    status: 'completed',
    createdAt: createdAt,
    startedAt: createdAt,
    completedAt: new Date().toISOString(),
    durationMs: durationMs,
    result: output.substring(0, 500) + (output.length > 500 ? '...' : ''),
    runId: runId,
    stageId: stageId
  };
  
  tasks.completed.push(taskRecord);
  if (tasks.completed.length > 100) {
    tasks.completed = tasks.completed.slice(-100);
  }
  
  writeFileSync(tasksFile, JSON.stringify(tasks, null, 2));
  
  cleanup();
  console.log(`✓ Task ${taskId} completed (${durationMs}ms)`);
  
} catch (e) {
  const durationMs = Date.now() - startTime;
  
  // Update tasks.json with failure
  try {
    const tasks = JSON.parse(readFileSync(tasksFile, 'utf-8'));
    delete tasks.active[agentName];
    
    const taskRecord = {
      id: taskId,
      type: agentRole,
      description: taskDescription,
      agent: agentName,
      status: 'failed',
      createdAt: createdAt,
      startedAt: createdAt,
      completedAt: new Date().toISOString(),
      durationMs: durationMs,
      result: `Agent error: ${e.message}`,
      runId: runId,
      stageId: stageId
    };
    
    tasks.failed.push(taskRecord);
    writeFileSync(tasksFile, JSON.stringify(tasks, null, 2));
  } catch (writeErr) {
    console.error(`Failed to update tasks.json: ${writeErr.message}`);
  }
  
  cleanup();
  console.error(`✗ Task ${taskId} failed: ${e.message}`);
  process.exit(1);
}
```

### scripts/colony.mjs

```
#!/usr/bin/env node
/**
 * Colony CLI - Multi-agent task orchestration with process support
 * 
 * Task Commands:
 *   dispatch "<task>"        Auto-route to best agent
 *   assign <agent> "<task>"  Manually assign to agent
 *   status                   Show agent status
 *   queue                    Show pending tasks
 *   results [task-id]        Show task results
 *   history [--limit N]      Show completed/failed tasks
 * 
 * Process Commands:
 *   processes                List available processes
 *   process <name> --context "..."  Start a process
 *   process-status [run-id]  Show process run status
 *   runs [--limit N]         Show process run history
 *   approve <run-id>         Approve checkpoint to continue
 *   cancel <run-id>          Cancel a running process
 * 
 * Audit Commands:
 *   audit                    Summary dashboard
 *   audit agent <name>       Detailed stats for one agent
 *   audit log [--limit N]    Recent events
 *   audit slow [--limit N]   Slowest tasks
 *   audit failures [--limit N]  Recent failures
 * 
 * Learning Commands:
 *   feedback <task-id> "text"   Record feedback for a task
 *   memory <agent>              View agent's memory
 *   memory <agent> add "lesson" Add to agent's memory
 *   learn                       Show shared learnings
 *   learn add "lesson" --category <cat>  Add shared learning
 *   context                     Show global context
 *   context set <key> <value>   Update global context
 *   context add-fact "fact"     Add to activeFacts
 *   context add-decision "dec" --project <name>  Add decision
 *   retro [--days N]            Review recent tasks
 */

import { readFileSync, writeFileSync, existsSync, mkdirSync, readdirSync } from 'fs';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';
import { execSync, spawn } from 'child_process';
import yaml from 'js-yaml';

// Import audit and learning modules
import {
  logTaskStarted, logTaskCompleted, logTaskFailed,
  logCheckpointWaiting, logCheckpointApproved,
  logProcessStarted, logProcessCompleted,
  showAuditDashboard, showAgentAudit, showAuditLog,
  showSlowestTasks, showRecentFailures,
  ensureAuditDirs
} from './audit.mjs';

import {
  logFeedbackReceived
} from './audit.mjs';

import {
  getAgentMemory, addToAgentMemory,
  addFeedback,
  getLearnings, addLearning,
  getGlobalContext, setContextValue, addActiveFact, addDecision,
  showAgentMemory, showLearnings, showGlobalContext, showRetro,
  ensureMemoryDir
} from './learning.mjs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);
const COLONY_DIR = join(__dirname, '..', 'colony');
const AGENTS_FILE = join(COLONY_DIR, 'agents.yaml');
const TASKS_FILE = join(COLONY_DIR, 'tasks.json');
const PROCESSES_FILE = join(COLONY_DIR, 'processes.yaml');
const RUNS_FILE = join(COLONY_DIR, 'runs.json');
const CONTEXT_DIR = join(COLONY_DIR, 'context');
const CONFIG_FILE = join(COLONY_DIR, 'config.yaml');

// ============ Config & Notifications ============

function loadConfig() {
  try {
    if (existsSync(CONFIG_FILE)) {
      return yaml.load(readFileSync(CONFIG_FILE, 'utf-8'));
    }
  } catch (e) {
    console.error('Error loading config:', e.message);
  }
  // Default config
  return { 
    notifications: { 
      enabled: true, 
      on_checkpoint: true, 
      on_complete: true, 
      on_failure: true 
    } 
  };
}

function writeConfig(config) {
  const tmp = CONFIG_FILE + '.tmp';
  writeFileSync(tmp, yaml.dump(config, { indent: 2 }));
  execSync(`mv ${tmp} ${CONFIG_FILE}`);
}

function notify(message) {
  const config = loadConfig();
  if (!config.notifications?.enabled) {
    console.log('[notify] Notifications disabled');
    return;
  }
  
  try {
    // Send message via openclaw message send to the configured target
    const target = config.notifications?.target || 'YOUR_PHONE_NUMBER';
    // Escape for shell
    const escapedMessage = message.replace(/'/g, "'\\''");
    const cmd = `openclaw message send --channel telegram --target '${target}' --message '${escapedMessage}'`;
    console.log('[notify] Sending notification...');
    execSync(cmd, {
      timeout: 15000,
      stdio: 'inherit'
    });
    console.log('[notify] Notification sent');
  } catch (e) {
    console.error('[notify] Notification failed:', e.message);
  }
}

function notifyCheckpoint(runId, stage, processName) {
  const config = loadConfig();
  if (!config.notifications?.on_checkpoint) return;
  notify(`🛑 Colony checkpoint: Process "${processName}" paused after stage "${stage}". To continue: colony approve ${runId}`);
}

function notifyComplete(runId, processName, durationMs) {
  const config = loadConfig();
  if (!config.notifications?.on_complete) return;
  const duration = (durationMs / 1000).toFixed(0);
  notify(`✅ Colony complete: Process "${processName}" finished in ${duration}s. Run ID: ${runId}`);
}

function notifyFailure(runId, processName, stage, error) {
  const config = loadConfig();
  if (!config.notifications?.on_failure) return;
  // Truncate error message if too long
  const shortError = error && error.length > 100 ? error.substring(0, 100) + '...' : error;
  notify(`❌ Colony failed: Process "${processName}" failed at stage "${stage}". Error: ${shortError}. Run ID: ${runId}`);
}

// ============ Utilities ============

function generateId() {
  return Math.random().toString(36).substring(2, 10);
}

function timeSince(date) {
  const seconds = Math.floor((new Date() - date) / 1000);
  if (seconds < 60) return `${seconds}s ago`;
  const minutes = Math.floor(seconds / 60);
  if (minutes < 60) return `${minutes}m ago`;
  const hours = Math.floor(minutes / 60);
  if (hours < 24) return `${hours}h ago`;
  const days = Math.floor(hours / 24);
  return `${days}d ago`;
}

function ensureDir(dir) {
  if (!existsSync(dir)) {
    mkdirSync(dir, { recursive: true });
  }
}

// ============ File I/O ============

function readTasks() {
  try {
    return JSON.parse(readFileSync(TASKS_FILE, 'utf-8'));
  } catch (e) {
    return { queue: [], active: {}, completed: [], failed: [] };
  }
}

function writeTasks(tasks) {
  const tmp = TASKS_FILE + '.tmp';
  writeFileSync(tmp, JSON.stringify(tasks, null, 2));
  execSync(`mv ${tmp} ${TASKS_FILE}`);
}

function readRuns() {
  try {
    return JSON.parse(readFileSync(RUNS_FILE, 'utf-8'));
  } catch (e) {
    return { active: {}, paused: [], completed: [] };
  }
}

function writeRuns(runs) {
  const tmp = RUNS_FILE + '.tmp';
  writeFileSync(tmp, JSON.stringify(runs, null, 2));
  execSync(`mv ${tmp} ${RUNS_FILE}`);
}

function loadAgents() {
  try {
    const content = readFileSync(AGENTS_FILE, 'utf-8');
    return yaml.load(content);
  } catch (e) {
    console.error('Error loading agents.yaml:', e.message);
    process.exit(1);
  }
}

function loadProcesses() {
  try {
    const content = readFileSync(PROCESSES_FILE, 'utf-8');
    return yaml.load(content);
  } catch (e) {
    console.error('Error loading processes.yaml:', e.message);
    process.exit(1);
  }
}

// ============ Task Operations ============

function findBestAgent(taskDescription, agentConfig) {
  const desc = taskDescription.toLowerCase();
  let bestAgent = null;
  let bestScore = 0;

  for (const [name, agent] of Object.entries(agentConfig.agents)) {
    const triggers = agent.triggers || [];
    let score = 0;
    for (const trigger of triggers) {
      if (desc.includes(trigger.toLowerCase())) {
        score += trigger.length;
      }
    }
    if (score > bestScore) {
      bestScore = score;
      bestAgent = name;
    }
  }

  return bestAgent || agentConfig.default_agent || 'scuttle';
}

async function spawnAgent(agentName, task, agentConfig, options = {}) {
  const agent = agentConfig.agents[agentName];
  if (!agent) {
    console.error(`Unknown agent: ${agentName}`);
    process.exit(1);
  }

  const taskId = options.taskId || generateId();
  const now = new Date().toISOString();
  const startTime = Date.now();

  const taskRecord = {
    id: taskId,
    type: agent.role,
    description: task,
    agent: agentName,
    status: 'active',
    createdAt: now,
    startedAt: now,
    completedAt: null,
    result: null,
    runId: options.runId || null,
    stageId: options.stageId || null
  };

  // Update tasks.json
  const tasks = readTasks();
  tasks.active[agentName] = taskRecord;
  writeTasks(tasks);

  // Log task started event
  logTaskStarted(taskId, agentName, {
    runId: options.runId,
    stageId: options.stageId
  });

  // Build input context from previous stage outputs
  let inputContext = '';
  if (options.inputs && options.runId) {
    const runContextDir = join(CONTEXT_DIR, options.runId);
    for (const inputFile of options.inputs) {
      const inputPath = join(runContextDir, inputFile);
      if (existsSync(inputPath)) {
        inputContext += `\n\n## Input: ${inputFile}\n\n${readFileSync(inputPath, 'utf-8')}`;
      }
    }
  }

  // Load agent memory and global context
  const agentMemory = getAgentMemory(agentName);
  const globalContext = getGlobalContext();
  
  let memorySection = '';
  if (agentMemory) {
    // Filter for actual lessons (exclude placeholders and separator)
    const memoryLines = agentMemory.split('\n').filter(l => 
      l.startsWith('- ') && !l.includes('(populated') && !l.includes('(document') && !l.includes('(learn from') && !l.includes('(any discovered')
    );
    if (memoryLines.length > 0) {
      memorySection = `\n\n## Your Memory (lessons from past tasks)\n${memoryLines.join('\n')}`;
    }
  }
  
  let contextSection = '';
  if (globalContext.activeFacts?.length > 0 || globalContext.currentProjects?.length > 0) {
    contextSection = '\n\n## Global Context';
    if (globalContext.currentProjects?.length > 0) {
      contextSection += `\nProjects: ${globalContext.currentProjects.join(', ')}`;
    }
    if (globalContext.activeFacts?.length > 0) {
      contextSection += `\nFacts: ${globalContext.activeFacts.join('; ')}`;
    }
    if (globalContext.preferences) {
      contextSection += `\nPreferences: ${Object.entries(globalContext.preferences).map(([k,v]) => `${k}=${v}`).join(', ')}`;
    }
  }

  const prompt = `# Task Assignment

You are **${agentName}**, the ${agent.role} agent.

## Your Role
${agent.description}
${memorySection}${contextSection}

## Task
${task}
${inputContext ? `\n## Context from Previous Stages${inputContext}` : ''}

## Instructions
1. Complete this task thoroughly
2. Write your findings/output clearly
3. Be concise but comprehensive
${options.outputs ? `\n## Expected Outputs\nYour main output should be suitable for: ${options.outputs.join(', ')}` : ''}

## Output
When done, summarize what you accomplished. Your response will be saved as the task result.

Task ID: ${taskId}${options.runId ? `\nProcess Run: ${options.runId}` : ''}${options.stageId ? `\nStage: ${options.stageId}` : ''}
`;

  const model = agent.model || 'anthropic/claude-sonnet-4';
  const sessionId = `colony-${agentName}-${taskId}`;
  
  if (!options.silent) {
    console.log(`→ Agent: ${agentName} (${agent.role})`);
    console.log(`→ Model: ${model}`);
    console.log(`→ Task ID: ${taskId}`);
    if (options.runId) console.log(`→ Process Run: ${options.runId}`);
  }
  
  // Determine spawn mode: 'blocking' for process stages, 'async' for dispatch/assign
  const spawnMode = options.blocking ? 'blocking' : 'async';
  
  // Write prompt to temp file to avoid shell escaping issues
  const promptFile = join(CONTEXT_DIR, `${taskId}-prompt.txt`);
  ensureDir(CONTEXT_DIR);
  writeFileSync(promptFile, prompt);
  
  // Write task metadata for the worker script
  const taskMeta = {
    taskId,
    agentName,
    agentRole: agent.role,
    sessionId,
    promptFile,
    tasksFile: TASKS_FILE,
    contextDir: options.runId ? join(CONTEXT_DIR, options.runId) : CONTEXT_DIR,
    startTime,
    outputs: options.outputs || [],
    runId: options.runId || null,
    stageId: options.stageId || null,
    taskDescription: task,
    createdAt: now
  };
  const metaFile = join(CONTEXT_DIR, `${taskId}-meta.json`);
  writeFileSync(metaFile, JSON.stringify(taskMeta, null, 2));
  
  if (!options.silent) console.log(`→ Spawning agent (${spawnMode} mode)...`);
  
  if (spawnMode === 'async') {
    // Non-blocking: spawn detached worker process and return immediately
    const workerScript = join(__dirname, 'colony-worker.mjs');
    
    const child = spawn('node', [workerScript, metaFile], {
      detached: true,
      stdio: 'ignore',
      cwd: COLONY_DIR
    });
    child.unref();
    
    if (!options.silent) {
      console.log(`→ Task ${taskId} dispatched (running in background)`);
      console.log(`→ Check status: colony status`);
      console.log(`→ View results: colony results ${taskId}`);
    }
    
    return { success: true, taskId, status: 'dispatched', durationMs: 0 };
    
  } else {
    // Blocking mode: wait for completion (used by process stages)
    // Uses spawn instead of execSync to avoid timeout issues with long-running agents
    return await runBlockingAgent({
      promptFile,
      metaFile,
      sessionId,
      taskId,
      task,
      agentName,
      taskRecord,
      startTime,
      options,
      CONTEXT_DIR,
      TASKS_FILE
    });
  }
}

/**
 * Run an agent in blocking mode using spawn (no timeout)
 * This is used by process stages that need to wait for completion
 */
async function runBlockingAgent(params) {
  const {
    promptFile,
    metaFile,
    sessionId,
    taskId,
    task,
    agentName,
    taskRecord,
    startTime,
    options,
    CONTEXT_DIR,
    TASKS_FILE
  } = params;

  return new Promise((resolve) => {
    // Read prompt from file
    const promptContent = readFileSync(promptFile, 'utf-8');
    
    // Spawn openclaw agent with a very long timeout (24 hours)
    // This allows complex multi-stage processes to complete without interruption
    const child = spawn('openclaw', [
      'agent',
      '--session-id', sessionId,
      '--message', promptContent,
      '--json',
      '--timeout', '86400'  // 24 hours - effectively no timeout for process stages
    ], {
      stdio: ['pipe', 'pipe', 'pipe'],
      cwd: COLONY_DIR
    });
    
    let stdout = '';
    let stderr = '';
    
    child.stdout.on('data', (data) => {
      stdout += data.toString();
    });
    
    child.stderr.on('data', (data) => {
      stderr += data.toString();
    });
    
    child.on('error', (err) => {
      const durationMs = Date.now() - startTime;
      handleAgentFailure({
        taskId, agentName, taskRecord, durationMs,
        error: `Spawn error: ${err.message}`,
        promptFile, metaFile, silent: options.silent,
        TASKS_FILE
      });
      resolve({ success: false, taskId, error: err.message, durationMs });
    });
    
    child.on('close', (code) => {
      const durationMs = Date.now() - startTime;
      
      if (code !== 0) {
        const errorMsg = stderr || `Agent exited with code ${code}`;
        handleAgentFailure({
          taskId, agentName, taskRecord, durationMs,
          error: errorMsg,
          promptFile, metaFile, silent: options.silent,
          TASKS_FILE
        });
        resolve({ success: false, taskId, error: errorMsg, durationMs });
        return;
      }
      
      // Parse the JSON response
      let response;
      try {
        response = JSON.parse(stdout.trim());
      } catch {
        response = { content: stdout.trim() };
      }
      
      const output = response.content || response.message || stdout.trim();
      
      // Extract token usage if available
      const tokens = {
        in: response.usage?.input_tokens || 0,
        out: response.usage?.output_tokens || 0
      };
      
      // Write context file
      const contextDir = options.runId ? join(CONTEXT_DIR, options.runId) : CONTEXT_DIR;
      ensureDir(contextDir);
      
      // Write main task output
      const contextFile = join(contextDir, `${taskId}.md`);
      writeFileSync(contextFile, `# Task: ${task}\n\nAgent: ${agentName}\nCompleted: ${new Date().toISOString()}\nDuration: ${durationMs}ms\n\n---\n\n${output}`);
      
      // Also write to expected output files for process stages
      if (options.outputs && options.runId) {
        for (const outputFile of options.outputs) {
          if (!outputFile.endsWith('/')) { // Skip directory outputs
            const outputPath = join(contextDir, outputFile);
            writeFileSync(outputPath, output);
          }
        }
      }
      
      // Mark complete
      const updatedTasks = readTasks();
      delete updatedTasks.active[agentName];
      taskRecord.status = 'completed';
      taskRecord.completedAt = new Date().toISOString();
      taskRecord.durationMs = durationMs;
      taskRecord.result = output.substring(0, 500) + (output.length > 500 ? '...' : '');
      updatedTasks.completed.push(taskRecord);
      
      // Trim to last 100
      if (updatedTasks.completed.length > 100) {
        updatedTasks.completed = updatedTasks.completed.slice(-100);
      }
      
      writeTasks(updatedTasks);
      
      // Log completion event and update stats
      logTaskCompleted(taskId, agentName, durationMs, tokens, true);
      
      // Cleanup temp files
      try { execSync(`rm -f "${promptFile}" "${metaFile}"`); } catch {}
      
      if (!options.silent) {
        console.log(`→ Task ${taskId} completed (${durationMs}ms)`);
      }
      
      resolve({ success: true, taskId, output, durationMs });
    });
  });
}

/**
 * Handle agent failure - update task state and cleanup
 */
function handleAgentFailure(params) {
  const {
    taskId, agentName, taskRecord, durationMs, error,
    promptFile, metaFile, silent, TASKS_FILE
  } = params;
  
  const updatedTasks = readTasks();
  delete updatedTasks.active[agentName];
  taskRecord.status = 'failed';
  taskRecord.completedAt = new Date().toISOString();
  taskRecord.durationMs = durationMs;
  taskRecord.result = `Agent error: ${error}`;
  updatedTasks.failed.push(taskRecord);
  writeTasks(updatedTasks);
  
  // Log failure event and update stats
  logTaskFailed(taskId, agentName, durationMs, error);
  
  // Cleanup temp files
  try { execSync(`rm -f "${promptFile}" "${metaFile}"`); } catch {}
  
  if (!silent) {
    console.error(`→ Task failed: ${error}`);
  }
}

// ============ Process Operations ============

function listProcesses() {
  const processConfig = loadProcesses();
  
  console.log('Available Processes\n');
  
  for (const [name, proc] of Object.entries(processConfig.processes)) {
    const stageCount = proc.stages?.length || 0;
    const checkpoints = proc.checkpoints || [];
    const checkpointCount = checkpoints.length + proc.stages?.filter(s => s.checkpoint)?.length || 0;
    
    console.log(`  ${name}`);
    console.log(`    ${proc.description}`);
    console.log(`    Stages: ${stageCount} | Checkpoints: ${checkpointCount}`);
    console.log(`    Triggers: ${(proc.triggers || []).join(', ')}`);
    console.log('');
  }
}

async function startProcess(processName, context) {
  const processConfig = loadProcesses();
  const agentConfig = loadAgents();
  const proc = processConfig.processes[processName];
  
  if (!proc) {
    console.error(`Unknown process: ${processName}`);
    console.log('\nAvailable processes:');
    Object.keys(processConfig.processes).forEach(p => console.log(`  - ${p}`));
    process.exit(1);
  }
  
  const runId = generateId();
  const now = new Date().toISOString();
  
  // Create run record
  const run = {
    id: runId,
    processId: processName,
    context: context,
    currentStageIndex: 0,
    currentStage: proc.stages[0]?.id || null,
    stageResults: {},
    startedAt: now,
    updatedAt: now,
    status: 'running'
  };
  
  // Create context directory
  const runContextDir = join(CONTEXT_DIR, runId);
  ensureDir(runContextDir);
  
  // Save initial context
  writeFileSync(join(runContextDir, 'context.md'), `# Process: ${processName}\n\nContext: ${context}\n\nStarted: ${now}\n`);
  
  // Save run
  const runs = readRuns();
  runs.active[runId] = run;
  writeRuns(runs);
  
  // Log process started
  logProcessStarted(runId, processName, context);
  
  console.log(`\n🚀 Starting process: ${processName}`);
  console.log(`   Run ID: ${runId}`);
  console.log(`   Context: ${context}`);
  console.log(`   Stages: ${proc.stages.length}\n`);
  
  // Execute stages
  await executeNextStage(runId, proc, agentConfig);
}

async function executeNextStage(runId, procDef, agentConfig) {
  const runs = readRuns();
  const run = runs.active[runId];
  
  if (!run) {
    console.error(`Run ${runId} not found in active runs`);
    return;
  }
  
  const proc = procDef || loadProcesses().processes[run.processId];
  const agents = agentConfig || loadAgents();
  
  const stageIndex = run.currentStageIndex;
  
  if (stageIndex >= proc.stages.length) {
    // Process complete
    const startTime = new Date(run.startedAt);
    const durationMs = Date.now() - startTime.getTime();
    
    run.status = 'completed';
    run.completedAt = new Date().toISOString();
    run.durationMs = durationMs;
    delete runs.active[runId];
    runs.completed.push(run);
    
    // Trim to last 50
    if (runs.completed.length > 50) {
      runs.completed = runs.completed.slice(-50);
    }
    
    writeRuns(runs);
    
    // Log process completed
    logProcessCompleted(runId, run.processId, durationMs);
    
    // Send completion notification
    notifyComplete(runId, run.processId, durationMs);
    
    console.log(`\n✅ Process ${run.processId} completed!`);
    console.log(`   Run ID: ${runId}`);
    console.log(`   Duration: ${timeSince(new Date(run.startedAt))}`);
    return;
  }
  
  const stage = proc.stages[stageIndex];
  const checkpoints = proc.checkpoints || [];
  
  // Check if this is a checkpoint-only stage
  if (stage.checkpoint && !stage.agent) {
    console.log(`\n--- Stage ${stageIndex + 1}/${proc.stages.length}: ${stage.id} ---`);
    
    run.status = 'paused';
    run.pausedAt = new Date().toISOString();
    run.pauseReason = stage.description || 'Checkpoint requires approval';
    run.updatedAt = new Date().toISOString();
    
    // Move to paused
    delete runs.active[runId];
    runs.paused.push(run);
    writeRuns(runs);
    
    // Log checkpoint
    logCheckpointWaiting(runId, stage.id);
    
    // Send checkpoint notification
    notifyCheckpoint(runId, stage.id, run.processId);
    
    console.log(`\n⏸️  Process paused at checkpoint: ${stage.id}`);
    console.log(`   Reason: ${stage.description || 'Human review required'}`);
    console.log(`   To continue: colony approve ${runId}`);
    return;
  }
  
  // Check for parallel group - collect all consecutive stages with same parallel_group
  if (stage.parallel_group) {
    const parallelGroup = stage.parallel_group;
    const parallelStages = [];
    let j = stageIndex;
    
    // Collect all consecutive stages with the same parallel_group
    while (j < proc.stages.length && proc.stages[j].parallel_group === parallelGroup) {
      parallelStages.push({ stage: proc.stages[j], index: j });
      j++;
    }
    
    if (parallelStages.length > 1) {
      console.log(`\n═══ Parallel Group: ${parallelGroup} (${parallelStages.length} stages) ═══`);
      parallelStages.forEach(({ stage: s, index: idx }) => {
        console.log(`    → Stage ${idx + 1}: ${s.id} (${s.agent})`);
      });
      console.log('');
      
      // Run all stages in parallel
      const parallelPromises = parallelStages.map(({ stage: s, index: idx }) => {
        const task = (s.task || '').replace('{context}', run.context);
        console.log(`\n--- [PARALLEL] Stage ${idx + 1}/${proc.stages.length}: ${s.id} ---`);
        
        return spawnAgent(s.agent, task, agents, {
          runId,
          stageId: s.id,
          inputs: s.inputs || [],
          outputs: s.outputs || [],
          silent: false,
          blocking: true
        }).then(result => ({ stage: s, index: idx, result }));
      });
      
      const parallelResults = await Promise.all(parallelPromises);
      
      // Process results
      let anyFailed = false;
      let failedStage = null;
      let failedError = null;
      
      for (const { stage: s, index: idx, result } of parallelResults) {
        run.stageResults[s.id] = {
          success: result.success,
          taskId: result.taskId,
          completedAt: new Date().toISOString(),
          durationMs: result.durationMs,
          error: result.error || null
        };
        
        if (!result.success && !anyFailed) {
          anyFailed = true;
          failedStage = s.id;
          failedError = result.error;
        }
      }
      
      run.updatedAt = new Date().toISOString();
      
      if (anyFailed) {
        run.status = 'failed';
        run.failedAt = new Date().toISOString();
        run.failedStage = failedStage;
        
        delete runs.active[runId];
        runs.paused.push(run);
        writeRuns(runs);
        
        // Send failure notification
        notifyFailure(runId, run.processId, failedStage, failedError);
        
        console.log(`\n❌ Process failed in parallel group at stage: ${failedStage}`);
        console.log(`   Error: ${failedError}`);
        console.log(`   To retry: colony approve ${runId}`);
        return;
      }
      
      console.log(`\n═══ Parallel Group: ${parallelGroup} completed ═══`);
      
      // Check if any parallel stage is a checkpoint
      const parallelCheckpoint = parallelStages.find(({ stage: s }) => checkpoints.includes(s.id));
      if (parallelCheckpoint) {
        run.status = 'paused';
        run.pausedAt = new Date().toISOString();
        run.pauseReason = `Checkpoint after parallel group ${parallelGroup}`;
        run.currentStageIndex = j;
        run.currentStage = proc.stages[j]?.id || null;
        
        delete runs.active[runId];
        runs.paused.push(run);
        writeRuns(runs);
        
        logCheckpointWaiting(runId, parallelCheckpoint.stage.id);
        
        // Send checkpoint notification
        notifyCheckpoint(runId, parallelCheckpoint.stage.id, run.processId);
        
        console.log(`\n⏸️  Process paused at checkpoint after parallel group: ${parallelGroup}`);
        console.log(`   To continue: colony approve ${runId}`);
        return;
      }
      
      // Move past all parallel stages
      run.currentStageIndex = j;
      run.currentStage = proc.stages[j]?.id || null;
      runs.active[runId] = run;
      writeRuns(runs);
      
      // Continue to next stage
      await executeNextStage(runId, proc, agents);
      return;
    }
  }
  
  // Single stage execution (no parallel group or only one stage in group)
  console.log(`\n--- Stage ${stageIndex + 1}/${proc.stages.length}: ${stage.id} ---`);
  
  // Replace {context} in task
  const task = (stage.task || '').replace('{context}', run.context);
  
  // Execute the stage (blocking mode for sequential process execution)
  const result = await spawnAgent(stage.agent, task, agents, {
    runId,
    stageId: stage.id,
    inputs: stage.inputs || [],
    outputs: stage.outputs || [],
    silent: false,
    blocking: true  // Process stages must wait for completion
  });
  
  // Update run with result
  run.stageResults[stage.id] = {
    success: result.success,
    taskId: result.taskId,
    completedAt: new Date().toISOString(),
    durationMs: result.durationMs,
    error: result.error || null
  };
  run.updatedAt = new Date().toISOString();
  
  if (!result.success) {
    run.status = 'failed';
    run.failedAt = new Date().toISOString();
    run.failedStage = stage.id;
    
    delete runs.active[runId];
    runs.paused.push(run); // Put in paused so it can be retried
    writeRuns(runs);
    
    // Send failure notification
    notifyFailure(runId, run.processId, stage.id, result.error);
    
    console.log(`\n❌ Process failed at stage: ${stage.id}`);
    console.log(`   Error: ${result.error}`);
    console.log(`   To retry: colony approve ${runId}`);
    return;
  }
  
  // Check if this stage is a checkpoint
  if (checkpoints.includes(stage.id)) {
    run.status = 'paused';
    run.pausedAt = new Date().toISOString();
    run.pauseReason = `Checkpoint after ${stage.id}`;
    run.currentStageIndex = stageIndex + 1;
    run.currentStage = proc.stages[stageIndex + 1]?.id || null;
    
    delete runs.active[runId];
    runs.paused.push(run);
    writeRuns(runs);
    
    // Log checkpoint
    logCheckpointWaiting(runId, stage.id);
    
    // Send checkpoint notification
    notifyCheckpoint(runId, stage.id, run.processId);
    
    console.log(`\n⏸️  Process paused at checkpoint after: ${stage.id}`);
    console.log(`   To continue: colony approve ${runId}`);
    return;
  }
  
  // Move to next stage
  run.currentStageIndex = stageIndex + 1;
  run.currentStage = proc.stages[stageIndex + 1]?.id || null;
  runs.active[runId] = run;
  writeRuns(runs);
  
  // Continue to next stage
  await executeNextStage(runId, proc, agents);
}

function showProcessStatus(runId) {
  const runs = readRuns();
  
  let run;
  if (runId) {
    run = runs.active[runId] || 
          runs.paused.find(r => r.id === runId) ||
          runs.completed.find(r => r.id === runId);
  } else {
    // Show latest active or paused
    const activeIds = Object.keys(runs.active);
    if (activeIds.length > 0) {
      run = runs.active[activeIds[0]];
    } else if (runs.paused.length > 0) {
      run = runs.paused[runs.paused.length - 1];
    } else if (runs.completed.length > 0) {
      run = runs.completed[runs.completed.length - 1];
    }
  }
  
  if (!run) {
    console.log('No process runs found');
    return;
  }
  
  const processConfig = loadProcesses();
  const proc = processConfig.processes[run.processId];
  
  console.log(`\nProcess Run: ${run.id}`);
  console.log(`Process: ${run.processId}`);
  console.log(`Context: ${run.context}`);
  console.log(`Status: ${run.status}`);
  console.log(`Started: ${run.startedAt}`);
  if (run.completedAt) console.log(`Completed: ${run.completedAt}`);
  if (run.pausedAt) console.log(`Paused: ${run.pausedAt}`);
  if (run.pauseReason) console.log(`Pause Reason: ${run.pauseReason}`);
  if (run.durationMs) console.log(`Duration: ${run.durationMs}ms`);
  
  console.log(`\nStages:`);
  for (let i = 0; i < proc.stages.length; i++) {
    const stage = proc.stages[i];
    const result = run.stageResults[stage.id];
    
    let status = '○'; // pending
    let extra = '';
    
    if (result) {
      status = result.success ? '✓' : '✗';
      if (result.durationMs) extra += ` (${result.durationMs}ms)`;
      if (result.error) extra += ` error: ${result.error}`;
    } else if (i === run.currentStageIndex && run.status === 'running') {
      status = '▶';
    } else if (i === run.currentStageIndex && run.status === 'paused') {
      status = '⏸';
    }
    
    const checkpoints = proc.checkpoints || [];
    const isCheckpoint = checkpoints.includes(stage.id) || stage.checkpoint;
    const checkpointMark = isCheckpoint ? ' 🔒' : '';
    
    console.log(`  ${status} ${stage.id}${checkpointMark}${extra}`);
  }
  
  // Show context files
  const runContextDir = join(CONTEXT_DIR, run.id);
  if (existsSync(runContextDir)) {
    const files = readdirSync(runContextDir);
    if (files.length > 0) {
      console.log(`\nOutput Files: ${runContextDir}/`);
      files.forEach(f => console.log(`  - ${f}`));
    }
  }
}

async function approveRun(runId) {
  const runs = readRuns();
  
  const pausedIndex = runs.paused.findIndex(r => r.id === runId);
  if (pausedIndex === -1) {
    console.error(`Run ${runId} not found in paused runs`);
    return;
  }
  
  const run = runs.paused[pausedIndex];
  runs.paused.splice(pausedIndex, 1);
  
  // Log checkpoint approved
  logCheckpointApproved(runId, run.currentStage || run.failedStage);
  
  // Handle failed runs - retry the failed stage
  if (run.status === 'failed') {
    console.log(`\n🔄 Retrying failed stage: ${run.failedStage}`);
    run.status = 'running';
    delete run.failedAt;
    delete run.failedStage;
    runs.active[runId] = run;
    writeRuns(runs);
  } else {
    // Normal checkpoint approval - move to next stage
    run.status = 'running';
    delete run.pausedAt;
    delete run.pauseReason;
    runs.active[runId] = run;
    writeRuns(runs);
    console.log(`\n▶️  Resuming process: ${runId}`);
  }
  
  const processConfig = loadProcesses();
  const proc = processConfig.processes[run.processId];
  
  await executeNextStage(runId, proc);
}

function cancelRun(runId) {
  const runs = readRuns();
  
  let run = runs.active[runId];
  let source = 'active';
  
  if (!run) {
    const pausedIndex = runs.paused.findIndex(r => r.id === runId);
    if (pausedIndex !== -1) {
      run = runs.paused[pausedIndex];
      runs.paused.splice(pausedIndex, 1);
      source = 'paused';
    }
  } else {
    delete runs.active[runId];
  }
  
  if (!run) {
    console.error(`Run ${runId} not found`);
    return;
  }
  
  run.status = 'cancelled';
  run.cancelledAt = new Date().toISOString();
  runs.completed.push(run);
  writeRuns(runs);
  
  console.log(`\n🛑 Cancelled process run: ${runId}`);
}

function showRuns(limit = 10) {
  const runs = readRuns();
  
  const activeList = Object.values(runs.active);
  const pausedList = runs.paused || [];
  const completedList = runs.completed || [];
  
  if (activeList.length === 0 && pausedList.length === 0 && completedList.length === 0) {
    console.log('No process runs');
    return;
  }
  
  if (activeList.length > 0) {
    console.log('\n🏃 Active Runs:');
    for (const run of activeList) {
      console.log(`  [${run.id}] ${run.processId} - Stage: ${run.currentStage} (${timeSince(new Date(run.startedAt))})`);
    }
  }
  
  if (pausedList.length > 0) {
    console.log('\n⏸️  Paused Runs:');
    for (const run of pausedList.slice(-limit)) {
      const reason = run.pauseReason || (run.status === 'failed' ? 'Failed' : 'Checkpoint');
      console.log(`  [${run.id}] ${run.processId} - ${reason}`);
    }
  }
  
  if (completedList.length > 0) {
    console.log('\n✅ Recent Completed:');
    for (const run of completedList.slice(-limit)) {
      const status = run.status === 'cancelled' ? '🛑' : '✅';
      console.log(`  ${status} [${run.id}] ${run.processId} (${timeSince(new Date(run.completedAt || run.cancelledAt))})`);
    }
  }
}

// ============ Display Commands ============

function showStatus() {
  const agentConfig = loadAgents();
  const tasks = readTasks();
  
  console.log('Colony Status\n');
  
  for (const [name, agent] of Object.entries(agentConfig.agents)) {
    const activeTask = tasks.active[name];
    if (activeTask) {
      const elapsed = timeSince(new Date(activeTask.startedAt));
      const shortDesc = activeTask.description.substring(0, 40) + (activeTask.description.length > 40 ? '...' : '');
      console.log(`${name}: ${agent.role} "${shortDesc}" (${elapsed})`);
    } else {
      console.log(`${name}: idle`);
    }
  }
}

function showQueue() {
  const tasks = readTasks();
  
  if (tasks.queue.length === 0) {
    console.log('Queue is empty');
    return;
  }
  
  console.log(`Pending Tasks (${tasks.queue.length})\n`);
  for (const task of tasks.queue) {
    console.log(`[${task.id}] ${task.agent}: ${task.description}`);
  }
}

function showResults(taskId) {
  const tasks = readTasks();
  
  let task;
  if (taskId) {
    task = tasks.completed.find(t => t.id === taskId) ||
           tasks.failed.find(t => t.id === taskId) ||
           Object.values(tasks.active).find(t => t.id === taskId);
  } else {
    task = tasks.completed[tasks.completed.length - 1];
  }
  
  if (!task) {
    console.log(taskId ? `Task ${taskId} not found` : 'No completed tasks');
    return;
  }
  
  console.log(`Task: ${task.id}`);
  console.log(`Agent: ${task.agent} (${task.type})`);
  console.log(`Status: ${task.status}`);
  console.log(`Description: ${task.description}`);
  console.log(`Created: ${task.createdAt}`);
  if (task.completedAt) console.log(`Completed: ${task.completedAt}`);
  if (task.durationMs) console.log(`Duration: ${task.durationMs}ms`);
  if (task.runId) console.log(`Process Run: ${task.runId}`);
  if (task.stageId) console.log(`Stage: ${task.stageId}`);
  console.log(`\n--- Result ---\n`);
  console.log(task.result || '(no result yet)');
  
  // Check for context file
  const contextDir = task.runId ? join(CONTEXT_DIR, task.runId) : CONTEXT_DIR;
  const contextFile = join(contextDir, `${task.id}.md`);
  if (existsSync(contextFile)) {
    console.log(`\n--- Full Context: ${contextFile} ---`);
  }
}

function showHistory(limit = 10) {
  const tasks = readTasks();
  
  const history = [...tasks.completed, ...tasks.failed]
    .sort((a, b) => new Date(b.completedAt) - new Date(a.completedAt))
    .slice(0, limit);
  
  if (history.length === 0) {
    console.log('No task history');
    return;
  }
  
  console.log(`Recent Tasks (${history.length})\n`);
  for (const task of history) {
    const status = task.status === 'completed' ? '✓' : '✗';
    const shortDesc = task.description.substring(0, 50) + (task.description.length > 50 ? '...' : '');
    const processInfo = task.runId ? ` [${task.runId.substring(0,6)}]` : '';
    const duration = task.durationMs ? ` ${task.durationMs}ms` : '';
    console.log(`${status} [${task.id}] ${task.agent}: ${shortDesc}${processInfo}${duration}`);
  }
}

function showHelp() {
  console.log(`Colony CLI - Multi-agent orchestration with processes

Task Commands:
  dispatch "<task>"           Auto-route to best agent
  assign <agent> "<task>"     Manually assign to agent  
  status                      Show agent status
  queue                       Show pending tasks
  results [task-id]           Show task results
  history [--limit N]         Show completed/failed tasks

Process Commands:
  processes                   List available processes
  process <name> --context "..."  Start a process
  process-status [run-id]     Show process run status
  runs [--limit N]            Show process run history
  approve <run-id>            Approve checkpoint/retry failed
  cancel <run-id>             Cancel a running process

Config Commands:
  config                      Show current config
  config set <key> <value>    Update config (e.g., notifications.enabled false)

Audit Commands:
  audit                       Summary dashboard
  audit agent <name>          Detailed stats for one agent
  audit log [--limit N]       Recent events (default 20)
  audit slow [--limit N]      Slowest tasks
  audit failures [--limit N]  Recent failures

Learning Commands:
  feedback <task-id> "text"   Record feedback for a task
  memory <agent>              View agent's memory
  memory <agent> add "lesson" Add to agent's memory
  learn                       Show shared learnings
  learn add "lesson" --category <cat>  Add shared learning
  context                     Show global context
  context set <key> <value>   Update global context
  context add-fact "fact"     Add to activeFacts
  context add-decision "dec" --project <name>  Add decision
  retro [--days N]            Review recent tasks

Agents:
  Research: scuttle, scout, forecast
  Code: pincer
  Ops: shell
  Product: forge, ledger
  Content: muse, scribe, quill, echo
  QA: sentry

Examples:
  colony dispatch "find top 5 vector databases"
  colony process validate-idea --context "AI meal planning for parents"
  colony approve abc123
  colony audit
  colony memory scout add "Always check competitor pricing"
`);
}

// ============ Main CLI ============

async function main() {
  const args = process.argv.slice(2);
  const command = args[0];

  // Ensure directories exist
  ensureAuditDirs();
  ensureMemoryDir();

  switch (command) {
    // Task commands
    case 'dispatch': {
      const task = args[1];
      if (!task) {
        console.error('Usage: colony dispatch "<task description>"');
        process.exit(1);
      }
      const agentConfig = loadAgents();
      const agent = findBestAgent(task, agentConfig);
      await spawnAgent(agent, task, agentConfig);
      break;
    }

    case 'assign': {
      const agent = args[1];
      const task = args[2];
      if (!agent || !task) {
        console.error('Usage: colony assign <agent> "<task description>"');
        process.exit(1);
      }
      const agentConfig = loadAgents();
      await spawnAgent(agent, task, agentConfig);
      break;
    }

    case 'status':
      showStatus();
      break;

    case 'queue':
      showQueue();
      break;

    case 'results':
      showResults(args[1]);
      break;

    case 'history': {
      let limit = 10;
      const limitIdx = args.indexOf('--limit');
      if (limitIdx !== -1 && args[limitIdx + 1]) {
        limit = parseInt(args[limitIdx + 1], 10);
      }
      showHistory(limit);
      break;
    }

    // Process commands
    case 'processes':
      listProcesses();
      break;

    case 'process': {
      const processName = args[1];
      if (!processName) {
        console.error('Usage: colony process <process-name> --context "description"');
        process.exit(1);
      }
      
      const contextIdx = args.indexOf('--context');
      const context = contextIdx !== -1 ? args[contextIdx + 1] : '';
      
      if (!context) {
        console.error('Context required. Usage: colony process <name> --context "description"');
        process.exit(1);
      }
      
      await startProcess(processName, context);
      break;
    }

    case 'process-status':
      showProcessStatus(args[1]);
      break;

    case 'runs': {
      let limit = 10;
      const limitIdx = args.indexOf('--limit');
      if (limitIdx !== -1 && args[limitIdx + 1]) {
        limit = parseInt(args[limitIdx + 1], 10);
      }
      showRuns(limit);
      break;
    }

    case 'approve': {
      const runId = args[1];
      if (!runId) {
        console.error('Usage: colony approve <run-id>');
        process.exit(1);
      }
      await approveRun(runId);
      break;
    }

    case 'cancel': {
      const runId = args[1];
      if (!runId) {
        console.error('Usage: colony cancel <run-id>');
        process.exit(1);
      }
      cancelRun(runId);
      break;
    }

    // Config commands
    case 'config': {
      const subCmd = args[1];
      
      if (!subCmd) {
        // Show current config
        const config = loadConfig();
        console.log('Colony Configuration\n');
        console.log(yaml.dump(config, { indent: 2 }));
      } else if (subCmd === 'set') {
        const key = args[2];
        const value = args[3];
        if (!key || value === undefined) {
          console.error('Usage: colony config set <key> <value>');
          console.error('Examples:');
          console.error('  colony config set notifications.enabled false');
          console.error('  colony config set notifications.on_checkpoint true');
          process.exit(1);
        }
        
        const config = loadConfig();
        
        // Parse nested keys (e.g., "notifications.enabled")
        const keys = key.split('.');
        let target = config;
        for (let i = 0; i < keys.length - 1; i++) {
          if (!target[keys[i]]) target[keys[i]] = {};
          target = target[keys[i]];
        }
        
        // Parse value (boolean, number, or string)
        let parsedValue = value;
        if (value === 'true') parsedValue = true;
        else if (value === 'false') parsedValue = false;
        else if (!isNaN(value)) parsedValue = Number(value);
        
        target[keys[keys.length - 1]] = parsedValue;
        writeConfig(config);
        console.log(`✓ Set ${key} = ${parsedValue}`);
      } else {
        console.error(`Unknown config subcommand: ${subCmd}`);
        console.log('Available: set <key> <value>');
      }
      break;
    }

    // Audit commands
    case 'audit': {
      const subCmd = args[1];
      
      if (!subCmd) {
        showAuditDashboard();
      } else if (subCmd === 'agent') {
        const agentName = args[2];
        if (!agentName) {
          console.error('Usage: colony audit agent <agent-name>');
          process.exit(1);
        }
        showAgentAudit(agentName);
      } else if (subCmd === 'log') {
        let limit = 20;
        const limitIdx = args.indexOf('--limit');
        if (limitIdx !== -1 && args[limitIdx + 1]) {
          limit = parseInt(args[limitIdx + 1], 10);
        }
        showAuditLog(limit);
      } else if (subCmd === 'slow') {
        let limit = 10;
        const limitIdx = args.indexOf('--limit');
        if (limitIdx !== -1 && args[limitIdx + 1]) {
          limit = parseInt(args[limitIdx + 1], 10);
        }
        showSlowestTasks(limit);
      } else if (subCmd === 'failures') {
        let limit = 10;
        const limitIdx = args.indexOf('--limit');
        if (limitIdx !== -1 && args[limitIdx + 1]) {
          limit = parseInt(args[limitIdx + 1], 10);
        }
        showRecentFailures(limit);
      } else {
        console.error(`Unknown audit subcommand: ${subCmd}`);
        console.log('Available: agent <name>, log, slow, failures');
      }
      break;
    }

    // Learning commands
    case 'feedback': {
      const taskId = args[1];
      const feedbackText = args[2];
      if (!taskId || !feedbackText) {
        console.error('Usage: colony feedback <task-id> "feedback text"');
        process.exit(1);
      }
      
      // Find the task to get agent info
      const tasks = readTasks();
      const task = tasks.completed.find(t => t.id === taskId) ||
                   tasks.failed.find(t => t.id === taskId);
      
      if (!task) {
        console.error(`Task ${taskId} not found`);
        process.exit(1);
      }
      
      const entry = addFeedback(taskId, task.agent, feedbackText);
      logFeedbackReceived(taskId, task.agent, feedbackText);
      console.log(`✓ Feedback recorded for ${task.agent} task ${taskId}`);
      break;
    }

    case 'memory': {
      const agentName = args[1];
      if (!agentName) {
        console.error('Usage: colony memory <agent> [add "lesson"]');
        process.exit(1);
      }
      
      const subCmd = args[2];
      if (subCmd === 'add') {
        const lesson = args[3];
        if (!lesson) {
          console.error('Usage: colony memory <agent> add "lesson text"');
          process.exit(1);
        }
        
        // Determine section from flags
        let section = 'Lessons Learned';
        if (args.includes('--pattern')) section = 'Patterns That Work';
        if (args.includes('--mistake')) section = 'Mistakes Made';
        if (args.includes('--pref')) section = 'Preferences';
        
        if (addToAgentMemory(agentName, lesson, section)) {
          console.log(`✓ Added to ${agentName}'s "${section}"`);
        } else {
          console.log('Lesson already exists or section not found');
        }
      } else {
        showAgentMemory(agentName);
      }
      break;
    }

    case 'learn': {
      const subCmd = args[1];
      
      if (!subCmd) {
        showLearnings();
      } else if (subCmd === 'add') {
        const lesson = args[2];
        if (!lesson) {
          console.error('Usage: colony learn add "lesson" --category <category>');
          process.exit(1);
        }
        
        const catIdx = args.indexOf('--category');
        const category = catIdx !== -1 ? args[catIdx + 1] : 'general';
        
        const sourceIdx = args.indexOf('--source');
        const source = sourceIdx !== -1 ? args[sourceIdx + 1] : null;
        
        addLearning(lesson, category, source);
        console.log(`✓ Added shared learning to category: ${category}`);
      } else {
        console.error(`Unknown learn subcommand: ${subCmd}`);
        console.log('Available: add "lesson" --category <cat>');
      }
      break;
    }

    case 'context': {
      const subCmd = args[1];
      
      if (!subCmd) {
        showGlobalContext();
      } else if (subCmd === 'set') {
        const key = args[2];
        const value = args[3];
        if (!key || !value) {
          console.error('Usage: colony context set <key> <value>');
          process.exit(1);
        }
        setContextValue(key, value);
        console.log(`✓ Set ${key} = ${value}`);
      } else if (subCmd === 'add-fact') {
        const fact = args[2];
        if (!fact) {
          console.error('Usage: colony context add-fact "fact text"');
          process.exit(1);
        }
        addActiveFact(fact);
        console.log(`✓ Added active fact`);
      } else if (subCmd === 'add-decision') {
        const decision = args[2];
        if (!decision) {
          console.error('Usage: colony context add-decision "decision" --project <name>');
          process.exit(1);
        }
        const projIdx = args.indexOf('--project');
        const project = projIdx !== -1 ? args[projIdx + 1] : null;
        addDecision(decision, project);
        console.log(`✓ Added decision${project ? ` to project: ${project}` : ''}`);
      } else if (subCmd === 'add-project') {
        const project = args[2];
        if (!project) {
          console.error('Usage: colony context add-project "project name"');
          process.exit(1);
        }
        const ctx = getGlobalContext();
        if (!ctx.currentProjects.includes(project)) {
          ctx.currentProjects.push(project);
          writeGlobalContext(ctx);
        }
        console.log(`✓ Added project: ${project}`);
      } else {
        console.error(`Unknown context subcommand: ${subCmd}`);
        console.log('Available: set <key> <value>, add-fact "fact", add-decision "dec", add-project "name"');
      }
      break;
    }

    case 'retro': {
      let days = 7;
      const daysIdx = args.indexOf('--days');
      if (daysIdx !== -1 && args[daysIdx + 1]) {
        days = parseInt(args[daysIdx + 1], 10);
      }
      showRetro(days);
      break;
    }

    default:
      showHelp();
  }
}

// Import writeGlobalContext for context add-project
import { writeGlobalContext } from './learning.mjs';

main().catch(console.error);
```

### scripts/learning.mjs

```
#!/usr/bin/env node
/**
 * Learning System - Agent memory, feedback, and shared learnings
 * 
 * Provides:
 * - Per-agent persistent memory (markdown files)
 * - Feedback collection and storage
 * - Shared cross-agent learnings
 * - Global context for all agents
 */

import { readFileSync, writeFileSync, existsSync, mkdirSync, readdirSync } from 'fs';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';
import yaml from 'js-yaml';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);
const COLONY_DIR = join(__dirname, '..', 'colony');
const MEMORY_DIR = join(COLONY_DIR, 'memory');
const FEEDBACK_FILE = join(COLONY_DIR, 'feedback.json');
const LEARNINGS_FILE = join(COLONY_DIR, 'learnings.yaml');
const GLOBAL_CONTEXT_FILE = join(COLONY_DIR, 'global-context.json');
const AGENTS_FILE = join(COLONY_DIR, 'agents.yaml');

// ============ Directory Setup ============

function ensureMemoryDir() {
  if (!existsSync(MEMORY_DIR)) {
    mkdirSync(MEMORY_DIR, { recursive: true });
  }
}

// ============ Agent Memory ============

/**
 * Get agent memory file path
 */
function getMemoryPath(agentName) {
  ensureMemoryDir();
  return join(MEMORY_DIR, `${agentName}.md`);
}

/**
 * Get default memory content for a new agent
 */
function getDefaultMemory(agentName) {
  // Capitalize first letter
  const displayName = agentName.charAt(0).toUpperCase() + agentName.slice(1);
  return `# ${displayName}'s Memory

## Lessons Learned
- (populated over time as you complete tasks)

## Patterns That Work
- (document what works well)

## Mistakes Made
- (learn from errors to avoid repeating them)

## Preferences
- (any discovered preferences or style notes)

---
*This file is read at the start of each task and updated after completion.*
`;
}

/**
 * Read agent's memory file
 */
function getAgentMemory(agentName) {
  const path = getMemoryPath(agentName);
  try {
    return readFileSync(path, 'utf-8');
  } catch (e) {
    return getDefaultMemory(agentName);
  }
}

/**
 * Write agent's memory file
 */
function writeAgentMemory(agentName, content) {
  const path = getMemoryPath(agentName);
  ensureMemoryDir();
  writeFileSync(path, content);
}

/**
 * Add a lesson to agent's memory
 */
function addToAgentMemory(agentName, lesson, section = 'Lessons Learned') {
  let memory = getAgentMemory(agentName);
  
  // Find the section and add the lesson
  const sectionHeader = `## ${section}`;
  const sectionIndex = memory.indexOf(sectionHeader);
  
  if (sectionIndex !== -1) {
    // Find the next section or end
    const afterSection = memory.substring(sectionIndex + sectionHeader.length);
    const nextSectionMatch = afterSection.match(/\n## /);
    const insertPoint = nextSectionMatch 
      ? sectionIndex + sectionHeader.length + nextSectionMatch.index
      : memory.length;
    
    // Check if lesson already exists
    if (memory.includes(lesson.trim())) {
      return false; // Already exists
    }
    
    // Insert the new lesson
    const timestamp = new Date().toISOString().split('T')[0];
    const newLesson = `- ${lesson.trim()} (${timestamp})\n`;
    
    // Find last list item in section
    const sectionContent = memory.substring(sectionIndex, insertPoint);
    const lastDashIndex = sectionContent.lastIndexOf('\n-');
    
    if (lastDashIndex !== -1) {
      const absInsertPoint = sectionIndex + lastDashIndex + sectionContent.substring(lastDashIndex).indexOf('\n', 1) + 1;
      memory = memory.substring(0, absInsertPoint) + newLesson + memory.substring(absInsertPoint);
    } else {
      // Section is empty, add after placeholder
      const placeholderEnd = sectionIndex + sectionContent.indexOf('\n', sectionHeader.length + 1) + 1;
      memory = memory.substring(0, placeholderEnd) + newLesson + memory.substring(placeholderEnd);
    }
    
    writeAgentMemory(agentName, memory);
    return true;
  }
  
  return false;
}

/**
 * Initialize memory files for all agents
 */
function initializeAllAgentMemories() {
  ensureMemoryDir();
  
  try {
    const content = readFileSync(AGENTS_FILE, 'utf-8');
    const config = yaml.load(content);
    
    for (const agentName of Object.keys(config.agents)) {
      const path = getMemoryPath(agentName);
      if (!existsSync(path)) {
        writeAgentMemory(agentName, getDefaultMemory(agentName));
        console.log(`  Created memory for: ${agentName}`);
      }
    }
  } catch (e) {
    console.error('Error initializing memories:', e.message);
  }
}

// ============ Feedback ============

/**
 * Get default feedback structure
 */
function getDefaultFeedback() {
  return { entries: [] };
}

/**
 * Read feedback file
 */
function getFeedback() {
  try {
    return JSON.parse(readFileSync(FEEDBACK_FILE, 'utf-8'));
  } catch (e) {
    return getDefaultFeedback();
  }
}

/**
 * Write feedback file
 */
function writeFeedback(feedback) {
  writeFileSync(FEEDBACK_FILE, JSON.stringify(feedback, null, 2));
}

/**
 * Add feedback for a task
 */
function addFeedback(taskId, agent, feedback) {
  const data = getFeedback();
  const entry = {
    taskId,
    agent,
    feedback,
    ts: new Date().toISOString()
  };
  data.entries.push(entry);
  
  // Keep last 200 entries
  if (data.entries.length > 200) {
    data.entries = data.entries.slice(-200);
  }
  
  writeFeedback(data);
  return entry;
}

/**
 * Get feedback for a specific task
 */
function getTaskFeedback(taskId) {
  const data = getFeedback();
  return data.entries.filter(e => e.taskId === taskId);
}

/**
 * Get feedback for a specific agent
 */
function getAgentFeedback(agentName) {
  const data = getFeedback();
  return data.entries.filter(e => e.agent === agentName);
}

// ============ Shared Learnings ============

/**
 * Get default learnings structure
 */
function getDefaultLearnings() {
  return { learnings: [] };
}

/**
 * Read learnings file
 */
function getLearnings() {
  try {
    const content = readFileSync(LEARNINGS_FILE, 'utf-8');
    return yaml.load(content) || getDefaultLearnings();
  } catch (e) {
    return getDefaultLearnings();
  }
}

/**
 * Write learnings file
 */
function writeLearnings(learnings) {
  const content = yaml.dump(learnings, { lineWidth: 100 });
  writeFileSync(LEARNINGS_FILE, content);
}

/**
 * Add a shared learning
 */
function addLearning(lesson, category = 'general', source = null) {
  const data = getLearnings();
  const entry = {
    category,
    lesson,
    source,
    date: new Date().toISOString().split('T')[0]
  };
  data.learnings.push(entry);
  writeLearnings(data);
  return entry;
}

/**
 * Get learnings by category
 */
function getLearningsByCategory(category) {
  const data = getLearnings();
  return data.learnings.filter(l => l.category === category);
}

// ============ Global Context ============

/**
 * Get default global context
 */
function getDefaultGlobalContext() {
  return {
    currentProjects: [],
    preferences: {
      codeStyle: 'functional, ES modules',
      docStyle: 'concise, bullet points',
      timezone: 'America/Chicago'
    },
    activeFacts: [],
    recentDecisions: []
  };
}

/**
 * Read global context
 */
function getGlobalContext() {
  try {
    return JSON.parse(readFileSync(GLOBAL_CONTEXT_FILE, 'utf-8'));
  } catch (e) {
    return getDefaultGlobalContext();
  }
}

/**
 * Write global context
 */
function writeGlobalContext(context) {
  writeFileSync(GLOBAL_CONTEXT_FILE, JSON.stringify(context, null, 2));
}

/**
 * Set a preference or other top-level key
 */
function setContextValue(key, value) {
  const context = getGlobalContext();
  
  // Handle nested keys like "preferences.codeStyle"
  const keys = key.split('.');
  let obj = context;
  for (let i = 0; i < keys.length - 1; i++) {
    if (!(keys[i] in obj)) {
      obj[keys[i]] = {};
    }
    obj = obj[keys[i]];
  }
  obj[keys[keys.length - 1]] = value;
  
  writeGlobalContext(context);
  return context;
}

/**
 * Add an active fact
 */
function addActiveFact(fact) {
  const context = getGlobalContext();
  if (!context.activeFacts.includes(fact)) {
    context.activeFacts.push(fact);
    writeGlobalContext(context);
  }
  return context;
}

/**
 * Add a recent decision
 */
function addDecision(decision, project = null) {
  const context = getGlobalContext();
  const entry = {
    decision,
    project,
    date: new Date().toISOString().split('T')[0]
  };
  context.recentDecisions.push(entry);
  
  // Keep last 50 decisions
  if (context.recentDecisions.length > 50) {
    context.recentDecisions = context.recentDecisions.slice(-50);
  }
  
  writeGlobalContext(context);
  return entry;
}

/**
 * Add a project
 */
function addProject(projectName) {
  const context = getGlobalContext();
  if (!context.currentProjects.includes(projectName)) {
    context.currentProjects.push(projectName);
    writeGlobalContext(context);
  }
  return context;
}

/**
 * Remove a project
 */
function removeProject(projectName) {
  const context = getGlobalContext();
  context.currentProjects = context.currentProjects.filter(p => p !== projectName);
  writeGlobalContext(context);
  return context;
}

// ============ Retrospective ============

/**
 * Generate a retrospective summary of recent activity
 */
function generateRetro(days = 7) {
  const cutoff = new Date();
  cutoff.setDate(cutoff.getDate() - days);
  
  // Load tasks from tasks.json
  const tasksFile = join(COLONY_DIR, 'tasks.json');
  let tasks = { completed: [], failed: [] };
  try {
    tasks = JSON.parse(readFileSync(tasksFile, 'utf-8'));
  } catch (e) {}
  
  const recentCompleted = (tasks.completed || []).filter(t => 
    new Date(t.completedAt) > cutoff
  );
  const recentFailed = (tasks.failed || []).filter(t => 
    new Date(t.completedAt) > cutoff
  );
  
  // Load feedback
  const feedback = getFeedback();
  const recentFeedback = feedback.entries.filter(f =>
    new Date(f.ts) > cutoff
  );
  
  // Aggregate by agent
  const byAgent = {};
  for (const t of recentCompleted) {
    if (!byAgent[t.agent]) byAgent[t.agent] = { completed: 0, failed: 0, feedback: [] };
    byAgent[t.agent].completed++;
  }
  for (const t of recentFailed) {
    if (!byAgent[t.agent]) byAgent[t.agent] = { completed: 0, failed: 0, feedback: [] };
    byAgent[t.agent].failed++;
  }
  for (const f of recentFeedback) {
    if (!byAgent[f.agent]) byAgent[f.agent] = { completed: 0, failed: 0, feedback: [] };
    byAgent[f.agent].feedback.push(f.feedback);
  }
  
  return {
    period: { days, since: cutoff.toISOString() },
    summary: {
      totalCompleted: recentCompleted.length,
      totalFailed: recentFailed.length,
      totalFeedback: recentFeedback.length
    },
    byAgent,
    suggestions: generateSuggestions(byAgent, recentFailed)
  };
}

/**
 * Generate learning suggestions from retro data
 */
function generateSuggestions(byAgent, failures) {
  const suggestions = [];
  
  // Identify agents with high failure rates
  for (const [agent, stats] of Object.entries(byAgent)) {
    const total = stats.completed + stats.failed;
    if (total >= 3 && stats.failed / total > 0.3) {
      suggestions.push(`${agent} has ${Math.round((stats.failed / total) * 100)}% failure rate - review recent errors`);
    }
  }
  
  // Common error patterns
  const errorCounts = {};
  for (const f of failures) {
    const errorType = f.result?.split(':')[0] || 'unknown';
    errorCounts[errorType] = (errorCounts[errorType] || 0) + 1;
  }
  
  for (const [error, count] of Object.entries(errorCounts)) {
    if (count >= 2) {
      suggestions.push(`Repeated error type: "${error}" (${count} times)`);
    }
  }
  
  return suggestions;
}

// ============ Display Functions ============

function showAgentMemory(agentName) {
  const memory = getAgentMemory(agentName);
  console.log(memory);
}

function showLearnings() {
  const data = getLearnings();
  
  console.log('\n📚 Shared Learnings\n');
  
  if (data.learnings.length === 0) {
    console.log('   (no learnings yet)');
    console.log('\n   Add one: colony learn add "lesson" --category process');
    return;
  }
  
  // Group by category
  const byCategory = {};
  for (const l of data.learnings) {
    const cat = l.category || 'general';
    if (!byCategory[cat]) byCategory[cat] = [];
    byCategory[cat].push(l);
  }
  
  for (const [category, items] of Object.entries(byCategory)) {
    console.log(`\n📁 ${category}:`);
    for (const item of items) {
      console.log(`   • ${item.lesson}`);
      if (item.source) console.log(`     └─ source: ${item.source}`);
    }
  }
  console.log('');
}

function showGlobalContext() {
  const context = getGlobalContext();
  
  console.log('\n🌐 Global Context\n');
  
  console.log('📂 Current Projects:');
  if (context.currentProjects.length === 0) {
    console.log('   (none)');
  } else {
    for (const p of context.currentProjects) {
      console.log(`   • ${p}`);
    }
  }
  
  console.log('\n⚙️ Preferences:');
  for (const [key, value] of Object.entries(context.preferences || {})) {
    console.log(`   ${key}: ${value}`);
  }
  
  console.log('\n📌 Active Facts:');
  if ((context.activeFacts || []).length === 0) {
    console.log('   (none)');
  } else {
    for (const fact of context.activeFacts) {
      console.log(`   • ${fact}`);
    }
  }
  
  console.log('\n📋 Recent Decisions:');
  const decisions = (context.recentDecisions || []).slice(-5);
  if (decisions.length === 0) {
    console.log('   (none)');
  } else {
    for (const d of decisions) {
      const project = d.project ? ` [${d.project}]` : '';
      console.log(`   • ${d.decision}${project} (${d.date})`);
    }
  }
  
  console.log('');
}

function showRetro(days = 7) {
  const retro = generateRetro(days);
  
  console.log(`\n🔄 Retrospective (last ${days} days)\n`);
  console.log('─'.repeat(40));
  
  console.log('\n📊 Summary:');
  console.log(`   Completed: ${retro.summary.totalCompleted}`);
  console.log(`   Failed:    ${retro.summary.totalFailed}`);
  console.log(`   Feedback:  ${retro.summary.totalFeedback}`);
  
  if (Object.keys(retro.byAgent).length > 0) {
    console.log('\n👥 By Agent:');
    for (const [agent, stats] of Object.entries(retro.byAgent)) {
      const total = stats.completed + stats.failed;
      const successRate = total > 0 ? Math.round((stats.completed / total) * 100) : 100;
      console.log(`   ${agent.padEnd(12)} ${stats.completed} done, ${stats.failed} failed (${successRate}%)`);
      if (stats.feedback.length > 0) {
        console.log(`               📝 ${stats.feedback.length} feedback items`);
      }
    }
  }
  
  if (retro.suggestions.length > 0) {
    console.log('\n💡 Suggestions:');
    for (const suggestion of retro.suggestions) {
      console.log(`   • ${suggestion}`);
    }
  }
  
  console.log('');
}

// ============ Exports ============

export {
  // Memory
  getAgentMemory,
  writeAgentMemory,
  addToAgentMemory,
  getMemoryPath,
  initializeAllAgentMemories,
  
  // Feedback
  getFeedback,
  addFeedback,
  getTaskFeedback,
  getAgentFeedback,
  
  // Learnings
  getLearnings,
  addLearning,
  getLearningsByCategory,
  
  // Global Context
  getGlobalContext,
  writeGlobalContext,
  setContextValue,
  addActiveFact,
  addDecision,
  addProject,
  removeProject,
  
  // Retrospective
  generateRetro,
  
  // Display
  showAgentMemory,
  showLearnings,
  showGlobalContext,
  showRetro,
  
  // Paths
  MEMORY_DIR,
  FEEDBACK_FILE,
  LEARNINGS_FILE,
  GLOBAL_CONTEXT_FILE,
  
  // Setup
  ensureMemoryDir
};
```

