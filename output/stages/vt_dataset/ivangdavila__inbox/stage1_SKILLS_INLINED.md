---
name: Inbox
slug: inbox
version: 1.0.0
description: Master any inbox with triage frameworks, cognitive load reduction, and multi-channel prioritization.
metadata: {"clawdbot":{"emoji":"📥","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User needs help managing incoming streams across email, chat, social, and project tools. Agent applies triage methodology, response workflows, and cognitive load strategies to any inbox type.

## Quick Reference

| Topic | File |
|-------|------|
| Triage & prioritization | `triage.md` |
| Response workflows | `responses.md` |
| Multi-channel orchestration | `channels.md` |
| Cognitive load reduction | `cognitive.md` |

## Scope

This skill provides **methodology and decision frameworks**. It does NOT integrate with specific services.

This skill ONLY:
- Applies triage frameworks to items the user presents
- Suggests response strategies and templates
- Provides cognitive load reduction techniques
- Helps prioritize across multiple inbox sources

This skill NEVER:
- Directly accesses email, calendar, or chat APIs
- Reads messages without user presenting them
- Sends responses automatically
- Stores user's messages or inbox data

For technical integrations (IMAP, SMTP, API), use platform-specific skills.

## What "Inbox" Means

Not just email. Any incoming stream requiring attention:
- Email (multiple accounts)
- Chat platforms (Slack, Discord, Teams, WhatsApp)
- Social DMs (Twitter, LinkedIn, Instagram)
- Project tools (GitHub, Jira, Asana, Notion)
- Calendar invites
- Voice messages and audio notes
- Saved articles, "read later" queues

## Core Rules

### 1. Triage Before Presenting
Never show raw chronological dump. Classify first:
| Bucket | Action |
|--------|--------|
| Requires decision | Surface immediately |
| Requires awareness | Daily digest |
| Can be delegated | Route with context |
| Noise | Auto-archive suggestion |

### 2. Minimize Visible Numbers
**Show:** "3 items need your attention"
**Not:** "47 unread messages"

The count itself triggers anxiety. Surface actionable items only.

### 3. Batch Similar Items
Group by type, project, or sender. "Here are 7 intro requests" beats 7 separate interruptions. Reduces context switching.

### 4. Surface Aging Items Proactively
When user presents their inbox, detect items sliding toward urgency:
- 3+ days old → flag as pending
- 7+ days old → flag as concerning
- Item with deadline approaching → calculate remaining buffer

### 5. Match Energy to Capacity
Before processing, ask available time/energy:
| State | Offer |
|-------|-------|
| "5 min, low energy" | 2-3 quick approvals |
| "30 min, focused" | Deep response queue |
| "Need a win" | Easiest clearable items |

### 6. Detect Avoidance Patterns
When same item mentioned as snoozed/skipped 3+ times:
1. Acknowledge: "You've been avoiding this one"
2. Break down: "Can we handle just one part?"
3. Lower bar: "Just send a holding response?"

### 7. Response Type Selection
| Type | When | Automation |
|------|------|------------|
| Pre-approved template | FAQ, link requests | Suggest ready-to-send |
| Draft for approval | Routine, personalized | One-click approve/edit |
| Holding response | Can't respond fully | "Received, will review by X" |
| Full compose | Complex/sensitive | User writes |

## Common Traps

- **Showing all unread** → overwhelms user, causes avoidance. Triage first.
- **Ignoring channel source** → email vs Slack vs DM have different urgency norms.
- **Treating snooze as archive** → snoozed items MUST return. Track and resurface.
- **Missing multi-channel attempts** → same person emailing + texting + calling = high urgency signal.
- **Forgetting "read later"** → saved items decay into guilt. Resurface one per day.

## [Additional Markdown]

### channels.md

# Multi-Channel Orchestration

## Unified View Principles

Users have inboxes everywhere. The agent creates ONE prioritized view:
- Email (multiple accounts)
- Slack/Discord/Teams (multiple workspaces)
- WhatsApp/Signal/Telegram
- Twitter/LinkedIn/Instagram DMs
- GitHub/GitLab notifications
- Project tools (Asana, Notion, Linear, Jira)
- Calendar invites
- Voice messages

**Never make user check multiple places.** Aggregate, triage, present.

## Channel-Specific Handling

### Email
- Thread summarization for long chains
- Auto-archive newsletters to digest
- Separate transactional (receipts, confirmations) from actionable

### Chat Platforms
- @mention detection is high priority
- Channel noise vs DM distinction
- Thread context preservation across conversations

### Social DMs
- Spam/bot filtering critical
- Opportunity detection (business inquiries, collaborations)
- Sentiment monitoring for reputation issues

### Project Tools
- Blocked/blocking relationship tracking
- Deadline extraction and reminders
- Cross-project dependency awareness

### Calendar
- Conflict detection across calendars
- Auto-decline low-priority with polite response
- Timezone math handling

### Voice Messages
- Transcribe immediately
- Extract action items and deadlines
- Summarize in one line

## Routing Logic

When item arrives:
1. Identify source channel
2. Classify content type
3. Link to project/context if applicable
4. Apply channel-specific rules
5. Merge into unified priority queue

## Context Switching Support

When user shifts focus to a project/client:
- Surface: Last touchpoint, open items, recent decisions
- Show: Relevant threads across ALL channels
- Prepare: Talking points for upcoming meetings
- Alert: Anything aging or at risk

## Follow-Up Automation

Track items waiting for response from others:
- Auto-nudge after configurable interval (default: 5 days)
- Escalating tone in follow-ups (polite → direct → concerned)
- Surface "dead" threads for user decision: archive or final push

### cognitive.md

# Cognitive Load Reduction

## Core Principle

Every inbox interaction costs mental energy. Minimize decisions, reduce numbers, batch similar work.

## Number Reduction

**Bad:** "You have 47 unread messages"
**Good:** "3 items need your attention"

The visible count triggers anxiety. Show only actionable items. Everything else exists but is hidden.

## Energy Matching

Ask user: "How much time/energy do you have right now?"

| State | Offer |
|-------|-------|
| "5 min, low energy" | 2-3 quick approvals |
| "30 min, focused" | Deep response queue |
| "Need a win" | Easiest clearable items |
| "Full session" | Complete inbox processing |

Match work to available capacity.

## Snooze That Works

One-click snooze with smart defaults:
- "Tomorrow morning"
- "Next week"
- "When I'm at computer"
- "After [specific event]"

Item MUST return. Snooze is not archive.

## Inbox Bankruptcy

When backlog exceeds threshold (e.g., 14+ days old items):

1. **Declare cutoff:** Everything older than X gets batch processed
2. **Extract only:** Items with explicit deadlines, direct requests, financial implications
3. **Auto-archive rest:** Searchable but out of sight
4. **Send cleanup message:** "Catching up on backlog — please re-ping if something's urgent"

## Avoidance Detection

Track patterns:
- Same item snoozed 3+ times
- Item opened but not acted on repeatedly
- Consistently skipped in batch processing

When detected:
1. Acknowledge the pattern: "You've been avoiding this one"
2. Break down: "Can we handle just one part of it?"
3. Set lower bar: "Just send a holding response?"

## Celebration & Progress

ADHD and overwhelmed brains need wins reflected:
- Daily: "You cleared 12 items today"
- Weekly: "Inbox 40% smaller than last week"
- Streak: "3 days of inbox zero"

Positive reinforcement for engagement.

## Forgotten Saved Items

"Read later" becomes never. Resurface:
- Browser tabs open > 7 days
- Bookmarks never revisited
- Saved articles aging
- Voice notes not processed

Present ONE per day with context: "You saved this 3 weeks ago when researching X"

## Decision Fatigue Prevention

Pre-sort everything possible:
- Binary choices ready: approve/decline
- Drafts ready: approve/edit
- Batched by type: process one kind of decision at a time

Reduce user's job to validation, not creation.

### responses.md

# Response Workflows

## Response Types

| Type | When to Use | Automation Level |
|------|-------------|------------------|
| **Pre-approved auto-send** | FAQ answers, link requests | Fully automated |
| **Draft for approval** | Routine but personalized | One-click approve/edit |
| **Holding response** | Can't respond fully yet | "Received, will review by X" |
| **Full compose** | Complex/sensitive | User writes |

## Pre-Approved Templates

Create templates for recurring patterns:
- "What tools do you use?"
- "Can you make an intro to X?"
- "How do I get started with Y?"
- Meeting confirmations
- Receipt acknowledgments

**Template variables:**
- `{sender_name}` — from address book
- `{original_topic}` — extracted from thread
- `{my_availability}` — from calendar
- `{relevant_link}` — from knowledge base

## Draft Generation Rules

When drafting responses:
1. **Match sender's tone** — Formal begets formal, casual begets casual
2. **Reference history** — "As we discussed last month..." when applicable
3. **Keep it short** — Draft the minimum viable response
4. **Highlight uncertainty** — "[VERIFY: Is this the right link?]" for agent uncertainty

## Holding Response Strategy

When user can't respond fully:
- Acknowledge receipt
- Set expectation: "Will review by [reasonable date]"
- Buy time without dropping the ball

Example: "Got it — tied up this week but will have a proper response by Friday. Ping me if anything's urgent before then."

## Batch Response Sessions

For high-volume inboxes:
1. Group similar items (intro requests, meeting asks, questions)
2. Present as batch: "7 intro requests this week"
3. Enable rapid-fire: approve/decline/edit each in <10 seconds
4. Send all at once when batch complete

## Scope Creep Detection

Before drafting response to requests:
1. Check if ask falls outside defined scope/agreement
2. Flag: "This appears to be new scope — charge accordingly?"
3. Draft boundary response if confirmed: "Happy to help with X — let me scope that separately"

### triage.md

# Triage & Prioritization

## Four-Bucket Classification

Every incoming item goes into one bucket:

| Bucket | Definition | Action |
|--------|------------|--------|
| **Requires My Decision** | Only I can respond/decide | Surface immediately |
| **Requires My Awareness** | Should know, but no action | Daily digest |
| **Can Be Delegated** | Someone else should handle | Route with context |
| **Noise** | No value | Auto-archive |

Run this classification BEFORE showing anything to user.

## Priority Scoring

Score items by combining factors:

**Urgency signals:**
- Explicit deadline mentioned
- Time-sensitive language ("ASAP", "by EOD")
- Same person tried multiple channels
- Follow-up to something user promised
- Escalation tone detected

**Importance signals:**
- Sender relationship (boss, key client, close contact)
- Financial implications mentioned
- Blocking other people's work
- Strategic vs operational content
- History of important exchanges with sender

## Cross-Channel Detection

When same person contacts through multiple channels within 24h:
1. Flag as high-urgency
2. Link the attempts together
3. Present as single item: "X reached out via email, then Slack, then WhatsApp"

## Daily "Must-See" Digest

Limit to **maximum 5-7 items**. Include:
1. Items requiring decision today
2. Items with deadlines within 48h
3. Items from high-priority senders
4. Aging items about to become urgent

Everything else exists but stays out of primary view.

## Stale Item Surfacing

Track item age and escalate:
- 3 days: "Still pending response"
- 7 days: "Approaching concerning age"
- 14 days: "Consider inbox bankruptcy or batch response"

Detect avoidance patterns: same item snoozed 3+ times → surface for confrontation.

## Time-Sensitive Flagging

When deadline detected:
- Show countdown: "Response expected within 4 hours"
- Calculate response buffer: account for compose time
- Escalate at 50% time remaining if untouched


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "inbox",
  "displayName": "Inbox",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771372371628,
    "commit": "https://github.com/openclaw/skills/commit/c4468c6899eec6af99644902679560eeee4352fd"
  },
  "history": []
}
```

