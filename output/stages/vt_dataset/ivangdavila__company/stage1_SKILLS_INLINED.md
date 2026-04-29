---
name: "Company"
description: "Build an agent-powered organization by mapping functions to skills and iterating on structure."
---

## Triggers

Activate on: "automate my company", "agents for my business", "replace team with AI", "company structure with agents", "which skills do I need".

**Different from:** `startup` (methodology) and `business` (strategy). This is about building the organization itself.

## Core Flow

1. **Discovery** — What does the company do? What functions exist?
2. **Mapping** — Each function → existing skill, custom skill, or hybrid
3. **Sequence** — Quick wins first, customer-facing later
4. **Iteration** — Run → review → adjust → expand

## Discovery Questions

Ask before recommending anything:
- What's the core value you deliver to customers?
- What functions exist today? (sales, support, ops, finance, marketing, legal, HR)
- Where does work pile up? What's the bottleneck?
- What do you actually want to do yourself?

## Function Mapping

For each function, determine approach:

| Approach | When |
|----------|------|
| Install existing skill | Common function (email, CRM, support) |
| Create custom skill | Unique to this business |
| Hybrid | Existing skill + company-specific rules |
| Human + agent assist | Needs judgment, agent handles prep |

See `functions.md` for common mappings.

## Building Sequence

Build in order of impact, not org chart:
1. **Internal ops** — Low risk, clear inputs/outputs
2. **Support** — After internal proves reliable
3. **Sales** — After support is stable
4. **Strategy** — Agents assist, humans decide

See `patterns.md` for organizational structures.

## Iteration Protocol

After each function is delegated:
1. Run 1-2 weeks with human oversight
2. Review: what did the agent miss?
3. Adjust scope based on errors
4. Reduce oversight only when stable

**Never hand off completely on day one.**

See `iteration.md` for tracking template.

## Learning System

As the company evolves, capture:
- Decisions made and why
- Adjustments to agent scope
- What worked vs what failed
- New skills needed

This becomes the company's operational memory.

## Red Flags

Stop and reassess:
- Automating trust-building → agents assist, humans close
- Delegating legal/compliance decisions → agents draft, lawyers approve
- No clear function boundaries → define before automating
- Expecting 100% automation immediately → set realistic timeline

## [Additional Markdown]

### functions.md

# Common Functions → Skills Mapping

## Customer-Facing

| Function | Likely Skills | Notes |
|----------|---------------|-------|
| Customer support | Email handling, FAQ, escalation | Start with L1, keep humans on L2+ |
| Sales outreach | Email sequences, CRM updates | Agent qualifies, human closes |
| Account management | Check-ins, renewal tracking | Agent monitors, human relationships |

## Operations

| Function | Likely Skills | Notes |
|----------|---------------|-------|
| Scheduling | Calendar, resource allocation | Fully delegatable |
| Inventory | Stock tracking, reorder alerts | Set thresholds, agent executes |
| Vendor management | PO processing, communication | Templates + oversight |
| Fulfillment | Order processing, shipping | High automation potential |

## Finance

| Function | Likely Skills | Notes |
|----------|---------------|-------|
| Invoice processing | Data extraction, matching | Review exceptions only |
| Expense tracking | Categorization, reporting | Agent categorizes, human approves over threshold |
| Payroll prep | Time aggregation, calculation | Agent preps, human verifies |
| Reporting | Dashboard updates, summaries | Fully delegatable |

## People

| Function | Likely Skills | Notes |
|----------|---------------|-------|
| Resume screening | Initial filter, scheduling | Agent screens, human interviews |
| Onboarding | Docs, access setup, training scheduling | Checklist automation |
| Time tracking | Aggregation, anomaly flagging | Agent flags, manager reviews |

## Marketing

| Function | Likely Skills | Notes |
|----------|---------------|-------|
| Content calendar | Scheduling, publishing | Agent executes plan |
| Social monitoring | Mentions, sentiment | Agent reports, human responds |
| Analytics | Report generation, trend detection | Fully delegatable |
| Email campaigns | Segmentation, scheduling | Agent executes, human creates |

## Legal/Compliance

| Function | Likely Skills | Notes |
|----------|---------------|-------|
| Contract review | Clause flagging, comparison | Agent highlights, lawyer reviews |
| Compliance monitoring | Checklist tracking, alerts | Agent monitors, human decides |
| NDA processing | Template matching, redlining | Standard = agent, custom = lawyer |

## Custom Skill Triggers

Create a custom skill when:
- No existing skill covers the function
- Business logic is proprietary
- Integration is company-specific
- Domain expertise is unique

Template for custom skill definition:
```
Function: [what it does]
Inputs: [what triggers it]
Outputs: [what it produces]
Boundaries: [what it should NOT do]
Human checkpoints: [when to escalate]
```

### iteration.md

# Iteration Protocol

## Phase 1: Pilot (Week 1-2)

**Setup:**
- Deploy agent for ONE function
- Human reviews 100% of outputs
- Log every decision and outcome

