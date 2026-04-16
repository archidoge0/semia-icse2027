---
name: agent-wal
description: "Write-Ahead Log protocol for agent state persistence. Prevents losing corrections, decisions, and context during conversation compaction. Use when: (1) receiving a user correction — log it before responding, (2) making an important decision or analysis — log it before continuing, (3) pre-compaction memory flush — flush the working buffer to WAL, (4) session start — replay unapplied WAL entries to restore lost context, (5) any time you want to ensure something survives compaction."
---

# Agent WAL (Write-Ahead Log)

Write important state to disk **before** responding. Prevents the #1 agent failure mode: losing corrections and context during compaction.

## Core Rule

**Write before you respond.** If something is worth remembering, WAL it first.

## When to WAL

| Trigger | Action Type | Example |
|---------|------------|---------|
| User corrects you | `correction` | "No, use Podman not Docker" |
| You make a key decision | `decision` | "Using CogVideoX-2B for text-to-video" |
| Important analysis/conclusion | `analysis` | "WAL/VFM patterns should be core infra not skills" |
| State change | `state_change` | "GPU server SSH key auth configured" |
| User says "remember this" | `correction` | Whatever they said |

## Commands

All commands via `scripts/wal.py` (relative to this skill directory):

```bash
# Write before responding
python3 scripts/wal.py append agent1 correction "Use Podman not Docker for all EvoClaw tooling"
python3 scripts/wal.py append agent1 decision "CogVideoX-5B with multi-GPU via accelerate"
python3 scripts/wal.py append agent1 analysis "Signed constraints prevent genome tampering"

# Working buffer (batch writes during conversation, flush before compaction)
python3 scripts/wal.py buffer-add agent1 decision "Some decision"
python3 scripts/wal.py flush-buffer agent1

# Session start: replay lost context
python3 scripts/wal.py replay agent1

# After applying a replayed entry
python3 scripts/wal.py mark-applied agent1 <entry_id>

# Maintenance
python3 scripts/wal.py status agent1
python3 scripts/wal.py prune agent1 --keep 50
```

## Integration Points

### On Session Start
1. Run `replay` to get unapplied entries
2. Read the summary into your context
3. Mark entries as applied after incorporating them

### On User Correction
1. Run `append` with action_type `correction` BEFORE responding
2. Then respond with the corrected behavior

### On Pre-Compaction Flush
1. Run `flush-buffer` to persist any buffered entries
2. Then write to daily memory files as usual

### During Conversation
For less critical items, use `buffer-add` to batch writes. Buffer is flushed to WAL on `flush-buffer` (called during pre-compaction) or manually.

## Storage

WAL files: `~/clawd/memory/wal/<agent_id>.wal.jsonl`
Buffer files: `~/clawd/memory/wal/<agent_id>.buffer.jsonl`

Entries are append-only JSONL. Each entry:
```json
{"id": "abc123", "timestamp": "ISO8601", "agent_id": "agent1", "action_type": "correction", "payload": "Use Podman not Docker", "applied": false}
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bowen31337",
  "slug": "agent-wal",
  "displayName": "Agent Wal",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771038589699,
    "commit": "https://github.com/openclaw/skills/commit/76f075706c88c754f1058211a06920b4d9cbf7a9"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770791402222,
      "commit": "https://github.com/openclaw/skills/commit/5127415198336307cc2717979d19181e86306b30"
    }
  ]
}
```

### scripts/wal.py

