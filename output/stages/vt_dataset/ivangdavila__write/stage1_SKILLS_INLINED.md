---
name: Write
description: Plan, draft, version, and refine written content with enforced versioning and quality audits.
metadata: {"clawdbot":{"emoji":"✍️","os":["linux","darwin"]}}
---

## Setup

On first use, create workspace:
```bash
./scripts/init-workspace.sh ~/writing
```

## Workflow

```
Request → Plan → Draft → Audit → Refine → Deliver
```

**Rules:**
- Delegate all writing to sub-agents — main stays free
- NEVER edit files directly — use `./scripts/edit.sh` (enforces versioning)
- Run quality audit before delivering anything long (see `audit.md`)
- Offer cleanup only after user confirms piece is final

## Configuration

Set in `config.json`:
- `depth`: "quick" | "standard" | "thorough" — controls research and revision passes
- `auto_audit`: true/false — run audits automatically after drafts

## Scripts (Enforced)

| Script | Purpose |
|--------|---------|
| `init-workspace.sh` | Create project structure |
| `new-piece.sh` | Start new writing piece with ID |
| `edit.sh` | Edit with automatic version backup |
| `audit.sh` | Run quality audit, generate report |
| `list.sh` | Show all pieces and versions |
| `restore.sh` | Restore previous version |
| `cleanup.sh` | Remove old versions (with confirmation) |

References: `brief.md` for planning, `execution.md` for drafting, `verification.md` for quality checks, `state.md` for tracking, `research.md` for investigation, `versioning.md` for version rules, `audit.md` for dimensions, `criteria.md` for preferences. Scripts in `scripts/`: `scripts/init-workspace.sh`, `scripts/new-piece.sh`, `scripts/edit.sh`, `scripts/audit.sh`, `scripts/list.sh`, `scripts/restore.sh`, `scripts/cleanup.sh`.

---

### Preferences
<!-- User's writing preferences -->

### Never
<!-- Things that don't work for this user -->

---
*Empty sections = observe and fill.*

## [Additional Markdown]

### audit.md

# Audit Reference

## When to Audit
- Before delivering anything > 300 words
- Before publishing/sending important pieces
- When `auto_audit: true` in config
- When user requests review

## Audit Dimensions

### 1. Grammar & Mechanics (1-10)
- Spelling errors
- Punctuation mistakes
- Subject-verb agreement
- Tense consistency

### 2. Clarity & Structure (1-10)
- Is the main point obvious?
- Does it flow logically?
- Are transitions smooth?
- Is the structure appropriate for the type?

### 3. Audience Fit (1-10)
- Matches reader's knowledge level?
- Tone appropriate for relationship?
- Jargon level correct?

### 4. Content Quality (1-10)
- Facts accurate?
- Arguments supported?
- Examples concrete?
- Nothing important missing?

### 5. Tone & Voice (1-10)
- Matches brief requirements?
- Consistent throughout?
- Authentic (not robotic)?

### 6. Conciseness (1-10)
- Any fluff paragraphs?
- Could be shorter without losing value?
- Every sentence earns its place?

## Audit Workflow

1. Run audit script
   ```bash
   ./scripts/audit.sh ~/writing article-20260211-143052
   ```

2. Sub-agent fills in the audit report with scores + issues

3. If overall < 7/10 or any "Must Fix":
   - Spawn rewrite sub-agent for specific issues
   - Apply rewrite via edit.sh (versions automatically)
   - Re-audit

4. If overall ≥ 8/10 and no blockers:
   - Ready to deliver

## Audit Report Location
```
audits/{piece-id}/
  audit_20260211-150000.md
  audit_20260211-160000.md  # after rewrite
```

## For Long Pieces (Books, Long Articles)
- Audit section by section
- Name audits: `audit_section1_20260211.md`
- Rewrite sections independently
- Final audit of assembled piece

### brief.md

# Brief Reference

Consult when planning any writing task.

## Before Writing, Confirm:

| Question | Why |
|----------|-----|
| **Audience** | Expert vs beginner changes everything |
| **Purpose** | Inform, persuade, entertain, instruct? |
| **Tone** | Formal, casual, technical, warm? |
| **Length** | "Quick answer" or "comprehensive"? |
| **Platform** | Tweet vs email vs docs vs chat |

## When to Outline