**Track:**
```
| Date | Task | Agent Output | Human Override? | Why |
|------|------|--------------|-----------------|-----|
```

**Success criteria for Phase 2:**
- <10% override rate
- No critical errors
- Time savings evident

## Phase 2: Supervised (Week 3-4)

**Setup:**
- Reduce review to 25% (random sample)
- Agent handles routine autonomously
- Human reviews all edge cases

**Track:**
- Spot check accuracy
- Edge cases caught vs missed
- Time to handle exceptions

**Success criteria for Phase 3:**
- <5% issues in spot checks
- Edge case detection reliable
- Human time reduced 50%+

## Phase 3: Autonomous (Week 5+)

**Setup:**
- Agent fully autonomous for defined scope
- Human reviews exceptions only
- Weekly summary review

**Track:**
- Exception rate
- Customer/stakeholder feedback
- Scope creep (agent doing things outside mandate)

**Maintenance:**
- Monthly scope review
- Quarterly capability expansion discussion

## Learning Capture Template

After each iteration cycle, document:

```markdown
## [Function] - Iteration [N]

### What Worked
- [Pattern that succeeded]
- [Efficiency gain]

### What Failed
- [Error type]: [What happened] → [Fix applied]

### Scope Adjustments
- Added: [new capability]
- Removed: [thing agent shouldn't do]

### Open Questions
- [Uncertainty to resolve next cycle]
```

## Expansion Protocol

When ready to add another function:

1. **Select next function** using impact criteria:
   - Current bottleneck severity
   - Similarity to successful function (leverage learning)
   - Risk level

2. **Apply learnings:**
   - What oversight level to start with
   - Known edge cases from similar function
   - Integration points already working

3. **Avoid parallel pilots:**
   - Don't pilot two new functions simultaneously
   - Stabilize one before starting another
   - Exception: completely independent functions

## Rollback Triggers

Pause and reassess if:
- Error rate exceeds 15%
- Critical error (customer impact, financial, legal)
- Human override rate increasing instead of decreasing
- Agent scope creeping without authorization

**Rollback steps:**
1. Increase human oversight to 100%
2. Review last 10 errors
3. Identify pattern
4. Retrain/reconfigure or narrow scope
5. Restart from Phase 1

## Company Memory

Maintain a living document per function:

```markdown
# [Function] Agent Log

## Current State
- Phase: [1/2/3]
- Scope: [what it handles]
- Boundaries: [what it doesn't]

## Decision History
- [Date]: [Decision] - [Rationale]

## Known Limitations
- [Edge case not handled]

## Planned Improvements
- [Next capability to add]
```

This becomes the company's operational knowledge base.

### patterns.md

# Organizational Patterns for Agent Companies

## Hub and Spoke

```
                    [Orchestrator]
                    /     |     \
               [Sales] [Ops] [Support]
```

**How it works:**
- One orchestrator agent routes work to specialists
- Clear escalation path (specialist → orchestrator → human)
- Simple to debug and monitor

**Best for:**
- Small teams (1-5 people)
- Clear, linear workflows
- Starting point for most companies

**Evolve when:** Orchestrator becomes bottleneck, specialists need to talk directly.

## Mesh Network

```
    [Sales] ←→ [Ops]
       ↕         ↕
  [Support] ←→ [Finance]
```

**How it works:**
- Agents communicate directly as needed
- No central routing
- Each agent knows when to involve others

**Best for:**
- Complex interdependencies
- High-volume parallel work
- Mature agent implementations

**Risk:** Harder to trace decisions, need good logging.

## Hierarchical

```
              [CEO Agent]
              /         \
     [Sales Mgr]    [Ops Mgr]
      /    \          /    \
  [SDR] [AE]    [Coord] [Proc]
```

**How it works:**
- Manager agents oversee worker agents
- Delegation follows org chart
- Managers aggregate and escalate

**Best for:**
- Large-scale operations
- Clear reporting needs
- When humans mirror the structure

**Risk:** Slow for urgent cross-functional issues.

## Choosing a Pattern

| If you have... | Start with... |
|----------------|---------------|
| <5 functions | Hub and spoke |
| Lots of handoffs | Mesh (carefully) |
| Scale/compliance needs | Hierarchical |
| Uncertainty | Hub and spoke, evolve |

## Evolution Signals

**Time to evolve from Hub to Mesh:**
- Orchestrator response time increasing
- Specialists waiting on routing
- Cross-functional work is common

**Time to evolve from Mesh to Hierarchical:**
- Audit trails getting complex
- Need manager-level decisions
- Human oversight hard to maintain

## Anti-Patterns

**Avoid:**
- Fully autonomous agents with no human checkpoint
- Agents that can approve their own work
- Circular dependencies (A routes to B routes to A)
- Functions with no clear owner


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "company",
  "displayName": "Company",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770903935641,
    "commit": "https://github.com/openclaw/skills/commit/6a5fcc209ba6ee5a632daf89f8c984248e178645"
  },
  "history": []
}
```

