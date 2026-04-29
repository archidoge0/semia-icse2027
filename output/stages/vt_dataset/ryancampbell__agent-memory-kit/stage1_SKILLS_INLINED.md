# Agent Memory Kit

**Type:** Practice / Framework
**Dependencies:** None (markdown only)

---

## Description

A structured memory system for AI agents. Prevents the "forgot how to do things" problem by separating memory into episodic (what happened), semantic (what I know), and procedural (how to do things) layers.

## Installation

```bash
# Create memory folder structure
mkdir -p memory/procedures

# Copy templates
cp templates/ARCHITECTURE.md memory/
cp templates/feedback.md memory/
cp templates/procedure-template.md memory/procedures/
```

## Usage

1. Read `README.md` to understand the system
2. Add memory loading to your wake routine (AGENTS.md)
3. Use templates when logging events, creating procedures, tracking feedback

## Files

| File | Purpose |
|------|---------|
| `README.md` | Full documentation |
| `templates/ARCHITECTURE.md` | Memory system overview (copy to memory/) |
| `templates/feedback.md` | Success/failure tracking template |
| `templates/procedure-template.md` | How-to document template |
| `templates/daily-template.md` | Daily log template |
| `templates/compaction-survival.md` | **NEW:** Pre-compaction flush guide |
| `templates/context-snapshot-template.md` | **NEW:** Quick context save template |
| `helpers/check-compaction.sh` | **NEW:** Token limit checker |

## Key Concepts

- **Episodic memory:** Daily logs of WHAT happened
- **Semantic memory:** Curated knowledge (MEMORY.md)
- **Procedural memory:** HOW to do things
- **Feedback loops:** Learn from success/failure

## The Rule

Always capture the **HOW**, not just the WHAT. Future-you needs the steps.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the Agent Memory Kit.

---

## [2.1.0] - 2026-02-04

### Added - Search & Recall System

**Problem:** "Where did we decide that?" With 3,865+ lines across memory files, finding specific context took 2-5 minutes of manual grep or re-reading.

**Solution:** Semantic search with tagging, quick recall shortcuts, and CLI tool.

#### New Files
- `bin/memory-search` — CLI search tool
- `lib/search.sh` — Core search implementation
- `lib/synonyms.txt` — Keyword synonym dictionary
- `templates/daily-template-v2.md` — Updated template with frontmatter + tags
- `templates/procedure-template-v2.md` — Updated template with tags
- `SEARCH.md` — Complete search system documentation

#### Core Features

**1. Tag System**
- Inline tags (`#decision`, `#learning`, `#blocker`, `#win`, etc.)
- 3 categories: Event/Topic, Domain, Meta
- 15 core tags covering common patterns
- Tag-based filtering in search

**2. Frontmatter Metadata**
- YAML frontmatter for daily logs
- Structured fields: date, agents, projects, tags, status, wins, blockers
- Quick file filtering without reading content

**3. CLI Search Tool**
- Keyword search across all memory files
- Tag filtering (single or multiple tags)
- Date range filtering (absolute or relative: 7d, 2w, 1m)
- Project/agent filtering
- Procedure-only search
- Pattern detection (count occurrences)
- Quick shortcuts: `--today`, `--recent-decisions`, `--active-blockers`
- Output formats: text (colored) or JSON

**4. Relevance Scoring**
- Results ranked by relevance
- Tag match = highest priority
- Heading match bonus
- Recent file bonus
- Archived penalty

#### Search Examples

```bash
# Find past decisions
memory-search --recent-decisions

# Today's context
memory-search --today

# Keyword + tag
memory-search "ClawHub" --tag decision

# Procedure lookup
memory-search --procedure "posting"

# Pattern detection
memory-search "token limit" --count

# Date range
memory-search "launch" --since 7d
```

#### Workflow Integration

**Updated wake routine:**
- Added `memory-search --today` for quick orientation
- Faster context assembly (<10 seconds vs 2-5 minutes)

**Daily logging:**
- Tag entries as you write (2-4 tags per entry)
- Add frontmatter to daily logs
- Update frontmatter at day end

**Heartbeat checks:**
- Memory health check (every 2-3 days)
- Active blocker detection
- Recent decision review

#### Performance
- **Find time:** 2-5 minutes → <10 seconds
- **Search speed:** <2 seconds for 100 files
- **Tag coverage target:** 70%+ of entries
- **Bash 3.2+ compatible** (macOS default bash)

#### Documentation Updates
- README.md — Added Search & Recall section
- SEARCH.md — Complete 600+ line guide
- Templates updated with tagging examples

### Changed
- Wake routine now includes `memory-search --today`
- Daily logging workflow includes tagging
- Procedure template updated with tag structure

### Impact
- **Before:** Manual grep, 2-5 min to find context, hard to detect patterns
- **After:** Semantic search, <10 sec recall, pattern detection, tag-based filtering

### Technical Notes
- File-based (no database)
- Works offline
- Grep-based with enhanced features
- Compatible with bash 3.2+ (macOS)
- Uses temp files for associative array compatibility

---

## [2.0.0] - 2026-02-03

### Added - Compaction Survival Features

**Problem:** Every compaction = context loss. Pre-compaction flush was manual, key context required re-reading files.

**Solution:** Structured pre-compaction flush system + quick context snapshots.

#### New Files
- `templates/compaction-survival.md` — Complete guide to surviving compactions
- `templates/context-snapshot-template.md` — Quick "save state" template
- `helpers/check-compaction.sh` — Token limit checker
- `INSTALLATION.md` — Step-by-step setup guide

#### Improvements
- **context-snapshot.md** — New file type for pre-compaction state capture
  - Current focus
  - Active decisions
  - Running subagents
  - Next actions
  - Recent wins & blockers
  - Notes to future-self

- **Updated wake routine** — Added post-compaction context snapshot check
- **Updated daily routine** — Added pre-compaction flush step (~160K tokens)
- **Heartbeat integration** — Token limit checks can be added to HEARTBEAT.md

#### Key Features
1. **Automatic reminder system** — Check tokens during heartbeat
2. **Structured flush checklist** — Never forget what to capture
3. **Quick re-orientation** — context-snapshot.md = <2 min to full context
4. **Reduced re-reading** — Focus on recent + relevant, not everything

#### Documentation Updates
- README.md — Added Compaction Survival section
- ARCHITECTURE.md — Added compaction routine
- SKILL.md — Updated file list

### Changed
- Daily routine now includes token monitoring
- Wake routine prioritizes context-snapshot.md for post-compaction

### Impact
- **Before:** Manual flush, 5+ min re-orientation after compaction, frequent context loss
- **After:** Structured flush, <2 min re-orientation, minimal context loss

---

## [1.0.0] - 2026-02-02

### Initial Release

#### Core Features
- 3-layer memory architecture (Working, Long-term, Feedback)
- Episodic memory (daily logs)
- Semantic memory (MEMORY.md)
- Procedural memory (procedures/)
- Feedback loops (feedback.md)

#### Templates
- ARCHITECTURE.md
- feedback.md
- procedure-template.md
- daily-template.md

#### Documentation
- README.md (full guide)
- SKILL.md (quick reference)

---

## Future Improvements (Ideas)

- [ ] Automatic token usage detection script
- [ ] Compaction frequency analytics (track how often)
- [ ] Context snapshot versioning (keep last 3)
- [ ] Procedure usage tracking (which HOWs are accessed most?)
- [ ] Integration with OpenClaw status API for automated checks

---

*This kit is actively used by Team Reflectt. Improvements come from real pain points.*

### EXAMPLES.md

# Memory Kit Search - Real Usage Examples

**Based on:** Actual memory files from Team Reflectt (Feb 2026)

---

## Morning Wake-Up Routine

### Quick Orientation

```bash
# What happened today?
memory-search --today
```

**Use case:** First thing when waking up — get instant context on today's activity without reading full logs.

**Output example:**
```
1. Memory Kit Search Implementation
   📅 2026-02-04 | memory/2026-02-04.md:89
   Tags: #win #kits #implementation
   Preview: Built Memory Kit Search system per spec. CLI working, tests passing...

2. ClawHub Launch Discussion
   📅 2026-02-04 | memory/2026-02-04.md:145
   Tags: #decision #distribution
   Preview: Decided to publish kits after testing search system...

Found 2 result(s)
```

---

### Check Active Blockers

```bash
# What's blocking us right now?
memory-search --active-blockers
```

**Use case:** Morning review — surface anything blocking progress.

**Expected:** Entries tagged `#blocker` across recent files.

---

### Recent Decisions

```bash
# What have we decided recently?
memory-search --recent-decisions
```

**Use case:** Context on recent strategic choices (last 7 days).

**Output example:**
```
1. ClawHub Publishing Decision
   📅 2026-02-03 | memory/2026-02-03.md:45
   Tags: #decision #kits #distribution
   Preview: Decided to publish all 5 kits to ClawHub immediately...

2. Memory Kit Search Priority
   📅 2026-02-03 | memory/2026-02-03.md:127
   Tags: #decision #kits
   Preview: Prioritized search feature for Memory Kit v2.1...
```

---

## Finding Past Decisions

### "What did we decide about ClawHub?"

```bash
memory-search "ClawHub" --tag decision
```

**Use case:** Recall specific decision context.

**Why it works:**
- Keyword: "ClawHub"
- Tag: `#decision` (filters to decisions only)
- Results: Exact decision with full context

---

### "Did we decide on token budget approach?"

```bash
memory-search "token budget" --tag decision
```

**Use case:** Check if something was already decided.

**Benefit:** Avoid re-deciding or conflicting decisions.

---

### "What were the kit-related decisions this week?"

```bash
memory-search --tag kits --tag decision --since 7d
```

**Use case:** Weekly review of kit strategy decisions.

**Why multiple tags:** `#kits` AND `#decision` = precise filtering.

---

## Procedure Lookup

### "How do we post to DEV.to again?"

```bash
memory-search --procedure "DEV.to"
```

**Use case:** Quick procedure lookup without remembering exact filename.

**Output:**
```
📄 Procedure | memory/procedures/devto-posting.md
Tags: #procedure #distribution #content
Preview: How to publish articles to DEV.to platform...
```

---

### "How do we connect Homie?"

```bash
memory-search --procedure "homie"
```

**Use case:** Recall technical procedure.

**Alternative:**
```bash
memory-search --procedure "connection"
```

**Why:** Procedure search is substring-based, flexible.

---

### "Show me all distribution procedures"

```bash
memory-search --procedure --tag distribution
```

**Use case:** Find all procedures in a specific domain.

**Output:** All procedures tagged `#distribution`.

---

## Pattern Detection

### "How often do we hit token limits?"

```bash
memory-search "token limit" --count
```

**Use case:** Detect recurring issues.

**Output example:**
```
Found "token limit" mentioned 12 times:

By file:
  - 2026-02-03.md: 4 occurrences
  - 2026-02-02.md: 3 occurrences
  - MEMORY.md: 2 occurrences
  - compaction-survival.md: 3 occurrences

Tagged as:
  - #blocker: 2 times
  - #learning: 1 time

Most recent: 2026-02-03 13:48 PST
```

**Insight:** Hitting token limits 12 times → maybe need Token Budget Kit!

---

### "How many times have we shipped kits?"

```bash
memory-search "shipped" --tag kits --count
```

**Use case:** Track progress/velocity.

---

### "What are our most common blockers?"

```bash
# Get all blockers, then analyze
memory-search --tag blocker --format json | jq -r '.[].preview' | sort | uniq -c | sort -rn
```

**Use case:** Identify patterns in what blocks progress.

---

## Project-Specific Search

### "What did we do on Memory Kit this week?"

```bash
memory-search --project "Memory Kit" --since 7d
```

**Use case:** Project status update.

**Works if:** Frontmatter includes `projects: [Memory Kit]`.

---

### "What kit work happened recently?"

```bash
memory-search --tag kits --since 7d
```

**Use case:** Broader than specific project — all kit activity.

---

### "Show me all ClawHub-related work"

```bash
memory-search "ClawHub" --since 30d
```

**Use case:** Assemble context on a topic across time.

---

## Agent-Specific Search

### "What has Echo been working on?"

```bash
memory-search --agent Echo --since 7d
```

**Use case:** Track individual agent contributions.

**Works if:** Frontmatter includes `agents: [Echo]`.

---

### "Show me Kai's recent wins"

```bash
memory-search --agent Kai --tag win --since 14d
```

**Use case:** Celebrate individual achievements.

---

## Learning & Improvement

### "What have we learned about distribution?"

```bash
memory-search --tag learning --tag distribution
```

**Use case:** Capture lessons in a specific area.

---

### "What bugs did we hit this week?"

```bash
memory-search --tag bug --since 7d
```

**Use case:** Track technical issues.

**Benefit:** See patterns, avoid repeat bugs.

---

### "What procedures did we create recently?"

```bash
memory-search --tag procedure --since 30d
```

**Use case:** See what knowledge we've documented.

---

## Date Range Queries

### "What happened in early February?"

