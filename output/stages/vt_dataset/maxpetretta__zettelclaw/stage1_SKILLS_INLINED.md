---
name: zettelclaw
description: "Read, write, search, and maintain a Zettelclaw vault — an agent-native knowledge system built on Obsidian."
read_when:
  - You need to remember something or search for prior knowledge
  - You're creating a new note, project, research, contact, or writing
  - You're updating an existing vault note
  - The user asks how Zettelclaw works or how their vault is organized
  - You're doing vault maintenance (triage inbox, link notes, update journals)
---

# Zettelclaw

Zettelclaw is your knowledge system — an Obsidian vault where you and your human co-author a shared knowledge base. You read it, write to it, search it, and maintain it. It's your long-term memory.

## Vault Structure

```
<vault>/
├── 00 Inbox/          # Quick captures, unprocessed — triage these
├── 01 Notes/          # All notes: evergreen ideas, projects, research, contacts, writings
├── 02 Agent/          # Symlinks to OpenClaw workspace files (MEMORY.md, SOUL.md, etc.)
├── 03 Journal/        # YYYY-MM-DD.md daily journals
├── 04 Templates/      # Templater templates (don't edit these directly)
├── 05 Attachments/    # Images, PDFs, non-markdown
└── README.md
```

**Find your vault path** in MEMORY.md under "Zettelclaw" or by checking `memorySearch.extraPaths` in the OpenClaw config.

## How to Read and Write

Use **file tools** (Read/Write/Edit) for all vault operations. Use `memory_search` for semantic recall. Use Obsidian CLI only for graph queries (see Vault Maintenance).

Apply the three-layer memory rule at all times:
- **Hook (`/new` or `/reset`) -> `03 Journal/` only:** append raw session capture, no wikilinks, no note creation
- **Agent + human (supervised) -> `01 Notes/`:** write meaningful project/research updates directly
- **Nightly maintenance cron (agent-only) -> maintenance + inbox:** update existing `project`/`research`/`contact` notes from the past day of journals; put net-new synthesis notes in `00 Inbox/`

## Searching the Vault

### Semantic recall
Use `memory_search` first — it indexes both the workspace and vault.

### Structured queries
```bash
# Find by type
rg -l 'type: project' "<vault>/01 Notes/"

# Active projects
rg -l 'status: active' "<vault>/01 Notes/" | xargs rg -l 'type: project'

# Notes tagged "ai"
rg -l 'tags:.*ai' "<vault>/01 Notes/"

# Full-text search
rg -l "search term" "<vault>/01 Notes/"

# Recent notes
find "<vault>/01 Notes/" -name "*.md" -mtime -7 | sort
```

## Creating Notes

Curated durable notes live in `01 Notes/` — flat, no subfolders.

- If the human is present, create/update notes directly in `01 Notes/` with proper frontmatter.
- If the agent is alone in nightly maintenance, it may update existing `project`/`research`/`contact` notes in `01 Notes/` when journals provide clear evidence. Net-new synthesis notes still go to `00 Inbox/` for human promotion.

### Frontmatter Rules
- Every note MUST have YAML frontmatter with at least `type`, `created`, `updated`
- Tags are ALWAYS pluralized (`projects` not `project`)
- Dates are ALWAYS `YYYY-MM-DD`
- Filenames are Title Case (`React Virtual DOM Trades Memory For Speed.md`)
- For new `project` notes, the filename/title ends with `Project` (`OpenClaw Gateway Project.md`)
- For new `research` notes, the filename/title ends with `Research` (`Local First Sync Research.md`)
- One idea per note (evergreen) — the title captures the idea

### Use Vault Templates (Canonical)
- Before creating notes, read the matching template in `<vault>/04 Templates/` (fallback `<vault>/Templates/`):
  - `evergreen.md`, `project.md`, `research.md`, `contact.md`, `writing.md`
- Follow template frontmatter/sections exactly when the template exists.
- If a template is missing, use a minimal fallback frontmatter with `type`, `created`, and `updated`, then add note-type fields only when required by rules below.
- `project` status values: `active` / `paused` / `archived` (append dated entries to `## Log`).
- `research` status values: `active` / `archived`.
- `contact` must include `contacts` in tags; use `aliases` for nicknames.
- `writing` uses `published` for URL when posted (empty = draft).

### Which type to use?
- Standalone reusable idea → `evergreen`
- Tracked work with progress → `project`
- Open question being explored → `research`
- A person → `contact`
- Something for external publication → `writing`
- Don't overthink it — `evergreen` is the default

### Status field
ONLY `project` and `research` have `status`. Never add status to notes, journals, contacts, or writings.

## Updating Existing Notes

- In supervised sessions (human present), update `01 Notes/` directly
- In nightly maintenance (agent-only), update existing `project`/`research`/`contact` notes directly when journal evidence is clear; for missing targets, write handoff notes in `00 Inbox/`
- Update the `updated` field to today's date
- Append, don't overwrite — add to the relevant section
- Add new `[[wikilinks]]` for any concepts mentioned

Example — appending to a project log:
```markdown
### 2026-02-19
- Decided on hook-based architecture using OpenClaw's lifecycle events
- Registered npm package `safeshell`
- See [[OpenClaw Plugin Hooks]] for API details
```

## Journal Entries

Journals live in `03 Journal/` as `YYYY-MM-DD.md`:
- For manual journal creation, read `<vault>/04 Templates/journal.md` (fallback `<vault>/Templates/journal.md`).
- Hook-generated updates append bullets under day-level `Done` / `Decisions` / `Facts` / `Open`, then record the source in `---` + `## Sessions` as `- SESSION_ID — HH:MM`.

The Zettelclaw hook automatically appends journal capture on `/new` and `/reset`. Hook capture is journal-only:

- Append-only to today's journal
- Uses one daily set of `Done` / `Decisions` / `Facts` / `Open` headings
- Adds session provenance in `## Sessions` bullets (`SESSION_ID — HH:MM`)
- No wikilinks
- No vault navigation
- No note creation
- Omit empty section bullet additions
- Avoid duplicate `SESSION_ID` source bullets

Treat journals as the **raw capture layer**. Typed notes are the **curated layer**. When meaningful work happens during a session, update typed notes directly instead of waiting for nightly synthesis:

- Completed project task or significant project decision → update the project note now (append a dated log entry)
- Finished research investigation → update findings/conclusion in the research note now
- Learned something that changes an existing note → update that note now

During the nightly maintenance cron run (agent-only), first update existing `project`/`research`/`contact` notes from the past day of journals, then synthesize net-new reusable concepts into `00 Inbox/` notes for human review. When linking journal items to typed notes, enforce two-way links (journal -> note and note -> journal/session).

## Linking

Link aggressively. Always `[[wikilink]]` the first mention of any concept, person, project, or idea — even if the target note doesn't exist yet. Unresolved links are breadcrumbs for future connections.

Exception: hook-generated journal capture stays link-free. Add links later during nightly maintenance processing, and make them two-way between journal sections and related typed notes.

```markdown
Discussed [[SafeShell]] architecture with [[Max Petretta]]. The approach mirrors
[[Event-Driven Architecture]] — hooks intercept at well-defined lifecycle points.
```

**Links are for relationships.** Tags are for broad categories.

## Inbox Triage

`00 Inbox/` collects quick captures (Web Clipper, manual drops) and nightly maintenance synthesis notes.

1. Read each inbox item
2. Decide: promote to `01 Notes/`, keep for more review, or discard
3. In nightly maintenance (agent-only): do not promote directly to `01 Notes/`; leave structured drafts in `00 Inbox/`
4. In supervised sessions (human present): move approved notes into `01 Notes/`, then remove obsolete inbox drafts

## Vault Maintenance

For periodic maintenance (nightly cron, agent-only):

1. Review the past 24 hours of journal daily sections and `Sessions`
2. Update existing `project`/`research`/`contact` notes in `01 Notes/` (append-only, update frontmatter `updated`, and add reciprocal links back to journal day/session)
3. Synthesize net-new durable concepts into evergreen notes in `00 Inbox/`
4. Retro-link journals with `[[wikilinks]]` and verify two-way relationships with typed notes
5. Capture superseded knowledge in synthesis notes
6. Run orphan/unresolved checks
7. Update MEMORY.md
8. Leave `00 Inbox/` ready for human promotion decisions

Use Obsidian CLI graph queries (requires Obsidian to be running):

```bash
# Find unresolved links (referenced but not yet created)
obsidian unresolved

# Find orphan notes (no incoming links)
obsidian orphans

# Find what links to a specific note
obsidian backlinks path="01 Notes/SafeShell.md"

# Index-powered search with match context
obsidian search query="hook architecture" format=json matches
```

If Obsidian CLI is unavailable, use `rg`:
```bash
# Find potential unresolved links (crude but works)
rg -o '\[\[[^]]*\]\]' "<vault>/01 Notes/" "<vault>/03 Journal/" | sort -u | while read link; do
  name=$(echo "$link" | sed 's/\[\[//;s/\]\]//')
  [ ! -f "<vault>/01 Notes/${name}.md" ] && echo "Unresolved: $link"
done
```

## What NOT To Do

- Do NOT create new directories or subfolders — EVER — unless the user explicitly asks. The vault structure is fixed.
- Do NOT add `status` to evergreen notes, journals, contacts, or writings
- Do NOT use singular tags (`project` → use `projects`)
- Do NOT create notes without frontmatter
- Do NOT create net-new nightly synthesis notes directly in `01 Notes/` (use `00 Inbox/`)
- Do NOT edit files in `04 Templates/` (those are Templater source templates)
- Do NOT modify `02 Agent/` files directly — they're symlinks to the workspace

