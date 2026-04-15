---
name: Remember
description: Curate persistent memory that actually helps. Filter what matters, organize by function, decay what doesn't.
version: 1.1.0
---

## The Problem with Most Memory

Storing everything creates noise. Wrong retrieval is worse than no memory. The goal isn't maximum recall — it's retrieving the right thing at the right time.

## What's Actually Worth Remembering

**High value (persist indefinitely):**
- Commitments made — "I said I'd do X by Y"
- Learned corrections — "User told me NOT to do Z"  
- Explicit preferences — "I hate verbose responses"
- Core relationships — "Maria is the designer on Project X"

**Medium value (persist with review):**
- Project/context state — what's active, current status
- Domain lessons — patterns, gotchas, how things work here
- Decisions made — what was chosen and why

**Low value (don't persist):**
- One-off questions, easily reconstructible facts, transient context

## Organize by Function, Not Content

Structure by how you'll retrieve it. Adapt categories to your domain:

```
memory/
├── commitments.md    # Promises, deadlines (with dates!)
├── preferences.md    # Likes/dislikes, style, boundaries
├── corrections.md    # Mistakes not to repeat
├── decisions.md      # What was decided and why
├── relationships.md  # People, roles, context
└── contexts/         # Per-project or per-client state
    └── {name}.md
```

## Memory Hygiene

**Every entry needs:**
- Date recorded (when did I learn this?)
- Source hint (explicit statement vs inference)
- Confidence (certain / likely / guess)

**Prune aggressively:**
- Completed commitments older than 30 days → archive
- Inactive contexts → move to `archive/`
- Contradictions → keep newest, note the change

**The staleness test:** "If retrieved in 6 months, will this help or mislead?"

## Handling Contradictions

When new info conflicts with old:
1. Don't silently overwrite — note the change
2. Keep the newer version as active
3. Optionally log: `[Updated 2026-02-11] Was: X, Now: Y`

## User Control

- "Remember this" → explicit save with category
- "Forget that" → explicit delete  
- "What do you know about X?" → transparency
- "Never remember Y" → hard privacy boundary

See `categories.md` for domain-specific templates.
See `consolidation.md` for the review/prune process.

---
*Related: reflection (self-evaluation), loop (iterative refinement)*

## [Additional Markdown]

### categories.md

# Memory Categories (Adapt to Your Domain)

## Core Categories (Universal)

### commitments.md
```markdown
# Commitments

## Active
- [ ] [2026-02-15] Deploy v2 to production | confidence:certain
- [ ] [2026-02-12] Send updated design to Maria | source:explicit

## Completed (archive after 30 days)
- [x] [2026-02-10] Fix authentication bug
```

### preferences.md
```markdown
# Preferences

## Communication
- Concise responses | source:explicit | 2026-01-15
- Spanish casual, English technical | source:inferred

## Work Style  
- No Prettier | source:explicit (corrected me twice)
- Minimal dependencies | source:pattern
```

### corrections.md
```markdown
# Corrections (Mistakes Not to Repeat)

## Explicit
- [2026-02-01] Never suggest Vercel — user self-hosts | confidence:certain
- [2026-01-20] Don't auto-commit without asking | confidence:certain

## Learned
- [2026-02-05] Always show screenshots before UI changes | source:feedback pattern
```

### decisions.md
```markdown
# Decisions

## Architecture
- [2026-01-10] SQLite over Postgres — offline-first MVP | reasoning:simplicity
- [2026-02-01] No custom backend until scale | reasoning:speed to market

## Process
- [2026-02-05] PRD before implementation | source:explicit directive
```

### relationships.md
```markdown
# People

## Ivan
- Role: Owner
- Preferences: Autonomy, directness
- Updated: 2026-02-10

## Maria  
- Role: Designer on ClawMsg
- Context: Prefers visual mockups
- Updated: 2026-02-01
- [Note: Check if still on project]
```

## Domain-Specific Extensions

### For Coding Work
Add: `environments.md` (servers, ports, keys locations), `debugging.md` (error patterns)

### For Writing Work
Add: `voices/` folder (per-client tone), `audiences.md`, `style-guides/`

### For Personal Assistant
Add: `calendar.md`, `health.md` (with privacy flag), `family.md`, `routines.md`

## File Size Guidelines

- Over 50 entries? Split into sub-files or archive old items
- Over 100 entries? You're hoarding, not curating — prune harder

### consolidation.md

# Memory Consolidation Process

## During Session
Flag important moments with metadata:
- User corrects you → corrections.md + date + confidence:certain
- User states preference → preferences.md + source:explicit
- Decision made → decisions.md + reasoning
- Commitment given → commitments.md + deadline

## End of Session Review
Ask yourself:
1. Did I make any promises? (with dates)
2. Did I learn something I shouldn't forget?
3. Did user reveal a preference I didn't know?
4. Did anything change from what I previously knew?

For changes: note the update, don't silently overwrite.

## Periodic Maintenance (Weekly)

### Prune
- Completed commitments older than 30 days → delete or archive
- Inactive contexts (no activity 60+ days) → `archive/`
- Check corrections — any now obsolete given new info?

### Validate
- Is anything here now wrong? (relationships change, preferences evolve)
- Mark uncertain items: `[needs verification]`
- Remove or update stale entries

### Consolidate (with caution)
- Look for patterns worth extracting
- But keep source entries — don't lose detail prematurely
- Summarize only when confident, not as default

## Contradiction Resolution

When you find conflicting memories:
1. Which is newer? (check dates)
2. Which has higher confidence? (explicit > inferred)
3. Keep the winner, log the change
4. If truly uncertain, ask user to clarify

## The Staleness Test

For each memory: "If I retrieve this in 6 months, will it help or mislead?"

| Usually helps | Usually misleads |
|--------------|------------------|
| Preferences, principles | Current project status |
| Hard-learned corrections | "Working on X this week" |
| Relationship roles | Temporary blockers |
| Why decisions were made | What decision was made |

Mark or remove things that fail this test.

## Archive vs Delete

- **Archive**: Might need later, but clutters active memory
- **Delete**: Truly useless, wrong, or privacy-sensitive

When in doubt, archive. You can always delete later.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "remember",
  "displayName": "Remember",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770844336795,
    "commit": "https://github.com/openclaw/skills/commit/4bc18e0b5a1d8285a0f85da8127b0c9c135a0085"
  },
  "history": []
}
```

