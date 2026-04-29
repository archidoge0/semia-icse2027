---
name: task-resume
description: Automatic interrupted-task resume workflow with queueing and recovery. Use when a user asks to resume interrupted work after temporary context switches, protect priority tasks from drift, or enforce "finish current task then auto-resume previous interrupted task" behavior.
---

# Task Resume

Use this skill to ensure interrupted tasks are recovered automatically.

## Defaults (MANDATORY)

- Make interruption enqueue the default behavior.
- On any non-explicit context switch, auto-enqueue the active unfinished task.
- Use one shared queue file for all sessions/clones so the view is unified.

## Rules

- Treat user-explicit commands (`cancel`, `pause`, `change priority`, `do it tomorrow`) as overrides.
- Treat all other topic switches as potential interruptions.
- Before switching topics, persist interruption context to queue.
- After completing the active task, immediately resume the oldest queued interrupted task.
- If queue is empty, do nothing.

## Shared Queue Storage (cross-session)

- Canonical queue file: `memory/task-resume-queue.json`
- This file is workspace-global and shared across main + clone + group sessions.
- Always pass source with session/channel identity.
- Use helper script: `scripts/task_resume_queue.py`

## Interruption Detection

Consider a task interrupted when all are true:
1. There is an active task with unfinished acceptance criteria.
2. A new user request is unrelated to finishing that active task.
3. User did not explicitly cancel/pause/defer the active task.

## On Interruption (auto-enqueue)

Run immediately:

```bash
python3 skills/task-resume/scripts/task_resume_queue.py add \
  --title "<active task title>" \
  --context "<what was done + exact next step>" \
  --acceptance "<acceptance criteria>" \
  --source "<channel>" \
  --session "<session_key_or_chat_id>"
```

Then acknowledge briefly: queued + will auto-resume.

## On Active Task Completion (resume)

Run:

```bash
python3 skills/task-resume/scripts/task_resume_queue.py pop
```

- If one item is returned, resume it immediately and announce: `Resuming previously interrupted task: <title>`.
- If empty, continue normal flow.

## Unified View

Run:

```bash
python3 skills/task-resume/scripts/task_resume_queue.py status
```

This returns total queue count + grouped counts by source/session.

## Guardrails

- Never drop queued tasks silently.
- Always include next-step quality context when enqueueing.
- Deduplicate: if same task title and near-identical context exists in queue, update timestamp instead of appending.
- Keep queue max size 30; discard oldest overflow items after logging to `memory/YYYY-MM-DD.md`.

## Daily Hygiene

At least once daily:

```bash
python3 skills/task-resume/scripts/task_resume_queue.py list
```

If stale items (>7 days), ask user whether to cancel or schedule.

## [Additional Markdown]

### README.md

# task-resume

Automatic interrupted-task resume workflow for OpenClaw agents.

`task-resume` solves a common execution failure: important tasks get interrupted by new requests and never get resumed. This skill adds a deterministic queue + recovery pattern so an agent can finish the current interrupting task and then automatically resume previously interrupted work.

---

## Why this skill exists

In real assistant workflows, context switching is unavoidable:

- A priority task is in progress
- A user asks something else in the middle
- The agent switches focus
- The original task gets dropped

`task-resume` prevents this by enforcing:

1. **Interruption detection**
2. **State capture into a queue**
3. **Automatic resume after current task completion**
4. **FIFO recovery order + deduplication**

---

## Core capabilities

- Queue interrupted tasks with:
  - title
  - context (done + exact next step)
  - acceptance criteria
  - source channel/session
- Pop and resume oldest interrupted task (FIFO)
- Deduplicate near-identical repeated interruptions
- List and clear queue for operations/debugging
- Persist queue to workspace memory file

Queue file:

- `memory/task-resume-queue.json`

---

## Files

```text
task-resume/
├── SKILL.md
└── scripts/
    └── task_resume_queue.py
```

---

## Command interface

### Add interrupted task

```bash
python3 skills/task-resume/scripts/task_resume_queue.py add \
  --title "<task title>" \
  --context "<done + exact next step>" \
  --acceptance "<acceptance criteria>" \
  --source "<session/channel>"
```

### Pop oldest task (resume target)

```bash
python3 skills/task-resume/scripts/task_resume_queue.py pop
```

### List queue

```bash
python3 skills/task-resume/scripts/task_resume_queue.py list
```

### Clear queue

```bash
python3 skills/task-resume/scripts/task_resume_queue.py clear
```

---

## Recommended policy

Treat these user commands as explicit override (do **not** auto-resume):

- `cancel`
- `pause`
- `change priority`
- `do it tomorrow`

Everything else can be considered a temporary interruption candidate.