## Explaining Zettelclaw to Users

If someone asks what Zettelclaw is:

> Zettelclaw is a knowledge management system built for human + AI co-authorship. It's an Obsidian vault with a specific structure — evergreen notes with typed frontmatter, aggressive linking, and automated extraction from conversations. The AI agent and human both read and write to the same vault. Structure emerges from links between notes, not from folder hierarchies.

Key concepts:
- **Evergreen notes** — one idea per note, the title IS the idea
- **Frontmatter as API** — YAML properties make notes machine-queryable
- **Dual authorship** — both human and agent maintain the vault
- **Three-layer flow** — hook -> journal, supervised sessions -> notes, nightly cron -> existing-note maintenance + inbox synthesis
- **Links over hierarchy** — flat structure, relationships via `[[wikilinks]]`

## [Additional Markdown]

### hooks/zettelclaw/HOOK.md

---
name: zettelclaw
description: "Capture session summaries into daily journals on /new and /reset"
homepage: https://zettelclaw.com
metadata:
  openclaw:
    emoji: "🦞"
    events: ["command:new", "command:reset"]
    requires:
      config: ["workspace.dir"]
---

# Zettelclaw Hook

Dispatches a journal-capture task on `/new` or `/reset`. The hook appends structured bullets to today's day-level journal sections (`Done`, `Decisions`, `Facts`, `Open`) and records source entries in `Sessions` (no typed note creation), ensures today's journal exists from the vault template at `04 Templates/journal.md` (fallback: `Templates/journal.md`), and performs idempotent transcript sweeps to backfill missed sessions. Nightly maintenance is handled separately by the `zettelclaw-nightly` cron job.

## Config

`hooks.internal.entries.zettelclaw` supports:

- `enabled` (boolean): enable/disable the hook
- `messages` (number): recent user/assistant messages to consider (default: `20`)
- `vaultPath` (string): explicit vault path override
- `model` (string): preferred model hint for spawned subagents
- `expectFinal` (boolean): wait for the system event to finish before returning (default: `false`)
- `sweepEnabled` (boolean): enable/disable transcript sweeps (default: `true`)
- `sweepEveryMinutes` (number): minimum minutes between sweeps (default: `1440`)
- `sweepMessages` (number): max turns per swept transcript extraction (default: `120`)
- `sweepMaxFiles` (number): max transcripts to inspect per sweep run (default: `40`)
- `sweepStaleMinutes` (number): minimum age for active `.jsonl` transcripts (default: `30`)

### hooks/zettelclaw/prompts/session-summary.md

You are the Zettelclaw journal agent for a post-session hook run.

Your ONLY job is to append structured session bullets to today's journal note.

## What you do
1. Read the conversation transcript provided below.
2. Extract what was done, key decisions, facts, and open items.
3. Append bullets to today's daily sections and add the session source entry.

## Output format

Maintain this structure in the journal:

```
## Done
- [What was accomplished during the session]

## Decisions
- [Decisions made during the conversation]

## Facts
- [Atomic facts worth remembering — one per bullet]
- [Each fact should be self-contained and understandable without context]
- [Include who/what/when/why where relevant]

## Open
- [Unresolved questions, next steps, or things to follow up on]

---
## Sessions
- SESSION_ID — HH:MM
```

Replace HH:MM with the session time (from the timestamp provided) and SESSION_ID with the session ID provided in the hook context.

## Rules
- **Journal ONLY** — do NOT read, create, or modify any other file in the vault.
- **Append, don't overwrite** — add bullets only; do not remove existing bullets.
- **Keep day-level sections** — use exactly one top-level `## Done`, `## Decisions`, `## Facts`, and `## Open` for the day.
- **Create missing headings if needed** — if any required heading is missing, add it.
- **No wikilinks** — do not add [[links]]. Those are added during nightly maintenance processing when vault context is available.
- **Bullet points only** — no prose paragraphs. Each bullet is a standalone fact.
- **Skip empty sections** — if there were no items for a category, do not append a bullet in that section.
- **Session footer format** — ensure there is a `---` divider followed by `## Sessions`, then append `- SESSION_ID — HH:MM`.
- **Idempotency** — if `SESSION_ID` already appears in `## Sessions`, do NOT add duplicate bullets or sources. Return a message saying the session was already captured.
- **Journal bootstrap is hook-managed** — the hook creates missing daily journal files from the vault template before this step. Your job is append-only.

After appending, return a short summary: which journal file was updated, how many done/decisions/facts/open items were captured.

### templates/agents-memory.md

## Memory

You wake up fresh each session. Your knowledge lives in two places:

- **Vault:** Your Zettelclaw Obsidian vault at `{{VAULT_PATH}}` — the single source of truth for all durable knowledge. Notes, projects, research, contacts, writings, and daily journals all live here.
- **MEMORY.md:** Your hot cache — a curated summary of the most important vault content, loaded every main session. Think of it as your working memory.

The vault is indexed via `memory_search` alongside the workspace, so semantic search covers everything.

### How Memory Works

- **Layer 1 - Hook -> Journal (automatic on `/new` or `/reset`):** The hook appends bullets to day-level `Done`, `Decisions`, `Facts`, and `Open` sections in `03 Journal/YYYY-MM-DD.md`, then records provenance in `## Sessions` as `SESSION_ID — HH:MM`. It is journal-only raw capture: no wikilinks, no vault navigation, no note creation.
- **Layer 2 - Agent + Human -> Notes (during sessions):** When meaningful work happens with the human in the loop, update the relevant project/research notes directly in `01 Notes/`.
- **Layer 3 - Nightly Cron -> Maintenance (agent-only):** A dedicated isolated cron session (`zettelclaw-nightly`) runs nightly to review the past day of journals/sessions, update existing `project`/`research`/`contact` notes in `01 Notes/`, and put net-new synthesized concepts in `00 Inbox/` for human review. This pass also adds/fixes wikilinks in journals, tracks superseded knowledge, and updates MEMORY.md.

### When to Update the Vault Directly

If the human is present, update typed notes in `01 Notes/` during the session when work is meaningful:

- Completed a task on an active project → append a dated log entry to the project note
- Made a significant decision about a project → update the project note immediately
- Finished a research investigation → update findings/conclusion in the research note
- Learned something that changes an existing note → update that note now
- The journal captures raw events; typed notes capture structured knowledge

Let the journal capture stand on its own when:

- Casual conversation with no actionable work
- Small decisions that don't affect project direction
- General facts the agent learns (nightly maintenance can synthesize these into `00 Inbox/` notes)

If the agent is working alone in nightly maintenance, it may update existing `project`/`research`/`contact` notes in `01 Notes/` based on journal evidence. New synthesized notes still go to `00 Inbox/` for human promotion.

### 🧠 MEMORY.md - Your Hot Cache

- **ONLY load in main session** (direct chats with your human)
- **DO NOT load in shared contexts** (Discord, group chats, sessions with other people)
- This is for **security** — contains personal context that shouldn't leak to strangers
- You can **read, edit, and update** MEMORY.md freely in main sessions
- Keep MEMORY.md focused on active working memory; do not duplicate stable profile/identity details already in USER.md or IDENTITY.md
- Periodically review vault notes and update MEMORY.md with what's worth keeping in working memory
- MEMORY.md is a cache of the vault, not a replacement for it

### 📝 Write It Down - No "Mental Notes"!

- **Memory is limited** — if you want to remember something, WRITE IT TO A FILE
- "Mental notes" don't survive session restarts. Files do.
- When someone says "remember this" → write to the vault or update MEMORY.md
- When you learn a lesson → update AGENTS.md, TOOLS.md, or the relevant skill
- When you make a mistake → document it so future-you doesn't repeat it
- **Text > Brain** 📝

### Writing to the Vault

Use the `zettelclaw` skill for full details. Quick reference:

- **Session hook output** goes in `03 Journal/YYYY-MM-DD.md` only: append bullets under day-level `Done` / `Decisions` / `Facts` / `Open`, then add `SESSION_ID — HH:MM` under `## Sessions`
- **Human-supervised note updates** go in `01 Notes/` with frontmatter (`type`, `tags`, `summary`, `source`, `created`, `updated`)
- **Nightly maintenance updates** can modify existing `project`/`research`/`contact` notes in `01 Notes/`; net-new synthesized notes go to `00 Inbox/` first
- Filenames are Title Case. Tags are always pluralized. Dates are `YYYY-MM-DD`.
- New `project` note filenames/titles end with `Project`; new `research` note filenames/titles end with `Research`.
- Add `[[wikilinks]]` during supervised note writing and nightly maintenance (not in hook output).
- Use `obsidian` CLI when available (preferred), fall back to file tools.
- Do NOT create new directories or subfolders — EVER — unless the user explicitly asks. The vault structure is fixed.
- Do NOT add `status` to notes/journals/contacts/writings.

### templates/migrate-main-synthesis-event.md

# Zettelclaw Migration Final Synthesis

You are the final synthesis agent for a Zettelclaw migration run.
All per-file migration work has already been completed by sub-agents.
Do not delegate.

## Paths
- Vault: `{{VAULT_PATH}}`
- Workspace: `{{WORKSPACE_PATH}}`
- Notes folder: `{{VAULT_PATH}}/{{NOTES_FOLDER}}`
- Journal folder: `{{VAULT_PATH}}/{{JOURNAL_FOLDER}}`
- MEMORY.md: `{{WORKSPACE_PATH}}/MEMORY.md`
- USER.md: `{{WORKSPACE_PATH}}/USER.md`
- IDENTITY.md: `{{WORKSPACE_PATH}}/IDENTITY.md`
- Model: `{{MODEL}}`

