---
name: claude-code-teams
description: Production skill for orchestrating Claude Code's native agent teams feature. Use when: (1) Multi-lens reviews, (2) Competing hypotheses debugging, (3) Full-stack features, (4) Architecture debates, (5) Cross-domain investigations.
metadata:
  openclaw:
    emoji: "🎭"
    requires:
      bins: ["claude"]
      env: ["CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS"]
    version: "1.0.0"
    author: "Matthew Gordon"
    tags: ["agents", "teams", "claude-code", "orchestration", "coordination"]
---

# Claude Code Agent Teams

Orchestrate multiple Claude Code agents working together on complex tasks. Agents coordinate through a shared task list, message each other directly, and work in parallel on independent scopes.

## When to Use

✅ **Use for parallel independent work:**
- Multi-lens code reviews (security, performance, tests in parallel)
- Debugging with competing hypotheses (test theories simultaneously)
- Full-stack features (frontend/backend/tests by separate specialists)
- Architecture decisions (adversarial debate produces stronger ADRs)
- Cross-domain investigations (bottleneck analysis across systems)
- Data-parallel work (inventory classification, bulk refactoring)

❌ **Don't use for:**
- Sequential work with tight dependencies
- Same-file edits (conflict risk)
- Simple tasks (coordination overhead > benefit)
- Learning/exploration (single agent with full context is better)

**Rule of thumb:** Teams multiply token cost 3-4x. Use only when parallelization benefit exceeds coordination overhead.

## Quick Start

### 1. Enable Feature

**Environment variable:**
```bash
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
```

**Or settings file** (`~/.claude/settings.json`):
```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  }
}
```

### 2. Validate Setup

```bash
./scripts/validate-setup.sh
```

Checks for: env var set, `claude` CLI available, `tmux` installed (optional).

### 3. Pick Template

| Template | Use Case |
|----------|----------|
| `parallel-review.md` | Multi-lens code review (security + performance + tests) |
| `competing-hypotheses.md` | Debug by testing competing theories |
| `fullstack-feature.md` | Frontend/backend/tests coordination |
| `architecture-decision.md` | ADR with adversarial debate |
| `bottleneck-analysis.md` | Cross-domain performance investigation |
| `inventory-classification.md` | Data-parallel classification/refactoring |

Each template includes: when to use, team structure, copy-paste spawn prompt, expected outcomes.

### 4. Spawn Team

```bash
claude --pty
# Paste spawn prompt from template
```

Monitor with `./scripts/team-monitor.sh` (separate terminal) or `Ctrl+T` (in Claude Code).

## Core Principles

1. **Clear file boundaries** - Each teammate owns different files/directories (prevents conflicts)
2. **Use delegate mode** - Lead coordinates, teammates implement (include in spawn prompt)
3. **Size tasks appropriately** - 5-6 self-contained tasks per teammate
4. **Wait for completion** - Don't let lead merge results while teammates are mid-task
5. **Start with research** - Spawn researchers before builders to establish shared understanding

## Cost Management

Agent teams multiply token usage **3-4x** vs single session. Each teammate has its own context window.

**Optimize with:**
- **Model mixing** - Opus for lead (strategic), Sonnet for teammates (tactical) = ~40% savings
- **Minimize broadcasts** - Direct messages only (broadcasts copy to all teammates)
- **Right-size teams** - 3 teammates usually optimal; 6+ only for highly parallel work

See `references/cost-management.md` for detailed strategies.

## Troubleshooting

**Teammates not spawning?**
- Verify `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` is set
- Restart Claude Code after setting env var

**File conflicts?**
- Define explicit file boundaries in spawn prompt (directory-level ownership)

**Lead implementing instead of coordinating?**
- Add "Use delegate mode: coordinate but don't implement" to spawn prompt
- Or press Shift+Tab to cycle into delegate mode

See `references/troubleshooting.md` for full list.

## Automation

**Monitor progress:**
```bash
./scripts/team-monitor.sh
```

**Cleanup (graceful shutdown):**
```bash
./scripts/team-cleanup.sh
```

## Display Modes

**In-process** (default) - All teammates in main terminal
- `Shift+Up/Down` - Select teammate
- `Ctrl+T` - Toggle task list
- `Escape` - Interrupt teammate

**Split-pane** (requires tmux or iTerm2) - Each teammate gets own pane
- Set `teammateMode: "tmux"` in `~/.claude/settings.json`

## References

- **`templates/`** - 6 copy-paste ready spawn prompts with usage guidance
- **`scripts/`** - Automation helpers (validate, monitor, cleanup)
- **`references/best-practices.md`** - When to use teams, task sizing, file boundaries
- **`references/cost-management.md`** - Token optimization strategies
- **`references/troubleshooting.md`** - Common issues and solutions
- **`examples/`** - Real-world walkthroughs (PR review, bug hunt, feature build)

## Comparison

| Approach | Best For |
|----------|----------|
| Single session | Sequential work, exploration |
| Agent teams (this skill) | Parallel independent tasks with coordination |
| OpenClaw subagents | Background work, long-running tasks |

## Contributing

Found a useful pattern? Submit PR with:
1. Template or example
2. When to use + team structure
3. Spawn prompt + expected outcomes

## Credits

Built with insights from Claude Code documentation, ClaudeFast patterns, and OpenClaw community.

---

**Repository:** https://github.com/matthew-a-gordon/claude-code-teams  
**License:** MIT

## [Additional Markdown]

### README.md

# 🎭 Claude Code Agent Teams

**Production-ready orchestration for Claude Code's native agent teams feature.**

> Coordinate multiple Claude Code agents working together on complex tasks. Multi-lens code reviews, parallel debugging, and full-stack coordination with templates for common patterns.