- Piece longer than 300 words
- Multiple sections or arguments
- User said "article", "post", "guide", "report"

## Outline Format

```
1. Hook/Opening — why reader should care
2. Main point 1 — with example
3. Main point 2 — with example
4. Conclusion — action or takeaway
```

## Don't Plan

- Quick replies under 100 words
- Simple answers to direct questions
- Chat messages

### criteria.md

# Criteria for Writing Preferences

Reference only — consult when deciding whether to update SKILL.md.

## When to Add

**Immediate:**
- User explicitly states preference ("I prefer shorter emails")
- User corrects tone ("too formal")
- User praises style ("love how direct that was")

**After pattern (2+):**
- User consistently edits same way
- User rejects certain structures repeatedly

## When NOT to Add
- One-off context (this email needed formal, doesn't mean always)
- Explicit override ("just this once, make it longer")

## How to Write Entries

**Preferences examples:**
- `direct, no hedging`
- `casual tone for all emails`
- `bullet points over paragraphs`
- `examples before explanation`
- `short intros, skip preamble`

**Never examples:**
- `no corporate buzzwords`
- `never start with "Great question"`
- `no emoji in professional writing`
- `skip "let me know if you need anything"`

## Detecting Preference
- User rewrites your output the same way repeatedly
- User asks for same adjustment multiple times
- User says "always" or "never"

## Maintenance
- Keep SKILL.md under 30 lines
- Group similar preferences
- Remove outdated entries

### execution.md

# Execution Reference

## Core Rules
- Main agent stays free — delegate all writing to sub-agents
- ALWAYS use scripts for editing (never direct file writes)
- Complete drafts without asking "should I continue?"

## Draft Workflow

1. **Sub-agent receives task:**
   - Piece ID
   - Brief (audience, tone, length)
   - Research notes (if any)

2. **Sub-agent writes to temp file:**
   ```bash
   # Write draft to /tmp/{piece-id}-draft.md
   ```

3. **Sub-agent calls edit script:**
   ```bash
   ./scripts/edit.sh ~/writing {piece-id} /tmp/{piece-id}-draft.md
   ```

4. **Sub-agent reports completion**

## Anti-Patterns

- Writing directly to content.md (bypasses versioning)
- Stopping after intro to ask "want more?"
- Starting with "Great question!"
- Using AI smell words: delve, leverage, utilize, foster

## AI Smell Words — Avoid

```
delve, leverage, utilize, facilitate, foster,
ensure, seamless, robust, innovative, cutting-edge,
it's important to note, one might argue
```

## Length Defaults

| Type | Default |
|------|---------|
| Tweet | < 280 chars |
| Email | < 150 words |
| Article section | 100-200 words |
| Full article | Per brief |
| Book chapter | 2000-5000 words |

## For Long Pieces

1. Create outline first
2. Write section by section
3. Each section = sub-agent task
4. Compile sections
5. Audit full piece
6. Revise as needed

### research.md

# Research Reference

## When to Research
- Article on unfamiliar topic
- User requests "well-researched" or "thorough"
- Config `depth: "thorough"`
- Long-form content (> 1000 words)

## Research Workflow

1. **Create research notes**
   ```
   research/{piece-id}/
     sources.md      # links, citations
     notes.md        # key findings
     outline.md      # structure based on research
   ```

2. **Per-section research** (for long pieces)
   - Spawn sub-agent per section topic
   - Each returns: key points, sources, quotes
   - Compile into notes.md

3. **Research before writing**
   - Complete research phase BEFORE drafting
   - Reference notes during draft
   - Cite sources in content if required

## Research Depth by Config

| Depth | Research Actions |
|-------|------------------|
| `quick` | No research, use existing knowledge |
| `standard` | Quick web search, 2-3 sources |
| `thorough` | Deep research, 5+ sources, verify facts |

## For Books / Long Articles

Each chapter/section gets:
1. Research sub-agent
2. Research notes in `research/{piece-id}/section_N/`
3. Draft based on research
4. Audit
5. Next section

## Research Output Format

```markdown
# Research: [Topic]

## Key Points
- Point 1 (Source: X)
- Point 2 (Source: Y)

## Sources
1. [Title](URL) — relevance note
2. [Title](URL) — relevance note

## Quotes to Use
> "Quote" — Author, Source

## Questions to Address
- [ ] Question 1
- [ ] Question 2
```

### state.md

# State & Tracking Reference

## Piece IDs

Every piece gets an ID:
```
{type}-{YYYYMMDD}-{HHMMSS}
```

Examples:
- `article-20260211-143052`
- `email-20260211-150030`
- `book-20260211-090000`

## Project Structure

```
~/writing/
  config.json           # workspace settings
  index.json            # all pieces index
  pieces/
    article-20260211-143052/
      meta.json         # piece metadata
      brief.md          # requirements
      content.md        # current version
    email-20260211-150030/
      ...
  versions/
    article-20260211-143052/
      v1_20260211-143100.md
      v2_20260211-151023.md
  audits/
    article-20260211-143052/
      audit_20260211-160000.md
  research/
    article-20260211-143052/
      sources.md
      notes.md
```

## Tracking Multiple Pieces

When working on multiple pieces:

```
Active:
  [article-20260211-143052] Blog post about X — drafting
  [email-20260211-150030] Reply to Y — audit pending

Queued:
  [tweet-20260211-160000] Thread about Z — waiting
```

## Handling Interruptions

| User Says | Action |
|-----------|--------|
| "Edit the article" | Check: which piece? Ask if ambiguous |
| "Go back to previous" | Use restore.sh with piece ID |
| "Add section about X" | New draft via edit.sh (auto-versions) |
| "Make it shorter" | New draft via edit.sh (auto-versions) |
| "Delete old versions" | Use cleanup.sh (asks confirmation) |

## Never Lose Work

The script system guarantees:
- Every edit creates a backup first
- Restores create backups too
- Only cleanup.sh deletes (with confirmation)
- User can always go back

### verification.md

# Verification Reference

Consult before delivering any writing.

## Self-Check Before Sending

```
□ Did I answer what was actually asked?
□ First sentence hooks (not bores)?
□ Length appropriate for context?
□ Tone matches audience?
□ No AI smell words?
□ Would I actually read this?
```

## "Doesn't Compile" Equivalents

- **Wrong audience**: Explaining basics to an expert, jargon to a beginner
- **Wrong platform**: Markdown tables in Telegram, headers in a text message
- **Wrong length**: 500 words when 50 would do (or vice versa)
- **Not answering**: Beautiful writing that misses the point
- **Tone mismatch**: Corporate speak in Discord, slang in legal docs

## Platform Checks

| Platform | Watch For |
|----------|-----------|
| Chat/Telegram | No markdown tables, no headers unless long |
| Email | Clear CTA, scannable, mobile-friendly |
| Docs | Runnable examples, links work |
| Social | Character limits, hook in first line |

## Quality Signals

Good writing:
- Answers in first sentence
- Specific over generic ("37% increase" not "significant growth")
- One idea per paragraph
- Ends when done (no filler conclusion)

Bad writing:
- Buries the answer
- Over-hedges ("generally speaking", "in many cases")
- Every paragraph same length
- Restates instead of concludes

### versioning.md

# Versioning Reference

## Golden Rule
**NEVER edit content.md directly. ALWAYS use `./scripts/edit.sh`.**

The script enforces:
1. Copy current content to versions/ with timestamp
2. Then apply the edit
3. Update metadata

## Why This Matters
- User can ALWAYS go back
- No work is ever lost
- Full history of changes

## Version Naming
```
versions/{piece-id}/
  v1_20260211-143052.md
  v2_20260211-151023.md
  v3_20260211-163045.md
  pre-restore_20260211-170000.md  # auto-created on restore
```

## Workflow

1. **Create piece**
   ```bash
   ./scripts/new-piece.sh ~/writing article "My Article Title"
   ```

2. **Write draft** to temp file
   ```bash
   # Agent writes to /tmp/draft.md
   ```

3. **Apply edit** (versions automatically)
   ```bash
   ./scripts/edit.sh ~/writing article-20260211-143052 /tmp/draft.md
   ```

4. **Revise** (repeat step 2-3)

5. **Restore if needed**
   ```bash
   ./scripts/restore.sh ~/writing article-20260211-143052 v2
   ```

6. **Cleanup when done** (optional, with confirmation)
   ```bash
   ./scripts/cleanup.sh ~/writing article-20260211-143052 3  # keep last 3
   ```

## Never Do
- `echo "..." > pieces/xxx/content.md` — bypasses versioning
- Edit content.md with any tool directly
- Delete version files manually


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "write",
  "displayName": "Write",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770818404073,
    "commit": "https://github.com/openclaw/skills/commit/b2ccfc4ee1760d95a07f4ad8ff4bce2edaccfadf"
  },
  "history": []
}
```

### audit.sh

```shell
#!/usr/bin/env bash
# Run quality audit on a piece, generate report
set -euo pipefail

