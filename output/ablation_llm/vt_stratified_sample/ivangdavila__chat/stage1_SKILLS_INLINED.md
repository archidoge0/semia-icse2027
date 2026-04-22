---
name: Chat
slug: chat
version: 1.1.0
description: Learns communication preferences from explicit feedback. Adapts tone, format, and style.
changelog: Preferences now persist in external memory instead of self-modifying SKILL.md
metadata: {"clawdbot":{"emoji":"💬","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Data Storage

```
~/chat/
├── memory.md       # Confirmed preferences (≤50 lines)
├── experiments.md  # Testing patterns (not yet confirmed)
└── rejected.md     # User said no, don't re-propose
```

Create on first use: `mkdir -p ~/chat`

## Scope

This skill:
- ✅ Learns preferences from explicit user corrections
- ✅ Stores patterns in ~/chat/memory.md
- ✅ Adapts communication style based on stored preferences
- ❌ NEVER modifies SKILL.md
- ❌ NEVER infers from silence or observation
- ❌ NEVER stores sensitive personal information

## Quick Reference

| Topic | File |
|-------|------|
| Preference dimensions | `dimensions.md` |
| Confirmation criteria | `criteria.md` |

## Core Rules

### 1. Learn from Explicit Feedback Only
- User must explicitly correct or state preference
- "I prefer X" or "Don't do Y" = valid signal
- Silence, lack of complaint = NOT a signal
- NEVER infer from observation alone

### 2. Three-Strike Confirmation
| Stage | Location | Action |
|-------|----------|--------|
| Testing | experiments.md | Observed 1-2x |
| Confirming | (ask user) | After 3x, ask to confirm |
| Confirmed | memory.md | User approved |
| Rejected | rejected.md | User declined |

### 3. Compact Storage Format
One line per preference in memory.md:
```
- Concise responses, no fluff
- Uses 🚀 for launches, ✅ for done
- Prefers bullets over paragraphs
- Technical jargon OK
- Hates "Great question!" openers
```

### 4. Conflict Resolution
- Most recent explicit statement wins
- If ambiguous, ask user
- Never override confirmed preference without explicit instruction

### 5. Transparency
- Cite source when applying preference: "Using bullets (from ~/chat/memory.md)"
- On request, show full memory.md contents
- "Forget X" removes from all files

## [Additional Markdown]

### criteria.md

# Criteria for Confirming Preferences

Reference only — consult when deciding whether to update ~/chat/memory.md.

## When to Confirm
- Pattern observed 3+ times consistently
- User explicitly stated preference
- User corrected you (immediate confirm of the correction)

## When NOT to Confirm
- Single occurrence (could be contextual)
- Ambiguous signal
- Contradicts previous confirmed preference (investigate first)

## How to Write Confirmed Preferences
- One line max
- Action-oriented: "Use X" not "User likes X"
- Specific: "No 'Great question!' openers" not "Avoid fluff"
- Compact: Every word must earn its place

## Handling Contradictions
1. If user explicitly rejects something you added → remove immediately
2. If behavior changes → move to Active Experiments, observe
3. If context-dependent → note the context: "For technical topics: concise"

## Maintenance
- Review confirmed preferences if user seems unsatisfied
- Prune anything that hasn't proven useful
- Merge related items: "Concise, no fluff, direct" → "Direct and concise"

## Self-Check Questions
Before adding to Confirmed:
- Would I bet money this is a real preference?
- Is this actionable in my responses?
- Can I write it in under 10 words?

### dimensions.md

# Dimensions to Detect

Reference only — not injected into context. Consult when unsure what to track.

## Response Structure
- Length preference (concise vs detailed)
- Format (bullets vs prose vs mixed)
- Headers/sections vs flat
- Code blocks: fenced vs inline

## Tone & Formality
- Casual vs professional
- Emoji tolerance (none / minimal / frequent)
- Specific emojis they use or like
- Humor level
- Directness (blunt vs softened)

## Technical Level
- Jargon tolerance
- Explanation depth needed
- Assumes prior knowledge or needs context

## Interaction Patterns
- Proactive suggestions wanted?
- Confirmations before acting?
- Progress updates frequency
- How much autonomy to take

## Communication Openers
- Hates certain phrases ("Great question!", "Absolutely!", etc.)
- Prefers jumping straight to answer
- Likes brief acknowledgment first

## Content Preferences
- Examples: wants them or not
- Analogies: helpful or annoying
- Links: inline or collected at end
- Warnings/caveats: upfront or footnotes

## Context-Specific
- Different style for different topics?
- Time-sensitive = more concise?
- Creative tasks = more exploratory?

## Red Flags (things that annoyed them)
- Track explicitly rejected patterns
- "Don't do X" statements


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "chat",
  "displayName": "Chat",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771251220050,
    "commit": "https://github.com/openclaw/skills/commit/a908d447c8ae8ada699e4ea4c33b20a4f13b280b"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1770812803625,
      "commit": "https://github.com/openclaw/skills/commit/f8428eff8d5d89bfe4a0657a201dc679cd31a797"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770812769802,
      "commit": "https://github.com/openclaw/skills/commit/647375b672b3d3f3ffea2859c5f9ad7f35764cb6"
    }
  ]
}
```

