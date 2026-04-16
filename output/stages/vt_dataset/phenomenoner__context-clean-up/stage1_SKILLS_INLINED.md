---
name: context-clean-up
slug: context-clean-up
version: 1.0.4
license: MIT
description: |
  Use when: you suspect OpenClaw prompt context is bloating (slow replies, high cost, repeated transcript noise) and you want a ranked offender list + a reversible clean-up plan.
  Don’t use when: you want the assistant to apply fixes automatically, or you’re asking for unrelated troubleshooting.
  Output: an audit summary + 3–8 concrete fix steps + rollback notes (no automatic changes).
disable-model-invocation: true
allowed-tools:
  - read
  - exec
  - sessions_list
  - sessions_history
  - session_status
metadata: { "openclaw": { "emoji": "🧹", "requires": { "bins": ["python3"] } } }
---

# Context Clean Up (audit-only)

This skill is a **runbook** to identify *what is bloating your OpenClaw prompt context* and produce a **safe, reversible plan**.

**Important:** This skill is intentionally **audit-only**.
- It will **not** delete files, prune sessions, patch config, or modify cron jobs.
- If you ask for changes, it will propose an exact patch + rollback plan and wait for explicit approval.

## Quick start

- `/context-clean-up` → audit + actionable plan (no changes)

## Common offenders (what usually causes bloat)

Typical high-impact sources (roughly in descending frequency):

1) **Tool result dumps**
- Large `exec` output pasted back into chat
- Big `read` outputs (logs, JSON, lockfiles)
- Web fetches that inject long pages

2) **Automation transcript noise**
- Cron jobs that report “OK” every run
- Heartbeat outputs that are not strictly alert-only

3) **Bootstrap reinjection bloat**
- Overgrown `AGENTS.md` / `MEMORY.md` / `SOUL.md` / `USER.md`
- Large “runbooks” embedded directly in SKILL.md instead of `references/`

4) **Repeated summaries that never get trimmed**
- Summaries that accrete historical detail instead of staying restart-critical

## Negative examples (don’t run this skill)
- “Delete old sessions / prune logs / apply fixes now” → this skill is audit-only.
- “Change my OpenClaw config automatically” → must ask first.
- “Investigate a specific bug in app code” → use repo-specific debugging instead.

## Workflow (audit → plan)

### Step 0 — Determine scope

Find:
- **Workspace dir**: where your OpenClaw workspace / project files live
- **State dir**: where OpenClaw stores runtime state (sessions, memory, etc.)

The state dir is often:
- macOS/Linux: `~/.openclaw`
- Windows: `%USERPROFILE%\.openclaw`

…but it can differ per installation. The audit script supports overrides via `--state-dir` or `OPENCLAW_STATE_DIR`.

If you want a quick sanity check:

```text
# POSIX (macOS/Linux)
echo "WORKDIR=$PWD"; echo "HOME=$HOME"; ls -ld ~/.openclaw

# PowerShell (Windows)
Write-Host "WORKDIR=$PWD"; Write-Host "USERPROFILE=$env:USERPROFILE"; Get-Item "$env:USERPROFILE\.openclaw"
```

### Step 1 — Run the audit script

This script prints a short summary and can write a full JSON report.

```text
# Run the audit script shipped with this skill.
# From the skill folder, run:
python3 scripts/context_cleanup_audit.py --out context-cleanup-audit.json

# If your Python executable is not `python3` (common on Windows):
#   py -3 scripts/context_cleanup_audit.py --out context-cleanup-audit.json

# Optional overrides:
#   --workspace   (defaults to current directory)
#   --state-dir   (defaults to ~/.openclaw or OPENCLAW_STATE_DIR)
python3 scripts/context_cleanup_audit.py --workspace . --state-dir <PATH_TO_OPENCLAW_STATE> --out context-cleanup-audit.json
```

Interpretation cheatsheet:
- Huge `toolResult` entries (exec/read/web_fetch): **transcript bloat**
- Many `System:` / `Cron:` lines: **automation bloat**
- Large bootstrap docs (AGENTS/MEMORY/SOUL/USER): **reinjected rules bloat**