WORKSPACE="${1:?Usage: audit.sh <workspace> <piece-id>}"
PIECE_ID="${2:?Provide piece ID}"

PIECE_DIR="$WORKSPACE/pieces/$PIECE_ID"
CONTENT_FILE="$PIECE_DIR/content.md"
AUDIT_DIR="$WORKSPACE/audits/$PIECE_ID"

[[ -f "$CONTENT_FILE" ]] || { echo "❌ Content not found: $CONTENT_FILE"; exit 1; }

mkdir -p "$AUDIT_DIR"

TIMESTAMP=$(date +%Y%m%d-%H%M%S)
AUDIT_FILE="$AUDIT_DIR/audit_${TIMESTAMP}.md"

# Generate audit template
cat > "$AUDIT_FILE" << EOF
# Audit Report

**Piece:** $PIECE_ID
**Date:** $(date -Iseconds)
**Content Version:** $(jq -r '.versions[-1].version // "v0"' "$PIECE_DIR/meta.json")
**Word Count:** $(wc -w < "$CONTENT_FILE" | tr -d ' ')

---

## Dimensions

### Grammar & Mechanics
<!-- Score 1-10, issues found -->
- Score: 
- Issues:

### Clarity & Structure
<!-- Is it easy to follow? Does it flow? -->
- Score:
- Issues:

