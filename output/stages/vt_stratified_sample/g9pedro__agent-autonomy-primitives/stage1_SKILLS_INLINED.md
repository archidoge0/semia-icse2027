---
name: agent-autonomy-primitives
description: Build long-running autonomous agent loops using ClawVault primitives (tasks, projects, memory types, templates, heartbeats). Use when setting up agent autonomy, creating task-driven execution loops, customizing primitive schemas, wiring heartbeat-based work queues, or teaching an agent to manage its own backlog. Also use when adapting primitives to an existing agent setup or designing multi-agent collaboration through shared vaults.
---

# Agent Autonomy Primitives

Turn any AI agent into a self-directing worker using five composable primitives: **typed memory**, **task files**, **project grouping**, **template schemas**, and **heartbeat loops**.

## Prerequisites

```bash
npm install -g clawvault
clawvault init
```

## The Five Primitives

### 1. Typed Memory

Every memory has a type. The type determines where it lives and how it's retrieved.

| Type | Directory | When to Use |
|------|-----------|-------------|
| `decision` | `decisions/` | Recording a choice with rationale |
| `lesson` | `lessons/` | Something learned from experience |
| `person` | `people/` | Contact info, relationship context |
| `commitment` | `commitments/` | Promise made, deliverable owed |
| `preference` | `preferences/` | How someone likes things done |
| `fact` | `inbox/` | Raw information to file later |
| `project` | `projects/` | Workstream with goals and status |

Store with type:
```bash
clawvault remember decision "Chose Resend over SendGrid" --content "Lower cost, better DX, webhook support"
clawvault remember lesson "LLMs rewrite keywords during compression" --content "Always post-process with regex"
```

**Rule:** If you know WHAT KIND of thing it is, use the right command. Dumping everything into daily notes defeats retrieval later.

### 2. Task Primitives

A task is a markdown file with YAML frontmatter in `tasks/`:

```yaml
---
status: open
priority: high
owner: your-agent-name
project: my-project
due: 2026-03-01
tags: [infrastructure, deploy]
estimate: 2h
---
# Deploy API to production

## Context
Server provisioned. Need Dockerfile fix.

## Next Steps
- Fix binding to 0.0.0.0
- Add health endpoint
- Push and verify
```

Create tasks:
```bash
clawvault task add "Deploy API to production" \
  --priority high \
  --owner my-agent \
  --project my-project \
  --due 2026-03-01 \
  --tags "infrastructure,deploy"
```

Update status:
```bash
clawvault task update deploy-api-to-production --status in-progress
clawvault task done deploy-api-to-production --reason "Deployed, health check passing"
```

**Statuses:** `open` → `in-progress` → `done` (or `blocked`)
**Priorities:** `critical` > `high` > `medium` > `low`

### 3. Project Grouping

Projects group related tasks with metadata:

```bash
clawvault project add "Outbound Engine" \
  --owner pedro \
  --client versatly \
  --tags "gtm,sales" \
  --deadline 2026-03-15
```

Tasks reference projects via the `project` field. Filter tasks by project:
```bash
clawvault task list --project outbound-engine
```

### 4. Template Schemas

Templates are YAML schema definitions that control what fields exist on every primitive. They live in `templates/` in your vault.

See [references/template-customization.md](references/template-customization.md) for full customization guide.

Key points:
- Vault templates override builtins — drop a `task.md` in `templates/` to change the schema
- Add fields (e.g., `sprint`, `effort`, `client`) by editing the template
- Remove fields you don't need
- Change defaults (e.g., default priority = `high`)
- Validation is advisory — warns but never blocks

### 5. Heartbeat Loop

The heartbeat is the autonomy mechanism. Wire it into your agent's periodic wake cycle.

**Every heartbeat (e.g., every 30 minutes):**

```
1. clawvault task list --owner <agent-name> --status open
2. Sort by: priority (critical first), then due date (soonest first)
3. Pick the highest-impact task executable RIGHT NOW
4. Execute it
5. On completion: clawvault task done <slug> --reason "what was done"
6. On blocker: clawvault task update <slug> --status blocked --blocked-by "reason"
7. If new work discovered: clawvault task add "new task" --priority <p> --project <proj>
8. If lesson learned: clawvault remember lesson "what happened"
9. Go back to sleep
```

