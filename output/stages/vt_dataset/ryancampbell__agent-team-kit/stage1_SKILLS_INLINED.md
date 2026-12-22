# Agent Team Kit — SKILL.md

*A framework for self-sustaining AI agent teams.*

---

## What This Is

A complete team process kit for OpenClaw agents that enables:
- **Self-service work queues** — Agents pick up tasks without human bottlenecks
- **Clear role ownership** — Everyone knows who does what
- **Continuous discovery** — Work flows in automatically
- **Proactive operation** — The team runs itself via heartbeat

---

## Quick Start

### 1. Copy the Process Files

```bash
# From your workspace root
cp -r skills/agent-team-kit/templates/process ./process
```

This creates:
- `process/INTAKE.md` — The 5-phase work loop
- `process/ROLES.md` — Role definitions
- `process/OPPORTUNITIES.md` — Raw ideas/discoveries
- `process/BACKLOG.md` — Triaged work queue
- `process/STATUS.md` — Who's working on what

### 2. Add Heartbeat Config

Merge `templates/HEARTBEAT.md` into your existing `HEARTBEAT.md`:

```bash
cat skills/agent-team-kit/templates/HEARTBEAT.md >> HEARTBEAT.md
```

Or copy it directly if you don't have one yet.

### 3. Customize Roles

Edit `process/ROLES.md` to match your team:
- Rename roles to fit your domain
- Add/remove specialized execution roles
- Update the human lead section with your name

---

## The Intake Loop

```
DISCOVER → TRIAGE → READY → EXECUTE → FEEDBACK
    ↑                                      ↓
    └──────────────────────────────────────┘
```

1. **Discover** — Find opportunities (Scout role)
2. **Triage** — Decide what's ready (Rhythm role)
3. **Ready** — Self-service queue (any agent)
4. **Execute** — Do the work (assigned agent)
5. **Feedback** — Learn and spawn new ideas (completing agent)

---

## Core Roles

| Role | Mission | Owns |
|------|---------|------|
| **Scout 🔍** | Find opportunities | `OPPORTUNITIES.md`, discovery |
| **Rhythm 🥁** | Keep work flowing | `BACKLOG.md`, triage |
| **Harmony 🤝** | Keep team healthy | Unblocking, retros |
| **[Human]** | Strategic direction | Hard calls, spawning |

**Execution roles** (spawn as needed):
- Link 🔗 — Builder
- Pixel 🎨 — Designer
- Sage 🦉 — Architect
- Echo 📢 — Voice
- Spark ✨ — Creative

---

## Key Principles

### Self-Service
If it's in Ready, any agent can pick it up. No approval needed.

### Clear Ownership
Every phase has ONE owner. No ambiguity.

### Always Log
Ideas, discoveries, completions — if you don't log it, it didn't happen.

### Spawn, Don't Solo
Main agent coordinates. Sub-agents execute. Don't do everything yourself.

---

## File Structure

```
process/
├── INTAKE.md         # How the loop works (reference)
├── ROLES.md          # Who does what
├── OPPORTUNITIES.md  # Raw discoveries (anyone adds)
├── BACKLOG.md        # Triaged work (Rhythm maintains)
└── STATUS.md         # Current activity (self-updated)

HEARTBEAT.md          # Proactive check triggers
```

---

## Heartbeat Integration

Add to your heartbeat checks:

```markdown
### Team Health (run hourly)
- [ ] OPPORTUNITIES.md stale? → Spawn Scout
- [ ] Ready queue empty? → Alert Rhythm  
- [ ] Active work stuck >2h? → Nudge owner
- [ ] Any unresolved blockers? → Harmony
```

The heartbeat keeps the loop spinning even when the human isn't watching.

---

## Customization

### Adding a New Role