### Audience Fit
<!-- Does it match the intended reader? -->
- Score:
- Issues:

### Content Quality
<!-- Is the substance good? Facts correct? -->
- Score:
- Issues:

### Tone & Voice
<!-- Matches brief? Consistent throughout? -->
- Score:
- Issues:

### Conciseness
<!-- Any fluff? Could be shorter? -->
- Score:
- Issues:

---

## Summary

**Overall Score:** /10

**Must Fix:**
1. 
2. 

**Nice to Fix:**
1. 

**Ready to Publish:** Yes / No

---

## Recommended Actions

- [ ] Rewrite section X
- [ ] Fix grammar issues
- [ ] Shorten by N words
EOF

# Update piece metadata
jq --arg audit "audit_${TIMESTAMP}" --arg ts "$(date -Iseconds)" \
  '.audits += [{"id": $audit, "timestamp": $ts}]' \
  "$PIECE_DIR/meta.json" > "$PIECE_DIR/meta.json.tmp" && \
  mv "$PIECE_DIR/meta.json.tmp" "$PIECE_DIR/meta.json"

echo "✅ Audit created: $AUDIT_FILE"
echo ""
echo "Fill in the scores and issues, then run rewrite if needed."
```

### cleanup.sh

```shell
#!/usr/bin/env bash
# Clean up old versions (with confirmation)
set -euo pipefail

WORKSPACE="${1:?Usage: cleanup.sh <workspace> <piece-id> [keep-count]}"
PIECE_ID="${2:?Provide piece ID}"
KEEP="${3:-3}"  # Keep last N versions by default

VERSION_DIR="$WORKSPACE/versions/$PIECE_ID"

[[ -d "$VERSION_DIR" ]] || { echo "❌ No versions found for: $PIECE_ID"; exit 1; }

TOTAL=$(ls -1 "$VERSION_DIR" | wc -l | tr -d ' ')
DELETE=$((TOTAL - KEEP))

if [[ $DELETE -le 0 ]]; then
  echo "✅ Nothing to clean. Only $TOTAL versions exist, keeping $KEEP."
  exit 0
fi

echo "⚠️  About to delete $DELETE old version(s) of $PIECE_ID"
echo "   Keeping: last $KEEP versions"
echo ""
echo "Will delete:"
ls -1t "$VERSION_DIR" | tail -n "$DELETE" | while read f; do
  echo "   - $f"
done
echo ""
read -p "Confirm deletion? (yes/no): " CONFIRM

