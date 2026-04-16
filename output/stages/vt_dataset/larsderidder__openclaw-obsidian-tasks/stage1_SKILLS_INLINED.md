---
name: obsidian-tasks
description: Set up and manage an Obsidian task board with Kanban + Dataview. Creates a Tasks/Board.md pipeline (Backlog/Todo/In Progress/Review/Done), per-task notes with YAML frontmatter (status/priority/category/due), and dashboards via Dataview queries. Use for task tracking, moving cards between columns, keeping board + frontmatter in sync, and linking tasks to supporting notes/research.
---

# obsidian-tasks

Task management in Obsidian vaults using Kanban boards, Dataview dashboards, and structured task notes.

## Setup

Run the setup script to initialize a task board in an Obsidian vault:

```bash
python3 scripts/setup.py <vault-path> [--folder <name>] [--columns <col1,col2,...>]
```

- `vault-path`: Path to the Obsidian vault root
- `--folder`: Subfolder to create (default: `Tasks`)
- `--columns`: Kanban columns (default: `Backlog,Todo,In Progress,Review,Done`)

This creates:
- `<folder>/Board.md` - Kanban board (requires Kanban community plugin)
- `<folder>/Dashboard.md` - Dataview dashboard (requires Dataview community plugin)

Tell the user to install **Kanban** and **Dataview** community plugins if not already installed.

## Task Note Format

Each task is a separate markdown file with YAML frontmatter:

```markdown
---
status: todo
priority: P1
category: revenue
created: 2026-02-03
due: 2026-02-07
---

# Task Title

Description and notes here.

## References
- [[linked-document|Display Name]]

## Status
- [x] Step completed
- [ ] Step pending
```

### Frontmatter Fields

| Field | Values | Required |
|-------|--------|----------|
| status | backlog, todo, in-progress, review, done | yes |
| priority | P1, P2, P3 | yes |
| category | free text (revenue, content, research, setup, project) | yes |
| created | YYYY-MM-DD | yes |
| due | YYYY-MM-DD | no |
| parked_until | YYYY-MM-DD | no |

### Priority Labels on Board

Use emoji prefixes on the Kanban board for visual priority:
- 🔴 P1 (urgent)
- 🟡 P2 (normal)
- 🟢 P3 (backlog/parked)

## Managing Tasks

### Create a Task

1. Create a markdown file in the tasks folder with frontmatter
2. Add a card to Board.md in the appropriate column:
```
- [ ] [[Task Name]] 🔴 P1 @{2026-02-07}
```

### Move a Task

1. Update `status` in the task note's frontmatter
2. Move the card line in Board.md to the target column

### Complete a Task

1. Set `status: done` in frontmatter
2. Move to Done column and mark checkbox:
```
- [x] [[Task Name]] ✅ 2026-02-03
```

### Always update both Board.md AND the task note frontmatter to keep them in sync.

## Linking Documents

Use Obsidian `[[wikilinks]]` to connect tasks to supporting documents:

```markdown
## References
- [[2026-02-03-research-report|Research Report]]
- [[meeting-notes-jan|Meeting Notes]]
```

Store referenced documents in a sibling folder (e.g., `Research/` next to `Tasks/`).

## Dashboard Queries

The setup script creates a Dataview dashboard. Core queries:

**Tasks by priority:**
```dataview
TABLE status, category, due
FROM "<tasks-folder>"
WHERE priority = "P1" AND status != "done"
SORT due ASC
```

**Overdue tasks:**
```dataview
TABLE priority, category
FROM "<tasks-folder>"
WHERE due AND due < date(today) AND status != "done"
SORT due ASC
```

**Recently completed:**
```dataview
TABLE category
FROM "<tasks-folder>"
WHERE status = "done"
SORT file.mtime DESC
LIMIT 10
```

## [Additional Markdown]

### README.md

# openclaw-obsidian-tasks

