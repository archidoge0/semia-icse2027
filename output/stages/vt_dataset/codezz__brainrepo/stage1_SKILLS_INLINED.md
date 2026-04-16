---
name: brainrepo
description: >
  Your personal knowledge repository — capture, organize, and retrieve everything using PARA + Zettelkasten.
  Triggers on: "save this", "remember", "note", "capture", "brain dump", daily/weekly
  reviews, searching stored knowledge, managing projects/areas/people. Works with any AI agent that reads
  markdown. Stores everything as .md files in a Git repo for Obsidian, VS Code, or any editor.
---

# BrainRepo

Your personal knowledge repository. Capture fast, organize automatically, retrieve instantly.

## Brain Location

**Fixed path:** `~/Documents/brainrepo/`

This is not configurable. All brain data lives here.

## First Run Check

**Before any action**, check if brainrepo is initialized:

1. Check if `~/Documents/brainrepo/` exists with expected structure (Inbox/, Projects/, Areas/)
2. If NOT found → **Run onboarding automatically**
3. If found → Proceed with user request

## Onboarding

Triggers automatically on first interaction, or when user says "set up brainrepo":

1. Create brain at `~/Documents/brainrepo/`
2. Create the folder structure:

```bash
mkdir -p <path>/{Inbox,Projects,Areas/personal-growth,Areas/family,Notes,Resources,Journal,People,Tasks,Archive}
```

3. Create initial files from templates in `assets/templates/`:
   - `Tasks/index.md` — task hub
   - `Areas/personal-growth/index.md` — personal growth area
   - `Areas/family/index.md` — family area

4. Initialize git (optional):
```bash
cd <path> && git init && git add -A && git commit -m "init: brainrepo"
```

5. Confirm setup and show quick start commands

## Core Concept

**DUMP → PROCESS → RETRIEVE**