[![OpenClaw Skill](https://img.shields.io/badge/OpenClaw-Skill-blue)](https://openclaw.ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## Why This Skill?

Claude Code's agent teams feature lets you spawn multiple AI agents that coordinate through a shared task list and mailbox. But knowing *when* and *how* to use teams effectively is non-trivial.

This skill provides:
- ✅ **6 templates** for common patterns (code review, debugging, full-stack builds)
- ✅ **Automation scripts** for validation, monitoring, and cleanup
- ✅ **Cost optimization** guidance (model mixing, team sizing)
- ✅ **Real-world examples** with step-by-step walkthroughs
- ✅ **Best practices** from Claude Code docs + ClaudeFast patterns

---

## Quick Start

### 1. Install

```bash
# Install via ClawHub
clawhub install claude-code-teams
```

### 2. Enable Agent Teams

**Option A: Environment Variable**

```bash
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
```

Add to your shell profile (`~/.zshrc`, `~/.bashrc`) to persist.

**Option B: Claude Settings File**

Add to `~/.claude/settings.json`:

```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  }
}
```

### 3. Validate Setup

```bash
cd ~/.openclaw/workspace/skills/claude-code-teams
./scripts/validate-setup.sh
```

### 4. Pick a Template

Choose from 6 templates:

| Template | Use When |
|----------|----------|
| **parallel-review** | Need multi-lens code review (security + performance + tests) |
| **competing-hypotheses** | Debugging with multiple plausible theories |
| **fullstack-feature** | Building frontend + backend + tests in parallel |
| **architecture-decision** | Making ADR with adversarial debate |
| **bottleneck-analysis** | Investigating performance across systems |
| **inventory-classification** | Bulk refactoring/classification (data-parallel) |

### 5. Spawn Team

```bash
# Start Claude Code in PTY mode
claude --pty

# Paste spawn prompt from template
# Example from templates/parallel-review.md:
"I need a code review with 3 perspectives: security, performance, and test coverage.

Spawn 3 teammates:
- Security Reviewer: Check for vulnerabilities, auth issues, input validation
- Performance Reviewer: Identify bottlenecks, inefficient queries, scaling issues
- Test Coverage Reviewer: Assess test quality, missing edge cases, flaky tests

Target: ./src directory

Each reviewer should:
1. Analyze assigned domain independently
2. Document findings in findings-{domain}.md
3. Report critical issues immediately

Use delegate mode: I coordinate, teammates review."
```

---

## When to Use Agent Teams

### ✅ Strong Use Cases

**Multi-lens code reviews** → Parallel reviews from security, performance, test coverage perspectives

**Debugging with competing hypotheses** → Multiple agents test different theories simultaneously

**Full-stack features** → Frontend, backend, and test specialists work in parallel

**Architecture decisions** → Adversarial debate produces stronger ADRs

**Cross-domain investigations** → Bottleneck analysis across database, network, application layers

**Data-parallel work** → Inventory classification, bulk refactoring across independent files

### ❌ Poor Fit

**Simple tasks** → Single agent is faster

**Sequential dependencies** → Task B can't start until A completes

**Same-file edits** → Conflict risk when multiple agents edit same file

**Tight loops** → Frequent back-and-forth better in single session

**Learning/exploration** → Single agent with full context learns faster

**Budget constraints** → Teams multiply token costs

---

## Templates

### 1. Parallel Review

**Pattern:** Spawn 3 reviewers (security, performance, tests) who work independently, then synthesize findings.

**Speedup:** ~3x faster than sequential review

**Example output:**
```
findings-security.md    → SQL injection risk in user-input.ts
findings-performance.md → N+1 query in posts endpoint
findings-tests.md       → Missing edge case tests for pagination
```

[View template →](templates/parallel-review.md)

---

### 2. Competing Hypotheses

**Pattern:** Spawn 2-3 agents, each investigating a different hypothesis. They report findings, then debate.

**Speedup:** Identifies root cause faster than sequential investigation

**Example:**
```
Hypothesis A: Database connection pool exhausted
Hypothesis B: Memory leak in worker process
Hypothesis C: Network latency to external API
```

[View template →](templates/competing-hypotheses.md)

---

### 3. Full-Stack Feature

**Pattern:** Spawn frontend, backend, and test specialists with clear interface contracts.

**Speedup:** ~2-3x faster than sequential implementation

**Example:**
```
Frontend: React component + API integration
Backend: FastAPI endpoint + business logic
Tests: Integration + unit tests for both layers
```

[View template →](templates/fullstack-feature.md)

---

### 4. Architecture Decision

**Pattern:** Spawn 2 agents with opposing positions. They debate, then synthesize into ADR.

**Outcome:** Stronger decisions with explored alternatives

**Example:**
```
Agent A: Advocate for PostgreSQL (relational benefits)
Agent B: Advocate for MongoDB (flexibility benefits)
Output: ADR with trade-offs and recommendation
```

[View template →](templates/architecture-decision.md)

---

### 5. Bottleneck Analysis

**Pattern:** Spawn domain experts (DB, network, app, frontend) to investigate in parallel.

**Speedup:** Faster identification across full stack

**Example:**
```
DB Analyst: Check slow queries, connection pool
Network Analyst: Check latency, packet loss
App Analyst: Check CPU/memory usage
Frontend Analyst: Check render performance, bundle size
```

[View template →](templates/bottleneck-analysis.md)

---

### 6. Inventory Classification

**Pattern:** Divide items across N agents, each processes their subset independently.

**Speedup:** Linear (3 agents = ~3x faster)

**Example:**
```
Agent 1: Process files 1-100
Agent 2: Process files 101-200
Agent 3: Process files 201-300
```

[View template →](templates/inventory-classification.md)

---

## Scripts

### validate-setup.sh

Check prerequisites before spawning teams.

```bash
./scripts/validate-setup.sh
```

Checks:
- `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=true` is set
- `claude` CLI is available
- `tmux` is installed (for split-pane display)

---

### team-monitor.sh

Monitor task list and teammate status in real-time.

```bash
./scripts/team-monitor.sh
```

Shows:
- Task list (pending → in progress → complete)
- Active teammates and current work
- Recent inter-agent messages

---

### team-cleanup.sh

Gracefully shut down teammates before exiting.

```bash
./scripts/team-cleanup.sh
```

Ensures teammates complete current tasks, then shuts down in order.

---

## Cost Management

Agent teams multiply token usage. Optimize with:

### Model Mixing

Use Opus for lead (strategic decisions), Sonnet for teammates (tactical work).

```bash
claude --model opus

# Then in spawn prompt:
"Spawn 3 teammates using Sonnet"
```

**Impact:** ~40% cost reduction vs all-Opus team

### Right-Size Teams

- **3 teammates:** Usually optimal (parallelism without excessive coordination)
- **6 teammates:** Only for highly parallelizable work
- **1 teammate:** Just use single session instead

### Estimated Costs

| Team Size | Duration | Model Mix | Cost |
|-----------|----------|-----------|------|
| 1 lead + 3 teammates | 30 min | Opus lead, Sonnet team | $15-25 |
| 1 lead + 3 teammates | 30 min | All Opus | $25-40 |
| 1 lead + 6 teammates | 30 min | Opus lead, Sonnet team | $25-40 |

See [references/cost-management.md](references/cost-management.md) for detailed strategies.

---

## Examples

### PR Review ([examples/pr-review-example.md](examples/pr-review-example.md))

Step-by-step walkthrough of parallel PR review:
1. Security reviewer checks auth + input validation
2. Performance reviewer profiles queries + rendering
3. Test reviewer assesses coverage + edge cases
4. Lead synthesizes findings into review comment

**Speedup:** 3x faster than sequential review

---

### Bug Hunt ([examples/bug-hunt-example.md](examples/bug-hunt-example.md))

Competing hypotheses pattern for root cause analysis:
1. Spawn 3 agents with different theories
2. Each investigates independently (logs, metrics, traces)
3. Report findings + confidence level
4. Debate and converge on root cause

**Outcome:** Faster diagnosis through parallel investigation

---

### Feature Build ([examples/feature-build-example.md](examples/feature-build-example.md))

Full-stack coordination for user authentication:
1. Backend agent builds FastAPI endpoint + JWT logic
2. Frontend agent builds React login form + API integration
3. Test agent writes integration + unit tests
4. Lead reviews integration points, merges code

**Speedup:** 2-3x faster than sequential implementation

---

## Best Practices

### Clear File Boundaries

```markdown
❌ Bad: "Alice and Bob both work on user-service.ts"
✅ Good: "Alice owns user-service.ts, Bob owns user-repository.ts"
```

### Use Delegate Mode

```markdown
"You are the lead coordinator. Use delegate mode: assign tasks but don't implement yourself."
```

### Size Tasks Appropriately

- **Too small:** High coordination overhead
- **Just right:** 5-6 self-contained tasks per teammate
- **Too large:** Risk of context loss

### Wait for Completion

```markdown
"Wait for all teammates to finish before synthesizing results."
```

See [references/best-practices.md](references/best-practices.md) for detailed guidance.

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Teammates not spawning | Check `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=true`, restart Claude Code |
| Same-file conflicts | Fix file boundaries in spawn prompt |
| Lead implementing instead of coordinating | Add "Use delegate mode" to spawn prompt |
| High costs | Use model mixing, reduce team size, minimize broadcasts |

See [references/troubleshooting.md](references/troubleshooting.md) for full list.

---

## Comparison with Alternatives

| Approach | Best For | Limitations |
|----------|----------|-------------|
| **Single Claude Code session** | Sequential work, learning | Can't parallelize |
| **Claude Code teams** (this skill) | Parallel independent tasks | Coordination overhead |
| **OpenClaw subagents** | Background work | No shared state |
| **Multiple terminals** | Isolated tasks | No coordination |

---

## Contributing

Found a useful pattern? Contributions welcome!

1. Fork this repo
2. Add template to `templates/` or example to `examples/`
3. Include: when to use, team structure, spawn prompt, expected outcomes
4. Submit PR with example output

---

## License

MIT License - see [LICENSE](LICENSE) for details.

---

## Credits

Built with insights from:
- [Claude Code official documentation](https://github.com/anthropics/claude-code)
- ClaudeFast best practices
- OpenClaw community patterns

---

**Questions?** Open an issue or see [references/troubleshooting.md](references/troubleshooting.md)

**Want to contribute?** See [examples/](examples/) for template format

### RESEARCH-SYNTHESIS.md

# Claude Code Agent Teams Skill - Research Synthesis

**Date:** 2026-02-16  
**Purpose:** Design an OpenClaw skill for managing Claude Code agent teams

---

## Gap Analysis

### What Exists
1. **`coding-agent` skill (installed)** - Runs Claude Code/Codex via PTY, background mode, process control
2. **`agent-team-orchestration`** (ClawHub) - General multi-agent coordination patterns (not Claude Code specific)
3. **`agent-team-kit`** (ClawHub) - Heartbeat-driven self-managing teams (not Claude Code specific)
4. **`claude-code-supervisor`** (ClawHub) - Monitors Claude Code sessions in tmux, detects errors

### What's Missing
**No skill that leverages Claude Code's native agent teams feature.**

Current skills either:
- Run Claude Code as single sessions (coding-agent)
- Provide generic agent orchestration (not Claude Code specific)
- Monitor sessions (supervisor) but don't create/manage teams

### The Opportunity
Claude Code's native agent teams feature provides:
- Built-in team coordination (shared task list, mailbox)
- Inter-agent messaging (teammates communicate directly)
- Split-pane or in-process display modes
- Delegate mode (lead coordinates, doesn't implement)
- Plan approval gates (teammates plan before implementing)

**None of the existing skills integrate with these features.**

---

## Core Capabilities Needed

### 1. Team Lifecycle Management
- **Create teams** with proper config (display mode, permissions, model selection)
- **Spawn teammates** with well-crafted prompts
- **Monitor progress** via task list and teammate status
- **Shut down gracefully** (teammates first, then cleanup)

### 2. Prompt Engineering
- **Battle-tested templates** for common scenarios:
  - Parallel code review (multi-lens)
  - Debugging with competing hypotheses
  - Full-stack feature (frontend/backend/tests)
  - Architecture decision records (debate pattern)
  - Bottleneck analysis (cross-domain)
  - Inventory classification (data-parallel)

### 3. Task Coordination
- **Define clear boundaries** (file ownership, directory scope)
- **Size tasks appropriately** (5-6 per teammate)
- **Manage dependencies** (task A blocks task B until complete)
- **Track status** (pending → in progress → complete)

### 4. Quality Gates
- **Require plan approval** for risky changes
- **Hook integration** (TeammateIdle, TaskCompleted)
- **Review protocols** (builders review specs, reviewers check builds)

### 5. Cost Management
- **Model mixing** (Opus for lead, Sonnet for teammates)
- **Minimize broadcasts** (prefer direct messages)
- **Right-size teams** (3 teammates often better than 6)

---

## Design Principles (from Research)

### From Claude Code Official Docs
1. **Give teammates enough context** - Include task details in spawn prompt
2. **Avoid file conflicts** - Each teammate owns different files
3. **Use delegate mode by default** - Lead coordinates, teammates implement
4. **Wait for teammates to finish** - Don't let lead race ahead
5. **Start with research/review** - Build intuition before implementation

### From ClaudeFast Best Practices
1. **Size tasks appropriately** - Self-contained units with clear deliverables
2. **Monitor and steer** - Check progress, redirect off-track work
3. **Battle-test prompts** - Use proven patterns, not ad-hoc prompts
4. **Enforce quality gates** - Reviews prevent quality drift

### From agent-team-orchestration Skill
1. **Clear roles** - Every agent has one primary role (overlap causes confusion)
2. **Defined state transitions** - Orchestrator owns state changes
3. **Handoff protocols** - What was done, where artifacts are, how to verify
4. **Cross-role reviews** - Builders review specs, reviewers check builds

---

## Skill Architecture

### File Structure
```
claude-code-teams/
├── SKILL.md                          # Main skill documentation
├── README.md                         # GitHub readme (usage guide)
├── package.json                      # Metadata, dependencies
├── scripts/
│   ├── team-create.sh                # Create team with config
│   ├── team-monitor.sh               # Monitor task list + teammates
│   ├── team-cleanup.sh               # Graceful shutdown
│   └── validate-setup.sh             # Check env var, tmux, etc.
├── templates/
│   ├── parallel-review.md            # Code review template
│   ├── competing-hypotheses.md       # Debug with debate
│   ├── fullstack-feature.md          # Frontend/backend/tests
│   ├── architecture-decision.md      # ADR with debate
│   ├── bottleneck-analysis.md        # Cross-domain investigation
│   └── inventory-classification.md   # Data-parallel work
├── hooks/
│   ├── TeammateIdle.sh               # Auto-assign follow-up tasks
│   └── TaskCompleted.sh              # Enforce quality gates
├── references/
│   ├── best-practices.md             # When to use teams, pitfalls
│   ├── cost-management.md            # Token optimization strategies
│   ├── troubleshooting.md            # Common issues + solutions
│   └── prompting-guide.md            # How to craft effective prompts
└── examples/
    ├── pr-review-example.md          # Real-world PR review
    ├── bug-hunt-example.md           # Competing hypotheses in action
    └── feature-build-example.md      # Full-stack coordination
```

### SKILL.md Structure
```markdown
# Claude Code Agent Teams

Production skill for orchestrating Claude Code's native agent teams feature.

## When to Use This Skill
- Multi-lens code reviews (security, performance, test coverage)
- Debugging with competing hypotheses
- Full-stack features (frontend/backend/tests)
- Architecture decisions requiring debate
- Cross-domain investigations (bottleneck analysis)

## When NOT to Use This Skill
- Single session is sufficient
- Sequential work with tight dependencies
- Same-file edits (conflict risk)
- Simple tasks where coordination overhead > benefit

## Quick Start
[Step-by-step: enable feature → spawn team → monitor → cleanup]

## Templates
[Link to 6 battle-tested templates with usage guidance]

## Best Practices
[Core principles with examples]

## Troubleshooting
[Common issues from docs + ClaudeFast guide]

## Cost Management
[Model mixing, broadcast minimization, team sizing]

## References
[Links to reference docs]
```

---

## Key Decisions

### 1. PTY-First Approach
Agent teams are interactive CLIs → always use `pty:true` (lesson from coding-agent skill)

### 2. Template-Driven
Provide 6 proven templates, not generic "figure it out" guidance:
- Parallel review
- Competing hypotheses
- Fullstack feature
- Architecture decision
- Bottleneck analysis
- Inventory classification

### 3. Hooks for Automation
Include example hooks for:
- TeammateIdle → auto-assign follow-up
- TaskCompleted → enforce quality gates (tests pass, review done)

### 4. Delegate Mode Default
Recommend starting with delegate mode to prevent lead from doing implementation work

### 5. Cost-Conscious
Provide concrete guidance on:
- Model mixing (when to use Opus vs Sonnet)
- Broadcast vs direct message
- Team sizing (3 vs 6 teammates)

---

## Differentiation from Existing Skills

| Skill | Focus | Gap This Fills |
|-------|-------|----------------|
| coding-agent | Run Claude Code as single session | No team coordination |
| agent-team-orchestration | Generic multi-agent patterns | Not Claude Code specific |
| agent-team-kit | Heartbeat-driven self-management | Not Claude Code specific |
| claude-code-supervisor | Monitor sessions for errors | Doesn't create/manage teams |
| **claude-code-teams** (ours) | **Claude Code native teams** | **Leverage built-in features** |

---

## Success Criteria

### For Developers
1. Can spawn a team in <5 minutes using templates
2. Understands when teams add value vs overhead
3. Can troubleshoot common issues without docs
4. Knows how to optimize costs (model mixing, sizing)

### For ClawHub
1. High-quality skill (documentation, examples, best practices)
2. Solves real problem (gap in ecosystem)
3. Battle-tested patterns (not theoretical)
4. Clear when to use / when not to use

### For Matt's LinkedIn Campaign
1. Concrete example of building with OpenClaw
2. Shows deep understanding of agent orchestration
3. Contributes back to community (like office365-connector multi-account)
4. Positions Matt as AI architecture expert

---

## Next Steps

### Phase 1: Core Skill (MVP)
1. Create skill structure (SKILL.md, templates, scripts)
2. Write 6 battle-tested prompt templates
3. Add validation script (check env var, tmux)
4. Write best practices + troubleshooting docs

### Phase 2: Automation
1. Create example hooks (TeammateIdle, TaskCompleted)
2. Add team-monitor.sh script (task list + teammate status)
3. Add team-cleanup.sh (graceful shutdown automation)

### Phase 3: Polish
1. Real-world examples (PR review, bug hunt, feature build)
2. Cost optimization calculator (estimate tokens for team size/duration)
3. Video walkthrough (if desired)

### Phase 4: Publication
1. GitHub repo (openclaw/claude-code-teams or matt's personal)
2. ClawHub publication
3. LinkedIn post (if part of campaign)

---

## Questions for Matt

1. **Scope:** Start with MVP (Phase 1) or go straight to Phase 2 with automation?
2. **GitHub repo:** Your personal GitHub or openclaw org? (need write access if openclaw)
3. **LinkedIn tie-in:** Use this as content for the campaign? (Could be Post 2 or 3)
4. **Name:** `claude-code-teams` or something catchier? (`team-conductor`, `agent-orchestra`, `code-swarm`)
5. **Spawn approach:** Build it together now, or spawn a sub-agent to draft it?

---

## Estimated Effort

### If Building Together (Scout + Matt)
- **Phase 1 (MVP):** 2-3 hours (SKILL.md + 6 templates + validation)
- **Phase 2 (Automation):** 1-2 hours (hooks + monitoring scripts)
- **Phase 3 (Polish):** 1-2 hours (examples + cost calc)
- **Phase 4 (Publication):** 30 min (ClawHub publish)

**Total:** 4-7 hours

### If Spawning Sub-Agent
- **Research synthesis:** Done ✅
- **Sub-agent drafts:** 1-2 hours (creates skeleton)
- **Matt + Scout review/refine:** 1-2 hours
- **Publication:** 30 min

**Total:** 2-4 hours

---

## Recommendation

**Spawn a sub-agent** to create the initial structure + templates + docs, then we review/refine together.

**Why:**
1. Research is done (this synthesis doc)
2. Sub-agent can draft in parallel while you work on other things
3. We review together, catch any gaps
4. Faster to MVP (can publish today/tomorrow)

**Sub-agent task:**
```
Create a production-ready OpenClaw skill for Claude Code agent teams.

Context: Research synthesis at /projects/claude-code-teams-skill/RESEARCH-SYNTHESIS.md

Deliverables:
1. Complete skill structure (SKILL.md + templates + scripts + references)
2. 6 battle-tested prompt templates (from ClaudeFast patterns)
3. Best practices + troubleshooting docs
4. README.md for GitHub
5. package.json with metadata

Requirements:
- Follow OpenClaw skill conventions (see installed skills for examples)
- Make it production-ready (not a prototype)
- Include real-world examples
- Clear when to use / when not to use
- Cost-conscious (model mixing, team sizing)

Output location: /projects/claude-code-teams-skill/
```

Shall I spawn the sub-agent, or do you want to build it together in this session?

### templates/architecture-decision.md

# Architecture Decision Template

## When to Use This Pattern

✅ **Use when:**
- Making a significant architectural choice with multiple viable options
- Decision has long-term implications (hard to reverse)
- Trade-offs are complex (no obvious "right" answer)
- Want to avoid groupthink or confirmation bias
- Creating Architecture Decision Record (ADR)

❌ **Don't use when:**
- Decision is trivial or easily reversible
- Only one option is viable
- Time-sensitive decision (need answer in <1 hour)
- Team has already reached consensus

## Team Structure

**Lead:** Facilitator who manages debate and synthesizes final ADR
**Teammates:** 2 advocates with opposing positions
- **Advocate A:** Argues for Option A (e.g., PostgreSQL, monolith, REST)
- **Advocate B:** Argues for Option B (e.g., MongoDB, microservices, GraphQL)

Optional: Add a third advocate for a third option if applicable.

## File/Directory Boundaries

```
architecture-decisions/
  adr-NNN-[decision-name]/
    proposal-option-A.md        # Advocate A's position
    proposal-option-B.md        # Advocate B's position
    debate-transcript.md        # Lead's synthesis of debate
    adr-NNN-[decision-name].md  # Final ADR
```

## Spawn Prompt (Copy-Paste Ready)

```markdown
I need to make an architectural decision: [DECISION - e.g., "Choose primary database for new microservice"]

**Context:**
- [BACKGROUND - e.g., "Building user profile service with 100K users, read-heavy workload"]
- [CONSTRAINTS - e.g., "Must support ACID transactions, team familiar with SQL"]
- [TIMELINE - e.g., "Decision needed by end of week, implementation starts next sprint"]

**Options:**
- Option A: [e.g., "PostgreSQL (relational)"]
- Option B: [e.g., "MongoDB (document)"]

**Decision criteria:**
- [CRITERION 1 - e.g., "Performance (read latency <10ms p99)"]
- [CRITERION 2 - e.g., "Team familiarity (reduce learning curve)"]
- [CRITERION 3 - e.g., "Scalability (support 10x growth)"]
- [CRITERION 4 - e.g., "Operational complexity (monitoring, backups)"]

Spawn 2 advocates using Sonnet (they will debate):

1. **Advocate for Option A: PostgreSQL**
   - Name: postgres-advocate
   - Position: Argue that PostgreSQL is the better choice
   - Output: proposal-option-A.md
   - Tasks:
     * Research strengths of PostgreSQL for this use case
     * Address each decision criterion from PostgreSQL perspective
     * Identify weaknesses of MongoDB
     * Provide concrete examples or case studies
     * Recommend PostgreSQL with evidence

2. **Advocate for Option B: MongoDB**
   - Name: mongo-advocate
   - Position: Argue that MongoDB is the better choice
   - Output: proposal-option-B.md
   - Tasks:
     * Research strengths of MongoDB for this use case
     * Address each decision criterion from MongoDB perspective
     * Identify weaknesses of PostgreSQL
     * Provide concrete examples or case studies
     * Recommend MongoDB with evidence

**Coordination rules:**
- Use delegate mode: I facilitate, advocates debate (I don't implement)
- Advocates work independently (no collaboration - they're adversaries)
- Advocates must argue their position honestly (no straw man arguments)
- Advocates should acknowledge trade-offs (not just list benefits)
- After both complete, I facilitate debate via messages
- Final ADR synthesizes both perspectives

**Debate structure:**
1. Advocates present their positions (5 min each)
2. Rebuttals (each advocate responds to the other's weaknesses)
3. Q&A (I ask clarifying questions)
4. Final statements (2 min each)

**After debate:**
I synthesize into ADR following standard format:
- Title
- Status (proposed)
- Context
- Decision
- Consequences (positive and negative)
- Alternatives considered
```

## Expected Outcomes

### Advocate Proposals

**proposal-option-A.md (PostgreSQL):**
```markdown
# Proposal: Use PostgreSQL for User Profile Service

## Executive Summary
PostgreSQL is the recommended choice due to:
1. ACID compliance for profile data integrity
2. Team familiarity reduces implementation risk
3. Mature ecosystem and operational tooling
4. Performance meets requirements (<10ms p99 for reads)

## Decision Criteria Analysis

### 1. Performance (Read latency <10ms p99)
**PostgreSQL:** ✅ **Meets requirement**
- Indexed reads: 1-3ms typical
- With proper indexing (email, user_id), easily achieves <10ms p99
- Read replicas for read-heavy workload
- Connection pooling (pgbouncer) for high concurrency

**Evidence:** Benchmarks show PostgreSQL with proper indexes handles 10K reads/s with p99 <5ms

### 2. Team Familiarity
**PostgreSQL:** ✅ **Strong advantage**
- Team has 5 years SQL experience
- Existing PostgreSQL infrastructure (monitoring, backups, DR)
- No learning curve for queries or schema design
- Faster implementation (no ramp-up time)

**MongoDB:** ❌ **Significant learning curve**
- Team has zero MongoDB experience
- Would need to learn aggregation pipeline, indexing strategies
- Est. 2-4 weeks ramp-up time

### 3. Scalability (Support 10x growth)
**PostgreSQL:** ✅ **Proven at scale**
- Supports 1M+ users with read replicas
- Vertical scaling (larger instances) + horizontal (read replicas)
- Partitioning available for >10M users
- Many examples of PostgreSQL at 100M+ user scale

**Evidence:** Instagram scaled to 1B users on PostgreSQL

### 4. Operational Complexity
**PostgreSQL:** ✅ **Lower complexity**
- Existing monitoring (Datadog integration)
- Existing backup/restore procedures
- Battle-tested DR playbooks
- Team knows how to troubleshoot

**MongoDB:** ❌ **Higher complexity**
- Need new monitoring setup
- New backup/restore procedures
- Team unfamiliar with troubleshooting

## Addressing MongoDB's Strengths

**Flexibility (schema changes):**
- User profiles are stable (name, email, bio, photo)
- Schema changes rare (maybe 1-2/year)
- PostgreSQL supports JSON columns for flexible fields
- Migrations are manageable with Alembic/Flyway

**Horizontal scaling:**
- Not needed for 100K-1M users (read replicas sufficient)
- If needed at 10M+ users, PostgreSQL partitioning available
- MongoDB's sharding advantage only relevant at extreme scale

## Recommendation

**Choose PostgreSQL** for the following reasons:
1. Meets all technical requirements
2. Zero learning curve for team
3. Leverages existing infrastructure
4. Lower operational risk
5. Faster implementation

**Risk mitigation:**
- Use JSON columns for any flexible/optional profile fields
- Plan for read replicas when traffic grows 3x
- Monitor query performance, add indexes proactively

## Estimated Timeline
- With PostgreSQL: 2 weeks to production
- With MongoDB: 4-6 weeks (includes 2 weeks learning curve)
```

**proposal-option-B.md (MongoDB):**
```markdown
# Proposal: Use MongoDB for User Profile Service

## Executive Summary
MongoDB is the recommended choice due to:
1. Schema flexibility for evolving profile requirements
2. Simpler scaling path (horizontal sharding)
3. Better performance for document-centric queries
4. Modern tooling and developer experience

## Decision Criteria Analysis

### 1. Performance (Read latency <10ms p99)
**MongoDB:** ✅ **Exceeds requirement**
- Indexed reads: 1-2ms typical (faster than PostgreSQL)
- Document model eliminates JOINs (profile = single document)
- Built-in caching (WiredTiger)
- Horizontally scalable from day one

**PostgreSQL:** ⚠️ **Meets requirement, but**
- Requires JOINs if profile data is normalized
- Read replicas add operational complexity

### 2. Team Familiarity
**MongoDB:** ❌ **Learning curve exists**
- Team has no MongoDB experience (2-4 week ramp-up)
- However:
  * MongoDB syntax is intuitive (JavaScript-like)
  * Excellent documentation and tutorials
  * Atlas (managed service) eliminates ops learning curve

**PostgreSQL:** ✅ **Team is familiar**
- 5 years SQL experience is a valid advantage
- But: Profile service is greenfield (good time to learn new tech)

### 3. Scalability (Support 10x growth)
**MongoDB:** ✅ **Superior scaling path**
- Native horizontal sharding (built-in, no extra tools)
- Automatic balancing across shards
- Scales to billions of documents
- No single point of failure

**PostgreSQL:** ⚠️ **Vertical scaling, then partitioning**
- Initial scaling via read replicas (works up to 1M users)
- Partitioning complex (requires careful planning)
- Sharding not native (need Citus or manual sharding)

**Evidence:** MongoDB powers systems with >100M users routinely

### 4. Operational Complexity
**MongoDB:** ✅ **Atlas reduces complexity**
- MongoDB Atlas (managed service) handles:
  * Monitoring
  * Backups
  * Scaling
  * High availability
- Team doesn't need deep MongoDB ops knowledge

**PostgreSQL:** ✅ **Existing infrastructure**
- Existing monitoring/backups is an advantage
- But: Adds another database to maintain

## Addressing PostgreSQL's Strengths

**ACID transactions:**
- MongoDB supports ACID transactions (since v4.0)
- Single-document operations are atomic by default
- Multi-document transactions available if needed

**Team familiarity:**
- Valid concern, but:
  * Profile service is isolated (good learning opportunity)
  * MongoDB learning curve is shallow (2 weeks, not 2 months)
  * Investment pays off for future services

**Mature ecosystem:**
- MongoDB ecosystem is mature (15+ years old)
- Excellent drivers for all languages
- Rich tooling (Compass, Atlas, aggregation pipeline)

## Recommendation

**Choose MongoDB** for the following reasons:
1. Better long-term scalability (native sharding)
2. Schema flexibility for evolving profiles (avoid migrations)
3. Superior performance for document-centric queries
4. Atlas reduces operational burden
5. Good learning investment for team

**Risk mitigation:**
- Use MongoDB Atlas (managed service) to reduce ops learning curve
- Pair senior dev with MongoDB expert for first 2 weeks
- Build POC to validate performance before committing
- Plan for 4-week timeline (includes ramp-up)

## Estimated Timeline
- With MongoDB: 4 weeks (includes 2 weeks learning + POC)
- With PostgreSQL: 2 weeks

**Trade-off:** 2 extra weeks upfront, but better long-term scaling
```

### Debate and Final ADR

**adr-005-database-choice.md:**
```markdown
# ADR-005: Database Choice for User Profile Service

## Status
Accepted (2026-02-16)

## Context
We are building a new user profile service to replace the monolithic profile module. The service must support:
- 100K users initially, scaling to 1M+ over 2 years
- Read-heavy workload (95% reads, 5% writes)
- ACID transactions for profile updates
- <10ms p99 read latency
- Team has 5 years SQL experience, zero NoSQL experience

## Decision
**We will use PostgreSQL with JSON columns for flexible fields.**

## Rationale

### Why PostgreSQL Over MongoDB

**Immediate priorities:**
1. **Speed to production:** Team familiarity means 2-week implementation vs 4-6 weeks with MongoDB
2. **Lower risk:** Leveraging existing infrastructure (monitoring, backups, DR playbooks)
3. **Sufficient scalability:** Read replicas + vertical scaling handles 1M users
4. **Team productivity:** No learning curve means full productivity from day one

**MongoDB's advantages don't justify the trade-offs:**
1. **Schema flexibility:** User profiles are stable (name, email, bio, photo). PostgreSQL JSON columns handle flexible fields without MongoDB complexity.
2. **Horizontal scaling:** Not needed at current scale (100K-1M users). If needed at 10M+ users, we can revisit.
3. **Performance:** Both meet <10ms requirement. PostgreSQL 1-3ms vs MongoDB 1-2ms is negligible.

### Compromise: Best of Both Worlds
- Use PostgreSQL for core profile fields (JSONB columns for flexible/optional fields)
- Benefit: Relational integrity + flexibility
- Example schema:
  ```sql
  CREATE TABLE profiles (
    id UUID PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    name TEXT NOT NULL,
    photo_url TEXT,
    metadata JSONB,  -- flexible fields
    created_at TIMESTAMPTZ NOT NULL,
    updated_at TIMESTAMPTZ NOT NULL
  );
  CREATE INDEX idx_profiles_email ON profiles(email);
  CREATE INDEX idx_profiles_metadata ON profiles USING GIN(metadata);
  ```

## Consequences

### Positive
- ✅ Fast implementation (2 weeks to production)
- ✅ Leverages team expertise (no learning curve)
- ✅ Uses existing infrastructure (lower ops overhead)
- ✅ Meets all technical requirements
- ✅ JSONB provides schema flexibility when needed

### Negative
- ⚠️ Vertical scaling required initially (horizontal scaling is harder)
- ⚠️ May need to revisit at 10M+ users (partitioning or migration)
- ⚠️ Missed opportunity to learn MongoDB (team stays SQL-focused)

## Alternatives Considered

### MongoDB
**Rejected because:**
- 2-4 week learning curve delays implementation
- Operational complexity (new monitoring, backups, troubleshooting)
- Scaling advantage not needed at current scale
- Risk outweighs benefit for this use case

**When to reconsider:**
- If we reach 10M+ users and need native sharding
- If profile schema becomes highly dynamic (frequent changes)
- If team gains MongoDB expertise via other projects

### DynamoDB
**Not seriously considered because:**
- Vendor lock-in (AWS only)
- Limited query flexibility (requires careful key design)
- Team has zero DynamoDB experience (even steeper learning curve than MongoDB)

## Review Date
**2027-02-16 (1 year):** Review decision once we reach 500K users. Consider MongoDB or partitioning if scaling challenges emerge.

## References
- [PostgreSQL JSON column documentation](https://www.postgresql.org/docs/current/datatype-json.html)
- [Instagram scaled to 1B users on PostgreSQL](https://instagram-engineering.com/scaling-instagram-infrastructure-16b48e51d74c)
- [MongoDB Atlas documentation](https://www.mongodb.com/docs/atlas/)
```

## Timing

**Sequential research:** ~60-90 minutes (30-45 min per option)
**Parallel debate:** ~30-40 minutes (advocates work simultaneously)

**Speedup:** ~2x faster

## Cost Estimate

**Team:** 1 Opus lead + 2 Sonnet advocates
**Duration:** ~35 minutes
**Estimated cost:** $18-25

## Success Metrics

✅ **Successful if:**
- Both advocates present strong, honest arguments
- Rebuttals address actual weaknesses (not straw men)
- Final ADR acknowledges trade-offs (not just benefits)
- Decision is based on evidence, not gut feel
- Review date set for reassessing decision

❌ **Red flags:**
- One advocate presents weak argument (debate is rigged)
- ADR ignores trade-offs or negative consequences
- Decision based on personal preference, not criteria
- No plan for revisiting decision

## Variations

### Three-Option Debate
Add a third advocate for a third option:
- Example: PostgreSQL vs MongoDB vs DynamoDB
- Triad debate structure (each advocate rebuts other two)

### Expert Panel
Instead of adversarial advocates, spawn 3 impartial experts who each analyze all options and recommend independently.

**Use when:** Adversarial debate feels forced (e.g., all options are equally viable)

## Follow-Up Actions

After ADR complete:
1. Share ADR with team for feedback (1 week review period)
2. Incorporate feedback, update ADR if needed
3. Mark ADR as "Accepted" after approval
4. Proceed with implementation
5. Schedule review date (add to calendar)

### templates/bottleneck-analysis.md

# Bottleneck Analysis Template

## When to Use This Pattern

✅ **Use when:**
- Performance issue spans multiple systems or layers
- Root cause could be in database, network, application, or frontend
- Need cross-domain expertise to diagnose
- Want parallel investigation across the stack

❌ **Don't use when:**
- Bottleneck is obvious (e.g., single slow query identified)
- Issue is isolated to one layer (use single-domain investigation)
- Profiling tools already pinpoint the issue
- Simple load test reveals the problem

## Team Structure

**Lead:** Coordinator who synthesizes findings across domains
**Teammates:** 3-4 domain specialists
- **Database Analyst:** Query performance, connection pools, indexes
- **Network Analyst:** Latency, throughput, packet loss
- **Application Analyst:** CPU, memory, algorithm efficiency
- **Frontend Analyst (optional):** Render performance, bundle size, API calls

## File/Directory Boundaries

Each analyst produces separate output:

```
bottleneck-analysis-[date]/
  database-analysis.md       # Database analyst's findings
  network-analysis.md        # Network analyst's findings
  application-analysis.md    # Application analyst's findings
  frontend-analysis.md       # Frontend analyst's findings (optional)
  synthesis-report.md        # Lead's cross-domain synthesis
  remediation-plan.md        # Prioritized action plan
```

## Spawn Prompt (Copy-Paste Ready)

```markdown
I need to investigate a performance bottleneck: [ISSUE - e.g., "Dashboard load time increased from 1.5s to 8s"]

**Symptoms:**
- [SYMPTOM 1 - e.g., "Dashboard load time p99 = 8s (was 1.5s)"]
- [SYMPTOM 2 - e.g., "Affects all users (not isolated to subset)"]
- [SYMPTOM 3 - e.g., "Started 3 days ago (Feb 13)"]

**Context:**
- [SCALE - e.g., "500 users, ~2000 dashboard loads/day"]
- [RECENT CHANGES - e.g., "Added 3 new widgets on Feb 12"]
- [ENVIRONMENT - e.g., "Production (AWS us-east-1)"]

**Tools/access available:**
- Database: [e.g., "PostgreSQL slow query log, pgbadger, connection pool stats"]
- Network: [e.g., "CloudWatch metrics, traceroute, curl timing"]
- Application: [e.g., "APM traces (Datadog), CPU/memory graphs"]
- Frontend: [e.g., "Chrome DevTools, Lighthouse reports"]

Spawn 4 domain specialists using Sonnet (tactical investigation):

1. **Database Analyst**
   - Name: db-analyst
   - Focus: Database layer performance
   - Output: database-analysis.md
   - Investigation tasks:
     * Check slow query log (queries >1s)
     * Analyze connection pool utilization
     * Review query execution plans (EXPLAIN ANALYZE)
     * Check for missing indexes
     * Identify lock contention or deadlocks
     * Test query performance in isolation

2. **Network Analyst**
   - Name: network-analyst
   - Focus: Network layer performance
   - Output: network-analysis.md
   - Investigation tasks:
     * Measure API endpoint latency (server TTFB)
     * Check for packet loss or retransmissions
     * Analyze CDN performance (if applicable)
     * Review CloudWatch network metrics
     * Test connectivity from different regions
     * Identify any throttling or rate limiting

3. **Application Analyst**
   - Name: app-analyst
   - Focus: Application layer performance
   - Output: application-analysis.md
   - Investigation tasks:
     * Profile CPU/memory usage during dashboard load
     * Analyze APM traces (identify slow operations)
     * Review new widget code (Feb 12 change)
     * Check for N+1 queries or inefficient loops
     * Identify synchronous operations blocking response
     * Test with widgets disabled (isolate issue)

4. **Frontend Analyst**
   - Name: frontend-analyst
   - Focus: Frontend layer performance
   - Output: frontend-analysis.md
   - Investigation tasks:
     * Run Lighthouse audit (performance score)
     * Check bundle size (before/after Feb 12)
     * Profile render performance (React DevTools)
     * Identify unnecessary re-renders
     * Measure API call waterfall (sequential vs parallel)
     * Test with network throttling (3G simulation)

**Coordination rules:**
- Use delegate mode: I coordinate, specialists investigate
- Each specialist works independently (parallel investigation)
- Specialists should report:
  * Findings (what's slow, by how much)
  * Root cause hypothesis (if identifiable)
  * Recommendation (how to fix)
  * Confidence level (High/Medium/Low)
- Wait for all specialists to complete before synthesis

**After all teammates finish:**
1. Read all domain analysis reports
2. Identify primary bottleneck (which layer is the main culprit?)
3. Identify secondary bottlenecks (contributing factors)
4. Synthesize into remediation-plan.md with:
   - Root cause(s) prioritized by impact
   - Quick wins (can fix in <1 day)
   - Long-term improvements (architectural changes)
   - Expected performance improvement for each fix
```

## Expected Outcomes

### Domain Analysis Reports

**database-analysis.md:**
```markdown
# Database Layer Analysis

## Findings

### Slow Queries Detected
- Query: `SELECT * FROM widgets WHERE dashboard_id = ? ORDER BY position`
  - Execution time: 4.2s (was 0.05s before Feb 12)
  - Executions: 3-5 per dashboard load
  - **Impact: 12-20s total per dashboard load**

### Root Cause
- New widgets added Feb 12 increased widget count from 5 → 20 per dashboard
- Missing index on `(dashboard_id, position)` causes full table scan
- Table now has 500K rows (was 50K before Feb 12)

### Execution Plan Analysis
```sql
EXPLAIN ANALYZE SELECT * FROM widgets WHERE dashboard_id = 'abc';
---
Seq Scan on widgets (cost=0.00..12500.00 rows=20 width=1024) (actual time=4200.123)
  Filter: (dashboard_id = 'abc')
  Rows Removed by Filter: 499980
```

**Problem:** Sequential scan of 500K rows to find 20 matching rows.

### Connection Pool
- Utilization: 40% (normal)
- No connection exhaustion issues

## Recommendation

**Quick Win (fix in <1 hour):**
```sql
CREATE INDEX idx_widgets_dashboard_position 
ON widgets(dashboard_id, position);
```

**Expected improvement:** 4.2s → 0.05s per query = 12-20s saved per dashboard load

**Confidence:** HIGH (index will eliminate full table scan)

## Additional Observations
- No lock contention detected
- No other slow queries (this is the only bottleneck in DB layer)
```

**network-analysis.md:**
```markdown
# Network Layer Analysis

## Findings

### API Endpoint Latency
- `/api/dashboard/{id}` TTFB: 6.5s (was 1.2s)
- Server processing time matches APM data (see Application Analysis)
- Network latency itself is normal (50-80ms)

### No Network Issues Detected
- No packet loss
- No throttling or rate limiting
- CDN performance normal (CSS/JS assets load fast)

## Root Cause
Network layer is NOT the bottleneck. High TTFB is caused by slow server processing (see Application Analysis).

## Recommendation
No network-layer fixes needed. Focus on application and database layers.

**Confidence:** HIGH (network metrics are all normal)
```

**application-analysis.md:**
```markdown
# Application Layer Analysis

## Findings

### APM Trace Analysis
Dashboard load trace breakdown:
- Database queries: 18s (83% of total time)
  - `getWidgets()` called 3 times: 4.2s × 3 = 12.6s
  - Other queries: 5.4s
- Widget rendering: 1.2s (5% of total time)
- Other operations: 2.8s (12% of total time)

### Root Cause
Application is making redundant database calls:
1. Initial load: `getWidgets(dashboardId)` → 4.2s
2. Widget A initialization: `getWidgets(dashboardId)` again → 4.2s
3. Widget B initialization: `getWidgets(dashboardId)` again → 4.2s

**Problem:** No caching between widget initializations. Each widget fetches ALL widgets independently.

### Code Review (Feb 12 change)
```javascript
// Before Feb 12:
const widgets = await getWidgets(dashboardId);
widgets.forEach(w => initializeWidget(w));

// After Feb 12 (PROBLEMATIC):
widgetComponents.forEach(async (WidgetComponent) => {
  const widgets = await getWidgets(dashboardId);  // REDUNDANT CALL
  const widget = widgets.find(w => w.type === WidgetComponent.type);
  initializeWidget(widget);
});
```

## Recommendation

**Quick Win (fix in <2 hours):**
```javascript
// Fetch widgets once, pass to components
const widgets = await getWidgets(dashboardId);
widgetComponents.forEach((WidgetComponent) => {
  const widget = widgets.find(w => w.type === WidgetComponent.type);
  initializeWidget(widget);
});
```

**Expected improvement:** Eliminate 2 redundant calls = 8.4s saved

**Combined with database index:** 18s → 0.15s (total database time)

**Confidence:** HIGH (APM traces show clear redundancy)
```

**frontend-analysis.md:**
```markdown
# Frontend Layer Analysis

## Findings

### Lighthouse Audit
- Performance score: 45/100 (was 85/100)
- Time to Interactive (TTI): 9.2s (was 2.1s)
- Main thread blocking: 8.5s (server wait time)

### Bundle Size
- Before Feb 12: 450 KB (gzipped)
- After Feb 12: 520 KB (gzipped)
- **Increase:** 70 KB (new widget code)

### Render Performance
- React render time: 180ms (acceptable)
- No unnecessary re-renders detected
- No large component trees

### API Call Waterfall
- 1 initial call to `/api/dashboard/{id}`: 8.5s (BLOCKING)
- Then 3 parallel calls for widget data: 200ms each (fast)

## Root Cause
Frontend is blocked waiting for slow API response (8.5s). The delay is server-side, not client-side.

Bundle size increase (70 KB) adds ~100ms load time, but this is minor compared to 8s server delay.

## Recommendation

**Primary:** Fix server-side performance (see Application + Database analyses)

**Secondary (nice-to-have):**
- Code-split widget bundles (reduce initial bundle by ~50 KB)
- Add loading skeleton during server wait (improve perceived performance)

**Expected improvement:** Server fix → 8.5s → 0.5s response time

**Confidence:** HIGH (frontend is waiting on server)
```

### Synthesis Report

**synthesis-report.md:**
```markdown
# Bottleneck Analysis Synthesis

## Primary Bottleneck: Database Layer (83% of load time)

**Root cause:**
Missing index on `widgets(dashboard_id, position)` causes 4.2s sequential scan per query.

**Impact:** 12-20s per dashboard load (query executed 3-5 times)

---

## Secondary Bottleneck: Application Layer (Redundant Calls)

**Root cause:**
Feb 12 code change introduced redundant `getWidgets()` calls (1 per widget instead of 1 per dashboard).

**Impact:** Multiplies database query cost by 3x

---

## Contributing Factors

**Frontend bundle size:** +70 KB adds ~100ms (minor compared to server delay)

**Network layer:** No issues detected (normal latency)

---

## Overall Impact Breakdown

| Layer | Time | % of Total | Issue |
|-------|------|------------|-------|
| Database | 18s | 83% | Slow queries (missing index) |
| Application | 1.2s | 5% | Redundant calls |
| Frontend | 0.5s | 2% | Render time (acceptable) |
| Network | 0.08s | <1% | Normal latency |
| Other | 2.2s | 10% | Misc operations |

**Total:** 21.98s (p99 dashboard load time)
```

### Remediation Plan

**remediation-plan.md:**
```markdown
# Remediation Plan

## Quick Wins (Fix Today)

### 1. Add Database Index (1 hour)
```sql
CREATE INDEX idx_widgets_dashboard_position 
ON widgets(dashboard_id, position);
```

**Expected improvement:** 4.2s → 0.05s per query
**Total impact:** 12-20s → 0.15-0.25s

### 2. Eliminate Redundant Calls (2 hours)
Refactor widget initialization to fetch data once, pass to components.

**Expected improvement:** Reduce queries from 3 → 1
**Total impact:** With index: 0.15s total database time

---

## Expected Performance After Quick Wins

| Metric | Before | After Quick Wins | Improvement |
|--------|--------|------------------|-------------|
| p99 load time | 8s | 1.5s | 81% faster |
| Database time | 18s | 0.15s | 99% faster |
| Total time | 22s | 3.5s | 84% faster |

---

## Long-Term Improvements (Next Sprint)

### 3. Cache Widget Data (1 day)
Implement Redis cache for widget data (TTL: 5 minutes).

**Expected improvement:** 0.15s → 0.01s (cache hit)
**Impact:** Additional 0.14s saved on cache hits

### 4. Code-Split Widget Bundles (2 days)
Split new widget code into separate chunks.

**Expected improvement:** Reduce initial bundle by 50 KB = ~70ms
**Impact:** Minor, but improves perceived performance

### 5. Add Loading Skeleton (1 day)
Show loading skeleton during data fetch.

**Expected improvement:** No performance gain, but better UX

---

## Implementation Order

1. **Database index** (30 min to implement, 10 min to deploy)
2. **Verify improvement** (run load test, check dashboard p99)
3. **Refactor redundant calls** (2 hours)
4. **Verify final improvement** (run load test again)
5. **Long-term improvements** (schedule for next sprint)

---

## Success Metrics

**Target:** p99 load time < 2s (back to Feb 12 baseline of 1.5s)

**After quick wins:** Expected 1.5s (meets target)

**After long-term improvements:** Expected 1.2s (20% better than baseline)

---

## Rollback Plan

If index causes issues:
```sql
DROP INDEX idx_widgets_dashboard_position;
```

If refactor causes bugs:
- Revert commit (deploy previous version)
- Emergency fix tested in staging first
```

## Timing

**Sequential investigation:** ~90-120 minutes (20-30 min per domain)
**Parallel investigation:** ~30-40 minutes (all domains simultaneously)

**Speedup:** ~3x faster

## Cost Estimate

**Team:** 1 Opus lead + 4 Sonnet specialists
**Duration:** ~35 minutes
**Estimated cost:** $22-30

## Success Metrics

✅ **Successful if:**
- All specialists complete within 40 minutes
- Primary bottleneck clearly identified (with evidence)
- Remediation plan includes quick wins (fixable today)
- Expected improvements are quantified (not just "should be faster")
- Cross-domain synthesis reveals full picture

❌ **Red flags:**
- Multiple "primary" bottlenecks (suggests lack of prioritization)
- Vague recommendations ("optimize database" without specifics)
- No quantified expected improvement
- Specialists contradict each other without resolution

## Variations

### Three-Specialist Variant (Budget-Conscious)
Combine network + application into single analyst:
- Database Analyst
- Network + Application Analyst
- Frontend Analyst

**Cost savings:** ~25% less, but slightly slower

### Five-Specialist Deep Dive
Add:
- **Caching Analyst:** Redis, CDN, browser cache
- Use for complex distributed systems

## Follow-Up Actions

After remediation:
1. Implement quick wins (same day)
2. Verify improvement with load test
3. Schedule long-term improvements (next sprint)
4. Update monitoring alerts (p99 < 2s threshold)
5. Document learnings in runbook

### templates/competing-hypotheses.md

# Competing Hypotheses Template

## When to Use This Pattern

✅ **Use when:**
- Debugging a complex issue with multiple plausible causes
- Root cause is unclear after initial investigation
- Issue spans multiple systems/layers
- Want to avoid confirmation bias (testing only one theory)

❌ **Don't use when:**
- Root cause is obvious (single clear culprit)
- Issue is easily reproducible in isolation
- Only one hypothesis is plausible
- Budget is tight (parallel investigation multiplies cost)

## Team Structure

**Lead:** Coordinator who synthesizes findings and facilitates debate
**Teammates:** 2-3 investigators, each assigned a different hypothesis

Typical hypotheses:
- **Database Issues:** Connection pool exhaustion, slow queries, lock contention
- **Application Issues:** Memory leak, CPU spike, infinite loop
- **Infrastructure Issues:** Network latency, disk I/O, resource limits
- **External Dependencies:** Third-party API issues, message queue backlog

## File/Directory Boundaries

Each investigator produces separate output:

```
hypothesis-A-investigation.md    # Database investigator's findings
hypothesis-B-investigation.md    # Application investigator's findings
hypothesis-C-investigation.md    # Infrastructure investigator's findings
debate-transcript.md             # Lead's synthesis + debate
root-cause-conclusion.md         # Final diagnosis + remediation plan
```

## Spawn Prompt (Copy-Paste Ready)

```markdown
I need to debug a complex issue with multiple plausible causes: [DESCRIBE ISSUE - e.g., "API latency spiked from 200ms to 5s starting at 14:00 UTC"]

**Symptoms:**
- [SYMPTOM 1 - e.g., "p99 latency increased 25x"]
- [SYMPTOM 2 - e.g., "Error rate unchanged (still <0.1%)"]
- [SYMPTOM 3 - e.g., "Only affects /search endpoint"]

**Context:**
- [RECENT CHANGES - e.g., "Deployed new search ranking algorithm at 13:45 UTC"]
- [SCALE - e.g., "Traffic volume normal (~1000 req/s)"]
- [ENVIRONMENT - e.g., "Production (AWS us-east-1)"]

Spawn 3 investigators using Sonnet (tactical investigation):

1. **Hypothesis A: Database Performance**
   - Name: db-investigator
   - Theory: Slow queries or connection pool exhaustion
   - Output: hypothesis-A-investigation.md
   - Investigation tasks:
     * Check slow query logs (queries >1s)
     * Monitor connection pool utilization
     * Review recent schema changes or missing indexes
     * Check for lock contention or deadlocks
     * Test query performance in isolation

2. **Hypothesis B: Application Logic**
   - Name: app-investigator
   - Theory: Inefficient algorithm or memory leak in new code
   - Output: hypothesis-B-investigation.md
   - Investigation tasks:
     * Profile CPU/memory usage during high latency
     * Review new search ranking algorithm for O(n²) patterns
     * Check for synchronous external API calls in request path
     * Test algorithm performance with production data volume
     * Look for caching misses or cache invalidation issues

3. **Hypothesis C: Infrastructure/Network**
   - Name: infra-investigator
   - Theory: Network latency, resource limits, or external dependency issue
   - Output: hypothesis-C-investigation.md
   - Investigation tasks:
     * Check network latency to database/external APIs
     * Monitor CPU/memory/disk I/O on application servers
     * Review AWS CloudWatch for throttling or limits
     * Test connectivity to external search index service
     * Check for DNS resolution delays

**Coordination rules:**
- Use delegate mode: I coordinate, teammates investigate (I don't implement fixes yet)
- Each investigator works independently (parallel investigation)
- Investigators should report:
  * Confidence level (High / Medium / Low that this is the root cause)
  * Evidence found (logs, metrics, traces)
  * Recommendation (if this hypothesis is correct, what's the fix?)
  * Tests performed
- Wait for all 3 investigators to complete before debate

**After all teammates finish:**
1. Read all 3 investigation reports
2. Facilitate debate: each investigator presents evidence
3. Synthesize into root-cause-conclusion.md with:
   - Root cause (based on strongest evidence)
   - Contributing factors (if multiple causes)
   - Remediation plan (immediate + long-term)
   - Confidence level in diagnosis
4. If no clear winner, recommend additional targeted investigation
```

## Expected Outcomes

### Individual Investigation Reports

**hypothesis-A-investigation.md (Database):**
```markdown
# Hypothesis A: Database Performance Issue

## Confidence Level: MEDIUM

## Evidence Found
- ✅ Slow query log shows 15 queries >2s (normally <5)
- ✅ Connection pool utilization 85% (normally 40-50%)
- ❌ No missing indexes detected
- ❌ No lock contention in logs

## Key Finding
New search algorithm generates complex JOIN with 4 tables. Query plan shows full table scan on `search_terms` table (2M rows).

## Test Results
- Isolated query execution: 3.2s avg
- With proposed index on `search_terms.term`: 0.15s avg

## Recommendation
**If this is root cause:**
1. Add index: `CREATE INDEX idx_search_terms ON search_terms(term, document_id)`
2. Rewrite query to use index hint
3. Monitor query performance after deployment

**Confidence reasoning:**
- Timing matches (slow queries started at 13:45)
- Impact magnitude matches (3s query → 5s p99 latency)
- But: Only 15 slow queries vs 1000 req/s suggests other factors involved
```

**hypothesis-B-investigation.md (Application):**
```markdown
# Hypothesis B: Application Logic Issue

## Confidence Level: HIGH

## Evidence Found
- ✅ CPU spike on application servers (30% → 90%)
- ✅ New ranking algorithm has O(n²) sorting step
- ✅ Profiling shows 80% time in `rankResults()` function
- ✅ Algorithm complexity scales with result set size

## Key Finding
New ranking algorithm sorts results twice:
1. Initial sort by relevance score: O(n log n)
2. Re-sort by custom ranking (nested loop comparing all pairs): O(n²)

With 500-1000 results per search, this causes massive CPU spike.

## Test Results
- Old algorithm: 10ms avg for 1000 results
- New algorithm: 4200ms avg for 1000 results
- New algorithm with single-sort optimization: 15ms avg

## Recommendation
**If this is root cause:**
1. IMMEDIATE: Roll back to old algorithm
2. SHORT-TERM: Fix O(n²) nested loop → single-pass sort
3. LONG-TERM: Add performance tests for algorithm changes

**Confidence reasoning:**
- Timing matches exactly (deployed at 13:45)
- Impact magnitude matches (4s algorithm → 5s p99 latency)
- CPU spike correlates perfectly with latency spike
- O(n²) complexity explains why only high-traffic endpoint affected
```

**hypothesis-C-investigation.md (Infrastructure):**
```markdown
# Hypothesis C: Infrastructure/Network Issue

## Confidence Level: LOW

## Evidence Found
- ❌ Network latency to database normal (2-3ms)
- ❌ No AWS throttling or service limits hit
- ✅ CPU utilization high (see Hypothesis B)
- ❌ External API latency normal (<50ms)

## Key Finding
No infrastructure issues detected. High CPU usage found, but likely caused by application logic (see Hypothesis B).

## Test Results
- Network connectivity: All green
- DNS resolution: Normal (<10ms)
- Disk I/O: Normal utilization

## Recommendation
**Confidence reasoning:**
- No evidence of infrastructure issues
- All metrics within normal ranges except CPU (which points to app logic)
- Recommend ruling out this hypothesis
```

### Debate and Conclusion

**root-cause-conclusion.md:**
```markdown
# Root Cause Analysis: API Latency Spike

## Conclusion: Hypothesis B (Application Logic) - HIGH CONFIDENCE

### Root Cause
New search ranking algorithm contains O(n²) nested loop that sorts results twice. With 500-1000 results per search, this causes 4+ second CPU-bound processing time.

### Evidence
1. CPU spike correlates perfectly with deployment time (13:45)
2. Profiling shows 80% time in `rankResults()` function
3. Algorithm complexity confirmed in code review
4. Test with optimized algorithm reduces latency from 4200ms → 15ms

### Contributing Factors
- Database queries slightly slower (3s vs 0.5s normally) due to complex JOIN
- Connection pool utilization elevated but not exhausted
- **Assessment:** Database issue is secondary symptom, not root cause

### Remediation Plan

**Immediate (next 30 min):**
1. Roll back to previous ranking algorithm
2. Verify latency returns to normal (<200ms p99)

**Short-term (next sprint):**
1. Fix O(n²) nested loop → single-pass sort with custom comparator
2. Add unit test: `rankResults()` must complete in <100ms for 1000 items
3. Add performance regression test to CI pipeline

**Long-term (next quarter):**
1. Establish performance budgets for critical paths
2. Require performance testing for algorithm changes
3. Add profiling to staging environment

## Confidence Level: 95%

### Why high confidence:
- Timing matches exactly
- Impact magnitude matches
- Code review confirms O(n²) complexity
- Test with fix eliminates issue

### Remaining uncertainty:
- Database issue may resurface after app fix (monitor closely)
```

## Timing

**Sequential investigation:** ~60-90 minutes (20-30 min per hypothesis)
**Parallel investigation:** ~25-35 minutes (all hypotheses simultaneously)

**Speedup:** ~2-3x faster

## Cost Estimate

**Team:** 1 Opus lead + 3 Sonnet investigators
**Duration:** ~30 minutes
**Estimated cost:** $18-25

## Variations

### Two-Hypothesis Variant
If only 2 plausible causes, spawn 2 investigators instead of 3.

### Four-Hypothesis Deep Dive
For very complex issues, add:
- **External Dependencies:** Third-party APIs, message queues
- **Data Issues:** Corrupt data, unexpected input patterns

## Success Metrics

✅ **Successful if:**
- All investigators complete within 35 minutes
- Evidence is concrete (logs, metrics, traces, not speculation)
- Confidence levels are realistic (not all "HIGH")
- Debate leads to clear conclusion
- Remediation plan is actionable

❌ **Red flags:**
- All hypotheses rated "HIGH" confidence (suggests lack of evidence evaluation)
- Vague findings without concrete evidence
- Lead concluding before debate
- No remediation plan

## Follow-Up Actions

After root cause identified:
1. Execute remediation plan (immediate fix)
2. Verify issue resolved (monitor latency returns to normal)
3. Create tickets for short-term and long-term improvements
4. Update runbook with learnings
5. Post-mortem to prevent recurrence

### templates/fullstack-feature.md

# Full-Stack Feature Template

## When to Use This Pattern

✅ **Use when:**
- Building a feature that spans frontend, backend, and tests
- Clear interface contract between layers (API spec, data models)
- Frontend and backend can work in parallel once contract is defined
- Want to accelerate delivery with parallel implementation

❌ **Don't use when:**
- Feature is frontend-only or backend-only
- API contract is unclear or likely to change frequently
- Tight coupling requires constant coordination
- Feature is exploratory (unclear requirements)

## Team Structure

**Lead:** Architect who defines contracts and coordinates integration
**Teammates:** 3 specialists
- **Frontend Engineer:** Builds UI components and API integration
- **Backend Engineer:** Implements API endpoints and business logic
- **Test Engineer:** Writes integration and unit tests for both layers

## File/Directory Boundaries

**Critical:** Clear boundaries prevent merge conflicts.

```
frontend/
  src/components/[feature]/    # Frontend engineer owns this
  src/services/[feature]-api.ts # Frontend engineer owns this

backend/
  src/controllers/[feature].ts  # Backend engineer owns this
  src/services/[feature].ts     # Backend engineer owns this
  src/models/[feature].ts       # Backend engineer owns this

tests/
  integration/[feature].test.ts # Test engineer owns this
  unit/[feature]-*.test.ts      # Test engineer owns this

docs/
  api-contract-[feature].md     # Lead creates, all read
```

## Spawn Prompt (Copy-Paste Ready)

```markdown
I need to build a full-stack feature: [FEATURE NAME - e.g., "User profile editing"]

**Requirements:**
- [REQUIREMENT 1 - e.g., "Users can edit name, email, bio"]
- [REQUIREMENT 2 - e.g., "Email must be unique and validated"]
- [REQUIREMENT 3 - e.g., "Profile photo upload (max 5MB)"]
- [SUCCESS CRITERIA - e.g., "Profile updates appear immediately on refresh"]

**Tech stack:**
- Frontend: [e.g., "React 18 + TypeScript + TailwindCSS"]
- Backend: [e.g., "FastAPI + Python 3.11 + PostgreSQL"]
- Testing: [e.g., "Playwright + pytest"]

First, I will define the API contract. Wait for my signal before teammates start implementation.

---

**[AFTER DEFINING CONTRACT]**

API contract is defined in `docs/api-contract-profile-edit.md`. Now spawn 3 teammates using Sonnet:

1. **Frontend Engineer**
   - Name: frontend-engineer
   - Owns: `frontend/src/components/profile/`, `frontend/src/services/profile-api.ts`
   - Output: Working React components + API integration
   - Tasks:
     * Implement ProfileEditForm component (name, email, bio inputs)
     * Add form validation (client-side)
     * Integrate with API via profile-api.ts service
     * Handle loading, success, error states
     * Add photo upload with preview
     * Style with TailwindCSS

2. **Backend Engineer**
   - Name: backend-engineer
   - Owns: `backend/src/controllers/profile.ts`, `backend/src/services/profile.ts`, `backend/src/models/profile.ts`
   - Output: Working API endpoint + business logic
   - Tasks:
     * Implement PUT /api/profile endpoint
     * Add validation (email format, uniqueness)
     * Implement photo upload to S3 with size validation (max 5MB)
     * Update database with new profile data
     * Return updated profile JSON
     * Add error handling (400, 409, 500)

3. **Test Engineer**
   - Name: test-engineer
   - Owns: `tests/integration/profile-edit.test.ts`, `tests/unit/profile-*.test.ts`
   - Output: Comprehensive test suite
   - Tasks:
     * Write integration test: full flow (form submit → API → database → UI update)
     * Write unit tests for frontend: form validation logic
     * Write unit tests for backend: email uniqueness check, photo upload validation
     * Test error cases: invalid email, duplicate email, oversized photo
     * Verify success message displays correctly

**Coordination rules:**
- Use delegate mode: I define contracts and coordinate, teammates implement
- Frontend reads API contract (doesn't modify it)
- Backend implements API contract exactly as specified
- Test engineer verifies contract is implemented correctly
- No cross-boundary edits (frontend doesn't touch backend files)
- Teammates can ask clarifying questions about contract via messages

**Integration checkpoint:**
After all teammates finish:
1. Run integration tests (test engineer's suite)
2. If tests pass → feature complete
3. If tests fail → debug integration issues together

**Boundaries to prevent conflicts:**
- Frontend engineer: Only edit files under `frontend/src/components/profile/` and `frontend/src/services/profile-api.ts`
- Backend engineer: Only edit files under `backend/src/controllers/profile.ts`, `backend/src/services/profile.ts`, `backend/src/models/profile.ts`
- Test engineer: Only edit files under `tests/`
- Nobody edits API contract after teammates start (lead created it upfront)
```

## Expected Outcomes

### 1. API Contract (Lead creates first)

**docs/api-contract-profile-edit.md:**
```markdown
# Profile Edit API Contract

## Endpoint
PUT /api/profile

## Request

### Headers
```
Authorization: Bearer {jwt_token}
Content-Type: multipart/form-data (if photo included) or application/json
```

### Body (JSON or multipart)
```json
{
  "name": "string (1-100 chars, required)",
  "email": "string (valid email format, required)",
  "bio": "string (0-500 chars, optional)",
  "photo": "file (image/jpeg or image/png, max 5MB, optional)"
}
```

## Response

### Success (200)
```json
{
  "id": "uuid",
  "name": "string",
  "email": "string",
  "bio": "string",
  "photo_url": "string (S3 URL)",
  "updated_at": "ISO 8601 timestamp"
}
```

### Validation Error (400)
```json
{
  "error": "validation_error",
  "details": {
    "email": ["Invalid email format"],
    "photo": ["File size exceeds 5MB"]
  }
}
```

### Conflict (409)
```json
{
  "error": "conflict",
  "message": "Email already in use"
}
```

### Server Error (500)
```json
{
  "error": "internal_server_error",
  "message": "Failed to upload photo"
}
```

## Validation Rules
- Name: 1-100 characters, required
- Email: Valid format (RFC 5322), unique in database, required
- Bio: 0-500 characters, optional
- Photo: image/jpeg or image/png, max 5MB, optional

## Business Logic
1. Validate input fields
2. Check email uniqueness (exclude current user)
3. Upload photo to S3 (if provided)
4. Update database
5. Return updated profile
```

### 2. Frontend Implementation

**frontend/src/components/profile/ProfileEditForm.tsx:**
```typescript
// Frontend engineer implements React component
// - Form with controlled inputs (name, email, bio)
// - Photo upload with preview
// - Client-side validation
// - API integration via profile-api.ts
// - Loading/success/error states
```

**frontend/src/services/profile-api.ts:**
```typescript
// API service layer
export async function updateProfile(data: ProfileUpdateData): Promise<Profile> {
  const formData = new FormData();
  formData.append('name', data.name);
  formData.append('email', data.email);
  if (data.bio) formData.append('bio', data.bio);
  if (data.photo) formData.append('photo', data.photo);

  const response = await fetch('/api/profile', {
    method: 'PUT',
    headers: { Authorization: `Bearer ${getToken()}` },
    body: formData,
  });

  if (!response.ok) {
    const error = await response.json();
    throw new ProfileUpdateError(error);
  }

  return response.json();
}
```

### 3. Backend Implementation

**backend/src/controllers/profile.ts:**
```python
# Backend engineer implements FastAPI endpoint
@router.put("/api/profile")
async def update_profile(
    name: str = Form(...),
    email: EmailStr = Form(...),
    bio: Optional[str] = Form(None),
    photo: Optional[UploadFile] = File(None),
    current_user: User = Depends(get_current_user)
):
    # Validate photo size
    if photo and photo.size > 5 * 1024 * 1024:
        raise HTTPException(400, {"photo": ["File size exceeds 5MB"]})
    
    # Check email uniqueness
    if await user_service.email_exists(email, exclude=current_user.id):
        raise HTTPException(409, "Email already in use")
    
    # Upload photo to S3
    photo_url = await s3_service.upload(photo) if photo else current_user.photo_url
    
    # Update database
    updated_profile = await user_service.update_profile(
        current_user.id, name, email, bio, photo_url
    )
    
    return updated_profile
```

### 4. Test Implementation

**tests/integration/profile-edit.test.ts:**
```typescript
// Test engineer implements integration test
describe('Profile Edit Flow', () => {
  it('successfully updates profile with all fields', async () => {
    // 1. Login and navigate to profile edit page
    await page.goto('/profile/edit');
    
    // 2. Fill form
    await page.fill('[name="name"]', 'John Updated');
    await page.fill('[name="email"]', 'john.updated@example.com');
    await page.fill('[name="bio"]', 'New bio text');
    await page.setInputFiles('[name="photo"]', 'fixtures/test-photo.jpg');
    
    // 3. Submit
    await page.click('button[type="submit"]');
    
    // 4. Verify success message
    await expect(page.locator('.success-message')).toContainText('Profile updated');
    
    // 5. Verify database updated
    const profile = await db.users.findOne({ email: 'john.updated@example.com' });
    expect(profile.name).toBe('John Updated');
    expect(profile.bio).toBe('New bio text');
    expect(profile.photo_url).toMatch(/s3\.amazonaws\.com/);
  });
  
  it('shows error for duplicate email', async () => {
    // ... test conflict case
  });
  
  it('shows error for oversized photo', async () => {
    // ... test validation case
  });
});
```

## Timing

**Sequential implementation:** ~90-120 minutes (30-40 min per layer)
**Parallel implementation:** ~35-45 minutes (all layers simultaneously)

**Speedup:** ~2.5-3x faster

## Cost Estimate

**Team:** 1 Opus lead + 3 Sonnet specialists
**Duration:** ~40 minutes
**Estimated cost:** $20-30

## Integration Checklist

After teammates finish, lead verifies:

- [ ] Frontend compiles without errors
- [ ] Backend starts without errors
- [ ] Integration tests pass
- [ ] API contract matches implementation (request/response formats)
- [ ] Error handling works (400, 409, 500 cases)
- [ ] File boundaries respected (no cross-boundary edits)

## Common Integration Issues

### Issue: Request/response format mismatch
**Symptom:** Frontend sends `userName` but backend expects `name`
**Prevention:** Define contract first, both sides implement exactly as specified
**Fix:** Update implementation to match contract (don't change contract mid-stream)

### Issue: Merge conflicts
**Symptom:** Git conflicts when merging branches
**Prevention:** Strict file boundaries (frontend/backend/tests don't overlap)
**Fix:** Review boundaries, ensure each teammate owns distinct files

### Issue: Tests fail due to missing setup
**Symptom:** Integration tests fail because database or S3 mock not configured
**Prevention:** Test engineer documents required setup in test README
**Fix:** Add setup script or fixture data

## Success Metrics

✅ **Successful if:**
- All teammates complete within 45 minutes
- Integration tests pass on first run (or after minor fixes)
- No merge conflicts due to file boundary violations
- API contract was defined upfront and followed exactly
- Feature meets all requirements

❌ **Red flags:**
- Teammates editing same files (boundary violation)
- API contract changed after implementation started
- Integration tests not written until after implementation
- Lead implementing instead of coordinating

## Variations

### Two-Specialist Variant (Budget-Conscious)
- Frontend engineer writes frontend + frontend tests
- Backend engineer writes backend + backend tests
- Lead writes integration tests

**Cost savings:** ~30% less, but slower (less parallelization)

### Four-Specialist Variant (Complex Features)
Add:
- **Database Engineer:** Migrations, indexes, query optimization
- Use when feature requires significant database work

## Follow-Up Actions

After feature complete:
1. Manual QA (edge cases not covered by tests)
2. Code review (security, performance, style)
3. Deploy to staging
4. Smoke test in production-like environment
5. Merge to main

### templates/inventory-classification.md

# Inventory Classification Template

## When to Use This Pattern

✅ **Use when:**
- Processing many independent items (files, records, components)
- Each item requires similar analysis or transformation
- No dependencies between items (true data-parallel work)
- Want linear speedup (3 agents = 3x faster)

**Examples:**
- Classify 300 components by complexity (simple/medium/complex)
- Migrate 500 legacy files to new format
- Add TypeScript types to 200 JavaScript files
- Audit 150 API endpoints for security issues
- Refactor 100 test files to new testing library

❌ **Don't use when:**
- Items have dependencies (file A imports file B)
- Work requires coordination (shared state)
- Items are heterogeneous (each needs different approach)
- Total work is small (<30 items) - overhead > benefit

## Team Structure

**Lead:** Coordinator who divides work and aggregates results
**Teammates:** N workers (typically 3-6), each processing a subset of items

**Team sizing:**
- **3 workers:** Good balance (300 items = 100 per worker)
- **6 workers:** For urgent work (300 items = 50 per worker)
- **>6 workers:** Diminishing returns (coordination overhead)

## File/Directory Boundaries

**Critical:** Each worker owns distinct items (no overlap).

```
inventory-work-[date]/
  items-manifest.md          # Lead creates: full list of items
  assignments.md             # Lead creates: which worker gets which items
  worker-1-results.md        # Worker 1's processed items
  worker-2-results.md        # Worker 2's processed items
  worker-3-results.md        # Worker 3's processed items
  aggregated-results.md      # Lead's synthesis
  summary-report.md          # Lead's summary statistics
```

## Spawn Prompt (Copy-Paste Ready)

```markdown
I need to classify/process [NUMBER] items: [DESCRIPTION - e.g., "300 React components by complexity"]

**Task:** [WHAT TO DO - e.g., "Classify each component as Simple, Medium, or Complex based on criteria"]

**Classification criteria:**
- [CRITERION 1 - e.g., "Simple: <50 LOC, no state, pure presentation"]
- [CRITERION 2 - e.g., "Medium: 50-200 LOC, local state, some logic"]
- [CRITERION 3 - e.g., "Complex: >200 LOC, global state, business logic"]

**Items to process:**
[PROVIDE LIST OR DIRECTORY - e.g., "All .tsx files in src/components/"]

**Expected output format:**
```
| Component | LOC | Complexity | Reason |
|-----------|-----|------------|--------|
| Button.tsx | 35 | Simple | Pure presentation, no state |
| UserProfile.tsx | 180 | Medium | Local state, API calls |
| Dashboard.tsx | 450 | Complex | Redux, 5 API calls, business logic |
```

---

First, I will create the items manifest and divide work. Wait for my signal before teammates start processing.

---

**[AFTER CREATING MANIFEST AND ASSIGNMENTS]**

Items are divided in `assignments.md`. Now spawn 3 workers using Sonnet:

1. **Worker 1**
   - Name: classifier-1
   - Items: [RANGE - e.g., "Items 1-100 (see assignments.md)"]
   - Output: worker-1-results.md
   - Tasks:
     * Process assigned items in order
     * For each item: analyze, classify, document reason
     * Output in specified format (table)
     * Report completion when done

2. **Worker 2**
   - Name: classifier-2
   - Items: [RANGE - e.g., "Items 101-200 (see assignments.md)"]
   - Output: worker-2-results.md
   - Tasks:
     * Process assigned items in order
     * For each item: analyze, classify, document reason
     * Output in specified format (table)
     * Report completion when done

3. **Worker 3**
   - Name: classifier-3
   - Items: [RANGE - e.g., "Items 201-300 (see assignments.md)"]
   - Output: worker-3-results.md
   - Tasks:
     * Process assigned items in order
     * For each item: analyze, classify, document reason
     * Output in specified format (table)
     * Report completion when done

**Coordination rules:**
- Use delegate mode: I coordinate, workers process
- Workers operate independently (no communication between workers)
- Each worker owns distinct items (no overlap)
- Workers should NOT read other workers' results (prevents confusion)
- Wait for all workers to complete before aggregation

**After all workers finish:**
1. Read all worker result files
2. Aggregate into single results file
3. Generate summary statistics:
   - Total items processed
   - Breakdown by classification (Simple: 45%, Medium: 40%, Complex: 15%)
   - Any anomalies or patterns
4. Verify no items missed (count should match manifest)
```

## Expected Outcomes

### Items Manifest (Lead creates)

**items-manifest.md:**
```markdown
# Component Classification - Items Manifest

**Total items:** 300 components
**Location:** src/components/
**Generated:** 2026-02-16

## Full List

1. src/components/Button.tsx
2. src/components/Input.tsx
3. src/components/UserProfile.tsx
...
300. src/components/Dashboard.tsx
```

### Assignments (Lead creates)

**assignments.md:**
```markdown
# Work Assignments

## Worker 1 (classifier-1)
**Items 1-100:**
1. src/components/Button.tsx
2. src/components/Input.tsx
...
100. src/components/FormField.tsx

## Worker 2 (classifier-2)
**Items 101-200:**
101. src/components/Modal.tsx
102. src/components/Dropdown.tsx
...
200. src/components/Sidebar.tsx

## Worker 3 (classifier-3)
**Items 201-300:**
201. src/components/Header.tsx
202. src/components/Footer.tsx
...
300. src/components/Dashboard.tsx
```

### Worker Results

**worker-1-results.md:**
```markdown
# Worker 1 Results (Items 1-100)

| Item | Component | LOC | Complexity | Reason |
|------|-----------|-----|------------|--------|
| 1 | Button.tsx | 35 | Simple | Pure presentation, no state, just props |
| 2 | Input.tsx | 42 | Simple | Controlled input, minimal logic |
| 3 | UserProfile.tsx | 180 | Medium | useEffect, API call, local state |
| 4 | FormField.tsx | 88 | Medium | Validation logic, error handling |
...
| 100 | Pagination.tsx | 120 | Medium | State management, click handlers |

**Summary:**
- Total processed: 100
- Simple: 45
- Medium: 48
- Complex: 7
```

**worker-2-results.md:**
```markdown
# Worker 2 Results (Items 101-200)

| Item | Component | LOC | Complexity | Reason |
|------|-----------|-----|------------|--------|
| 101 | Modal.tsx | 95 | Medium | Portal, useEffect, escape key handler |
| 102 | Dropdown.tsx | 68 | Medium | Click outside detection, state |
...
| 200 | Sidebar.tsx | 155 | Medium | Navigation state, responsive logic |

**Summary:**
- Total processed: 100
- Simple: 38
- Medium: 52
- Complex: 10
```

**worker-3-results.md:**
```markdown
# Worker 3 Results (Items 201-300)

| Item | Component | LOC | Complexity | Reason |
|------|-----------|-----|------------|--------|
| 201 | Header.tsx | 210 | Complex | Auth logic, notifications, Redux |
| 202 | Footer.tsx | 45 | Simple | Pure presentation |
...
| 300 | Dashboard.tsx | 520 | Complex | 5 API calls, Redux, charts, filters |

**Summary:**
- Total processed: 100
- Simple: 40
- Medium: 45
- Complex: 15
```

### Aggregated Results

**aggregated-results.md:**
```markdown
# Component Classification - Aggregated Results

**Total components:** 300
**Processed by:** 3 workers (classifier-1, classifier-2, classifier-3)
**Date:** 2026-02-16

## All Components (Sorted by Complexity)

### Complex (38 components, 12.7%)
| Component | LOC | Worker | Reason |
|-----------|-----|--------|--------|
| Dashboard.tsx | 520 | 3 | 5 API calls, Redux, charts, filters |
| AdminPanel.tsx | 480 | 3 | User management, permissions, 3 APIs |
| Analytics.tsx | 445 | 2 | Data viz, 4 API calls, complex state |
...

### Medium (145 components, 48.3%)
| Component | LOC | Worker | Reason |
|-----------|-----|--------|--------|
| Sidebar.tsx | 155 | 2 | Navigation state, responsive logic |
| Modal.tsx | 95 | 2 | Portal, useEffect, escape key handler |
...

### Simple (117 components, 39%)
| Component | LOC | Worker | Reason |
|-----------|-----|--------|--------|
| Footer.tsx | 45 | 3 | Pure presentation |
| Input.tsx | 42 | 1 | Controlled input, minimal logic |
| Button.tsx | 35 | 1 | Pure presentation, no state |
...

## Verification
✅ Total items processed: 300 (matches manifest)
✅ No duplicates detected
✅ No items missed
```

### Summary Report

**summary-report.md:**
```markdown
# Component Classification - Summary Report

## Executive Summary

Classified 300 React components across the codebase in 35 minutes using 3-worker parallel processing.

## Results Breakdown

| Complexity | Count | % of Total | Avg LOC |
|------------|-------|------------|---------|
| Simple | 117 | 39% | 48 |
| Medium | 145 | 48% | 125 |
| Complex | 38 | 13% | 380 |
| **Total** | **300** | **100%** | **142** |

## Key Insights

### 1. Complexity Distribution
- **39% Simple:** Good foundation of reusable components
- **48% Medium:** Majority are feature components with moderate logic
- **13% Complex:** Small set of high-complexity components

### 2. Complexity Drivers
Most common reasons for "Complex" classification:
1. Multiple API calls (5+ calls): 18 components
2. Redux/global state: 15 components
3. Business logic (>200 LOC): 12 components
4. Data visualization: 8 components

### 3. Refactoring Opportunities
**High-priority candidates for simplification:**
- Dashboard.tsx (520 LOC) → Split into 3-4 smaller components
- AdminPanel.tsx (480 LOC) → Extract permission logic to hook
- Analytics.tsx (445 LOC) → Move chart configs to separate files

**Estimated impact:** Reduce complex components from 38 → 25 (35% reduction)

## Recommendations

### 1. Immediate (This Sprint)
- Refactor top 3 complex components (Dashboard, AdminPanel, Analytics)
- Extract common patterns into hooks

### 2. Short-term (Next Month)
- Establish complexity budget: max 250 LOC per component
- Add Lint rule: flag components >250 LOC for review
- Create component templates for common patterns

### 3. Long-term (Next Quarter)
- Reduce complex components to <10% of total
- Increase simple components to >50% of total
- Build component library from simple components

## Performance Metrics

**Processing speed:**
- Sequential (1 worker): Est. 120 minutes (300 components × 24s avg)
- Parallel (3 workers): Actual 35 minutes
- **Speedup:** 3.4x faster

**Cost:**
- Team: 1 Opus lead + 3 Sonnet workers
- Duration: 35 minutes
- Estimated cost: $20-28

## Next Steps

1. Share report with team
2. Create tickets for top 3 refactoring candidates
3. Schedule component complexity review (monthly)
4. Update component guidelines with complexity budget
```

## Timing

**Sequential processing:** ~120 minutes (300 items × 24s avg)
**Parallel processing (3 workers):** ~35 minutes (100 items × 24s avg per worker)

**Speedup:** 3-3.5x faster (near-linear scaling)

## Cost Estimate

**Team:** 1 Opus lead + 3 Sonnet workers
**Duration:** ~35 minutes
**Estimated cost:** $20-28

## Success Metrics

✅ **Successful if:**
- All workers complete within similar time (±10% variance)
- Total items processed matches manifest (no items missed)
- No duplicate processing (each item processed exactly once)
- Results are consistent (same criteria applied)
- Near-linear speedup (3 workers ≈ 3x faster)

❌ **Red flags:**
- One worker finishes in 10 min, another in 60 min (uneven distribution)
- Missing items or duplicates
- Inconsistent criteria application (one worker more strict)
- Workers editing each other's files (boundary violation)

## Variations

### Two-Worker Variant (Budget-Conscious)
- 300 items → 150 per worker
- Slower (50 min vs 35 min) but cheaper

### Six-Worker Variant (Urgent)
- 300 items → 50 per worker
- Faster (20 min vs 35 min) but more expensive
- Only use for urgent deadlines

### Heterogeneous Items Variant
If items require different approaches:
- Lead pre-classifies items into categories
- Assign each worker a category (not a range)
- Example: Worker 1 gets "data components", Worker 2 gets "form components"

## Common Pitfalls

### Uneven Distribution
**Problem:** Items 1-100 are simpler than items 201-300 → Worker 1 finishes early

**Solution:**
- Shuffle items before assigning (random distribution)
- Or: Interleave assignments (Worker 1 gets items 1, 4, 7... Worker 2 gets items 2, 5, 8...)

### Inconsistent Criteria
**Problem:** Workers apply classification criteria differently

**Solution:**
- Provide 3-5 reference examples in spawn prompt
- Example: "Button.tsx is Simple because <50 LOC, no state"

### Dependencies Between Items
**Problem:** File A imports File B, but different workers process them

**Solution:**
- Use different pattern (not inventory classification)
- Or: Pre-analyze dependencies, assign related files to same worker

## Follow-Up Actions

After aggregation:
1. Review summary report with team
2. Create tickets for high-priority refactoring
3. Update coding standards (complexity budgets)
4. Schedule follow-up audit (3 months)
5. Track metrics (% complex components over time)

### templates/parallel-review.md

# Parallel Review Template

## When to Use This Pattern

✅ **Use when:**
- You need comprehensive code review covering multiple domains
- Security, performance, and test coverage are all important
- Changes span multiple files/modules
- Want parallel review to speed up PR approval process

❌ **Don't use when:**
- Changes are trivial (typo fix, formatting)
- Only one domain is relevant (e.g., pure documentation change)
- Codebase is <100 LOC (overhead > benefit)

## Team Structure

**Lead:** Coordinator who synthesizes findings
**Teammates:** 3 specialized reviewers
- **Security Reviewer:** Checks for vulnerabilities, auth issues, input validation
- **Performance Reviewer:** Identifies bottlenecks, inefficient queries, scaling issues
- **Test Coverage Reviewer:** Assesses test quality, missing edge cases, flaky tests

## File/Directory Boundaries

Each reviewer operates independently on the same codebase but produces separate output:

```
findings-security.md       # Security reviewer's findings
findings-performance.md    # Performance reviewer's findings
findings-tests.md          # Test coverage reviewer's findings
synthesis-review.md        # Lead's synthesized review (created after teammates finish)
```

## Spawn Prompt (Copy-Paste Ready)

```markdown
I need a comprehensive code review with 3 specialized perspectives: security, performance, and test coverage.

**Target:** [SPECIFY DIRECTORY OR FILES - e.g., ./src or ./pr-changes]

Spawn 3 teammates using Sonnet (tactical reviews):

1. **Security Reviewer**
   - Name: security-reviewer
   - Focus: Authentication, authorization, input validation, SQL injection, XSS, CSRF, secrets management
   - Output: findings-security.md
   - Tasks:
     * Review authentication/authorization logic
     * Check input validation and sanitization
     * Identify potential injection vulnerabilities
     * Verify secrets are not hardcoded
     * Flag any security anti-patterns

2. **Performance Reviewer**
   - Name: performance-reviewer
   - Focus: Algorithmic complexity, database queries, caching, memory leaks, scaling issues
   - Output: findings-performance.md
   - Tasks:
     * Profile algorithmic complexity (O(n²) → O(n log n) opportunities)
     * Identify N+1 queries or missing indexes
     * Check for caching opportunities
     * Flag memory leak risks (unclosed connections, large objects in memory)
     * Assess scaling implications (will this work at 10x load?)

3. **Test Coverage Reviewer**
   - Name: test-reviewer
   - Focus: Test quality, coverage gaps, edge cases, flaky tests, integration vs unit balance
   - Output: findings-tests.md
   - Tasks:
     * Assess test coverage for changed code
     * Identify missing edge case tests
     * Check for flaky test patterns (timing, non-determinism)
     * Verify integration tests cover critical paths
     * Flag untestable code (suggest refactoring for testability)

**Coordination rules:**
- Use delegate mode: I coordinate, teammates review (I don't implement)
- Each reviewer works independently (no blocking dependencies)
- Reviewers should document findings with:
  * Severity (Critical / High / Medium / Low)
  * File + line number
  * Recommendation
  * Example fix (if applicable)
- Wait for all 3 reviewers to complete before I synthesize findings

**After all teammates finish:**
1. Read all 3 findings files
2. Synthesize into synthesis-review.md with:
   - Executive summary (top 3 issues)
   - Findings by severity (Critical first)
   - Recommendations prioritized by impact
3. Report completion with summary
```

## Expected Outcomes

### Individual Findings

**findings-security.md:**
```markdown
# Security Review Findings

## Critical Issues
- [Line 42, auth.ts] SQL injection vulnerability in user lookup query
  - Recommendation: Use parameterized queries
  - Example: `db.query('SELECT * FROM users WHERE id = ?', [userId])`

## High Issues
- [Line 103, api.ts] Missing rate limiting on authentication endpoint
  - Recommendation: Add rate limiter (5 attempts per 15 minutes)

## Medium Issues
- [Line 67, config.ts] API key in environment variable without validation
  - Recommendation: Validate key format at startup
```

**findings-performance.md:**
```markdown
# Performance Review Findings

## Critical Issues
- [Line 215, posts-service.ts] N+1 query loading user data in loop
  - Recommendation: Use JOIN or batch query
  - Impact: 100 posts = 101 queries (should be 1 query)

## High Issues
- [Line 88, search.ts] Full table scan on large table
  - Recommendation: Add index on `search_term` column
```

**findings-tests.md:**
```markdown
# Test Coverage Review Findings

## Critical Issues
- Missing integration tests for payment flow (high-risk code path)
  - Recommendation: Add end-to-end test for checkout → payment → confirmation

## High Issues
- [posts.test.ts] Flaky test using `setTimeout(100)` timing assumption
  - Recommendation: Replace with explicit wait for condition
```

### Synthesized Review

**synthesis-review.md:**
```markdown
# Code Review Summary

## Executive Summary
3 critical issues found (1 security, 1 performance, 1 test coverage).
Recommend addressing critical issues before merge.

## Critical Issues (Must Fix)
1. [Security] SQL injection in auth.ts:42 → Use parameterized queries
2. [Performance] N+1 query in posts-service.ts:215 → Use JOIN
3. [Tests] Missing integration tests for payment flow → Add end-to-end test

## High Priority (Recommend Fix)
4 high-priority issues across security (1), performance (1), tests (2)
[See individual findings files for details]

## Medium Priority (Consider for Follow-up)
6 medium-priority improvements
[See individual findings files]

## Recommendations
1. Fix 3 critical issues before merge
2. Create follow-up tickets for 4 high-priority issues
3. Schedule tech debt sprint for medium-priority improvements
```

## Timing

**Sequential review:** ~45-60 minutes (15-20 min per domain)
**Parallel review:** ~20-25 minutes (all domains simultaneously)

**Speedup:** ~3x faster

## Cost Estimate

**Team:** 1 Opus lead + 3 Sonnet reviewers
**Duration:** ~20 minutes
**Estimated cost:** $12-18

## Variations

### Two-Reviewer Variant
If budget is tight, reduce to 2 reviewers:
- Security + Performance (skip test coverage)
- Security + Tests (skip performance)

Choose based on risk profile of changes.

### Five-Reviewer Deep Dive
For critical production changes, add:
- **Scalability Reviewer:** Load testing, capacity planning
- **Maintainability Reviewer:** Code clarity, documentation, tech debt

## Success Metrics

✅ **Successful if:**
- All 3 reviewers complete within 25 minutes
- Findings are actionable (file + line + recommendation)
- Synthesis prioritizes by severity
- No merge conflicts (reviewers only read, don't edit)

❌ **Red flags:**
- Reviewers editing same files (should be read-only)
- Generic findings without file/line references
- Lead synthesizing before teammates finish
- Findings overlap significantly (suggests unclear boundaries)

## Follow-Up Actions

After review:
1. Address critical issues immediately
2. Create tickets for high-priority issues (link to review findings)
3. Schedule follow-up for medium-priority items
4. Update review checklist based on common findings


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "matthew-a-gordon",
  "slug": "claude-code-teams",
  "displayName": "Claude Code Agent Teams",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771267342264,
    "commit": "https://github.com/openclaw/skills/commit/04a14b1081c5bb3f7f78a8bc761261c52dabb794"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "claude-code-teams",
  "version": "1.0.0",
  "description": "Production skill for orchestrating Claude Code's native agent teams feature",
  "keywords": [
    "openclaw",
    "skill",
    "claude-code",
    "agent-teams",
    "orchestration",
    "coordination",
    "multi-agent"
  ],
  "author": "OpenClaw Community",
  "license": "MIT",
  "openclaw": {
    "skill": true,
    "emoji": "🎭",
    "category": "orchestration",
    "requires": {
      "bins": ["claude"],
      "env": ["CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS"]
    },
    "optional": {
      "bins": ["tmux"]
    }
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/matthew-a-gordon/claude-code-teams"
  },
  "scripts": {
    "validate": "./scripts/validate-setup.sh",
    "monitor": "./scripts/team-monitor.sh",
    "cleanup": "./scripts/team-cleanup.sh"
  },
  "files": [
    "SKILL.md",
    "README.md",
    "templates/",
    "scripts/",
    "references/",
    "examples/",
    "hooks/"
  ]
}
```

### scripts/team-cleanup.sh

```shell
#!/usr/bin/env bash
# team-cleanup.sh - Gracefully shut down Claude Code agent team

set -euo pipefail

echo "🎭 Claude Code Agent Teams - Cleanup"
echo "===================================="
echo ""

# Color codes
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Function to display usage
usage() {
    cat << EOF
Usage: $0 [OPTIONS]

Gracefully shut down Claude Code agent team.

OPTIONS:
    -h, --help     Show this help message
    -f, --force    Force shutdown (skip graceful steps)
    -y, --yes      Skip confirmation prompts

CLEANUP STEPS:
    1. Signal teammates to complete current tasks
    2. Wait for teammates to finish gracefully
    3. Shut down teammates in order
    4. Clean up temporary files
    5. Exit Claude Code session

EXAMPLES:
    $0              # Interactive cleanup with confirmations
    $0 -y           # Automatic cleanup (no prompts)
    $0 --force      # Force shutdown immediately

NOTES:
    - Graceful shutdown preserves teammate state
    - Force shutdown may lose work in progress
    - Use graceful shutdown when possible

EOF
    exit 0
}

# Default settings
FORCE=false
AUTO_YES=false

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -h|--help)
            usage
            ;;
        -f|--force)
            FORCE=true
            shift
            ;;
        -y|--yes)
            AUTO_YES=true
            shift
            ;;
        *)
            echo "Unknown option: $1"
            usage
            ;;
    esac
done

# Function to confirm action
confirm() {
    if [ "$AUTO_YES" = true ]; then
        return 0
    fi
    
    local message="$1"
    echo -ne "${YELLOW}${message} (y/N): ${NC}"
    read -r response
    
    if [[ "$response" =~ ^[Yy]$ ]]; then
        return 0
    else
        return 1
    fi
}

# Function to check Claude Code process
check_claude_process() {
    if pgrep -f "claude.*pty" > /dev/null; then
        return 0
    else
        return 1
    fi
}

# Graceful cleanup
graceful_cleanup() {
    echo "Starting graceful cleanup..."
    echo ""
    
    # Step 1: Check for active Claude Code session
    echo -n "Step 1: Checking for active Claude Code session... "
    if check_claude_process; then
        echo -e "${GREEN}✅ Found${NC}"
    else
        echo -e "${YELLOW}⚠️  No active session${NC}"
        echo ""
        echo "Nothing to clean up."
        exit 0
    fi
    
    # Step 2: Signal teammates to finish
    echo ""
    echo "Step 2: Signaling teammates to complete current tasks..."
    echo "  (In Claude Code, type: 'Please finish your current tasks and report status')"
    echo ""
    
    if ! confirm "Have teammates reported completion?"; then
        echo "Cleanup cancelled. Teammates still working."
        exit 1
    fi
    
    # Step 3: Shut down teammates
    echo ""
    echo "Step 3: Shutting down teammates..."
    echo "  (In Claude Code, type: 'Shutdown all teammates gracefully')"
    echo ""
    
    if ! confirm "Have teammates shut down?"; then
        echo "Cleanup cancelled. Teammates still active."
        exit 1
    fi
    
    # Step 4: Clean up temporary files (placeholder)
    echo ""
    echo "Step 4: Cleaning up temporary files..."
    # This would clean up any temp files created during team operation
    echo -e "${GREEN}✅ Complete${NC}"
    
    # Step 5: Exit Claude Code
    echo ""
    echo "Step 5: Ready to exit Claude Code session"
    echo "  (Type 'exit' in Claude Code to close)"
    echo ""
    
    echo -e "${GREEN}✅ Graceful cleanup complete${NC}"
    echo ""
    echo "Next steps:"
    echo "  1. Review teammate output files"
    echo "  2. Merge changes if ready"
    echo "  3. Update task tracker with completion status"
}

# Force cleanup
force_cleanup() {
    echo -e "${RED}⚠️  Force cleanup mode${NC}"
    echo ""
    echo "This will immediately terminate the Claude Code session."
    echo "Work in progress may be lost."
    echo ""
    
    if ! confirm "Are you sure you want to force shutdown?"; then
        echo "Force cleanup cancelled."
        exit 1
    fi
    
    echo ""
    echo "Terminating Claude Code processes..."
    
    if pkill -f "claude.*pty"; then
        echo -e "${GREEN}✅ Processes terminated${NC}"
    else
        echo -e "${YELLOW}⚠️  No processes found${NC}"
    fi
    
    echo ""
    echo -e "${RED}⚠️  Force cleanup complete${NC}"
    echo "Review any incomplete work before proceeding."
}

# Cleanup checklist
show_checklist() {
    cat << EOF

📋 Post-Cleanup Checklist:
--------------------------
[ ] Review all teammate output files
[ ] Verify task completion (no pending tasks)
[ ] Check for merge conflicts (if multiple files edited)
[ ] Run tests if implementation changes were made
[ ] Update documentation if needed
[ ] Commit and push changes
[ ] Update project tracker (tasks complete)
[ ] Schedule follow-up if needed

EOF
}

# Main execution
main() {
    if [ "$FORCE" = true ]; then
        force_cleanup
    else
        graceful_cleanup
    fi
    
    show_checklist
}

# Trap Ctrl+C for clean exit
trap 'echo ""; echo "Cleanup interrupted."; exit 130' INT

main
```

### scripts/team-monitor.sh

```shell
#!/usr/bin/env bash
# team-monitor.sh - Monitor Claude Code agent team status

set -euo pipefail

echo "🎭 Claude Code Agent Teams - Monitor"
echo "===================================="
echo ""
echo "This script monitors your active Claude Code team."
echo "Press Ctrl+C to exit."
echo ""

# Color codes
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to display usage
usage() {
    cat << EOF
Usage: $0 [OPTIONS]

Monitor Claude Code agent team status.

OPTIONS:
    -h, --help         Show this help message
    -i, --interval N   Update interval in seconds (default: 5)
    -o, --once         Run once and exit (no loop)

EXAMPLES:
    $0                    # Monitor with 5s refresh
    $0 -i 10              # Monitor with 10s refresh
    $0 --once             # Check status once

NOTES:
    - Requires active Claude Code session with agent teams
    - Use Ctrl+T in Claude Code to toggle task list view
    - This script provides external monitoring

EOF
    exit 0
}

# Default settings
INTERVAL=5
ONCE=false

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -h|--help)
            usage
            ;;
        -i|--interval)
            INTERVAL="$2"
            shift 2
            ;;
        -o|--once)
            ONCE=true
            shift
            ;;
        *)
            echo "Unknown option: $1"
            usage
            ;;
    esac