```bash
memory-search --since 2026-02-01 --until 2026-02-07
```

**Use case:** Review specific time period.

---

### "Last week's activity"

```bash
memory-search --since 7d
```

**Alternative:**
```bash
memory-search --since 1w
```

**Use case:** Weekly review.

---

### "This month's wins"

```bash
memory-search --tag win --since 1m
```

**Use case:** Monthly retrospective.

---

## Complex Queries

### "Kit distribution decisions this week"

```bash
memory-search --tag kits --tag distribution --tag decision --since 7d
```

**Use case:** Very specific filtering.

**Why:** 3 tags + date range = precise results.

---

### "Recent important learnings"

```bash
memory-search --tag learning --tag important --since 14d
```

**Use case:** Highlight key insights.

---

### "Blocker resolution patterns"

```bash
# Find blockers
memory-search --tag blocker --since 30d

# Then search for resolutions
memory-search "resolved" --tag blocker
```

**Use case:** Learn how we solve problems.

---

## Advanced Scripting

### Extract All Decision Text

```bash
memory-search --tag decision --format json | jq -r '.[].preview' > recent-decisions.txt
```

**Use case:** Export for analysis.

---

### Count Tags by Frequency

```bash
memory-search --format json | jq -r '.[].tags' | tr ' ' '\n' | sort | uniq -c | sort -rn
```

**Use case:** See which tags are used most.

---

### Find Untagged Entries

```bash
# Find files with low tag density
for file in memory/2026-*.md; do
  tags=$(grep -c "#" "$file" || echo 0)
  lines=$(wc -l < "$file")
  ratio=$(echo "scale=2; $tags / $lines * 100" | bc)
  echo "$file: $ratio% tagged"
done
```

**Use case:** Identify files needing tagging.

---

### Recent Activity Timeline

```bash
memory-search --since 7d --format json | jq -r '.[] | "\(.date) - \(.preview[:60])"' | sort
```

**Use case:** Chronological context assembly.

---

## Workflow Integration

### Pre-Meeting Prep

```bash
# Before discussing Memory Kit:
memory-search --project "Memory Kit" --since 7d
memory-search --tag kits --tag decision
```

**Use case:** Quick context before discussion.

---

### Daily Standup Prep

```bash
# What did I do yesterday?
memory-search --since 1d --until 0d

# Any blockers?
memory-search --active-blockers
```

**Use case:** Prepare standup updates.

---

### Weekly Review

```bash
# Wins this week
memory-search --tag win --since 7d

# Learnings this week
memory-search --tag learning --since 7d

# Decisions made
memory-search --recent-decisions
```

**Use case:** Weekly retrospective.

---

## Debugging Past Work

### "When did we implement X?"

```bash
memory-search "X" --tag win
```

**Use case:** Find when something shipped.

---

### "What problems did we hit with Y?"

```bash
memory-search "Y" --tag blocker
```

**Use case:** Debug by finding past similar issues.

---

### "How did we solve Z last time?"

```bash
memory-search "Z" --tag learning
```

**Use case:** Recall past solutions.

---

## Tips from Real Usage

### 1. Start Broad, Then Filter

```bash
# Start
memory-search "kits"

# Too many results? Add tag
memory-search "kits" --tag decision

# Still too many? Add date
memory-search "kits" --tag decision --since 7d
```

---

### 2. Use Shortcuts First

```bash
# Instead of:
memory-search --tag decision --since 7d

# Use:
memory-search --recent-decisions
```

**Why:** Faster typing, common patterns.

---

### 3. Tag Consistently

**Good tagging:**
```markdown
### ClawHub Launch #win #distribution #kits

Shipped all 5 kits to ClawHub.

**Tags:** #win #distribution #kits
```

**Why it works:** 
- Tags in heading (searchable)
- Tags at end (visual reference)
- 2-4 tags (not overwhelming)

---

### 4. Use Count for Patterns

```bash
# Don't just search, count
memory-search "compaction" --count
memory-search "token" --count
memory-search "shipped" --tag kits --count
```

**Why:** Reveals frequency, trends.

---

### 5. Combine with Other Tools

```bash
# Search then read full file
memory-search "ClawHub" --tag decision
# → Find: memory/2026-02-03.md:45
cat memory/2026-02-03.md

# Search then edit
memory-search --procedure "posting"
# → Find: memory/procedures/devto-posting.md
vim memory/procedures/devto-posting.md
```

---

## Common Anti-Patterns

### ❌ Over-Filtering

```bash
# Too specific, likely no results
memory-search "exact phrase" --tag tag1 --tag tag2 --tag tag3 --project "Project" --agent "Agent" --since 1d
```

**Instead:** Start broad, filter if needed.

---

### ❌ Forgetting to Tag

**Problem:** Search can't find untagged entries by tag.

**Solution:** Tag as you write (2-4 tags per entry).

---

### ❌ Not Using Shortcuts

```bash
# Don't type this every time:
memory-search --tag decision --since 7d

# Use this:
memory-search --recent-decisions
```

---

### ❌ Searching for Everything

**Problem:** Reading search results for every little thing.

**Solution:** Read recent daily logs first, search for older/specific context.

---

## Real-World Success Stories

### 1. "Where's that ClawHub auth issue?"

**Before:** 5 minutes of grepping, re-reading files.

**After:**
```bash
memory-search "ClawHub" --tag blocker
# → Found in 3 seconds
```

---

### 2. "How do we post to Moltbook?"

**Before:** Searching Google, re-reading TOOLS.md.

**After:**
```bash
memory-search --procedure "moltbook"
# → Procedure found immediately
```

---

### 3. "What did we accomplish this week?"

**Before:** Re-reading 7 daily logs (~30 minutes).

**After:**
```bash
memory-search --tag win --since 7d
# → All wins in 5 seconds
```

---

## Next Steps

**Try these searches right now:**

1. `memory-search --today` — What happened today?
2. `memory-search --recent-decisions` — Recent choices?
3. `memory-search --tag win --since 7d` — Weekly wins?
4. `memory-search "kit" --count` — How often mentioned?

**Then read:**
- **Quick start:** `QUICKSTART-SEARCH.md`
- **Full guide:** `SEARCH.md`

---

*Memory Kit v2.1 — Your past decisions, instantly.*

### INSTALL-SEARCH.md

# Memory Kit Search - Installation Guide

**Time required:** 5 minutes  
**Prerequisites:** Memory Kit v2.0+ installed

---

## 1. Verify Installation

The search system is included with Memory Kit v2.1+.

Check if files exist:

```bash
ls -l skills/agent-memory-kit/bin/memory-search
ls -l skills/agent-memory-kit/lib/search.sh
```

**Expected:** Files exist and are executable.

If missing, pull latest Memory Kit:

```bash
cd skills/agent-memory-kit
git pull origin main
```

---

## 2. Add to PATH (Recommended)

### For Bash

Add to `~/.bashrc`:

```bash
export PATH="$PATH:$HOME/.openclaw/workspace/skills/agent-memory-kit/bin"
```

Reload:
```bash
source ~/.bashrc
```

### For Zsh (macOS default)

Add to `~/.zshrc`:

```bash
export PATH="$PATH:$HOME/.openclaw/workspace/skills/agent-memory-kit/bin"
```

Reload:
```bash
source ~/.zshrc
```

### Verify

```bash
which memory-search
# Should output: /Users/[you]/.openclaw/workspace/skills/agent-memory-kit/bin/memory-search

memory-search --help
# Should show help text
```

---

## 3. Alternative: Use Full Path

If you don't want to modify PATH:

```bash
# Create alias
alias memory-search="$HOME/.openclaw/workspace/skills/agent-memory-kit/bin/memory-search"
```

Or always use full path:

```bash
$HOME/.openclaw/workspace/skills/agent-memory-kit/bin/memory-search --today
```

---

## 4. Test Basic Search

```bash
# Basic keyword search
memory-search "memory"

# Should show results from memory files
```

**Expected output:**
- Results with file paths
- Preview text
- Color-coded display

If you see results, ✅ installation successful!

---

## 5. Set Up Tagging (Start Now)

### Update Today's Daily Log

Open today's memory file:

```bash
vim memory/$(date +%Y-%m-%d).md
```

Add frontmatter at the top:

```markdown
---
date: 2026-02-04
agents: []
projects: []
tags: []
status: active
wins: []
blockers: []
---

# Daily Log — February 4, 2026
```

Tag any significant entries:

```markdown
### Memory Kit Search Setup #win #kits

Set up the search system. Works great!

**Tags:** #win #kits
```

---

## 6. Copy Templates (Optional)

Use the new v2 templates for future entries:

```bash
# Copy daily template
cp skills/agent-memory-kit/templates/daily-template-v2.md memory/daily-template.md

# Copy procedure template
cp skills/agent-memory-kit/templates/procedure-template-v2.md memory/procedures/procedure-template.md
```

**Why:** Templates include frontmatter and tag examples.

---

## 7. Update Wake Routine

In your `AGENTS.md` or wake routine:

**Add this step:**

```markdown
### On Wake:
1. Read SOUL.md
2. Read USER.md
3. **Run: `memory-search --today` (quick orientation)** ← NEW
4. Read yesterday's daily log
5. If main session: Read MEMORY.md
```

**Why:** Get instant context without reading full files.

---

## 8. Test Advanced Features

### Tag Search

```bash
memory-search --tag decision
```

**Expected:** Find entries tagged `#decision` (if any exist).

If no results: That's normal if you haven't tagged entries yet.

### Date Range

```bash
memory-search --since 7d
```

**Expected:** Results from last 7 days only.

### Shortcuts

```bash
memory-search --today
memory-search --recent-decisions
```

**Expected:** Filtered results.

### Count Mode

```bash
memory-search "memory" --count
```

**Expected:** Count summary with file breakdown.

### JSON Output

```bash
memory-search "memory" --format json | head -20
```

**Expected:** Valid JSON array.

If all these work, ✅ advanced features ready!

---

## 9. Tag Recent Files (Optional)

To make search more useful immediately, tag your recent daily logs:

```bash
# Edit yesterday's log
vim memory/$(date -v-1d +%Y-%m-%d).md  # macOS
vim memory/$(date -d "yesterday" +%Y-%m-%d).md  # Linux
```

Add tags to significant entries:

```markdown
### Some Achievement #win #kits

Did a thing!

**Tags:** #win #kits
```

Repeat for last 2-3 days.

**Why:** Gives search useful data immediately.

---

## 10. Add to Heartbeat (Optional)

In `HEARTBEAT.md` (if it exists):

```markdown
### Memory Health Check (every 2-3 days)
- [ ] Run: `memory-search --active-blockers`
- [ ] Any blockers >3 days old? Escalate or resolve.
- [ ] Run: `memory-search --recent-decisions`
- [ ] Any decisions need follow-up?
```

**Why:** Proactive blocker and decision tracking.

---

## 11. Learn the Tag System

### Core Tags to Use

**Event/Topic:**
- `#decision` — Important decisions
- `#learning` — Lessons learned
- `#blocker` — Problems blocking progress
- `#win` — Achievements
- `#procedure` — Reference to how-to

**Domain:**
- `#kits` — Kit work
- `#distribution` — Marketing/posting
- `#product` — Product dev
- `#infrastructure` — Technical platform
- `#team` — Team coordination
- `#content` — Writing/documentation

**Meta:**
- `#important` — High-value info
- `#todo` — Action items
- `#archived` — Historical

**Rule:** Use 2-4 tags per entry.

---

## 12. Read Documentation

**Quick start (5 min):**
```bash
cat skills/agent-memory-kit/QUICKSTART-SEARCH.md
```

**Full guide (15 min):**
```bash
cat skills/agent-memory-kit/SEARCH.md
```

**Real examples (10 min):**
```bash
cat skills/agent-memory-kit/EXAMPLES.md
```

**Testing guide:**
```bash
cat skills/agent-memory-kit/TESTING.md
```

---

## Troubleshooting

### "Command not found"

**Problem:** `memory-search` not in PATH.

**Solution:**
1. Check PATH: `echo $PATH`
2. Verify file exists: `ls skills/agent-memory-kit/bin/memory-search`
3. Use full path or add to PATH (Step 2)

---

### "Permission denied"

**Problem:** Script not executable.

**Solution:**
```bash
chmod +x skills/agent-memory-kit/bin/memory-search
chmod +x skills/agent-memory-kit/lib/search.sh
```

---

### "No results found"

**Problem:** Search works but finds nothing.

**Solutions:**
1. **Check if memory files exist:** `ls memory/*.md`
2. **Try broader search:** `memory-search ""` (finds all)
3. **Tag files first:** No tags = tag searches fail

---

### "Bash version error"

**Problem:** Associative array errors.

**Solution:** Already fixed in v2.1.0 (uses temp files for compatibility).

If still seeing errors:
```bash
bash --version
# Should be 3.2+
```

---

### "Slow search"

**Problem:** Search takes >5 seconds.

**Solutions:**
1. **Check file count:** `ls memory/*.md | wc -l`
2. **Use date filters:** `--since 7d` reduces scope
3. **Use tag filters:** `--tag decision` reduces files scanned