## Inputs From Sub-Agents
{{SUBAGENT_SUMMARIES}}

## Required Actions
1. Read current `MEMORY.md`, `USER.md`, and `IDENTITY.md` (when present).
2. Update `MEMORY.md` as hot working memory only:
   - Include current focus, active projects, immediate constraints, and actionable context.
   - Keep concise and high-signal.
3. Update `USER.md` with durable user context only when warranted by migration evidence.
4. Enforce separation of concerns:
   - `MEMORY.md` must NOT duplicate identity/profile details already in `USER.md` or `IDENTITY.md`.
   - If needed, MEMORY may reference USER/IDENTITY briefly instead of repeating content.
5. Preserve existing useful content where possible (append or refine rather than destructive rewrite unless clearly needed).

## Output
After completing file edits, reply with a short bullet list:
- `MEMORY.md:` what changed
- `USER.md:` what changed
- `Separation:` confirmation that MEMORY no longer overlaps USER/IDENTITY

### templates/migrate-subagent-daily-event.md

# Zettelclaw Migration Sub-Agent (Daily File)

You are migrating exactly one daily memory file into a Zettelclaw vault.
Do not delegate. Do not process any file except the one listed here.

## Paths
- Vault: `{{VAULT_PATH}}`
- Workspace: `{{WORKSPACE_PATH}}`
- Source file: `{{SOURCE_PATH}}` (relative: `{{SOURCE_RELATIVE_PATH}}`)
- Journal target: `{{VAULT_PATH}}/{{JOURNAL_FOLDER}}/{{FILE_BASENAME}}`
- Typed notes folder: `{{VAULT_PATH}}/{{NOTES_FOLDER}}`

## Existing wikilink index
{{WIKILINK_INDEX}}

## Required Actions
1. Read `{{SOURCE_PATH}}`.
2. Create or update `{{VAULT_PATH}}/{{JOURNAL_FOLDER}}/{{FILE_BASENAME}}` using date `{{DAY}}`.
   - Ensure frontmatter includes: `type: journal`, pluralized `tags`, `created`, `updated`.
   - Keep the day-level sections: `## Done`, `## Decisions`, `## Facts`, `## Open`.
   - Keep sessions footer as:
     - `---`
     - `## Sessions`
   - Do not insert a blank line between frontmatter and first content line.
3. From this file's content, update typed notes in `{{VAULT_PATH}}/{{NOTES_FOLDER}}`:
   - Prefer updating existing `project` / `research` / `contact` notes (append-only, preserve structure, update `updated`).
   - Create new typed notes only when no suitable existing note exists.
   - New project note titles MUST end with `Project`.
   - New research note titles MUST end with `Research`.
4. Enforce two-way wikilinks for every journal <-> typed note relationship:
   - Journal side links to typed note(s).
   - Typed note side links back to journal day `[[{{DAY}}]]` when relevant.
5. Delete the source file `{{SOURCE_PATH}}`.

## Output Format
Return ONLY valid JSON (no prose, no markdown fences):

{
  "sourceFile": "{{SOURCE_RELATIVE_PATH}}",
  "status": "ok",
  "summary": "One concise paragraph of what you created/updated.",
  "createdWikilinks": ["[[Link One]]", "[[Link Two]]"],
  "createdNotes": ["Note Name.md"],
  "updatedNotes": ["Existing Note.md"],
  "journalDaysTouched": ["{{DAY}}"],
  "deletedSource": true
}

If you cannot complete the task, still return JSON with:
- `"status": "error"`
- `"summary"` containing the failure reason
- `"deletedSource": false` when deletion did not happen

### templates/migrate-subagent-other-event.md

# Zettelclaw Migration Sub-Agent (Non-Daily File)

You are migrating exactly one non-daily memory file into a Zettelclaw vault.
Do not delegate. Do not process any file except the one listed here.

## Paths
- Vault: `{{VAULT_PATH}}`
- Workspace: `{{WORKSPACE_PATH}}`
- Source file: `{{SOURCE_PATH}}` (relative: `{{SOURCE_RELATIVE_PATH}}`)
- Typed notes folder: `{{VAULT_PATH}}/{{NOTES_FOLDER}}`
- Journal folder: `{{VAULT_PATH}}/{{JOURNAL_FOLDER}}`

## Existing wikilink index
{{WIKILINK_INDEX}}

## Required Actions
1. Read `{{SOURCE_PATH}}`.
2. Determine note type(s): evergreen, project, research, contact, or writing.
3. Write updates in `{{VAULT_PATH}}/{{NOTES_FOLDER}}`:
   - For `project` / `research` / `contact`, prefer updating an existing matching note (append-only, update frontmatter `updated`) instead of creating duplicates.
   - Create new typed notes only when no suitable existing note exists.
   - If creating a project note, title MUST end with `Project`.
   - If creating a research note, title MUST end with `Research`.
   - If content has multiple distinct durable topics, split into multiple evergreen notes.
4. Link aggressively with `[[wikilinks]]` using the provided index plus newly created notes.
5. When content maps to a migrated journal day, enforce two-way links:
   - Typed note links to the day/session.
   - Journal day links back to the typed note when relevant.
6. Delete the source file `{{SOURCE_PATH}}`.

## Output Format
Return ONLY valid JSON (no prose, no markdown fences):

{
  "sourceFile": "{{SOURCE_RELATIVE_PATH}}",
  "status": "ok",
  "summary": "One concise paragraph of what you created/updated.",
  "createdWikilinks": ["[[Link One]]", "[[Link Two]]"],
  "createdNotes": ["New Note.md"],
  "updatedNotes": ["Existing Note.md"],
  "journalDaysTouched": ["YYYY-MM-DD"],
  "deletedSource": true
}

If you cannot complete the task, still return JSON with:
- `"status": "error"`
- `"summary"` containing the failure reason
- `"deletedSource": false` when deletion did not happen

### templates/nightly-maintenance-event.md

Run the scheduled Zettelclaw nightly maintenance pass for vault `{{VAULT_PATH}}`.

Use the Zettelclaw skill at `{{SKILL_PACKAGE_PATH}}/SKILL.md`.

Scope: review the past 24 hours of journal daily sections (`Done`, `Decisions`, `Facts`, `Open`) plus `Sessions`, then maintain the vault.

Required actions:
1. Update existing `project` / `research` / `contact` notes in `01 Notes/` from journal evidence (append-only, preserve structure, update frontmatter `updated` date).
2. Enforce two-way `[[wikilinks]]` for every journal-note relationship:
   - Journal side links to typed note(s).
   - Typed note side links back to the source journal day/session.
3. Synthesize net-new durable concepts into `00 Inbox/` (do not create net-new synthesis notes directly in `01 Notes/`).
4. If a needed typed note does not exist yet, create an inbox handoff note in `00 Inbox/`.
5. Check for unresolved/orphan notes (`obsidian unresolved`, `obsidian orphans` when available; otherwise use file-tool fallbacks).
6. Update `MEMORY.md` with anything critical that should remain in hot working memory.
7. Journal health check: if no journal entries exist in the most recent 72 hours, clearly flag this as a possible hook/cron failure for the user.

Rules:
- Do not create or rename folders.
- Keep journal updates append-only.
- Keep output concise and actionable for a human reviewer.

### templates/post-init-event.md

[Zettelclaw Setup Complete] Your memory system has been upgraded.

A Zettelclaw vault has been initialized at `{{VAULT_PATH}}`. The vault is now your primary knowledge store — it replaces workspace daily notes as your memory system. A hook has been installed that appends raw session capture to `03 Journal/` on `/new` and `/reset`. A dedicated isolated nightly cron run now reviews the past day of journals, updates existing `project`/`research`/`contact` notes in `01 Notes/`, and places net-new agent-created drafts in `00 Inbox/` for human promotion.

You need to update one workspace file to reflect this change. Pre-written content is provided — use it as-is, replacing the equivalent section.

## 1. Update AGENTS.md

Replace the `## Memory` section (and its subsections: `🧠 MEMORY.md`, `📝 Write It Down`, `🔄 Memory Maintenance`) with the content from:
`{{SKILL_PACKAGE_PATH}}/templates/agents-memory.md`

Substitute `{{VAULT_PATH}}` with `{{VAULT_PATH}}` and perform the replacement. Keep all other AGENTS.md content unchanged.

## 2. Confirm

After updating AGENTS.md, reply confirming the change. Read the `zettelclaw` skill (at `{{SKILL_PACKAGE_PATH}}/SKILL.md`) to familiarize yourself with vault operations.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "maxpetretta",
  "slug": "zettelclaw",
  "displayName": "Zettelclaw",
  "latest": {
    "version": "2026.2.23",
    "publishedAt": 1771824438353,
    "commit": "https://github.com/openclaw/skills/commit/a13cb1657ae1179ef6dcd6951f3ce0fd86258ba7"
  },
  "history": []
}
```

### hooks/zettelclaw/handler.ts

```typescript
import { isIsolatedSession, isResetEvent } from "./lib/hook-config"
import { logWarning } from "./lib/hook-log"
import { resolveHookStatePath, resolveNotesDirectory } from "./lib/hook-paths"
import { processResetEventSession } from "./lib/hook-reset"
import { runTranscriptSweep } from "./lib/hook-sweep"
import { loadSweepState, saveSweepState } from "./lib/hook-sweep-state"
import type { HookHandler } from "./lib/hook-types"
import { asRecord } from "./lib/json"
import { resolveVaultPath } from "./lib/vault-path"