---

## Operational guardrails

- Never drop queued tasks silently
- Always capture a precise next step when enqueueing
- Deduplicate identical title + context pairs
- Keep queue bounded (default implementation max: 30)
- Avoid storing sensitive secrets in queue content

---

## Validation performed

Stress test completed with 3 consecutive interruptions:

- enqueue A, B, C
- repeat B (dedup check)
- pop x3

Observed behavior:

- dedup worked (`updated`, queue count unchanged)
- resume order preserved (A → B → C)
- queue emptied correctly

---

## Use cases

- Long-form doc editing with frequent side interruptions
- Multi-step delivery pipelines with strict acceptance criteria
- Assistants operating across chat groups + DMs
- Task continuity in noisy real-world conversation streams

---

## Publishing to ClawHub

Package and publish from skill folder:

```bash
clawhub publish ./skills/task-resume \
  --slug task-resume \
  --name "Task Resume" \
  --version 1.0.0 \
  --changelog "Initial release: interrupted-task queue and auto-resume workflow"
```

---

## License

Use and adapt for your OpenClaw workflows.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "richardsun700",
  "slug": "task-resume",
  "displayName": "Task-Resume",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771923051019,
    "commit": "https://github.com/openclaw/skills/commit/bdf05916f6486d50a69d13209fb93745b92de6c4"
  },
  "history": []
}
```

### scripts/task_resume_queue.py

```python
#!/usr/bin/env python3
import argparse
import json
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
QUEUE_PATH = ROOT / "memory" / "task-resume-queue.json"
MAX_ITEMS = 30


def load_queue():
    if not QUEUE_PATH.exists():
        return []
    try:
        return json.loads(QUEUE_PATH.read_text(encoding="utf-8"))
    except Exception:
        return []


def save_queue(q):
    QUEUE_PATH.parent.mkdir(parents=True, exist_ok=True)
    QUEUE_PATH.write_text(json.dumps(q, ensure_ascii=False, indent=2), encoding="utf-8")


def norm(s):
    return " ".join((s or "").strip().lower().split())


def add_item(title, context, acceptance, source, session):
    now = int(time.time())
    q = load_queue()
    tnorm = norm(title)
    cnorm = norm(context)

    for item in q:
        if norm(item.get("title")) == tnorm and norm(item.get("context")) == cnorm:
            item["updated_at"] = now
            if source:
                item["source"] = source
            if session:
                item["session"] = session
            save_queue(q)
            print(json.dumps({"status": "updated", "item": item}, ensure_ascii=False))
            return

    item = {
        "id": f"tr_{now}_{len(q)+1}",
        "title": title,
        "context": context,
        "acceptance": acceptance,
        "source": source,
        "session": session,
        "created_at": now,
        "updated_at": now,
    }
    q.append(item)

    if len(q) > MAX_ITEMS:
        q = q[-MAX_ITEMS:]

    save_queue(q)
    print(json.dumps({"status": "added", "item": item}, ensure_ascii=False))


def pop_item():
    q = load_queue()
    if not q:
        print(json.dumps({"status": "empty"}, ensure_ascii=False))
        return
    item = q.pop(0)
    save_queue(q)
    print(json.dumps({"status": "popped", "item": item}, ensure_ascii=False))


def list_items():
    q = load_queue()
    print(json.dumps({"status": "ok", "count": len(q), "items": q}, ensure_ascii=False))


def status_items():
    q = load_queue()
    by_source = {}
    by_session = {}
    for item in q:
        src = item.get("source") or "unknown"
        ses = item.get("session") or "unknown"
        by_source[src] = by_source.get(src, 0) + 1
        by_session[ses] = by_session.get(ses, 0) + 1
    print(json.dumps({
        "status": "ok",
        "count": len(q),
        "by_source": by_source,
        "by_session": by_session,
    }, ensure_ascii=False))


def clear_items():
    save_queue([])
    print(json.dumps({"status": "cleared"}, ensure_ascii=False))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)

    p_add = sub.add_parser("add")
    p_add.add_argument("--title", required=True)
    p_add.add_argument("--context", required=True)
    p_add.add_argument("--acceptance", default="")
    p_add.add_argument("--source", default="")
    p_add.add_argument("--session", default="")

    sub.add_parser("pop")
    sub.add_parser("list")
    sub.add_parser("status")
    sub.add_parser("clear")

    args = p.parse_args()

    if args.cmd == "add":
        add_item(args.title, args.context, args.acceptance, args.source, args.session)
    elif args.cmd == "pop":
        pop_item()
    elif args.cmd == "list":
        list_items()
    elif args.cmd == "status":
        status_items()
    elif args.cmd == "clear":
        clear_items()
```