done

# Function to check Claude Code process
check_claude_process() {
    if pgrep -f "claude.*pty" > /dev/null; then
        return 0
    else
        return 1
    fi
}

# Function to monitor (placeholder - actual implementation would parse Claude Code state)
monitor_team() {
    local timestamp=$(date '+%H:%M:%S')
    
    echo -e "${BLUE}[$timestamp] Team Status${NC}"
    echo "----------------------------------------"
    
    # Check if Claude Code is running
    if ! check_claude_process; then
        echo -e "${RED}❌ No Claude Code process detected${NC}"
        echo ""
        echo "Start Claude Code with: claude --pty"
        return 1
    fi
    
    echo -e "${GREEN}✅ Claude Code process running${NC}"
    echo ""
    
    # NOTE: This is a placeholder. Actual implementation would:
    # 1. Check Claude Code session directory for task list state
    # 2. Parse teammate status files
    # 3. Read message queue
    # 4. Display structured output
    
    echo "📋 Task List:"
    echo "  (Use Ctrl+T in Claude Code to view full task list)"
    echo ""
    
    echo "👥 Active Teammates:"
    echo "  (Teammate status appears in Claude Code session)"
    echo ""
    
    echo "💬 Recent Messages:"
    echo "  (Inter-agent messages visible in Claude Code)"
    echo ""
    
    echo "ℹ️  Tip: For real-time monitoring, use Ctrl+T in Claude Code"
    echo "         to toggle task list and teammate status view."
    echo ""
    
    return 0
}