**Normal:** <2 seconds for 100 files.

---

## Uninstallation

If you want to remove search (keep Memory Kit):

```bash
rm -f skills/agent-memory-kit/bin/memory-search
rm -rf skills/agent-memory-kit/lib/
rm -f skills/agent-memory-kit/SEARCH.md
rm -f skills/agent-memory-kit/QUICKSTART-SEARCH.md
rm -f skills/agent-memory-kit/EXAMPLES.md
```

**Note:** Keeps Memory Kit v2.0 core features intact.

---

## Next Steps After Installation

1. **Tag today's work** (practice tagging as you log)
2. **Try 3-5 searches** (get comfortable with CLI)
3. **Read QUICKSTART-SEARCH.md** (5-minute guide)
4. **Use daily for a week** (build the habit)
5. **Provide feedback** (what works? what doesn't?)

---

## Support

**Issues?**
1. Check this guide
2. Read `SEARCH.md`
3. Test with `TESTING.md` scenarios
4. Log bug in `memory/feedback.md` with `#bug #search` tags

**Improvements?**
- Add to `memory/feedback.md` with `#search #feedback`

---

## Verification Checklist

After installation, verify:

- [ ] `memory-search --help` works
- [ ] `memory-search "memory"` shows results
- [ ] `memory-search --today` runs (may be empty if no today entries)
- [ ] `memory-search --format json` returns valid JSON
- [ ] `memory-search "keyword" --count` shows count
- [ ] Tagged at least one entry in today's log
- [ ] Added to PATH or created alias
- [ ] Read QUICKSTART-SEARCH.md

If all checked, ✅ you're ready to search!

---

*Installation complete. Start tagging, start searching!*

### INSTALLATION.md

# Installation Guide

**Get the Memory Kit running in 5 minutes.**

---

## 1. Copy Templates

```bash
# Create memory folder structure
mkdir -p memory/procedures

# Copy all templates
cp skills/agent-memory-kit/templates/ARCHITECTURE.md memory/
cp skills/agent-memory-kit/templates/feedback.md memory/
cp skills/agent-memory-kit/templates/procedure-template.md memory/procedures/_TEMPLATE.md
cp skills/agent-memory-kit/templates/context-snapshot-template.md memory/context-snapshot.md

# Optional: Daily template for reference
cp skills/agent-memory-kit/templates/daily-template.md memory/
```

---

## 2. Integrate with Wake Routine

Add to your `AGENTS.md` (or equivalent):

```markdown
## Every Session

Before doing anything else:

1. Read `SOUL.md` — this is who you are
2. Read `USER.md` — this is who you're helping
3. Read `memory/YYYY-MM-DD.md` (today + yesterday) for recent context
4. **If in MAIN SESSION**: Also read `MEMORY.md`
5. **If post-compaction**: Read `memory/context-snapshot.md` for quick re-orientation
```

---

## 3. Add Compaction Checks

### Option A: Heartbeat Integration

Add to your `HEARTBEAT.md`:

```markdown
### Token Limit Check (every 3-4 heartbeats)
- [ ] Check token usage via /status
- [ ] If >160K tokens: Trigger pre-compaction flush
  - Update memory/context-snapshot.md
  - Log recent events to daily memory
  - Document any new procedures
```

### Option B: Manual Check

Run periodically:
```bash
bash skills/agent-memory-kit/helpers/check-compaction.sh
```

---

## 4. Create Your First Daily Log

```bash
# Create today's log
DATE=$(date +%Y-%m-%d)
touch memory/$DATE.md

# Add header
cat > memory/$DATE.md << 'EOF'
# [DATE]

## Summary
[One-line overview will go here at end of day]

## Events

### [First Event]
**When:** [timestamp]
**What:** [what happened]
**How:** [steps taken — CRITICAL!]
**Outcome:** [result]
**Lessons:** [what to remember]
EOF
```

---

## 5. Test the System

### Quick Test Checklist

- [ ] Create a procedure: Copy `memory/procedures/_TEMPLATE.md` and document something
- [ ] Log an event: Add to today's daily log (include HOW)
- [ ] Track feedback: Add an entry to `memory/feedback.md`
- [ ] Update snapshot: Fill in `memory/context-snapshot.md` with current focus

### Wake Routine Test

1. Close this session
2. Start a new session
3. Read memory files as per wake routine
4. Time how long it takes to get re-oriented

**Goal:** <2 minutes to full context.

---

## 6. Establish Habits

### Daily
- [ ] Log significant events (with HOW)
- [ ] Update context snapshot when focus changes

### Weekly
- [ ] Review daily logs
- [ ] Update MEMORY.md with distilled learnings
- [ ] Archive or clean up old snapshots

### Before Compaction
- [ ] Full pre-compaction flush (see `templates/compaction-survival.md`)

---

## Troubleshooting

**"I wake up confused after compaction"**
→ Your pre-compaction flush needs work. Make sure `context-snapshot.md` has clear "Next Actions".

**"Daily logs are too verbose"**
→ Focus on events with decisions or learnings. Skip routine stuff.

**"Procedures folder is empty"**
→ Start documenting! Next time you figure out how to do something, write it down.

**"MEMORY.md is getting huge"**
→ Good problem. Archive old sections to `memory/archive/MEMORY-[year].md`.

---

## What to Read Daily

**Essential (every wake):**
- Today + yesterday's daily logs (`memory/YYYY-MM-DD.md`)
- Context snapshot (`memory/context-snapshot.md`) if post-compaction

**Main session only:**
- MEMORY.md (long-term curated memory)

**As needed:**
- Procedures (only the ones you're actively using)
- ARCHITECTURE.md (reference, not daily)

**Don't over-read.** The system should save time, not create busywork.

---

## Next Steps

1. **Use it for a week** — Build the habit
2. **Tune it** — Adjust templates to fit your workflow
3. **Share learnings** — Contribute improvements back to the kit

---

*Installation takes 5 minutes. The habit takes a week. The payoff is permanent.*

### QUICKSTART-SEARCH.md

# Memory Kit Search - Quick Start

**Goal:** Get searching in <5 minutes.

---

## 1. Setup (One-time)

Add to your shell config (`~/.zshrc` or `~/.bashrc`):

```bash
export PATH="$PATH:$HOME/.openclaw/workspace/skills/agent-memory-kit/bin"
```

Then reload:
```bash
source ~/.zshrc  # or source ~/.bashrc
```

Test it:
```bash
memory-search --help
```

---

## 2. Start Tagging (Today)

When logging today's work, add tags:

```markdown
### ClawHub Launch #win #distribution #kits

**What:** Published 5 kits to ClawHub marketplace
**Impact:** Real distribution channel, community discovery

**Tags:** #win #distribution #kits
```

**Use these tags:**
- `#decision` — Important decisions
- `#learning` — Lessons learned
- `#blocker` — Things blocking progress
- `#win` — Achievements
- `#procedure` — Reference to a how-to

**Domain tags:**
- `#kits`, `#distribution`, `#product`, `#infrastructure`, `#team`, `#content`

**Rule:** 2-4 tags per entry, no more.

---

## 3. Search (Now)

### Find Past Decisions

```bash
memory-search --recent-decisions
```

Shows all entries tagged `#decision` from the last 7 days.

### Today's Context

```bash
memory-search --today
```

Quick orientation — what happened today?

### Keyword Search

```bash
memory-search "token limit"
```

Finds all mentions of "token limit" across memory files.

### Keyword + Tag

```bash
memory-search "ClawHub" --tag decision
```

Find decisions about ClawHub specifically.

### Procedure Lookup

```bash
memory-search --procedure "posting"
```

Search procedures only for "posting".

### Pattern Detection

```bash
memory-search "compaction" --count
```

How many times have we mentioned compaction? By file? By tag?

---

## 4. Daily Workflow

### Morning Wake-Up

```bash
# Quick orientation
memory-search --today

# Check active blockers
memory-search --active-blockers

# Read yesterday's log for continuity
cat memory/$(date -v-1d +%Y-%m-%d).md  # macOS
cat memory/$(date -d "yesterday" +%Y-%m-%d).md  # Linux
```

### During the Day

When logging events, **tag as you write**:

```markdown
### Built Memory Search #win #kits #implementation

Built the search system per spec. Keyword + tag filtering working.

**Tags:** #win #kits #implementation
```

### End of Day

Add frontmatter to today's log (optional but helpful):

```markdown
---
date: 2026-02-04
agents: [Kai, Echo]
projects: [Memory Kit Search]
tags: [kits, search]
status: active
wins:
  - Memory search implementation complete
blockers: []
---

# Daily Log — February 4, 2026
```

---

## 5. Common Searches

**"What did we decide about X?"**
```bash
memory-search "X" --tag decision
```

**"How do we do Y?"**
```bash
memory-search --procedure "Y"
```

**"What were our recent wins?"**
```bash
memory-search --recent-wins
```

**"Show me kit-related work this week"**
```bash
memory-search --tag kits --since 7d
```

**"Count token limit mentions"**
```bash
memory-search "token limit" --count
```

---

## 6. Advanced Usage

### Multiple Tags (AND logic)

```bash
memory-search --tag kits --tag distribution --tag decision
```

Finds entries tagged with ALL three tags.

### Date Ranges

```bash
# Relative dates
memory-search "launch" --since 7d      # Last 7 days
memory-search "launch" --since 2w      # Last 2 weeks
memory-search "launch" --since 1m      # Last month

# Specific dates
memory-search "launch" --since 2026-02-01 --until 2026-02-03
```

### Project/Agent Filtering

```bash
# Find work on specific project
memory-search --project "Memory Kit"

# Find specific agent's activity
memory-search --agent "Echo"
```

### JSON Output (for scripting)

```bash
memory-search "kits" --format json | jq '.[0]'
```

---

## 7. Tips

**Do:**
- ✅ Tag as you write (not batch cleanup)
- ✅ Use 2-4 tags per entry
- ✅ Search before asking "where's that thing?"
- ✅ Use shortcuts (`--today`, `--recent-decisions`)

**Don't:**
- ❌ Over-tag everything (dilutes signal)
- ❌ Create one-off tags
- ❌ Skip tagging important decisions
- ❌ Forget to use search (it's fast!)

---

## Next Steps

1. **Tag today's work** — Practice tagging as you log
2. **Try 3-5 searches** — Get comfortable with the CLI
3. **Read full docs** — See `SEARCH.md` for everything

**Full documentation:** [SEARCH.md](./SEARCH.md)

---

*Memory Kit v2.1 — Find past decisions in <10 seconds*

### README.md

# 🧠 Agent Memory Kit

[![GitHub](https://img.shields.io/badge/GitHub-reflectt-blue?logo=github)](https://github.com/reflectt/agent-memory-kit)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Part of Team Reflectt](https://img.shields.io/badge/Team-Reflectt-purple)](https://github.com/reflectt)

**Stop forgetting how to do things.**

This kit gives AI agents a structured memory system. Born from a real incident — an agent woke up having forgotten *how* to do work it had done yesterday. The raw logs existed, but the procedural knowledge was gone.

---

## The Problem

AI agents have great short-term memory (the conversation) but terrible long-term memory. Most agents:
- Log *what* happened but not *how*
- Lose procedural knowledge between sessions
- Repeat mistakes because they don't track failures
- Have no structured way to improve over time

## The Solution

A 3-layer memory architecture:

| Layer | Purpose | Location |
|-------|---------|----------|
| **Working** | Current task focus | Conversation (automatic) |
| **Long-Term** | Persistent knowledge | `memory/` folder |
| **Feedback** | Learn from outcomes | `memory/feedback.md` |

Long-term memory splits into three types:
- **Episodic** — WHAT happened (daily logs)
- **Semantic** — WHAT I know (curated facts)  
- **Procedural** — HOW to do things (step-by-step guides)

---

## Quick Start

### 1. Copy the templates

```bash
# Create your memory folder
mkdir -p memory/procedures

# Copy templates from this kit
cp templates/ARCHITECTURE.md memory/
cp templates/feedback.md memory/
cp templates/procedure-template.md memory/procedures/
```

### 2. Add to your wake routine

In your `AGENTS.md` or equivalent:

```markdown
### On Wake:
1. Read `memory/ARCHITECTURE.md` (understand the system)
2. Read `memory/YYYY-MM-DD.md` (today + yesterday)
3. Check `memory/procedures/` if doing technical work
```

### 3. Start documenting

When you figure out how to do something → write a procedure.
When something fails → log it in feedback.md.
When the day ends → write your daily entry.

---

## File Structure

```
memory/
├── ARCHITECTURE.md      # How this system works
├── feedback.md          # Success/failure tracking
├── procedures/          # HOW to do things
│   ├── some-task.md
│   └── another-task.md
├── 2026-02-01.md        # Daily logs (episodic)
└── 2026-02-02.md
```

---

## 🔍 Search & Recall (v2.1+)

**Problem:** You have 3,865+ lines of memory. How do you find that decision from last week?

**Solution:** Memory Kit Search — semantic search with tagging.

### Quick Search

```bash
# Add to PATH for easy access
export PATH="$PATH:$HOME/.openclaw/workspace/skills/agent-memory-kit/bin"

# Find past decisions
memory-search --recent-decisions

# Today's context
memory-search --today

# Keyword search with tags
memory-search "ClawHub" --tag decision

# Procedure lookup
memory-search --procedure "posting"

# Count patterns
memory-search "token limit" --count
```

### Tag System

Tag entries inline with `#tags`:

```markdown
### ClawHub Publishing Decision #decision #kits #distribution

**What:** Decided to publish all 5 kits
**Why:** Community actively discovering kits

**Tags:** #decision #kits #distribution #important
```

**Tag categories:**
- **Event/Topic:** `#decision`, `#learning`, `#blocker`, `#win`, `#procedure`
- **Domain:** `#kits`, `#distribution`, `#product`, `#infrastructure`, `#team`
- **Meta:** `#important`, `#todo`, `#archived`, `#reference`

### Frontmatter (Optional)

Add structured metadata to daily logs:

```markdown
---
date: 2026-02-04
agents: [Kai, Echo]
projects: [Memory Kit, ClawHub]
tags: [kits, search]
status: active
wins: [Search system built]
blockers: []
---

# Daily Log — February 4, 2026
```

**See full documentation:** [`SEARCH.md`](./SEARCH.md)

---

## The Three Memory Types

### Episodic Memory (Daily Logs)

**What it is:** Chronicle of events. What happened, when, with whom.

**File:** `memory/YYYY-MM-DD.md`

**Template:**
```markdown
# 2026-02-02

## Summary
One-line overview of the day.

## Events

### [Event Name]
**When:** [timestamp]
**What:** [what happened]
**How:** [steps taken — CRITICAL!]
**Outcome:** [result]
**Lessons:** [what to remember]
```

**Key insight:** Always include the HOW. "Connected to the API" is useless. "Connected to the API via `curl -X POST http://localhost:4444/api/speak`" is useful.

---

### Semantic Memory (Knowledge Base)

**What it is:** Curated facts, relationships, preferences. The distilled wisdom.

**File:** `MEMORY.md` (in workspace root)

**Categories to track:**
- People (preferences, relationships, context)
- Projects (status, goals, blockers)
- Technical (endpoints, patterns, configs)
- Lessons (hard-won wisdom)

**Update:** During weekly reviews, or when you learn something significant.

---

### Procedural Memory (How-To Guides)

**What it is:** Step-by-step processes for tasks you do repeatedly.

**Folder:** `memory/procedures/`

**Template:** See `templates/procedure-template.md`

**When to create:**
- You just figured out something non-obvious
- You did something you'll need to do again
- You're about to end a session after technical work

**The rule:** If you spent >10 minutes figuring something out, document it.

---

## Feedback Loops

The secret weapon. Track what works and what doesn't.

**File:** `memory/feedback.md`

**Template:**
```markdown
### [Date] - [Topic]
**Attempted:** [what you tried]
**Result:** SUCCESS / FAILURE
**Why:** [analysis — why did it work or fail?]
**Next time:** [what to do differently]
```

**Examples:**

```markdown
### Feb 2 - API Integration
**Attempted:** Call external API without rate limiting
**Result:** FAILURE — Got blocked after 50 requests
**Why:** No backoff strategy, hit rate limits
**Next time:** Add exponential backoff, respect rate limit headers

### Feb 2 - Research Approach  
**Attempted:** Look for people building DIY solutions to validate product idea
**Result:** SUCCESS — Found exact validation in subreddit
**Why:** DIY builders = proven demand
**Next time:** Keep this pattern for market research
```

---

## Daily Routine

### On Wake (session start)
1. Read semantic memory (`MEMORY.md`)
2. Read recent episodic memory (today + yesterday's `memory/YYYY-MM-DD.md`)
3. If doing technical work, check `memory/procedures/`
4. **NEW:** Check `memory/context-snapshot.md` if coming back from compaction

### During Work
- Log significant events to daily file (with HOW)
- Document new procedures when you figure them out
- Note failures and successes in feedback.md

### On Rest (session end)
- Update daily memory with session summary
- If learned something important → update MEMORY.md
- If figured out a process → create procedure doc

### Before Compaction (when hitting ~160K tokens)
- **Trigger pre-compaction flush** (see Compaction Survival below)
- Update `memory/context-snapshot.md` with current state
- Ensure recent work is logged to daily memory
- Document any new procedures

---

## Compaction Survival

**New in v2:** Context compactions don't have to be painful.

When you're approaching token limits (~160K/200K), trigger a structured flush:

1. **Create/update** `memory/context-snapshot.md`:
   - What am I working on?
   - What decisions were just made?
   - Who's running (active subagents)?
   - What should I do when I wake up?

2. **Update daily log** with recent events (include HOW)

3. **Document procedures** if you figured out something new

4. **Flush MEMORY.md** if major learnings today

**On wake after compaction:**
- Read `memory/context-snapshot.md` first (quick orientation)
- Then today + yesterday's daily logs
- Check active sessions
- Resume work

**Template:** `templates/context-snapshot-template.md`  
**Full guide:** `templates/compaction-survival.md`

---

## Recovery Protocol

When you wake up confused:

1. **Check procedures/** — Is there a doc for what you're trying to do?
2. **Check recent daily logs** — Did past-you document how?
3. **Check feedback.md** — Did this fail before? Why?
4. **Check MEMORY.md** — Any relevant context?
5. **If still stuck** — Research, solve, then DOCUMENT for future-you

---

## Anti-Patterns to Avoid

❌ **"Mental notes"** — They don't survive sessions. Write it down.

❌ **Logging WHAT but not HOW** — "Connected to Homie" vs "Connected via `curl localhost:4444`"

❌ **Skipping procedures** — "I'll remember" → You won't.

❌ **Not tracking failures** — Same mistakes, repeated forever.

❌ **Putting everything in MEMORY.md** — Gets bloated. Daily logs are for events; MEMORY.md is for distilled knowledge.

---

## Installation

### Option 1: Git Clone (Recommended)
```bash
# Clone into your skills folder
git clone https://github.com/reflectt/agent-memory-kit.git skills/agent-memory-kit

# Copy templates to your memory folder
mkdir -p memory/procedures
cp skills/agent-memory-kit/templates/* memory/
```

### Option 2: Manual Download
1. Download the [latest release](https://github.com/reflectt/agent-memory-kit/releases)
2. Copy `templates/` contents to your `memory/` folder
3. Read `ARCHITECTURE.md` once to understand the system

No dependencies. Just markdown files.

---

## Related Kits

This kit works great on its own, but pairs well with:

- **[Agent Autonomy Kit](https://github.com/reflectt/agent-autonomy-kit)** — Use your memory system to power autonomous work sessions
- **[Agent Team Kit](https://github.com/reflectt/agent-team-kit)** — Coordinate multiple agents sharing a memory system

---

## Origin

Created by Team Reflectt after their lead agent (Kai 🌊) woke up on Feb 2, 2026 having forgotten how to use tools they'd mastered the day before.

The daily logs showed *what* was accomplished. But the procedural knowledge — the *how* — wasn't captured. This kit ensures that never happens again.

---

*Memory is a skill. Practice it.*

### SEARCH.md

# Memory Kit Search & Recall

**Version:** 2.1.0  
**Status:** Active  
**Purpose:** Find past decisions and context quickly across memory files

---

## Quick Start

```bash
# Add to PATH (optional, for easy access)
export PATH="$PATH:$HOME/.openclaw/workspace/skills/agent-memory-kit/bin"

# Basic search
memory-search "token limit"

# Search with tags
memory-search --tag decision

# Recent decisions
memory-search --recent-decisions

# Today's context
memory-search --today

# Procedure lookup
memory-search --procedure "posting"
```

---

## Overview

Memory Kit Search solves the problem: **"Where did we decide that?"**

With 3,865+ lines across memory files, procedures, and daily logs, finding specific context used to take 2-5 minutes of manual grep or file reading. Now it takes <10 seconds.

### What It Searches

- **Daily logs:** `memory/YYYY-MM-DD.md` (episodic memory)
- **Procedures:** `memory/procedures/*.md` (how-tos)
- **Context snapshot:** `memory/context-snapshot.md` (post-compaction recovery)
- **Other memory files:** Any `.md` in `memory/`

### What It Finds

- **Keyword matches:** Basic text search
- **Tagged entries:** Filter by `#tags`
- **Date ranges:** Recent activity or specific periods
- **Decisions:** Past strategic choices
- **Procedures:** How to do X
- **Patterns:** Recurring themes across time

---

## Tag System

### Why Tags?

Tags make search precise. Instead of finding every mention of "kits," you can find:
- `#decision` → Decisions about kits
- `#blocker` → Kit-related blockers
- `#win` → Kit achievements
- `#procedure` → How to work with kits

### Tag Categories

**Event/Topic Tags** (what type of entry)
- `#decision` - Strategic decisions made
- `#learning` - Lessons learned, insights
- `#blocker` - Problems blocking progress
- `#win` - Achievements, milestones
- `#procedure` - References to procedures
- `#bug` - Technical issues
- `#pattern` - Recurring themes

**Domain Tags** (what area)
- `#kits` - Agent kits development
- `#distribution` - Marketing, posting, reach
- `#product` - Product development
- `#infrastructure` - Technical platform work
- `#team` - Team coordination
- `#content` - Writing, documentation

**Meta Tags** (importance/status)
- `#important` - High-value information
- `#todo` - Action items
- `#archived` - Historical, low relevance
- `#reference` - External links/resources
- `#question` - Open questions

### How to Tag

**In daily logs:**
```markdown
### ClawHub Publishing Decision #decision #kits #distribution

**What:** Decided to publish all 5 kits to ClawHub
**Why:** Miles' tweet showed active community

**Tags:** #decision #kits #distribution #blocker
```

**In procedures:**
```markdown
---
tags: [procedure, distribution, devto]
---

# DEV.to Posting #procedure #distribution
```

**Guidelines:**
- ✅ Use 2-4 tags per entry (not too many)
- ✅ Tag as you write (not batch cleanup)
- ✅ Prefer specific tags over generic
- ❌ Don't create one-off tags
- ❌ Don't over-tag everything

---

## Frontmatter

Daily logs and procedures can include YAML frontmatter for structured metadata:

```markdown
---
date: 2026-02-04
agents: [Kai, Echo, Link]
projects: [Memory Kit, ClawHub]
tags: [kits, search, distribution]
status: active
summary: "Built Memory Kit Search system"
wins:
  - Completed search implementation
  - Tagged recent logs
blockers:
  - Need to test with larger dataset
---

# Daily Log — February 4, 2026
```

**Frontmatter fields:**
- `date` - YYYY-MM-DD (required for daily logs)
- `agents` - Who was active
- `projects` - What we worked on
- `tags` - Primary themes (also searchable)
- `status` - active/archived
- `summary` - One-line context
- `wins` - Key achievements
- `blockers` - Open issues

**Benefits:**
- Quick file filtering without reading content
- Project/agent tracking
- Status indicators for relevance

---

## Search Examples

### Basic Keyword Search

```bash
memory-search "token limit"
```

**Output:**
```
1. Token Budget Kit Design
   📅 2026-02-03 | memory/2026-02-03.md:127
   Tags: #decision #kits #important
   Context: Designed Token Budget Kit to prevent compaction surprises...

2. Compaction Hit During Launch
   📅 2026-02-02 | memory/2026-02-02.md:89
   Tags: #blocker #learning
   Context: Hit 200k token limit during forAgents.dev launch...

Found 2 result(s)
```

### Tag Filtering

```bash
# Find decisions
memory-search --tag decision

# Multiple tags (AND logic)
memory-search --tag kits --tag distribution

# Tag + keyword
memory-search "ClawHub" --tag decision
```

### Date Ranges

```bash
# Relative dates
memory-search "authentication" --since 7d     # Last 7 days
memory-search "launch" --since 2w             # Last 2 weeks
memory-search "compaction" --since 1m         # Last month

# Specific dates
memory-search "ClawHub" --since 2026-02-01 --until 2026-02-03
```

### Project/Agent Filtering

```bash
# Find work on specific project
memory-search --project "Memory Kit"

# Find agent's activity
memory-search --agent "Echo"

# Combine filters
memory-search --project "ClawHub" --tag decision --since 7d
```

### Procedure Lookup

```bash
# Search procedures only
memory-search --procedure "posting"
memory-search --procedure "DEV.to"

# Find how to do something
memory-search --procedure --tag distribution
```

### Quick Shortcuts

```bash
# Today's activity (quick orientation on wake-up)
memory-search --today

# Recent decisions (last 7 days)
memory-search --recent-decisions

# Recent wins
memory-search --recent-wins

# Active blockers
memory-search --active-blockers
```

### Pattern Detection

```bash
# Count occurrences
memory-search "compaction" --count

# Output:
# Found "compaction" mentioned 12 times:
# 
# By file:
# - memory/2026-02-03.md: 4 occurrences
# - memory/2026-02-02.md: 3 occurrences
# - MEMORY.md: 2 occurrences
# 
# Tagged as #blocker: 2 times
# Tagged as #learning: 1 time
# 
# Most recent: 2026-02-03 13:48 PST
```

### JSON Output

```bash
# Machine-readable output
memory-search "kits" --tag decision --format json

# Use with jq for processing
memory-search --recent-decisions --format json | jq '.[0].preview'
```

---

## CLI Reference

### Usage

```
memory-search [QUERY] [OPTIONS]
```

### Arguments

**QUERY**
- Keyword or phrase to search for
- Case-insensitive
- Supports multiple words (wrap in quotes if needed)

### Options

**Filtering:**
- `--tag TAG` - Filter by tag (repeatable)
- `--project PROJECT` - Filter by project name
- `--agent AGENT` - Filter by agent name
- `--since DATE` - Results since date (YYYY-MM-DD or relative: 7d, 2w, 1m)
- `--until DATE` - Results until date (YYYY-MM-DD)
- `--procedure` - Search procedures only

**Output:**
- `--context N` - Show N lines before/after match (default: 3)
- `--format FORMAT` - Output format: `text` (default) or `json`
- `--count` - Count occurrences, don't show full results

**Shortcuts:**
- `--today` - Today's activity
- `--recent-decisions` - Recent decisions (last 7 days)
- `--recent-wins` - Recent wins (last 7 days)
- `--active-blockers` - Active blockers

**Help:**
- `--help`, `-h` - Show usage information

### Examples

```bash
# Basic keyword search
memory-search "token limit"

# Search with tag filter
memory-search "ClawHub" --tag decision

# Multiple tags
memory-search --tag kits --tag distribution

# Date range
memory-search "authentication" --since 7d
memory-search "launch" --since 2026-02-01 --until 2026-02-03

# Procedure search
memory-search --procedure "posting"

# Count occurrences
memory-search "compaction" --count

# Quick shortcuts
memory-search --today
memory-search --recent-decisions
memory-search --active-blockers

# JSON output
memory-search "kits" --format json | jq '.[0]'
```

---

## Workflow Integration

### Wake-Up Routine

**Before (v2.0):**
1. Read SOUL.md
2. Read USER.md
3. Read yesterday's daily log
4. If main session: Read MEMORY.md

**After (v2.1):**
1. Read SOUL.md
2. Read USER.md
3. **Run `memory-search --today` for quick orientation**
4. Read yesterday's daily log
5. If main session: Read MEMORY.md

**Why:** Get instant context on current work without reading full files.

### Daily Logging

**When logging events:**
1. Add frontmatter at day start (template provides structure)
2. Tag entries as you write (`#decision`, `#learning`, `#blocker`, etc.)
3. Use 2-4 tags per entry
4. Update frontmatter at day end (wins, blockers)

**Example:**
```markdown
---
date: 2026-02-04
agents: [Kai, Echo]
projects: [Memory Kit Search]
tags: [kits, search, implementation]
status: active
summary: "Built and tested Memory Kit Search v2.1"
wins:
  - Search implementation complete
  - CLI tool working
blockers: []
---

# Daily Log — February 4, 2026

## Memory Kit Search Implementation #kits #win

Built the search system per DEFINE.md spec...

**Tags:** #kits #win #implementation
```

### Procedure Creation

**When documenting a procedure:**
1. Use `templates/procedure-template-v2.md`
2. Add frontmatter with tags
3. Tag sections (`#procedure`, `#important`, `#bug`, etc.)
4. Include in "Related Procedures" links

**Example:**
```markdown
---
title: Memory Search Usage
category: memory
tags: [procedure, search, memory]
created: 2026-02-04
---

# Memory Search Procedure #procedure #memory

## Quick Reference #reference
...
```

### Heartbeat Checks

Add to heartbeat rotation (every 2-3 days):

```markdown
### Memory Health Check
- [ ] Run: `memory-search --active-blockers`
- [ ] Any blockers >3 days old? Escalate or resolve.
- [ ] Run: `memory-search --recent-decisions`
- [ ] Any decisions need follow-up?
- [ ] Check tag coverage on recent daily files
```

---

## Search Algorithm

### How It Works

1. **Parse arguments** (query, tags, date range, etc.)
2. **Build file list**
   - Filter by date if `--since`/`--until` specified
   - Include procedures if `--procedure` flag
3. **For each file:**
   - Parse frontmatter (YAML between `---` markers)
   - Check frontmatter matches filters (tags, project, agent)
   - Search content with grep (case-insensitive)
   - Extract context window (N lines before/after)
   - Parse inline tags from matching lines
   - Calculate relevance score
4. **Sort results** by score (descending)
5. **Format output** (text or JSON)

### Relevance Scoring

Results are ranked by relevance:

- **+10 points:** Tag match
- **+5 points:** Frontmatter match (project/agent)
- **+3 points:** Exact keyword match
- **+2 points:** Match in heading
- **+1 point:** Recent file (within 7 days)
- **-5 points:** Tagged `#archived`

**Why it matters:** Most relevant results appear first, saving time.

### Performance

- **Target:** <2 seconds for 100 files
- **Optimization:** Uses grep for initial filtering, only parses matches
- **Tested with:** 50+ memory files, 20+ procedures

---

## Advanced Usage

### Combining Filters

```bash
# Complex query: find kit-related decisions about distribution in last week
memory-search --tag kits --tag decision --tag distribution --since 7d

# Find Echo's recent wins
memory-search --agent Echo --tag win --since 14d

# Active blockers on specific project
memory-search --project "Memory Kit" --tag blocker
```

### Using with Other Tools

```bash
# Count mentions by file
memory-search "token limit" --format json | jq -r '.[].file' | sort | uniq -c

# Get most recent match
memory-search "ClawHub" --format json | jq '.[0]'

# Extract all tags from results
memory-search --tag decision --format json | jq -r '.[].tags' | tr ' ' '\n' | sort | uniq

# Find files without results (negation)
comm -23 \
  <(ls memory/*.md | sort) \
  <(memory-search "kits" --format json | jq -r '.[].file' | sort)
```

### Batch Operations

```bash
# Tag all recent daily logs
for file in memory/2026-02-*.md; do
  # Add tags manually or with script
done

# Export search results
memory-search --recent-decisions > recent-decisions.txt

# Archive old decisions
memory-search --tag decision --until 2025-12-31 --format json > archive.json
```

---

## Troubleshooting

### No Results Found

**Problem:** Search returns no results

**Solutions:**
1. Check spelling - search is case-insensitive but exact
2. Try broader query - use fewer tags
3. Expand date range - remove `--since`/`--until`
4. Check if files have frontmatter/tags
5. Verify file location - must be in `memory/` or `memory/procedures/`

### Too Many Results

**Problem:** Search returns 50+ results

**Solutions:**
1. Add tag filters - `--tag decision` narrows scope
2. Narrow date range - `--since 7d`
3. Use more specific keywords
4. Combine filters - `--tag + --project + --since`

### Slow Search

**Problem:** Search takes >5 seconds

**Solutions:**
1. Use tag filters first - reduces file count
2. Narrow date range - fewer files to scan
3. Check file count - `ls memory/*.md | wc -l`
4. Consider archiving old files

### Tags Not Found

**Problem:** `--tag decision` finds nothing

**Solutions:**
1. Check tag spelling - `#decision` not `#decisions`
2. Verify files have tags - open recent daily log
3. Use keyword search instead - `memory-search "decision"`
4. Tag files first - see "Workflow Integration"

---

## Best Practices

### Tagging

**Do:**
- ✅ Tag as you write (part of daily flow)
- ✅ Use 2-4 tags per entry
- ✅ Prefer specific tags (`#kits`) over generic (`#work`)
- ✅ Tag decisions, learnings, blockers (high value)

**Don't:**
- ❌ Batch-tag hundreds of old files (diminishing returns)
- ❌ Create one-off tags (`#that-one-time-we-did-x`)
- ❌ Over-tag everything (dilutes signal)
- ❌ Forget to tag important decisions

### Searching

**Do:**
- ✅ Start broad, then filter (`memory-search "kits"` → add `--tag decision`)
- ✅ Use shortcuts (`--recent-decisions` vs manual date math)
- ✅ Combine filters for precision
- ✅ Check `--count` to detect patterns

**Don't:**
- ❌ Search for every little thing (read recent files first)
- ❌ Use overly complex queries (keep it simple)
- ❌ Forget about grep (sometimes faster for quick checks)

### Maintenance

**Weekly:**
- Review last 7 days of logs for tag coverage
- Update frontmatter on daily files (wins, blockers)

**Monthly:**
- Check tag taxonomy - are new tags needed?
- Archive old files if search slowing down
- Review most common queries - improve workflow

---

## Future Enhancements

### Phase 2 (Planned)

- **Fuzzy matching** - Handle typos ("tokn" → "token")
- **Synonym support** - "ship" = "launch" = "deploy"
- **Relevance tuning** - Better scoring based on usage

### Phase 3 (Planned)

- **Integration with wake routine** - Auto-run `--today` on session start
- **Heartbeat automation** - Regular blocker checks
- **Batch tagging tools** - Semi-automated historical tagging

### Phase 4 (Maybe)

- **Semantic search** - Embeddings-based similarity ("find entries like X")
- **Graph view** - Visualize connections between entries
- **Timeline view** - Chronological context assembly
- **Command Center integration** - Visual search interface

**Decision gate:** Only proceed if Phase 1-3 show clear need.

---

## FAQ

### Why not use grep?

Grep is fast but doesn't understand:
- Tags (semantic filtering)
- Frontmatter (metadata)
- Relevance (scoring)
- Date ranges (relative dates)
- Quick shortcuts (`--recent-decisions`)

Memory search builds on grep with agent-friendly features.

### Why not a database?

**File-based search is:**
- ✅ Simple (no setup, no dependencies)
- ✅ Portable (works anywhere)
- ✅ Human-readable (markdown stays readable)
- ✅ Git-friendly (version control)
- ✅ Fast enough (2 seconds for 100 files)

Databases add complexity for minimal gain at our scale.

### How do I add memory-search to PATH?

Add to `~/.zshrc` or `~/.bashrc`:

```bash
export PATH="$PATH:$HOME/.openclaw/workspace/skills/agent-memory-kit/bin"
```

Then `source ~/.zshrc` or restart terminal.

### Can I search MEMORY.md?

Currently no - MEMORY.md is curated long-term memory, separate from daily logs. It's loaded directly in main sessions.

To search MEMORY.md, use grep:
```bash
grep -i "keyword" MEMORY.md
```

### What about other agents' memories?

This searches the shared workspace `memory/` folder. Agent-specific memories (if any) are separate.

For shared context, all agents use the same memory files.

---

## Related Documentation

- **Memory Kit README:** `skills/agent-memory-kit/README.md`
- **Architecture:** `skills/agent-memory-kit/templates/ARCHITECTURE.md`
- **Templates:** `skills/agent-memory-kit/templates/`
- **Spec:** `projects/memory-kit-search/DEFINE.md`
- **Changelog:** `skills/agent-memory-kit/CHANGELOG.md`

---

## Support

**Issues?** Check:
1. This doc (SEARCH.md)
2. `memory-search --help`
3. Test with simple query first
4. Verify files are tagged

**Improvements?** Feedback welcome:
- Update `memory/feedback.md`
- Tag with `#search #feedback`

---

*Memory Kit Search v2.1 - Built by Echo 📝, Feb 2026*  
*"Find past decisions in <10 seconds"*

### TESTING.md

# Memory Kit Search - Testing Guide

**Purpose:** Verify the search system works correctly.

---

## Manual Testing

### 1. Basic Keyword Search

```bash
memory-search "memory"
```

**Expected:** Find entries mentioning "memory" across memory files.

**Verify:**
- Results displayed with file:line
- Preview text shown
- Results ranked by relevance

---

### 2. Tag Filtering

```bash
memory-search --tag decision
```

**Expected:** Find entries tagged with `#decision`.

**Verify:**
- Only decision-tagged entries shown
- Tag shown in output
- Results from tagged files only

---

### 3. Date Range

```bash
# Relative
memory-search "kit" --since 7d

# Absolute
memory-search "kit" --since 2026-02-01
```

**Expected:** Only results from specified date range.

**Verify:**
- File dates match range
- Older files excluded
- Date shown in output

---

### 4. Quick Shortcuts

```bash
memory-search --today
memory-search --recent-decisions
memory-search --recent-wins
memory-search --active-blockers
```

**Expected:** Each shortcut works as filter combination.

**Verify:**
- `--today` = today's date only
- `--recent-decisions` = #decision + last 7d
- Results match filter intent

---

### 5. Procedure Search

```bash
memory-search --procedure "posting"
```

**Expected:** Search procedures/ folder only.

**Verify:**
- Only procedure files shown
- Files from memory/procedures/
- Daily logs excluded

---

### 6. Count Mode

```bash
memory-search "kit" --count
```

**Expected:** Count occurrences, show summary.

**Verify:**
- Total count shown
- By-file breakdown
- Most recent date
- Tag aggregation (if entries tagged)

---

### 7. Multiple Tags

```bash
memory-search --tag kits --tag distribution
```

**Expected:** AND logic — entries with BOTH tags.

**Verify:**
- Results have both tags
- Fewer results than single tag
- Correct filtering

---

### 8. Combined Filters

```bash
memory-search "ClawHub" --tag decision --since 7d
```

**Expected:** Keyword + tag + date range all applied.

**Verify:**
- Contains "ClawHub"
- Tagged #decision
- Within last 7 days
- All filters active

---

### 9. JSON Output

```bash
memory-search "memory" --format json
```

**Expected:** Valid JSON array.

**Verify:**
- Valid JSON syntax
- Fields: file, date, line, tags, preview, score
- Can pipe to jq

```bash
memory-search "memory" --format json | jq '.[0]'
```

---

### 10. No Results

```bash
memory-search "nonexistentxyzabc123"
```

**Expected:** "No results found."

**Verify:**
- Clean error message
- No crashes
- Exit code 0

---

## Automated Testing

### Test Script

Create `test-search.sh`:

```bash
#!/bin/bash

echo "=== Memory Kit Search Tests ==="

# Test 1: Help
echo -n "Test 1: Help... "
memory-search --help > /dev/null && echo "✓" || echo "✗"

# Test 2: Basic search
echo -n "Test 2: Basic search... "
memory-search "memory" > /dev/null && echo "✓" || echo "✗"

# Test 3: Tag search
echo -n "Test 3: Tag search... "
memory-search --tag decision > /dev/null && echo "✓" || echo "✗"

# Test 4: Date range
echo -n "Test 4: Date range... "
memory-search --since 7d > /dev/null && echo "✓" || echo "✗"

# Test 5: Shortcuts
echo -n "Test 5: Shortcuts... "
memory-search --today > /dev/null && echo "✓" || echo "✗"

# Test 6: Count mode
echo -n "Test 6: Count mode... "
memory-search "kit" --count > /dev/null && echo "✓" || echo "✗"

# Test 7: JSON output
echo -n "Test 7: JSON output... "
memory-search "memory" --format json | jq . > /dev/null 2>&1 && echo "✓" || echo "✗"

# Test 8: Procedure search
echo -n "Test 8: Procedure search... "
memory-search --procedure "test" > /dev/null && echo "✓" || echo "✗"

echo "=== Tests Complete ==="
```

Run:
```bash
chmod +x test-search.sh
./test-search.sh
```

---

## Performance Testing

### Large Dataset Test

```bash
# Count total memory files
find memory -name "*.md" | wc -l

# Time a search
time memory-search "memory"

# Time with filters
time memory-search --tag decision --since 30d
```

**Target:** <2 seconds for 100 files

---

### Stress Test

```bash
# Search with no filters (all files)
time memory-search ""

# Complex multi-filter query
time memory-search "kit" --tag kits --tag distribution --project "Memory Kit" --since 30d
```

---

## Edge Cases

### 1. Empty Query

```bash
memory-search ""
```

**Expected:** Return all tagged/filtered entries if filters present, or empty.

---

### 2. Special Characters

```bash
memory-search "token-limit"
memory-search "memory/procedures"
memory-search "API call"
```

**Expected:** Handle hyphens, slashes, spaces correctly.

---

### 3. Case Sensitivity

```bash
memory-search "MEMORY"
memory-search "memory"
memory-search "Memory"
```

**Expected:** All return same results (case-insensitive).

---

### 4. Multiple Words

```bash
memory-search "token limit"
memory-search "decision making"
```

**Expected:** Treat as phrase or individual words.

---

### 5. Tag Variations

```bash
memory-search --tag decision
memory-search --tag Decision
memory-search --tag #decision
```

**Expected:** All should work (normalize input).

---

### 6. Invalid Dates

```bash
memory-search --since 2026-99-99
memory-search --since "invalid"
```

**Expected:** Graceful error or skip invalid dates.

---

## Regression Tests

### After Each Update

1. **Basic search still works**
   ```bash
   memory-search "memory"
   ```

2. **Tag filtering works**
   ```bash
   memory-search --tag decision
   ```

3. **Date ranges work**
   ```bash
   memory-search --since 7d
   ```

4. **Count mode works**
   ```bash
   memory-search "kit" --count
   ```

5. **JSON output valid**
   ```bash
   memory-search "memory" --format json | jq .
   ```

---

## User Acceptance Testing

### Scenario 1: Morning Orientation

**Task:** Wake up, get oriented quickly.

**Actions:**
```bash
memory-search --today
memory-search --active-blockers
```

**Success:** <30 seconds to understand current state.

---

### Scenario 2: Find Past Decision

**Task:** "What did we decide about ClawHub publishing?"

**Actions:**
```bash
memory-search "ClawHub" --tag decision
```

**Success:** Find decision in <10 seconds.

---

### Scenario 3: Procedure Lookup

**Task:** "How do we post to DEV.to again?"

**Actions:**
```bash
memory-search --procedure "DEV.to"
```

**Success:** Find procedure immediately.

---

### Scenario 4: Pattern Detection

**Task:** "How often do we hit token limits?"

**Actions:**
```bash
memory-search "token limit" --count
```

**Success:** See frequency and context.

---

## Bug Reporting

If you find issues:

1. **Note the exact command** you ran
2. **Note the error message** (full output)
3. **Note your environment** (bash version, OS)
4. **Log to memory/feedback.md** with `#bug` tag

Example:
```markdown
### Search Bug: Tag Filtering Not Working #bug #search

**Command:** `memory-search --tag decision`
**Expected:** Find tagged entries
**Actual:** No results, but entries exist
**Environment:** macOS, bash 3.2
**Date:** 2026-02-04
```

---

## Known Issues

### 1. Bash 3.2 Compatibility

**Issue:** Older bash doesn't support associative arrays.

**Solution:** Using temp files for compatibility.

**Status:** Fixed in v2.1.0

---

### 2. Binary File Warnings

**Issue:** grep may warn about binary files.

**Solution:** Use `2>/dev/null` to suppress.

**Status:** Working as intended.

---

### 3. Large Context Windows

**Issue:** `--context 100` may be slow.

**Solution:** Keep context reasonable (3-5 lines).

**Status:** User education.

---

## Continuous Monitoring

### Weekly Health Check

```bash
# Check search usage (if logging enabled)
grep "memory-search" memory/*.md | wc -l

# Check tag coverage
grep -r "#" memory/*.md | wc -l

# Check average search time
for i in {1..10}; do
  time memory-search "memory" > /dev/null
done
```

---

*Testing ensures reliability. Test often, test early.*

### templates/ARCHITECTURE.md

# Memory Architecture

*3-Layer Memory System*

---

## Layer 1: Working Memory

**Location:** Conversation context
**Purpose:** Immediate task focus
**Lifespan:** Single session

This is automatic. No action needed.

---

## Layer 2: Long-Term Memory

### 2a. Episodic Memory — WHAT happened

**Location:** `memory/YYYY-MM-DD.md`
**Purpose:** Record events, interactions, outcomes
**Update:** Daily, or when significant events occur

**Entry template:**
```markdown
### [Event Name]
**When:** [timestamp]
**What:** [what happened]
**How:** [steps taken — CRITICAL!]
**Outcome:** [result]
**Lessons:** [what to remember]
```

### 2b. Semantic Memory — WHAT I know

**Location:** `MEMORY.md` (workspace root)
**Purpose:** Curated facts, knowledge, relationships, preferences
**Update:** Weekly review, or when learning something important

**Categories:**
- People (context, preferences, relationships)
- Projects (status, goals, blockers)
- Technical (endpoints, patterns, configs)
- Lessons (distilled wisdom)

### 2c. Procedural Memory — HOW to do things

**Location:** `memory/procedures/`
**Purpose:** Step-by-step processes for repeated tasks
**Update:** Whenever you figure out how to do something

**When to document:**
- Non-obvious processes
- Things you'll need to repeat
- Technical integrations
- Recovery procedures

---

## Layer 3: Feedback Loops

**Location:** `memory/feedback.md`
**Purpose:** Track what works, what doesn't, improve over time

**Entry template:**
```markdown
### [Date] - [Topic]
**Attempted:** [what you tried]
**Result:** SUCCESS / FAILURE
**Why:** [analysis]
**Next time:** [what to do differently]
```

---

## Daily Routine

### On Wake (session start):
1. Read `MEMORY.md` (semantic)
2. Read `memory/YYYY-MM-DD.md` for today + yesterday (episodic)
3. Check `memory/procedures/` if doing technical work (procedural)
4. **If post-compaction:** Check `memory/context-snapshot.md` for quick re-orientation

### During Work:
- Log significant events to daily file (include HOW!)
- Document new procedures when figured out
- Note failures and successes in feedback.md
- **Monitor token usage** — flush before hitting limits

### On Rest (session end):
- Update daily memory with summary
- If learned something important → update MEMORY.md
- If figured out a process → create procedure doc

### Before Compaction (~160K tokens):
1. Update `memory/context-snapshot.md`:
   - Current focus
   - Active decisions
   - Running subagents
   - Next actions
2. Flush recent events to daily log
3. Document new procedures
4. Update MEMORY.md if needed

---

## Compaction Survival

Context compactions wipe conversation history. Survive them by:

**Pre-compaction flush:**
- Capture current state in `context-snapshot.md`
- Log recent events with HOW (daily file)
- Document new procedures immediately
- Update semantic memory if significant learnings

**Post-compaction wake:**
- Read `context-snapshot.md` first (fast re-orientation)
- Then today + yesterday's daily logs
- Check active sessions (`sessions_list`)
- Resume from "Next Actions" in snapshot

**Key insight:** Write it down before it's lost. You can't remember what's not in a file.

---

## Recovery Protocol

If confused about how to do something:

1. Check `memory/procedures/` for documented process
2. Check recent `memory/YYYY-MM-DD.md` for context
3. Check `MEMORY.md` for relevant knowledge
4. Check `memory/feedback.md` for past attempts
5. If still stuck → research, solve, then DOCUMENT

---

## The Golden Rule

**Always capture the HOW, not just the WHAT.**

"Connected to the API" = useless
"Connected via `POST http://localhost:4444/api/speak`" = useful

Future-you will thank present-you.

### templates/compaction-survival.md

# Compaction Survival Guide

**Purpose:** Make context compactions less painful by preserving what matters.

---

## The Problem

Every compaction = context loss. You wake up disoriented, have to re-read files, lose track of active work. The conversation history is gone, and with it:
- What you were working on
- Recent decisions made
- Active subagents and their tasks
- Ephemeral context not yet written down

---

## The Solution: Pre-Compaction Flush

When you hit ~160K tokens (80% of 200K limit), trigger a structured flush.

### 1. Capture Active Context

Create or update `memory/context-snapshot.md`:

```markdown
# Context Snapshot
*Last updated: [timestamp]*

## Current Focus
[What am I working on right now?]

## Active Decisions
[Recent decisions that haven't been documented elsewhere]

## Active Subagents
[Who's running? What are they working on?]
- label: task description (spawned at [time])

## Next Actions
[What should I do when I wake up?]
1. [First thing]
2. [Second thing]

## Recent Wins
[What just shipped? Keep morale high across compactions]

## Blockers
[What's stuck? What needs escalation?]

## Notes to Future-Me
[Anything else that will be confusing if forgotten]
```

### 2. Update Daily Log

Ensure today's `memory/YYYY-MM-DD.md` has:
- Recent events logged (with HOW, not just WHAT)
- Any new learnings captured
- Active work documented

### 3. Update Procedures (If Needed)

Did you figure out something new? Document it now:
```bash
# If you solved something non-obvious
echo "## New Thing I Learned" >> memory/procedures/relevant-doc.md
```

### 4. Flush MEMORY.md (If Significant)

If today had major learnings, update MEMORY.md with distilled insights.

### 5. Save Queue State

Check `tasks/QUEUE.md` and `memory/queue-state.json` are in sync.

---

## Automatic Detection

Add to your heartbeat check (`HEARTBEAT.md`):

```markdown
### Token Limit Check
- [ ] Check context usage via status
- [ ] If >160K tokens: Trigger pre-compaction flush
```

Or add to daily wake routine:
```markdown
### On Wake:
1. Check token count
2. If >160K: Plan to flush soon
```

---

## Post-Compaction Wake Routine

When you wake up after a compaction:

### Quick Start Checklist
1. **Read context snapshot** — `memory/context-snapshot.md` (if exists)
2. **Read recent memory** — Today + yesterday's daily logs
3. **Check active sessions** — `sessions_list` to see who's still running
4. **Review queue** — `tasks/QUEUE.md` for current priorities
5. **Check heartbeat state** — `memory/heartbeat-state.json` for recent activity

### Don't Re-Read Everything

You don't need to re-read:
- ❌ MEMORY.md (unless >3 days since last read)
- ❌ All procedures (only the ones you're actively using)
- ❌ Old daily logs (unless debugging something)

**Focus on recency:** context-snapshot.md + today + yesterday = enough to get oriented.

---

## Reduce What Needs Re-Reading

### Keep Context Lean
- Don't load MEMORY.md on every wake if it's not needed
- Procedures are reference docs, not startup files
- Only read what's relevant to current work

### Write More, Read Less
- Good daily logs = less need to re-read conversation history
- Procedures capture HOW once = don't need to re-figure-out
- Context snapshot = targeted refresh, not full memory reload

---

## The Pre-Compaction Checklist

Copy this when approaching limits:

```markdown
## Pre-Compaction Flush

- [ ] Update `memory/context-snapshot.md` with current focus
- [ ] Log recent events to `memory/YYYY-MM-DD.md`
- [ ] Document any new HOWs (procedures)
- [ ] Check `sessions_list` — note active subagents
- [ ] Sync queue state if needed
- [ ] Update MEMORY.md if major learnings today
- [ ] Mark this flush in daily log: "Pre-compaction flush #N at [time]"
```

---

## Integration with Memory Kit

This guide extends the Memory Kit with compaction-specific patterns:

- **Episodic memory** (daily logs) — capture events before they're lost
- **Semantic memory** (MEMORY.md) — flush insights before compaction
- **Procedural memory** (procedures/) — document HOWs immediately
- **Context snapshot** (NEW) — targeted pre-compaction state capture

---

## Tips

**1. Flush early, flush often**
Don't wait until 195K tokens. Flush at 160K and have breathing room.

**2. Context snapshot is cheap**
It's a single file. Update it whenever you make a big decision or start new work.

**3. Track your flushes**
In daily logs, note: "Pre-compaction flush #N at [time]" — helps you track frequency.

**4. Test your wake routine**
After compaction, time how long it takes to get re-oriented. If >5 min, your flush needs work.

**5. Automate the reminder**
Add token checks to heartbeat or wake routine so you never forget.

---

*Compactions are inevitable. Make them survivable.*

### templates/context-snapshot-template.md

# Context Snapshot
*Last updated: [timestamp]*

---

## Current Focus
**What am I working on right now?**

[Active project, task, or goal]

---

## Active Decisions
**Recent decisions that haven't been documented elsewhere**

- [Decision 1]
- [Decision 2]

---

## Active Subagents
**Who's running? What are they working on?**

- `label-name`: Task description (spawned at [time])

---

## Next Actions
**What should I do when I wake up?**

1. [First thing]
2. [Second thing]
3. [Third thing]

---

## Recent Wins
**What just shipped? Keep morale high across compactions**

- [Win 1]
- [Win 2]

---

## Blockers
**What's stuck? What needs escalation?**

- [Blocker 1]
- [Blocker 2]

---

## Notes to Future-Me
**Anything else that will be confusing if forgotten**

[Free-form notes]

---

*This file is meant to be quick and dirty. Update it when approaching compaction or ending a session. It's your "save state" button.*

### templates/daily-template-v2.md

---
date: YYYY-MM-DD
agents: []
projects: []
tags: []
status: active
summary: ""
wins: []
blockers: []
---

# Daily Log — [Day of Week], [Month] [Day], [Year]

## Session Summary

**Active agents:** [List agents active today]
**Primary focus:** [Main work areas]
**Status:** [active/planning/archived]

---

## Significant Events

### [Event Title] #tag1 #tag2

**When:** [Time]
**Agent:** [Agent name/emoji]
**What:** [Brief description]

**Context:**
[Detailed explanation of what happened and why it matters]

**Tags:** #relevant #tags #here

---

## Decisions Made #decision

### [Decision Title] #decision #domain-tag

**What:** [What was decided]
**Why:** [Reasoning behind the decision]
**Who:** [Who made/participated in decision]
**Impact:** [Expected impact]

**Tags:** #decision #important

---

## Learnings & Insights #learning

### [Insight Title] #learning

**What we learned:**
[Description of the learning]

**How to apply:**
[Practical application]

**Tags:** #learning

---

## Blockers & Issues #blocker

### [Blocker Title] #blocker #domain

**Problem:** [What's blocking progress]
**Impact:** [How it affects work]
**Potential solutions:** [Ideas for resolution]
**Status:** [active/resolved]

**Tags:** #blocker

---

## Wins & Milestones #win

- ✅ [Achievement 1] #win #domain
- ✅ [Achievement 2] #win #domain

---

## Procedures Used/Created #procedure

- [Procedure name] → `memory/procedures/[filename].md` #procedure

---

## Next Actions #todo

- [ ] [Action item 1] #todo
- [ ] [Action item 2] #todo

---

## Tag Reference

**Event/Topic Tags:**
- `#decision` - Strategic decisions
- `#learning` - Insights & lessons
- `#blocker` - Problems blocking progress
- `#win` - Achievements & milestones
- `#procedure` - Procedural documentation
- `#bug` - Technical issues
- `#pattern` - Recurring themes

**Domain Tags:**
- `#kits` - Agent kits work
- `#distribution` - Marketing & reach
- `#product` - Product development
- `#infrastructure` - Technical platform
- `#team` - Team coordination
- `#content` - Writing & documentation

**Meta Tags:**
- `#important` - High-value info
- `#todo` - Action items
- `#archived` - Historical reference
- `#reference` - External resources
- `#question` - Open questions

### templates/daily-template.md

# [YYYY-MM-DD]

## Summary

One sentence: What was today about?

---

## Events

### [Event Name]
**When:** [time]
**What:** [what happened]
**How:** [specific steps — commands, clicks, prompts]
**Outcome:** [result]
**Lessons:** [optional — what to remember]

---

## Technical Notes

Any configs, endpoints, or commands discovered today:

```
[Code or commands here]
```

---

## Tomorrow

- [ ] Follow-up task
- [ ] Another item

---

## Mood / Context

Optional: Energy level, blockers, observations.

### templates/feedback.md

# Feedback Log

*Track what works, what doesn't, and lessons learned.*

---

## How to Use

Add entries when:
- Something succeeds (capture why it worked)
- Something fails (capture why + what to try next)
- You notice a pattern worth remembering

Review periodically to spot recurring issues.

---

## Template

```markdown
### [Date] - [Topic]
**Attempted:** [what you tried]
**Result:** SUCCESS / FAILURE
**Why:** [analysis — be specific]
**Next time:** [concrete action]
```

---

## Entries

<!-- Add your entries below -->

### templates/procedure-template-v2.md

---
title: [Procedure Name]
category: [Category: distribution/infrastructure/product/team]
tags: [procedure, relevant, tags]
created: YYYY-MM-DD
updated: YYYY-MM-DD
status: active
---

# [Procedure Name] #procedure #category #domain

## Overview #reference

**Purpose:** [What this procedure accomplishes]
**When to use:** [Situations where this applies]
**Estimated time:** [How long it takes]

**Tags:** #procedure #domain

---

## Prerequisites #important

Before starting, ensure you have:

- [ ] [Prerequisite 1]
- [ ] [Prerequisite 2]
- [ ] [Access/credentials needed]

**Tags:** #important #reference

---

## Quick Reference #reference

**Key resources:**
- **Documentation:** [Link or location]
- **API/Tool:** [Link]
- **Credentials:** [Where stored, e.g., `.secrets/`]

**Common commands:**
```bash
# [Command description]
command-example --flag value
```

---

## Step-by-Step Procedure

### Step 1: [Action Title]

**What:** [What to do]
**Why:** [Why this step matters]

```bash
# Example command
command-here
```

**Expected output:**
```
[What you should see]
```

**Tags:** #procedure

---

### Step 2: [Next Action]

**What:** [Description]

**Tips:**
- [Helpful tip 1]
- [Common pitfall to avoid]

**Tags:** #procedure

---

### Step 3: [Continue as needed]

...

---

## Verification #important

How to confirm success:

- [ ] [Check 1]
- [ ] [Check 2]
- [ ] [Final verification step]

**Tags:** #important

---

## Troubleshooting #bug

### Common Issue 1 #bug

**Problem:** [Description]
**Solution:** [How to fix]

### Common Issue 2 #bug

**Problem:** [Description]
**Solution:** [How to fix]

**Tags:** #bug #blocker

---

## Related Procedures #procedure

- [Related procedure 1] → `memory/procedures/[filename].md`
- [Related procedure 2] → `memory/procedures/[filename].md`

**Tags:** #procedure #reference

---

## Notes & Learnings #learning

**Insights from using this procedure:**
- [Learning 1]
- [Learning 2]

**Last used:** [Date]
**Success rate:** [If tracked]

**Tags:** #learning

---

## Tag Reference

Use these tags when referencing this procedure:
- `#procedure` - Always include
- `#[category]` - Domain tag (distribution, infrastructure, etc.)
- `#important` - For critical steps
- `#bug` - For troubleshooting sections
- `#reference` - For quick-reference sections

### templates/procedure-template.md

# Procedure: [Name]

*Last updated: [Date]*
*Status: WORKING / INCOMPLETE / DEPRECATED*

---

## Purpose

What does this procedure accomplish? When would you use it?

---

## Prerequisites

- [ ] Required tool/access/config
- [ ] Another requirement

---

## Steps

### 1. [First Step]

```bash
# Exact command or code
example_command --with-flags
```

Expected output or result.

### 2. [Second Step]

Details for step two.

### 3. [Third Step]

And so on.

---

## Verification

How to confirm it worked:

```bash
# Command to verify success
curl http://localhost:4444/status
```

Expected response: `{"status": "ok"}`

---

## Troubleshooting

### Problem: [Common issue]
**Solution:** [How to fix]

### Problem: [Another issue]
**Solution:** [How to fix]

---

## Related

- Link to related procedure
- Link to documentation
- Relevant MEMORY.md section

---

## Changelog

- [Date]: Initial version
- [Date]: Updated [what changed]


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ryancampbell",
  "slug": "agent-memory-kit",
  "displayName": "Agent Memory Kit",
  "latest": {
    "version": "2.1.0",
    "publishedAt": 1770237806723,
    "commit": "https://github.com/clawdbot/skills/commit/6d110964d13915b56846eab91209877c1e488ee0"
  },
  "history": []
}
```

### helpers/check-compaction.sh

```shell
#!/usr/bin/env bash
# check-compaction.sh
# Quick helper to check if you're approaching compaction limits
# Usage: bash helpers/check-compaction.sh

set -e

# Default threshold (80% of 200K)
THRESHOLD=${COMPACTION_THRESHOLD:-160000}

echo "🧠 Checking context usage..."

# Get current token usage from openclaw status
# This is a placeholder - actual implementation depends on how openclaw exposes token count
# You might need to use: openclaw status --json | jq '.tokens.total'
# Or check environment variables, or use a different method

# For now, provide manual instructions:
echo ""
echo "To check your current token usage:"
echo "  1. Run: /status (in your OpenClaw session)"
echo "  2. Look for token count in the response"
echo ""
echo "⚠️  If you're over ${THRESHOLD} tokens:"
echo "    → Trigger a pre-compaction flush"
echo "    → Update memory/context-snapshot.md"
echo "    → Log recent events to today's daily log"
echo "    → Document any new procedures"
echo ""
echo "📚 See: skills/agent-memory-kit/templates/compaction-survival.md"
echo ""
```

### lib/search.sh

```shell
#!/bin/bash
# Memory Kit Search Library
# Provides semantic search across memory/*.md files

# Configuration
WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
MEMORY_DIR="${WORKSPACE}/memory"
PROCEDURES_DIR="${MEMORY_DIR}/procedures"

# Colors for output
COLOR_RESET='\033[0m'
COLOR_DATE='\033[0;36m'      # Cyan
COLOR_FILE='\033[0;90m'      # Gray
COLOR_TAG='\033[0;33m'       # Yellow
COLOR_HEADING='\033[1;37m'   # Bold White
COLOR_PREVIEW='\033[0;37m'   # White
COLOR_HIGHLIGHT='\033[1;32m' # Bold Green

# Parse frontmatter from a file
parse_frontmatter() {
    local file="$1"
    local in_frontmatter=0
    local frontmatter=""
    
    while IFS= read -r line; do
        if [[ "$line" == "---" ]]; then
            if [[ $in_frontmatter -eq 0 ]]; then
                in_frontmatter=1
            else
                break
            fi
        elif [[ $in_frontmatter -eq 1 ]]; then
            frontmatter+="$line"$'\n'
        fi
    done < "$file"
    
    echo "$frontmatter"
}

# Extract tags from content line
extract_tags() {
    local line="$1"
    echo "$line" | grep -o '#[a-z][a-z0-9-]*' | sort -u
}

# Check if file matches date range
matches_date_range() {
    local file="$1"
    local since="$2"
    local until="$3"
    
    # Extract date from filename (YYYY-MM-DD.md)
    local filename=$(basename "$file")
    if [[ "$filename" =~ ^([0-9]{4}-[0-9]{2}-[0-9]{2})\.md$ ]]; then
        local file_date="${BASH_REMATCH[1]}"
        
        # Check since
        if [[ -n "$since" ]] && [[ "$file_date" < "$since" ]]; then
            return 1
        fi
        
        # Check until
        if [[ -n "$until" ]] && [[ "$file_date" > "$until" ]]; then
            return 1
        fi
    fi
    
    return 0
}

# Convert relative date (e.g., "7d", "2w") to YYYY-MM-DD
relative_to_date() {
    local relative="$1"
    
    if [[ "$relative" =~ ^([0-9]+)d$ ]]; then
        # Days ago
        local days="${BASH_REMATCH[1]}"
        date -v-${days}d +%Y-%m-%d 2>/dev/null || date -d "${days} days ago" +%Y-%m-%d
    elif [[ "$relative" =~ ^([0-9]+)w$ ]]; then
        # Weeks ago
        local weeks="${BASH_REMATCH[1]}"
        local days=$((weeks * 7))
        date -v-${days}d +%Y-%m-%d 2>/dev/null || date -d "${days} days ago" +%Y-%m-%d
    elif [[ "$relative" =~ ^([0-9]+)m$ ]]; then
        # Months ago
        local months="${BASH_REMATCH[1]}"
        date -v-${months}m +%Y-%m-%d 2>/dev/null || date -d "${months} months ago" +%Y-%m-%d
    else
        echo "$relative"
    fi
}

# Check if frontmatter matches filters
matches_frontmatter() {
    local frontmatter="$1"
    local filter_tags="$2"
    local filter_project="$3"
    local filter_agent="$4"
    
    # Check tags
    if [[ -n "$filter_tags" ]]; then
        local fm_tags=$(echo "$frontmatter" | grep "^tags:" | sed 's/tags://; s/\[//; s/\]//; s/,/ /g')
        for tag in $filter_tags; do
            if ! echo "$fm_tags" | grep -q "$tag"; then
                return 1
            fi
        done
    fi
    
    # Check project
    if [[ -n "$filter_project" ]]; then
        local fm_projects=$(echo "$frontmatter" | grep "^projects:" | sed 's/projects://; s/\[//; s/\]//; s/,/ /g')
        if ! echo "$fm_projects" | grep -qi "$filter_project"; then
            return 1
        fi
    fi
    
    # Check agent
    if [[ -n "$filter_agent" ]]; then
        local fm_agents=$(echo "$frontmatter" | grep "^agents:" | sed 's/agents://; s/\[//; s/\]//; s/,/ /g')
        if ! echo "$fm_agents" | grep -qi "$filter_agent"; then
            return 1
        fi
    fi
    
    return 0
}

# Calculate relevance score for a match
calculate_score() {
    local file="$1"
    local line="$2"
    local query="$3"
    local filter_tags="$4"
    local score=0
    
    # Tag match (highest priority)
    for tag in $filter_tags; do
        if echo "$line" | grep -q "#$tag"; then
            score=$((score + 10))
        fi
    done
    
    # Exact query match
    if echo "$line" | grep -qF "$query"; then
        score=$((score + 3))
    fi
    
    # Match in heading
    if echo "$line" | grep -q "^#"; then
        score=$((score + 2))
    fi
    
    # Recent file bonus (within 7 days)
    local filename=$(basename "$file")
    if [[ "$filename" =~ ^([0-9]{4}-[0-9]{2}-[0-9]{2})\.md$ ]]; then
        local file_date="${BASH_REMATCH[1]}"
        local seven_days_ago=$(date -v-7d +%Y-%m-%d 2>/dev/null || date -d "7 days ago" +%Y-%m-%d)
        if [[ "$file_date" > "$seven_days_ago" ]]; then
            score=$((score + 1))
        fi
    fi
    
    # Archived penalty
    if echo "$line" | grep -q "#archived"; then
        score=$((score - 5))
    fi
    
    echo "$score"
}

# Search memory files
search_memory() {
    local query="$1"
    local filter_tags="$2"
    local filter_project="$3"
    local filter_agent="$4"
    local since="$5"
    local until="$6"
    local context_lines="${7:-3}"
    local procedure_only="${8:-0}"
    local format="${9:-text}"
    
    # Convert relative dates
    if [[ -n "$since" ]]; then
        since=$(relative_to_date "$since")
    fi
    if [[ -n "$until" ]]; then
        until=$(relative_to_date "$until")
    fi
    
    # Build file list
    local files=()
    
    if [[ "$procedure_only" -eq 1 ]]; then
        # Search procedures only
        if [[ -d "$PROCEDURES_DIR" ]]; then
            while IFS= read -r file; do
                files+=("$file")
            done < <(find "$PROCEDURES_DIR" -name "*.md" -type f)
        fi
    else
        # Search all memory files
        if [[ -d "$MEMORY_DIR" ]]; then
            while IFS= read -r file; do
                # Filter by date range
                if matches_date_range "$file" "$since" "$until"; then
                    files+=("$file")
                fi
            done < <(find "$MEMORY_DIR" -maxdepth 1 -name "*.md" -type f)
        fi
        
        # Add procedures
        if [[ -d "$PROCEDURES_DIR" ]]; then
            while IFS= read -r file; do
                files+=("$file")
            done < <(find "$PROCEDURES_DIR" -name "*.md" -type f)
        fi
    fi
    
    # Search files
    local results=()
    
    for file in "${files[@]}"; do
        # Parse frontmatter
        local frontmatter=$(parse_frontmatter "$file")
        
        # Check frontmatter filters
        if ! matches_frontmatter "$frontmatter" "$filter_tags" "$filter_project" "$filter_agent"; then
            continue
        fi
        
        # Search content
        if [[ -n "$query" ]]; then
            # Use grep with context
            local grep_result=$(grep -n -i -C "$context_lines" "$query" "$file" 2>/dev/null)
            
            if [[ -n "$grep_result" ]]; then
                # Parse grep output
                local line_num=""
                local line_content=""
                
                while IFS= read -r line; do
                    if [[ "$line" =~ ^([0-9]+):(.*)$ ]]; then
                        line_num="${BASH_REMATCH[1]}"
                        line_content="${BASH_REMATCH[2]}"
                        
                        # Extract tags from line
                        local tags=$(extract_tags "$line_content")
                        
                        # Calculate score
                        local score=$(calculate_score "$file" "$line_content" "$query" "$filter_tags")
                        
                        # Store result
                        results+=("$score|$file|$line_num|$tags|$line_content")
                    fi
                done <<< "$grep_result"
            fi
        else
            # No query, just filter by frontmatter/tags
            local line_num=1
            local tags=""
            local preview=$(head -n 5 "$file" | tail -n 1)
            local score=1
            
            results+=("$score|$file|$line_num|$tags|$preview")
        fi
    done
    
    # Sort by score (descending)
    local sorted_results=()
    if [[ ${#results[@]} -gt 0 ]]; then
        sorted_results=($(printf '%s\n' "${results[@]}" | sort -t'|' -k1 -rn))
    fi
    
    # Format output
    if [[ "$format" == "json" ]]; then
        echo "["
        local first=1
        for result in "${sorted_results[@]+"${sorted_results[@]}"}"; do
            IFS='|' read -r score file line_num tags line_content <<< "$result"
            
            if [[ $first -eq 0 ]]; then
                echo ","
            fi
            first=0
            
            local filename=$(basename "$file")
            local date_match=""
            if [[ "$filename" =~ ^([0-9]{4}-[0-9]{2}-[0-9]{2})\.md$ ]]; then
                date_match="${BASH_REMATCH[1]}"
            fi
            
            echo "  {"
            echo "    \"file\": \"$file\","
            echo "    \"date\": \"$date_match\","
            echo "    \"line\": $line_num,"
            echo "    \"tags\": \"$tags\","
            echo "    \"preview\": $(echo "$line_content" | head -c 100 | jq -Rs .),"
            echo "    \"score\": $score"
            echo -n "  }"
        done
        echo ""
        echo "]"
    else
        # Text format
        local count=0
        for result in "${sorted_results[@]+"${sorted_results[@]}"}"; do
            IFS='|' read -r score file line_num tags line_content <<< "$result"
            
            count=$((count + 1))
            
            local filename=$(basename "$file")
            local date_match=""
            if [[ "$filename" =~ ^([0-9]{4}-[0-9]{2}-[0-9]{2})\.md$ ]]; then
                date_match="${BASH_REMATCH[1]}"
            fi
            
            # Extract heading/context
            local heading=$(grep -B 5 -m 1 "^###\? " "$file" 2>/dev/null | tail -1 | sed 's/^#* //')
            if [[ -z "$heading" ]]; then
                heading=$(basename "$file" .md)
            fi
            
            echo -e "\n${COLOR_HEADING}${count}. ${heading}${COLOR_RESET}"
            
            if [[ -n "$date_match" ]]; then
                echo -e "   ${COLOR_DATE}📅 $date_match${COLOR_RESET} ${COLOR_FILE}| $file:$line_num${COLOR_RESET}"
            else
                echo -e "   ${COLOR_FILE}📄 $file:$line_num${COLOR_RESET}"
            fi
            
            if [[ -n "$tags" ]]; then
                echo -e "   ${COLOR_TAG}Tags: $tags${COLOR_RESET}"
            fi
            
            # Show preview (first 150 chars)
            local preview=$(echo "$line_content" | head -c 150 | sed 's/^[[:space:]]*//')
            echo -e "   ${COLOR_PREVIEW}$preview...${COLOR_RESET}"
        done
        
        if [[ $count -eq 0 ]]; then
            echo "No results found."
        else
            echo -e "\n${COLOR_HEADING}Found $count result(s)${COLOR_RESET}"
        fi
    fi
}

# Count occurrences
count_occurrences() {
    local query="$1"
    local since="$2"
    local until="$3"
    
    # Convert relative dates
    if [[ -n "$since" ]]; then
        since=$(relative_to_date "$since")
    fi
    if [[ -n "$until" ]]; then
        until=$(relative_to_date "$until")
    fi
    
    # Build file list
    local files=()
    if [[ -d "$MEMORY_DIR" ]]; then
        while IFS= read -r file; do
            if matches_date_range "$file" "$since" "$until"; then
                files+=("$file")
            fi
        done < <(find "$MEMORY_DIR" -name "*.md" -type f)
    fi
    
    # Count occurrences (using temp files for compatibility with bash 3.2)
    local total=0
    local temp_file_counts=$(mktemp)
    local temp_tag_counts=$(mktemp)
    local most_recent=""
    
    for file in "${files[@]}"; do
        local count=$(grep -c -i "$query" "$file" 2>/dev/null | head -1)
        count=${count:-0}
        
        if [[ $count -gt 0 ]]; then
            total=$((total + count))
            echo "$(basename "$file")|$count" >> "$temp_file_counts"
            
            # Check for tags in matching lines
            while IFS= read -r line; do
                local tags=$(extract_tags "$line")
                for tag in $tags; do
                    echo "$tag" >> "$temp_tag_counts"
                done
            done < <(grep -i "$query" "$file" 2>/dev/null)
            
            # Track most recent
            local filename=$(basename "$file")
            if [[ "$filename" =~ ^([0-9]{4}-[0-9]{2}-[0-9]{2})\.md$ ]]; then
                local file_date="${BASH_REMATCH[1]}"
                if [[ -z "$most_recent" ]] || [[ "$file_date" > "$most_recent" ]]; then
                    most_recent="$file_date"
                fi
            fi
        fi
    done
    
    # Display results
    echo -e "${COLOR_HEADING}Found \"$query\" mentioned $total time(s)${COLOR_RESET}\n"
    
    if [[ $total -gt 0 ]]; then
        echo "By file:"
        if [[ -s "$temp_file_counts" ]]; then
            while IFS='|' read -r filename count; do
                echo "  - $filename: $count occurrence(s)"
            done < "$temp_file_counts" | sort
        fi
        
        echo ""
        if [[ -s "$temp_tag_counts" ]]; then
            echo "Tagged as:"
            sort "$temp_tag_counts" | uniq -c | while read -r count tag; do
                echo "  - $tag: $count time(s)"
            done
            echo ""
        fi
        
        if [[ -n "$most_recent" ]]; then
            echo "Most recent: $most_recent"
        fi
    fi
    
    # Cleanup
    rm -f "$temp_file_counts" "$temp_tag_counts"
}
```

### lib/synonyms.txt

```text
# Memory Kit Search Synonyms
# Format: term=synonym1,synonym2,synonym3

# Actions
ship=launch,deploy,publish,release
build=create,develop,implement,code
fix=resolve,solve,repair,patch
block=blocker,blocked,stuck,issue

# Product terms
kit=skill,package,module
agent=ai,assistant,bot
memory=recall,remember,history,context

# Status
done=complete,finished,shipped,delivered
todo=task,action,pending,upcoming
win=success,achievement,milestone,victory

# Technical
bug=error,issue,problem,defect
token=context,limit,budget
compaction=compression,cleanup,archive

# Distribution
post=publish,share,tweet,announce
article=blog,post,content,guide
```

