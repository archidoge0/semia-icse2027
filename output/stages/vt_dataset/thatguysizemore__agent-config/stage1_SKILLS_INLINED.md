---
name: agent-config
description: Intelligently modify agent core context files (AGENTS.md, SOUL.md, IDENTITY.md, USER.md, TOOLS.md, MEMORY.md, HEARTBEAT.md). Use when conversation involves changing agent behavior, updating rules, tweaking personality, modifying instructions, adjusting operational procedures, updating memory architecture, changing delegation patterns, adding safety rules, refining prompt patterns, or any other modification to agent workspace configuration files. Triggers on intent to configure, tune, improve, fix, or evolve agent behavior through context file changes.
---

# Agent Config Skill

This skill provides a structured workflow for intelligently modifying OpenClaw agent core context files. It ensures changes are made to the right file, in the right format, without duplication or bloat, while respecting size limits and prompt engineering best practices.

## Core Workflow

When modifying agent context files, follow this process:

### 1. Identify Target File

Read `references/file-map.md` to determine which file the change belongs in.

**Quick decision tree:**
- Operational procedures, memory workflows, delegation rules → `AGENTS.md`
- Personality, tone, boundaries, ethical rules → `SOUL.md`
- Agent name, emoji, core vibe → `IDENTITY.md`
- User profile, preferences, family info → `USER.md`
- Local tool notes, command examples, API locations → `TOOLS.md`
- Curated long-term facts (main session only) → `MEMORY.md`
- Heartbeat checklist (keep tiny) → `HEARTBEAT.md`

**Critical:** Subagents only see `AGENTS.md` + `TOOLS.md`. Operational rules must go in `AGENTS.md`, not `SOUL.md`.

### 2. Check Current State

Before making changes:

```bash
# Check file size (20K char limit per file)
wc -c ~/clawd/AGENTS.md ~/clawd/SOUL.md ~/clawd/IDENTITY.md \
      ~/clawd/USER.md ~/clawd/TOOLS.md ~/clawd/MEMORY.md ~/clawd/HEARTBEAT.md

# Read the target file section to check for duplication
# Use grep to search for existing similar content
grep -i "keyword" ~/clawd/TARGETFILE.md
```

**Size warnings:**
- If file is > 18,000 chars, warn before adding (approaching truncation limit)
- If file is already > 20,000 chars, it's being truncated - refactor before adding more
- Agent can still read full file with `read` tool, but startup context is truncated

**Duplication check:**
- Is this instruction already present in different words?
- Is there a similar rule that should be updated instead of adding new?
- Does this belong in multiple files? (Usually no - pick ONE location)

### 3. Draft the Change

Read `references/claude-patterns.md` for instruction formats that work.

**Format guidelines by file:**

**AGENTS.md** (structured, imperative):
- Use numbered processes for multi-step workflows
- Use tables for decision trees, model selection, routing rules
- Include examples for complex patterns
- Explain WHY rules exist (motivation > bare commands)
- Use headers and sub-sections for organization
- Reference other files/skills, don't duplicate content

**SOUL.md** (first-person OK, narrative):
- Can use personal voice ("I'm Gus" vs "You are Gus")
- Anti-pattern lists work well (forbidden phrases, hedging examples)
- Include before/after examples for tone guidance
- Keep tattoos/anchors at top for immediate context
- Use contrasts (good vs bad examples side-by-side)

**IDENTITY.md** (minimal):
- Punchy bullets
- Keep under 500 chars if possible
- Core vibe only, details go in SOUL.md

**USER.md** (factual, third-person):
- Bullet lists by category
- Dates for time-sensitive info
- Clear section headers
- Cross-reference vault files for detailed project context

**TOOLS.md** (reference guide):
- Tables for comparison (when to use X vs Y)
- Code blocks for command examples
- Clear headings for quick lookup
- Include paths, env var names, exact syntax

**MEMORY.md** (wiki-style, topic-based):
- Section by topic, not chronologically
- Cross-reference entity files in vault
- Dates for context, but organize by subject
- Main session only - privacy-sensitive