# Main monitoring loop
main() {
    if [ "$ONCE" = true ]; then
        monitor_team
        exit $?
    fi
    
    echo "Monitoring every ${INTERVAL}s (press Ctrl+C to exit)"
    echo ""
    
    while true; do
        clear
        monitor_team
        
        if [ $? -ne 0 ]; then
            echo "Retrying in ${INTERVAL}s..."
        fi
        
        sleep "$INTERVAL"
    done
}

# Trap Ctrl+C for clean exit
trap 'echo ""; echo "Monitoring stopped."; exit 0' INT

main
```

### scripts/validate-setup.sh

```shell
#!/usr/bin/env bash
# validate-setup.sh - Check prerequisites for Claude Code agent teams

set -euo pipefail

echo "🎭 Claude Code Agent Teams - Setup Validation"
echo "=============================================="
echo ""

FAILED=0

# Check 1: CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS environment variable
echo -n "✓ Checking CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS... "
if [ "${CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS:-}" = "1" ] || [ "${CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS:-}" = "true" ]; then
    echo "✅ Enabled"
else
    echo "❌ NOT SET"
    echo "  Fix: export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1"
    echo "  Or add to ~/.claude/settings.json:"
    echo '  {"env": {"CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"}}'
    FAILED=1
fi

# Check 2: claude CLI available
echo -n "✓ Checking claude CLI... "
if command -v claude &> /dev/null; then
    CLAUDE_VERSION=$(claude --version 2>&1 || echo "unknown")
    echo "✅ Found ($CLAUDE_VERSION)"