**Implementation for OpenClaw agents:**

Add to your `HEARTBEAT.md`:
```markdown
## Task-Driven Autonomy

Every heartbeat:
1. `clawvault task list --owner <your-name> --status open` → your work queue
2. Sort by priority + due date
3. Pick highest-impact task you can execute NOW
4. Work it. Update status. Mark done. Report.
5. Check for tasks due within 24h — those get priority
```

For cron-based agents, schedule a recurring job:
```
Schedule: every 30 minutes
Action: Read task queue, pick highest priority, execute, report
```

## Composing Primitives into Autonomy

The power is in composition, not any single primitive:

```
Wake → Read memory → Check tasks → Execute → Learn → Update memory → Sleep
         ↑                                      |
         └──────────────────────────────────────┘
```

Each cycle compounds:
- **Memory** feeds context into task execution (decisions, lessons, preferences inform how work gets done)
- **Task execution** generates new memories (lessons learned, decisions made, commitments created)
- **Lessons** improve future execution (mistakes aren't repeated)
- **Wiki-links** (`[[entity-name]]`) build a knowledge graph across all files
- **Projects** provide scope boundaries so the agent doesn't drift

## Adapting to Your Setup

See [references/adaptation-guide.md](references/adaptation-guide.md) for detailed patterns on:
- Wiring primitives into existing agent frameworks (OpenClaw, LangChain, CrewAI, custom)
- Choosing which primitives to adopt (start minimal, add as needed)
- Multi-agent collaboration through shared vaults
- Migrating from other memory systems

## Quick Start: Zero to Autonomous in 5 Minutes

```bash
# 1. Install and init
npm install -g clawvault
clawvault init

# 2. Create your first project
clawvault project add "My Project" --owner my-agent

# 3. Create tasks
clawvault task add "Set up monitoring" --priority high --owner my-agent --project my-project
clawvault task add "Write API docs" --priority medium --owner my-agent --project my-project

# 4. Wire into heartbeat (add to HEARTBEAT.md or cron)
# "Every 30min: clawvault task list --owner my-agent --status open, pick top task, execute"

# 5. Start working
clawvault task update set-up-monitoring --status in-progress
# ... do the work ...
clawvault task done set-up-monitoring --reason "Prometheus + Grafana configured"
clawvault remember lesson "UptimeRobot free tier only checks every 5min" --content "Use Better Stack for <1min checks"
```

## Anti-Patterns

| Don't | Do Instead |
|-------|-----------|
| Store everything in one big memory file | Use typed memory — decisions/, lessons/, people/ |
| Create tasks without owner/project | Always set `--owner` and `--project` |
| Ask "what should I work on?" | Read your task queue and decide |
| Forget lessons after learning them | `clawvault remember lesson` immediately |
| Skip marking tasks done | Always `task done --reason` — the ledger tracks transitions |
| Create tasks for vague ideas | Put ideas in `backlog/`, promote to `tasks/` when ready |
| Modify template schemas constantly | Stabilize schemas early — field renames break existing files |

## Obsidian Integration

Because everything is markdown + YAML frontmatter, Obsidian renders your agent's workspace as a human-readable dashboard:

- **Kanban board** — open `all-tasks.base` in Obsidian Bases, drag between status columns
- **Blocked view** — `blocked.base` shows what needs human input
- **By owner** — `by-owner.base` shows what each agent is working on
- **By project** — `by-project.base` scopes views per workstream

The same file is both the agent's data structure AND the human's UI. No sync layer needed.

## [Additional Markdown]

### references/adaptation-guide.md

# Adaptation Guide

How to wire ClawVault primitives into different agent setups.

## Adoption Strategy: Start Minimal

Don't adopt all five primitives at once. Start with what solves your biggest pain:

| Pain Point | Start With | Add Later |
|-----------|-----------|-----------|
| Agent forgets everything | Typed memory (decisions, lessons) | Projects, tasks |
| Agent can't self-direct | Task primitives + heartbeat | Template customization |
| No visibility into agent work | Tasks + Obsidian Bases | Projects, wiki-links |
| Multiple agents duplicate work | Shared vault + projects | Task ownership, templates |

## OpenClaw Agents

OpenClaw agents have built-in heartbeat support. Wire primitives into `HEARTBEAT.md`:

```markdown
## Task-Driven Autonomy
Every heartbeat:
1. `clawvault task list --owner <name> --status open`
2. Sort by priority + due
3. Pick top task, execute, mark done
4. Create new tasks for discovered work
```

**OpenClaw hooks** (in `skills/clawvault/hooks/`) auto-checkpoint on session end and detect context death on startup. These complement task primitives by ensuring progress isn't lost.

**Cron jobs** for isolated task execution:
```
Schedule: every 30 minutes
Payload: "Check your task queue. Pick the highest priority open task owned by you. Execute it. Report what you did."
Session: isolated (doesn't pollute main session context)
```

## LangChain / LangGraph Agents

Wrap ClawVault CLI calls in tool functions:

```python
import subprocess
import json

def list_tasks(owner: str) -> str:
    result = subprocess.run(
        ["clawvault", "task", "list", "--owner", owner, "--status", "open", "--json"],
        capture_output=True, text=True,
        env={**os.environ, "CLAWVAULT_PATH": "/path/to/vault"}
    )
    return result.stdout

def complete_task(slug: str, reason: str) -> str:
    result = subprocess.run(
        ["clawvault", "task", "done", slug, "--reason", reason],
        capture_output=True, text=True,
        env={**os.environ, "CLAWVAULT_PATH": "/path/to/vault"}
    )
    return result.stdout
```

Add these as tools to your agent's tool set. The agent calls them like any other tool.

## CrewAI / AutoGen

Same pattern — wrap CLI in tool functions. The vault is framework-agnostic because it's just files.

For CrewAI specifically, map ClawVault projects to CrewAI tasks:
- CrewAI `Task` = ClawVault project (high-level goal)
- CrewAI agent actions = ClawVault tasks (specific steps)

## Custom Agent Loops

If you have a custom loop, add three integration points:

```
1. ON WAKE:
   - Read recent memory: clawvault context "current focus"
   - Check task queue: clawvault task list --owner <name> --status open

2. DURING EXECUTION:
   - Update task status: clawvault task update <slug> --status in-progress
   - Store discoveries: clawvault remember lesson/decision/fact "..."
   - Create follow-ups: clawvault task add "..." --priority <p>

3. ON COMPLETION:
   - Mark done: clawvault task done <slug> --reason "..."
   - Checkpoint: clawvault checkpoint --working-on "..."
```

## Multi-Agent Collaboration

Multiple agents sharing a vault need ownership conventions:

1. **Set `CLAWVAULT_PATH`** to the same directory for all agents
2. **Use `--owner`** on every task to prevent conflicts
3. **Convention:** agents only pick up tasks owned by them (or unowned)
4. **Handoffs:** change owner to transfer work: `clawvault task update <slug> --owner other-agent`

Example — two agents sharing work:
```bash
# Agent A creates a task for Agent B
clawvault task add "Review PR #42" --owner agent-b --project shared-project --priority high

# Agent B picks it up during heartbeat
clawvault task list --owner agent-b --status open
clawvault task update review-pr-42 --status in-progress
# ... does the review ...
clawvault task done review-pr-42 --reason "Approved, 2 minor comments"
clawvault remember lesson "PR #42 had a race condition in webhook handler" --content "Always use mutex for shared state"
```

Both agents benefit from the lesson. Neither needed a message bus.

## Migrating from Other Memory Systems

### From vector databases (Mem0, Zep, Pinecone)
Export memories as text → categorize by type → store with `clawvault remember <type>`. The filesystem approach consistently outperforms vector-only retrieval (74% vs 68.5% on LoCoMo benchmark).

### From plain text files
If you already have markdown notes, run `clawvault init` in the same directory. ClawVault works alongside existing files. Gradually move content into typed directories.

### From Notion / Linear / Jira
Export tasks as CSV/JSON → write a script that calls `clawvault task add` for each. Map status fields to ClawVault's `open/in-progress/blocked/done`.

## Environment Variables

| Variable | Purpose |
|----------|---------|
| `CLAWVAULT_PATH` | Vault location (required if not running from vault dir) |
| `CLAWVAULT_COMPRESSION_PROVIDER` | LLM for observation compression (default: gemini) |
| `CLAWVAULT_COMPRESSION_MODEL` | Model name for compression |

Set in your agent's environment or shell config.

### references/template-customization.md

# Template Customization Guide

Templates define the schema for every primitive. Customize them to match your workflow.

## How Templates Work

ClawVault loads templates in priority order:
1. **Vault templates** (`your-vault/templates/*.md`) — highest priority
2. **Builtin templates** (shipped with ClawVault) — fallback

To customize, copy a builtin template to your vault's `templates/` directory and edit it.

## Template Schema Format

```yaml
---
primitive: task
description: What this template creates.
fields:
  field_name:
    type: string          # string, number, boolean, date, datetime, string[], array
    required: true         # must be present on every document
    default: "value"       # applied when field not explicitly set
    enum: [a, b, c]       # allowed values (advisory)
    description: "..."     # human-readable explanation
---

# {{title}}

{{content}}
```

## Adding Custom Fields

Add a field to the `fields:` block in the template YAML:

```yaml
fields:
  sprint:
    type: string
    description: Sprint identifier (e.g., S24-03)
  effort:
    type: string
    default: "1h"
    description: Estimated effort (1h, 2d, 1w)
  client:
    type: string
    description: Client this task is for
```

After adding fields:
- `clawvault task add` generates files with the new fields
- Obsidian Bases views automatically pick up new columns
- Existing tasks still work (missing fields are simply absent)

## Changing Defaults

Override defaults to match your team's conventions:

```yaml
fields:
  priority:
    type: string
    default: high           # changed from no default
    enum: [critical, high, medium, low]
  status:
    type: string
    required: true
    default: backlog        # changed from "open"
    enum: [backlog, open, in-progress, blocked, done]
```

## Restricting Values

Use `enum` to limit what values are accepted:

```yaml
fields:
  category:
    type: string
    enum: [bug, feature, chore, spike]
    description: Task category for reporting
```

Validation is advisory — `validateFrontmatter()` reports violations but doesn't block creation. This keeps agents fast while letting tooling surface warnings.

## Creating New Primitive Types

Create entirely new primitives by adding a template:

```yaml
# templates/sprint.md
---
primitive: sprint
description: Sprint planning document
fields:
  number:
    type: number
    required: true
  start:
    type: date
    required: true
  end:
    type: date
    required: true
  goal:
    type: string
    description: Sprint goal statement
  velocity:
    type: number
    description: Planned story points
---

# Sprint {{title}}

## Goal
{{content}}

## Planned Work
- [ ] 

## Retro Notes
- 
```

## Modifying the Body Scaffold

The body below the YAML `---` is the document scaffold. Customize it to include sections your team needs:

```yaml
---
# ... fields ...
---

# {{title}}

{{links_line}}

## Acceptance Criteria
- [ ] 

## Technical Notes


## Dependencies
- 

## Testing
- [ ] Unit tests
- [ ] Integration tests
```

## Template Variables

Available in defaults and body:

| Variable | Expands To |
|----------|-----------|
| `{{title}}` | Document title |
| `{{date}}` | Current date (YYYY-MM-DD) |
| `{{datetime}}` | Current ISO timestamp |
| `{{type}}` | Primitive type name |
| `{{content}}` | Provided body content |
| `{{links_line}}` | Auto-generated wiki-links |

## Regenerating Bases Views

After changing templates, regenerate Obsidian Bases views:

```bash
clawvault setup --bases --force
```

This updates `.base` files to include any new fields in table/card views.

## Migration Tips

When changing schemas on an existing vault:

1. **Adding fields** — safe, existing files just won't have the field
2. **Removing fields** — safe, existing files keep the field but new ones won't have it
3. **Renaming fields** — BREAKING, existing files still use the old name. Run a find-and-replace across `tasks/*.md` if needed
4. **Changing enum values** — safe for new files, existing files keep old values
5. **Changing defaults** — only affects newly created files

**Golden rule:** Add freely, rename carefully, never delete without migrating.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "g9pedro",
  "slug": "agent-autonomy-primitives",
  "displayName": "Agent Autonomy Primitives",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771207182647,
    "commit": "https://github.com/openclaw/skills/commit/6027a5c4be9ff5f2e0fa6ba60610573b2da372c1"
  },
  "history": []
}
```