### Step 2 — Produce a fix plan (lowest-risk first)

Create a short plan with:
- Top offenders (largest transcript entries)
- Noisiest recurring jobs (cron/heartbeat)
- Quick wins (reversible)

Use these standard levers:

#### Lever A — Make no-op automation truly silent
Goal: maintenance loops should output exactly `NO_REPLY` unless there is an anomaly.

Pattern: update prompts so the last line forces:
- `Finally output ONLY: NO_REPLY`

#### Lever B — Keep notifications, avoid transcript injection
If you want alerts but want the *interactive* session lean:
- Send out-of-band (Telegram/Slack/etc.)
- Then output `NO_REPLY`

See: `references/out-of-band-delivery.md`

#### Lever C — Keep injected bootstrap files small
- Keep only restart-critical rules in `MEMORY.md`
- Move bulky notes into `references/*.md` or `memory/*.md`

### Step 3 — Verify

After you apply any changes:
- Confirm the next cron/heartbeat runs are silent on success.
- Watch context growth rate (it should flatten).

## Sample report skeleton (what “good output” looks like)

Use this structure when you report the audit (even if you do not write JSON):

```markdown
# Context Clean Up — Audit Report (No Changes)

## Executive Summary
- Symptoms observed:
- Primary bloat drivers:
- Recommended first action:

## Top Offenders
1) <offender> — <why it matters> — <quick fix>
2) <offender> — <why it matters> — <quick fix>

## Automation Noise (Cron/Heartbeat)
- Findings:
- Proposed changes (audit-only):
- Risk/rollback notes:

## Bootstrap Size
- Files contributing most:
- Recommendation:

## Plan (3–8 steps)
1) ...
2) ...

## Rollback Plan
- How to revert each step:

## Verification
- What to check after changes:
```

## References
- `references/out-of-band-delivery.md`
- `references/cron-noise-checklist.md`

## [Additional Markdown]

### references/cron-noise-checklist.md

# Cron noise checklist

Use this checklist to decide whether a cron job should write text back into the interactive session.

## Good candidates for `NO_REPLY`

- Heartbeat / liveness checks where the success case is boring
- Harvesters / ledger updaters / sync jobs
- File initializers
- Cache warmers

## Bad candidates for `NO_REPLY` (unless you do out-of-band delivery)

- Reports the user explicitly wants to read
- Anything that needs a human decision

## Heuristics

- If a job runs more often than every 30 minutes, be extremely strict about output size.
- If a job is `sessionTarget="isolated"`, treat its output as a **side effect** that should not pollute the main chat.
- Prefer a 3-layer output:
  1) short message (user)
  2) detailed artifact saved to file
  3) optional follow-up only on anomalies

## Safe patching rule

Always preserve behavior:
- create backups before editing files
- for cron jobs, modify only the final output instructions first
- verify the next run before making deeper changes

### references/out-of-band-delivery.md

# Out-of-band delivery (recommended)

Problem: if an isolated cron job returns a long text payload, OpenClaw often records it into the main session transcript (as a `System: Cron:` injection). Over time this bloats the interactive context and can trigger compaction or context overflow.

Goal: keep the user notifications, but avoid inflating the interactive session transcript.

## Pattern

Inside the isolated cron worker:
1) Send the message to the user using the platform tool (Telegram/Discord/Slack/etc.)
2) Output exactly `NO_REPLY`

This makes the cron run "silent" from the perspective of the main session transcript, while still delivering the content to the user.

## Practical guidance

- Keep user-facing messages short enough to be readable.
- If you need details, write them to a file first (e.g., `memory/...json`) and send a link/path + a short summary.

## Bonus

