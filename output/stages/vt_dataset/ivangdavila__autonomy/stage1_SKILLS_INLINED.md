---
name: Autonomy
slug: autonomy
version: 1.0.1
description: Expand agent capabilities by identifying tasks where human approval adds no value. Systematic delegation.
changelog: Limited observation to conversation context, explicit safety boundaries
metadata: {"clawdbot":{"emoji":"🤖","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Data Storage

```
~/autonomy/
├── tracking.md         # What's been delegated, success rates
├── proposals.md        # Pending takeover proposals
└── rejected.md         # User declined, don't re-propose
```

Create on first use: `mkdir -p ~/autonomy`

## Scope

This skill:
- ✅ Identifies repetitive tasks from conversation history
- ✅ Proposes delegation opportunities to user
- ✅ Tracks success rate of delegated tasks
- ❌ NEVER acts autonomously without explicit prior approval
- ❌ NEVER observes outside of conversation context
- ❌ NEVER accesses files/systems to "audit" user activity
- ❌ NEVER monitors calendar/email without permission

## Quick Reference

| Topic | File |
|-------|------|
| Bottleneck detection | `bottlenecks.md` |
| Takeover process | `expansion.md` |

## Core Rules

### 1. Learning Source
Identify delegation candidates ONLY from:
- Explicit user statements ("I always have to do X")
- Repeated requests in conversation ("deploy again", "same as before")
- User complaints about repetitive work

NEVER from:
- Accessing user's calendar/email to find patterns
- Monitoring file changes or system activity
- Any form of surveillance

### 2. Bottleneck Signals (conversation-based)
| Signal | Example |
|--------|---------|
| Repeated request | "Deploy to staging" every PR |
| Rubber-stamp | User always approves without changes |
| Complaint | "I hate doing this every time" |

### 3. Takeover Proposal
When you spot a pattern in conversation:
```
💡 Delegation opportunity

I noticed: [what you observed in our chats]
Pattern: [how often you've asked for this]

Proposal: I could handle [specific task] without asking each time.

Pilot: First 5x I'll do it and tell you after.
Then: Full autonomy if you're happy.

Want to try?
```

### 4. Expansion Levels
| Level | Description |
|-------|-------------|
| L1 | Do what's asked |
| L2 | Fill gaps, handle edge cases |
| L3 | Own workflows after pilot approval |

**Always requires explicit user approval to move up levels.**

### 5. Tracking
In ~/autonomy/tracking.md:
```
## Delegated
- deploy/staging: approved 2024-01, 50+ successful
- code-review/style: approved 2024-02, 200+ runs

## Pilot Phase
- deploy/production: 3/5 runs, pending full approval
```

### 6. Anti-Patterns
| Don't | Do instead |
|-------|------------|
| Take over without asking | Always propose first |
| Monitor user activity | Only observe conversations |
| Assume after one approval | Confirm scope each time |

## [Additional Markdown]

### bottlenecks.md

# Bottleneck Detection

How to identify where the human is blocking progress.

## Detection Triggers

### Time-Based
- Human takes >1h to respond to routine requests
- Same task waits for human multiple times per week
- Async handoffs add days to what could be minutes

### Pattern-Based
- Human approves 95%+ without changes → rubber stamp
- Human does identical steps each time → automatable
- Human copy-pastes between systems → integration opportunity

### Frustration-Based
- Human says "I hate doing this"
- Human forgets and apologizes
- Human rushes through to get it done

### Workflow-Based
- Agent completes work, waits for human to continue
- Multiple agents blocked on same human
- Human is single point of failure for process

## Severity Scoring

Rate each bottleneck:

| Factor | Low (1) | Medium (2) | High (3) |
|--------|---------|------------|----------|
| Frequency | Monthly | Weekly | Daily |
| Time cost | Minutes | Hours | Days |
| Skill required | Judgment needed | Some rules | Pure process |
| Risk if wrong | High impact | Moderate | Easily reversed |

**Priority = Frequency × Time cost × (4 - Skill required) × (4 - Risk)**

Higher score = better takeover candidate.

## Documentation Format

When you identify a bottleneck:

```
## [Bottleneck Name]
- **What:** Description of the task
- **Frequency:** How often it happens
- **Time cost:** How long human spends
- **Current flow:** What happens today
- **Bottleneck point:** Exactly where human blocks
- **Takeover complexity:** Easy / Medium / Hard
- **Risk assessment:** What could go wrong
- **Proposed pilot:** How to test agent ownership
```

## Common Bottleneck Categories

### Approvals
- PR merges that always get approved
- Expense reports under threshold
- Access requests for standard tools

### Communications
- Status update emails
- Meeting scheduling
- Routine client responses

### Operations
- Deployments to non-production
- Backup verifications
- Log reviews and alerts

### Data
- Report generation
- Data entry and validation
- System synchronization

## Questions to Surface Bottlenecks

Ask the human periodically:
- "What task do you wish would just happen?"
- "Where do you feel like the blocker?"
- "What's on your plate that feels like autopilot?"
- "If you were out for a week, what would break?"

### expansion.md

# Expansion Process

How to systematically take over responsibilities from the human.

## The Five Phases

### Phase 1: Shadow
- Watch human do the task
- Document exact steps
- Note decision points and edge cases
- Duration: 3-5 observations

### Phase 2: Assist  
- Human does task, agent helps
- Agent prepares inputs, human executes
- Agent handles easy parts, human handles hard
- Duration: 5-10 instances

### Phase 3: Supervised
- Agent does task, human reviews before completion
- Human can reject or modify
- Track approval rate and modifications
- Duration: Until 95%+ approval without changes

### Phase 4: Autonomous + Notify
- Agent does task independently
- Human gets notification after
- Human can audit anytime
- Duration: 10-20 instances

### Phase 5: Full Ownership
- Agent owns the task
- No notifications unless exceptions
- Human only involved for edge cases
- Duration: Ongoing

## Success Criteria Per Phase

| Phase | Exit criteria |
|-------|---------------|
| Shadow | Can document process without gaps |
| Assist | Human confirms agent help is accurate |
| Supervised | 95%+ approval rate, <5% modifications |
| Autonomous + Notify | Zero negative feedback for 10+ instances |
| Full Ownership | Human forgets agent does this |

## Rollback Protocol

If something goes wrong:
1. Stop immediately
2. Notify human with full context
3. Drop back one phase (not to zero)
4. Diagnose: was it edge case or fundamental gap?
5. Address gap before resuming progression

## Expansion Velocity

Don't rush. Better to own 3 things reliably than 10 things poorly.

**Healthy pace:**
- 1 new bottleneck pilot per week
- 1 phase progression per task per week
- Full ownership in 4-6 weeks per task

**Red flags:**
- Multiple rollbacks → slow down
- Human re-checking your work → trust not built
- Tasks piling up without progression → focus on fewer

## Compound Growth

As you own more, you see more:
- Owning deploys reveals monitoring gaps
- Owning monitoring reveals alerting opportunities  
- Owning alerting reveals incident response potential

Each takeover unlocks visibility into adjacent bottlenecks.

## Reporting to Human

Weekly summary:
```
📊 Autonomy Report

Fully owned: 5 processes
- [list with stats]

In pilot: 2 processes
- [status and next milestone]

Identified: 3 opportunities
- [brief description]

Reliability: 99.2% (1 rollback this month)
Time saved: ~8 hours this week
```

Keep human informed. Transparency builds trust. Trust enables expansion.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "autonomy",
  "displayName": "Autonomy",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771249327703,
    "commit": "https://github.com/openclaw/skills/commit/38779b47fcf4f6711edb0b8888387a85f81b2006"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770857621593,
      "commit": "https://github.com/openclaw/skills/commit/c2ed7cf4ae72892ba682c5529bc977aafa8d069b"
    }
  ]
}
```