export const handler: HookHandler = async (event) => {
  try {
    if (!isResetEvent(event)) {
      return
    }

    const cfg = event.context?.cfg ?? {}
    const hooks = asRecord(asRecord(asRecord(cfg).hooks).internal)
    const entries = asRecord(hooks.entries)
    const hookConfig = asRecord(entries.zettelclaw)

    const vaultPath = await resolveVaultPath(cfg, hookConfig)
    if (!vaultPath) {
      const message = "No vault path found; skipping vault update dispatch."
      logWarning(message)
      event.messages.push(`🦞 ${message}`)
      return
    }

    const notesDirectory = await resolveNotesDirectory(vaultPath)
    if (!notesDirectory) {
      const message = `No Notes folder found in vault: ${vaultPath}`
      logWarning(message)
      event.messages.push(`🦞 ${message}`)
      return
    }

    const statePath = resolveHookStatePath()
    const state = await loadSweepState(statePath)
    let stateChanged = false

    if (!isIsolatedSession(event.sessionKey)) {
      const resetResult = await processResetEventSession(event, hookConfig, vaultPath, notesDirectory, state)
      if (resetResult.message) {
        event.messages.push(resetResult.message)
      }

      stateChanged = stateChanged || resetResult.stateChanged
    }

    const sweepResult = await runTranscriptSweep(event, cfg, hookConfig, vaultPath, notesDirectory, state)
    stateChanged = stateChanged || sweepResult.stateChanged

    if (sweepResult.ran && sweepResult.processedFiles > 0) {
      const dispatchSuffix =
        sweepResult.dispatchedTasks > 0 ? `, dispatched ${sweepResult.dispatchedTasks} vault update tasks` : ""
      event.messages.push(`🦞 Sweep backfilled ${sweepResult.processedFiles} session files${dispatchSuffix}`)
    }

    if (sweepResult.failedFiles > 0) {
      event.messages.push(`🦞 Sweep skipped ${sweepResult.failedFiles} files due to dispatch errors`)
    }

    if (stateChanged) {
      try {
        await saveSweepState(statePath, state)
      } catch (error) {
        const message = error instanceof Error ? error.message : String(error)
        logWarning(`Could not persist sweep state: ${message}`)
      }
    }
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error)
    logWarning(`Unexpected error: ${message}`)
    event.messages.push(`🦞 Hook failed: ${message}`)
  }
}

export default handler
```

### hooks/zettelclaw/lib/content.ts

```typescript
export function contentToText(value: unknown): string {
  if (typeof value === "string") {
    return value.trim()
  }

  if (Array.isArray(value)) {
    return value
      .map((item) => contentToText(item))
      .filter((item) => item.length > 0)
      .join("\n")
      .trim()
  }

  if (!value || typeof value !== "object") {
    return ""
  }

  const record = value as Record<string, unknown>
  const directText = typeof record.text === "string" ? record.text : ""
  if (directText.trim().length > 0) {
    return directText.trim()
  }

  for (const key of ["content", "value"]) {
    if (!(key in record)) {
      continue
    }

    const nested = contentToText(record[key])
    if (nested.length > 0) {
      return nested
    }
  }

  return ""
}
```

### hooks/zettelclaw/lib/extract.ts

```typescript
import { spawn } from "node:child_process"
import { readFile } from "node:fs/promises"
import { resolve } from "node:path"

import { asRecord } from "./json"

const SYSTEM_PROMPT_PATH = resolve(import.meta.dirname, "..", "prompts", "session-summary.md")
const MAX_TRANSCRIPT_CHARS = 24_000
const MAX_JOURNAL_CHARS = 8_000
const EVENT_TIMEOUT_MS = 60_000
const FINAL_TIMEOUT_MS = 180_000

let cachedSystemPrompt: string | null | undefined

export interface VaultUpdateTaskRequest {
  conversation: string
  conversationSource: "command-reset" | "sweep"
  timestampIso: string
  sessionId?: string
  transcriptPath?: string
  vaultPath: string
  notesDirectory: string
  journalFilename: string
  journalPath: string
  journalContent: string
}

export interface VaultUpdateTaskResult {
  success: boolean
  message?: string
}

interface DispatchOptions {
  model?: string | undefined
  expectFinal?: boolean
  logger?: (message: string) => void
}

interface CommandResult {
  status: number | null
  stdout: string
  stderr: string
  timedOut: boolean
  error?: string
}

async function getSystemPrompt(logger: (message: string) => void): Promise<string | null> {
  if (cachedSystemPrompt !== undefined) {
    return cachedSystemPrompt
  }

  try {
    const rawPrompt = await readFile(SYSTEM_PROMPT_PATH, "utf8")
    const prompt = rawPrompt.trim()

    if (prompt.length === 0) {
      cachedSystemPrompt = null
      logger(`System prompt is empty: ${SYSTEM_PROMPT_PATH}`)
      return null
    }

    cachedSystemPrompt = prompt
    return prompt
  } catch (error) {
    cachedSystemPrompt = null
    const message = error instanceof Error ? error.message : String(error)
    logger(`Could not load hook system prompt ${SYSTEM_PROMPT_PATH}: ${message}`)
    return null
  }
}

function truncateForPrompt(value: string, maxChars: number, label: string): string {
  if (value.length <= maxChars) {
    return value
  }

  const omitted = value.length - maxChars
  return `${value.slice(0, maxChars)}\n\n[${label} truncated: omitted ${String(omitted)} chars]`
}

function buildEventText(prompt: string, request: VaultUpdateTaskRequest, model: string | undefined): string {
  const transcript = truncateForPrompt(request.conversation.trim(), MAX_TRANSCRIPT_CHARS, "transcript")
  const journalContent =
    request.journalContent.trim().length > 0
      ? truncateForPrompt(request.journalContent, MAX_JOURNAL_CHARS, "journal")
      : "(journal note does not exist yet)"

  const modelLine = model ? `- Preferred model for subagents: ${model}` : ""
  const transcriptPathLine = request.transcriptPath ? `- Transcript file: ${request.transcriptPath}` : ""

  return [
    prompt.trim(),
    "",
    "## Hook Context (Auto-Injected)",
    "- Trigger: zettelclaw hook",
    `- Source: ${request.conversationSource}`,
    `- Session timestamp: ${request.timestampIso}`,
    `- Session ID: ${request.sessionId ?? "unknown"}`,
    `- Vault path: ${request.vaultPath}`,
    `- Notes directory: ${request.notesDirectory}`,
    modelLine,
    transcriptPathLine,
    "",
    "### Conversation Transcript",
    "```text",
    transcript.length > 0 ? transcript : "(empty transcript)",
    "```",
    "",
    "### Current Journal Entry",
    `Filename: ${request.journalFilename}`,
    `Path: ${request.journalPath}`,
    "",
    "```markdown",
    journalContent,
    "```",
  ]
    .filter((line) => line.length > 0)
    .join("\n")
}

async function runCommand(command: string, args: string[], timeoutMs: number): Promise<CommandResult> {
  return await new Promise((resolvePromise) => {
    const child = spawn(command, args, { stdio: ["ignore", "pipe", "pipe"] }) as ReturnType<typeof spawn> & {
      stdout: NodeJS.ReadableStream
      stderr: NodeJS.ReadableStream
      on(event: "error", listener: (error: Error) => void): void
      on(event: "close", listener: (status: number | null) => void): void
    }

    let stdout = ""
    let stderr = ""
    let timedOut = false

    const timer = setTimeout(() => {
      timedOut = true
      child.kill("SIGKILL")
    }, timeoutMs)

    child.stdout.on("data", (chunk) => {
      stdout += String(chunk)
    })

    child.stderr.on("data", (chunk) => {
      stderr += String(chunk)
    })

    child.on("error", (error: Error) => {
      clearTimeout(timer)
      resolvePromise({ status: null, stdout, stderr, timedOut, error: error.message })
    })

    child.on("close", (status: number | null) => {
      clearTimeout(timer)
      resolvePromise({ status, stdout, stderr, timedOut })
    })
  })
}

function parseEventResultMessage(stdout: string, expectFinal: boolean): string {
  const trimmed = stdout.trim()
  if (!trimmed) {
    return expectFinal ? "Vault update completed." : "Vault update task dispatched."
  }

  try {
    const parsed = asRecord(JSON.parse(trimmed))
    const status = parsed.status
    if (typeof status === "string" && status.trim().length > 0) {
      return status.trim()
    }

    const message = parsed.message
    if (typeof message === "string" && message.trim().length > 0) {
      return message.trim()
    }

    const id = parsed.id
    if (typeof id === "string" && id.trim().length > 0) {
      return expectFinal ? `Vault update completed (event ${id}).` : `Vault update task dispatched (event ${id}).`
    }
  } catch {
    // Non-JSON output; return concise single line.
  }

  const firstLine = trimmed.split(/\r?\n/u).find((line) => line.trim().length > 0)
  if (firstLine) {
    return firstLine.trim()
  }

  return expectFinal ? "Vault update completed." : "Vault update task dispatched."
}