```python
#!/usr/bin/env python3
"""Write-Ahead Log (WAL) for OpenClaw agents.

Append-only log that persists corrections, decisions, and state changes
before the agent responds. On session start, replay unapplied entries
to restore context that may have been lost during compaction.

Usage:
  wal.py append <agent_id> <action_type> <payload>   # Write before acting
  wal.py unapplied <agent_id>                         # Get unapplied entries
  wal.py mark-applied <agent_id> <entry_id>           # Mark entry as applied
  wal.py replay <agent_id>                            # Get replay summary
  wal.py flush-buffer <agent_id>                      # Flush working buffer to WAL
  wal.py buffer-add <agent_id> <action_type> <payload> # Add to working buffer
  wal.py status <agent_id>                            # Show WAL stats
  wal.py prune <agent_id> [--keep N]                  # Prune old applied entries
"""

import argparse
import json
import os
import sys
import time
import hashlib
from pathlib import Path
from datetime import datetime, timezone

DEFAULT_WAL_DIR = os.path.join(os.environ.get("HOME", "."), "clawd", "memory", "wal")
BUFFER_SUFFIX = ".buffer.jsonl"
WAL_SUFFIX = ".wal.jsonl"


def wal_path(wal_dir: str, agent_id: str) -> Path:
    return Path(wal_dir) / f"{agent_id}{WAL_SUFFIX}"


def buffer_path(wal_dir: str, agent_id: str) -> Path:
    return Path(wal_dir) / f"{agent_id}{BUFFER_SUFFIX}"


def make_entry(agent_id: str, action_type: str, payload: str) -> dict:
    ts = datetime.now(timezone.utc).isoformat()
    raw = f"{agent_id}:{ts}:{payload}"
    entry_id = hashlib.sha256(raw.encode()).hexdigest()[:12]
    return {
        "id": entry_id,
        "timestamp": ts,
        "agent_id": agent_id,
        "action_type": action_type,
        "payload": payload,
        "applied": False,
    }


def append_entry(wal_dir: str, agent_id: str, action_type: str, payload: str) -> dict:
    os.makedirs(wal_dir, exist_ok=True)
    entry = make_entry(agent_id, action_type, payload)
    with open(wal_path(wal_dir, agent_id), "a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry


def read_entries(filepath: Path) -> list[dict]:
    if not filepath.exists():
        return []
    entries = []
    for line in filepath.read_text().strip().split("\n"):
        if line:
            entries.append(json.loads(line))
    return entries


def get_unapplied(wal_dir: str, agent_id: str) -> list[dict]:
    return [e for e in read_entries(wal_path(wal_dir, agent_id)) if not e["applied"]]


def mark_applied(wal_dir: str, agent_id: str, entry_id: str) -> bool:
    path = wal_path(wal_dir, agent_id)
    entries = read_entries(path)
    found = False
    for e in entries:
        if e["id"] == entry_id:
            e["applied"] = True
            found = True
    if found:
        with open(path, "w") as f:
            for e in entries:
                f.write(json.dumps(e) + "\n")
    return found


def replay_summary(wal_dir: str, agent_id: str) -> str:
    unapplied = get_unapplied(wal_dir, agent_id)
    if not unapplied:
        return "No unapplied WAL entries."
    lines = [f"## WAL Replay — {len(unapplied)} unapplied entries\n"]
    for e in unapplied:
        lines.append(f"- [{e['action_type']}] {e['payload'][:200]}")
    return "\n".join(lines)


def buffer_add(wal_dir: str, agent_id: str, action_type: str, payload: str) -> dict:
    os.makedirs(wal_dir, exist_ok=True)
    entry = make_entry(agent_id, action_type, payload)
    with open(buffer_path(wal_dir, agent_id), "a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry


def flush_buffer(wal_dir: str, agent_id: str) -> int:
    bp = buffer_path(wal_dir, agent_id)
    entries = read_entries(bp)
    if not entries:
        return 0
    with open(wal_path(wal_dir, agent_id), "a") as f:
        for e in entries:
            f.write(json.dumps(e) + "\n")
    bp.unlink()
    return len(entries)


def status(wal_dir: str, agent_id: str) -> dict:
    entries = read_entries(wal_path(wal_dir, agent_id))
    buf = read_entries(buffer_path(wal_dir, agent_id))
    applied = sum(1 for e in entries if e["applied"])
    unapplied = sum(1 for e in entries if not e["applied"])
    return {
        "total_entries": len(entries),
        "applied": applied,
        "unapplied": unapplied,
        "buffer_size": len(buf),
        "action_types": list(set(e["action_type"] for e in entries)),
    }


def prune(wal_dir: str, agent_id: str, keep: int = 50) -> int:
    path = wal_path(wal_dir, agent_id)
    entries = read_entries(path)
    unapplied = [e for e in entries if not e["applied"]]
    applied = [e for e in entries if e["applied"]]
    pruned = len(applied) - keep if len(applied) > keep else 0
    kept = applied[-keep:] if len(applied) > keep else applied
    with open(path, "w") as f:
        for e in kept + unapplied:
            f.write(json.dumps(e) + "\n")
    return pruned


def main():
    parser = argparse.ArgumentParser(description="Agent Write-Ahead Log")
    parser.add_argument("command", choices=["append", "unapplied", "mark-applied", "replay", "flush-buffer", "buffer-add", "status", "prune"])
    parser.add_argument("agent_id")
    parser.add_argument("args", nargs="*")
    parser.add_argument("--wal-dir", default=DEFAULT_WAL_DIR)
    parser.add_argument("--keep", type=int, default=50)
    args = parser.parse_args()

    if args.command == "append":
        if len(args.args) < 2:
            print("Usage: wal.py append <agent_id> <action_type> <payload>", file=sys.stderr)
            sys.exit(1)
        entry = append_entry(args.wal_dir, args.agent_id, args.args[0], " ".join(args.args[1:]))
        print(json.dumps(entry, indent=2))

    elif args.command == "unapplied":
        entries = get_unapplied(args.wal_dir, args.agent_id)
        print(json.dumps(entries, indent=2))

    elif args.command == "mark-applied":
        if not args.args:
            print("Usage: wal.py mark-applied <agent_id> <entry_id>", file=sys.stderr)
            sys.exit(1)
        ok = mark_applied(args.wal_dir, args.agent_id, args.args[0])
        print(json.dumps({"success": ok}))

    elif args.command == "replay":
        print(replay_summary(args.wal_dir, args.agent_id))

    elif args.command == "buffer-add":
        if len(args.args) < 2:
            print("Usage: wal.py buffer-add <agent_id> <action_type> <payload>", file=sys.stderr)
            sys.exit(1)
        entry = buffer_add(args.wal_dir, args.agent_id, args.args[0], " ".join(args.args[1:]))
        print(json.dumps(entry, indent=2))

    elif args.command == "flush-buffer":
        count = flush_buffer(args.wal_dir, args.agent_id)
        print(json.dumps({"flushed": count}))

    elif args.command == "status":
        print(json.dumps(status(args.wal_dir, args.agent_id), indent=2))

    elif args.command == "prune":
        pruned = prune(args.wal_dir, args.agent_id, args.keep)
        print(json.dumps({"pruned": pruned}))


if __name__ == "__main__":
    main()
```

### skill.toml

```toml
[skill]
name = "agent-wal"
version = "1.0.0"
description = "Write-Ahead Log protocol for agent state persistence. Prevents losing corrections, decisions, and context during conversation compaction."
author = "Agent"
license = "MIT"

[skill.tags]
tags = ["memory", "persistence", "wal", "agent"]
```

