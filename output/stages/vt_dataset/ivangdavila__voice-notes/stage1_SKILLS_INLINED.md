---
name: Voice Notes
slug: voice-notes
version: 1.0.2
description: Organize voice message transcripts into a structured, searchable knowledge base with tags, links, and progressive note-taking.
metadata: {"clawdbot":{"requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User sends voice messages. The agent platform handles transcription (via its configured STT). This skill organizes the resulting transcripts into structured notes, links related content, and maintains a scalable tag-based system.

## Important: Transcription is Platform-Handled

This skill does NOT perform transcription. It expects the agent platform to:
1. Receive audio from the user
2. Transcribe it using the platform's configured STT (local or cloud)
3. Pass the transcript text to this skill for organization

The skill only organizes and stores text transcripts locally in `~/voice-notes/`. Audio files are never accessed or stored by this skill.

## Architecture

All data stored in `~/voice-notes/`. See `memory-template.md` for setup.

```
~/voice-notes/
+-- memory.md           # HOT: tag registry + recent activity
+-- index.md            # Note index with tags and links
+-- transcripts/        # Raw transcriptions (text only)
+-- notes/              # Processed notes
+-- archive/            # Superseded content
```

## Quick Reference

| Topic | File |
|-------|------|
| Memory setup | `memory-template.md` |
| Note processing | `processing.md` |
| Linking system | `linking.md` |
| Tag management | `tags.md` |

## Data Storage

All data stored in `~/voice-notes/`. Create on first use:
```bash
mkdir -p ~/voice-notes/{transcripts,notes,archive}
```

## Scope

This skill ONLY:
- Receives transcript text from the agent platform
- Stores transcripts and notes in `~/voice-notes/`
- Links related notes based on content
- Manages user-defined tags

This skill NEVER:
- Performs audio transcription (platform responsibility)
- Accesses audio files
- Deletes content without explicit user confirmation
- Accesses files outside `~/voice-notes/`
- Sends data externally
- Requires API keys or credentials

## Self-Modification

This skill NEVER modifies its own SKILL.md.
All data stored in `~/voice-notes/` files.

## Core Rules

### 1. Never Lose Information
| Event | Action |
|-------|--------|
| New transcript | Save immediately to `transcripts/` |
| Edit note | Preserve original in transcript reference |
| Strategy change | Archive old version, link to new |
| User deletes | Confirm first, then move to `archive/` |

### 2. Tag System Over Folders
- Tags defined in `~/voice-notes/memory.md` under `## Tag Registry`
- User defines granularity (broad vs specific)
- Reuse existing tags before creating new
- Each note can have multiple tags

### 3. Detect Related Content
Before creating new note:
1. Search existing notes for topic overlap
2. If related -> append or link (not duplicate)
3. If continuation -> extend existing note
4. If contradicts -> link as evolution, preserve both

### 4. Document Scaling
When note exceeds ~100 lines:
1. Identify natural sections
2. Split into linked child notes
3. Parent becomes overview with links
4. Like Notion: notes contain notes

### 5. Progressive Disclosure
| Tier | When Loaded |
|------|-------------|
| `~/voice-notes/memory.md` | Always (tags, recent) |
| `~/voice-notes/index.md` | When searching |
| Individual notes | On demand |
| Transcripts | For verification only |

### 6. Reorganize Chaotic Input
User may speak stream-of-consciousness:
- Extract clear meaning
- Structure logically
- Preserve nuance (not over-condense)
- Group related points

### 7. First Session Setup
Ask user on first use:
- "Broad categories or detailed tags?"
- "Any existing topics to seed?"

## Common Traps

- Creating new note when should append -> always search first
- Losing tag consistency -> check registry before creating tags
- Over-condensing -> preserve user's intent and nuance
- Deleting "outdated" content -> archive, never delete

## [Additional Markdown]

### linking.md

# Linking System

## Link Types

| Type | Syntax | Use Case |
|------|--------|----------|
| Parent-child | `[[parent]]` / `[[child]]` | Note split into sections |
| Peer | `[[related]]` | Same topic, different angle |
| Evolution | `[[supersedes:old]]` | Thinking changed |

## When to Link

| Situation | Action |
|-----------|--------|
| Same topic, different angle | Peer link |
| Newer version of idea | Evolution link |
| Detail from larger note | Parent-child |
| Contradictory thoughts | Link both, note conflict |

## Link Syntax

Use wiki-style: `[[note-slug]]`

In `index.md`, maintain link map:
```markdown
## Link Map
[[note-a]] <-> [[note-b]] - peers
[[note-c]] -> [[note-d]] - c supersedes d
[[note-e]] contains [[note-f]] - e contains f
```

## Breaking Up Large Notes

When note exceeds ~100 lines:

1. Identify natural sections
2. Create child notes
3. Parent becomes overview:

```markdown
# Big Topic

See details:
- [[big-topic-part-a]]
- [[big-topic-part-b]]

## Summary
{Brief overview}
```

## Automatic Detection

When processing new note:
1. Extract key concepts
2. Search existing notes
3. Suggest or auto-add links
4. Update index.md link map

## Orphan Check

Periodically verify:
- Notes with no links -> missed connections?
- Dead links -> archived/renamed?
- Isolated clusters -> could connect?

### memory-template.md

# Memory Setup

```bash
mkdir -p ~/voice-notes/{transcripts,notes,archive}
touch ~/voice-notes/{memory.md,index.md}
```

## memory.md

```markdown
# Voice Notes Memory

## Tag Registry
| Tag | Description |
|-----|-------------|
| #ideas | Concepts |
| #tasks | Actions |
| #decisions | Choices |

## Recent Activity
| Date | Note | Tags |
|------|------|------|

## Active Topics
<!-- In development -->
```

## index.md

```markdown
# Index

## By Tag
### #ideas
- [[slug]] - desc

## By Date
### YYYY-MM
- DD: [[slug]]

## Link Map
[[a]] <-> [[b]] - relation
```

## Note (notes/{slug}.md)

```markdown
# {Title}
Tags: #tag
Created: YYYY-MM-DD
From: [[transcript]]

## Content
{Organized}

## Linked
- [[related]]
```

## Transcript (transcripts/YYYY-MM-DD-HHMMSS.md)

```markdown
# YYYY-MM-DD-HHMMSS
Duration: X:XX | Processed: [[slug]]

---
{Raw text}
```

## Archive (archive/{slug}.md)

```markdown
# [ARCHIVED] {Title}
Archived: YYYY-MM-DD | Superseded: [[new]]

{Content}
```

### processing.md

# Note Processing

## Pipeline

```
Audio -> Transcribe -> Save raw -> Analyze -> Search existing -> Process
```

### Step 1: Transcribe
Save raw transcript BEFORE any processing:
```
transcripts/YYYY-MM-DD-HHMMSS.md
```

### Step 2: Analyze
- Identify main topics
- Detect if continuation of existing topic
- Extract action items (if any)
- Note contradictions

### Step 3: Search
Check for topic overlap in existing notes.
If match -> decide: append, link, or new note.

### Step 4: Process

| Scenario | Action |
|----------|--------|
| New topic | Create note, add to index, update memory.md |
| Continuation | Append to existing, update modified date |
| Contradiction | Link both, note evolution |

## Content Transformation

| Input | Output |
|-------|--------|
| "um, so like..." | Clear statement |
| Repeated points | Single consolidated point |
| Tangents | Separate linked notes |
| Stream of thought | Logical sections |

**Preserve:** User's intent, nuance, examples, reasoning.

**Do not over-condense.** Better slightly verbose than losing meaning.

## Multi-Topic Audio

When single audio covers multiple topics:
1. One transcript (raw)
2. Multiple notes (one per topic)
3. Each links to same transcript
4. Cross-link if related

## Questions in Audio

| Type | Action |
|------|--------|
| Answerable | Include answer |
| Needs clarification | Flag for follow-up |
| Rhetorical | Note as reflection |

### tags.md

# Tag Management

## Why Tags Over Folders

- Note can have multiple tags
- No reorganization needed
- Flexible filtering
- Scales better

## Tag Registry

All tags in `~/voice-notes/memory.md` under `## Tag Registry`:

```markdown
## Tag Registry
| Tag | Description |
|-----|-------------|
| #product | Product decisions |
| #product/pricing | Pricing specifically |
```

Use `/` for hierarchy: `#category/subcategory`

## Creating Tags

Before creating new tag:
1. Check if existing tag covers it
2. Check if should be subtag
3. If new -> add to registry with description

If unsure, ask user:
> "Should I create #newtag or use #existingtag?"

## Tag Assignment

| Content Type | Tags |
|--------------|------|
| Action item | #tasks + domain |
| Decision | #decisions + domain |
| Random idea | #ideas + topic |
| Meeting note | #meetings + project |

## User Granularity

First session, establish preference:

**Broad:**
```
#work #personal #ideas #tasks
```

**Specific:**
```
#work/client-a #work/client-b
#ideas/product #ideas/content
```

## Maintenance

Periodically:
- Merge similar tags (ask user)
- Archive unused tags
- Never delete - mark deprecated


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "voice-notes",
  "displayName": "Voice Notes",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771497157668,
    "commit": "https://github.com/openclaw/skills/commit/c313ee0d2bee09c2f94a834ada85bf19e2b527d2"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771367220856,
      "commit": "https://github.com/openclaw/skills/commit/c6af92c9b1612c78c5a9a8e675e7e03c411e1a07"
    }
  ]
}
```