1. **Dump** — Capture everything to Inbox/ (don't organize yet)
2. **Process** — Evening review: Inbox → permanent home
3. **Retrieve** — Ask AI to find anything

## Repository Structure

```
brainrepo/
├── Inbox/          # Quick capture (clear daily)
├── Projects/       # Active work with deadlines
├── Areas/          # Ongoing responsibilities (no deadline)
├── Notes/          # Permanent atomic knowledge
├── Resources/      # External links, articles, references
├── Journal/        # Daily notes (YYYY-MM-DD.md)
├── People/         # One note per person
├── Tasks/          # Centralized task tracking
└── Archive/        # Completed projects
```

See [references/structure.md](references/structure.md) for detailed breakdown.

## Capture Rules

### What to Capture (Immediately)

| Type | Destination | Example |
|------|-------------|---------|
| Quick thought | `Inbox/` | "Maybe we should..." |
| Decision made | `Inbox/` or `Notes/` | "Decided to use Next.js" |
| Person info | `People/` | New contact or update |
| Project update | `Projects/<name>/` | Meeting notes, progress |
| Task/Todo | `Tasks/index.md` | "Need to finish X" |
| Link/Article | `Resources/` or `Inbox/` | URL with context |
| Personal growth | `Areas/personal-growth/` | Health, habits, learning |
| Family info | `Areas/family/` | Important dates, notes |

### What NOT to Capture

- Casual chat without information value
- Temporary queries ("what time is it")
- Information easily searchable online

## Note Format

Every note uses minimal frontmatter:

```markdown
---
created: YYYY-MM-DD
tags: [tag1, tag2]
related: ["[[Other Note]]"]
---

# Title

Content here. Link to [[Related Notes]] freely.
```

Use templates from `assets/templates/` when creating new notes.

## Daily Workflow

### During Day
- Dump everything to `Inbox/`
- Don't organize — just capture

### Evening (5-10 min)
Process Inbox/:
1. Each item → permanent home or delete
2. Update `Journal/YYYY-MM-DD.md` with summary
3. `git commit -am "daily processing"`

## Weekly Review (Sunday, 15 min)

1. Review all Projects/ — still active?
2. Check Areas/ — anything neglected?
3. Move completed projects to Archive/
4. Update `Tasks/index.md`

See [references/workflows.md](references/workflows.md) for detailed workflows.

## Commands

| User says | Action |
|-----------|--------|
| "Set up brainrepo" | Run onboarding, create structure |
| "Save this: [text]" | Capture to Inbox/ |
| "New project: [name]" | Create Projects/name/ with template |
| "Add person: [name]" | Create People/name.md with template |
| "What do I know about X?" | Search & retrieve |
| "Daily review" | Process Inbox/, update Journal/ |
| "Weekly review" | Full system review |

## Linking

Use `[[wiki-links]]` to connect notes:

```markdown
Met with [[People/john]] about [[Projects/acme/index|ACME Project]].
Relevant insight: [[Notes/negotiation-tactics]]
```

## Projects vs Areas

| Projects | Areas |
|----------|-------|
| Have deadlines | No end date |
| Can be "done" | Maintained forever |
| Specific outcome | Standard to uphold |

## File Naming

- Folders: `kebab-case/`
- Files: `kebab-case.md`
- Dates: `YYYY-MM-DD.md`
- People: `firstname-lastname.md`

## References

- [Structure Guide](references/structure.md) — Detailed folder breakdown
- [Workflows](references/workflows.md) — Daily/weekly/monthly workflows
- [Templates](assets/templates/) — Note templates

## [Additional Markdown]

### assets/templates/daily.md

---
created: {{date}}
tags: [journal]
---

# {{date}}

## Captured Today

- Item 1
- Item 2

## Progress

- [[Projects/project-name/index|Project]]: What was done

## Tasks Completed

- [x] Task 1
- [x] Task 2

## Reflections

Optional thoughts about the day.

### assets/templates/note.md

---
created: {{date}}
tags: []
related: []
---

# {{Note Title}}

## Summary

One-paragraph summary of the concept.

## Details

Main content here. Explain the idea fully.

## Examples

- Example 1
- Example 2

## Related

- [[Notes/related-concept]]
- [[Resources/source-material]]

## Sources

- [Source](url)

### assets/templates/person.md

---
created: {{date}}
tags: [person]
related: []
---

# {{Person Name}}

Brief description of who they are.

## Relationship

- **Met:** Where/how you met
- **Role:** What they do
- **Context:** Professional/personal relationship

## Contact

- **Email:** 
- **Phone:** 
- **LinkedIn:** 
- **Twitter:** 

## Notes

Key things to remember about this person.

## Interaction Log

### {{date}}
- Initial contact/meeting

### assets/templates/project.md

---
created: {{date}}
status: active
deadline: 
tags: [project]
related: []
---

# {{Project Name}}

## Overview

Brief description of what this project is about.

## Goals

- [ ] Goal 1
- [ ] Goal 2
- [ ] Goal 3

## Key People

- [[People/person-name]] — Role

## Status

**Current:** Just started

**Next Actions:**
- [ ] First action item

## Resources

- [Link](url) — Description

## Log

### {{date}}
- Project created

### assets/templates/resource.md

---
created: {{date}}
tags: [resource]
source: {{url}}
related: []
---

# {{Title}}

**Source:** [Original]({{url}})

## Why It's Useful

Why you saved this and when to reference it.

## Key Takeaways

1. First key point
2. Second key point
3. Third key point

## Quotes

> Notable quote from the source

## Related

- [[Notes/related-concept]]
- [[Projects/relevant-project/index]]

### references/structure.md

# BrainRepo Structure Guide

Detailed breakdown of every folder and when to use it.

## Directory Tree

```
brainrepo/
│
├── Inbox/                          # Temporary capture zone
│   └── *.md                        # Unprocessed notes (clear daily)
│
├── Projects/                       # Active work with deadlines
│   └── <project-name>/
│       ├── index.md               # Project overview & status
│       ├── meetings/              # Meeting notes
│       └── *.md                   # Project-specific notes
│
├── Areas/                          # Ongoing responsibilities
│   ├── personal-growth/
│   │   ├── index.md              # Overview, current goals
│   │   ├── health.md             # Fitness, nutrition, medical
│   │   ├── habits.md             # Habit tracking
│   │   ├── learning.md           # Courses, books, skills
│   │   └── career.md             # Career goals, development
│   ├── family/
│   │   ├── index.md              # Overview
│   │   ├── important-dates.md    # Birthdays, anniversaries
│   │   └── traditions.md         # Family rituals
│   └── <area-name>/
│       └── *.md
│
├── Notes/                          # Atomic knowledge (Zettelkasten)
│   └── <note-name>.md             # One idea per note
│
├── Resources/                      # External references
│   ├── articles/                  # Saved articles
│   ├── books/                     # Book notes
│   ├── tools/                     # Tool documentation
│   └── *.md                       # General resources
│
├── Journal/                        # Daily notes
│   └── YYYY-MM-DD.md              # One file per day
│
├── People/                         # Relationship tracking
│   └── <firstname-lastname>.md    # One file per person
│
├── Tasks/                          # Task management
│   └── index.md                   # All tasks, linked to projects
│
└── Archive/                        # Completed/inactive items
    ├── projects/                  # Archived projects
    └── areas/                     # Archived areas
```

## Folder Details

### Inbox/

**Purpose:** Quick capture without friction. Brain dump zone.

**Rules:**
- Anything goes here first
- No organization required
- Clear DAILY during evening processing
- If something sits >3 days, either process or delete

**Example files:**
- `random-thought-2026-02-04.md`
- `meeting-note-quick.md`
- `idea-for-later.md`

---

### Projects/

**Purpose:** Active work with specific outcomes and deadlines.

**Rules:**
- Each project gets its own folder
- Must have an `index.md` with overview
- Move to Archive/ when complete
- Link to relevant People/ and Notes/

**When to create a project:**
- Has a clear deliverable
- Has a deadline (even if fuzzy)
- Requires multiple actions
- Will eventually be "done"

**Example structure:**
```
Projects/
├── website-redesign/
│   ├── index.md          # Goals, status, timeline
│   ├── requirements.md   # Specs
│   └── meetings/
│       └── 2026-02-04.md
└── book-writing/
    ├── index.md
    ├── outline.md
    └── chapters/
```

---

### Areas/

**Purpose:** Ongoing responsibilities without deadlines.

**Rules:**
- Maintained forever, never "complete"
- Standards to uphold, not goals to achieve
- Review monthly for neglected areas
- Keep minimal — don't over-create

**Core Areas (recommended):**
- `personal-growth/` — health, learning, habits, career
- `family/` — relationships, important dates

**When to create an area:**
- Ongoing responsibility
- No end date
- Regular attention needed
- Not a project (no deliverable)

---

### Notes/

**Purpose:** Permanent atomic knowledge. Zettelkasten-style.

**Rules:**
- One idea per note
- Heavily linked with `[[wikilinks]]`
- Evergreen — update as knowledge grows
- Not project-specific (that goes in Projects/)

**Good for:**
- Concepts and mental models
- Lessons learned
- Frameworks and methodologies
- Insights that apply broadly

**Example notes:**
- `compound-interest.md`
- `negotiation-tactics.md`
- `startup-lessons.md`
- `writing-tips.md`

---

### Resources/

**Purpose:** External content worth saving.

**Rules:**
- Always include source URL
- Add why it's valuable
- Summarize key points
- Can be organized in subfolders

**Subfolders:**
- `articles/` — saved articles
- `books/` — book notes & highlights
- `tools/` — software & tool docs
- `courses/` — course notes

---

### Journal/

**Purpose:** Daily chronological record.

**Rules:**
- One file per day: `YYYY-MM-DD.md`
- Created during evening processing
- Links to what was captured/processed
- Personal reflections optional

**Template:**
```markdown
---
created: YYYY-MM-DD
tags: [journal]
---

# YYYY-MM-DD

## Captured Today
- [[Inbox/idea-x]] → moved to [[Notes/concept]]
- New person: [[People/john-doe]]

## Progress
- [[Projects/website/index|Website]]: Finished homepage

## Reflections
Optional thoughts about the day.
```

---

### People/

**Purpose:** Track relationships and interactions.

**Rules:**
- One file per person: `firstname-lastname.md`
- Record how you met, context
- Log significant interactions
- Link to shared projects

**Template:**
```markdown
---
created: YYYY-MM-DD
tags: [person, colleague]
related: ["[[Projects/acme/index|ACME]]"]
---

# John Doe

Brief description of who they are.

## Relationship
- **Met:** Where/when
- **Role:** What they do
- **Context:** How you know them

## Interaction Log

### YYYY-MM-DD
- Topic discussed
- Follow-up needed
```

---

### Tasks/

**Purpose:** Centralized task tracking.

**Rules:**
- Main file: `index.md`
- Tasks linked to projects where relevant
- Use `- [ ]` checkbox format
- Review weekly

**Format:**
```markdown
# Tasks

## Inbox (Unsorted)
- [ ] Random task

## By Project
### [[Projects/website/index|Website]]
- [ ] Design homepage
- [x] Set up hosting

## Waiting For
- [ ] Response from John about X
```

---

### Archive/

**Purpose:** Completed or inactive items.

**Rules:**
- Move completed projects here
- Maintains history without clutter
- Can search when needed
- Subfolders mirror active structure

## Decision Tree

```
New information arrives
│
├─ Is it about an active project?
│  YES → Projects/<project>/
│
├─ Is it about a person?
│  YES → People/<person>.md
│
├─ Is it about personal growth (health, habits, learning, career)?
│  YES → Areas/personal-growth/
│
├─ Is it about family?
│  YES → Areas/family/
│
├─ Is it a task/todo?
│  YES → Tasks/index.md (+ project link if relevant)
│
├─ Is it external content (article, link)?
│  YES → Resources/
│
├─ Is it reusable knowledge (concept, lesson)?
│  YES → Notes/
│
├─ Is it a daily reflection?
│  YES → Journal/YYYY-MM-DD.md
│
└─ Not sure?
   → Inbox/ (process later)
```

### references/workflows.md

# BrainRepo Workflows

Step-by-step guides for common operations.

## Daily Workflow

### Morning Start (Optional, 2 min)

1. Open `Tasks/index.md`
2. Review today's priorities
3. Check yesterday's `Journal/` for context

### During the Day

**Rule: Don't organize, just capture.**

When something comes up:
1. Create note in `Inbox/` or tell AI: "Save this: [content]"
2. Don't think about where it goes
3. Move on with your day

### Evening Processing (5-10 min)

**Goal: Empty Inbox/, update Journal/**

```
For each item in Inbox/:
│
├─ Is it actionable?
│  ├─ YES, for a project → Move to Projects/<project>/
│  ├─ YES, standalone task → Add to Tasks/index.md
│  └─ NO → Continue below
│
├─ Is it reference material?
│  ├─ About a person → Move to People/
│  ├─ External content → Move to Resources/
│  ├─ Reusable knowledge → Move to Notes/
│  └─ Area-related → Move to Areas/<area>/
│
├─ Is it worth keeping?
│  ├─ YES → Move to appropriate location
│  └─ NO → Delete it
│
└─ Still not sure?
   → Leave in Inbox/ for tomorrow (max 3 days)
```

After processing:
1. Create/update `Journal/YYYY-MM-DD.md`
2. Commit: `git add -A && git commit -m "daily: $(date +%Y-%m-%d)"`
3. Push: `git push`

---

## Weekly Review (Sunday, 15-20 min)

### 1. Get Clear (5 min)

- [ ] Process all remaining Inbox items
- [ ] Review Tasks/index.md — update statuses
- [ ] Check calendar for upcoming commitments

### 2. Get Current (5 min)

**Projects:**
- [ ] Review each project in Projects/
- [ ] Update status in each index.md
- [ ] Archive completed projects

**Areas:**
- [ ] Scan Areas/ — anything neglected?
- [ ] Any area needs more attention this week?

### 3. Get Creative (5 min)

- [ ] Review Notes/ — any new connections?
- [ ] Any ideas for new projects?
- [ ] Update priorities for next week

### 4. Commit

```bash
git add -A
git commit -m "weekly review: $(date +%Y-%m-%d)"
git push
```

---

## Monthly Review (1st of month, 30 min)

### Review

- [ ] Read through last month's Journal/ entries
- [ ] Celebrate wins
- [ ] Note lessons learned

### Maintain

- [ ] Archive stale projects (no activity >30 days)
- [ ] Review People/ — anyone to follow up with?
- [ ] Clean up Resources/ — still relevant?

### Plan

- [ ] Set 1-3 focus areas for the month
- [ ] Create new projects if needed
- [ ] Update Areas/ goals

---

## Capture Workflows

### Quick Thought Capture

```
You: "Save this: [thought]"
AI: Creates Inbox/thought-YYYY-MM-DD-HHMM.md
```

### New Project

```
You: "New project: [name]"
AI: 
  1. Creates Projects/<name>/
  2. Creates Projects/<name>/index.md with template
  3. Optionally links to People/ and Notes/
```

**Project index.md template:**
```markdown
---
created: YYYY-MM-DD
status: active
deadline: YYYY-MM-DD
tags: [project]
related: []
---

# Project Name

## Overview
What this project is about.

## Goals
- [ ] Goal 1
- [ ] Goal 2

## Status
Current status and next actions.

## Log
### YYYY-MM-DD
- Created project
```

### New Person

```
You: "Add person: [name], [context]"
AI:
  1. Creates People/<name>.md
  2. Fills template with context
  3. Links to relevant projects
```

### Save Link/Article

```
You: "Save this link: [URL] - [why it's useful]"
AI:
  1. Creates Resources/articles/<title>.md
  2. Includes URL, summary, and your note
```

---

## Search & Retrieval

### Find by Topic

```
You: "What do I know about [topic]?"
AI:
  1. Searches Notes/, Projects/, Resources/
  2. Returns relevant excerpts
  3. Shows connections
```

### Find by Person

```
You: "What's my history with [person]?"
AI:
  1. Reads People/<person>.md
  2. Finds mentions in Journal/, Projects/
  3. Summarizes relationship
```

### Find by Date Range

```
You: "What did I capture last week?"
AI:
  1. Reads Journal/ for date range
  2. Lists items processed
  3. Summarizes activity
```

---

## Git Workflows

### Daily Commit

```bash
git add -A
git commit -m "daily: $(date +%Y-%m-%d)"
git push
```

### After Specific Changes

```bash
# New project
git commit -m "add: project [name]"

# New person
git commit -m "add: person [name]"

# Processing
git commit -m "process: inbox"

# Review
git commit -m "review: weekly"
```

### Sync Across Devices

```bash
# Before starting work
git pull

# After finishing work
git add -A && git commit -m "sync" && git push
```

---

## Linking Best Practices

### Within Notes

```markdown
This relates to [[Notes/concept-name]].
See also [[Notes/another-concept]].
```

### To People

```markdown
Discussed with [[People/john-doe]].
Team: [[People/jane-smith]], [[People/bob-wilson]]
```

### To Projects

```markdown
Part of [[Projects/website/index|Website Redesign]].
Backlog for [[Projects/mobile-app/index|Mobile App]].
```

### In Journal

```markdown
## Today's Progress
- [[Projects/website/index|Website]]: Finished header
- Met with [[People/john-doe]] about launch
- New insight: [[Notes/user-onboarding]]
```

---

## Maintenance Workflows

### Archive a Project

1. Move `Projects/<name>/` to `Archive/projects/<name>/`
2. Update any links pointing to it
3. Commit: `git commit -m "archive: project [name]"`

### Merge Duplicate Notes

1. Identify duplicates in Notes/
2. Combine content into one note
3. Update links to point to merged note
4. Delete duplicate
5. Commit

### Clean Stale Resources

1. Review Resources/ quarterly
2. Delete irrelevant items
3. Update or archive outdated content
4. Commit: `git commit -m "cleanup: resources"`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "codezz",
  "slug": "brainrepo",
  "displayName": "BrainRepo",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770222875327,
    "commit": "https://github.com/clawdbot/skills/commit/1b64d64bd2062a69f12bd4bb646a61fdce19298b"
  },
  "history": []
}
```