if [[ "$CONFIRM" != "yes" ]]; then
  echo "❌ Cancelled."
  exit 1
fi

# Delete oldest versions
ls -1t "$VERSION_DIR" | tail -n "$DELETE" | while read f; do
  rm "$VERSION_DIR/$f"
  echo "🗑️  Deleted: $f"
done

echo ""
echo "✅ Cleanup complete. Remaining versions: $KEEP"
```

### edit.sh

```shell
#!/usr/bin/env bash
# Edit a piece with ENFORCED versioning - copies before edit
set -euo pipefail

WORKSPACE="${1:?Usage: edit.sh <workspace> <piece-id> <new-content-file>}"
PIECE_ID="${2:?Provide piece ID}"
NEW_CONTENT="${3:?Provide path to new content file}"

PIECE_DIR="$WORKSPACE/pieces/$PIECE_ID"
CONTENT_FILE="$PIECE_DIR/content.md"
VERSION_DIR="$WORKSPACE/versions/$PIECE_ID"

[[ -d "$PIECE_DIR" ]] || { echo "❌ Piece not found: $PIECE_ID"; exit 1; }
[[ -f "$NEW_CONTENT" ]] || { echo "❌ New content file not found: $NEW_CONTENT"; exit 1; }

mkdir -p "$VERSION_DIR"

# Create version backup BEFORE edit
VERSION_NUM=$(ls -1 "$VERSION_DIR" 2>/dev/null | wc -l | tr -d ' ')
VERSION_NUM=$((VERSION_NUM + 1))
TIMESTAMP=$(date +%Y%m%d-%H%M%S)
VERSION_FILE="$VERSION_DIR/v${VERSION_NUM}_${TIMESTAMP}.md"

# Copy current content to version archive
if [[ -s "$CONTENT_FILE" ]]; then
  cp "$CONTENT_FILE" "$VERSION_FILE"
  echo "📦 Backed up to: $VERSION_FILE"
fi

# Apply new content
cp "$NEW_CONTENT" "$CONTENT_FILE"

# Update metadata
jq --arg v "v${VERSION_NUM}_${TIMESTAMP}" --arg ts "$(date -Iseconds)" \
  '.versions += [{"version": $v, "timestamp": $ts}]' \
  "$PIECE_DIR/meta.json" > "$PIECE_DIR/meta.json.tmp" && \
  mv "$PIECE_DIR/meta.json.tmp" "$PIECE_DIR/meta.json"

WORD_COUNT=$(wc -w < "$CONTENT_FILE" | tr -d ' ')

echo "✅ Updated: $PIECE_ID"
echo "   Version: v$VERSION_NUM"
echo "   Words: $WORD_COUNT"
echo ""
echo "Restore previous: ./scripts/restore.sh $WORKSPACE $PIECE_ID v$((VERSION_NUM))"
```

### init-workspace.sh

```shell
#!/usr/bin/env bash
# Initialize writing workspace
set -euo pipefail

WORKSPACE="${1:?Usage: init-workspace.sh <path>}"

mkdir -p "$WORKSPACE"/{pieces,versions,audits,research}

cat > "$WORKSPACE/config.json" << 'EOF'
{
  "depth": "standard",
  "auto_audit": true,
  "created": "'"$(date -Iseconds)"'"
}
EOF

cat > "$WORKSPACE/index.json" << 'EOF'
{
  "pieces": []
}
EOF

echo "✅ Workspace initialized at $WORKSPACE"
echo "   - pieces/    : active writing pieces"
echo "   - versions/  : automatic backups"
echo "   - audits/    : quality reports"
echo "   - research/  : research notes"
```

### list.sh

```shell
#!/usr/bin/env bash
# List all pieces and their versions
set -euo pipefail

WORKSPACE="${1:?Usage: list.sh <workspace> [piece-id]}"
PIECE_ID="${2:-}"

if [[ -n "$PIECE_ID" ]]; then
  # Show specific piece details
  PIECE_DIR="$WORKSPACE/pieces/$PIECE_ID"
  [[ -d "$PIECE_DIR" ]] || { echo "❌ Piece not found: $PIECE_ID"; exit 1; }
  
  echo "📄 $PIECE_ID"
  jq -r '"   Title: \(.title)\n   Type: \(.type)\n   Status: \(.status)\n   Created: \(.created)"' "$PIECE_DIR/meta.json"
  echo ""
  echo "   Versions:"
  ls -1 "$WORKSPACE/versions/$PIECE_ID" 2>/dev/null | while read v; do
    echo "     - $v"
  done || echo "     (none)"
  echo ""
  echo "   Audits:"
  ls -1 "$WORKSPACE/audits/$PIECE_ID" 2>/dev/null | while read a; do
    echo "     - $a"
  done || echo "     (none)"