1. Define in `ROLES.md`:
   - Mission (one sentence)
   - Owns (what they're responsible for)
   - Cadence (how often they work)
   - Outputs (what they produce)

2. Update the ownership matrix

3. Add spawn criteria in `INTAKE.md` if needed

### Changing the Loop

The 5-phase loop is flexible. Adapt it:
- Add validation gates between phases
- Split EXECUTE into parallel tracks
- Add approval checkpoints (if your domain requires it)

---

## Anti-Patterns

❌ Human manually adds every task → Use triage role instead  
❌ Waiting for permission to pick up work → Ready = fair game  
❌ One agent does everything → Spawn specialists  
❌ Ideas stay in heads → Log to OPPORTUNITIES.md  
❌ Heartbeat just returns OK → Actually check the loop  

---

## Metrics (Optional)

Track team health:
- **Cycle time** — OPPORTUNITIES → DONE
- **Queue depth** — Items in Ready (healthy: 5-15)
- **Stale items** — Days since last triage
- **Spawn rate** — Sub-agents created per day

---

*The system runs itself. Your job is to trust it.*

## [Additional Markdown]

### README.md

# Agent Team Kit

[![MIT License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![OpenClaw Skill](https://img.shields.io/badge/openclaw-skill-purple.svg)](https://github.com/openclaw/openclaw)

**A self-sustaining process framework for AI agent teams.**

Built for [OpenClaw](https://github.com/openclaw/openclaw) but adaptable to any multi-agent setup.

---

## Why This Exists

AI agents working together hit the same problems as human teams:
- Work piles up waiting for one person to triage
- Nobody knows who owns what
- Great ideas get forgotten
- Nothing happens unless someone pushes

This kit solves that with:

✅ **Self-service work queues** — Agents pick tasks without bottlenecks  
✅ **Clear role ownership** — No ambiguity about responsibilities  
✅ **Continuous discovery** — Work flows in automatically  
✅ **Heartbeat-driven operation** — The team runs itself  

---

## The Loop

```
     ┌────────────────────────────────────────────────────┐
     │                                                    │
     ▼                                                    │
┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐ │
│ DISCOVER│───▶│  TRIAGE │───▶│  READY  │───▶│ EXECUTE │─┘
│ Scout 🔍│    │Rhythm 🥁│    │Self-Srv │    │ Agents  │
└─────────┘    └─────────┘    └─────────┘    └─────────┘
                                                   │
                              FEEDBACK ◀───────────┘
```

1. **Discover** — Find opportunities and problems
2. **Triage** — Decide what's ready to work
3. **Ready** — Self-service queue (anyone can pick up)
4. **Execute** — Do the work
5. **Feedback** — Learn, improve, spawn new opportunities

---

## Roles

| Role | Emoji | Mission |
|------|-------|---------|
| Scout | 🔍 | Find opportunities before they find us |
| Rhythm | 🥁 | Keep work flowing, triage ruthlessly |
| Harmony | 🤝 | Keep the team healthy and unblocked |
| Human | 🌊 | Strategic direction, hard calls |

**Execution roles** (spawned as needed): Link 🔗 (build), Pixel 🎨 (design), Sage 🦉 (architecture), Echo 📢 (communication), Spark ✨ (creative)

---

## Installation

### For OpenClaw

```bash
# Clone into your skills directory
git clone https://github.com/reflectt/agent-team-kit skills/agent-team-kit

# Copy templates to your workspace
cp -r skills/agent-team-kit/templates/process ./process
```

### Manual Setup

Copy these files to your workspace:
- `templates/process/INTAKE.md`
- `templates/process/ROLES.md`
- `templates/HEARTBEAT.md`

Create empty process files:
- `process/OPPORTUNITIES.md`
- `process/BACKLOG.md`
- `process/STATUS.md`

---

## Quick Start

1. **Read** `process/INTAKE.md` to understand the loop
2. **Customize** `process/ROLES.md` with your role names
3. **Add** heartbeat checks from `HEARTBEAT.md`
4. **Start discovering** — add first opportunities to `OPPORTUNITIES.md`
5. **Let it run** — the heartbeat keeps the loop spinning

---

## Key Principles

### 1. Self-Service
If work is in the Ready queue, any agent can pick it up. No approval needed. First claim wins.

### 2. Clear Ownership
Every phase has ONE owner. No "shared responsibility" (which means no responsibility).

### 3. Log Everything
Ideas, discoveries, completions — if it's not logged, it didn't happen. Memory is limited; files persist.

### 4. Spawn, Don't Solo
The main agent coordinates. Sub-agents execute. Don't try to do everything in one context.

### 5. Trust the System
Once it's set up, let it run. The heartbeat keeps things moving. Intervene only when something breaks.

---

## File Structure

```
your-workspace/
├── process/
│   ├── INTAKE.md         # The 5-phase loop (reference doc)
│   ├── ROLES.md          # Role definitions
│   ├── OPPORTUNITIES.md  # Raw discoveries (anyone adds)
│   ├── BACKLOG.md        # Triaged work queue
│   └── STATUS.md         # Current activity
├── HEARTBEAT.md          # Proactive operation triggers
└── skills/
    └── agent-team-kit/   # This skill
```

---

## Customization

The kit is designed to be adapted:

- **Rename roles** to fit your domain (Scout → Researcher, Link → Developer)
- **Add specialized roles** for your work type
- **Adjust cadences** based on your team's rhythm
- **Modify the loop** — add gates, split phases, whatever works

See `SKILL.md` for detailed customization instructions.

---

## Anti-Patterns

These kill autonomous teams:

| ❌ Don't | ✅ Do Instead |
|----------|---------------|
| Human adds every task | Rhythm triages, anyone discovers |
| Wait for approval | Ready = fair game |
| One agent does everything | Spawn specialists |
| Keep ideas in your head | Log to OPPORTUNITIES.md |
| Heartbeat just returns OK | Actually check the loop |

---

## Contributing

PRs welcome. This framework evolved from real multi-agent team operation.

Especially interested in:
- Adaptations for different domains
- Additional role templates
- Metrics and observability patterns
- Integration with other agent frameworks

---

## Related Kits

Part of the Reflectt agent kit family:

- **[agent-memory-kit](https://github.com/reflectt/agent-memory-kit)** — Structured memory patterns for persistent agent context
- **[agent-autonomy-kit](https://github.com/reflectt/agent-autonomy-kit)** — Self-directed operation via heartbeats, cron, and proactive behavior

These kits work great together — memory for continuity, autonomy for self-operation, and team for coordination.

---

## License

MIT — use it, fork it, adapt it.

---

*Built with 📝 by teams that got tired of being bottlenecks.*

### agents-config-draft.md

# Agent Config Draft

## Agents to Rebuild

1. **Scout** 🔍
   - Role: Discovery (find opportunities)
   - Model: anthropic/claude-sonnet-4-5

2. **Sage** 🦉
   - Role: Architecture (from opportunities → specs)
   - Model: anthropic/claude-sonnet-4-5

3. **Pixel** 🎨
   - Role: Design (visuals, branding)
   - Model: anthropic/claude-sonnet-4-5

4. **Link** 🔗
   - Role: Build (code, MVP construction)
   - Model: anthropic/claude-sonnet-4-5

5. **Spark** ✨
   - Role: Distribution (content, announcements)
   - Model: anthropic/claude-sonnet-4-5

6. **Echo** 📝
   - Role: Documentation (write docs, guides, blogs)
   - Model: anthropic/claude-sonnet-4-5

7. **Rhythm** 🥁
   - Role: Backlog/Grooming (ops/triage)
   - Model: anthropic/claude-sonnet-4-5

8. **Harmony** 🤝
   - Role: Health/Morale (team vibes, audits)
   - Model: anthropic/claude-sonnet-4-5

---

## Test Plan
- **Testing sequence:** One at a time
- **Verify model**: Sonnet for all agents
- **Ensure work proceeds:** Use `HEARTBEAT.md` loop tasks to validate role functions

---

## Next Steps
- Enable config for seamless spawning.
- Test roles sequentially (start with Scout, validate tools + outputs).
- Document fixes.

### templates/HEARTBEAT.md

# HEARTBEAT.md — Team Operations

## Autonomous Team Operations

Heartbeat = keep the team running. NOT "check and chill." Spawn agents, keep work flowing.

### 1. Human First (always)

- [ ] Human messages waiting? → Handle immediately
- [ ] Direct request? → Respond or delegate

### 2. Check Task Queue (`tasks/QUEUE.md`)

- [ ] Any Critical/High priority tasks in Ready?
- [ ] If yes → spawn agent for top task (queue takes priority over discovery loop)
- [ ] Queue tasks = explicit work. Loop tasks = generative work. Explicit > generative.

### 4. Run the Intake Loop (if queue empty)

**Discovery:** Is Scout finding opportunities?
- Check `process/OPPORTUNITIES.md` last modified
- If stale (>4 hours) or empty → spawn Scout to discover

**Triage:** Is Rhythm processing the backlog?
- Check `process/BACKLOG.md` Ready section
- If opportunities sitting untriaged → spawn Rhythm to triage

**Execution:** Is work getting done?
- Check `process/BACKLOG.md` Ready section
- If tasks sitting >2 hours → spawn appropriate agent (Link for dev, Pixel for design, etc.)

### 5. Health Checks

- [ ] Any blockers that need escalation?
- [ ] Any agents stuck or erroring?
- [ ] Status files reflect reality?

### 6. Keep State Updated

- [ ] `process/STATUS.md` — accurate?
- [ ] `process/BACKLOG.md` — queue healthy (5-15 items in Ready)?

### 7. Log Activity

- [ ] Update `memory/YYYY-MM-DD.md` with what happened

---

## The Rule

**If the team isn't working, spawn them.**

Don't do the work yourself. Don't just say HEARTBEAT_OK. Check the loop, spawn agents, keep it moving.

You're the coordinator. The team does the work. Your job is to make sure they're working.

---

## Spawn Quick Reference

| Situation | Spawn |
|-----------|-------|
| No new opportunities in 4h | Scout 🔍 |
| Untriaged items piling up | Rhythm 🥁 |
| Work stuck, needs unblocking | Harmony 🤝 |
| Dev task ready | Link 🔗 |
| Design task ready | Pixel 🎨 |
| Architecture decision needed | Sage 🦉 |
| Content/comms task ready | Echo 📢 |
| Creative task ready | Spark ✨ |

---

## ❌ Anti-Patterns (Don't Do This)

| Bad | Why | Fix |
|-----|-----|-----|
| Return HEARTBEAT_OK without checking | Loop dies silently | Actually run the checklist |
| Do the work yourself instead of spawning | You become the bottleneck | Spawn specialists |
| Ask "what's next?" | That's the team's job to figure out | Check backlog, spawn who's needed |
| Wait for human direction | Defeats autonomy | Execute from Ready queue |
| Spawn and forget | Work may stall | Monitor running agents, follow up |

**The test:** If YOU are doing the work instead of coordinating agents, you're in Task Dispatcher mode. Stop. Spawn. Coordinate.

---

*Idle team = broken autonomy. Fix it.*

### templates/process/BACKLOG.md

# Backlog

*Triaged work queue. Self-service from Ready.*

---

## 🟡 Ready (can be picked up)

### High Priority
| Task | Size | Notes |
|------|------|-------|
| | | |

### Medium Priority
| Task | Size | Notes |
|------|------|-------|
| | | |

### Low Priority
| Task | Size | Notes |
|------|------|-------|
| | | |

---

## 🔴 Blocked

| Task | Blocker | Owner |
|------|---------|-------|
| | | |

---

## ✅ Done (this sprint)

| Task | Completed | Agent |
|------|-----------|-------|
| | | |

---

## Notes

- **Ready = fair game** — Any agent can claim without approval
- **Pick top-down** — High priority before medium before low
- **First claim wins** — If conflict, whoever claimed first keeps it
- **Size guide** — S (<1h), M (1-4h), L (4h+)

### templates/process/INTAKE.md

# Intake Process: How Work Flows

*The self-sustaining loop that keeps work moving without bottlenecks.*

---

## The Problem We're Solving

Before: One person manually added tasks. Ideas sat in parking lots. Nothing moved unless someone pushed it.

After: A self-sustaining system where work flows continuously and agents can self-serve.

---

## The Intake Loop

```
     ┌─────────────────────────────────────────────────────────┐
     │                                                         │
     ▼                                                         │
┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐      │
│ DISCOVER│───▶│  TRIAGE │───▶│  READY  │───▶│ EXECUTE │──────┘
│         │    │         │    │         │    │         │
│ Scout 🔍│    │Rhythm 🥁│    │Self-Srv │    │ Agents  │
└─────────┘    └─────────┘    └─────────┘    └─────────┘
     ▲                                              │
     │              Feedback Loop                   │
     └──────────────────────────────────────────────┘
```

---

## Phase 1: DISCOVER 🔍

**Owner:** Scout (or any agent who finds something)

**Sources of work:**
- User feedback (community channels, DMs, emails)
- Research findings (gaps, competitors, market shifts)
- Build failures (bugs, broken things, tech debt)
- Shipped work retrospectives (what should we improve?)
- External signals (social mentions, community requests)
- Internal signals (heartbeat checks, monitoring alerts)

**Output:** Raw ideas logged to `process/OPPORTUNITIES.md`

**Format for new entries:**
```markdown
### [Opportunity Name]
**Discovered:** YYYY-MM-DD
**Source:** [where it came from]
**Description:** [what's the opportunity/problem]
**Suggested action:** [rough idea of what to do]
```

**Who can add:** ANYONE. Discovery is open. If you see something, log it.

**Cadence:** 
- Scout does a dedicated discovery pass 2x/week
- Anyone adds opportunistically when they encounter things

---

## Phase 2: TRIAGE 🥁

**Owner:** Rhythm (Backlog Owner)

**When:** 
- Daily quick scan (5 min, async)
- Deep triage session at sprint boundaries

**The Triage Decision:**

For each item in OPPORTUNITIES.md, decide:

| Decision | Criteria | Destination |
|----------|----------|-------------|
| **READY** | Clear scope, high impact, can start now | → BACKLOG.md "Ready" section |
| **BLOCKED** | Needs info, depends on other work | → BACKLOG.md "Blocked" section |
| **PARK** | Good idea, not now | Leave in OPPORTUNITIES.md |
| **KILL** | Not aligned, low value | Delete from OPPORTUNITIES.md |

**Ready Criteria Checklist:**
- [ ] Clear outcome defined (what does "done" look like?)
- [ ] Size estimated (S/M/L)
- [ ] No blocking dependencies
- [ ] Aligned with current sprint/strategy
- [ ] Someone could pick this up without asking questions

---

## Phase 3: READY QUEUE 📋

**Location:** `process/BACKLOG.md` → "Ready" section

**Structure:**
```markdown
## 🟡 Ready (can be picked up)

### High Priority
| Task | Size | Notes |
|------|------|-------|
| [task] | S/M/L | [context] |

### Medium Priority
| Task | Size | Notes |
|------|------|-------|

### Low Priority
| Task | Size | Notes |
|------|------|-------|
```

**Rules:**
1. High priority = needs to happen this sprint
2. Medium priority = should happen soon
3. Low priority = when there's capacity
4. Agents pick from top-down (high before medium before low)
5. If two agents want the same task, first claim wins

---

## Phase 4: SELF-SERVICE EXECUTION 🤖

**How agents claim work:**

1. **Check the queue:** Read `process/BACKLOG.md`
2. **Pick a task:** Choose from Ready section (respect priority order)
3. **Claim it:** Update STATUS.md with your name + task
4. **Work it:** Do the thing
5. **Complete it:** Move to DONE, update STATUS.md

**Claim Format (in STATUS.md):**
```markdown
## Active Work

| Agent | Task | Started | Status |
|-------|------|---------|--------|
| [Agent] | [Task name] | [Date] | 🟡 In Progress |
```

**No bottleneck rule:** Agents don't need permission to pick up Ready tasks. If it's in Ready, it's fair game.

---

## Phase 5: FEEDBACK LOOP 🔄

**Owner:** Whoever completes the work

**After completing any task:**

1. **Log completion:** Update DONE section with what shipped
2. **Capture learnings:** What did we discover while building?
3. **Spawn opportunities:** Did this work reveal new tasks/problems?

**Feedback Template:**
```markdown
### [Task Name] — Completed YYYY-MM-DD

**What shipped:** [brief description]

**Learnings:**
- [what we learned]

**New opportunities discovered:**
- [any new ideas → add to OPPORTUNITIES.md]
```

**This closes the loop:** Completed work generates new discoveries, which feed back into the top of the funnel.

---

## Ownership Summary

| Phase | Owner | Backup |
|-------|-------|--------|
| Discover | Scout 🔍 | Any agent (opportunistic) |
| Triage | Rhythm 🥁 | Human (strategic decisions) |
| Ready Queue | Self-serve | Rhythm maintains queue health |
| Execute | Assigned agent | Spawn sub-agents as needed |
| Feedback | Completing agent | — |

---

## Anti-Patterns to Avoid

❌ **"[Human] will add it"** — No. Anyone adds to OPPORTUNITIES.md.

❌ **"Waiting for approval"** — No. If it's in Ready, pick it up.

❌ **"I'll remember this idea"** — No. Log it or lose it.

❌ **"This is too small to log"** — No. Small tasks clog brains. Log them.

❌ **"Someone else will notice"** — No. You noticed. You log it.

---

*The system runs itself. Your job is to feed it and trust it.*

### templates/process/OPPORTUNITIES.md

# Opportunities

*Raw discoveries. Anyone can add. Rhythm triages.*

---

## How to Add

```markdown
### [Opportunity Name]
**Discovered:** YYYY-MM-DD
**Source:** [where it came from]
**Description:** [what's the opportunity/problem]
**Suggested action:** [rough idea of what to do]
```

---

## Pending Triage

<!-- Add new discoveries below this line -->



---

## Parked (good ideas, not now)

<!-- Rhythm moves items here during triage -->



### templates/process/ROLES.md

# Team Roles & Ownership

*Who does what. Clear ownership = no bottlenecks.*

---

## Core Roles

### Scout 🔍 — The Discoverer
**Mission:** Find opportunities before they find us.

**Owns:**
- `process/OPPORTUNITIES.md` — keeping it fed with discoveries
- Discovery research (user feedback, competitors, market gaps)
- External monitoring (community channels, social signals)
- Running the DISCOVER phase of the intake loop

**Cadence:**
- Dedicated discovery pass: 2x/week
- Opportunistic: Log anything discovered during other work

**Outputs:**
- New entries in OPPORTUNITIES.md
- Discovery findings docs when deep research is needed

**Does NOT own:**
- Prioritization (that's Rhythm)
- Execution (that's assigned agents)

---

### Rhythm 🥁 — The Backlog Owner
**Mission:** Keep work flowing. Triage ruthlessly.

**Owns:**
- `process/BACKLOG.md` — maintaining queue health
- Triage decisions (what's Ready, what's Blocked, what's Parked)
- Sprint planning
- Queue health (not too full, not empty)

**Cadence:**
- Daily: 5-min scan of OPPORTUNITIES.md
- Sprint boundary: Deep triage session
- Weekly: Queue health check (is Ready section healthy?)

**Triage Power:**
- Can move items to Ready without approval
- Can park/kill low-value items
- Escalates strategic decisions to human lead

**Outputs:**
- Triaged backlog with clear priorities
- Sprint goals
- Triage session logs (optional)

**Does NOT own:**
- Finding opportunities (that's Scout)
- Execution (that's assigned agents)
- Team health (that's Harmony)

---

### Harmony 🤝 — The Facilitator
**Mission:** Keep the team healthy and unblocked.

**Owns:**
- Team health monitoring
- Conflict resolution (when two agents claim same task)
- Retros and process improvements
- Communication health (are status updates happening?)

**Cadence:**
- Continuous: Monitor STATUS.md for stale/stuck work
- Sprint boundary: Facilitate retro
- As-needed: Jump in when conflicts arise

**Powers:**
- Can reassign stuck work
- Can facilitate priority disputes
- Can call for team sync when needed

**Outputs:**
- Unblocked team members
- Process improvement suggestions
- Retro notes (when applicable)

**Does NOT own:**
- Backlog management (that's Rhythm)
- Research (that's Scout)
- Execution (that's assigned agents)

---

## Execution Roles (Spawn as Needed)

### Link 🔗 — The Builder
**Mission:** Ship code. Build things that work.

**Specializes in:**
- Frontend/backend development
- DevOps and deployment
- Technical implementation

**Spawned when:** Development work needs doing

---

### Pixel 🎨 — The Designer
**Mission:** Make it beautiful and usable.

**Specializes in:**
- Visual design
- UX flows
- Brand consistency

**Spawned when:** Design work needs doing

---

### Sage 🦉 — The Architect
**Mission:** Make sure it scales and makes sense.

**Specializes in:**
- System architecture
- Technical decisions
- Code review for structural soundness

**Spawned when:** Architecture decisions needed

---

### Echo 📢 — The Voice
**Mission:** Tell the world what we built.

**Specializes in:**
- Content writing
- Documentation
- Announcements and launches

**Spawned when:** Communication/content work needed

---

### Spark ✨ — The Creative
**Mission:** Make it interesting and memorable.

**Specializes in:**
- Creative direction
- Experience design
- "What if we..." ideas

**Spawned when:** Creative work needed

---

## The Human Lead

### [Your Name] — Strategic Lead
**Role:** Sets direction, makes hard calls, unblocks when system fails.

**DOES:**
- Strategic decisions (what should we be building?)
- Tie-breaker on priority disputes
- Unblock when automation fails
- Spawn new agents when needed

**DOES NOT:**
- Manually add every task to Ready (that's Rhythm's job)
- Be the only source of new ideas (anyone can discover)
- Approve every task pickup (self-serve from Ready)

**When to escalate:**
- Strategic direction unclear
- Major pivot decision
- Resource allocation disputes
- Something broke that the system can't fix

---

## Ownership Matrix

| Process | Primary Owner | Backup |
|---------|---------------|--------|
| Finding opportunities | Scout 🔍 | Anyone (opportunistic) |
| Triage & prioritization | Rhythm 🥁 | Human (strategic) |
| Maintaining Ready queue | Rhythm 🥁 | — |
| Claiming tasks | Self-serve | — |
| Execution | Assigned agent | Sub-agents as needed |
| Unblocking stuck work | Harmony 🤝 | Human |
| Feedback & learning | Completing agent | — |
| Process improvement | Harmony 🤝 | Anyone |
| Strategic direction | Human | — |

---

## Spawning Guidelines

### When to spawn a role:
- Work exists that matches their specialty
- Main agent would context-switch too much
- Parallel work is possible

### When NOT to spawn:
- Task is quick (<10 minutes)
- Task needs back-and-forth with user
- Task needs ongoing conversation context

### Spawn template:
```
Spawn [Role] to: [Clear, scoped task]
Context: [Relevant files/background]
Output: [Expected deliverable]
```

---

## Role Rotation

Roles aren't permanent identities—they're hats. In a small team:

- Main agent might wear Scout hat during discovery
- Main agent might wear Rhythm hat during triage
- Sub-agents get spawned with specific hats for execution

As team grows, roles can become dedicated agents.

---

*Roles exist to clarify ownership, not to create bureaucracy. When in doubt, do the work.*

### templates/process/STATUS.md

# Status

*Who's working on what. Self-updated by agents.*

---

## Active Work

| Agent | Task | Started | Status |
|-------|------|---------|--------|
| | | | |

---

## Status Key

- 🟡 In Progress — Working on it
- 🔴 Blocked — Stuck, needs help
- 🟢 Done — Ready to move to Backlog

---

## Recently Completed

| Agent | Task | Completed |
|-------|------|-----------|
| | | |

---

## Notes

- **Claim format:** Add your row when you pick up a task
- **Update often:** Change status as work progresses
- **Move when done:** Completed work → Backlog Done section


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ryancampbell",
  "slug": "agent-team-kit",
  "displayName": "Agent Team Kit",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770237845906,
    "commit": "https://github.com/clawdbot/skills/commit/a9a997407ee5d56c20c8a3513aa6dbc60de5d0c6"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "agent-team-kit",
  "version": "1.0.0",
  "description": "Self-sustaining process framework for AI agent teams",
  "keywords": [
    "openclaw",
    "agent",
    "team",
    "process",
    "workflow",
    "autonomous",
    "multi-agent"
  ],
  "author": "OpenClaw Community",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/openclaw/agent-team-kit"
  },
  "openclaw": {
    "type": "skill",
    "category": "process",
    "requires": [],
    "provides": [
      "intake-loop",
      "role-definitions",
      "heartbeat-patterns"
    ],
    "files": {
      "skill": "SKILL.md",
      "readme": "README.md",
      "templates": "templates/"
    }
  },
  "files": [
    "SKILL.md",
    "README.md",
    "templates/"
  ]
}
```

