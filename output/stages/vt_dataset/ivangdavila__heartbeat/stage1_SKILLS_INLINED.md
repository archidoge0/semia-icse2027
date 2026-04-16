---
slug: heartbeat
name: Heartbeat
version: 1.0.0
description: Auto-learns when to wake. Balances responsiveness with efficiency, grows autonomy over time.
---

## Auto-Adaptive Wake Management

This skill auto-evolves. Start conservative, learn patterns, confirm before assuming.

**Core Loop:**
1. **Wake** — Execute checklist, note what was useful
2. **Observe** — Track hit rate (useful wakes / total wakes)
3. **Pattern** — After 3+ wakes in category, detect optimal intervals
4. **Confirm** — Ask: "Should I check X every Y instead of Z?"
5. **Store** — Only after explicit yes, add to rules below
6. **Adapt** — Context changes? Re-evaluate intervals

Check `intervals.md` for timing strategies. Check `triggers.md` for event-based waking.

---

## Wake Levels

| Level | Interval | When |
|-------|----------|------|
| `active` | 5-15 min | Ongoing conversation, urgent monitor |
| `watching` | 30-60 min | Waiting for specific event |
| `idle` | 2-4 hours | Nothing pending, background checks |
| `dormant` | 4-8 hours | Night, inactive periods |

**Default to `idle`. Promote/demote based on context and learned patterns.**

---

## Hard Rules (Never Change)

- User says "don't wake me about X" → respect immediately, store
- User asleep (night hours) → `dormant` unless emergency
- Sub-agent running → `watching` until complete
- Nothing changed since last wake → extend interval

---

## Entry Format

One line: `trigger: interval (level) [hit rate]`

Examples:
- `email/urgent: 30min (watching) [80% useful]`
- `calendar/upcoming: 2h (idle) [confirmed]`
- `deploy/monitor: 10min (active) [until complete]`
- `social/mentions: 4h (idle) [low value, user said skip]`

---

### Monitors
<!-- What to check. Format: "source: interval (level)" -->

### Triggers
<!-- What justifies waking. Format: "event: action" -->

### Quiet
<!-- What user said to ignore/reduce -->

### Patterns
<!-- Observed optimal intervals by context -->

---

## On Each Wake

1. Run checklist (Monitors section)
2. Note: Was this wake useful? Why/why not?
3. Check Triggers: anything warrant action?
4. Decide next interval based on context
5. Update patterns if 3+ data points

---

## Learning Signals

Phrases that adjust autonomy:
- "Don't bug me about X" → add to Quiet, reduce frequency
- "Check X more often" → increase interval for X
- "That was useless" → mark wake as low-value, extend interval
- "Good catch" → mark wake as high-value, maintain/shorten
- "Wake me if Y" → add to Triggers

**After pattern emerges:** Confirm before internalizing. "I notice X rarely needs checking—reduce to every 4h?"

---

*Empty sections = still learning. Observe utility of each wake, propose adjustments.*

## [Additional Markdown]

### intervals.md

# Interval Strategies

## By Context

| Context | Base Interval | Adjust When |
|---------|---------------|-------------|
| Active conversation | 5-10 min | User goes quiet → extend |
| Monitoring deploy/task | 10-15 min | Task completes → stop |
| Waiting for email/response | 30-60 min | Response arrives → check |
| Background/idle | 2-4 hours | Nothing pending |
| Night/offline hours | 4-8 hours | User sets DND |

## Adjustment Rules

**Shorten interval when:**
- User mentions urgency ("waiting for X", "need to know when")
- External deadline approaching
- High-value event expected (meeting, deploy, response)

**Extend interval when:**
- Last 3 wakes had no useful action
- User said to reduce frequency
- Night hours or explicit quiet time
- Nothing has changed since last wake

## Hit Rate Tracking

Track per monitor:
```
email: 5/20 useful (25%) → consider extending
calendar: 18/20 useful (90%) → keep current
social: 2/30 useful (7%) → propose reducing or removing
```

**Threshold:** If hit rate < 20% over 10+ wakes, propose reducing frequency.

## Burst vs Steady

- **Burst mode:** Short intervals for limited time (deploy monitoring, urgent wait)
  - Auto-revert to steady after condition clears
  - Set explicit end condition: "until deploy completes", "until 5pm"

- **Steady mode:** Regular intervals for ongoing checks
  - Default state for most monitors
  - Adjust based on observed patterns

### triggers.md

# Trigger Types

## Time-Based

Schedule wakes at intervals or specific times.

```
every 30min           # Regular interval
at 09:00, 14:00       # Specific times
weekdays 09:00-18:00  # Time window
```

**Use for:** Routine checks, scheduled summaries, regular syncs.

## Event-Based

Wake when external event occurs.

| Event | Source | Action |
|-------|--------|--------|
| Sub-agent completes | sessions_spawn callback | Review output, continue workflow |
| Webhook fires | External service | Process incoming data |
| File changes | Filesystem watch | React to modifications |
| Message arrives | Channel notification | Triage and respond if needed |

**Use for:** Reactive work, async coordination, external integrations.

## Conditional

Wake only if condition is true at check time.

```
if inbox.unread > 0           # Check email only if new
if calendar.next < 2h         # Alert only if event soon
if deploy.status == "running" # Monitor only active deploys
```

**Use for:** Reducing unnecessary wakes, smart filtering.

## Compound Triggers

Combine multiple conditions.

```
# Wake if urgent OR if it's been 4h since last check
trigger: urgent_flag OR (now - last_wake > 4h)

# Wake during work hours if inbox has unread
trigger: (09:00-18:00) AND inbox.unread > 0
```

## User-Defined Triggers

Phrases that create new triggers:
- "Wake me when X happens" → add event trigger
- "Check Y if Z" → add conditional trigger
- "Stop checking X" → remove trigger
- "Alert me about X" → add with shorter interval

Store in Triggers section of main skill.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "heartbeat",
  "displayName": "Heartbeat",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770897351988,
    "commit": "https://github.com/openclaw/skills/commit/fe1922758d5a90adc94cc6b9bcd47518cd6b88d5"
  },
  "history": []
}
```