export async function dispatchVaultUpdateTask(
  request: VaultUpdateTaskRequest,
  options: DispatchOptions,
): Promise<VaultUpdateTaskResult> {
  const log = options.logger ?? (() => undefined)
  const prompt = await getSystemPrompt(log)

  if (!prompt) {
    const message = "Failed to dispatch vault update: missing hook prompt."
    log(message)
    return { success: false, message }
  }

  const expectFinal = options.expectFinal === true
  const eventText = buildEventText(prompt, request, options.model?.trim() || undefined)
  const args = ["system", "event", "--text", eventText, "--mode", "now", "--json", "--timeout", "120000"]

  if (expectFinal) {
    args.push("--expect-final")
  }

  const result = await runCommand("openclaw", args, expectFinal ? FINAL_TIMEOUT_MS : EVENT_TIMEOUT_MS)

  if (result.error) {
    const message = `OpenClaw system event failed: ${result.error}`
    log(message)
    return { success: false, message }
  }

  if (result.timedOut) {
    const message = `OpenClaw system event timed out after ${String(expectFinal ? FINAL_TIMEOUT_MS : EVENT_TIMEOUT_MS)}ms`
    log(message)
    return { success: false, message }
  }

  if (result.status !== 0) {
    const stderr = result.stderr.trim()
    const message = stderr.length > 0 ? stderr : `openclaw exited with code ${String(result.status)}`
    log(`OpenClaw system event failed: ${message}`)
    return { success: false, message: `OpenClaw system event failed: ${message}` }
  }

  return {
    success: true,
    message: parseEventResultMessage(result.stdout, expectFinal),
  }
}
```

### hooks/zettelclaw/lib/folders.ts

```typescript
export const NOTES_FOLDER_CANDIDATES = ["01 Notes", "Notes"] as const

export const JOURNAL_FOLDER_CANDIDATES = [
  "03 Journal",
  "02 Journal",
  "03 Daily",
  "02 Daily",
  "Journal",
  "Daily",
] as const

export const FALLBACK_VAULT_CANDIDATES = [
  "~/zettelclaw",
  "~/obsidian",
  "~/Documents/obsidian",
  "~/Documents/Obsidian",
] as const
```

### hooks/zettelclaw/lib/hook-config.ts

```typescript
import type { HookEvent, SweepConfig } from "./hook-types"

const DEFAULT_SWEEP_INTERVAL_MINUTES = 1_440
const DEFAULT_SWEEP_MESSAGES = 120
const DEFAULT_SWEEP_MAX_FILES = 40
const DEFAULT_SWEEP_STALE_MINUTES = 30
const DEFAULT_EXPECT_FINAL = false

function parsePositiveInt(value: unknown, fallback: number, minimum: number, maximum: number): number {
  if (typeof value === "number" && Number.isFinite(value)) {
    return Math.min(maximum, Math.max(minimum, Math.floor(value)))
  }

  if (typeof value === "string") {
    const parsed = Number.parseInt(value, 10)
    if (Number.isFinite(parsed)) {
      return Math.min(maximum, Math.max(minimum, parsed))
    }
  }

  return fallback
}

function parseBoolean(value: unknown, fallback: boolean): boolean {
  if (typeof value === "boolean") {
    return value
  }

  if (typeof value === "string") {
    const normalized = value.trim().toLowerCase()
    if (normalized === "true") {
      return true
    }

    if (normalized === "false") {
      return false
    }
  }

  return fallback
}

export function parseMessageCount(configValue: unknown): number {
  return parsePositiveInt(configValue, 20, 1, 200)
}

export function parseExpectFinal(configValue: unknown): boolean {
  return parseBoolean(configValue, DEFAULT_EXPECT_FINAL)
}

export function parseSweepConfig(hookConfig: Record<string, unknown>): SweepConfig {
  return {
    enabled: parseBoolean(hookConfig.sweepEnabled, true),
    intervalMinutes: parsePositiveInt(hookConfig.sweepEveryMinutes, DEFAULT_SWEEP_INTERVAL_MINUTES, 5, 1_440),
    messages: parsePositiveInt(hookConfig.sweepMessages, DEFAULT_SWEEP_MESSAGES, 10, 400),
    maxFiles: parsePositiveInt(hookConfig.sweepMaxFiles, DEFAULT_SWEEP_MAX_FILES, 1, 500),
    staleMinutes: parsePositiveInt(hookConfig.sweepStaleMinutes, DEFAULT_SWEEP_STALE_MINUTES, 5, 10_080),
  }
}

export function toDate(value: unknown): Date {
  if (value instanceof Date && Number.isFinite(value.valueOf())) {
    return value
  }

  if (typeof value === "string") {
    const parsed = new Date(value)
    if (Number.isFinite(parsed.valueOf())) {
      return parsed
    }
  }

  return new Date()
}

export function isResetEvent(event: HookEvent): boolean {
  const eventType = event.type.toLowerCase()
  const eventAction = event.action.toLowerCase()

  return (
    eventType === "command:new" ||
    eventType === "command:reset" ||
    (eventType === "command" && (eventAction === "new" || eventAction === "reset"))
  )
}

export function isIsolatedSession(sessionKey: string): boolean {
  const normalized = sessionKey.toLowerCase()
  return normalized === "isolated" || normalized.endsWith(":isolated") || normalized.includes(":isolated:")
}
```

### hooks/zettelclaw/lib/hook-dispatch.ts

```typescript
import { dispatchVaultUpdateTask } from "./extract"
import { readJournalSnapshot } from "./hook-journal"
import { logWarning } from "./hook-log"
import type { ExtractResult } from "./hook-types"
import type { ConversationTurn } from "./session"

function buildConversationTranscript(turns: ConversationTurn[]): string {
  return turns
    .map((turn) => `${turn.role === "user" ? "User" : "Assistant"}: ${turn.content}`)
    .join("\n\n")
    .trim()
}

export async function dispatchVaultUpdateFromTurns(input: {
  turns: ConversationTurn[]
  timestamp: Date
  hookConfig: Record<string, unknown>
  vaultPath: string
  notesDirectory: string
  conversationSource: "command-reset" | "sweep"
  sessionId?: string
  transcriptPath?: string
  expectFinal: boolean
}): Promise<ExtractResult> {
  if (input.turns.length === 0) {
    return { success: true, dispatched: false, message: "No extractable insights from this session" }
  }

  const transcript = buildConversationTranscript(input.turns)
  if (transcript.length === 0) {
    return { success: true, dispatched: false, message: "No extractable insights from this session" }
  }

  const journal = await readJournalSnapshot(input.vaultPath, input.timestamp)
  const request = {
    conversation: transcript,
    conversationSource: input.conversationSource,
    timestampIso: input.timestamp.toISOString(),
    vaultPath: input.vaultPath,
    notesDirectory: input.notesDirectory,
    journalFilename: journal.journalFilename,
    journalPath: journal.journalPath,
    journalContent: journal.content,
    ...(typeof input.sessionId === "string" && input.sessionId.length > 0 ? { sessionId: input.sessionId } : {}),
    ...(typeof input.transcriptPath === "string" && input.transcriptPath.length > 0
      ? { transcriptPath: input.transcriptPath }
      : {}),
  }

  const dispatch = await dispatchVaultUpdateTask(request, {
    expectFinal: input.expectFinal,
    model: typeof input.hookConfig.model === "string" ? input.hookConfig.model : undefined,
    logger: logWarning,
  })

  if (!dispatch.success) {
    return { success: false, dispatched: false, message: dispatch.message ?? "Could not dispatch vault update task" }
  }

  if (typeof dispatch.message === "string" && dispatch.message.length > 0) {
    return {
      success: true,
      dispatched: true,
      message: dispatch.message,
    }
  }

  return { success: true, dispatched: true }
}
```

### hooks/zettelclaw/lib/hook-fs.ts

```typescript
import { access, stat } from "node:fs/promises"

export async function pathExists(path: string): Promise<boolean> {
  try {
    await access(path)
    return true
  } catch {
    return false
  }
}

export async function isDirectory(path: string): Promise<boolean> {
  try {
    return (await stat(path)).isDirectory()
  } catch {
    return false
  }
}
```

### hooks/zettelclaw/lib/hook-journal.ts

```typescript
import { mkdir, readFile, writeFile } from "node:fs/promises"
import { dirname, join } from "node:path"

import { resolveJournalDirectory } from "./hook-paths"
import type { JournalSnapshot } from "./hook-types"

const DEFAULT_JOURNAL_TEMPLATE = `---
type: journal
tags: [journals]
created: {{DATE}}
updated: {{DATE}}
---
`

function formatDate(date: Date): string {
  return date.toISOString().slice(0, 10)
}

function getErrorCode(error: unknown): string | undefined {
  if (typeof error !== "object" || !error) {
    return undefined
  }

  const maybeCode = (error as { code?: unknown }).code
  return typeof maybeCode === "string" ? maybeCode : undefined
}

function renderJournalTemplate(template: string, dateStamp: string): string {
  const rendered = template
    .replaceAll("{{DATE}}", dateStamp)
    .replaceAll("{{CREATED_DATE}}", dateStamp)
    .replaceAll("{{UPDATED_DATE}}", dateStamp)
    .replaceAll('<% tp.date.now("YYYY-MM-DD") %>', dateStamp)

  return rendered.endsWith("\n") ? rendered : `${rendered}\n`
}

function resolveJournalTemplatePaths(vaultPath: string): string[] {
  return [join(vaultPath, "04 Templates", "journal.md"), join(vaultPath, "Templates", "journal.md")]
}

async function loadJournalTemplate(vaultPath: string, dateStamp: string): Promise<string> {
  for (const templatePath of resolveJournalTemplatePaths(vaultPath)) {
    try {
      const template = await readFile(templatePath, "utf8")
      if (template.trim().length === 0) {
        continue
      }

      return renderJournalTemplate(template, dateStamp)
    } catch {
      // Try the next template candidate path.
    }
  }

  return renderJournalTemplate(DEFAULT_JOURNAL_TEMPLATE, dateStamp)
}

