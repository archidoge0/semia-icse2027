---
name: task-tracker
description: "Personal task management with daily standups and weekly reviews. Use when: (1) User says 'daily standup' or asks what's on their plate, (2) User says 'weekly review' or asks about last week's progress, (3) User wants to add/update/complete tasks, (4) User asks about blockers or deadlines, (5) User shares meeting notes and wants tasks extracted, (6) User asks 'what's due this week' or similar."
homepage: https://github.com/kesslerio/task-tracker-clawdbot-skill
metadata: {"clawdbot":{"emoji":"📋","requires":{"files":["~/clawd/memory/work/TASKS.md"]},"install":[{"id":"init","kind":"script","script":"python3 scripts/init.py","label":"Initialize TASKS.md from template"}]}}
---

<div align="center">

![Task Tracker](https://img.shields.io/badge/Task_Tracker-Clawdbot_skill-blue?style=for-the-badge&logo=checklist)
![Python](https://img.shields.io/badge/Python-3.10+-yellow?style=flat-square&logo=python)
![Status](https://img.shields.io/badge/Status-Production-green?style=flat-square)
![Issues](https://img.shields.io/badge/Issues-0-black?style=flat-square)
![Last Updated](https://img.shields.io/badge/Last_Updated-Jan_2026-orange?style=flat-square)

**Personal task management with daily standups and weekly reviews**

[Homepage](https://github.com/kesslerio/task-tracker-clawdbot-skill) • [Trigger Patterns](#what-this-skill-does) • [Commands](#commands-reference)

</div>

---

# Task Tracker

A personal task management skill for daily standups and weekly reviews. Tracks work tasks, surfaces priorities, and manages blockers.

---

## What This Skill Does

1. **Lists tasks** - Shows what's on your plate, filtered by priority, status, or deadline
2. **Daily standup** - Shows today's #1 priority, blockers, and what was completed
3. **Weekly review** - Summarizes last week, archives done items, plans this week
4. **Add tasks** - Create new tasks with priority and due date
5. **Complete tasks** - Mark tasks as done
6. **Extract from notes** - Pull action items from meeting notes

---

## File Structure

```
~/clawd/memory/work/
├── TASKS.md              # Active tasks (source of truth)
├── ARCHIVE-2026-Q1.md    # Completed tasks by quarter
└── WORKFLOW.md           # Workflow documentation
```

**TASKS.md format:**
```markdown
# Work Tasks

## 🔴 High Priority (This Week)
- [ ] **Set up Apollo.io** — Access for Lilla
  - Due: ASAP
  - Blocks: Lilla (podcast outreach)

## 🟡 Medium Priority (This Week)
- [ ] **Review newsletter concept** — Figma design
  - Due: Before Feb 1

## ✅ Done
- [x] **Set up team calendar** — Shared Google Calendar
```

---

## Quick Start

### View Your Tasks
```bash
python3 ~/clawd/skills/task-tracker/scripts/tasks.py list
```

### Daily Standup
```bash
python3 ~/clawd/skills/task-tracker/scripts/standup.py
```

### Weekly Review
```bash
python3 ~/clawd/skills/task-tracker/scripts/weekly_review.py
```

---

## Commands Reference

### List Tasks
```bash
# All tasks
tasks.py list

# Only high priority
tasks.py list --priority high

# Only blocked
tasks.py list --status blocked

# Due today or this week
tasks.py list --due today
tasks.py list --due this-week
```

### Add Task
```bash
# Simple
tasks.py add "Draft project proposal"

# With details
tasks.py add "Draft project proposal" \
  --priority high \
  --due "Before Mar 15" \
  --blocks "Sarah (client review)"
```

### Complete Task
```bash
tasks.py done "proposal"  # Fuzzy match - finds "Draft project proposal"
```

### Show Blockers
```bash
tasks.py blockers              # All blocking tasks
tasks.py blockers --person sarah  # Only blocking Sarah
```

### Extract from Meeting Notes
```bash
extract_tasks.py --from-text "Meeting: discuss Q1 planning, Sarah to own budget review"
# Outputs: tasks.py add "Discuss Q1 planning" --priority medium
#          tasks.py add "Sarah to own budget review" --owner sarah
```

---

## Priority Levels

| Icon | Meaning | When to Use |
|------|---------|-------------|
| 🔴 **High** | Critical, blocking, deadline-driven | Revenue impact, blocking others |
| 🟡 **Medium** | Important but not urgent | Reviews, feedback, planning |
| 🟢 **Low** | Monitoring, delegated | Waiting on others, backlog |

---

## Status Workflow

```
Todo → In Progress → Done
      ↳ Blocked (waiting on external)
      ↳ Waiting (delegated, monitoring)
```

---

## Automation (Cron)

| Job | When | What |
|-----|------|------|
| Daily Standup | Weekdays 8:30 AM | Posts to Telegram Journaling group |
| Weekly Review | Mondays 9:00 AM | Posts summary, archives done items |

---

## Natural Language Triggers

| You Say | Skill Does |
|---------|-----------|
| "daily standup" | Runs standup.py, posts to Journaling |
| "weekly review" | Runs weekly_review.py, posts summary |
| "what's on my plate?" | Lists all tasks |
| "what's blocking Lilla?" | Shows tasks blocking Lilla |
| "mark IMCAS done" | Completes matching task |
| "what's due this week?" | Lists tasks due this week |
| "add task: X" | Adds task X to TASKS.md |
| "extract tasks from: [notes]" | Parses notes, outputs add commands |

---

## Examples

**Morning check-in:**
```
$ python3 scripts/standup.py

📋 Daily Standup — Tuesday, January 21

🎯 #1 Priority: Complete project proposal draft
   ↳ Blocking: Sarah (client review)

⏰ Due Today:
  • Complete project proposal draft
  • Schedule team sync

🔴 High Priority:
  • Review Q1 budget (due: Before Mar 15)
  • Draft blog post (due: ASAP)

✅ Recently Completed:
  • Set up shared calendar
  • Update team documentation
```

**Adding a task:**
```
$ python3 scripts/tasks.py add "Draft blog post" --priority high --due ASAP

✅ Added task: Draft blog post
```

**Extracting from meeting notes:**
```
$ python3 scripts/extract_tasks.py --from-text "Meeting: Sarah needs budget review, create project timeline"

# Extracted 2 task(s) from meeting notes
# Run these commands to add them:

tasks.py add "Budget review for Sarah" --priority high
tasks.py add "Create project timeline" --priority medium
```

---

## Integration Points

- **Telegram Journaling group:** Standup/review summaries posted automatically
- **Obsidian:** Daily standups logged to `01-Daily/YYYY-MM-DD.md`
- **MEMORY.md:** Patterns and recurring blockers promoted during weekly reviews
- **Cron:** Automated standups and reviews

---

## Troubleshooting

**"Tasks file not found"**
```bash
# Create from template
python3 scripts/init.py
```

**Tasks not showing up**
- Check TASKS.md exists at `~/clawd/memory/work/TASKS.md`
- Verify task format (checkboxes `- [ ]`, headers `## 🔴`)
- Run `tasks.py list` to debug

**Date parsing issues**
- Due dates support: `ASAP`, `YYYY-MM-DD`, `Before Mar 15`, `Before product launch`
- `check_due_date()` handles common formats

---

## Files

| File | Purpose |
|------|---------|
| `scripts/tasks.py` | Main CLI - list, add, done, blockers, archive |
| `scripts/standup.py` | Daily standup generator |
| `scripts/weekly_review.py` | Weekly review generator |
| `scripts/extract_tasks.py` | Extract tasks from meeting notes |
| `scripts/utils.py` | Shared utilities (DRY) |
| `scripts/init.py` | Initialize new TASKS.md from template |
| `references/task-format.md` | Task format specification |
| `assets/templates/TASKS.md` | Template for new task files |

## [Additional Markdown]

### README.md

# Task Tracker Skill for Clawdbot

Personal task management with daily standups and weekly reviews.

## Features

- 📋 **Task Management:** Create, list, complete, and archive tasks
- 📊 **Daily Standup:** See today's priorities, blockers, and recent completions
- 📅 **Weekly Review:** Summarize progress and plan the week ahead
- 🏷️ **Priority Levels:** High (🔴), Medium (🟡), Low/Delegated (🟢)
- ⏰ **Due Dates:** Track deadlines and filter by due date
- 🚧 **Blockers:** Identify tasks blocking team members
- 📱 **Telegram Integration:** Slash commands for quick access
- 🤖 **Automated Briefings:** Optional cron jobs for daily/weekly summaries

## Quick Start

```bash
# Daily standup
python3 ~/clawd/skills/task-tracker/scripts/standup.py

# List all tasks
python3 ~/clawd/skills/task-tracker/scripts/tasks.py list

# Add a task
python3 ~/clawd/skills/task-tracker/scripts/tasks.py add "Task description" --priority high --due 2026-01-25

# Mark task done (fuzzy match)
python3 ~/clawd/skills/task-tracker/scripts/tasks.py done "task keyword"

# Weekly review
python3 ~/clawd/skills/task-tracker/scripts/weekly_review.py
```

## Installation

1. Clone to your Clawdbot skills directory:
   ```bash
   git clone https://github.com/kesslerio/task-tracker-clawdbot-skill.git \
       ~/clawd/skills/task-tracker
   ```

2. Create tasks file from template:
   ```bash
   cp ~/clawd/skills/task-tracker/assets/templates/TASKS.md \
       ~/clawd/memory/work/TASKS.md
   ```

3. (Optional) Set up Telegram slash commands - see [TELEGRAM.md](TELEGRAM.md)

## Task File Format

Tasks are stored in `~/clawd/memory/work/TASKS.md` using this format:

```markdown
## 🔴 High Priority (This Week)

- [ ] **Task title** — Brief description
  - Owner: martin
  - Due: 2026-01-29
  - Status: Todo
  - Blocks: teammate (reason)
```

### Priority Levels
- **🔴 High:** Blocking others, critical deadline, revenue impact
- **🟡 Medium:** Important but not urgent
- **🟢 Low/Delegated:** Monitoring, no deadline pressure

### Statuses
- `Todo` → `In Progress` → `Done`
- `Blocked` (waiting on external)
- `Waiting` (delegated, monitoring)

## Commands

### Daily Standup
```bash
python3 scripts/standup.py
```

Output:
- 🎯 #1 Priority
- ⏰ Due today
- 🔴 High priority tasks
- ✅ Recently completed

### Weekly Review
```bash
python3 scripts/weekly_review.py
```

Output:
- Last week's completions
- Tasks pushed to this week
- This week's priorities
- Automatically archives done tasks

### Task Operations

**List tasks:**
```bash
python3 scripts/tasks.py list                          # All tasks
python3 scripts/tasks.py list --priority high          # High priority only
python3 scripts/tasks.py list --status done            # Completed tasks
python3 scripts/tasks.py list --due today              # Due today
python3 scripts/tasks.py list --due this-week          # Due this week
python3 scripts/tasks.py list --owner martin           # My tasks
python3 scripts/tasks.py list --completed-since 24h    # Done last 24h
python3 scripts/tasks.py list --completed-since 7d     # Done last week
```

**Add task:**
```bash
python3 scripts/tasks.py add "Task description" \
  --priority high \
  --due 2026-01-29 \
  --owner martin \
  --blocks "teammate"
```

**Complete task:**
```bash
python3 scripts/tasks.py done "task keyword"
```

Uses fuzzy matching - just type a few words from the task title.

**Show blockers:**
```bash
python3 scripts/tasks.py blockers                # All blockers
python3 scripts/tasks.py blockers --person lilla # Blocking specific person
```

**Archive completed tasks:**
```bash
python3 scripts/tasks.py archive
```

Moves done tasks to `ARCHIVE-YYYY-QN.md` and clears the Done section.

## Telegram Slash Commands

Optional integration for Telegram users. See [TELEGRAM.md](TELEGRAM.md) for setup.

**Commands:**
- `/daily` - Daily standup
- `/weekly` - Weekly priorities
- `/done24h` - Completed last 24 hours
- `/done7d` - Completed last 7 days

## Cron Jobs (Optional)

Set up automated standups and reviews:

```bash
# Daily standup (8:30 AM PT, weekdays)
clawdbot cron add \
  --name "Daily Standup" \
  --schedule "30 8 * * 1-5" \
  --timezone "America/Los_Angeles" \
  --command "python3 ~/clawd/skills/task-tracker/scripts/standup.py"

# Weekly review (9:00 AM PT, Mondays)
clawdbot cron add \
  --name "Weekly Review" \
  --schedule "0 9 * * 1" \
  --timezone "America/Los_Angeles" \
  --command "python3 ~/clawd/skills/task-tracker/scripts/weekly_review.py"
```

## Workflow

1. **Morning:** Daily standup surfaces #1 priority
2. **Throughout day:** Update status as work progresses
3. **After meetings:** Extract tasks with `extract_tasks.py`
4. **End of week:** Weekly review archives done, plans next week

## Files

```
task-tracker/
├── README.md              # This file
├── SKILL.md               # Clawdbot skill documentation
├── TELEGRAM.md            # Telegram integration guide
├── scripts/
│   ├── tasks.py           # Task CRUD operations
│   ├── standup.py         # Daily standup generator
│   ├── weekly_review.py   # Weekly review + archiving
│   ├── extract_tasks.py   # Extract tasks from notes
│   ├── telegram-commands.sh # Telegram slash command wrapper
│   └── init.py            # Initialize tasks file
├── assets/
│   └── templates/
│       └── TASKS.md       # Task file template
└── references/
    └── task-format.md     # Task format specification
```

## Integration with Clawdbot

The agent automatically:
- Recognizes task-related questions ("What's my #1 priority?")
- Runs standup when asked ("daily standup")
- Updates tasks when you say "mark X done"
- Filters tasks by criteria ("show high priority tasks due this week")

## Dependencies

- Python 3.10+
- Clawdbot (for cron/messaging integration)

## License

Apache 2.0 - See [LICENSE](LICENSE) file for details.

## Related Skills

- **[finance-news](https://github.com/kesslerio/finance-news-clawdbot-skill):** AI-powered market briefings with multi-source aggregation (WSJ, Barron's, CNBC), portfolio tracking, and automated WhatsApp delivery in German/English
- **[oura-analytics](https://github.com/kesslerio/clawdbot-oura-skill):** Sleep and health tracking
- **[session-logs](https://github.com/kesslerio/clawdbot-session-logs-skill):** Search conversation history
- **[task-tracker](https://github.com/kesslerio/task-tracker-clawdbot-skill):** This skill

### TELEGRAM.md

# Telegram Integration

This skill supports Telegram slash commands for quick access to task management features.

## Setup

Add these custom commands to your Clawdbot config (`~/.clawdbot/clawdbot.json`):

```json5
{
  channels: {
    telegram: {
      customCommands: [
        {"command": "daily", "description": "Daily standup (priorities, blockers)"},
        {"command": "weekly", "description": "Weekly priorities"},
        {"command": "done24h", "description": "Done in last 24 hours"},
        {"command": "done7d", "description": "Done in last 7 days"}
      ]
    }
  }
}
```

## Agent Recognition

Add this to your `AGENTS.md` to handle slash command invocation:

```markdown
### Slash Command Recognition

When user sends these commands (with or without leading `/`), invoke the task-tracker scripts:

- `/daily` or "daily" → `python3 ~/clawd/skills/task-tracker/scripts/standup.py`
- `/weekly` or "weekly" → `python3 ~/clawd/skills/task-tracker/scripts/tasks.py list --priority high,medium`
- `/done24h` or "done24h" or "done last 24 hours" → Show completed tasks from last 24 hours
- `/done7d` or "done7d" or "done last week" → Show completed tasks from last 7 days

Alternative: `bash ~/clawd/skills/task-tracker/scripts/telegram-commands.sh {daily|weekly|done24h|done7d}`
```

## Available Commands

| Command | Description | Direct Script |
|---------|-------------|---------------|
| `/daily` | Daily standup with priorities, blockers, recent completions | `standup.py` |
| `/weekly` | List high and medium priority tasks for the week | `tasks.py list --priority high,medium` |
| `/done24h` | Show tasks completed in the last 24 hours | `tasks.py list --status done` (filtered) |
| `/done7d` | Show tasks completed in the last 7 days | `tasks.py list --status done` (filtered) |

## Wrapper Script

The `scripts/telegram-commands.sh` wrapper provides a simple interface for all commands:

```bash
# From the skill directory
bash scripts/telegram-commands.sh daily
bash scripts/telegram-commands.sh weekly
bash scripts/telegram-commands.sh done24h
bash scripts/telegram-commands.sh done7d
```

Or create a symlink in your `~/clawd/scripts/` directory:

```bash
ln -s ~/clawd/skills/task-tracker/scripts/telegram-commands.sh ~/clawd/scripts/task-shortcuts.sh
```

## Usage

Once configured, users can:

1. **Use slash commands** in Telegram: `/daily`, `/weekly`, etc.
2. **Type natural language**: "daily standup", "show weekly priorities"
3. **Call the wrapper directly**: `bash telegram-commands.sh daily`

The agent automatically recognizes these patterns and invokes the appropriate script.

## Restart Required

After updating your config, restart Clawdbot:

```bash
clawdbot daemon restart
# or via the gateway tool
# gateway call restart --params '{"reason": "Added Telegram slash commands"}'
```

The new commands will appear in Telegram's bot menu (tap `/` to see them).

### assets/templates/TASKS.md

# Work Tasks

> **Owner:** [Your Name]
> **Last Updated:** YYYY-MM-DD
> **Weekly Review:** Mondays, morning

---

## 🔴 High Priority (This Week)

### Blocking Others

_Tasks that are blocking teammates_
- [ ] **Complete project proposal** — Due Friday
  - Blocks: Sarah (client review)

### Critical Deadlines

_Tasks with hard deadlines_
- [ ] **Submit grant application** — Due: Before Mar 1
- [ ] **Draft quarterly report** — Due: Before Mar 5

### Revenue Impact

_Tasks affecting sales or revenue_
- [ ] **Finalize pricing tier** — Blocks Q2 launch

---

## 🟡 Medium Priority (This Week)

### Reviews & Feedback

_Reviews, approvals, feedback loops_
- [ ] **Review team budget** — From Q1 planning
- [ ] **Approve vendor contract** — Legal review complete

---

## 🟢 Delegated / Waiting

_Tasks owned by others, monitoring only_
- [ ] **Website redesign** — Assigned to design team
- [ ] **Security audit** — External team working on it

---

## 📅 Upcoming

### This Week

- [ ] **Team all-hands meeting** — Friday 2pm

### Next Week

- [ ] **Client presentation prep** — Scheduled for Mar 10

---

## ✅ Done (Week of YYYY-MM-DD)

_Move completed items here during daily standup_
- [x] **Set up shared calendar** — Completed Jan 15
- [x] **Update documentation** — Completed Jan 18

---

## 📝 Notes

_Context, meeting links, reference material_

---

## Example Task Format

```markdown
- [ ] **Task title** — Brief description
  - Owner: yourname
  - Due: YYYY-MM-DD or "Before [event]"
  - Blocks: Teammate (reason)
  - Location: https://link.to/relevant/doc
```

### references/task-format.md

# Task Format Specification

## Basic Format

```markdown
- [ ] **Task title** — Brief description
  - Owner: martin
  - Due: 2026-01-29
  - Status: Todo
  - Blocks: lilla (podcast outreach)
  - Location: https://example.com
```

## Fields

| Field | Required | Description |
|-------|----------|-------------|
| title | Yes | Brief, actionable (verb + noun) |
| description | No | Additional context after `—` |
| Owner | No | Person responsible (default: martin) |
| Due | No | ASAP, YYYY-MM-DD, or "Before [event]" |
| Status | No | Todo, In Progress, Blocked, Waiting, Done |
| Blocks | No | Who/what is blocked + reason |
| Location | No | URL or file path |

## Checkbox States

- `[ ]` — Open task
- `[x]` — Completed task

## Priority Sections

| Section | Emoji | Criteria |
|---------|-------|----------|
| High Priority | 🔴 | Blocking others, critical deadline, revenue impact |
| Medium Priority | 🟡 | Important but not urgent, reviews/feedback |
| Delegated/Waiting | 🟢 | Someone else owns, monitoring only |
| Upcoming | 📅 | Future deadlines, scheduled events |
| Done | ✅ | Completed (pending archive) |

## Status Definitions

| Status | Description |
|--------|-------------|
| Todo | Not started |
| In Progress | Actively working |
| Blocked | Waiting on external dependency |
| Waiting | Delegated, monitoring for completion |
| Done | Completed |

## Due Date Formats

- `ASAP` — Do immediately
- `2026-01-29` — Specific date
- `Before Jan 29` — Deadline tied to event
- `Before IMCAS` — Named deadline
- `This week` — Current week
- `Next Monday` — Relative date

## Examples

### High Priority (Blocking)
```markdown
- [ ] **Set up Apollo.io access for Lilla** — Restore account for email finding
  - Owner: Martin
  - Due: ASAP
  - Status: Todo
  - Blocks: Lilla (podcast outreach sequence)
```

### High Priority (Deadline)
```markdown
- [ ] **Create IMCAS lead capture form** — Signup form + ActiveCampaign sequence
  - Owner: Martin
  - Due: Before Jan 29
  - Status: Todo
  - Location: https://bysha.pe/imcas
```

### Medium Priority (Review)
```markdown
- [ ] **Review Q1 promo designs** — Identify which need carousel versions
  - Owner: Martin
  - Status: Todo
  - Location: https://dropbox.com/...
```

### Delegated
```markdown
- [ ] **JGO release form signature** — Lilla following up
  - Owner: Lilla
  - Status: Waiting
```

### Completed
```markdown
- [x] **Ship IMCAS materials to France** — Completed Friday
  - Owner: Martin
  - Status: Done
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kesslerio",
  "slug": "task-tracker",
  "displayName": "Task Tracker",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1768972833518,
    "commit": "https://github.com/clawdbot/skills/commit/9746049adaff4c308163fe80e37ec12cb0a4cc05"
  },
  "history": []
}
```

### scripts/extract_tasks.py

```python
#!/usr/bin/env python3
"""
Task Extractor - Extract action items from meeting notes.

This script can:
1. Extract tasks using regex patterns (fast, local)
2. Output tasks.py add commands (executable)
3. Generate LLM prompts (for complex extraction)
"""

import argparse
import re
import sys
from pathlib import Path


# Regex patterns for common meeting note formats
TASK_PATTERNS = [
    # Markdown checkbox: "- [ ] Task" or "- [x] Task"
    (r'-\s*\[\s*\]\s*(.+?)$', 'medium'),
    # TODO marker: "TODO: Task" or "- TODO: Task"
    (r'(?:^-?\s*)?TODO:\s*(.+?)$', 'medium'),
    # Action marker: "Action: Task" or "- Action: Task"
    (r'(?:^-?\s*)?Action:\s*(.+?)$', 'medium'),
    # Assignee pattern: "@person: Task" or "- @person: Task"
    (r'@(\w+):\s*(.+?)$', 'medium'),
    # "Task:" prefix: "Task: Task description"
    (r'(?:^-?\s*)?Task:\s*(.+?)$', 'medium'),
    # Numbered list items that look like tasks (verb + noun)
    (r'^\d+[.)]\s*([A-Z][a-z]+(?:\s+[a-z]+)*\s+(?:to|for|on|complete|finish|review|create|add|set up|post|analyze|update)\b.+)', 'medium'),
]


def extract_tasks_local(text: str) -> list[dict]:
    """Extract tasks using regex patterns (fast, local)."""
    tasks = []
    lines = text.split('\n')
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        for pattern, default_priority in TASK_PATTERNS:
            match = re.search(pattern, line, re.IGNORECASE)
            if match:
                title = match.group(1).strip()
                # Clean up the title
                title = re.sub(r'^\-\s*', '', title)  # Remove leading dash
                title = title.strip('.,;:')
                
                if len(title) < 5:  # Skip very short matches
                    continue
                
                tasks.append({
                    'title': title,
                    'priority': default_priority,
                    'owner': 'martin',
                    'due': None,
                    'blocks': None,
                })
                break  # Only match first pattern per line
    
    return tasks


def format_task_command(task: dict) -> str:
    """Format a task as a tasks.py add command."""
    parts = [f'tasks.py add "{task["title"]}"']
    
    if task.get('priority') and task['priority'] != 'medium':
        parts.append(f'--priority {task["priority"]}')
    
    if task.get('owner') and task['owner'] != 'martin':
        parts.append(f'--owner {task["owner"]}')
    
    if task.get('due'):
        parts.append(f'--due "{task["due"]}"')
    
    if task.get('blocks'):
        parts.append(f'--blocks "{task["blocks"]}"')
    
    return ' '.join(parts)


def extract_prompt(text: str) -> str:
    """Generate a prompt for LLM to extract tasks (for complex notes)."""
    return f"""Extract action items from these meeting notes and format each as a task.

For each task, determine:
- title: Brief, actionable title (verb + noun)
- priority: high (blocking/deadline/revenue), medium (important), low (nice-to-have)
- due: Date if mentioned, ASAP if urgent, or leave blank
- owner: Person responsible (default: martin)
- blocks: Who/what is blocked if this isn't done

Meeting Notes:
---
{text}
---

Output each task as a command:
```
tasks.py add "Task title" --priority high --due YYYY-MM-DD --blocks "person (reason)"
```

Only output the commands, one per line. No explanations."""


def main():
    parser = argparse.ArgumentParser(
        description='Extract action items from meeting notes. Outputs tasks.py add commands.'
    )
    parser.add_argument('--from-text', help='Meeting notes text')
    parser.add_argument('--from-file', type=Path, help='File containing meeting notes')
    parser.add_argument(
        '--llm', action='store_true',
        help='Use LLM prompt instead of local regex extraction'
    )
    
    args = parser.parse_args()
    
    if args.from_file:
        if not args.from_file.exists():
            print(f"Error: File not found: {args.from_file}", file=sys.stderr)
            sys.exit(1)
        text = args.from_file.read_text()
    elif args.from_text:
        text = args.from_text
    else:
        parser.print_help()
        print("\nError: Provide --from-text or --from-file", file=sys.stderr)
        sys.exit(1)
    
    if args.llm:
        # Output LLM prompt
        print(extract_prompt(text))
        print("\n---")
        print("NOTE: This output is meant for LLM processing.")
        print("The LLM should parse meeting notes and call tasks.py add for each task.")
    else:
        # Local extraction using regex
        tasks = extract_tasks_local(text)
        
        if not tasks:
            print("No tasks found using local extraction.")
            print("Try --llm flag for LLM-based extraction.")
            sys.exit(0)
        
        print(f"# Extracted {len(tasks)} task(s) from meeting notes")
        print("# Run these commands to add them:\n")
        
        for i, task in enumerate(tasks, 1):
            cmd = format_task_command(task)
            print(cmd)


if __name__ == '__main__':
    main()
```

### scripts/init.py

```python
#!/usr/bin/env python3
"""
Initialize Task Tracker - Create TASKS.md from template.
"""

import sys
from pathlib import Path

SKILL_DIR = Path(__file__).parent.parent
TEMPLATE_FILE = SKILL_DIR / "assets" / "templates" / "TASKS.md"
TARGET_FILE = Path.home() / "clawd" / "memory" / "work" / "TASKS.md"


def init():
    """Create TASKS.md from template."""
    if TARGET_FILE.exists():
        print(f"\n⚠️ Tasks file already exists: {TARGET_FILE}")
        print("Delete it first if you want to recreate from template.\n")
        sys.exit(1)
    
    if not TEMPLATE_FILE.exists():
        print(f"\n❌ Template not found: {TEMPLATE_FILE}")
        sys.exit(1)
    
    # Ensure directory exists
    TARGET_FILE.parent.mkdir(parents=True, exist_ok=True)
    
    # Copy template
    content = TEMPLATE_FILE.read_text()
    TARGET_FILE.write_text(content)
    
    print(f"\n✅ Created tasks file: {TARGET_FILE}\n")
    print("Next steps:")
    print("  python3 scripts/tasks.py list\n")


if __name__ == '__main__':
    init()
```

### scripts/standup.py

```python
#!/usr/bin/env python3
"""
Daily Standup Generator - Creates a concise summary of today's priorities.
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

from utils import load_tasks, check_due_date


def generate_standup(date_str: str = None, json_output: bool = False) -> str | dict:
    """Generate daily standup summary.
    
    Args:
        date_str: Optional date string (YYYY-MM-DD) for standup
        json_output: If True, return dict instead of markdown
    
    Returns:
        String summary (default) or dict if json_output=True
    """
    _, tasks_data = load_tasks()
    
    today = datetime.now()
    if date_str:
        try:
            standup_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            standup_date = today.date()
    else:
        standup_date = today.date()
    
    date_display = standup_date.strftime("%A, %B %d")
    
    # Build output
    output = {
        'date': str(standup_date),
        'date_display': date_display,
        'priority': None,
        'due_today': [],
        'blocking': [],
        'high_priority': [],
        'completed': [],
        'upcoming': [],
    }
    
    # #1 Priority (blocking tasks first, then high priority)
    if tasks_data['blocking']:
        output['priority'] = tasks_data['blocking'][0]
    elif tasks_data['high_priority']:
        output['priority'] = tasks_data['high_priority'][0]
    
    # Due today
    output['due_today'] = tasks_data['due_today']
    
    # Blocking others
    output['blocking'] = tasks_data['blocking']
    
    # Other high priority
    output['high_priority'] = [t for t in tasks_data['high_priority'] 
                               if t not in tasks_data['blocking']]
    
    # Completed
    output['completed'] = tasks_data['done']
    
    # Upcoming
    output['upcoming'] = tasks_data['upcoming']
    
    if json_output:
        return output
    
    # Format as markdown
    lines = [f"📋 **Daily Standup — {date_display}**\n"]
    
    if output['priority']:
        priority = output['priority']
        lines.append(f"🎯 **#1 Priority:** {priority['title']}")
        if priority.get('blocks'):
            lines.append(f"   ↳ Blocking: {priority['blocks']}")
        lines.append("")
    
    if output['due_today']:
        lines.append("⏰ **Due Today:**")
        for t in output['due_today'][:5]:
            lines.append(f"  • {t['title']}")
        lines.append("")
    
    if output['blocking']:
        lines.append("🚧 **Blocking Others:**")
        for t in output['blocking'][:3]:
            lines.append(f"  • {t['title']} → {t.get('blocks', '?')}")
        lines.append("")
    
    if output['high_priority']:
        lines.append("🔴 **High Priority:**")
        for t in output['high_priority'][:3]:
            lines.append(f"  • {t['title']}")
        lines.append("")
    
    if output['completed']:
        lines.append(f"✅ **Recently Completed:** {len(output['completed'])} items")
        for t in output['completed'][:3]:
            lines.append(f"  • {t['title']}")
        lines.append("")
    
    if output['upcoming']:
        lines.append("📅 **Upcoming:**")
        for t in output['upcoming'][:3]:
            due_str = f" ({t['due']})" if t.get('due') else ""
            lines.append(f"  • {t['title']}{due_str}")
    
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description='Generate daily standup summary')
    parser.add_argument('--date', help='Date for standup (YYYY-MM-DD)')
    parser.add_argument('--json', action='store_true', help='Output as JSON')
    
    args = parser.parse_args()
    
    result = generate_standup(date_str=args.date, json_output=args.json)
    
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(result)


if __name__ == '__main__':
    main()
```

### scripts/tasks.py

```python
#!/usr/bin/env python3
"""
Task Tracker CLI - CRUD operations for work tasks.
"""

import argparse
import sys
from datetime import datetime, timedelta
from pathlib import Path

from utils import (
    TASKS_FILE,
    ARCHIVE_DIR,
    get_current_quarter,
    parse_tasks,
    load_tasks,
    check_due_date,
)


def list_tasks(args):
    """List tasks with optional filters."""
    _, tasks_data = load_tasks()
    tasks = tasks_data['all']
    
    # Apply filters
    filtered = tasks
    
    if args.priority:
        priority_map = {
            'high': 'high_priority',
            'medium': 'medium_priority',
            'low': 'delegated',
        }
        target_key = priority_map.get(args.priority.lower())
        if target_key:
            filtered = tasks_data.get(target_key, [])
    
    if args.status:
        # Normalize status: replace hyphens with spaces for comparison
        # Handle both "in-progress" (CLI) and "In Progress" (stored)
        normalized_status = args.status.lower().replace('-', ' ')
        filtered = [t for t in filtered if t.get('status', '').lower().replace('-', ' ') == normalized_status]
    
    if args.due:
        filtered = [t for t in filtered if check_due_date(t.get('due', ''), args.due)]
    
    # Output
    if not filtered:
        print("No tasks found matching criteria.")
        return
    
    print(f"\n📋 Tasks ({len(filtered)} items)\n")
    
    current_section = None
    for task in filtered:
        section = task.get('section')
        if section != current_section:
            section_names = {
                '🔴': 'High Priority',
                '🟡': 'Medium Priority',
                '🟢': 'Delegated',
                '📅': 'Upcoming',
                '✅': 'Done',
            }
            current_section = section
            print(f"### {section_names.get(section, section or 'Uncategorized')}\n")
        
        checkbox = '✅' if task['done'] else '⬜'
        due_str = f" (due: {task['due']})" if task.get('due') else ''
        blocks_str = f" [blocks: {task['blocks']}]" if task.get('blocks') else ''
        
        print(f"{checkbox} **{task['title']}**{due_str}{blocks_str}")
        if task.get('description'):
            print(f"   {task['description']}")


def add_task(args):
    """Add a new task."""
    # Import here to avoid circular dependency
    from utils import TASKS_FILE
    
    content = TASKS_FILE.read_text()
    
    # Build task entry
    priority_section = {
        'high': '🔴 High Priority',
        'medium': '🟡 Medium Priority',
        'low': '🟢 Delegated / Waiting',
    }.get(args.priority, '🟡 Medium Priority')
    
    task_lines = [f'- [ ] **{args.title}**']
    if args.owner and args.owner != 'martin':
        task_lines.append(f'  - Owner: {args.owner}')
    if args.due:
        task_lines.append(f'  - Due: {args.due}')
    if args.blocks:
        task_lines.append(f'  - Blocks: {args.blocks}')
    
    task_entry = '\n'.join(task_lines)
    
    # Find section and insert
    import re
    section_pattern = rf'(## {re.escape(priority_section)}.*?\n)(.*?)(\n## |\n---|\Z)'
    match = re.search(section_pattern, content, re.DOTALL)
    
    if match:
        insert_content = match.group(2).rstrip() + '\n\n' + task_entry + '\n'
        new_content = content[:match.start(2)] + insert_content + content[match.end(2):]
        TASKS_FILE.write_text(new_content)
        print(f"✅ Added task: {args.title}")
    else:
        print(f"⚠️ Section '{priority_section}' not found. Add manually.")


def done_task(args):
    """Mark a task as done using fuzzy matching."""
    from utils import TASKS_FILE
    
    content = TASKS_FILE.read_text()
    tasks_data = parse_tasks(content)
    tasks = tasks_data['all']
    
    query = args.query.lower()
    matches = [t for t in tasks if query in t['title'].lower() and not t['done']]
    
    if not matches:
        print(f"No matching task found for: {args.query}")
        return
    
    if len(matches) > 1:
        print(f"Multiple matches found:")
        for i, t in enumerate(matches, 1):
            print(f"  {i}. {t['title']}")
        print("\nBe more specific.")
        return
    
    task = matches[0]
    
    # Update in content
    old_line = task['raw_lines'][0]
    new_line = old_line.replace('- [ ]', '- [x]')
    
    new_content = content.replace(old_line, new_line)
    TASKS_FILE.write_text(new_content)
    print(f"✅ Completed: {task['title']}")


def show_blockers(args):
    """Show tasks that are blocking others."""
    _, tasks_data = load_tasks()
    blockers = tasks_data['blocking']
    
    if args.person:
        blockers = [t for t in blockers if args.person.lower() in t['blocks'].lower()]
    
    if not blockers:
        print("No blocking tasks found.")
        return
    
    print(f"\n🚧 Blocking Tasks ({len(blockers)} items)\n")
    
    for task in blockers:
        print(f"⬜ **{task['title']}**")
        print(f"   Blocks: {task['blocks']}")
        if task.get('due'):
            print(f"   Due: {task['due']}")
        print()


def archive_done(args):
    """Archive completed tasks to quarterly file."""
    from utils import TASKS_FILE, ARCHIVE_DIR, get_current_quarter
    
    content = TASKS_FILE.read_text()
    tasks_data = parse_tasks(content)
    done_tasks = tasks_data['done']
    
    if not done_tasks:
        print("No completed tasks to archive.")
        return
    
    # Create archive entry
    quarter = get_current_quarter()
    archive_file = ARCHIVE_DIR / f"ARCHIVE-{quarter}.md"
    
    archive_entry = f"\n## Archived {datetime.now().strftime('%Y-%m-%d')}\n\n"
    for task in done_tasks:
        archive_entry += f"- ✅ **{task['title']}**\n"
    
    # Append to archive
    if archive_file.exists():
        archive_content = archive_file.read_text()
    else:
        archive_content = f"# Task Archive - {quarter}\n"
    
    archive_content += archive_entry
    archive_file.write_text(archive_content)
    
    # Remove from done section in TASKS.md
    import re
    done_section_pattern = r'(## ✅ Done.*?\n\n).*?(\n## |\n---|\Z)'
    new_content = re.sub(
        done_section_pattern,
        r'\1_Move completed items here during daily standup_\n\n\2',
        content,
        flags=re.DOTALL
    )
    
    TASKS_FILE.write_text(new_content)
    print(f"✅ Archived {len(done_tasks)} tasks to {archive_file.name}")


def main():
    parser = argparse.ArgumentParser(description='Task Tracker CLI')
    subparsers = parser.add_subparsers(dest='command', required=True)
    
    # List command
    list_parser = subparsers.add_parser('list', help='List tasks')
    list_parser.add_argument('--priority', choices=['high', 'medium', 'low'])
    list_parser.add_argument('--status', choices=['todo', 'in-progress', 'blocked', 'waiting', 'done'])
    list_parser.add_argument('--due', choices=['today', 'this-week', 'overdue'])
    list_parser.set_defaults(func=list_tasks)
    
    # Add command
    add_parser = subparsers.add_parser('add', help='Add a task')
    add_parser.add_argument('title', help='Task title')
    add_parser.add_argument('--priority', default='medium', choices=['high', 'medium', 'low'])
    add_parser.add_argument('--due', help='Due date (YYYY-MM-DD or description)')
    add_parser.add_argument('--owner', default='martin')
    add_parser.add_argument('--blocks', help='Who/what this blocks')
    add_parser.set_defaults(func=add_task)
    
    # Done command
    done_parser = subparsers.add_parser('done', help='Mark task as done')
    done_parser.add_argument('query', help='Task title (fuzzy match)')
    done_parser.set_defaults(func=done_task)
    
    # Blockers command
    blockers_parser = subparsers.add_parser('blockers', help='Show blocking tasks')
    blockers_parser.add_argument('--person', help='Filter by person being blocked')
    blockers_parser.set_defaults(func=show_blockers)
    
    # Archive command
    archive_parser = subparsers.add_parser('archive', help='Archive completed tasks')
    archive_parser.set_defaults(func=archive_done)
    
    args = parser.parse_args()
    args.func(args)


if __name__ == '__main__':
    main()
```

### scripts/telegram-commands.sh

```shell
#!/usr/bin/env bash
# Telegram slash command wrapper for task-tracker skill
# Usage: telegram-commands.sh {daily|weekly|done24h|done7d}

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

case "$1" in
  daily)
    python3 "$SCRIPT_DIR/standup.py"
    ;;
  weekly)
    # Show high priority tasks, then medium priority tasks
    echo "📋 Weekly Priorities"
    echo ""
    echo "### High Priority"
    python3 "$SCRIPT_DIR/tasks.py" list --priority high --status todo
    echo ""
    echo "### Medium Priority"
    python3 "$SCRIPT_DIR/tasks.py" list --priority medium --status todo
    ;;
  done24h)
    # Show completed tasks from last 24 hours
    python3 "$SCRIPT_DIR/tasks.py" list --status done --completed-since 24h
    ;;
  done7d)
    # Show completed tasks from last 7 days
    python3 "$SCRIPT_DIR/tasks.py" list --status done --completed-since 7d
    ;;
  *)
    echo "Usage: $0 {daily|weekly|done24h|done7d}"
    exit 1
    ;;
esac
```

### scripts/utils.py

```python
#!/usr/bin/env python3
"""
Shared utilities for task tracker scripts.
"""

import re
from datetime import datetime, timedelta
from pathlib import Path

TASKS_FILE = Path.home() / "clawd" / "memory" / "work" / "TASKS.md"
ARCHIVE_DIR = Path.home() / "clawd" / "memory" / "work"


def get_current_quarter() -> str:
    """Return current quarter string like '2026-Q1'."""
    now = datetime.now()
    quarter = (now.month - 1) // 3 + 1
    return f"{now.year}-Q{quarter}"


def parse_tasks(content: str) -> dict:
    """Parse TASKS.md content into categorized task lists.
    
    Returns dict with keys:
    - high_priority: list of high priority tasks
    - medium_priority: list of medium priority tasks
    - delegated: list of delegated/waiting tasks
    - done: list of completed tasks
    - upcoming: list of upcoming tasks
    - blocking: list of tasks that block others
    - due_today: list of tasks due today or ASAP
    - all: list of all tasks
    """
    result = {
        'high_priority': [],
        'medium_priority': [],
        'delegated': [],
        'done': [],
        'upcoming': [],
        'blocking': [],
        'due_today': [],
        'all': [],
    }
    
    current_section = None
    current_task = None
    today = datetime.now().date()
    
    for line in content.split('\n'):
        # Detect section headers
        if line.startswith('## '):
            section_match = re.match(r'## ([🔴🟡🟢📅✅]) (.+)', line)
            if section_match:
                current_section = section_match.group(1)
            continue
        
        # Detect task line
        task_match = re.match(r'^- \[([ x])\] \*\*(.+?)\*\*(.*)$', line)
        if task_match:
            done = task_match.group(1) == 'x'
            title = task_match.group(2).strip()
            rest = task_match.group(3).strip()
            description = rest.lstrip('—').lstrip('-').strip() if rest else ''
            
            current_task = {
                'title': title,
                'description': description,
                'done': done,
                'section': current_section,
                'due': None,
                'blocks': None,
            }
            
            result['all'].append(current_task)
            
            # Categorize by section
            if done:
                result['done'].append(current_task)
            elif current_section == '🔴':
                result['high_priority'].append(current_task)
            elif current_section == '🟡':
                result['medium_priority'].append(current_task)
            elif current_section == '🟢':
                result['delegated'].append(current_task)
            elif current_section == '📅':
                result['upcoming'].append(current_task)
            
            continue
        
        # Detect task metadata
        if current_task and line.strip().startswith('-'):
            meta_line = line.strip()[1:].strip()
            
            if meta_line.lower().startswith('due:'):
                due_str = meta_line.split(':', 1)[1].strip()
                current_task['due'] = due_str
                
                # Check if due today or ASAP (only if not done)
                if not done:
                    if due_str.lower() in ['asap', 'immediately', 'today']:
                        result['due_today'].append(current_task)
                    else:
                        # Parse date
                        date_str = due_str
                        if due_str.lower().startswith('before '):
                            date_str = due_str[7:].strip()
                        
                        for fmt in ['%Y-%m-%d', '%B %d', '%b %d']:
                            try:
                                due_date = datetime.strptime(date_str, fmt).date()
                                if due_date.year == 1900:
                                    due_date = due_date.replace(year=today.year)
                                if due_date <= today:
                                    result['due_today'].append(current_task)
                                break
                            except ValueError:
                                continue
            
            elif meta_line.lower().startswith('blocks:'):
                blocks = meta_line.split(':', 1)[1].strip()
                current_task['blocks'] = blocks
                if not done and current_task not in result['blocking']:
                    result['blocking'].append(current_task)
    
    return result


def load_tasks() -> tuple[str, dict]:
    """Load and parse tasks from file."""
    if not TASKS_FILE.exists():
        print(f"\n❌ Tasks file not found: {TASKS_FILE}\n", file=sys.stderr)
        print("To create a new tasks file, run:")
        print(f"  python3 scripts/init.py\n")
        sys.exit(1)
    
    content = TASKS_FILE.read_text()
    tasks = parse_tasks(content)
    return content, tasks


def check_due_date(due: str, check_type: str = 'today') -> bool:
    """Check if a due date matches the given type.
    
    Args:
        due: Due date string
        check_type: 'today', 'this-week', or 'overdue'
    
    Returns:
        True if the due date matches the check type
    """
    if not due or due.lower() in ['asap', 'immediately']:
        return check_type == 'today'
    
    today = datetime.now().date()
    week_end = today + timedelta(days=(6 - today.weekday()))
    
    # Strip "Before" prefix if present
    date_str = due
    if due.lower().startswith('before '):
        date_str = due[7:].strip()
    
    # Try to parse date with various formats
    for fmt in ['%Y-%m-%d', '%B %d', '%b %d']:
        try:
            due_date = datetime.strptime(date_str, fmt).date()
            if due_date.year == 1900:
                due_date = due_date.replace(year=today.year)
            
            if check_type == 'today':
                return due_date <= today
            elif check_type == 'this-week':
                return due_date <= week_end
            elif check_type == 'overdue':
                return due_date < today
        except ValueError:
            continue
    
    # Non-parseable date (e.g., "Before IMCAS") - treat as future
    return False
```

### scripts/weekly_review.py

```python
#!/usr/bin/env python3
"""
Weekly Review Generator - Summarizes last week and plans this week.
"""

import argparse
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

from utils import (
    TASKS_FILE,
    ARCHIVE_DIR,
    get_current_quarter,
    parse_tasks,
    load_tasks,
)


def archive_done_tasks(content: str, done_tasks: list) -> str:
    """Archive done tasks and return updated content."""
    if not done_tasks:
        return content
    
    # Create archive entry
    quarter = get_current_quarter()
    archive_file = ARCHIVE_DIR / f"ARCHIVE-{quarter}.md"
    
    archive_entry = f"\n## Week of {datetime.now().strftime('%Y-%m-%d')}\n\n"
    for task in done_tasks:
        archive_entry += f"- ✅ **{task['title']}**\n"
    
    # Append to archive
    if archive_file.exists():
        archive_content = archive_file.read_text()
    else:
        archive_content = f"# Task Archive - {quarter}\n"
    
    archive_content += archive_entry
    archive_file.write_text(archive_content)
    
    # Clear done section in original content
    done_section_pattern = r'(## ✅ Done.*?\n\n).*?(\n## |\n---|\Z)'
    new_content = re.sub(
        done_section_pattern,
        r'\1_Move completed items here during daily standup_\n\n\2',
        content,
        flags=re.DOTALL
    )
    
    return new_content


def generate_weekly_review(archive: bool = False) -> str:
    """Generate weekly review summary."""
    _, tasks_data = load_tasks()
    
    today = datetime.now()
    week_start = today - timedelta(days=today.weekday())
    week_end = week_start + timedelta(days=6)
    
    lines = [f"📊 **Weekly Review — Week of {week_start.strftime('%B %d')}**\n"]
    
    # Completed last week
    done_count = len(tasks_data['done'])
    lines.append(f"✅ **Completed:** {done_count} items")
    if tasks_data['done']:
        for t in tasks_data['done'][:5]:
            lines.append(f"  • {t['title']}")
        if done_count > 5:
            lines.append(f"  • ... and {done_count - 5} more")
    lines.append("")
    
    # What got pushed (high priority items still open)
    open_high = [t for t in tasks_data['high_priority'] if not t['done']]
    if open_high:
        lines.append(f"⏳ **Still Open (High Priority):** {len(open_high)} items")
        for t in open_high[:5]:
            due_str = f" (due: {t['due']})" if t.get('due') else ""
            lines.append(f"  • {t['title']}{due_str}")
        lines.append("")
    
    # Blockers
    blockers = [t for t in tasks_data['blocking'] if not t['done']]
    if blockers:
        lines.append(f"🚧 **Blocking Others:** {len(blockers)} items")
        for t in blockers[:3]:
            lines.append(f"  • {t['title']} → {t['blocks']}")
        lines.append("")
    
    # This week's priorities
    lines.append("🎯 **This Week's Priorities:**")
    priorities = tasks_data['high_priority'][:5]
    for i, t in enumerate(priorities, 1):
        due_str = f" (due: {t['due']})" if t.get('due') else ""
        lines.append(f"  {i}. {t['title']}{due_str}")
    lines.append("")
    
    # Upcoming deadlines
    if tasks_data['upcoming']:
        lines.append("📅 **Upcoming Deadlines:**")
        for t in tasks_data['upcoming'][:5]:
            due_str = f" — {t['due']}" if t.get('due') else ""
            lines.append(f"  • {t['title']}{due_str}")
    
    # Archive if requested
    if archive and tasks_data['done']:
        content = TASKS_FILE.read_text()
        new_content = archive_done_tasks(content, tasks_data['done'])
        TASKS_FILE.write_text(new_content)
        lines.append(f"\n📦 Archived {done_count} completed tasks.")
    
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description='Generate weekly review summary')
    parser.add_argument('--week', help='Week to review (YYYY-WNN)')
    parser.add_argument('--archive', action='store_true', help='Archive completed tasks')
    
    args = parser.parse_args()
    
    print(generate_weekly_review(archive=args.archive))


if __name__ == '__main__':
    main()
```

