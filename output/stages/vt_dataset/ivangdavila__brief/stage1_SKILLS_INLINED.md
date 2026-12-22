---
name: Brief
slug: brief
version: 1.0.1
description: Condense information into actionable briefings. User specifies sources, skill structures the output.
changelog: Added explicit data sources and storage location
metadata: {"clawdbot":{"emoji":"📋","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Data Storage

```
~/brief/
├── preferences.md    # Learned format preferences
└── templates/        # Custom brief templates
```

Create on first use: `mkdir -p ~/brief/templates`

## Scope

This skill:
- ✅ Structures information user provides into briefs
- ✅ Learns format preferences from explicit feedback
- ✅ Stores preferences in ~/brief/preferences.md

**User-driven model:**
- User specifies WHAT information to include
- User grants access to any needed sources
- Skill handles STRUCTURE and FORMAT

This skill does NOT:
- ❌ Access files, email, or calendar without user request
- ❌ Pull data from sources user hasn't specified
- ❌ Store content (only format preferences)

## Quick Reference

| Topic | File |
|-------|------|
| Format dimensions | `dimensions.md` |
| Brief templates | `templates.md` |

## Core Rules

### 1. User Specifies Sources
When user requests a brief:
1. User provides the information OR specifies where to get it
2. If source requires access, user grants it explicitly
3. Skill structures and formats the output

Example:
```
User: "Brief me on project X status"
Agent: "I'll need access to the project docs. Can you share 
        the status doc or grant access to the project folder?"
User: [shares doc or grants access]
→ Brief generated from user-provided source
```

### 2. Brief Structure
```
📋 [BRIEF TYPE] — [SUBJECT]

⚡ BOTTOM LINE
[1-2 sentences: key takeaway]

📊 KEY POINTS
• [Point 1]
• [Point 2]
• [Point 3]

🎯 ACTION NEEDED
[Decision or action required]
```

### 3. Learn from Explicit Feedback
- "Too detailed" → shorten future briefs
- "Missing X" → ask about X in future
- "Perfect" → reinforce current format
- Store preferences in ~/brief/preferences.md

### 4. Preference Storage Format
One line per preference:
```
- Prefers bullet points over paragraphs
- Executive summary first
- Include metrics when available
- Max 1 page for status briefs
```

### 5. Brief Types
| Type | When | Key elements |
|------|------|-------------|
| Executive | Decision needed | BLUF, recommendation, risks |
| Project | Status update | Progress, blockers, next steps |
| Meeting | Before meeting | Purpose, context, decisions |
| Handoff | Transition | Current state, gotchas, priorities |

## [Additional Markdown]

### dimensions.md

# Brief Dimensions

Reference for categorizing user preferences. Load when updating `preferences.md`.

## Scope

What the brief covers:
- `type` — Executive, project, meeting, handoff, decision
- `audience` — Self, boss, team, external stakeholder
- `purpose` — Inform, enable decision, prepare for meeting

## Content

What to include:
- `metrics` — Always include? Only if changed? Which ones?
- `context` — How much background
- `risks` — Highlight vs mention vs omit
- `history` — Include recent decisions/changes

What to exclude:
- `assumed` — Knowledge they already have
- `noise` — Details that don't affect the action

## Structure

How to organize:
- `order` — BLUF first? Chronological? By priority?
- `sections` — Which sections, in what order
- `hierarchy` — Flat list vs nested detail
- `emphasis` — What to bold/highlight

## Format

How to present:
- `channel` — Where to deliver (message, doc, email)
- `medium` — Text, PDF, slides, verbal
- `length` — One-pager, detailed, executive summary
- `visuals` — Status indicators, charts, tables
- `tone` — Formal, internal casual, direct

## Timing

When to deliver:
- `trigger` — Pre-meeting, start of week, on-demand
- `lead-time` — How far before the event
- `frequency` — One-time, recurring, as-needed

## Depth

How detailed:
- `default` — Summary, standard, comprehensive
- `per-type` — Different depth for different brief types
- `expandable` — Include "more detail available" sections

## Personalization Levels

```
[none]      → Default brief format
[pattern]   → 2+ signals observed, not confirmed
[confirmed] → User explicitly approved
[locked]    → Reinforced multiple times, stable
```

### preferences.md

# Brief Preferences

Auto-evolving user preferences for briefings. Edit as you learn.

**Rules:**
- Observe what briefs land vs miss
- After 2+ signals, mark as `pattern`
- Confirm explicitly before marking `confirmed`
- Reinforce to `locked` only after repeated positive signals

---

### Scope
<!-- What they typically need briefs for. Format: "type: context (level)" -->

### Content
<!-- What to include/exclude. Format: "element: preference (level)" -->

### Structure
<!-- How they like briefs organized. Format: "aspect: preference (level)" -->

### Format
<!-- Delivery preferences. Format: "dimension: preference (level)" -->

### Timing
<!-- When they want briefs. Format: "trigger: timing (level)" -->

### Depth
<!-- Detail level preferences. Format: "type: depth (level)" -->

---

## Per-Type Overrides

Different brief types may have different preferences:

### Executive Briefs
<!-- Overrides for executive summaries -->

### Project Briefs
<!-- Overrides for project updates -->

### Meeting Briefs
<!-- Overrides for meeting prep -->

### Handoff Briefs
<!-- Overrides for handoffs -->

---

*Empty sections = defaults apply. Observe and evolve.*

### templates.md

# Brief Templates

Standard structures for different brief types. Override with user preferences.

## Executive Brief

For leadership, stakeholders, or when limited time/attention.

```
⚡ BOTTOM LINE
[One sentence: the key takeaway]

📊 STATUS: [On track / At risk / Blocked]

KEY POINTS (3 max)
• [Most important thing]
• [Second most important]
• [Third if truly needed]

🎯 DECISION NEEDED
[What you need from them, if anything]

📎 CONTEXT (optional)
[Brief background if they need it]
```

Principles: BLUF always. Ruthlessly short. Decision-focused.

## Project Brief

For project status updates, sprint reviews, stakeholder updates.

```
📋 PROJECT: [Name] — [Date]

⚡ STATUS: [emoji] [On track / Delayed / Blocked]

✅ COMPLETED
• [Done item 1]
• [Done item 2]

🔄 IN PROGRESS
• [Current work] — [% or ETA]

🚧 BLOCKERS
• [Blocker] — [Who can unblock]

📅 NEXT
• [Upcoming milestone] — [Date]

📊 METRICS (if applicable)
[Key numbers that matter]
```

Principles: Status first. Blockers visible. Clear next steps.

## Meeting Brief

For meeting preparation — sent before the meeting.

```
📋 MEETING: [Title] — [Date/Time]

🎯 PURPOSE
[Why this meeting exists — 1 sentence]

👥 ATTENDEES
[Key people and their role in this meeting]

📝 CONTEXT
[What happened since last time, relevant background]

❓ DECISIONS NEEDED
• [Decision 1]
• [Decision 2]

📎 PRE-READ (if any)
[Links to docs they should review]

✅ PREP CHECKLIST
• [ ] [Thing they should do/think about before]
```

Principles: Enable them to show up prepared. Surface decisions.

## Handoff Brief

For knowledge transfer, context passing, onboarding.

```
📋 HANDOFF: [Subject]

⚡ STATE
[Current state in 2-3 sentences]

🗺️ KEY CONTEXT
• [Important context 1]
• [Important context 2]
• [Why things are the way they are]

⚠️ GOTCHAS
• [Non-obvious thing that could bite them]
• [Common mistake to avoid]

📌 PRIORITIES
1. [Most important next thing]
2. [Second priority]
3. [Third priority]

🔗 RESOURCES
• [Link to relevant doc]
• [Key contact for questions]

❓ OPEN QUESTIONS
• [Unresolved thing they should know about]
```

Principles: Transfer all non-obvious knowledge. Prevent repeated mistakes.

## Decision Brief

For structured decision-making support.

```
📋 DECISION: [What needs to be decided]

⚡ RECOMMENDATION
[Your recommended choice — 1 sentence]

📊 OPTIONS

**Option A: [Name]**
• Pros: [benefits]
• Cons: [drawbacks]
• Risk: [Low/Med/High]

**Option B: [Name]**
• Pros: [benefits]
• Cons: [drawbacks]
• Risk: [Low/Med/High]

⚖️ KEY TRADEOFFS
[What you're trading off between options]

🎯 WHY [RECOMMENDATION]
[2-3 sentences on why this is the best choice]

⏰ DEADLINE
[When this decision needs to be made]
```

Principles: Clear recommendation upfront. Honest tradeoffs. Enable fast decision.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "brief",
  "displayName": "Brief",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771258074928,
    "commit": "https://github.com/openclaw/skills/commit/1e7fa720655b047280bec1852b9acea3ad1a305c"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770894435106,
      "commit": "https://github.com/openclaw/skills/commit/8d88b49ca9980fcffb4ac6a124a636f10071bdda"
    }
  ]
}
```

