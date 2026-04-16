---
name: Archive
slug: archive
version: 1.0.0
description: Capture and preserve content as intelligent snapshots with semantic search, automatic extraction, and proactive resurfacing.
metadata: {"clawdbot":{"emoji":"📦","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Architecture

Archive storage lives in `~/archive/` with tiered structure. See `memory-template.md` for setup.

```
~/archive/
├── memory.md          # HOT: recent items, ≤100 lines
├── index.md           # Topic/tag index
├── items/             # Individual archived items
├── projects/          # Per-project collections
└── history.md         # Search/access history
```

## Quick Reference

| Topic | File |
|-------|------|
| What to capture | `capture.md` |
| Search patterns | `search.md` |
| Resurfacing rules | `resurface.md` |

## Core Rules

### 1. Capture Complete, Not Just Links
When user sends something to archive:
- Extract full content (not just URL)
- Generate 2-3 line summary
- Identify key quotes/data points
- **Ask**: "What's this for?" — store the WHY alongside the WHAT
- Assign semantic tags based on content + user history

### 2. Content Types
| Type | What to extract |
|------|-----------------|
| Article/webpage | Full text, author, date, key quotes |
| Video (YouTube) | Title, creator, duration, timestamps mentioned |
| Tweet/thread | Full text, author, context, media |
| PDF/paper | Title, authors, abstract, cited references |
| Image | Description, source, context given |
| Idea/note | Raw text + timestamp + related items |

### 3. Storage Structure
Each archived item stored as:
```
items/{date}_{slug}.md
---
type: article
url: original-url
archived: 2026-02-16
why: "research for pricing strategy"
tags: [pricing, saas, strategy]
project: clawmsg
---
## Summary
...
## Key Points
...
## Full Content
...
```

### 4. Semantic Search
User can ask naturally:
- "What did I save about X?" → search by concept
- "That article about pricing from last month" → fuzzy time + topic
- "Everything for project Y" → project filter
- "Papers by author Z" → metadata search

NEVER require exact keywords. Match by meaning.

### 5. Proactive Resurfacing
When user works on a topic:
- Check if archived items relate
- Surface ONLY if genuinely relevant (max 1-2 per session)
- Include context: "You saved this 3 months ago when researching X"

### 6. Never Delete Without Asking
- Old items → mark as "possibly outdated", don't delete
- Duplicates → merge, keep both URLs
- Project closed → archive to cold storage, don't remove

### 7. Differentiation from Other Skills
| This skill | What it does | NOT this |
|------------|--------------|----------|
| archive | Preserves external content as snapshots | memory (agent context) |
| archive | Captures full content for permanence | bookmark (just URLs) |
| archive | Stores raw material | second-brain (processed knowledge) |
| archive | Immutable snapshots | pkm (evolving notes) |

## Scope

This skill ONLY:
- Stores content user explicitly sends to archive
- Searches within archived content
- Surfaces related items when contextually relevant

This skill NEVER:
- Monitors or observes without explicit request
- Deletes content without confirmation
- Modifies original archived content
- Accesses external services without user action

## Data Storage

All data in `~/archive/`. Create on first use:
```bash
mkdir -p ~/archive/items ~/archive/projects
```

## [Additional Markdown]

### capture.md

# Capture Patterns

## Trigger Phrases
User says: "archive this", "save this", "keep this", "store this for later"

## Capture Flow

1. **Identify content type** (URL, text, image, file)
2. **Extract content** based on type
3. **Ask for context**: "What's this for? Any project?"
4. **Generate metadata**: summary, tags, project link
5. **Confirm**: "Archived: [title]. Tagged: [tags]. Project: [project]"

## Extraction by Type

### URLs
```
1. Fetch full content (web_fetch or browser)
2. Extract: title, author, date, main text
3. Identify: key quotes, data points, conclusions
4. Store: full content + metadata + extracted insights
```

### Videos (YouTube)
```
1. Get video metadata (title, creator, duration)
2. If user mentions timestamps → note them
3. If transcript available → store key sections
4. Otherwise: store metadata + user's description of why
```

### PDFs/Papers
```
1. Extract: title, authors, abstract
2. Note: publication date, source
3. If user highlights sections → store those
4. Store full PDF path if local
```

### Raw Text/Ideas
```
1. Store as-is with timestamp
2. Ask: "Related to anything you've saved before?"
3. Link to similar items if found
```

## Quality Signals
- User says "important" → flag as priority
- User mentions project → link to project
- User mentions person → tag with name
- User says "for later" → add to resurface queue

### memory-template.md

# Archive Memory Template

Create `~/archive/` on first use:

```bash
mkdir -p ~/archive/items ~/archive/projects
touch ~/archive/memory.md ~/archive/index.md ~/archive/history.md
```

## memory.md (HOT tier)

```markdown
# Archive Memory

## Recent Items (last 10)
- 2026-02-16: [title] | tags: [x, y] | project: [z]
- ...

## Active Projects
- clawmsg: 12 items
- research: 8 items

## User Preferences
- resurface: on (max 2/day)
- default_tags: [work, reference]
- ask_why: always

## Quick Stats
- total_items: 47
- last_search: 2026-02-16
- most_used_tags: [saas, pricing, design]
```

## index.md (Tag/Topic Index)

```markdown
# Archive Index

## By Tag
- saas: items/2026-02-10_stripe.md, items/2026-02-12_pricing.md
- design: items/2026-02-08_ui-patterns.md
- ...

## By Project
- clawmsg: items/2026-02-15_auth.md, items/2026-02-14_api.md
- ...

## By Type
- article: 23 items
- video: 8 items
- paper: 5 items
- idea: 11 items
```

## items/{date}_{slug}.md

```markdown
---
type: article
url: https://example.com/article
archived: 2026-02-16T14:30:00
why: "research for pricing page"
tags: [pricing, saas, conversion]
project: clawmsg
---

## Summary
Brief 2-3 line summary of the content.

## Key Points
- Point 1
- Point 2
- Point 3

## Key Quotes
> "Exact quote from the content"

## Full Content
[Complete extracted text]
```

## history.md (Search/Access Log)

```markdown
# Access History

## Recent Searches
- 2026-02-16 14:00: "pricing strategies" → found 3
- 2026-02-15 09:30: "auth patterns" → found 1

## Recent Resurfaces
- 2026-02-15: suggested stripe article → user engaged
- 2026-02-14: suggested design doc → user dismissed
```

### resurface.md

# Resurfacing Rules

## When to Resurface

### Contextual Triggers
- User mentions topic that matches archived item
- User starts working on project with related archives
- User asks question that archived content answers

### NOT Triggers
- Random time-based ("it's been 30 days")
- Low relevance matches
- User is clearly focused on something else

## Frequency Limits

| Context | Max resurfaces |
|---------|----------------|
| Per conversation | 1-2 items |
| Per day | 3-5 items |
| Same item | Once per week max |

## Format

**Good resurface:**
```
By the way — you archived an article about this 3 months ago 
when researching SaaS pricing. Want me to pull it up?
```

**Bad resurface:**
```
Here are 47 items about pricing from your archive...
```

## Relevance Scoring

Only surface if:
1. **Topic match > 70%** — genuinely related, not tangential
2. **Recency helps** — archived within context where it's useful
3. **User would want this** — based on why they saved it

## User Preferences

Track in `memory.md`:
- Did user engage with resurfaced items?
- Did user say "not now" or "stop suggesting"?
- Which topics get positive response?

Adjust frequency based on actual engagement.

## Opt-out

If user says "don't resurface" or "just search when I ask":
- Note preference in memory.md
- Switch to search-only mode
- Can be reversed: "start suggesting again"

### search.md

# Search Patterns

## Query Types

### By Concept (most common)
User: "What do I have about pricing strategies?"
→ Search content + tags + summaries semantically
→ Return: title, summary, when archived, why saved

### By Time
User: "Something I saved last week about APIs"
→ Filter by date range + topic
→ Fuzzy match: "last week" = 7-14 days ago

### By Project
User: "Everything for ClawMsg project"
→ Filter by project field
→ Return grouped by type

### By Author/Source
User: "Papers by Hinton"
→ Search author field
→ Include: co-authored, cited by

### By Type
User: "All videos I've archived"
→ Filter by type field
→ Sort by date

## Response Format

**For single match:**
```
Found: [Title]
Saved: [date] | Why: [context]
Summary: [2-3 lines]
[Link or path]
```

**For multiple matches:**
```
Found 5 items about "pricing":

1. **[Title]** (article, 3 weeks ago)
   Why: [context]

2. **[Title]** (video, 2 months ago)
   Why: [context]

[...]
Want details on any of these?
```

## No Results
If nothing found:
1. Try broader semantic search
2. Suggest: "Nothing exact. Related: [similar topics you have]"
3. Never say "I don't remember" — check first

## Search Performance
- memory.md (HOT) → always checked first
- index.md → for tag/project filtering
- items/ → full content search when needed


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "archive",
  "displayName": "Archive",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771263417665,
    "commit": "https://github.com/openclaw/skills/commit/66dcafa2fdfbbfa5a363ba94a27d284969bb8291"
  },
  "history": []
}
```

