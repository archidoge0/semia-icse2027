---
name: delete-agent-with-telegram-group
description: Safely and thoroughly delete an OpenClaw agent and its artifacts. Use when user asks to remove an agent completely, including workspace, agent files under ~/.openclaw/agents, bindings, Telegram group routing config, dedicated Telegram group, and related cron jobs. Always run local cleanup via script with dry-run first; if Telegram group deletion is requested, require a separate explicit confirmation before any browser/session control or irreversible group deletion.
---

# Delete Agent (Clean)

Permanently remove an agent and its related local config/files.

## Safety Rules

- This is destructive. Always require explicit user confirmation.
- Enforce 3-step gate:
  1) run `--dry-run`,
  2) explicit confirmation for local deletion,
  3) separate explicit confirmation for Telegram browser/session-controlled group deletion.
- Ask user whether to also delete the dedicated Telegram group.
- Never auto-delete Telegram groups without the separate confirmation.
- Prefer script execution for local cleanup (stable, low token).

## Inputs

Collect:
- `agent_id` (required)
- `delete_workspace` (yes/no)
- `delete_telegram_group_config` (yes/no; usually yes)
- `delete_telegram_group` (yes/no; requires explicit confirmation)
- `delete_cron_jobs` (yes/no; usually yes)

## Script-first Commands

Dry-run:

```bash
python3 scripts/delete_agent.py --agent-id <agent_id> --dry-run
```

Execute (after confirmation):

```bash
python3 scripts/delete_agent.py --agent-id <agent_id> --yes --delete-workspace --delete-telegram-group-config --delete-cron-jobs
```

## Script Safety Guardrails

- `scripts/delete_agent.py` validates `agent_id` format: `[a-z0-9-]+`.
- It refuses deletion when target paths are outside allowed directories.
- Workspace deletion is allowed only when path is under user home and folder name starts with `claw-`.
- It creates backup files before writing config changes.

## What the script removes

- Agent entry in `~/.openclaw/openclaw.json` (`agents.list`)
- Agent bindings (`bindings[]` with matching `agentId`)
- Telegram group routing entries linked by those bindings
  - `channels.telegram.groups.<chat_id>`
- Agent directory:
  - `~/.openclaw/agents/<agent_id>`
- Workspace directory from agent config (if `--delete-workspace`)
- Cron jobs owned by this agent from `~/.openclaw/cron/jobs.json` (if `--delete-cron-jobs`)

## Dedicated Telegram Group Deletion

This skill does not bundle Telegram deletion automation code; it uses external browser automation tooling or manual user actions.

After local script deletion and only if user confirmed `delete_telegram_group=yes`:

1. Require a separate explicit confirmation: user agrees to browser/session control and irreversible group deletion.
2. Identify dedicated group `chat_id` from removed bindings.
3. Use browser automation (Telegram Web) to open the group and run `Delete Group`.
4. In Telegram delete dialog, enable `Delete for all members` when available, then confirm deletion.
5. Report final group status clearly: `deleted` / `left-only` / `pending-manual`.

## Post-step

- Surface backup files created by the script (`openclaw.json.bak.*`, `jobs.json.bak.*`) so user can retain recovery points.
- If gateway reload is available, let hot reload apply.
- If not applied, ask for explicit confirmation before restarting gateway, then verify logs.
- Return concise summary with removed items.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sheetaa",
  "slug": "delete-agent-with-telegram-group",
  "displayName": "Delete Agent With Telegram Group",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771689482951,
    "commit": "https://github.com/openclaw/skills/commit/c1f4d6ea8e587a429f885d2f6e25b58baeca8b86"
  },
  "history": []
}
```

### scripts/delete_agent.py

```python
#!/usr/bin/env python3
import argparse
import json
import re
import shutil
from pathlib import Path
from datetime import datetime

OPENCLAW_JSON = Path.home() / ".openclaw" / "openclaw.json"
CRON_JSON = Path.home() / ".openclaw" / "cron" / "jobs.json"
AGENTS_DIR = Path.home() / ".openclaw" / "agents"


def validate_agent_id(agent_id: str):
    if not re.fullmatch(r"[a-z0-9-]+", agent_id):
        raise SystemExit("Error: --agent-id must match [a-z0-9-]+")