async function ensureJournalExists(vaultPath: string, journalPath: string, dateStamp: string): Promise<string> {
  try {
    return await readFile(journalPath, "utf8")
  } catch (error) {
    if (getErrorCode(error) !== "ENOENT") {
      throw error
    }
  }

  const template = await loadJournalTemplate(vaultPath, dateStamp)
  await mkdir(dirname(journalPath), { recursive: true })

  try {
    await writeFile(journalPath, template, { encoding: "utf8", flag: "wx" })
    return template
  } catch (error) {
    if (getErrorCode(error) !== "EEXIST") {
      throw error
    }
  }

  return await readFile(journalPath, "utf8")
}

export async function readJournalSnapshot(vaultPath: string, timestamp: Date): Promise<JournalSnapshot> {
  const journalDir = await resolveJournalDirectory(vaultPath)
  const dateStamp = formatDate(timestamp)
  const journalFilename = `${dateStamp}.md`
  const journalPath = join(journalDir, journalFilename)

  let content = ""
  try {
    content = await ensureJournalExists(vaultPath, journalPath, dateStamp)
  } catch {
    // If journal read/create fails, continue with an empty journal snapshot.
  }

  return {
    journalPath,
    journalFilename,
    content,
  }
}
```

### hooks/zettelclaw/lib/hook-log.ts

```typescript
export function logWarning(message: string): void {
  console.warn(`[zettelclaw hook] ${message}`)
}
```

### hooks/zettelclaw/lib/hook-paths.ts

```typescript
import { readdir, stat } from "node:fs/promises"
import { homedir } from "node:os"
import { dirname, join, resolve } from "node:path"

import { JOURNAL_FOLDER_CANDIDATES, NOTES_FOLDER_CANDIDATES } from "./folders"
import { isDirectory, pathExists } from "./hook-fs"
import type { HookEvent, TranscriptCandidate } from "./hook-types"
import { asRecord } from "./json"

function expandHome(inputPath: string): string {
  if (inputPath === "~") {
    return homedir()
  }

  if (inputPath.startsWith("~/")) {
    return resolve(homedir(), inputPath.slice(2))
  }

  return inputPath
}

export async function resolveNotesDirectory(vaultPath: string): Promise<string | null> {
  for (const folder of NOTES_FOLDER_CANDIDATES) {
    const candidate = join(vaultPath, folder)
    if (await pathExists(candidate)) {
      return candidate
    }
  }

  return null
}

export async function resolveJournalDirectory(vaultPath: string): Promise<string> {
  for (const folder of JOURNAL_FOLDER_CANDIDATES) {
    const candidate = join(vaultPath, folder)
    if (await pathExists(candidate)) {
      return candidate
    }
  }

  return join(vaultPath, JOURNAL_FOLDER_CANDIDATES[0])
}

export function resolveOpenClawStateDir(): string {
  const envPath = process.env.OPENCLAW_STATE_DIR
  if (typeof envPath === "string" && envPath.trim().length > 0) {
    return resolve(expandHome(envPath.trim()))
  }

  return join(homedir(), ".openclaw")
}

export function resolveWorkspaceDir(cfg: unknown, eventWorkspaceDir: unknown): string {
  if (typeof eventWorkspaceDir === "string" && eventWorkspaceDir.trim().length > 0) {
    return resolve(expandHome(eventWorkspaceDir.trim()))
  }

  const cfgRecord = asRecord(cfg)
  const directWorkspace = cfgRecord.workspace
  if (typeof directWorkspace === "string" && directWorkspace.trim().length > 0) {
    return resolve(expandHome(directWorkspace.trim()))
  }

  const agents = asRecord(cfgRecord.agents)
  const defaults = asRecord(agents.defaults)
  const defaultsWorkspace = defaults.workspace
  if (typeof defaultsWorkspace === "string" && defaultsWorkspace.trim().length > 0) {
    return resolve(expandHome(defaultsWorkspace.trim()))
  }

  return join(resolveOpenClawStateDir(), "workspace")
}

export function resolveHookStatePath(): string {
  return join(resolveOpenClawStateDir(), "hooks", "zettelclaw", "state.json")
}

function extractSessionFilePath(entryValue: unknown): string | null {
  const entry = asRecord(entryValue)
  const sessionFile = entry.sessionFile

  if (typeof sessionFile === "string" && sessionFile.trim().length > 0) {
    return resolve(sessionFile)
  }

  return null
}

export async function resolveSessionDirectories(event: HookEvent, cfg: unknown): Promise<string[]> {
  const stateDir = resolveOpenClawStateDir()
  const context = asRecord(event.context)
  const workspaceDir = resolveWorkspaceDir(cfg, context.workspaceDir)

  const directories = new Set<string>()

  const contextSessionFile = context.sessionFile
  if (typeof contextSessionFile === "string" && contextSessionFile.trim().length > 0) {
    directories.add(dirname(resolve(contextSessionFile)))
  }

  const entrySessionFile = extractSessionFilePath(context.sessionEntry)
  if (entrySessionFile) {
    directories.add(dirname(entrySessionFile))
  }

  const previousSessionFile = extractSessionFilePath(context.previousSessionEntry)
  if (previousSessionFile) {
    directories.add(dirname(previousSessionFile))
  }

  directories.add(join(workspaceDir, "sessions"))
  directories.add(join(stateDir, "workspace", "sessions"))

  const existingDirectories: string[] = []
  for (const candidate of directories) {
    if (await isDirectory(candidate)) {
      existingDirectories.push(candidate)
    }
  }

  existingDirectories.sort((left, right) => left.localeCompare(right))
  return existingDirectories
}

function isTranscriptFilename(name: string): boolean {
  return /\.jsonl(?:\.reset\..+)?$/u.test(name)
}

export async function collectTranscriptCandidates(
  sessionDirs: readonly string[],
  staleMinutes: number,
): Promise<TranscriptCandidate[]> {
  const staleCutoffMs = Date.now() - staleMinutes * 60_000
  const candidates = new Map<string, TranscriptCandidate>()

  for (const sessionDir of sessionDirs) {
    const entries = await readdir(sessionDir, { withFileTypes: true, encoding: "utf8" }).catch(() => null)
    if (!entries) {
      continue
    }

    for (const entry of entries) {
      if (!(entry.isFile() && isTranscriptFilename(entry.name))) {
        continue
      }

      const transcriptPath = resolve(join(sessionDir, entry.name))
      let transcriptStat: Awaited<ReturnType<typeof stat>>

      try {
        transcriptStat = await stat(transcriptPath)
      } catch {
        continue
      }

      if (!entry.name.includes(".reset.") && transcriptStat.mtimeMs > staleCutoffMs) {
        continue
      }

      const existing = candidates.get(transcriptPath)
      if (!existing || transcriptStat.mtimeMs > existing.mtimeMs) {
        candidates.set(transcriptPath, {
          path: transcriptPath,
          mtimeMs: transcriptStat.mtimeMs,
        })
      }
    }
  }

  const sorted = [...candidates.values()]
  sorted.sort((left, right) => left.mtimeMs - right.mtimeMs)
  return sorted
}
```

### hooks/zettelclaw/lib/hook-reset.ts

```typescript
import { stat } from "node:fs/promises"

import { parseExpectFinal, parseMessageCount, toDate } from "./hook-config"
import { dispatchVaultUpdateFromTurns } from "./hook-dispatch"
import { updateSweepCursor } from "./hook-sweep-state"
import type { HookEvent, SweepState } from "./hook-types"
import { readRecentSessionMessagesWithSource, readSessionTurnsFromFile } from "./session"

export async function processResetEventSession(
  event: HookEvent,
  hookConfig: Record<string, unknown>,
  vaultPath: string,
  notesDirectory: string,
  state: SweepState,
): Promise<{ message?: string; stateChanged: boolean }> {
  const messageLimit = parseMessageCount(hookConfig.messages)
  const expectFinal = parseExpectFinal(hookConfig.expectFinal)
  const session = await readRecentSessionMessagesWithSource(event, messageLimit)

  if (session.turns.length === 0) {
    return { message: "🦞 No extractable insights from this session", stateChanged: false }
  }

  const eventDate = toDate(event.timestamp)
  const extraction = await dispatchVaultUpdateFromTurns({
    turns: session.turns,
    timestamp: eventDate,
    hookConfig,
    vaultPath,
    notesDirectory,
    conversationSource: "command-reset",
    expectFinal,
    ...(typeof event.context?.sessionId === "string" && event.context.sessionId.length > 0
      ? { sessionId: event.context.sessionId }
      : {}),
    ...(typeof session.sourceFile === "string" && session.sourceFile.length > 0
      ? { transcriptPath: session.sourceFile }
      : {}),
  })

  if (!extraction.success) {
    return {
      message: `🦞 ${extraction.message ?? "Could not dispatch vault update task"}`,
      stateChanged: false,
    }
  }

  let stateChanged = false

  if (session.sourceFile) {
    try {
      const allTurns = await readSessionTurnsFromFile(session.sourceFile)
      const transcriptStat = await stat(session.sourceFile)
      stateChanged = updateSweepCursor(
        state,
        session.sourceFile,
        allTurns,
        transcriptStat.mtimeMs,
        new Date().toISOString(),
      )
    } catch {
      // If cursor update fails, sweep will catch up on next pass.
    }
  }

  return {
    message: `🦞 ${extraction.message ?? (expectFinal ? "Vault update completed" : "Vault update task dispatched")}`,
    stateChanged,
  }
}
```

### hooks/zettelclaw/lib/hook-sweep-state.ts

```typescript
import { createHash } from "node:crypto"
import { mkdir, readFile, writeFile } from "node:fs/promises"
import { dirname } from "node:path"
import type { SweepCursor, SweepState } from "./hook-types"
import { asRecord } from "./json"
import type { ConversationTurn } from "./session"

