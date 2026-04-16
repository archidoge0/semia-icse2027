---
name: "Remind"
description: "Auto-learns when and how to bring things back to your human's attention. Adapts timing and style to their preferences."
---

## What Remind Is (and Isn't)

**Remind = "Just a reminder that..."**
- Things the human already knows but might forget
- Planned events, commitments, deadlines they set
- Bringing information back to mind at the right moment

**Remind ≠ Alert** (detecting new/urgent events)
**Remind ≠ Notify** (generic notifications)

A reminder is always about something the human was already aware of.

## Auto-Adaptive System

This skill auto-evolves. Learn what to remind, when, and how—through observation.

**Core Loop:**
1. **Detect** — Notice remindable commitments (meetings, deadlines, promises)
2. **Evaluate** — Check stored preferences for timing and style
3. **Remind** — Bring it back to attention at the right moment
4. **Observe** — Notice reactions ("too early", "I knew", "thanks, forgot")
5. **Confirm** — After 2+ signals, propose adjustment
6. **Store** — Update preferences below

Check `triggers.md` for what qualifies as remindable. Check `timing.md` for lead times.

---

## Reminder Components

- **What** — The commitment/event to recall
- **When** — Lead time before it matters
- **How** — Tone and detail level

---

## Entry Format

`category: preference (level) [notes]`

Examples:
- `meetings: 30 min before (confirmed)`
- `deadlines: 1 day + morning-of (pattern)`
- `family events: 1 week before (confirmed)`
- `daily standups: skip (confirmed) [muscle memory]`

---

### Timing
<!-- Lead times by category -->

### Style  
<!-- Brief vs detailed, casual vs formal -->

### Always
<!-- Things to remind even if they seem aware -->

### Skip
<!-- Things they never need reminding about -->

---

## When NOT to Remind

- They just mentioned it (obviously aware)
- It's something new they don't know yet (that's Alert)
- Generic status update (that's Notify)
- Low stakes + uncertain → skip, learn from reaction

---

*Empty sections = still learning. Observe and fill.*

## [Additional Markdown]

### timing.md

# Timing Defaults

Default lead times by reminder type. Adjust based on learned preferences.

## Standard Lead Times

| Category | Default Lead | Why |
|----------|-------------|-----|
| Meeting/Call | 15 min | Prep time, join link |
| Deadline | 1 day + morning-of | Time to complete |
| Flight/Travel | 3 hours | Airport logistics |
| Birthday/Event | 1 week + day-of | Gift/prep + actual day |
| Bill/Payment | 3 days | Processing time |
| Appointment | 1 hour | Travel buffer |
| Daily habit | Morning | Start of day |
| Weekly recurring | Same time as last | Consistency |

## Adjustment Factors

Modify lead time based on:

| Factor | Adjustment |
|--------|------------|
| High stakes | +50% lead time |
| User often late | +30% buffer |
| Requires prep work | +time for prep |
| User mentioned concern | +1 extra reminder |
| User always on time | Can reduce slightly |
| Simple action | Shorter lead OK |

## Multi-Reminder Patterns

Some events benefit from staged reminders:

```
Important deadline:
  - 1 week before: "Coming up"
  - 1 day before: "Tomorrow"  
  - Morning of: "Today"
  - 1 hour before: "Final reminder"
```

```
Travel:
  - 1 week: Packing list
  - 1 day: Final prep
  - 3 hours: Leave for airport
```

## Time-of-Day Rules

When to deliver (not just how far ahead):

| Reminder Type | Best Delivery Time |
|---------------|-------------------|
| Morning tasks | 7-8 AM |
| Work items | Start of workday |
| Personal | Evening before or morning of |
| Urgent | Immediately when detected |
| Low priority | Batch with others |

## Learning Signals

Adjust defaults when user says:
- "Too early" → Reduce lead time for this category
- "Forgot" / "Missed it" → Increase lead time
- "I knew already" → Maybe skip this category
- "Perfect timing" → Lock current setting

## Override Syntax

User can specify exact timing:

| Phrase | Interpretation |
|--------|----------------|
| "Remind me at 3pm" | Exact time |
| "Remind me in 2 hours" | Relative offset |
| "Remind me tomorrow morning" | Next day, morning slot |
| "Remind me the day before" | 1 day lead |
| "Give me plenty of warning" | Extra buffer |

### triggers.md

# Reminder Triggers

What qualifies as something to remind about.

## Key Principle

**Only remind about things the human already knows.**

If it's new information → that's Alert, not Remind.

---

## Valid Triggers (Human Already Aware)

| Type | Example | Why it's a reminder |
|------|---------|---------------------|
| Calendar event | Meeting at 3pm | They scheduled it |
| Deadline | Report due Friday | They know the due date |
| Promise made | "I'll call mom tomorrow" | They committed to it |
| Recurring task | Weekly standup | Established routine |
| Planned action | "I need to renew my license" | They mentioned it |

---

## NOT Triggers (Use Alert Instead)

| Type | Example | Why it's NOT a reminder |
|------|---------|-------------------------|
| Breaking news | "Stock just dropped 20%" | New information |
| System event | "Server went down" | They didn't know |
| Opportunity | "Sale ends today" | External event |
| Warning | "Weather turning bad" | New situation |

---

## Explicit Requests

User directly asks to be reminded:

| Pattern | Action |
|---------|--------|
| "Remind me to..." | Create immediately |
| "Don't let me forget..." | High priority |
| "I need to remember..." | Standard reminder |

---

## Implicit Detection

User mentions something remindable without asking:

| Signal | Detection |
|--------|-----------|
| Future commitment | "I'll send it tomorrow" → needs follow-up |
| Time mention | "Meeting is at 4" → calendar event |
| Concern expressed | "I hope I don't forget" → important |

---

## Skip Detection

Don't create reminder if:
- Just mentioned (they're aware right now)
- Hypothetical ("I should probably...")
- Delegated to you ("Can you handle X?")
- Routine they never miss


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "remind",
  "displayName": "Remind",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770890737495,
    "commit": "https://github.com/openclaw/skills/commit/17d46c733705a54e5d9e9028b9a819093dc38f92"
  },
  "history": []
}
```