def validate_within(base: Path, p: Path, name: str):
    try:
        p.resolve().relative_to(base.resolve())
    except Exception:
        raise SystemExit(f"Error: refusing unsafe {name} path outside {base}: {p}")


def load_json(path: Path):
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def backup(path: Path):
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    b = path.with_name(path.name + f".bak.{ts}")
    b.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
    return str(b)


def main():
    ap = argparse.ArgumentParser(description="Delete OpenClaw agent cleanly")
    ap.add_argument("--agent-id", required=True)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--yes", action="store_true")
    ap.add_argument("--delete-workspace", action="store_true")
    ap.add_argument("--delete-telegram-group-config", action="store_true")
    ap.add_argument("--delete-cron-jobs", action="store_true")
    args = ap.parse_args()

    if not args.dry_run and not args.yes:
        raise SystemExit("Refusing destructive run without --yes (or use --dry-run)")

    cfg = load_json(OPENCLAW_JSON)
    if cfg is None:
        raise SystemExit(f"Config not found: {OPENCLAW_JSON}")

    agent_id = args.agent_id.strip()
    validate_agent_id(agent_id)
    removed = {
        "agent": False,
        "bindings": [],
        "telegram_groups": [],
        "agent_dir": None,
        "workspace": None,
        "cron_jobs": [],
        "backups": [],
    }

    agents = cfg.get("agents", {}).get("list", [])
    target = None
    new_agents = []
    for a in agents:
        if a.get("id") == agent_id:
            target = a
        else:
            new_agents.append(a)

    if target:
        removed["agent"] = True
        cfg["agents"]["list"] = new_agents
        removed["workspace"] = target.get("workspace")

    bindings = cfg.get("bindings", [])
    keep_bindings = []
    group_ids = set()
    for b in bindings:
        if b.get("agentId") == agent_id:
            removed["bindings"].append(b)
            p = b.get("match", {}).get("peer", {})
            if p.get("kind") == "group" and p.get("id"):
                group_ids.add(p.get("id"))
        else:
            keep_bindings.append(b)
    cfg["bindings"] = keep_bindings

    if args.delete_telegram_group_config:
        tg_groups = cfg.get("channels", {}).get("telegram", {}).get("groups", {})
        for gid in sorted(group_ids):
            if gid in tg_groups:
                removed["telegram_groups"].append(gid)
                tg_groups.pop(gid, None)

    agent_dir = AGENTS_DIR / agent_id
    validate_within(AGENTS_DIR, agent_dir, "agent_dir")
    if agent_dir.exists():
        removed["agent_dir"] = str(agent_dir)

    cron = load_json(CRON_JSON)
    if cron and args.delete_cron_jobs:
        jobs = cron.get("jobs", [])
        kept = []
        for j in jobs:
            if j.get("agentId") == agent_id:
                removed["cron_jobs"].append(j.get("id"))
            else:
                kept.append(j)
        cron["jobs"] = kept

    if args.dry_run:
        print(json.dumps({"mode": "dry-run", "agent_id": agent_id, "plan": removed}, ensure_ascii=False, indent=2))
        return

    # write files with backups
    removed["backups"].append(backup(OPENCLAW_JSON))
    OPENCLAW_JSON.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")

    if cron and args.delete_cron_jobs:
        removed["backups"].append(backup(CRON_JSON))
        CRON_JSON.write_text(json.dumps(cron, ensure_ascii=False, indent=2), encoding="utf-8")

    if agent_dir.exists():
        shutil.rmtree(agent_dir)

    if args.delete_workspace and removed["workspace"]:
        wp = Path(removed["workspace"]).expanduser()
        # guardrail: only allow deleting workspaces under user's home and matching claw-* naming
        validate_within(Path.home(), wp, "workspace")
        if not wp.name.startswith("claw-"):
            raise SystemExit(f"Error: refusing unsafe workspace delete (expected claw-*): {wp}")
        if wp.exists():
            shutil.rmtree(wp)

    print(json.dumps({"mode": "execute", "agent_id": agent_id, "removed": removed}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
```