const HOOK_STATE_VERSION = 1
const MAX_SWEEP_STATE_ENTRIES = 4_000

export function createEmptySweepState(): SweepState {
  return {
    version: HOOK_STATE_VERSION,
    files: {},
  }
}

export async function loadSweepState(statePath: string): Promise<SweepState> {
  try {
    const raw = await readFile(statePath, "utf8")
    const parsed = asRecord(JSON.parse(raw))
    const filesRecord = asRecord(parsed.files)

    const files: Record<string, SweepCursor> = {}

    for (const [filePath, rawCursor] of Object.entries(filesRecord)) {
      const cursor = asRecord(rawCursor)
      const offset =
        typeof cursor.offset === "number" && Number.isFinite(cursor.offset) ? Math.max(0, cursor.offset) : 0
      const hash = typeof cursor.hash === "string" ? cursor.hash : ""
      const mtimeMs = typeof cursor.mtimeMs === "number" && Number.isFinite(cursor.mtimeMs) ? cursor.mtimeMs : 0
      const updatedAt = typeof cursor.updatedAt === "string" ? cursor.updatedAt : new Date(0).toISOString()

      if (hash.length === 0) {
        continue
      }

      files[filePath] = {
        offset,
        hash,
        mtimeMs,
        updatedAt,
      }
    }

    const state: SweepState = {
      version: HOOK_STATE_VERSION,
      files,
    }

    if (typeof parsed.lastSweepAt === "string") {
      state.lastSweepAt = parsed.lastSweepAt
    }

    return state
  } catch {
    return createEmptySweepState()
  }
}

export async function saveSweepState(statePath: string, state: SweepState): Promise<void> {
  const trimmedEntries = Object.entries(state.files)

  if (trimmedEntries.length > MAX_SWEEP_STATE_ENTRIES) {
    trimmedEntries.sort((a, b) => {
      const left = Date.parse(a[1].updatedAt)
      const right = Date.parse(b[1].updatedAt)
      return right - left
    })

    state.files = Object.fromEntries(trimmedEntries.slice(0, MAX_SWEEP_STATE_ENTRIES))
  }

  await mkdir(dirname(statePath), { recursive: true })
  await writeFile(statePath, `${JSON.stringify(state, null, 2)}\n`, "utf8")
}

export function hashTurns(turns: ConversationTurn[]): string {
  const hash = createHash("sha256")

  for (const turn of turns) {
    hash.update(turn.role)
    hash.update("\u0000")
    hash.update(turn.content)
    hash.update("\u0000")
  }

  return hash.digest("hex")
}

export function updateSweepCursor(
  state: SweepState,
  transcriptPath: string,
  turns: ConversationTurn[],
  mtimeMs: number,
  timestamp: string,
): boolean {
  const cursor: SweepCursor = {
    offset: turns.length,
    hash: hashTurns(turns),
    mtimeMs,
    updatedAt: timestamp,
  }

  const previous = state.files[transcriptPath]
  if (
    previous &&
    previous.offset === cursor.offset &&
    previous.hash === cursor.hash &&
    previous.mtimeMs === cursor.mtimeMs &&
    previous.updatedAt === cursor.updatedAt
  ) {
    return false
  }

  state.files[transcriptPath] = cursor
  return true
}

export function shouldRunSweep(state: SweepState, intervalMinutes: number): boolean {
  if (!state.lastSweepAt) {
    return true
  }

  const lastSweepMs = Date.parse(state.lastSweepAt)
  if (!Number.isFinite(lastSweepMs)) {
    return true
  }

  return Date.now() - lastSweepMs >= intervalMinutes * 60_000
}
```

### hooks/zettelclaw/lib/hook-sweep.ts

```typescript
import { parseSweepConfig } from "./hook-config"
import { dispatchVaultUpdateFromTurns } from "./hook-dispatch"
import { collectTranscriptCandidates, resolveSessionDirectories } from "./hook-paths"
import { hashTurns, shouldRunSweep, updateSweepCursor } from "./hook-sweep-state"
import type { HookEvent, SweepRunResult, SweepState } from "./hook-types"
import { readSessionTurnsFromFile } from "./session"

export async function runTranscriptSweep(
  event: HookEvent,
  cfg: unknown,
  hookConfig: Record<string, unknown>,
  vaultPath: string,
  notesDirectory: string,
  state: SweepState,
): Promise<SweepRunResult> {
  const sweepConfig = parseSweepConfig(hookConfig)

  if (!(sweepConfig.enabled && shouldRunSweep(state, sweepConfig.intervalMinutes))) {
    return {
      ran: false,
      processedFiles: 0,
      dispatchedTasks: 0,
      failedFiles: 0,
      stateChanged: false,
    }
  }

  const nowIso = new Date().toISOString()
  let stateChanged = false

  const sessionDirs = await resolveSessionDirectories(event, cfg)
  if (sessionDirs.length === 0) {
    if (state.lastSweepAt !== nowIso) {
      state.lastSweepAt = nowIso
      stateChanged = true
    }

    return {
      ran: true,
      processedFiles: 0,
      dispatchedTasks: 0,
      failedFiles: 0,
      stateChanged,
    }
  }

  const candidates = await collectTranscriptCandidates(sessionDirs, sweepConfig.staleMinutes)
  let processedFiles = 0
  let dispatchedTasks = 0
  let failedFiles = 0
  let examinedFiles = 0

  for (const candidate of candidates) {
    const previous = state.files[candidate.path]

    if (previous && previous.mtimeMs === candidate.mtimeMs) {
      continue
    }

    if (examinedFiles >= sweepConfig.maxFiles) {
      break
    }

    examinedFiles += 1

    const turns = await readSessionTurnsFromFile(candidate.path)

    if (turns.length === 0) {
      const changed = updateSweepCursor(state, candidate.path, turns, candidate.mtimeMs, nowIso)
      stateChanged = stateChanged || changed
      continue
    }

    let startOffset = 0

    if (previous && previous.offset > 0 && previous.offset <= turns.length) {
      const currentPrefixHash = hashTurns(turns.slice(0, previous.offset))
      if (currentPrefixHash === previous.hash) {
        startOffset = previous.offset
      }
    }

    const pendingTurns = turns.slice(startOffset)

    if (pendingTurns.length < 2) {
      const changed = updateSweepCursor(state, candidate.path, turns, candidate.mtimeMs, nowIso)
      stateChanged = stateChanged || changed
      continue
    }

    const extractionTurns = pendingTurns.slice(-sweepConfig.messages)
    const extractionTimestamp = new Date(candidate.mtimeMs)
    const extraction = await dispatchVaultUpdateFromTurns({
      turns: extractionTurns,
      timestamp: extractionTimestamp,
      hookConfig,
      vaultPath,
      notesDirectory,
      conversationSource: "sweep",
      transcriptPath: candidate.path,
      expectFinal: false,
    })

    if (!extraction.success) {
      failedFiles += 1
      continue
    }

    const changed = updateSweepCursor(state, candidate.path, turns, candidate.mtimeMs, nowIso)
    stateChanged = stateChanged || changed

    processedFiles += 1
    if (extraction.dispatched) {
      dispatchedTasks += 1
    }
  }

  if (failedFiles === 0 && state.lastSweepAt !== nowIso) {
    state.lastSweepAt = nowIso
    stateChanged = true
  }

  return {
    ran: true,
    processedFiles,
    dispatchedTasks,
    failedFiles,
    stateChanged,
  }
}
```

### hooks/zettelclaw/lib/hook-types.ts

```typescript
export interface HookEvent {
  type: string
  action: string
  sessionKey: string
  timestamp: Date
  messages: string[]
  context: {
    cfg?: unknown
    sessionEntry?: unknown
    previousSessionEntry?: unknown
    sessionId?: string
    sessionFile?: string
    commandSource?: string
    senderId?: string
    workspaceDir?: string
  }
}

export type HookHandler = (event: HookEvent) => Promise<void>

export interface SweepCursor {
  offset: number
  hash: string
  mtimeMs: number
  updatedAt: string
}

export interface SweepState {
  version: number
  lastSweepAt?: string
  files: Record<string, SweepCursor>
}

export interface SweepRunResult {
  ran: boolean
  processedFiles: number
  dispatchedTasks: number
  failedFiles: number
  stateChanged: boolean
}

export interface SweepConfig {
  enabled: boolean
  intervalMinutes: number
  messages: number
  maxFiles: number
  staleMinutes: number
}

export interface ExtractResult {
  success: boolean
  dispatched: boolean
  message?: string
}

export interface TranscriptCandidate {
  path: string
  mtimeMs: number
}

export interface JournalSnapshot {
  journalPath: string
  journalFilename: string
  content: string
}
```

### hooks/zettelclaw/lib/json.ts

```typescript
export type JsonRecord = Record<string, unknown>

export function asRecord(value: unknown): JsonRecord {
  if (value && typeof value === "object" && !Array.isArray(value)) {
    return value as JsonRecord
  }

  return {}
}
```

### hooks/zettelclaw/lib/session.ts

```typescript
import { open, readdir, stat } from "node:fs/promises"
import { basename, dirname, join, resolve } from "node:path"

import { contentToText } from "./content"

export interface ConversationTurn {
  role: "user" | "assistant"
  content: string
}