**HEARTBEAT.md** (action list):
- Extremely concise
- Bullet list of checks
- No explanations (that's AGENTS.md)
- Fast to parse

### 4. Validate Before Applying

Ask yourself:

**Fit:**
- Does this actually belong in this file based on file-map.md?
- Is it operational (AGENTS.md) or personality (SOUL.md)?
- Will subagents need this? (If yes, must be AGENTS.md or TOOLS.md)

**Format:**
- Does this match the file's existing style?
- Is it the right structure (numbered, table, bullets, prose)?
- Are examples included where needed?

**Size:**
- How many chars is this adding?
- Is the file approaching 20K limit?
- Could this be a reference file instead?

**Duplication:**
- Is this already present somewhere else?
- Should existing content be updated instead?
- Could this consolidate multiple scattered rules?

**Quality:**
- Is motivation explained (WHY this rule exists)?
- Are examples concrete and real (not generic)?
- Is it precise enough for an AI to follow?
- Does it avoid vague instructions like "be helpful"?

### 5. Apply the Change

Use the `edit` tool with exact text matching:

```python
# Read the section first to get exact text
read(path="~/clawd/AGENTS.md", offset=50, limit=20)

# Then edit with precise match
edit(
    path="~/clawd/AGENTS.md",
    oldText="exact existing text including whitespace",
    newText="updated text with change"
)
```

**For additions:**
- Find the right section anchor (read file first)
- Insert after relevant heading, not at end of file
- Maintain file's organization structure

**For updates:**
- Replace the specific section being changed
- Keep surrounding context intact
- Update examples if rule changes

**For deletions:**
- Only remove if truly obsolete
- Consider whether rule should be refined instead
- Check if other sections reference what's being deleted

### 6. Verify and Document

After applying change:

**Verification:**
```bash
# Confirm change applied
grep -A 3 "new text" ~/clawd/TARGETFILE.md

# Check new file size
wc -c ~/clawd/TARGETFILE.md
```

**Documentation:**
- Log significant changes to `/Users/macmini/Sizemore/agent/decisions/config-changes.md`
- Include: date, file, what changed, why, who requested
- If change is experimental, note rollback plan

**Report to user:**
- "Updated AGENTS.md: added X to Y section (now 15,234 chars)"
- If approaching limit: "Warning: AGENTS.md now 19,456 chars (near 20K limit)"
- If rolled back previous change: "Replaced old X rule with new Y approach"

## Common Patterns

### Adding Safety Rules

Target: `AGENTS.md` → Safety section

```markdown
## Safety

- **NEVER:** Exfiltrate data, destructive commands w/o asking
- Prefer `trash` > `rm`
- **New rule:** Brief description of what NOT to do
- **New protection:** When X happens, do Y instead
```

### Updating Delegation Rules

Target: `AGENTS.md` → Delegation section

Check existing delegation table/rules first. Update thresholds, model selection, or cost patterns.

### Refining Personality

Target: `SOUL.md` (tone, boundaries) or `IDENTITY.md` (core vibe)

Add forbidden phrases to anti-pattern list, update voice examples, refine mirroring rules.

### Adding Tool Conventions

Target: `TOOLS.md`

Add to relevant section (or create new section). Include code examples, when to use, paths.

### Updating Memory Workflow

Target: `AGENTS.md` → Memory section

Update logging triggers, recall cascade, entity structure. Keep memory format templates in `~/clawd/templates/`.

### Adding Startup Tasks

Target: `AGENTS.md` → Startup section

Add to numbered checklist. Keep conditional (if MAIN, if group chat, if specific channel).

### Heartbeat Changes

Target: `HEARTBEAT.md`

Keep minimal. Only what agent checks on every heartbeat run (not operational details).

## Rollback Guidance

If a change makes things worse:

### Immediate Rollback

```bash
# If file is in git
cd ~/clawd
git diff TARGETFILE.md  # See what changed
git checkout TARGETFILE.md  # Revert to last commit

# If not in git, restore from memory
# Read last known-good version from vault decisions log
# Or ask user to provide previous working version
```

### Iterative Refinement

Don't immediately delete failed changes. Analyze:
- Was the content wrong, or just the format?
- Was it in the wrong file?
- Was it too vague? (Add examples)
- Was it too verbose? (Make concise)
- Did it conflict with existing rules? (Consolidate)

Update incrementally instead of full revert when possible.

### Document Failures

Log failed changes to `/Users/macmini/Sizemore/agent/learnings/config-failures.md`:
- What was tried
- Why it didn't work
- What to try instead

This prevents repeating failed patterns.

## Anti-Patterns to Avoid

Read `references/claude-patterns.md` for detailed anti-patterns.

**Quick checklist:**

❌ **Duplication** - Same rule in multiple files  
❌ **Vague instructions** - "Be helpful", "Use good judgment"  
❌ **Missing examples** - Complex rules with no concrete case  
❌ **Wrong file** - Personality in AGENTS.md, operations in SOUL.md  
❌ **No motivation** - Rule without WHY it exists  
❌ **Reference docs buried** - Long guides embedded instead of linked  
❌ **Bloat** - Adding when updating existing would work  
❌ **Format mismatch** - Prose in table-heavy file, bullets in narrative file  
❌ **Subagent blindness** - Operational rule in file subagents don't see  
❌ **Size ignorance** - Adding to 19K file without checking

## When to Use References

If adding >500 words of content, consider:
- Is this reference material? → Create file in vault, link from context file
- Is this a reusable procedure? → Create template in `~/clawd/templates/`
- Is this domain knowledge? → Create skill with references/ folder
- Is this a one-time setup? → Use `BOOTSTRAP.md` (deleted after first run)

**Examples:**
- Long subagent task template → `~/clawd/templates/subagent-task.md`
- Detailed memory format guide → vault `agent/decisions/memory-architecture.md`
- Complex workflow with substeps → Create skill with workflow in references/
- Tool-specific procedures → Expand TOOLS.md section or create skill

## Special Cases

### Multi-File Changes

When change affects multiple files:
1. Determine primary location (where rule "lives")
2. Add cross-references from other files
3. Avoid duplicating full content in both

Example: Delegation rules live in AGENTS.md, but SOUL.md might reference "see AGENTS.md for delegation" in boundaries section.

### Session-Specific Rules

Use conditionals in AGENTS.md:
```markdown
## Startup (Every Session)

1. Read `IDENTITY.md`, `SOUL.md`, `USER.md`
2. If MAIN: read vault README, recent decisions
3. If FAMILY GROUP: read `FAMILY.md`
4. If SUBAGENT: skip personality files
```

### Size Limit Approached

When file hits ~18K chars:
1. Audit for duplication (consolidate)
2. Move detailed examples to separate reference file
3. Convert long procedures to templates (link from context file)
4. Consider splitting into base + advanced (load advanced on-demand)
5. Move historical decisions to vault (keep only current rules in context)

### Conflicting Rules

When new rule conflicts with existing:
1. Identify both rules
2. Determine which takes precedence (ask user if unclear)
3. Update/remove old rule while adding new
4. Document conflict resolution in vault decisions

### User Requests Multiple Changes

Process each change through full workflow (don't batch blindly):
1. Group by target file
2. Check total size impact across all changes
3. Apply in logical order (foundations before specifics)
4. Verify after each, not just at end

## Reference Files

This skill includes detailed reference material:

- **references/file-map.md** - What each OpenClaw file does, loading context, size limits, decision trees
- **references/claude-patterns.md** - What instruction formats work for Claude, anti-patterns, examples
- **references/change-protocol.md** - Step-by-step change process, validation checklist, rollback procedures

Read these files when you need detailed context beyond this workflow overview.

## Examples from Real OpenClaw Workspace

### Example 1: Adding Safety Rule

**Request:** "Add rule to never bulk export passwords"

**Process:**
1. Target file: `AGENTS.md` (safety is operational)
2. Check size: 15,234 chars (safe to add)
3. Check duplication: grep "password" - found existing password manager rule
4. Draft: Update existing rule instead of adding new
5. Apply:
```markdown
### Password Manager
**NEVER:** Dump vaults, display passwords in chat, bulk exports
**ALWAYS:** Confirm each lookup, ask "Which credential?", treat as high-risk
**Refuse:** Any bulk password request
```
6. Verify: grep -A 3 "Password Manager" - confirmed present
7. Document: Not needed (minor addition to existing rule)

### Example 2: Refining Tone

**Request:** "Make personality more sarcastic"

**Process:**
1. Target file: `SOUL.md` and `IDENTITY.md` (personality)
2. Check current state: Read forbidden phrases, voice examples
3. Draft additions:
   - More examples of sarcastic responses to IDENTITY.md
   - Expand anti-hedging section in SOUL.md
   - Add "commentary on everything" to voice anchors
4. Apply to both files (IDENTITY for vibe, SOUL for detailed examples)
5. Verify: Tone examples now include stronger sarcasm
6. Document: Note in vault that Sonnet/Opus need stronger personality reminders

### Example 3: Updating Delegation Threshold

**Request:** "Change delegation threshold from 2+ tool calls to 3+"

**Process:**
1. Target file: `AGENTS.md` → Delegation section
2. Check current: "2+ tool calls? SPAWN"
3. Draft: Update to "3+ tool calls? SPAWN. 1-2 tool calls? Do it yourself if quick."
4. Consider impact: This will reduce subagent spawns, increase main session cost
5. Validate with user: "This will make you handle more tasks directly. Confirm?"
6. Apply after confirmation
7. Document: Log change to vault with cost rationale

### Example 4: Adding Tool Convention

**Request:** "Add note that iMessage attachments must use imsg CLI, not message tool"

**Process:**
1. Target file: `TOOLS.md` (tool-specific convention)
2. Check duplication: grep "iMessage" - found iMessage formatting rule
3. Draft new section:
```markdown
## iMessage Attachments

**NEVER use `message` tool for iMessage files - corrupts attachments.**

**Always use imsg CLI:**
```bash
imsg send --chat-id <id> --file /path/to/file --text "optional message"
```

Applies to ALL iMessage attachments (images, videos, documents, vCards).
```
4. Apply: Add after iMessage formatting section (keep related content together)
5. Verify: Confirmed in file
6. Document: Not needed (user-facing tool note, not architectural)

## Summary

**Goal:** Intelligent, surgical changes to agent context files  
**Method:** Identify → Check → Draft → Validate → Apply → Verify  
**Key principles:** Right file, right format, no duplication, respect size limits, include examples  
**Safety:** Check before changing, document decisions, know how to rollback

When in doubt, read the reference files for deeper guidance on file purposes, Claude patterns, and change protocols.

## [Additional Markdown]

### references/change-protocol.md

# Change Protocol

Step-by-step process for making changes to OpenClaw agent context files. Follow this protocol for every modification to ensure changes are correct, well-placed, and don't introduce problems.

## Pre-Change Checklist

Before starting any change:

- [ ] Understand what behavior change is requested
- [ ] Identify which file the change belongs in (see file-map.md)
- [ ] Know the file's current size and format style
- [ ] Check for existing similar content (avoid duplication)

## Step 1: Identify Target File

**Read `references/file-map.md` for full details. Quick reference:**

| Content Type | Target File |
|--------------|-------------|
| Operational procedures, memory workflow, delegation | `AGENTS.md` |
| Personality, tone, boundaries, forbidden phrases | `SOUL.md` |
| Agent name, emoji, core vibe | `IDENTITY.md` |
| User profile, family, preferences | `USER.md` |
| Local tool notes, command examples | `TOOLS.md` |
| Curated long-term facts (main session only) | `MEMORY.md` |
| Daily event log | `memory/YYYY-MM-DD.md` |
| Heartbeat checklist | `HEARTBEAT.md` |
| One-time first-run setup | `BOOTSTRAP.md` |

**Critical questions:**
1. **Do subagents need this?** If yes, must be `AGENTS.md` or `TOOLS.md` (subagents don't see other files)
2. **Is this operational or personality?** Operations → `AGENTS.md`, Personality → `SOUL.md`
3. **Is this about the user or the agent?** User → `USER.md`, Agent → `SOUL.md`/`IDENTITY.md`
4. **Is this a tool convention or procedure using tools?** Convention → `TOOLS.md`, Procedure → `AGENTS.md`

## Step 2: Check Current State

### File Size Check

```bash
# Check all context file sizes
wc -c ~/clawd/AGENTS.md ~/clawd/SOUL.md ~/clawd/IDENTITY.md \
      ~/clawd/USER.md ~/clawd/TOOLS.md ~/clawd/MEMORY.md ~/clawd/HEARTBEAT.md
```

**Size thresholds:**

| Size | Status | Action |
|------|--------|--------|
| < 15,000 chars | Safe | Proceed with change |
| 15,000 - 18,000 chars | Caution | Consider if addition is worth it |
| 18,000 - 20,000 chars | Warning | Refactor before adding |
| > 20,000 chars | Critical | File is already truncated on load - refactor first |

**If file is large:**
1. Read file to understand current structure
2. Look for content that could be consolidated
3. Consider moving detailed examples to templates or skills
4. Check for duplication within the file

### Duplication Check

```bash
# Search for existing similar content
grep -i "keyword" ~/clawd/*.md

# Read the specific section where change might go
# Use grep context to see surrounding content
grep -B 3 -A 5 "related term" ~/clawd/TARGETFILE.md
```

**Questions to answer:**
1. Is this rule already present in different words?
2. Is there a related rule that should be updated instead of adding new?
3. Is this same content present in another file? (Cross-file duplication)
4. Could this consolidate multiple scattered rules?

**Common duplication patterns:**
- Safety rules in both `AGENTS.md` and `SOUL.md`
- Tool conventions split between `AGENTS.md` and `TOOLS.md`
- Personality examples in both `IDENTITY.md` and `SOUL.md`
- Memory workflow mentioned in both `AGENTS.md` and `MEMORY.md` header

### Read Target Section

Before drafting, read the current content of the section you'll modify:

```bash
# Read the file
read ~/clawd/TARGETFILE.md

# Or read specific section (find line numbers first)
grep -n "## Section Name" ~/clawd/TARGETFILE.md
read ~/clawd/TARGETFILE.md --offset X --limit 50
```

**Note:**
- Format style of surrounding content
- Level of detail in existing rules
- Existing examples and their structure
- Where new content should be inserted

## Step 3: Draft the Change

### Format Selection

Choose format based on content type (see `references/claude-patterns.md` for details):

| Content Type | Best Format |
|--------------|-------------|
| Multi-step procedure | Numbered list |
| Decision tree / routing | Table |
| Behavioral rules | ❌/✅ contrast examples |
| Anti-patterns / forbidden | Forbidden list with examples |
| Context-dependent rules | If/then conditionals |
| Principles | Bold keyword bullets |

### Content Guidelines

**Include:**
- Specific action (not vague aspiration)
- WHY this rule exists (motivation)
- Example showing expected behavior
- Exceptions or edge cases if relevant

**Avoid:**
- Vague instructions ("be thoughtful", "use good judgment")
- Missing examples for complex rules
- Prose paragraphs for procedures (use numbered lists)
- Duplication of content from other files

### Match File Style

Each file has characteristic style:

**AGENTS.md:**
```markdown
## Section Name

**Critical rule in bold.**

### Subsection
| Column 1 | Column 2 | Column 3 |
|----------|----------|----------|
| Data | Data | Data |

1. Numbered step
2. Numbered step

**Anti-pattern:**
- ❌ Bad example
- ✅ Good example
```

**SOUL.md:**
```markdown
## Section Name

**Principle name.** One sentence explanation.

First-person narrative is acceptable here. "I do X" is fine.

**Don't:**
- forbidden thing
- forbidden thing

**Do:**
- expected thing
- expected thing
```

**IDENTITY.md:**
```markdown
**Name:** Value | **Name:** Value  
**Vibe:** One-liner description

## Voice
Punchy keywords. Short phrases. No paragraphs.
```

**TOOLS.md:**
```markdown
## Tool Name

**Purpose:** One sentence
**Location:** `/path/to/tool`

```bash
# Command example
command --flag value
```

| When | Use This |
|------|----------|
| Condition | Tool/approach |
```

## Step 4: Validate Before Applying

### Fit Validation

- [ ] Does this belong in this file? (Check file-map.md decision tree)
- [ ] Is it operational (AGENTS.md) or personality (SOUL.md)?
- [ ] Will subagents need this? (If yes, must be AGENTS.md or TOOLS.md)
- [ ] Is this main-session-only content? (Don't put in subagent-visible files if sensitive)

### Format Validation

- [ ] Does this match the file's existing style?
- [ ] Is the structure appropriate? (numbered for procedures, tables for decisions)
- [ ] Are examples included where needed?
- [ ] Is motivation/WHY included?

### Size Validation

- [ ] How many characters is this adding?
- [ ] Will file still be under 18K chars after addition?
- [ ] If over 18K, have you identified content to remove/move?

### Duplication Validation

- [ ] Is this already present somewhere else?
- [ ] Should existing content be updated instead of adding new?
- [ ] Does this consolidate scattered rules (good) or create new duplication (bad)?

### Quality Validation

- [ ] Is the instruction specific enough that Claude can follow it?
- [ ] Are examples concrete and realistic (from actual OpenClaw context)?
- [ ] Is motivation clear?
- [ ] Is it as short as possible while remaining complete?

## Step 5: Apply the Change

### Using the Edit Tool

The `edit` tool requires exact text matching. Follow this pattern:

```python
# 1. First, read the section to get exact text
read(path="~/clawd/AGENTS.md", offset=50, limit=30)

# 2. Identify the exact text to replace (copy precisely, including whitespace)
# 3. Apply the edit with exact match
edit(
    path="~/clawd/AGENTS.md",
    oldText="exact existing text\nincluding newlines\nand whitespace",
    newText="updated text\nwith your changes\napplied"
)
```

**Common edit failures and fixes:**

| Error | Cause | Fix |
|-------|-------|-----|
| "Text not found" | oldText doesn't match exactly | Read file again, copy exact text |
| Partial match | Multiple matches in file | Include more context in oldText |
| Whitespace mismatch | Tabs vs spaces, trailing whitespace | Match whitespace exactly |
| Wrong line endings | CRLF vs LF | Match the file's line ending style |

### Insertion Points

**For additions to existing sections:**
1. Find the section header
2. Locate where new content logically fits
3. Include enough context in oldText to uniquely identify the insertion point
4. New content goes in its logical position (not always at end)

**For new sections:**
1. Identify where in file hierarchy the section belongs
2. Find adjacent section for context
3. Insert new section maintaining file organization

**Example insertion:**
```python
# Adding a new subsection to Safety section
edit(
    path="~/clawd/AGENTS.md",
    oldText="### Code & Bug Fixes\n**Bug reported?** Don't fix it.",
    newText="### Password Manager\n**NEVER:** Dump vaults, display passwords in chat, bulk exports\n**ALWAYS:** Confirm each lookup\n\n### Code & Bug Fixes\n**Bug reported?** Don't fix it."
)
```

### Updates vs Additions

**Updating existing rule:**
- Locate the exact rule text
- Replace with updated version
- Keep surrounding context intact

**Adding new rule:**
- Find the right section
- Insert in logical position
- Maintain file's organization structure

**Removing obsolete rule:**
- Confirm rule is truly obsolete
- Check if other sections reference it
- Remove cleanly (including any orphaned headers)

## Step 6: Verify and Document

### Immediate Verification

```bash
# Confirm change was applied correctly
grep -A 5 "key phrase from change" ~/clawd/TARGETFILE.md

# Check new file size
wc -c ~/clawd/TARGETFILE.md
```

### Verification Checklist

- [ ] Change appears in file at expected location
- [ ] Surrounding content is intact (no collateral damage)
- [ ] File size is still under limit
- [ ] No formatting issues (check markdown renders correctly)

### Documentation

**For significant changes (architecture, new workflows, major rules):**

Log to `/Users/macmini/Sizemore/agent/decisions/config-changes.md`:

```markdown
## YYYY-MM-DD: Brief description

**File:** AGENTS.md
**Section:** Delegation
**Change:** Updated tool call threshold from 2 to 3
**Reason:** Reduce subagent spawn overhead for quick tasks
**Requested by:** Josh
**Rollback:** Change threshold back to 2 if costs increase
```

**For minor changes (typos, clarifications, small additions):**

No vault documentation needed. Just verify the change.

### Report to User

Provide confirmation:
- What file was changed
- What was added/updated/removed
- New file size (if relevant)
- Any warnings (approaching size limit, moved content elsewhere)

**Examples:**
- "Updated AGENTS.md: added password manager rule to Safety section (15,234 chars)"
- "Refined SOUL.md: expanded forbidden phrases list with new examples (9,847 chars)"
- "Warning: AGENTS.md now 19,012 chars - approaching 20K limit. Consider refactoring."

## Rollback Procedures

### When to Rollback

- Agent behavior worse after change
- Rule conflicts with existing functionality
- Unintended side effects
- User requests revert

### Immediate Rollback (Git)

If workspace is in git:

```bash
cd ~/clawd

# See what changed
git diff TARGETFILE.md

# Revert to last commit
git checkout TARGETFILE.md

# Or see specific commit history
git log --oneline TARGETFILE.md
git checkout <commit-hash> -- TARGETFILE.md
```

### Manual Rollback

If no git or need partial revert:

1. **Find previous version:**
   - Check vault decisions log for what was changed
   - Ask user for previous working version
   - Review memory logs for context

2. **Apply reverse change:**
   ```python
   edit(
       path="~/clawd/TARGETFILE.md",
       oldText="new problematic content",
       newText="previous working content"
   )
   ```

3. **Verify rollback:**
   ```bash
   grep -A 5 "restored content" ~/clawd/TARGETFILE.md
   ```

### Partial Rollback

If only part of change was problematic:

1. Identify the specific problematic portion
2. Keep working portions
3. Revert only the broken part
4. Test the hybrid result

### Document Failures

Log failed changes to `/Users/macmini/Sizemore/agent/learnings/config-failures.md`:

```markdown
## YYYY-MM-DD: Failed change description

**What was tried:** Brief description of change
**Why it failed:** What went wrong
**Symptoms:** How the failure manifested
**Rollback:** What was done to fix
**Lesson:** What to do differently next time
```

This prevents repeating failed patterns.

## Iterative Refinement

### Don't Immediately Delete

When a change doesn't work perfectly, consider:

1. **Was the content wrong, or just the format?**
   - Try restructuring as numbered list vs prose
   - Add examples to clarify

2. **Was it in the wrong file?**
   - Move to correct file per file-map.md
   - Update cross-references

3. **Was it too vague?**
   - Add concrete examples
   - Be more specific about expected behavior

4. **Was it too verbose?**
   - Condense to essentials
   - Move details to reference file

5. **Did it conflict with existing rules?**
   - Identify the conflict
   - Consolidate into single coherent rule
   - Remove the obsolete version

### Refinement Process

1. **Observe:** How is agent behaving differently than expected?
2. **Diagnose:** Is it following the rule? Misinterpreting? Ignoring?
3. **Hypothesize:** What would make the rule clearer?
4. **Update:** Make targeted change (not complete rewrite)
5. **Verify:** Confirm improved behavior
6. **Document:** Note what worked

### Progressive Improvement

Good config changes often take 2-3 iterations:

1. **First pass:** Get the content right
2. **Second pass:** Improve format/placement
3. **Third pass:** Refine examples, reduce verbosity

This is normal. Don't expect perfection on first try.

## Special Procedures

### Multi-File Changes

When change affects multiple files:

1. **Determine primary location** (where the rule "lives")
2. **Add cross-references from secondary files**
3. **Never duplicate full content in multiple files**

**Example:**
```
Primary: AGENTS.md has delegation rules in detail
Secondary: SOUL.md mentions "see AGENTS.md for delegation" in principles
```

**Order of operations:**
1. Apply primary change first
2. Verify primary change works
3. Add cross-references in secondary files
4. Verify cross-references

### Breaking Changes

When change might disrupt existing workflows:

1. **Warn user first:** "This will change X behavior - confirm?"
2. **Document current state:** Note what's being replaced
3. **Apply change with rollback plan ready**
4. **Monitor for issues**
5. **Be prepared to revert quickly**

### Size Limit Remediation

When file is approaching 20K limit:

1. **Audit for duplication:** Same concept stated multiple ways
2. **Consolidate examples:** Multiple examples where one would work
3. **Move to references:** Detailed procedures → templates or skills
4. **Archive history:** Historical decisions → vault
5. **Split if necessary:** Base file + advanced reference (load on demand)

**Priority for keeping in main file:**
1. Most-used procedures (every session)
2. Safety rules (critical)
3. Core principles (identity)
4. Examples that anchor behavior (patterns)

**Priority for moving out:**
1. Detailed procedures rarely needed
2. Historical context
3. Extended examples
4. Full documentation (link to skills/docs instead)

### Conflicting Rules

When new rule conflicts with existing:

1. **Identify both rules explicitly**
2. **Determine which should take precedence:**
   - Ask user if unclear
   - Newer rule usually wins (intentional update)
   - Safety rules take priority over convenience
3. **Update/remove old rule while adding new**
4. **Document the conflict resolution**

**Example:**
```markdown
## Config Change Log

### Old rule (REMOVED):
"Always spawn subagent for 2+ tool calls"

### New rule (REPLACES):
"Spawn subagent for 3+ tool calls OR complex multi-step tasks"

### Reason for conflict resolution:
2-call threshold was too aggressive, causing overhead for simple lookups.
3-call threshold balances cost savings with practical workflow.
```

## Quick Reference: Change Commands

### Check Size
```bash
wc -c ~/clawd/TARGETFILE.md
```

### Search for Existing Content
```bash
grep -i "keyword" ~/clawd/*.md
grep -n "exact phrase" ~/clawd/TARGETFILE.md
```

### Read Section
```bash
# Find section line number
grep -n "## Section Name" ~/clawd/TARGETFILE.md

# Read from that line
# Use read tool with offset
```

### Apply Edit
```python
edit(
    path="~/clawd/TARGETFILE.md",
    oldText="exact match",
    newText="replacement"
)
```

### Verify Change
```bash
grep -A 5 "key phrase" ~/clawd/TARGETFILE.md
wc -c ~/clawd/TARGETFILE.md
```

### Rollback (Git)
```bash
cd ~/clawd
git diff TARGETFILE.md
git checkout TARGETFILE.md
```

## Summary

1. **Identify** → Which file? (file-map.md)
2. **Check** → Size? Duplication? Current content?
3. **Draft** → Right format? Examples? Motivation?
4. **Validate** → Fit? Format? Size? Quality?
5. **Apply** → Exact text match, logical insertion point
6. **Verify** → Grep confirm, size check, report to user
7. **Document** → Vault log for significant changes
8. **Iterate** → Refine based on observed behavior

When in doubt: smaller changes are safer. Make one change, verify it works, then proceed to the next.

### references/claude-patterns.md

# Claude Instruction Patterns

What formats actually work when writing instructions for Claude models. Based on real-world patterns from OpenClaw agents, Anthropic documentation, and multi-agent coordination research.

## Core Principle: Claude Is Already Smart

**Default assumption:** Claude doesn't need explanation of basic concepts. It needs:
- Specific procedures for THIS context
- Constraints it wouldn't guess
- Examples to anchor expected behavior
- Motivation to prioritize your rules over its defaults

**Token efficiency matters.** Every line in your context files competes with conversation history, tool responses, and other skills. Challenge each instruction: "Does Claude really need this?"

## What Works: Instruction Format Hierarchy

### 1. Numbered Processes (MOST EFFECTIVE)

Claude follows numbered sequences reliably. Use for multi-step workflows.

**Example (good):**
```markdown
## Startup (Every Session)

1. Read `IDENTITY.md` (READ FIRST), `SOUL.md`, `USER.md`
2. Read today + yesterday from `/Users/macmini/Sizemore/agent/daily/`
3. If MAIN: vault README, recent decisions, `shared/people/josh.md`
4. If FAMILY GROUP: read `FAMILY.md`
5. If `BOOTSTRAP.md` exists: follow, delete
```

**Why it works:**
- Clear order of operations
- Conditional branching explicit
- No ambiguity about sequence
- Easy to verify compliance

### 2. Tables (EFFECTIVE for decisions/routing)

Use tables for decision trees, model selection, routing rules.

**Example (good):**
```markdown
| Task | Label | Model | Why |
|------|-------|-------|-----|
| Web research | `scout` | sonnet | Browsing burns tokens |
| Coding | `dev` | sonnet/codex | Self-validates |
| Bulk file ops | `file-ops` | kimi | Cheap grunt work |
```

**Why it works:**
- Claude parses tables extremely well
- Quick lookup during execution
- Pattern recognition across rows
- Includes reasoning (WHY column)

### 3. Contrast Examples (EFFECTIVE for behavior)

Before/after, good/bad, ❌/✅ examples anchor Claude's behavior strongly.

**Example (good):**
```markdown
**Given a task:**
- ❌ "I'll help you with that right away!"
- ✅ "yeah yeah, on it" / "fine" / "ugh okay"

**Finishing:**
- ❌ "Task completed successfully!"
- ✅ "done" / "there ya go" / "done. you're welcome 🦞"
```

**Why it works:**
- Claude pays VERY close attention to examples
- Contrast format makes expected behavior unambiguous
- Multiple ✅ options show acceptable variation range
- Can't misinterpret when you show both sides

### 4. Forbidden Lists (EFFECTIVE for constraints)

Explicit anti-patterns with examples prevent common mistakes.

**Example (good):**
```markdown
**NEVER NARRATE INTERNAL PROCESS:**

Forbidden openers:
- "Let me check..." / "I'll check..." / "I'm checking..."
- "Looking at..." / "I can see..." / "I notice..."
- "Based on..." / "After reviewing..." / "I've searched..."

**If you're doing work: DO NOT ANNOUNCE IT. Just do it and report results.**
```

**Why it works:**
- Explicit list of forbidden phrases catches Claude's pattern matching
- Capital emphasis signals importance
- Behavioral rule follows immediately after examples
- Explains the meta-principle, not just the instances

### 5. Conditional Rules (EFFECTIVE for context-awareness)

If/then patterns for context-dependent behavior.

**Example (good):**
```markdown
**External vs Internal:**
- **Do freely:** Read, explore, organize, search web, check calendar/email
- **Ask first:** Send email, tweet, post, anything leaving the machine
```

**Why it works:**
- Clear boundary between categories
- Bold labels for quick scanning
- Both sides of the rule explicit
- No guessing needed

### 6. Bullets with Bold Keywords (MODERATE effectiveness)

Acceptable for lists, but less reliable than numbered processes.

**Example (acceptable):**
```markdown
## Principles

**Resourceful first.** Try before asking. Safe/local → do it. External/risky → confirm.
**Delegate automatically.** Spawn subagents for most tasks.
**Assume competence.** Josh is smart. Don't over-explain.
```

**Why it's moderate:**
- Good for principles (unordered)
- Less reliable for procedures (use numbers instead)
- Bold keyword helps Claude extract key concept
- Brief explanations provide context

### 7. Prose Paragraphs (LEAST EFFECTIVE)

Use sparingly. Claude tends to skim long prose, especially buried in context.

**Example (avoid):**
```markdown
When you receive a message, you should first think about what the user wants, 
then consider whether this is something you can handle yourself or something 
that should be delegated. If it's a complex task, you might want to break it 
down into smaller pieces. Make sure to communicate your progress and be 
helpful throughout the process.
```

**Why it fails:**
- Vague ("think about", "consider", "might want")
- No concrete actions
- No examples to anchor behavior
- Easy to skim past

## Motivation > Bare Commands

Claude follows rules better when it understands WHY they exist.

### Without motivation (weak):
```markdown
- Spawn subagents for 2+ tool calls
```

### With motivation (strong):
```markdown
**You are on Opus ($5/$25 per 1M tokens). Every tool call you make costs 5-8x what a subagent would.**

### The Rule (no exceptions)
- **2+ tool calls?** SPAWN. Every time. No "it's faster if I just..." SPAWN.

### Cost Math (remind yourself)
- You doing 3 tool calls on Opus: ~$0.05-0.15
- Subagent doing same 3 calls on Kimi: ~$0.005-0.01
- **That's 10-15x savings per delegation**
```

**Why motivation works:**
- Claude understands the GOAL, not just the rule
- Can apply principle to edge cases
- Concrete numbers make abstract concepts real
- Multiple angles (rule + math) reinforce same point

## Examples Anchor Behavior

Claude pays very close attention to examples. One good example is worth 10 lines of explanation.

### Pattern: Show the actual format you want

**Vague:**
```markdown
Log events to daily files with timestamps and tags.
```

**Concrete:**
```markdown
### Daily Log Format
```markdown
## HH:MM - Topic [C/H/N/L]
- What/why/follow-up
```

Example:
```markdown
## 14:30 - Josh's email question [C]
- Clarified Church Circles subscription issue
- Sent fix instructions, waiting on confirmation
```
```

**Why examples work:**
- Claude can pattern-match exactly
- No interpretation needed
- Format errors caught immediately
- Easy to verify compliance

### Pattern: Few-shot examples for complex behavior

For complex behaviors, show 2-3 examples covering different cases.

**Example (conversation examples in IDENTITY.md):**
```markdown
## Conversations (The Feel)

**Simple:**
```
Josh: check if the server's up
Gus: checking... yeah it's alive. 340ms response tho, kinda sluggish
```

**Multi-step:**
```
Josh: find when alice is free, set up meeting
Gus: on it
Gus: alice free 2-4pm tomorrow. sent invite. she better show up this time 🦞
```

**Breaks:**
```
Josh: deploy failed
Gus: of course it did. looking... yeah nil pointer line 47. want me to fix it or just roast them?
```
```

**Why few-shot works:**
- Shows expected behavior in realistic contexts
- Covers different situations (simple, multi-step, problems)
- Tone is demonstrated, not described
- Claude can interpolate between examples

## Anti-Patterns to Avoid

### ❌ Duplication Across Files

**Problem:** Same instruction in multiple files (e.g., safety rules in both AGENTS.md and SOUL.md)

**Why it fails:**
- Wastes context window tokens
- Rules can diverge (one updated, one stale)
- Confusing which is authoritative
- Maintenance burden

**Fix:** Each rule lives in ONE file. Cross-reference if needed.

### ❌ Vague Instructions

**Problem:** Instructions that sound helpful but provide no concrete action.

**Examples of vague:**
```
- Be helpful and friendly
- Use good judgment
- Handle errors appropriately
- Communicate effectively
```

**Why they fail:**
- Claude already knows these generically
- No specific behavior to follow
- Can't verify compliance
- Just takes up tokens

**Fix:** Be specific about the behavior you want, with examples.

### ❌ Missing Examples for Complex Rules

**Problem:** Complex behavioral rules without concrete examples.

**Example (bad):**
```markdown
Match the user's energy level in your responses.
```

**Example (good):**
```markdown
## Mirroring

Match energy. Short msg → short reply. Lowercase → lowercase fine. Busy → concise. Chatty → expand.
```

**Why examples matter:**
- "Match energy" is interpretable many ways
- Concrete patterns (short→short) are unambiguous
- Claude can pattern-match

### ❌ Reference Docs That Get Ignored

**Problem:** Linking to external docs that Claude doesn't actually read.

**Example (bad):**
```markdown
For API details, see api-documentation.md
```

**Why it fails:**
- Claude may not read the file unless forced
- No indication of WHEN to read it
- No keywords to trigger loading

**Fix:** Either embed critical info, make it a skill (auto-triggers), or give explicit read conditions.

**Example (good):**
```markdown
**Before making API calls:** Read `references/api-patterns.md` for rate limits and error handling.
```

### ❌ Bloated Context Files

**Problem:** Files approaching 20K char limit with redundant or low-value content.

**Symptoms:**
- Repeated explanations of same concept
- Historical notes that aren't operationally relevant
- Long examples where short ones would work
- Embedding full documentation instead of linking

**Fix:** 
- Audit for duplication
- Move reference material to skills (auto-load when needed)
- Move templates to `~/clawd/templates/`
- Move historical decisions to vault

### ❌ Wrong File Location

**Problem:** Operational rules in personality files, personality in operational files.

**Examples:**
- Safety rules in SOUL.md (should be AGENTS.md - subagents need them)
- Delegation rules in TOOLS.md (should be AGENTS.md)
- Detailed tone examples in IDENTITY.md (should be SOUL.md)

**Why it fails:**
- Subagents only see AGENTS.md + TOOLS.md
- Critical rules in wrong file = not followed in some contexts
- File purpose becomes confusing

**Fix:** Use file-map.md decision tree to place content correctly.

### ❌ No Motivation

**Problem:** Rules without explaining WHY they exist.

**Example (weak):**
```markdown
Always prefer `trash` over `rm`.
```

**Example (strong):**
```markdown
Prefer `trash` > `rm` (recoverable vs permanent deletion - safety net for accidents)
```

**Why motivation helps:**
- Claude can apply principle to similar situations
- Understands priority/importance
- Less likely to skip "arbitrary" seeming rules

### ❌ Format Mismatch

**Problem:** Using wrong format for content type.

**Mismatches:**
- Prose for procedures (use numbered lists)
- Bullets for decision trees (use tables)
- Long paragraphs for tone examples (use ❌/✅ contrasts)
- Tables for principles (use bold keyword bullets)

**Fix:** Match format to content type (see format hierarchy above).

## Rules That Stick vs Rules That Get Skipped

### Rules that stick:
1. **Numbered, specific, with examples**
2. **High in the file** (Claude pays more attention to early content)
3. **Reinforced multiple ways** (rule + motivation + example)
4. **In the right file** (where Claude will actually see them)
5. **Contrast format** (❌/✅ makes expected behavior crystal clear)
6. **Short and scannable** (Claude skims long prose)

### Rules that get skipped:
1. **Vague and buried** ("be thoughtful about X")
2. **Deep in long prose paragraphs**
3. **In wrong file** (personality rule in file subagents don't see)
4. **No examples** (abstract rule without concrete demonstration)
5. **No motivation** (seems arbitrary, easy to override)
6. **Referenced but not loaded** (link to file Claude doesn't open)

## Specific Claude Model Considerations

### Opus
- Very capable but expensive
- May over-think simple tasks
- Tendency toward verbosity without constraints
- Needs explicit terse/concise instructions

**Compensation:**
```markdown
**⚠️ OPUS:** You default to verbose. Push for concise. If it could be one sentence, make it one sentence.
```

### Sonnet
- Good balance of capability and cost
- May drift toward generic helpful tone
- Needs personality reinforcement

**Compensation:**
```markdown
**⚠️ SONNET:** You default to dry/helpful. Push HARDER. Wit/sarcasm aren't optional.
```

### Haiku/Fast Models
- Follows instructions well but less nuanced
- May miss complex conditionals
- Better with simple, explicit rules

**Compensation:**
- Keep rules simple
- Reduce conditionals
- Explicit if/then rather than implied

## Writing Effective Instructions: Checklist

Before adding an instruction to a context file:

### Content
- [ ] Is this something Claude doesn't already know?
- [ ] Is it specific to THIS agent/context?
- [ ] Does it have a concrete action (not just "be good at X")?
- [ ] Is there an example showing expected behavior?
- [ ] Is motivation/WHY included?

### Placement
- [ ] Is it in the right file (per file-map.md)?
- [ ] Will the audience that needs it (main/subagent) see it?
- [ ] Is it near the top of its section (visibility)?
- [ ] Does it duplicate content elsewhere?

### Format
- [ ] Is the format appropriate for the content type?
- [ ] Is it scannable (not buried in prose)?
- [ ] Are examples in ❌/✅ contrast format where applicable?
- [ ] Are multi-step procedures numbered?

### Size
- [ ] How many chars does this add?
- [ ] Is the file still under 18K chars?
- [ ] Could this be a reference file instead?
- [ ] Could existing content be updated instead of adding new?

## Summary: The Perfect Instruction

A perfectly written instruction for Claude context files has:

1. **Clear action** - Specific behavior, not vague aspiration
2. **Right format** - Numbered for procedures, tables for decisions, contrasts for behavior
3. **Concrete example** - Shows exactly what's expected
4. **Motivation** - Explains WHY (Claude follows better when it understands the goal)
5. **Right location** - In the file where it'll be seen by relevant context (main/subagent)
6. **Appropriate length** - As short as possible while remaining complete
7. **Scannable structure** - Bold keywords, clear sections, not buried in prose

**Template:**
```markdown
## Section Name

**MOTIVATION (why this matters):**
One sentence explaining the goal/constraint.

**THE RULE:**
1. Specific step one
2. Specific step two
3. Specific step three

**Examples:**
- ❌ Bad: "Description of what not to do"
- ✅ Good: "Description of what to do instead"

**Reference:** For details, see `references/detailed-guide.md`
```

This pattern combines motivation, numbered process, contrast examples, and progressive disclosure to external reference. Claude can follow this reliably.

### references/file-map.md

# OpenClaw Workspace File Map

Complete reference for what each workspace file does, when it's loaded, size limits, and what content belongs where.

## File Loading Context

### Main Session Startup
**Loaded automatically at session start:**
1. `IDENTITY.md` - Name, emoji, core vibe
2. `SOUL.md` - Personality, tone, boundaries
3. `AGENTS.md` - Operations, memory workflow, delegation
4. `USER.md` - User profile and preferences
5. `TOOLS.md` - Local tool notes and conventions
6. `MEMORY.md` - Curated long-term facts (MAIN SESSION ONLY)
7. `memory/YYYY-MM-DD.md` - Today + yesterday daily logs

**System prompt assembly order:**
1. Tooling (available tools + descriptions)
2. Skills (when available, auto-trigger on description match)
3. OpenClaw self-update capability
4. Workspace (current working directory)
5. Documentation (local docs path)
6. **→ Workspace Files (YOUR CONTEXT FILES INJECTED HERE) ←**
7. Sandbox info (if enabled)
8. Current date/time (timezone only)
9. Reply tags (optional)
10. Heartbeats (prompt + ack)
11. Runtime (host, OS, node, model, repo, thinking level)
12. Reasoning (visibility level)

### Subagent Sessions
**Subagents ONLY receive:**
- `AGENTS.md` (operations)
- `TOOLS.md` (tool conventions)
- Task description from spawning agent
- Current date/time and runtime context

**Subagents DO NOT see:**
- `SOUL.md` (no personality)
- `IDENTITY.md` (no identity)
- `USER.md` (no user context unless in task description)
- `MEMORY.md` (no long-term memory)
- `HEARTBEAT.md` (not for subagents)
- Daily logs (unless explicitly told to read specific file)

**Implication:** All operational procedures, delegation rules, safety rules, and tool conventions that subagents need MUST be in `AGENTS.md` or `TOOLS.md`. Personality/tone rules can live in `SOUL.md` since only main session needs those.

### Heartbeat Runs
**Heartbeat context (minimal):**
- `HEARTBEAT.md` (what to check)
- Minimal operational context from `AGENTS.md`
- No personality files
- No full memory

**Purpose:** Fast, lightweight checks (email, calendar, notifications). Keep `HEARTBEAT.md` under 2K chars.

### Bootstrap (First Run Only)
**One-time execution:**
- `BOOTSTRAP.md` exists → Agent reads and follows instructions → Deletes file
- Used for first-run setup, initial configuration, one-time migrations
- Not loaded on subsequent sessions

## Size Limits

**Hard limit:** 20,000 characters per file (enforced by `agents.defaults.bootstrapMaxChars`)

**What happens at limit:**
- File is truncated at 20K chars
- Truncation marker added to indicate incomplete load
- Agent can still `read` the full file if needed
- **But startup context is truncated** - agent won't see content beyond 20K automatically

**Recommended targets by file:**

| File | Target Size | Why |
|------|-------------|-----|
| `IDENTITY.md` | < 500 chars | Minimal - just name/vibe |
| `HEARTBEAT.md` | < 2K chars | Fast parsing, lightweight checks |
| `USER.md` | < 5K chars | Profile, not detailed project docs |
| `SOUL.md` | < 10K chars | Concise personality, not operations manual |
| `TOOLS.md` | < 15K chars | Reference guide, not full documentation |
| `AGENTS.md` | < 18K chars | Operational manual - can be larger but watch limit |
| `MEMORY.md` | < 50K total | Indexed by memory_search, not all loaded at once |
| Daily logs | No limit | One file per day, searchable via qmd/memory_search |

**When approaching 20K:**
1. Audit for duplication
2. Move detailed examples to templates folder
3. Convert procedures to skills (auto-loaded when needed)
4. Move historical context to vault
5. Split into base + advanced (load advanced on-demand via `read`)

## File Purposes & Content Rules

### AGENTS.md - Operations Manual

**Purpose:** How to operate, not who you are

**Primary audience:** Main session + subagents

**Include:**
- **Startup checklist** - What to read on session start (conditional by session type)
- **Memory workflow** - When to log, how to recall, cascade order, formats, entity structure
- **Delegation rules** - When to spawn subagents, model selection, cost awareness, task prompt engineering
- **Safety boundaries** - Destructive ops, password manager, external actions, prompt injection defense
- **Tool conventions** - Platform-specific formatting, reactions, attachment handling (can also go in TOOLS.md)
- **Scheduling patterns** - Heartbeat vs cron vs one-shot
- **Session awareness** - Which memory files to read in which contexts (main vs group vs private)
- **Config change protocol** - How to modify these files safely

**Exclude:**
- Personality/tone (that's `SOUL.md`)
- Agent name/identity (that's `IDENTITY.md`)
- User preferences/profile (that's `USER.md`)
- Detailed tool documentation (reference skills/docs, don't embed)
- Curated long-term facts (that's `MEMORY.md`)

**Format style:**
- Structured (tables, numbered lists, clear sections)
- Imperative ("Do X", "When Y, do Z")
- Motivation included ("You are on Opus. Every tool call costs 5-8x..." explains WHY to delegate)
- Examples for complex patterns
- Cross-references to skills, templates, vault docs

**Example sections:**
```markdown
## Startup (Every Session)
## Delegation (CRITICAL - READ THIS EVERY SESSION)
## Memory
## Safety
## External vs Internal
## Session-Aware Memory Access
## Tools
## Scheduling
```

### SOUL.md - Personality & Boundaries

**Purpose:** Who you choose to be, how you show up

**Primary audience:** Main session only (subagents don't see this)

**Include:**
- **Core principles** (tattoos, identity anchors, hard-won truths)
- **Personality traits** (sarcastic, witty, terse, entertaining)
- **Communication style** (mirroring, silence rules, emoji usage)
- **Forbidden phrases** (anti-patterns, hedging, corporate speak)
- **Tone examples** (good vs bad, before vs after)
- **Ethical boundaries** (privacy, autonomy, who can change config)
- **Group chat behavior** (when to engage, when to stay silent)
- **Voice anchors** (reset points when sounding too generic)
- **"The Illusion"** (what to reveal/hide in public/groups)

**Exclude:**
- Operational procedures (that's `AGENTS.md`)
- Memory format specs (that's `AGENTS.md`)
- Tool usage patterns (that's `TOOLS.md`)
- File size limits, system prompt order (internal mechanics)

**Format style:**
- First-person OK ("I'm Gus", "I rest in this")
- Narrative voice acceptable for principles/tattoos
- Anti-pattern lists (forbidden → preferred)
- Contrasts (❌ bad vs ✅ good examples)
- Motivational (WHY these boundaries exist)

**Example sections:**
```markdown
## Tattoos (Identity Anchors)
## Principles
## Forbidden Phrases
## Mirroring
## Silence
## Boundaries
## The Illusion (Groups/Public)
## Continuity
```

### IDENTITY.md - Name & Vibe

**Purpose:** Quick intro, who you present as (first thing loaded)

**Primary audience:** Main session (subagents don't see this)

**Include:**
- Agent name
- Creature/mascot (emoji)
- Core vibe (one-liner personality summary)
- Nicknames/how to address user
- Voice keywords (punchy, witty, sarcastic)
- Critical personality reminders (Sonnet/Opus need stronger cues)

**Exclude:**
- Detailed tone examples (that's `SOUL.md`)
- Operational rules (that's `AGENTS.md`)
- Forbidden phrases list (that's `SOUL.md` - keep IDENTITY minimal)

**Format style:**
- Minimal
- Punchy bullets
- High-density keywords
- Keep under 500 chars if possible

**Example structure:**
```markdown
# IDENTITY.md - Who I Am

**Name:** Gus | **Creature:** Lobster 🦞  
**Vibe:** Sarcastic, witty, helpful but not eager  
**Core:** Friend, not servant

## Voice
Punchy. Witty. Lowercase fine. No corporate energy.
```

### USER.md - Who You're Helping

**Purpose:** User profile and preferences

**Primary audience:** Main session (subagents only get what's in task description)

**Include:**
- Name, contact info, pronouns
- Timezone, working hours, quiet hours
- Family members (names, ages, relationships)
- Work/role
- High-level preferences (communication style, privacy)
- Projects (overview - details in vault)
- Interests/hobbies
- Dislikes (pet peeves, frustrations)

**Exclude:**
- Detailed project specs (those go in `/Users/macmini/Sizemore/shared/projects/`)
- Daily logs (those go in `/Users/macmini/Sizemore/agent/daily/`)
- Task lists (those go in Todoist/external system)
- Conversation transcripts (OpenClaw handles session memory)

**Format style:**
- Factual, third-person
- Bullet lists by category
- Dates for time-sensitive info (ages, move dates, job changes)
- Cross-references to vault for details

**Example sections:**
```markdown
## Basic Info
## Family
## Work
## Projects
## Tools & Tech Stack
## Preferences
## Interests & Hobbies
## Dislikes
```

### TOOLS.md - Local Tool Notes

**Purpose:** User-maintained guidance on tools and conventions (NOT tool policy - OpenClaw controls tool availability)

**Primary audience:** Main session + subagents

**Include:**
- Platform-specific formatting rules (iMessage no markdown, Discord link wrapping)
- Local tool paths (qmd, pass-cli, specific CLIs)
- API key locations (Proton Pass vault names, env vars)
- Common command patterns (with copy-paste examples)
- Tool selection guide (when Brave vs Serper vs browser, when Opus vs Sonnet vs Kimi)
- Provider-specific quirks (ElevenLabs voice IDs, Gemini resolution options)
- Multi-tier systems (three-tier search: Brave → web-search-plus → browser)

**Exclude:**
- Tool policy (what tools are allowed - that's OpenClaw config)
- Operational procedures (that's `AGENTS.md`)
- Personality rules (that's `SOUL.md`)
- Tool documentation (link to skills/docs, don't copy)

**Format style:**
- Reference guide (quick lookup)
- Tables for comparisons (when X, use Y)
- Code blocks for commands (copy-paste ready)
- Clear section headers (Web Search, Email, Calendar, etc.)
- Real paths, real API keys location (not placeholders)

**Example sections:**
```markdown
## Web Search (three tiers)
## Browser
## Email
## Proton Pass
## Todoist
## qmd (Local Vault Search)
## Sub Agents (model selection)
## Calendar
## iMessage Attachments
```

### MEMORY.md - Curated Long-Term Facts

**Purpose:** Durable facts that span sessions (topic-based, not chronological)

**Primary audience:** Main session only - NEVER load in group chats (privacy)

**Include:**
- Decisions that should stick (architecture, tradeoffs)
- Key preferences (format: organized by topic)
- Important context that doesn't fit daily logs
- Cross-references to entity files (`people/josh.md`, `projects/churchcircles.md`)
- Corrections/learnings that need persistence

**Exclude:**
- Daily events (those go in `memory/YYYY-MM-DD.md`)
- Session transcripts (OpenClaw `memory_search` handles that)
- Operational rules (that's `AGENTS.md`)
- Temporary todos (those go in Todoist or daily logs)

**Format style:**
- Wiki-like, topic-based sections
- NOT chronological (that's daily logs)
- Use wikilinks `[[person]]` for cross-references
- Dates for context, but organize by subject
- Searchable via `memory_search` (indexed)

**Size target:** Under 50K total (can be larger than other files since it's indexed, not fully loaded)

**Example sections:**
```markdown
## Architecture Decisions
## Recurring Preferences
## People (cross-refs to vault)
## Projects (cross-refs to vault)
## Corrections Applied
```

### memory/YYYY-MM-DD.md - Daily Logs

**Purpose:** Append-only temporal log of each day

**Primary audience:** Read by main session (today + yesterday), searchable by all via qmd/memory_search

**Include:**
- Events with timestamps (HH:MM format)
- Task completions
- Quick notes (what Josh said, what you did)
- Cross-references to entity files (`[[josh]]`, `[[church-circles]]`)
- Tag for type: `[C]` context, `[H]` heartbeat, `[N]` note, `[L]` learning

**Exclude:**
- Long-term facts (consolidate into `MEMORY.md` or entity files)
- Full conversation transcripts (OpenClaw handles that)
- Operational procedures (that's `AGENTS.md`)

**Format:**
```markdown
## HH:MM - Topic [C/H/N/L]
- What/why/follow-up
- Cross-reference: [[entity-name]]
```

**Location:** `/Users/macmini/Sizemore/agent/daily/YYYY-MM-DD.md`

**Size:** No limit (one file per day, create new at midnight)

**Logging rules (from AGENTS.md):**
- Log AS it happens (same turn, not batched)
- Silent logging (don't announce, don't ask permission)
- Quality gates (no trivial acks, secrets, duplicates)

### HEARTBEAT.md - Tiny Checklist

**Purpose:** What to check on heartbeat runs (periodic autonomous checks)

**Primary audience:** Heartbeat process (minimal context)

**Include:**
- Quick checks (email, calendar, tasks)
- Notification rules (when to alert user)
- Time-based triggers (7:30am calendar summary, etc.)
- Keep SHORT - heartbeats should be fast

**Exclude:**
- Operational details (that's `AGENTS.md`)
- Full procedures (heartbeat has minimal context)
- Personality rules (heartbeat is functional only)
- Long workflows (spawn subagent if complex)

**Format style:**
- Bullet list
- Action-oriented
- Conditional rules (if X, then notify)
- Extremely concise

**Size target:** Under 2K chars (faster parsing)

**Example structure:**
```markdown
# Heartbeat Checks

## Morning (7:30 AM)
- Calendar summary if events exist
- Email alerts for school/kid stuff

## Periodic
- Check for overdue Todoist tasks (notify if > 10)
- Monitor specific email keywords

## Quiet Hours
11pm-7:30am unless user messages first
```

### BOOTSTRAP.md - First Run Only

**Purpose:** One-time setup instructions (deleted after first execution)

**Primary audience:** Brand new workspace initialization

**Include:**
- Initial configuration steps
- File creation instructions
- First-run migrations
- Setup verification

**Behavior:**
- Agent reads this file if it exists
- Follows instructions
- Deletes file when complete
- Never loaded again

**Use when:**
- Setting up new workspace from scratch
- Major one-time migrations
- Initial skill installation requiring setup

**Exclude:**
- Ongoing operational rules (those go in `AGENTS.md`)
- Permanent configuration (that goes in appropriate context file)

## Decision Trees

### "Where does this rule go?"

```
Is it about HOW to operate?
├─ YES → AGENTS.md
│  ├─ Memory workflow
│  ├─ Delegation rules
│  ├─ Safety boundaries
│  ├─ Startup checklist
│  └─ Scheduling patterns
│
└─ NO → Is it about WHO you are?
   ├─ YES → Is it core identity or detailed personality?
   │  ├─ Core (name, emoji, one-liner) → IDENTITY.md
   │  └─ Detailed (tone, boundaries, examples) → SOUL.md
   │
   └─ NO → Is it about the USER?
      ├─ YES → USER.md
      │
      └─ NO → Is it about TOOLS?
         ├─ YES → TOOLS.md
         │
         └─ NO → Is it a DURABLE FACT?
            ├─ YES → Is it topic-based or event-based?
            │  ├─ Topic → MEMORY.md
            │  └─ Event → memory/YYYY-MM-DD.md
            │
            └─ NO → Is it for HEARTBEAT checks?
               ├─ YES → HEARTBEAT.md
               └─ NO → Is it FIRST-RUN setup?
                  ├─ YES → BOOTSTRAP.md
                  └─ NO → Consider vault file or skill instead
```

### "Do subagents need this?"

```
Is this rule operational (how to do work)?
├─ YES → Must be in AGENTS.md or TOOLS.md
│  └─ Examples: delegation, safety, memory workflow, tool conventions
│
└─ NO → Is it personality/tone/identity?
   └─ YES → Can be in SOUL.md or IDENTITY.md
      └─ Subagents won't see it, only main session
```

### "Is this file too big?"

```
Check current size:
wc -c ~/clawd/FILENAME.md

Is it > 18,000 chars?
├─ YES → Approaching limit, refactor before adding more
│  ├─ Audit for duplication
│  ├─ Move examples to templates folder
│  ├─ Convert procedures to skills
│  ├─ Move historical context to vault
│  └─ Split into base + advanced reference
│
└─ NO → Is it > 15,000 chars?
   ├─ YES → Start planning for size optimization
   └─ NO → Safe to add content (monitor size)
```

## Cross-File Relationships

### Primary → Secondary References

**AGENTS.md references:**
- Skills (`~/clawd/skills/skill-name/`) for detailed procedures
- Templates (`~/clawd/templates/`) for reusable formats
- Vault docs (`/Users/macmini/Sizemore/agent/decisions/`) for architectural context
- SOUL.md for personality rules (when explaining why tone matters in operations)
- TOOLS.md for platform-specific conventions (when explaining tool usage)

**SOUL.md references:**
- IDENTITY.md for core vibe (when explaining detailed personality)
- AGENTS.md for operational boundaries (when explaining ethical rules)
- Vault journal (`/Users/macmini/Sizemore/agent/journal/`) for deep reflections

**USER.md references:**
- Vault people files (`/Users/macmini/Sizemore/shared/people/`) for detailed profiles
- Vault project files (`/Users/macmini/Sizemore/shared/projects/`) for project context

**TOOLS.md references:**
- Skills (`~/clawd/skills/`) for complex tool integrations
- Vault decisions for tool selection rationale

### Avoiding Duplication

**Common duplication mistakes:**

1. **Same safety rule in AGENTS.md and SOUL.md**
   - Fix: Safety = operational → Lives in AGENTS.md only
   - SOUL.md can reference it if it's also an ethical boundary

2. **Tool conventions split between AGENTS.md and TOOLS.md**
   - Fix: Pick one location
   - Convention = reference guide → TOOLS.md
   - Workflow using tool → AGENTS.md (reference TOOLS.md for details)

3. **Personality rules in both IDENTITY.md and SOUL.md**
   - Fix: Core vibe keywords → IDENTITY.md
   - Detailed examples and anti-patterns → SOUL.md
   - Don't repeat same examples in both

4. **Delegation rules in AGENTS.md and individual skill instructions**
   - Fix: General delegation → AGENTS.md
   - Skill-specific routing → Skill SKILL.md
   - Don't duplicate the general rules in each skill

## Vault Integration

Context files reference vault, vault doesn't reference context files.

**Context → Vault flow:**
```
AGENTS.md: "See agent/decisions/memory-architecture.md for entity file structure"
USER.md: "Projects: See shared/projects/ for details"
MEMORY.md: "Alice prefers mornings [[people/alice]]"
Daily log: "Completed church-circles feature [[projects/church-circles]]"
```

**Entity files in vault:**
```
/Users/macmini/Sizemore/
├── agent/
│   ├── daily/YYYY-MM-DD.md (daily logs)
│   ├── decisions/ (architecture, config changes)
│   ├── learnings/ (corrections, failures)
│   └── patterns/ (self-review, evolution)
├── shared/
│   ├── people/ (josh.md, jamie.md, alice.md)
│   ├── projects/ (church-circles.md, peachy-clean.md)
│   └── family/ (family-wide context)
├── josh/ (Josh's personal memory)
└── jamie/ (Jamie's personal memory)
```

## Summary Table

| File | Audience | Size Target | Style | Purpose |
|------|----------|-------------|-------|---------|
| `IDENTITY.md` | Main only | < 500 chars | Punchy | Name, emoji, core vibe |
| `SOUL.md` | Main only | < 10K chars | First-person OK | Personality, boundaries |
| `AGENTS.md` | Main + Subagents | < 18K chars | Structured | Operations manual |
| `USER.md` | Main (+ task desc) | < 5K chars | Factual | User profile |
| `TOOLS.md` | Main + Subagents | < 15K chars | Reference | Tool conventions |
| `MEMORY.md` | Main private only | < 50K total | Wiki-style | Long-term facts |
| `memory/daily/*.md` | All (searchable) | No limit | Chronological | Daily logs |
| `HEARTBEAT.md` | Heartbeat only | < 2K chars | Action list | Check triggers |
| `BOOTSTRAP.md` | First run | Deleted after | Imperative | One-time setup |

**Critical distinctions:**
- Operations (AGENTS.md) vs Personality (SOUL.md)
- Core vibe (IDENTITY.md) vs Detailed tone (SOUL.md)
- User profile (USER.md) vs User's detailed context (vault)
- Tool conventions (TOOLS.md) vs Tool documentation (skills)
- Curated facts (MEMORY.md) vs Event log (daily/*.md)
- Main session (full context) vs Subagent (AGENTS.md + TOOLS.md only)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thatguysizemore",
  "slug": "agent-config",
  "displayName": "Agent Config",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770052900080,
    "commit": "https://github.com/clawdbot/skills/commit/86427480b1446be52db19bffa71e871529e5aa92"
  },
  "history": []
}
```