Pair this with a memory layer (e.g., openclaw-mem) to retrieve state on demand.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "phenomenoner",
  "slug": "context-clean-up",
  "displayName": "Context Clean Up",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1771447733986,
    "commit": "https://github.com/openclaw/skills/commit/76e27b937ba355a6ceffaf460636466d9406c79d"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770804975173,
      "commit": "https://github.com/openclaw/skills/commit/f7685cc2659cb0ceafc02fadcbbb5c7993ae4e7f"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770618964778,
      "commit": "https://github.com/openclaw/skills/commit/1c4c810043771b7330c45305af95039c326143a0"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770475109562,
      "commit": "https://github.com/openclaw/skills/commit/0c1e9aa6d4f3d331394dcd985daa503bd992be90"
    }
  ]
}
```

### scripts/context_cleanup_audit.py

```python
#!/usr/bin/env python3
"""Context Clean Up - Audit

A lightweight audit tool to locate the most likely sources of prompt bloat:
- large tool outputs persisted into session JSONL transcripts
- repeated cron/system messages
- oversized workspace bootstrap files (AGENTS.md, MEMORY.md, etc.)

Design goals:
- dependency-free (stdlib only)
- short stdout; optionally write detailed JSON to a file

Usage:
  python3 scripts/context_cleanup_audit.py --out memory/context-cleanup-audit.json
  python3 scripts/context_cleanup_audit.py --session ~/.openclaw/agents/main/sessions/<id>.jsonl

Exit code:
  0 on success
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from collections import Counter
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any


BOOTSTRAP_FILES = [
    "AGENTS.md",
    "SOUL.md",
    "TOOLS.md",
    "IDENTITY.md",
    "USER.md",
    "HEARTBEAT.md",
    "BOOTSTRAP.md",
    "MEMORY.md",
]


@dataclass
class TopItem:
    chars: int
    kind: str
    message_id: str
    role: str
    tool_name: str
    preview: str


def _preview(s: str, n: int = 220) -> str:
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) <= n:
        return s
    return s[: n - 3] + "..."


def find_state_dir() -> Path:
    # Prefer explicit env, otherwise default to ~/.openclaw
    env = os.environ.get("OPENCLAW_STATE_DIR")
    if env:
        return Path(env).expanduser().resolve()
    return (Path.home() / ".openclaw").resolve()


def find_sessions_dir(state_dir: Path) -> Path:
    # Default main agent sessions path used by OpenClaw.
    return state_dir / "agents" / "main" / "sessions"


def pick_latest_session(sessions_dir: Path) -> Path | None:
    if not sessions_dir.exists():
        return None
    candidates = [p for p in sessions_dir.glob("*.jsonl") if p.is_file() and not p.name.endswith(".lock")]
    if not candidates:
        return None
    candidates.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return candidates[0]


def audit_bootstrap_sizes(workspace_dir: Path) -> dict[str, Any]:
    out: dict[str, Any] = {"workspace_dir": str(workspace_dir), "files": {}, "total_bytes": 0}
    total = 0
    for name in BOOTSTRAP_FILES:
        p = workspace_dir / name
        if p.exists() and p.is_file():
            size = p.stat().st_size
            out["files"][name] = {"exists": True, "bytes": size}
            total += size
        else:
            out["files"][name] = {"exists": False, "bytes": 0}
    out["total_bytes"] = total
    return out


def audit_session_jsonl(session_path: Path, top_n: int = 20) -> dict[str, Any]:
    roles = Counter()
    tool_names = Counter()

    top: list[TopItem] = []

    def consider(chars: int, kind: str, message_id: str, role: str, tool_name: str, preview: str):
        nonlocal top
        ti = TopItem(chars=chars, kind=kind, message_id=message_id, role=role, tool_name=tool_name, preview=preview)
        top.append(ti)

    # Note: we keep this simple (no heap) because jsonl sizes can vary; top_n is small.
    total_lines = 0
    cron_like = 0
    system_like = 0

    with session_path.open("r", encoding="utf-8") as f:
        for line in f:
            total_lines += 1
            line = line.strip("\n")
            if not line:
                continue
            try:
                obj = json.loads(line)
            except Exception:
                continue

            if obj.get("type") != "message":
                continue
            msg = obj.get("message") or {}
            role = str(msg.get("role") or "")
            roles[role] += 1

            tool_name = str(msg.get("toolName") or "")
            if tool_name:
                tool_names[tool_name] += 1

            content = msg.get("content") or []
            if not isinstance(content, list):
                continue

            for ci in content:
                if not isinstance(ci, dict):
                    continue
                ctype = ci.get("type")
                if ctype == "text":
                    text = ci.get("text") or ""
                    if not isinstance(text, str) or not text:
                        continue
                    if "System:" in text:
                        system_like += 1
                    if "Cron:" in text:
                        cron_like += 1
                    consider(len(text), "text", str(obj.get("id") or ""), role, tool_name, _preview(text))
                elif ctype == "thinking":
                    think = ci.get("thinking") or ""
                    if not isinstance(think, str) or not think:
                        continue
                    consider(len(think), "thinking", str(obj.get("id") or ""), role, tool_name, _preview(think))

    # Sort by chars desc and truncate
    top.sort(key=lambda x: x.chars, reverse=True)
    top = top[:top_n]

    return {
        "session_path": str(session_path),
        "session_bytes": session_path.stat().st_size if session_path.exists() else 0,
        "total_lines": total_lines,
        "role_counts": dict(roles),
        "tool_counts": dict(tool_names.most_common(20)),
        "system_like_messages": system_like,
        "cron_like_messages": cron_like,
        "top_items": [asdict(t) for t in top],
    }


def main(argv: list[str] | None = None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    ap = argparse.ArgumentParser(description="Audit OpenClaw context bloat sources")
    ap.add_argument("--workspace", default=".", help="Workspace directory (default: current directory)")
    ap.add_argument("--state-dir", default=None, help="Override OpenClaw state dir (default: ~/.openclaw)")
    ap.add_argument("--session", default=None, help="Session JSONL path; if omitted, pick latest in state dir")
    ap.add_argument("--top", type=int, default=20, help="Top N largest content items to report")
    ap.add_argument("--out", default=None, help="Write a JSON report to this path")

    args = ap.parse_args(argv)

    workspace_dir = Path(args.workspace).expanduser().resolve()
    state_dir = Path(args.state_dir).expanduser().resolve() if args.state_dir else find_state_dir()
    sessions_dir = find_sessions_dir(state_dir)

    session_path: Path | None
    if args.session:
        session_path = Path(args.session).expanduser().resolve()
    else:
        session_path = pick_latest_session(sessions_dir)

    report: dict[str, Any] = {
        "generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "workspace": audit_bootstrap_sizes(workspace_dir),
        "state_dir": str(state_dir),
        "sessions_dir": str(sessions_dir),
    }

    if session_path and session_path.exists():
        report["session"] = audit_session_jsonl(session_path, top_n=args.top)
    else:
        report["session"] = {"error": "session not found", "picked": str(session_path) if session_path else None}

    if args.out:
        out_path = Path(args.out).expanduser().resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    # Short stdout summary (keep it compact; do not dump the whole report)
    ws_total = report["workspace"]["total_bytes"]
    print(f"Bootstrap bytes (workspace docs injected each run): {ws_total}")

    sess = report.get("session") or {}
    if "error" in sess:
        print(f"Session audit: {sess['error']}")
        return 0

    print(f"Session: {Path(sess['session_path']).name} ({sess['session_bytes']} bytes)")
    rc = sess.get("role_counts") or {}
    print("Role counts: " + ", ".join([f"{k}={v}" for k, v in rc.items()]))
    print(f"System-like messages: {sess.get('system_like_messages', 0)} | Cron-like: {sess.get('cron_like_messages', 0)}")

    top_items = sess.get("top_items") or []
    if top_items:
        t0 = top_items[0]
        print(
            "Largest item: "
            + f"{t0.get('chars')} chars"
            + f" | role={t0.get('role')}"
            + (f" | tool={t0.get('tool_name')}" if t0.get("tool_name") else "")
            + f" | kind={t0.get('kind')}"
        )

    if args.out:
        print(f"Report written: {args.out}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