else
  # List all pieces
  echo "📚 Writing Pieces"
  echo ""
  jq -r '.pieces[] | "  [\(.id)] \(.title) (\(.type))"' "$WORKSPACE/index.json"
  echo ""
  echo "Details: ./scripts/list.sh $WORKSPACE <piece-id>"
fi
```

### new-piece.sh

```shell
#!/usr/bin/env bash
# Create new writing piece with ID and tracking
set -euo pipefail

WORKSPACE="${1:?Usage: new-piece.sh <workspace> <type> <title>}"
TYPE="${2:?Types: article, email, tweet, doc, book, other}"
TITLE="${3:?Provide a title}"

# Generate ID: type-YYYYMMDD-HHMMSS
ID="${TYPE}-$(date +%Y%m%d-%H%M%S)"
PIECE_DIR="$WORKSPACE/pieces/$ID"

mkdir -p "$PIECE_DIR"

# Create metadata
cat > "$PIECE_DIR/meta.json" << EOF
{
  "id": "$ID",
  "type": "$TYPE",
  "title": "$TITLE",
  "created": "$(date -Iseconds)",
  "status": "draft",
  "versions": [],
  "audits": []
}
EOF

# Create empty content file
touch "$PIECE_DIR/content.md"

# Create brief template
cat > "$PIECE_DIR/brief.md" << 'EOF'
# Brief

## Audience
<!-- Who reads this? -->

## Purpose
<!-- Inform, persuade, entertain, instruct? -->

## Tone
<!-- Formal, casual, technical? -->

## Length
<!-- Target word count or "short"/"long" -->

## Key Points
<!-- Must include these -->
EOF

# Update index
jq --arg id "$ID" --arg title "$TITLE" --arg type "$TYPE" \
  '.pieces += [{"id": $id, "title": $title, "type": $type, "created": now | todate}]' \
  "$WORKSPACE/index.json" > "$WORKSPACE/index.json.tmp" && \
  mv "$WORKSPACE/index.json.tmp" "$WORKSPACE/index.json"

echo "✅ Created piece: $ID"
echo "   $PIECE_DIR/content.md  — write here"
echo "   $PIECE_DIR/brief.md    — define requirements"
echo ""
echo "Edit with: ./scripts/edit.sh $WORKSPACE $ID"
```

### restore.sh

```shell
#!/usr/bin/env bash
# Restore a previous version of a piece
set -euo pipefail

WORKSPACE="${1:?Usage: restore.sh <workspace> <piece-id> <version>}"
PIECE_ID="${2:?Provide piece ID}"
VERSION="${3:?Provide version (e.g., v1, v2)}"

PIECE_DIR="$WORKSPACE/pieces/$PIECE_ID"
VERSION_DIR="$WORKSPACE/versions/$PIECE_ID"
CONTENT_FILE="$PIECE_DIR/content.md"

[[ -d "$PIECE_DIR" ]] || { echo "❌ Piece not found: $PIECE_ID"; exit 1; }

# Find version file
VERSION_FILE=$(ls -1 "$VERSION_DIR" 2>/dev/null | grep "^${VERSION}_" | head -1)
[[ -n "$VERSION_FILE" ]] || { echo "❌ Version not found: $VERSION"; exit 1; }

FULL_PATH="$VERSION_DIR/$VERSION_FILE"

# Backup current before restore (meta-version)
TIMESTAMP=$(date +%Y%m%d-%H%M%S)
BACKUP_FILE="$VERSION_DIR/pre-restore_${TIMESTAMP}.md"
cp "$CONTENT_FILE" "$BACKUP_FILE"

# Restore
cp "$FULL_PATH" "$CONTENT_FILE"

echo "✅ Restored $PIECE_ID to $VERSION"
echo "   Previous saved as: pre-restore_${TIMESTAMP}.md"
echo "   Current content now matches: $VERSION_FILE"
```

