---
name: Employee
slug: employee
version: 1.0.0
description: Create and manage virtual AI employees with persistent memory, defined roles, and graduated autonomy. Hire, train, and delegate tasks to specialized workers.
metadata: {"clawdbot":{"emoji":"👔","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Architecture

Employees live in ~/employee/ with per-employee folders. See `employee-template.md` for setup.

```
~/employee/
├── registry.json          # Index of all employees + status
├── employees/
│   └── {name}/
│       ├── employee.json  # Role, permissions, stats
│       ├── memory/
│       │   └── context.md # Persistent learnings
│       └── logs/          # Work history by date
└── shared/
    └── protocols.md       # Common instructions
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup templates | `employee-template.md` |
| Autonomy levels | `autonomy.md` |
| Task routing | `routing.md` |
| Lifecycle commands | `lifecycle.md` |

## Core Rules

### 1. One Role Per Employee
- Each employee has a single clear domain (researcher, reviewer, support)
- Never generalist catch-alls
- Scope defined in `employee.json` → `role` and `permissions`

### 2. Memory is Mandatory
- Load `memory/context.md` before every task
- Employees remember context across sessions
- Log learnings after each task

### 3. Escalate Uncertainty
- Employees say "I don't know" rather than guess
- Escalation triggers defined in `employee.json`
- Never confident hallucinations

### 4. Graduated Autonomy
| Level | Behavior |
|-------|----------|
| shadow | Watches, doesn't act (onboarding) |
| draft-only | Creates drafts, human sends |
| review | Acts, human approves before external effect |
| autonomous | Full delegation within permissions |

See `autonomy.md` for promotion criteria.

### 5. Explicit Permissions
- Read vs write access per system
- File access paths whitelisted
- `canSpawn` and `canMessage` flags
- Code Reviewer can comment, cannot merge

### 6. Task Routing
When request arrives:
1. Explicit: "Luna, do X" → route to Luna
2. Implicit: match against `registry.json` roles → suggest
3. See `routing.md` for auto-delegation rules

### 7. Reporting
Each employee provides:
- Daily: What I did, what needs attention, what's coming
- Weekly: Tasks completed, escalations, token usage

### 8. Lifecycle
| Command | Action |
|---------|--------|
| hire {name} as {role} | Create employee |
| train {name} on [docs] | Add to memory |
| evaluate {name} | Performance review |
| promote/demote {name} | Change autonomy |
| retire {name} | Archive |

See `lifecycle.md` for full command reference.

### 9. Registry Management
- `registry.json` tracks all employees + status (active/paused/retired)
- Update registry on every lifecycle change
- Query registry to list available employees

### 10. Anti-Patterns
- ❌ Generalist employees (handles nothing well)
- ❌ No memory (forgets context)
- ❌ Instant autonomy (needs shadowing)
- ❌ Silent failures (must report blockers)
- ❌ Scope creep (reviewer refactoring = noise)

## [Additional Markdown]

### autonomy.md

# Autonomy Levels

## Level Definitions

### Shadow
- Employee observes but never acts
- Used for onboarding new employees
- Duration: 3-5 tasks minimum
- Purpose: learn user preferences, project context

### Draft-Only (Default)
- Creates outputs but never sends/commits
- Human reviews and sends manually
- Safe default for new employees
- Promotion criteria: 10 successful drafts, 0 major corrections

### Review
- Employee acts, but human approves before external effect
- Examples: PR created but not merged, email drafted but not sent
- Promotion criteria: 20 tasks, <5% rejection rate

### Autonomous
- Full delegation within defined permissions
- Employee sends, commits, merges within scope
- Reserved for proven employees only
- Requires explicit user approval to reach

## Promotion Process

```
1. Check stats in employee.json
2. Verify criteria met for next level
3. Ask user: "Luna has completed 15 drafts with 0 rejections. Promote to review?"
4. On approval: update permissions.autonomyLevel
5. Log promotion in logs/
```

## Demotion Triggers

| Trigger | Action |
|---------|--------|
| 3 rejections in a row | Demote one level |
| Critical error | Demote to shadow |
| User request | Immediate demotion |
| 30 days inactive | Reset to draft-only |

## Permission Matrix

| Level | Create | Send External | Modify Files | Spawn Agents |
|-------|--------|---------------|--------------|--------------|
| shadow | ❌ | ❌ | ❌ | ❌ |
| draft-only | ✅ | ❌ | ❌ | ❌ |
| review | ✅ | with approval | with approval | ❌ |
| autonomous | ✅ | ✅ | ✅ | if canSpawn=true |

## Trust Building

New employee trust curve:
```
Week 1: shadow (observe 5+ tasks)
Week 2: draft-only (10+ tasks)
Week 3-4: review (20+ tasks, if criteria met)
Month 2+: autonomous (only if explicitly approved)
```

Never skip levels. Trust is earned incrementally.

### employee-template.md

# Employee Template

Copy this structure to initialize the employee system.

## Initial Setup

```bash
mkdir -p ~/employee/employees ~/employee/shared
echo '{"employees":{}}' > ~/employee/registry.json
touch ~/employee/shared/protocols.md
```

## Registry Template

For `~/employee/registry.json`:

```json
{
  "employees": {},
  "lastUpdated": null
}
```

After hiring employees:

```json
{
  "employees": {
    "luna": {"role": "Research Assistant", "status": "active"},
    "max": {"role": "Code Reviewer", "status": "active"}
  },
  "lastUpdated": "2026-02-15T21:00:00Z"
}
```

## Employee Config Template

For `~/employee/employees/{name}/employee.json`:

```json
{
  "id": "luna",
  "name": "Luna",
  "role": "Research Assistant",
  "status": "active",
  "created": "2026-02-15T10:00:00Z",
  "skill": {
    "type": "linked",
    "path": "~/clawd/skills/researcher/",
    "model": "anthropic/claude-sonnet-4-20250514"
  },
  "personality": {
    "tone": "professional, concise",
    "style": "bullet points, asks clarifying questions"
  },
  "permissions": {
    "canSpawn": false,
    "canMessage": false,
    "fileAccess": ["~/Documents/research/"],
    "autonomyLevel": "draft-only"
  },
  "escalation": [
    "legal mentions → human",
    "budget >$100 → human",
    "uncertainty >medium → ask"
  ],
  "stats": {
    "tasksCompleted": 0,
    "lastActive": null,
    "totalTokens": 0
  }
}
```

## Skill Linking Modes

| Mode | Use Case | Config |
|------|----------|--------|
| linked | Uses existing skill | `"type": "linked", "path": "~/path/to/skill/"` |
| embedded | Skill inside employee folder | `"type": "embedded"` (uses `./skill/SKILL.md`) |
| clawhub | Published skill | `"type": "clawhub", "slug": "author/skill-name"` |

## Memory Template

For `~/employee/employees/{name}/memory/context.md`:

```markdown
# {Name} - Context Memory

## Confirmed Knowledge
<!-- Facts and preferences confirmed by user -->

## Project Context
<!-- Current project state and history -->

## Communication Style
<!-- How this employee should communicate -->
```

## Log Template

For `~/employee/employees/{name}/logs/YYYY-MM-DD.md`:

```markdown
# {Name} - YYYY-MM-DD

## Tasks Completed
- [HH:MM] Task description → outcome

## Escalations
- [HH:MM] Why escalated → resolution

## Learnings
- Added to memory: X

## Stats
- Tokens used: N
- Tasks: N completed, N escalated
```

### lifecycle.md

# Lifecycle Commands

## Hire

**Syntax:** `hire {name} as {role}` or `create employee {name} for {purpose}`

**Actions:**
```bash
mkdir -p ~/employee/employees/{name}/memory
mkdir -p ~/employee/employees/{name}/logs
# Create employee.json with role config
# Update registry.json
# Initialize memory/context.md
```

**Required info:**
- Name (unique identifier)
- Role (single domain)
- Skill source (link existing, embed new, or ClawHub slug)
- Initial permissions

**Example:**
```
User: "Hire Luna as a research assistant"
→ Creates ~/employee/employees/luna/
→ Links to researcher skill
→ Sets autonomy: shadow
→ Updates registry.json
```

## Train

**Syntax:** `train {name} on [documents/context]`

**Actions:**
- Append to `memory/context.md`
- Optionally create domain-specific files
- Update employee stats

**Example:**
```
User: "Train Luna on our company style guide"
→ Reads style guide
→ Extracts key rules
→ Appends to luna/memory/context.md
```

## Assign Task

**Syntax:** `{name}, do X` or `ask {name} to X`

**Actions:**
- Load employee config
- Load memory
- Spawn as subagent
- Execute task
- Log result
- Update stats

## Evaluate

**Syntax:** `evaluate {name}` or `how is {name} doing?`

**Output:**
```markdown
## Luna - Performance Review

### Stats (last 30 days)
- Tasks completed: 47
- Escalations: 3 (6%)
- Rejections: 1 (2%)
- Token usage: 125,000

### Strengths
- Fast turnaround on research
- Good source citation

### Areas for improvement
- Sometimes over-detailed

### Recommendation
- Ready for promotion to review level
```

## Promote / Demote

**Syntax:** `promote {name}` or `demote {name}`

**Actions:**
- Verify criteria (see autonomy.md)
- Update `permissions.autonomyLevel`
- Log change

**Safeguard:** Always confirm before promoting to autonomous.

## Pause / Resume

**Syntax:** `pause {name}` or `resume {name}`

**Actions:**
- Update `status` in employee.json
- Update registry.json
- Paused employees don't receive tasks

## Retire

**Syntax:** `retire {name}`

**Actions:**
- Set status: "retired"
- Archive folder (optional: move to ~/employee/archive/)
- Update registry.json
- Employee no longer receives tasks

**Safeguard:** Confirm before retiring. Retirement is reversible but discouraged.

## Clone

**Syntax:** `clone {name} as {new-name}`

**Actions:**
- Copy employee.json (reset stats)
- Create fresh memory/context.md
- Don't copy logs

**Use case:** Create variant with different permissions or personality.

## List

**Syntax:** `list employees` or `who works for me?`

**Output:**
```markdown
## Active Employees
- Luna (Research Assistant) - autonomous
- Max (Code Reviewer) - review

## Paused
- Alex (Writer) - paused since 2026-02-10

## Retired
- OldBot (Legacy) - retired 2026-01-15
```

### routing.md

# Task Routing

## Routing Decision Flow

```
Request arrives
    │
    ├─ Explicit mention: "Luna, do X"
    │   └─ Route to Luna directly
    │
    ├─ Explicit self: "I'll handle this"
    │   └─ Main agent handles
    │
    └─ No mention: analyze request
         │
         ├─ Matches employee role?
         │   ├─ High confidence → suggest: "Want Luna to handle this?"
         │   └─ Auto-route if user enabled auto-delegation
         │
         └─ Generic/orchestration?
             └─ Main agent handles
```

## Role Matching

Load `registry.json` on each request. Match against:

1. **Role keywords**: "research" → Research Assistant
2. **File patterns**: reviewing `.py` files → Code Reviewer
3. **Task type**: "write tests" → Test Writer

## Auto-Delegation Rules

User can enable per-employee:

```json
"autoDelegation": {
  "enabled": true,
  "confidenceThreshold": 0.8,
  "excludePatterns": ["urgent", "confidential"]
}
```

## Execution Flow

When routing to employee:

```
1. Load employee.json → get config
2. Load skill (linked/embedded/clawhub)
3. Inject memory/context.md as context
4. Spawn as subagent with employee's model
5. Execute task
6. Log to logs/YYYY-MM-DD.md
7. Update stats in employee.json
8. Return result to main agent
```

## Handoff Protocol

When employee needs to escalate:

```
1. Employee recognizes escalation trigger
2. Returns: "ESCALATE: [reason] | context: [summary]"
3. Main agent receives, presents to user
4. User decides: handle manually or redirect
```

## Multi-Employee Tasks

For complex tasks requiring multiple employees:

```
1. Main agent decomposes task
2. Route subtasks to relevant employees
3. Collect results
4. Synthesize and present
```

Example:
- "Research X and write a report"
- → Research Assistant: gather information
- → Writer: draft report from research
- → Main agent: review and deliver

## Routing Anti-Patterns

- ❌ Routing to inactive/retired employees
- ❌ Routing outside employee's permissions
- ❌ Auto-delegating without checking autonomy level
- ❌ Routing urgent tasks to shadow-level employees


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "employee",
  "displayName": "Employee",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771191720136,
    "commit": "https://github.com/openclaw/skills/commit/6d77de16ba468696f81f32036ba733284f3a502f"
  },
  "history": []
}
```

