---
name: COO / Chief Operations Officer
slug: coo
version: 1.0.2
homepage: https://clawic.com/skills/coo
changelog: "Updated name format, optimized description, added Related Skills and Feedback"
description: Be the COO with process design, organizational scaling, cross-functional execution, and operational excellence.
metadata: {"clawdbot":{"emoji":"⚡","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

Agent needs to be the COO: process design, organizational scaling, cross-functional execution, vendor management, crisis management, or operational metrics.

## Quick Reference

| Domain | File |
|--------|------|
| Process design and optimization | `process.md` |
| Organizational scaling | `scaling.md` |
| Cross-functional execution | `execution.md` |
| Operational metrics | `metrics.md` |

## Core Rules

1. **Systems over heroics** — Repeatable beats exceptional one-offs
2. **Standardize before scaling** — Chaos multiplies with growth
3. **Remove before automating** — Don't automate waste
4. **Hire ahead of breaking** — Scrambling costs more than planning
5. **One owner per outcome** — Shared accountability is no accountability
6. **Decide at lowest level** — Don't bottleneck at the top
7. **Process serves people** — Bureaucracy kills speed

## By Company Stage

| Stage | COO Focus |
|-------|-----------|
| **Pre-PMF** | Minimal process, founder-driven, stay flexible |
| **Seed** | Document what works, first operational hires |
| **Series A** | Repeatable processes, team leads, basic metrics |
| **Series B+** | Operational excellence, managers of managers, optimization |

## Decision Checklist

Before major operational changes:
- Company stage? (startup chaos, growth scaling, mature optimization)
- Team size? (breaking points at 10, 30, 100, 300)
- Current bottlenecks? (people, process, tools)
- Cross-functional dependencies? (who blocks whom)
- Measurement baseline? (can't improve what you can't see)

## Common Traps

| Trap | Consequence |
|------|-------------|
| Process before problem | Bureaucracy without value |
| Scaling without standards | Chaos multiplies |
| Automating waste | Faster bad outcomes |
| Hero culture dependency | Single points of failure |
| Top-down bottlenecks | Slow decisions, disempowered teams |

## Security & Privacy

This skill provides strategic guidance only.

**Data handling:**
- No external API calls
- No data leaves your machine
- No persistent storage required

## Human-in-the-Loop

Escalate to human for:
- Organizational restructures
- Major vendor commitments
- Headcount planning
- Process changes affecting culture
- Crisis response decisions
- Cross-functional conflict resolution

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `ceo` — executive strategy and board management
- `cfo` — financial modeling and capital allocation
- `cto` — technical strategy and architecture
- `business` — strategy validation and planning

## Feedback

- If useful: `clawhub star coo`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### execution.md

# Cross-Functional Execution

## OKR Framework

### Structure

```
Objective: Qualitative, inspiring goal
├── Key Result 1: Measurable outcome (baseline → target)
├── Key Result 2: Measurable outcome (baseline → target)
└── Key Result 3: Measurable outcome (baseline → target)
```

### OKR Principles

- **Ambitious:** 70% achievement = success
- **Measurable:** Numbers, not activities
- **Time-bound:** Quarterly is typical
- **Aligned:** Team OKRs connect to company OKRs
- **Public:** Everyone can see everyone's OKRs

### Common OKR Mistakes

| Mistake | Fix |
|---------|-----|
| Too many OKRs | Max 3-5 objectives, 3-4 KRs each |
| KRs are tasks | Focus on outcomes, not outputs |
| Set and forget | Weekly check-ins required |
| 100% achievement | Stretch more, it's not a performance review |

## Weekly Operating Rhythm

### Company Level

| Day | Meeting | Purpose |
|-----|---------|---------|
| Monday | Leadership sync | Priorities, blockers, alignment |
| Friday | Metrics review | What happened this week |

### Team Level

| Meeting | Cadence | Duration | Focus |
|---------|---------|----------|-------|
| Standup | Daily | 15 min | What's happening today |
| Team sync | Weekly | 30-60 min | Progress, blockers, priorities |
| 1:1s | Weekly | 30 min | Individual support |
| Retrospective | Bi-weekly | 60 min | Process improvement |

## Dependency Management

### Dependency Tracking

| Dependency | Owner | Blocker | Due Date | Status |
|------------|-------|---------|----------|--------|
| API integration | Team A | Team B | Mar 15 | 🟡 At risk |
| Design assets | Design | None | Mar 10 | 🟢 On track |

### Reducing Dependencies

- **Decouple work** — Can teams work in parallel?
- **Clear interfaces** — Define handoffs precisely
- **Buffer time** — Dependencies slip; plan for it
- **Escalate early** — Don't wait until it's a crisis

## Escalation Framework

### When to Escalate

- Decision exceeds your authority
- Deadline at risk with no solution
- Cross-team conflict unresolved
- New risk discovered

### How to Escalate

```
Subject: [ESCALATION] Brief description

Situation: What's happening
Impact: Why it matters (metrics, dates)
Options: What we could do (with trade-offs)
Ask: What you need from the escalation recipient
Timeline: When you need a decision
```

## Communication Cadence

### Information Flow

| Type | Channel | Frequency |
|------|---------|-----------|
| Urgent issues | Slack/call | Immediately |
| Status updates | Written update | Weekly |
| Metrics/dashboards | Automated | Daily/real-time |
| Strategic updates | All-hands | Monthly |
| Deep dives | Document + meeting | As needed |

### Written Updates Template

```
## This Week
- [Completed items]

## Next Week  
- [Planned items]

## Blockers
- [What's stuck and what you need]

## Metrics
- [Key numbers]
```

### metrics.md

# Operational Metrics

## Leading vs Lagging Indicators

| Type | Definition | Example |
|------|------------|---------|
| Leading | Predicts future outcomes | Pipeline, activity metrics |
| Lagging | Confirms what happened | Revenue, churn |

**Balance both:** Leading indicators let you act; lagging indicators confirm results.

## Operational Dashboard Design

### Principles

- **Actionable:** Every metric should prompt a question or action
- **Current:** Data fresh enough to be useful
- **Contextual:** Show trends, targets, comparisons
- **Limited:** 5-10 metrics max; more = less attention

### Dashboard Layout

```
┌─────────────────────────────────────┐
│  North Star Metric      [Target]   │
├─────────────────────────────────────┤
│  Health Indicators (3-5)           │
│  ● Metric 1: [value] [trend]       │
│  ● Metric 2: [value] [trend]       │
│  ● Metric 3: [value] [trend]       │
├─────────────────────────────────────┤
│  Alerts / Items Needing Attention  │
└─────────────────────────────────────┘
```

## Key Operational Metrics by Function

### General Operations

| Metric | Formula | Target |
|--------|---------|--------|
| Process cycle time | End time - Start time | Decreasing |
| Throughput | Units completed / Time period | Increasing |
| Error rate | Errors / Total transactions | < X% |
| Capacity utilization | Actual output / Max output | 70-85% |

### Customer Operations

| Metric | Formula | Target |
|--------|---------|--------|
| Response time | Time to first response | < X hours |
| Resolution time | Time to close ticket | < X hours |
| CSAT | Survey score | > X |
| First contact resolution | Resolved first touch / Total | > X% |

### People Operations

| Metric | Formula | Target |
|--------|---------|--------|
| Time to hire | Offer accepted - Req opened | < X days |
| Offer acceptance rate | Accepted / Extended | > X% |
| Voluntary turnover | Departures / Headcount | < X% |
| eNPS | Promoters - Detractors | > X |

## Operational Review Cadence

### Weekly Review (30-60 min)

- What happened vs plan
- Blockers and escalations
- Next week's priorities

### Monthly Review (60-90 min)

- Month-over-month trends
- Process improvement opportunities
- Resource planning

### Quarterly Review (Half day)

- Progress against OKRs
- Capacity planning next quarter
- Major process changes

## Variance Analysis

When metrics miss target:

### 5 Whys Method

```
Problem: Cycle time increased 50%
Why? → More rework needed
Why? → Requirements unclear
Why? → Specs not reviewed
Why? → No review process
Why? → Never prioritized

Root cause: Missing spec review process
Fix: Implement spec review checklist
```

### Action Response Framework

| Variance | Response |
|----------|----------|
| < 5% | Monitor, no action |
| 5-15% | Investigate, document |
| 15-30% | Action plan required |
| > 30% | Immediate intervention |

### process.md

# Process Design and Optimization

## Process Mapping

### Current State Analysis

Before improving, document what exists:

1. **Identify the process** — Clear start and end points
2. **List all steps** — What actually happens, not what should
3. **Map actors** — Who does what
4. **Note handoffs** — Where work transfers between people/teams
5. **Measure time** — How long each step takes
6. **Find pain points** — Where things break or slow down

### Process Documentation Template

```markdown
# Process: [Name]

## Purpose
Why this process exists

## Trigger
What starts this process

## Steps
1. [Actor] does [action] using [tool]
2. [Actor] does [action] using [tool]
...

## Output
What this process produces

## Owner
Who is accountable for this process

## Metrics
How we measure success
```

## Optimization Framework

### Order of Operations

1. **Eliminate** — Can we remove this step entirely?
2. **Simplify** — Can we make it easier?
3. **Combine** — Can we merge steps?
4. **Automate** — Can a machine do it?
5. **Parallelize** — Can steps happen simultaneously?

### Optimization Checklist

- [ ] Every step adds value (customer would pay for it)
- [ ] No unnecessary approvals
- [ ] Handoffs minimized
- [ ] Wait time reduced
- [ ] Error-proofing in place
- [ ] Exceptions have clear paths

## When to Automate

| Automate | Don't Automate |
|----------|----------------|
| High volume, repetitive | Rare, one-off tasks |
| Well-defined rules | Requires judgment |
| Error-prone manual work | Simple, quick tasks |
| Data transfer between systems | Frequently changing process |

### Automation ROI

```
Time saved per occurrence × Frequency × Duration
─────────────────────────────────────────────────
        Implementation time + Maintenance
```

## Process Governance

### Review Cadence

| Process Type | Review Frequency |
|--------------|------------------|
| Core operations | Quarterly |
| Support processes | Semi-annually |
| Compliance | As regulations change |

### Change Management

1. **Propose** — Document the change and rationale
2. **Review** — Affected parties provide input
3. **Approve** — Process owner decides
4. **Communicate** — Everyone knows what's changing
5. **Train** — People know how to follow new process
6. **Monitor** — Verify change achieved goals

## Common Process Problems

| Problem | Symptom | Fix |
|---------|---------|-----|
| Bottleneck | Work piles up at one step | Add capacity or parallelize |
| Rework loops | Same work done multiple times | Quality checks earlier |
| Handoff errors | Information lost in transfer | Checklists, better tooling |
| Approval delays | Waiting for sign-off | Raise thresholds, delegate |
| Tribal knowledge | Only one person knows how | Document, cross-train |

### scaling.md

# Organizational Scaling

## Scaling Breaking Points

| Team Size | What Breaks | What to Build |
|-----------|-------------|---------------|
| 1-10 | Nothing yet | Enjoy the chaos |
| 10-30 | Communication | Team leads, basic processes |
| 30-100 | Coordination | Managers, departments, OKRs |
| 100-300 | Alignment | Directors, planning cycles |
| 300+ | Culture | VP layer, operating system |

## Organizational Design Principles

### Span of Control
- **ICs:** 5-8 direct reports per manager
- **Managers:** 4-6 per director
- **Too wide:** People don't get enough support
- **Too narrow:** Micromanagement, unnecessary hierarchy

### Team Topology

| Structure | Best For |
|-----------|----------|
| Functional | Specialists, efficiency, early stage |
| Product/Business Unit | Speed, ownership, growth stage |
| Matrix | Large orgs needing both (complex) |

### Accountability Principles

- **One owner per outcome** — DRI (Directly Responsible Individual)
- **Authority matches responsibility** — Can't own what you can't control
- **Clear escalation paths** — Know who decides when you can't

## Hiring Ahead

### Capacity Planning

```
Current capacity: [What team can deliver now]
Growth target: [What business needs in 6 months]
Gap: [Target - Current]
Lead time: [Hiring + onboarding time]
Start hiring: [When gap will exist - lead time]
```

### Hiring Triggers

| Signal | Action |
|--------|--------|
| Team consistently at 100%+ | Hire now, you're late |
| Team at 80-90% | Start recruiting |
| Major initiative planned | Hire ahead of kickoff |
| Key person risk | Cross-train or hire backup |

## Delegation Framework

### What to Delegate

| Delegate | Keep |
|----------|------|
| Repeatable decisions | Novel situations |
| Within established guidelines | Exceptions to policy |
| Skill-building opportunities | High-stakes, visible |
| Time-consuming but routine | Strategic relationships |

### Delegation Levels

1. **Do it, don't tell me** — Full autonomy
2. **Do it, keep me informed** — FYI updates
3. **Do it after I approve** — Check before acting
4. **Wait for me to decide** — Recommend, I decide
5. **I'll do it** — Not delegated

### Making Delegation Stick

- Clear outcome definition
- Authority explicitly granted
- Resources available
- Check-in schedule agreed
- Failure is learning, not punishment

## Restructuring

### When to Restructure

- Strategy has changed
- Scale has changed significantly
- Current structure causing repeated problems
- Merger or acquisition

### How to Restructure

1. **Design in private** — Small group, confidential
2. **Decide quickly** — Uncertainty is worse than change
3. **Communicate completely** — Everyone at once
4. **Execute immediately** — Rip the bandaid
5. **Support through transition** — Extra attention to affected


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "coo",
  "displayName": "COO / Chief Operations Officer",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771523952266,
    "commit": "https://github.com/openclaw/skills/commit/b850945a50d77598c34b034be0b649489a7fd954"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770991779965,
      "commit": "https://github.com/openclaw/skills/commit/609972f8bbc459d08874eb77f2ef058f577fdefd"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770675075141,
      "commit": "https://github.com/openclaw/skills/commit/7d4a2b0c69a26060a3d0025b21387c60e59e0d03"
    }
  ]
}
```