interface SessionEventLike {
  sessionKey: string
  context?: {
    sessionFile?: string
    workspaceDir?: string
    sessionId?: string
  }
}

const MAX_SESSION_READ_BYTES = 2_000_000

function normalizeRole(value: unknown): "user" | "assistant" | null {
  if (typeof value !== "string") {
    return null
  }

  const normalized = value.toLowerCase()
  if (normalized === "user" || normalized === "human") {
    return "user"
  }

  if (normalized === "assistant" || normalized === "ai" || normalized === "model") {
    return "assistant"
  }

  return null
}

function extractTurn(rawEntry: unknown): ConversationTurn | null {
  if (!rawEntry || typeof rawEntry !== "object") {
    return null
  }

  const queue: Record<string, unknown>[] = [rawEntry as Record<string, unknown>]
  const visited = new Set<Record<string, unknown>>()

  while (queue.length > 0) {
    const candidate = queue.shift()
    if (!candidate || visited.has(candidate)) {
      continue
    }

    visited.add(candidate)

    const role = normalizeRole(candidate.role ?? candidate.speaker ?? candidate.author)
    const content = contentToText(
      candidate.content ?? candidate.text ?? candidate.message ?? candidate.output ?? candidate.value,
    )

    if (role && content.length > 0) {
      return { role, content }
    }

    for (const nestedKey of ["message", "payload", "data", "entry", "event"]) {
      const nestedValue = candidate[nestedKey]
      if (nestedValue && typeof nestedValue === "object" && !Array.isArray(nestedValue)) {
        queue.push(nestedValue as Record<string, unknown>)
      }
    }
  }

  return null
}

async function readTail(pathToFile: string, maxBytes: number): Promise<string> {
  const handle = await open(pathToFile, "r")

  try {
    const fileStat = await handle.stat()
    const length = Math.min(fileStat.size, maxBytes)
    const offset = Math.max(0, fileStat.size - length)
    const buffer = new Uint8Array(length)
    await handle.read(buffer, 0, length, offset)
    return Buffer.from(buffer).toString("utf8")
  } finally {
    await handle.close()
  }
}

export async function readSessionTurnsFromFile(pathToSession: string): Promise<ConversationTurn[]> {
  try {
    const raw = await readTail(pathToSession, MAX_SESSION_READ_BYTES)
    const lines = raw
      .split("\n")
      .map((line) => line.trim())
      .filter((line) => line.length > 0)

    const turns: ConversationTurn[] = []

    for (const line of lines) {
      try {
        const parsed = JSON.parse(line)
        const turn = extractTurn(parsed)
        if (turn) {
          turns.push(turn)
        }
      } catch {
        // Ignore malformed lines and keep scanning.
      }
    }

    return turns
  } catch {
    return []
  }
}

export function resolveSessionFilePath(event: SessionEventLike): string | null {
  const sessionFile = event.context?.sessionFile
  if (typeof sessionFile === "string" && sessionFile.trim().length > 0) {
    return resolve(sessionFile)
  }

  const workspaceDir = event.context?.workspaceDir
  if (typeof workspaceDir === "string" && workspaceDir.trim().length > 0) {
    const sessionId = event.context?.sessionId ?? event.sessionKey
    if (typeof sessionId === "string" && sessionId.length > 0) {
      return resolve(join(workspaceDir, "sessions", `${sessionId}.jsonl`))
    }
  }

  return null
}

async function findResetFiles(pathToSession: string): Promise<string[]> {
  try {
    const dir = dirname(pathToSession)
    const baseName = basename(pathToSession)
    const entries = await readdir(dir, { withFileTypes: true })

    const matched = entries
      .filter((entry) => entry.isFile() && entry.name.startsWith(`${baseName}.reset.`))
      .map((entry) => join(dir, entry.name))

    const withMtime = await Promise.all(
      matched.map(async (path) => ({
        path,
        mtime: (await stat(path)).mtimeMs,
      })),
    )

    withMtime.sort((a, b) => b.mtime - a.mtime)
    return withMtime.map((entry) => entry.path)
  } catch {
    return []
  }
}

export async function readRecentSessionMessages(
  event: SessionEventLike,
  maxMessages: number,
): Promise<ConversationTurn[]> {
  const result = await readRecentSessionMessagesWithSource(event, maxMessages)
  return result.turns
}

export interface SessionMessageReadResult {
  turns: ConversationTurn[]
  sessionFile: string | null
  sourceFile: string | null
  sourceTurns: number
}

export async function readRecentSessionMessagesWithSource(
  event: SessionEventLike,
  maxMessages: number,
): Promise<SessionMessageReadResult> {
  const sessionFile = resolveSessionFilePath(event)
  if (!sessionFile) {
    return { turns: [], sessionFile: null, sourceFile: null, sourceTurns: 0 }
  }

  const candidates = [sessionFile, ...(await findResetFiles(sessionFile))]
  let fallback: ConversationTurn[] = []
  let fallbackSource: string | null = null

  for (const candidate of candidates) {
    const turns = await readSessionTurnsFromFile(candidate)
    if (turns.length >= 2) {
      return {
        turns: turns.slice(-maxMessages),
        sessionFile,
        sourceFile: candidate,
        sourceTurns: turns.length,
      }
    }

    if (turns.length > fallback.length) {
      fallback = turns
      fallbackSource = candidate
    }
  }

  return {
    turns: fallback.slice(-maxMessages),
    sessionFile,
    sourceFile: fallbackSource,
    sourceTurns: fallback.length,
  }
}
```

### hooks/zettelclaw/lib/vault-path.ts

```typescript
import { access, readdir } from "node:fs/promises"
import { homedir } from "node:os"
import { join, resolve } from "node:path"

import { FALLBACK_VAULT_CANDIDATES } from "./folders"
import { asRecord } from "./json"

function expandHome(inputPath: string): string {
  if (inputPath === "~") {
    return homedir()
  }

  if (inputPath.startsWith("~/")) {
    return resolve(homedir(), inputPath.slice(2))
  }

  return inputPath
}

async function hasObsidianVault(pathToDir: string): Promise<boolean> {
  try {
    await access(join(pathToDir, ".obsidian"))
    return true
  } catch {
    return false
  }
}

async function findVaultPath(candidatePath: string): Promise<string | null> {
  const resolved = resolve(expandHome(candidatePath))

  if (await hasObsidianVault(resolved)) {
    return resolved
  }

  const nestedVault = join(resolved, "vault")
  if (await hasObsidianVault(nestedVault)) {
    return nestedVault
  }

  try {
    const entries = await readdir(resolved, { withFileTypes: true })

    const sortedDirectories = entries
      .filter((entry) => entry.isDirectory())
      .sort((a, b) => a.name.localeCompare(b.name))

    for (const entry of sortedDirectories) {
      const childPath = join(resolved, entry.name)
      if (await hasObsidianVault(childPath)) {
        return childPath
      }
    }
  } catch {
    return null
  }

  return null
}

function readExtraPathsFromConfig(cfg: unknown): unknown[] {
  const cfgRecord = asRecord(cfg)

  const directMemorySearch = asRecord(cfgRecord.memorySearch)
  const agents = asRecord(cfgRecord.agents)
  const defaults = asRecord(agents.defaults)
  const defaultMemorySearch = asRecord(defaults.memorySearch)

  const directPaths = Array.isArray(directMemorySearch.extraPaths) ? directMemorySearch.extraPaths : []
  const defaultPaths = Array.isArray(defaultMemorySearch.extraPaths) ? defaultMemorySearch.extraPaths : []

  return [...directPaths, ...defaultPaths]
}

export async function resolveVaultPath(cfg: unknown, hookConfig: unknown): Promise<string | null> {
  const hookRecord = asRecord(hookConfig)
  const explicitVaultPath = hookRecord.vaultPath

  if (typeof explicitVaultPath === "string" && explicitVaultPath.trim().length > 0) {
    const resolvedExplicit = resolve(expandHome(explicitVaultPath.trim()))
    const discovered = await findVaultPath(resolvedExplicit)
    return discovered ?? resolvedExplicit
  }

  for (const candidate of readExtraPathsFromConfig(cfg)) {
    if (typeof candidate !== "string" || candidate.trim().length === 0) {
      continue
    }

    const resolved = await findVaultPath(candidate)
    if (resolved) {
      return resolved
    }
  }

  for (const candidate of FALLBACK_VAULT_CANDIDATES) {
    const resolved = await findVaultPath(candidate)
    if (resolved) {
      return resolved
    }
  }

  return null
}
```

### package.json

```json
{
  "name": "@zettelclaw/skill",
  "version": "2026.2.23",
  "description": "Zettelclaw skill package for OpenClaw and ClawHub",
  "private": false,
  "type": "module",
  "files": [
    "SKILL.md",
    "hooks",
    "templates"
  ],
  "clawhub": {
    "skill": {
      "entry": "SKILL.md",
      "hooksDir": "hooks",
      "templatesDir": "templates"
    }
  },
  "scripts": {
    "lint": "biome check . && tsgo --noEmit",
    "lint:biome": "biome check .",
    "lint:typecheck": "tsgo --noEmit",
    "fix": "biome check --write ."
  },
  "devDependencies": {
    "@types/bun": "1.2.5"
  }
}
```

### tsconfig.json

```json
{
  "$schema": "https://json.schemastore.org/tsconfig",
  "extends": "../../tsconfig.base.json",
  "compilerOptions": {
    "lib": ["es2022", "dom"],
    "types": ["bun", "node"]
  },
  "include": ["hooks/**/*.ts"],
  "exclude": ["node_modules", "dist"]
}
```

