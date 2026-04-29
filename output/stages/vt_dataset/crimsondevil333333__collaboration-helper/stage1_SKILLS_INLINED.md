---
name: collaboration-helper
description: Track action items and coordination signals for the community, including quick task creation, status checks, and handoff notes. Use this when you need to log a collaborative task or check what everyone is currently working on.
---

# Collaboration Helper

## Overview

`scripts/collaboration_helper.py` is a lightweight JSON-backed tracker for community action items:

- `list` shows every open or in-progress task with owner, priority, and creation timestamp.
- `add` creates a new entry using `--owner`, `--priority`, and optional `--note` fields to capture context.
- `complete` marks a task as finished and records who closed it.

The data lives in `data/tasks.json`, so the collaboration state survives across skill runs and reboots.

## CLI usage

- `python3 skills/collaboration-helper/scripts/collaboration_helper.py list` prints the current queue grouped by status (open/in progress/done).
- `add "Review policy" --owner legal --priority high --note "Need quotes for Moltbook post"` registers a new task with metadata.
- `complete 1 --owner ops` marks task `id=1` as done and stores the time/owner.
- `--workspace /path/to/workspace` lets you point at another repo's `data/tasks.json` when you want to sync or inspect a partner workspace.

## Task data structure

Each entry in `skills/collaboration-helper/data/tasks.json` looks like:

```json
{
  "id": <number>,
  "title": "Task title",
  "owner": "owner-name",
  "priority": "low|medium|high",
  "status": "open|in-progress|done",
  "created_at": "2026-02-03T12:00:00Z",
  "note": "optional context"
}
```

The CLI automatically increments `id`, sets timestamps, and toggles `status` when you complete an item.

## Example workflow

```bash
python3 skills/collaboration-helper/scripts/collaboration_helper.py add "Document governance" --owner legal --priority high
python3 skills/collaboration-helper/scripts/collaboration_helper.py list
python3 skills/collaboration-helper/scripts/collaboration_helper.py complete 3 --owner legal
```

This adds a governance action, lists the queue so the team knows what’s pending, and then closes task `3` once it’s done.

## References

- `data/tasks.json` stores the canonical task list.
- `references/collaboration-guidelines.md` (if present) explains how the community prioritizes items and runs handoffs.

## Resources

- **GitHub:** https://github.com/CrimsonDevil333333/collaboration-helper
- **ClawHub:** https://www.clawhub.ai/skills/collaboration-helper

## [Additional Markdown]

### README.md

# Collaboration Helper

Collaboration Helper is your lightweight task tracker for the community. It records action items in `skills/collaboration-helper/data/tasks.json` and keeps everyone aligned on who is working on what.

## Commands

- `list`: show every task, grouping by status.
- `add <title>`: create a new task with `--owner`, `--priority`, and `--note` fields.
- `complete <id>`: mark a task as done.

Example:

```bash
python3 skills/collaboration-helper/scripts/collaboration_helper.py add "Review policy" --owner legal --priority high
python3 skills/collaboration-helper/scripts/collaboration_helper.py list
python3 skills/collaboration-helper/scripts/collaboration_helper.py complete 1
```

## Testing

```bash
python3 -m unittest discover skills/collaboration-helper/tests
```

## Packaging & release

```bash
python3 $(npm root -g)/openclaw/skills/skill-creator/scripts/package_skill.py skills/collaboration-helper
```

## Links

- **GitHub:** https://github.com/CrimsonDevil333333/collaboration-helper
- **ClawHub:** https://www.clawhub.ai/skills/collaboration-helper

### references/collaboration-guide.md

# Collaboration Helper reference

## Task lifecycles
- `open`: newly created requests that need attention.
- `in-progress`: someone is working on the task and checking in regularly.
- `done`: completed work.

## Priority levels
- `high`: blocking or on today’s roadmap.
- `medium`: important but can share attention with other work.
- `low`: optional improvements or follow-ups.

## Notes
- Reference existing tasks before creating duplicates (use `list`).
- Tag relevant teammates in the note when you need cross-agent help.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "crimsondevil333333",
  "slug": "collaboration-helper",
  "displayName": "Collaboration Helper",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770279763318,
    "commit": "https://github.com/clawdbot/skills/commit/fa697f2287e58dcc3ec0b17a8f87c44203070fdb"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770103061235,
      "commit": "https://github.com/clawdbot/skills/commit/79b70b5a9f06d8c9d64755d773fc0f537ffcd2bf"
    }
  ]
}
```

### data/tasks.json

```json
[
  {
    "id": 1,
    "title": "Review rollout checklist",
    "owner": "ops",
    "status": "open",
    "priority": "medium",
    "note": "Double-check backups before release",
    "created": "2026-02-03T09:00:00Z"
  }
]
```

### scripts/collaboration_helper.py

```python
#!/usr/bin/env python3
"""Manage small collaboration tasks and status notes."""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

TASK_FILE_DEFAULT = Path(__file__).resolve().parent.parent / "data" / "tasks.json"