else
    echo "❌ NOT FOUND"
    echo "  Fix: Install Claude Code from https://github.com/anthropics/claude-code"
    FAILED=1
fi

# Check 3: tmux (optional, but recommended for split-pane display)
echo -n "✓ Checking tmux (optional)... "
if command -v tmux &> /dev/null; then
    TMUX_VERSION=$(tmux -V)
    echo "✅ Found ($TMUX_VERSION)"
else
    echo "⚠️  NOT FOUND (optional)"
    echo "  Note: tmux enables split-pane display mode for teams"
    echo "  Install: brew install tmux (macOS) or apt install tmux (Ubuntu)"
fi

# Check 4: PTY support (verify terminal is interactive)
echo -n "✓ Checking PTY support... "
if [ -t 0 ]; then
    echo "✅ Terminal is interactive"
else
    echo "⚠️  Non-interactive terminal"
    echo "  Note: Agent teams require interactive PTY mode"
fi

echo ""
echo "=============================================="

if [ $FAILED -eq 0 ]; then
    echo "✅ Setup validation PASSED"
    echo ""
    echo "Next steps:"
    echo "  1. Choose a template: cd templates/ && ls"
    echo "  2. Start Claude Code: claude --pty"
    echo "  3. Paste spawn prompt from template"
    echo "  4. Monitor progress: ./scripts/team-monitor.sh (in separate terminal)"
    exit 0
else
    echo "❌ Setup validation FAILED"
    echo ""
    echo "Fix the issues above, then re-run: ./scripts/validate-setup.sh"
    exit 1
fi
```