An [OpenClaw](https://openclaw.ai) skill for managing tasks in [Obsidian](https://obsidian.md) vaults using Kanban boards and Dataview dashboards.

## What it does

- Sets up a Kanban board your AI agent can manage
- Creates Dataview dashboards for task overview
- Structured task notes with frontmatter (status, priority, category, dates)
- Agent instructions for creating, moving, and completing tasks
- Supports `[[wikilinks]]` to connect tasks to documents and research

## Requirements

- An Obsidian vault on disk
- [Kanban](https://github.com/mgmeyers/obsidian-kanban) community plugin (for board view)
- [Dataview](https://github.com/blacksmithgu/obsidian-dataview) community plugin (for dashboards)

## Install

### Via ClawHub

```bash
npx clawhub@latest install openclaw-obsidian-tasks
```

## Publish (maintainers)

Login once:

```bash
npx -y clawhub@latest login
```

Publish a new version:

```bash
./scripts/publish_clawhub.sh 0.1.0 "Initial release: Obsidian task board (Kanban + Dataview) setup + workflows."
```

### Manual

Copy the `SKILL.md` and `scripts/` folder to `~/.openclaw/skills/obsidian-tasks/` or your workspace `skills/` folder.

## Setup

Ask your agent to set up a task board, or run the setup script directly:

```bash
python3 scripts/setup.py /path/to/vault --folder Tasks
```

Options:
- `--folder` - subfolder name (default: `Tasks`)
- `--columns` - comma-separated columns (default: `Backlog,Todo,In Progress,Review,Done`)

Then install the Kanban and Dataview plugins in Obsidian (Settings > Community Plugins > Browse).

## Task format

Each task is a markdown file with YAML frontmatter:

```markdown
---
status: todo
priority: P1
category: revenue
created: 2026-02-03
due: 2026-02-07
---

# Apply to VNG Realisatie

Details, notes, and references here.

## References
- [[research-doc|Research Report]]
```

The Kanban board (`Board.md`) uses priority emoji for visual scanning:
- 🔴 P1 (urgent)
- 🟡 P2 (normal)
- 🟢 P3 (backlog)

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "larsderidder",
  "slug": "openclaw-obsidian-tasks",
  "displayName": "Obsidian Tasks",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1770128042666,
    "commit": "https://github.com/clawdbot/skills/commit/aeca9a7035339c8769f5a4934f0f4767cb16a41b"
  },
  "history": []
}
```

### scripts/publish_clawhub.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Publish this skill to ClawHub.
#
# Prereq (once):
#   npx -y clawhub@latest login
#
# Then run:
#   ./scripts/publish_clawhub.sh 0.1.0 "Initial release: Obsidian task board (Kanban + Dataview) setup + workflows."

VERSION=${1:?"Usage: $0 <version> [changelog]"}
CHANGELOG=${2:-"Update"}

REPO_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)

SITE_URL=${CLAWHUB_SITE:-"https://clawhub.ai"}
REGISTRY_URL=${CLAWHUB_REGISTRY:-"https://auth.clawdhub.com"}

TAGS=${CLAWHUB_TAGS:-"latest,obsidian,kanban,dataview,tasks,productivity"}

npx -y clawhub@latest \
  --site "$SITE_URL" \
  --registry "$REGISTRY_URL" \
  publish "$REPO_DIR" \
    --slug openclaw-obsidian-tasks \
    --name "Obsidian Tasks" \
    --version "$VERSION" \
    --tags "$TAGS" \
    --changelog "$CHANGELOG"
```

### scripts/setup.py

```python
#!/usr/bin/env python3
"""
Set up an Obsidian task board with Kanban and Dataview support.

Usage:
    python3 setup.py <vault-path> [--folder Tasks] [--columns Backlog,Todo,In Progress,Review,Done]
"""

import argparse
import os
import sys


def create_board(folder_path: str, columns: list[str]) -> str:
    """Generate Kanban board markdown."""
    lines = [
        "---\n",
        "\n",
        "kanban-plugin: basic\n",
        "\n",
        "---\n",
        "\n",
    ]
    for col in columns:
        lines.append(f"## {col}\n\n\n")

    lines.append('\n%% kanban:settings\n')
    lines.append('```\n')
    lines.append('{"kanban-plugin":"basic","lane-width":272,"show-checkboxes":true}\n')
    lines.append('```\n')
    lines.append('%%\n')

    return "".join(lines)


def create_dashboard(tasks_folder: str) -> str:
    """Generate Dataview dashboard markdown."""
    return f"""# Task Dashboard

## 🔴 Urgent (P1)
```dataview
TABLE status, category, due
FROM "{tasks_folder}"
WHERE priority = "P1" AND status != "done"
SORT due ASC
```

## 🟡 Pipeline (P2)
```dataview
TABLE status, category
FROM "{tasks_folder}"
WHERE priority = "P2" AND status != "done"
SORT status ASC
```

## 🟢 Long Game (P3)
```dataview
TABLE status, category, parked_until as "Parked Until"
FROM "{tasks_folder}"
WHERE priority = "P3" AND status != "done"
SORT status ASC
```

## ⏰ Overdue
```dataview
TABLE priority, category, due
FROM "{tasks_folder}"
WHERE due AND due < date(today) AND status != "done"
SORT due ASC
```

## ✅ Recently Completed
```dataview
TABLE category
FROM "{tasks_folder}"
WHERE status = "done"
SORT file.mtime DESC
LIMIT 10
```
"""


def main():
    parser = argparse.ArgumentParser(description="Set up Obsidian task board")
    parser.add_argument("vault_path", help="Path to Obsidian vault root")
    parser.add_argument("--folder", default="Tasks", help="Subfolder name (default: Tasks)")
    parser.add_argument(
        "--columns",
        default="Backlog,Todo,In Progress,Review,Done",
        help="Comma-separated Kanban columns",
    )
    args = parser.parse_args()

    vault = os.path.expanduser(args.vault_path)
    if not os.path.isdir(vault):
        print(f"Error: vault path '{vault}' does not exist", file=sys.stderr)
        sys.exit(1)

    folder_path = os.path.join(vault, args.folder)
    os.makedirs(folder_path, exist_ok=True)

    columns = [c.strip() for c in args.columns.split(",")]

    # Relative path from vault root for Dataview queries
    tasks_folder = args.folder

    # Create Board.md
    board_path = os.path.join(folder_path, "Board.md")
    if os.path.exists(board_path):
        print(f"Board already exists: {board_path}")
    else:
        with open(board_path, "w") as f:
            f.write(create_board(folder_path, columns))
        print(f"Created: {board_path}")

    # Create Dashboard.md
    dashboard_path = os.path.join(folder_path, "Dashboard.md")
    if os.path.exists(dashboard_path):
        print(f"Dashboard already exists: {dashboard_path}")
    else:
        with open(dashboard_path, "w") as f:
            f.write(create_dashboard(tasks_folder))
        print(f"Created: {dashboard_path}")

    print(f"\nTask board ready at: {folder_path}")
    print("\nRequired Obsidian plugins:")
    print("  - Kanban (for Board.md)")
    print("  - Dataview (for Dashboard.md)")
    print("\nInstall via: Settings > Community Plugins > Browse")


if __name__ == "__main__":
    main()
```