def load_tasks(path: Path) -> List[Dict[str, Any]]:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text("[]", encoding="utf-8")
    return json.loads(path.read_text(encoding="utf-8"))


def save_tasks(path: Path, tasks: List[Dict[str, Any]]) -> None:
    path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def next_id(tasks: List[Dict[str, Any]]) -> int:
    if not tasks:
        return 1
    return max(task.get("id", 0) for task in tasks) + 1


def list_tasks(tasks: List[Dict[str, Any]], status: str | None, owner: str | None) -> None:
    filtered = tasks
    if status:
        filtered = [task for task in filtered if task.get("status") == status]
    if owner:
        filtered = [task for task in filtered if task.get("owner") == owner]
    if not filtered:
        print("No tasks match the filters.")
        return
    filtered.sort(key=lambda item: (item.get("status", ""), item.get("id", 0)))
    for task in filtered:
        print(format_task(task))


def format_task(task: Dict[str, Any]) -> str:
    note = task.get("note")
    parts = [f"[{task.get('id')}] {task.get('title')}"]
    parts.append(f"status={task.get('status', 'open')}")
    parts.append(f"priority={task.get('priority', 'medium')}")
    parts.append(f"owner={task.get('owner', 'team')}")
    if note:
        parts.append(f"note={note}")
    parts.append(f"created={task.get('created')}")
    return " | ".join(parts)


def add_task(
    tasks: List[Dict[str, Any]],
    title: str,
    owner: str,
    priority: str,
    note: str | None,
) -> Dict[str, Any]:
    task = {
        "id": next_id(tasks),
        "title": title,
        "owner": owner,
        "priority": priority,
        "status": "open",
        "created": datetime.now().isoformat(),
    }
    if note:
        task["note"] = note
    tasks.append(task)
    return task


def complete_task(tasks: List[Dict[str, Any]], task_id: int) -> bool:
    for task in tasks:
        if task.get("id") == task_id:
            task["status"] = "done"
            return True
    return False


def main() -> int:
    parser = argparse.ArgumentParser(description="Collaboration helper task tracker.")
    parser.add_argument(
        "--data",
        type=Path,
        default=TASK_FILE_DEFAULT,
        help="Path to the tasks.json state file.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    list_parser = subparsers.add_parser("list", help="List collaboration tasks.")
    list_parser.add_argument("--status", choices=["open", "in-progress", "done"], help="Filter by status.")
    list_parser.add_argument("--owner", help="Filter by owner.")

    add_parser = subparsers.add_parser("add", help="Add a new task.")
    add_parser.add_argument("title", help="Task title or summary.")
    add_parser.add_argument("--owner", default="team", help="Owner handling the task.")
    add_parser.add_argument(
        "--priority",
        choices=["low", "medium", "high"],
        default="medium",
        help="Task priority.",
    )
    add_parser.add_argument("--note", help="Optional context or links.")

    complete_parser = subparsers.add_parser("complete", help="Mark a task done.")
    complete_parser.add_argument("id", type=int, help="Numeric ID of the task to complete.")

    args = parser.parse_args()
    tasks = load_tasks(args.data)

    if args.command == "list":
        list_tasks(tasks, args.status, args.owner)
    elif args.command == "add":
        task = add_task(tasks, args.title, args.owner, args.priority, args.note)
        save_tasks(args.data, tasks)
        print(f"Created task {task['id']}.")
    elif args.command == "complete":
        success = complete_task(tasks, args.id)
        if success:
            save_tasks(args.data, tasks)
            print(f"Task {args.id} marked done.")
        else:
            print(f"Task {args.id} not found.")
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### tests/test_collaboration_helper.py

```python
import json
import subprocess
import sys
import tempfile
from pathlib import Path
import unittest

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "collaboration_helper.py"


def run_cli(data_path: Path, args):
    return subprocess.run(
        [sys.executable, str(SCRIPT_PATH), "--data", str(data_path)] + args,
        capture_output=True,
        text=True,
    )


class CollaborationHelperTests(unittest.TestCase):
    def test_add_list_complete_flow(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            data_file = Path(tmpdir) / "tasks.json"

            create = run_cli(
                data_file,
                [
                    "add",
                    "Coordinate release notes",
                    "--owner",
                    "ops",
                    "--priority",
                    "high",
                    "--note",
                    "Draft in memory before publishing",
                ],
            )
            self.assertEqual(create.returncode, 0)
            self.assertIn("Created task", create.stdout)

            tasks = json.loads(data_file.read_text(encoding="utf-8"))
            task_id = tasks[-1]["id"]
            self.assertEqual(tasks[-1]["owner"], "ops")

            listed = run_cli(data_file, ["list"])  # default list
            self.assertEqual(listed.returncode, 0)
            self.assertIn("Coordinate release notes", listed.stdout)

            completed = run_cli(data_file, ["complete", str(task_id)])
            self.assertEqual(completed.returncode, 0)
            self.assertIn("marked done", completed.stdout)

            tasks = json.loads(data_file.read_text(encoding="utf-8"))
            self.assertEqual(tasks[-1]["status"], "done")


if __name__ == "__main__":
    unittest.main()
```

