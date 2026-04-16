---
name: openclaw-github-sync
description: Keep an OpenClaw agent's non-sensitive context (selected memory, MD files, notes, and custom skills) under version control in a separate Git repository for remote review/tweaks. Use when setting up or operating a Git-based workflow to export workspace context, commit changes (possibly split into multiple commits), and push on a schedule (e.g., nightly) without leaking secrets.
homepage: https://github.com/bradvin/openclaw-github-sync
metadata: {"openclaw":{"emoji":"🔄","homepage":"https://github.com/bradvin/openclaw-github-sync","requires":{"bins":["git","rsync","python3"],"env":["SYNC_REMOTE"]}}}
---

# OpenClaw Git Sync

Maintain a *separate* Git repo that contains a curated, non-sensitive subset of the OpenClaw workspace (memories/skills/config notes) so a human can review and tweak remotely.

This skill is deliberately conservative: it defaults to **allowlisting** what gets exported.

## Trust Boundary

The sync repo is a trust boundary. Treat all inbound pull content as potentially unsafe.

- Pull is manual-only and must be run only when explicitly requested.
- A pull can overwrite workspace files, including skills and markdown/persona content.
- Malicious or unsafe pulled changes can alter future agent behavior, prompts, and tool usage.
- Use a private repo you control, least-privilege access, and human review before any pull.
- Always warn your human when a pull is requested, and never run a pull on a scheduled cron jon.

## Key rules

- **Never sync secrets by default.** Only sync what the export manifest allowlists.
- Prefer **sanitized memory** under `memory/public/` (opt-in) over raw `memory/*.md`.
- Keep the sync repo separate from the main workspace repo.
- Require a private repo you control, least-privilege access, and human review before pull.
- **Pull is manual-only.** Do not automate `pull.sh`; run pulls only when explicitly requested.

## Files and layout

- Working workspace: `$HOME/.openclaw/workspace`
- Sync repo (export destination): choose a directory, e.g. `$HOME/.openclaw/workspace/openclaw-sync-repo`
- Export manifest (allowlist): `references/export-manifest.txt`

## Prerequisites

- Required tools: `git`, `rsync`, `python3`
- Required config: `SYNC_REMOTE` set in `references/.env`
- Required access: SSH/auth access to the private sync repo
- Optional tools: `gh` (only for `scripts/create_private_repo.sh`), `jq` (improves grouped commit handling)

## Setup

1. Copy the example env file:
   `cp references/.env.example references/.env`
2. Edit `references/.env` for your environment.
3. At minimum, set `SYNC_REMOTE` to your private repo SSH URL.

```bash
SYNC_REMOTE="git@github.com:YOUR_ORG/YOUR_REPO.git"
```

## Workflow

### 1) Create / connect the private sync repo (GitHub)

Use `scripts/create_private_repo.sh` (or equivalent `gh repo create`) to create a private repo under the bot account.

### 2) Run a one-shot sync

Run `scripts/sync.sh` with:

- `SYNC_REMOTE` (SSH remote, e.g. `git@github.com:YOUR_ORG/YOUR_REPO.git`)
- `SYNC_REPO_DIR` (local path to sync repo)

The script will:
1. Pull latest from remote (if exists)
2. Export allowlisted files into the sync repo
3. Create **separate commits** by group when multiple groups changed
4. Push to the remote

### 3) Nightly automation

Schedule a nightly OpenClaw cron `agentTurn` that runs push sync only (`scripts/sync.sh`) and reports success/failure.
Do not schedule `pull.sh` or `context.sh pull`; pulls must be manual and explicitly requested.

## Resources

- `scripts/sync.sh`: export + commit (grouped) + push
- `scripts/create_private_repo.sh`: create GitHub private repo via `gh`
- `references/export-manifest.txt`: allowlist of paths to export
- `references/groups.json`: commit grouping rules

## [Additional Markdown]

### README.md

# OpenClaw Git Sync Skill

This skill syncs a curated, non-sensitive subset of an OpenClaw workspace to a separate private Github repo so humans can review and tweak remotely.

## Installation

Say this to your OpenClaw agent:

"Install the skill from https://github.com/bradvin/openclaw-github-sync and set it up to run nightly."

The skill will:
1. Install itself
2. Create a private sync repo
3. Set up a nightly push cron job

## What This Skill Can Do

- Create a private GitHub repository for the sync.
- Export allowlisted workspace content into a dedicated sync repo.
- Pull remote changes back into the workspace manually when explicitly requested.
- Split sync changes into multiple commits by content group.
- Block commits and pushes when likely secrets are detected.
- Run automation-friendly syncs for nightly/cron jobs.
- Generate a summary `README.md` inside the sync repo with a rolling changelog.

## Trust Boundary

The sync repo is a trust boundary. Treat all inbound pull content as potentially unsafe.

- Pull is manual-only and must be run only when explicitly requested.
- A pull can overwrite workspace files, including skills and markdown/persona content.
- Malicious or unsafe pulled changes can alter future agent behavior, prompts, and tool usage.
- Use a private repo you control, least-privilege access, and human review before any pull.

## Safety Model

- Sync is allowlist-first via [`references/export-manifest.txt`](references/export-manifest.txt).
  - Defaults : AGENTS.md, IDENTITY.md, SOUL.md, TOOLS.md, USER.md, skills/, memory/
- Secret scanning runs before commit/push and fails on findings.
- Optional ignore rules are read from [`references/secret-scan-ignore.txt`](references/secret-scan-ignore.txt).
  - Default : none!
- The sync target is a separate Git repo, not the main workspace repo.
- Require a private repo you control, least-privilege access, and human review before pull.
- Pull is manual-only by design. Do not automate `pull.sh` or `context.sh pull`.

## Prerequisites

- Required tools: `git`, `rsync`, `python3`
- Required config: `SYNC_REMOTE` set in `references/.env`
- Required access: SSH/auth access to the private sync repo
- Optional tools: `gh` (only for `scripts/create_private_repo.sh`), `jq` (improves grouped commit handling)

## Scripts Overview

- [`scripts/create_private_repo.sh`](scripts/create_private_repo.sh): creates a private repo with `gh repo create`.
- [`scripts/sync.sh`](scripts/sync.sh): workspace -> sync repo -> grouped commits -> push.
- [`scripts/pull.sh`](scripts/pull.sh): remote -> sync repo -> workspace copy-back.
- [`scripts/nightly_sync.sh`](scripts/nightly_sync.sh): automation wrapper for `sync.sh` that writes secret alerts to a report file.
- [`scripts/context.sh`](scripts/context.sh): CLI wrapper for `push`, `pull`, and `status`.
- [`scripts/scan_secrets.py`](scripts/scan_secrets.py): heuristic secret scanner; exits `3` when findings exist.
- [`scripts/generate_readme.py`](scripts/generate_readme.py): builds or updates a sync-repo `README.md` from a template and status input.

## Typical Usage

1. Create a private sync repo:
   `scripts/create_private_repo.sh <repo-name>`
2. Push context to the sync repo:
   `SYNC_REMOTE=git@github.com:ORG/REPO.git scripts/context.sh push`
3. Pull reviewed changes back into workspace:
   manual only, when explicitly requested:
   `SYNC_REMOTE=git@github.com:ORG/REPO.git scripts/context.sh pull`
4. Check sync-repo state:
   `scripts/context.sh status`

## Key Environment Variables

- `SYNC_REMOTE`: required unless `origin` already exists in `SYNC_REPO_DIR`.
- `WORKSPACE_DIR`: defaults to `$HOME/.openclaw/workspace`.
- `SYNC_REPO_DIR`: the location of the local repo. defaults to `$WORKSPACE_DIR/openclaw-sync-repo`.
- `PULL_DRY_RUN=1`: preview pull changes without writing.
- `PULL_DELETE=1`: allow delete propagation during pull for targeted directories.

## Commit Grouping and Export Defaults

- Exported paths are controlled by [`references/export-manifest.txt`](references/export-manifest.txt).
- Grouped commit behavior is controlled by [`references/groups.json`](references/groups.json).
- Secret-scan ignore rules are controlled by [`references/secret-scan-ignore.txt`](references/secret-scan-ignore.txt).
- If `jq` is unavailable, `sync.sh` falls back to a single commit.

## Notes

- Scripts resolve references relative to their own location (for example `scripts/../references/`).
- `pull.sh` supports agent-specific workspace restoration when `jq` and `openclaw.json` are available.

### references/README_TEMPLATE.md

# OpenClaw Sync Repo

_Last updated: {{LAST_UPDATED}}_

## Overview
{{OVERVIEW}}

## Skills
{{SKILLS}}

## Projects
{{PROJECTS}}

## Cron
{{CRON}}

## Memory
{{MEMORY}}

## Changelog
{{CHANGELOG}}


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bradvin",
  "slug": "openclaw-github-sync",
  "displayName": "Openclaw Github Sync",
  "latest": {
    "version": "0.1.4",
    "publishedAt": 1771962642877,
    "commit": "https://github.com/openclaw/skills/commit/f9cc8668ff1a00946ebd111a9997f4555d0a5336"
  },
  "history": []
}
```

### references/export-manifest.txt

```text
# Allowlist of workspace-relative paths to export into the sync repo.
# IMPORTANT: This list is copied into a private repo for remote review.
# The sync job runs a secret scan and WILL REFUSE TO COMMIT if it detects likely secrets.

AGENTS.md
IDENTITY.md
SOUL.md
TOOLS.md
USER.md

# Skills (add more as you create them)
skills/

# Memories
memory/
```

### references/groups.json

```json
{
  "groups": [
    {
      "name": "core",
      "paths": ["IDENTITY.md", "SOUL.md", "TOOLS.md"],
      "commitMessage": "Sync: core context"
    },
    {
      "name": "skills",
      "paths": ["skills/"],
      "commitMessage": "Sync: skills"
    },
    {
      "name": "memory",
      "paths": ["memory/"],
      "commitMessage": "Sync: memory"
    }
  ]
}
```

### references/secret-scan-ignore.txt

```text
# Paths (relative to sync repo root) to ignore during secret scanning.
# Use with care: ignored paths can contain real secrets and will not block sync.
#
# Rules:
# - One path per line
# - Lines starting with # are comments
# - Trailing slash means "directory prefix" (ignore everything under it)
# - Otherwise, exact file path match

```

### scripts/bootstrap.sh

```shell
#!/usr/bin/env bash

# Shared helpers for openclaw-github-sync shell scripts.

openclaw_github_sync_default_skill_dir() {
  local script_dir
  script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  printf '%s\n' "$(cd "$script_dir/.." && pwd)/"
}

openclaw_github_sync_load_env() {
  local -a managed_vars=("$@")
  local env_path
  local need_source=0
  local var i
  local -a had_values values names

  env_path="$(openclaw_github_sync_default_skill_dir)references/.env"

  [[ -f "$env_path" ]] || return 0

  for var in "${managed_vars[@]}"; do
    if [[ -z "${!var:-}" ]]; then
      need_source=1
      break
    fi
  done
  [[ "$need_source" -eq 1 ]] || return 0

  for var in "${managed_vars[@]}"; do
    names+=("$var")
    if [[ "${!var+x}" == "x" ]]; then
      had_values+=("1")
      values+=("${!var}")
    else
      had_values+=("0")
      values+=("")
    fi
  done

  # shellcheck disable=SC1090
  source "$env_path" || true

  for i in "${!names[@]}"; do
    if [[ "${had_values[$i]}" == "1" ]]; then
      printf -v "${names[$i]}" '%s' "${values[$i]}"
    fi
  done
}
```

### scripts/context.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Wrapper for openclaw-github-sync.
#
# Usage:
#   ./context.sh push        # workspace -> sync repo -> remote
#   ./context.sh pull        # remote -> sync repo -> workspace
#   ./context.sh status      # show sync repo git status
#
# Environment:
#   SYNC_REMOTE   (optional if SYNC_REPO_DIR already has origin)
#   WORKSPACE_DIR default: $HOME/.openclaw/workspace
#   SYNC_REPO_DIR      default: $WORKSPACE_DIR/openclaw-sync-repo
#   PULL_DRY_RUN=1, PULL_DELETE=1 (for pull)
#

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=bootstrap.sh
source "$SCRIPT_DIR/bootstrap.sh"
openclaw_github_sync_load_env \
  WORKSPACE_DIR SYNC_REPO_DIR SYNC_REMOTE PULL_DRY_RUN PULL_DELETE

WORKSPACE_DIR="${WORKSPACE_DIR:-$HOME/.openclaw/workspace}"
SYNC_REPO_DIR="${SYNC_REPO_DIR:-$WORKSPACE_DIR/openclaw-sync-repo}"
SYNC_REMOTE="${SYNC_REMOTE:-}"

CMD="${1:-}"
shift || true

# If still missing, try to infer from existing sync repo.
if [[ -z "$SYNC_REMOTE" ]] && [[ -d "$SYNC_REPO_DIR/.git" ]]; then
  set +e
  inferred=$(git -C "$SYNC_REPO_DIR" remote get-url origin 2>/dev/null)
  code=$?
  set -e
  if [[ $code -eq 0 ]] && [[ -n "${inferred:-}" ]]; then
    SYNC_REMOTE="$inferred"
  fi
fi

usage() {
  cat <<EOF
openclaw-github-sync wrapper

Usage:
  $(basename "$0") push
  $(basename "$0") pull
  $(basename "$0") status

Env:
  SYNC_REMOTE=git@github.com:ORG/REPO.git   (optional if $SYNC_REPO_DIR has origin)
  WORKSPACE_DIR=$WORKSPACE_DIR
  SYNC_REPO_DIR=$SYNC_REPO_DIR

Pull options:
  PULL_DRY_RUN=1
  PULL_DELETE=1
EOF
}

if [[ -z "$CMD" ]]; then
  usage
  exit 2
fi

case "$CMD" in
  push)
    SYNC_REMOTE="$SYNC_REMOTE" "$SCRIPT_DIR/sync.sh"
    ;;
  pull)
    SYNC_REMOTE="$SYNC_REMOTE" "$SCRIPT_DIR/pull.sh"
    ;;
  status)
    if [[ -d "$SYNC_REPO_DIR/.git" ]]; then
      git -C "$SYNC_REPO_DIR" status
    else
      echo "No sync repo found at: $SYNC_REPO_DIR" >&2
      exit 3
    fi
    ;;
  -h|--help|help)
    usage
    ;;
  *)
    echo "Unknown command: $CMD" >&2
    usage
    exit 2
    ;;
esac
```

### scripts/create_private_repo.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Create a private GitHub repo under the currently-authenticated gh account.
# Usage:
#   create_private_repo.sh <repo-name>

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=bootstrap.sh
source "$SCRIPT_DIR/bootstrap.sh"
openclaw_github_sync_load_env \
  WORKSPACE_DIR SYNC_REPO_DIR SYNC_REMOTE

REPO_NAME="${1:-}"
if [[ -z "$REPO_NAME" ]]; then
  echo "Usage: $0 <repo-name>" >&2
  exit 2
fi

gh repo create "$REPO_NAME" --private --confirm

echo "Created: $(gh repo view "$REPO_NAME" --json url -q .url)"
```

### scripts/generate_readme.py

```python
#!/usr/bin/env python3
"""Generate/update README.md in the sync repo.

- Produces an executive summary based on current exported contents.
- Maintains a simple changelog (prepends newest entry; keeps recent history).

Inputs:
  argv[1] = sync repo directory
  argv[2] = template path
  argv[3] = optional path to a git-status porcelain file (for changelog)
"""

from __future__ import annotations

import datetime as _dt
import json
import os
import re
import sys
from pathlib import Path


def utc_now_str() -> str:
    return _dt.datetime.now(tz=_dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def read_text(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8")
    except FileNotFoundError:
        return ""


def list_skill_names(sync_dir: Path) -> list[str]:
    skills_dir = sync_dir / "skills"
    if not skills_dir.is_dir():
        return []
    out: list[str] = []
    for child in sorted(skills_dir.iterdir()):
        if child.is_dir() and (child / "SKILL.md").exists():
            out.append(child.name)
    return out


def list_projects(sync_dir: Path) -> list[str]:
    projects_dir = sync_dir / "projects"
    if not projects_dir.is_dir():
        return []
    out: list[str] = []
    for child in sorted(projects_dir.iterdir()):
        if child.name.startswith("."):
            continue
        if child.is_dir():
            out.append(child.name + "/")
        elif child.is_file() and child.name.lower() != "readme.md":
            out.append(child.name)
    return out


def cron_summary(sync_dir: Path) -> str:
    cron_json = sync_dir / "ops" / "cron-jobs.json"
    if not cron_json.exists():
        return "- No cron export found (ops/cron-jobs.json missing)."

    try:
        data = json.loads(cron_json.read_text(encoding="utf-8"))
    except Exception:
        return "- Cron export present but could not be parsed (ops/cron-jobs.json)."

    # openclaw cron list --json currently returns an array of jobs (assumed).
    if isinstance(data, dict) and "jobs" in data and isinstance(data["jobs"], list):
        jobs = data["jobs"]
    elif isinstance(data, list):
        jobs = data
    else:
        jobs = []

    enabled = 0
    disabled = 0
    names: list[str] = []
    for j in jobs:
        if isinstance(j, dict):
            if j.get("enabled", True):
                enabled += 1
            else:
                disabled += 1
            n = j.get("name") or j.get("id") or j.get("jobId")
            if n:
                names.append(str(n))

    lines = [f"- Jobs exported: {len(jobs)} (enabled: {enabled}, disabled: {disabled})"]
    if names:
        # keep it executive: list up to 20 names
        sample = names[:20]
        lines.append("- Job names (sample): " + ", ".join(sample) + (" …" if len(names) > 20 else ""))
    lines.append("- Source: ops/cron-jobs.json")
    return "\n".join(lines)


def memory_summary(sync_dir: Path) -> str:
    mem_dir = sync_dir / "memory"
    if not mem_dir.exists():
        return "- No memory export found."

    public_dir = mem_dir / "public"
    public_files = []
    if public_dir.is_dir():
        public_files = sorted([p.name for p in public_dir.glob("*.md")])

    state_files = []
    for p in sorted(mem_dir.glob("*.json")):
        state_files.append(p.name)

    lines = []
    if public_files:
        lines.append("- Public memory notes: " + ", ".join(public_files))
    else:
        lines.append("- Public memory notes: none (memory/public is empty or not exported)")

    if state_files:
        lines.append("- State files: " + ", ".join(state_files))

    return "\n".join(lines)


def status_to_change_bullets(status_text: str) -> str:
    """Convert `git status --porcelain` output into brief bullets."""
    status_text = status_text.strip("\n")
    if not status_text.strip():
        return "- No file changes detected."

    added, modified, deleted, other = [], [], [], []
    for line in status_text.splitlines():
        # Porcelain v1: XY <path>
        m = re.match(r"^(..?)\s+(.*)$", line)
        if not m:
            other.append(line)
            continue
        xy = m.group(1)
        path = m.group(2)

        # Treat either side as the signal.
        if "A" in xy or xy == "??":
            added.append(path)
        elif "D" in xy:
            deleted.append(path)
        elif "M" in xy or "R" in xy or "C" in xy:
            modified.append(path)
        else:
            other.append(path)

    def fmt(label: str, items: list[str]) -> list[str]:
        if not items:
            return []
        # keep the readme small
        sample = items[:30]
        suffix = " …" if len(items) > 30 else ""
        return [f"- {label} ({len(items)}): " + ", ".join(sample) + suffix]

    lines: list[str] = []
    lines += fmt("Added", added)
    lines += fmt("Modified", modified)
    lines += fmt("Deleted", deleted)
    if other:
        sample = other[:30]
        suffix = " …" if len(other) > 30 else ""
        lines.append(f"- Other ({len(other)}): " + ", ".join(sample) + suffix)

    return "\n".join(lines) if lines else "- Changes detected, but could not classify."


def extract_existing_changelog(readme_text: str) -> str:
    # We own the "## Changelog" section: everything after that header.
    m = re.search(r"^##\s+Changelog\s*$", readme_text, flags=re.MULTILINE)
    if not m:
        return ""
    return readme_text[m.end() :].strip()  # keep as-is


def build_new_changelog(existing_changelog: str, entry: str, keep_entries: int = 20) -> str:
    # Split by top-level entry headings we generate: "### YYYY-..."
    parts = []
    if existing_changelog:
        parts = re.split(r"(?m)^###\s+", existing_changelog)
        # re.split keeps leading text in parts[0]; normalize
        rebuilt = []
        for i, p in enumerate(parts):
            p = p.strip()
            if not p:
                continue
            if i == 0 and not existing_changelog.lstrip().startswith("###"):
                # stray preface text; drop
                continue
            rebuilt.append("### " + p)
        existing_entries = rebuilt
    else:
        existing_entries = []

    new_entries = [entry] + existing_entries
    return "\n\n".join(new_entries[:keep_entries]).strip() + "\n"


def main() -> int:
    if len(sys.argv) < 3:
        print("usage: generate_readme.py <sync_dir> <template_path> [status_file]", file=sys.stderr)
        return 2

    sync_dir = Path(sys.argv[1]).resolve()
    template_path = Path(sys.argv[2]).resolve()
    status_file = Path(sys.argv[3]).resolve() if len(sys.argv) >= 4 else None

    template = read_text(template_path)
    if not template.strip():
        print(f"ERROR: template is empty: {template_path}", file=sys.stderr)
        return 3

    readme_path = sync_dir / "README.md"
    existing = read_text(readme_path)

    status_text = ""
    if status_file and status_file.exists():
        status_text = read_text(status_file)

    last_updated = utc_now_str()

    overview = "\n".join(
        [
            "This repository is an automatically-generated, *non-sensitive* snapshot of selected OpenClaw workspace context.",
            "It is intended for review/tweaks (skills, project scaffolding, automation state) without syncing secrets.",
        ]
    )

    skills = list_skill_names(sync_dir)
    skills_md = "- (none exported)" if not skills else "\n".join([f"- {s}" for s in skills])

    projects = list_projects(sync_dir)
    projects_md = "- (none exported)" if not projects else "\n".join([f"- {p}" for p in projects])

    cron_md = cron_summary(sync_dir)
    memory_md = memory_summary(sync_dir)

    existing_changelog = extract_existing_changelog(existing)
    changes_md = status_to_change_bullets(status_text)
    entry = "\n".join(
        [
            f"### {last_updated}",
            "", 
            "Changes in this sync:",
            changes_md,
        ]
    ).strip() + "\n"

    changelog = build_new_changelog(existing_changelog, entry)

    out = template
    out = out.replace("{{LAST_UPDATED}}", last_updated)
    out = out.replace("{{OVERVIEW}}", overview)
    out = out.replace("{{SKILLS}}", skills_md)
    out = out.replace("{{PROJECTS}}", projects_md)
    out = out.replace("{{CRON}}", cron_md)
    out = out.replace("{{MEMORY}}", memory_md)
    out = out.replace("{{CHANGELOG}}", changelog.strip() + "\n")

    # If README missing or empty, create it. Otherwise overwrite with our managed template output.
    readme_path.write_text(out, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/nightly_sync.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Wrapper intended for cron/automation.
# Runs sync, but first scans the would-be sync repo for secrets.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=bootstrap.sh
source "$SCRIPT_DIR/bootstrap.sh"
openclaw_github_sync_load_env \
  WORKSPACE_DIR SYNC_REPO_DIR SYNC_REMOTE REPORT_PATH

WORKSPACE_DIR="${WORKSPACE_DIR:-$HOME/.openclaw/workspace}"
SYNC_REPO_DIR="${SYNC_REPO_DIR:-$WORKSPACE_DIR/openclaw-sync-repo}"
SYNC_REMOTE="${SYNC_REMOTE:-}"
REPORT_PATH="${REPORT_PATH:-$WORKSPACE_DIR/memory/secret-scan-alert.txt}"

if [[ -z "$SYNC_REMOTE" ]]; then
  echo "SYNC_REMOTE is required" >&2
  exit 2
fi

# Run the sync export up to staging point by executing sync.sh but stopping before commits is hard.
# Instead we run sync.sh normally into SYNC_REPO_DIR, then scan SYNC_REPO_DIR, then only commit if scan passes.
# To do that, we rely on sync.sh to export first, then we scan, then we commit/push.
#
# So sync.sh has been updated to call scan_secrets.py before committing.

set +e
OUTPUT=$(SYNC_REMOTE="$SYNC_REMOTE" WORKSPACE_DIR="$WORKSPACE_DIR" SYNC_REPO_DIR="$SYNC_REPO_DIR" "$SCRIPT_DIR/sync.sh" 2>&1)
CODE=$?
set -e

echo "$OUTPUT"

if [[ $CODE -eq 3 ]]; then
  # Secret scan failed (see sync.sh contract).
  printf "%s\n" "$OUTPUT" > "$REPORT_PATH"
  echo "SECRET_ALERT: potential secrets detected; see $REPORT_PATH"
  exit 3
fi

exit $CODE
```

### scripts/pull.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Pull the synced context repo and copy changes back into the OpenClaw workspace.
#
# This is the inverse of sync.sh:
#   - updates the local sync repo to origin/main (hard reset)
#   - copies files from the sync repo -> workspace, overwriting workspace copies
#
# Required env:
#   SYNC_REMOTE   e.g. git@github.com:YOUR_ORG/YOUR_REPO.git
# Optional env:
#   WORKSPACE_DIR default: $HOME/.openclaw/workspace
#   SYNC_REPO_DIR      default: $WORKSPACE_DIR/openclaw-sync-repo
#   PULL_DELETE   default: 0 (if 1, delete workspace files that were removed from the sync repo for targeted dirs)
#   PULL_DRY_RUN  default: 0 (if 1, show what would change but do not write)

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=bootstrap.sh
source "$SCRIPT_DIR/bootstrap.sh"
openclaw_github_sync_load_env \
  WORKSPACE_DIR SYNC_REPO_DIR SYNC_REMOTE PULL_DELETE PULL_DRY_RUN OPENCLAW_CONFIG

WORKSPACE_DIR="${WORKSPACE_DIR:-$HOME/.openclaw/workspace}"
SYNC_REPO_DIR="${SYNC_REPO_DIR:-$WORKSPACE_DIR/openclaw-sync-repo}"
SYNC_REMOTE="${SYNC_REMOTE:-}"
PULL_DELETE="${PULL_DELETE:-0}"
PULL_DRY_RUN="${PULL_DRY_RUN:-0}"

if [[ -z "$SYNC_REMOTE" ]]; then
  echo "SYNC_REMOTE is required" >&2
  exit 2
fi

mkdir -p "$SYNC_REPO_DIR"

if [[ ! -d "$SYNC_REPO_DIR/.git" ]]; then
  git -C "$SYNC_REPO_DIR" init
  git -C "$SYNC_REPO_DIR" branch -M main
  git -C "$SYNC_REPO_DIR" remote add origin "$SYNC_REMOTE"
fi

# Update local sync repo to match remote.
if git -C "$SYNC_REPO_DIR" ls-remote --exit-code --heads origin main >/dev/null 2>&1; then
  git -C "$SYNC_REPO_DIR" fetch origin main
  git -C "$SYNC_REPO_DIR" reset --hard origin/main
else
  echo "Remote has no main branch yet: $SYNC_REMOTE" >&2
  exit 3
fi

# rsync flags
DRY=()
if [[ "$PULL_DRY_RUN" == "1" ]]; then
  DRY=(--dry-run)
fi

# Only delete for targeted dirs if explicitly enabled.
DEL=()
if [[ "$PULL_DELETE" == "1" ]]; then
  DEL=(--delete)
fi

# 1) Pull ALL skills (full directory contents) -> workspace/skills
if [[ -d "$SYNC_REPO_DIR/skills" ]]; then
  mkdir -p "$WORKSPACE_DIR/skills"
  rsync -a "${DRY[@]}" "${DEL[@]}" \
    --exclude '.git/' \
    --exclude 'node_modules/' \
    --exclude '__pycache__/' \
    --exclude '*.pyc' \
    "$SYNC_REPO_DIR/skills/" "$WORKSPACE_DIR/skills/"
fi

# 2) Pull ALL markdown files anywhere in the sync repo (excluding .git, node_modules)
#    into the workspace at the same relative paths.
#    This overwrites workspace copies where paths collide.
RSYNC_FILTERS=(
  --exclude '.git/'
  --exclude 'node_modules/'
  --exclude '__pycache__/'
  --exclude '*.pyc'
  --include '*/'
  --include '*.md'
  --exclude '*'
)

rsync -a "${DRY[@]}" \
  "${RSYNC_FILTERS[@]}" \
  "$SYNC_REPO_DIR/" "$WORKSPACE_DIR/"

# 3) Pull agent-specific skills + markdown/persona files into each agent workspace.
# The sync repo stores these at:
#   agents/<agentId>/skills/
#   agents/<agentId>/**/*.md (including {IDENTITY,SOUL,USER,TOOLS}.md at root)
OPENCLAW_CONFIG="${OPENCLAW_CONFIG:-$HOME/.openclaw/openclaw.json}"
if command -v jq >/dev/null 2>&1 && [[ -f "$OPENCLAW_CONFIG" ]] && [[ -d "$SYNC_REPO_DIR/agents" ]]; then
  mapfile -t agent_rows < <(jq -r '.agents.list[] | [.id, (.workspace // "")] | @tsv' "$OPENCLAW_CONFIG")
  for row in "${agent_rows[@]}"; do
    agent_id="$(echo "$row" | cut -f1)"
    agent_ws="$(echo "$row" | cut -f2)"

    [[ -z "$agent_ws" ]] && continue
    # Main workspace is already handled above.
    [[ "$agent_ws" == "$WORKSPACE_DIR" ]] && continue

    src_base="$SYNC_REPO_DIR/agents/$agent_id"
    [[ ! -d "$src_base" ]] && continue

    # Agent skills (full directory)
    if [[ -d "$src_base/skills" ]]; then
      mkdir -p "$agent_ws/skills"
      rsync -a "${DRY[@]}" "${DEL[@]}" \
        --exclude '.git/' \
        --exclude 'node_modules/' \
        --exclude '__pycache__/' \
        --exclude '*.pyc' \
        "$src_base/skills/" "$agent_ws/skills/"
    fi

    # Agent markdown (md-only), excluding skills/ (already handled).
    AGENT_MD_FILTERS=(
      --exclude 'skills/'
      --exclude '.git/'
      --exclude 'node_modules/'
      --exclude '__pycache__/'
      --exclude '*.pyc'
      --include '*/'
      --include '*.md'
      --exclude '*'
    )

    rsync -a "${DRY[@]}" \
      "${AGENT_MD_FILTERS[@]}" \
      "$src_base/" "$agent_ws/"
  done
else
  echo "WARN: jq/openclaw config not available or no agents/ dir in sync repo; skipping agent workspace pull" >&2
fi

if [[ "$PULL_DRY_RUN" == "1" ]]; then
  echo "(dry-run) Pull complete. No files were modified."
else
  echo "Pulled skills/ + *.md into $WORKSPACE_DIR (and agent workspaces when configured) from $SYNC_REMOTE"
fi
```

### scripts/scan_secrets.py

```python
#!/usr/bin/env python3
"""Lightweight secret scanner.

Exit codes:
  0 = no findings
  3 = findings found

Writes a human-readable report to stdout.

This is intentionally heuristic (false positives are acceptable).
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

# High-signal patterns.
PATTERNS: list[tuple[str, re.Pattern]] = [
    ("private_key_block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
    ("github_token", re.compile(r"\bgh[pousr]_[A-Za-z0-9_]{20,}\b")),
    ("slack_token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("aws_access_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("google_api_key", re.compile(r"\bAIza[0-9A-Za-z\-_]{30,}\b")),
    ("generic_password_assignment", re.compile(r"(?i)\b(pass(word)?|pwd|secret|api[_-]?key|token)\b\s*[:=]\s*['\"]?[^\s'\"]{6,}")),
]

# File types to scan; skip large binaries.
SCAN_EXTS = {
    ".md",
    ".txt",
    ".json",
    ".yml",
    ".yaml",
    ".js",
    ".ts",
    ".php",
    ".sh",
    ".py",
    ".env",
    "",  # extensionless
}

SKIP_DIR_NAMES = {".git", "node_modules", "vendor", ".archive"}
SKIP_FILE_NAMES = {"hosts.yml", "known_hosts", "known_hosts.old"}


def load_ignore_rules() -> list[str]:
    """Load relative-path ignore rules from SCAN_IGNORE_FILE.

    Rules:
    - blank/comment lines ignored
    - trailing slash => directory prefix ignore
    - otherwise exact relative path match
    """
    p = os.environ.get("SCAN_IGNORE_FILE", "").strip()
    if not p:
        return []

    ignore_file = Path(p)
    if not ignore_file.exists() or not ignore_file.is_file():
        return []

    rules: list[str] = []
    for raw in ignore_file.read_text("utf-8", errors="replace").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        rules.append(line)
    return rules


def is_ignored(rel_path: str, rules: list[str]) -> bool:
    for rule in rules:
        if rule.endswith("/"):
            if rel_path.startswith(rule):
                return True
        elif rel_path == rule:
            return True
    return False


def looks_binary(p: Path) -> bool:
    try:
        data = p.read_bytes()[:2048]
    except Exception:
        return True
    if b"\x00" in data:
        return True
    return False


def should_scan(p: Path) -> bool:
    if p.name in SKIP_FILE_NAMES:
        return False
    # Skip very large files
    try:
        if p.stat().st_size > 2_000_000:
            return False
    except FileNotFoundError:
        return False

    ext = p.suffix.lower()
    if ext not in SCAN_EXTS:
        # still scan extensionless small text files
        return False
    if looks_binary(p):
        return False
    return True


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: scan_secrets.py <dir>", file=sys.stderr)
        return 2

    root = Path(sys.argv[1]).resolve()
    if not root.exists() or not root.is_dir():
        print(f"Not a directory: {root}", file=sys.stderr)
        return 2

    findings: list[tuple[str, str, int, str]] = []
    ignore_rules = load_ignore_rules()

    for dirpath, dirnames, filenames in os.walk(root):
        # prune dirs
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIR_NAMES]
        for fn in filenames:
            p = Path(dirpath) / fn
            rel = str(p.relative_to(root))
            if is_ignored(rel, ignore_rules):
                continue
            if not should_scan(p):
                continue
            try:
                text = p.read_text("utf-8", errors="replace")
            except Exception:
                continue

            for label, rx in PATTERNS:
                for m in rx.finditer(text):
                    # approximate line number
                    line_no = text[: m.start()].count("\n") + 1
                    snippet = m.group(0)
                    if len(snippet) > 120:
                        snippet = snippet[:120] + "…"
                    findings.append((label, rel, line_no, snippet))

    if not findings:
        print("OK: no likely secrets found")
        return 0

    print("POTENTIAL SECRETS DETECTED — refusing to commit/push")
    print("Review and remove/redact these before syncing:")
    for label, rel, line_no, snippet in findings[:200]:
        print(f"- {label}: {rel}:{line_no}: {snippet}")

    if len(findings) > 200:
        print(f"… plus {len(findings) - 200} more")

    return 3


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/sync.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Export a curated subset of the OpenClaw workspace into a separate git repo and push.
#
# Required env:
#   SYNC_REMOTE   e.g. git@github.com:YOUR_ORG/YOUR_REPO.git
# Optional env:
#   WORKSPACE_DIR default: $HOME/.openclaw/workspace
#   SYNC_REPO_DIR      default: $WORKSPACE_DIR/openclaw-sync-repo

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=bootstrap.sh
source "$SCRIPT_DIR/bootstrap.sh"
openclaw_github_sync_load_env \
  WORKSPACE_DIR SYNC_REPO_DIR SYNC_REMOTE

WORKSPACE_DIR="${WORKSPACE_DIR:-$HOME/.openclaw/workspace}"
SYNC_REPO_DIR="${SYNC_REPO_DIR:-$WORKSPACE_DIR/openclaw-sync-repo}"
MANIFEST="$SCRIPT_DIR/../references/export-manifest.txt"
GROUPS_JSON="$SCRIPT_DIR/../references/groups.json"
SCAN_IGNORE_FILE="$SCRIPT_DIR/../references/secret-scan-ignore.txt"
SYNC_REMOTE="${SYNC_REMOTE:-}"

if [[ -z "$SYNC_REMOTE" ]]; then
  echo "SYNC_REMOTE is required" >&2
  exit 2
fi

mkdir -p "$SYNC_REPO_DIR"

if [[ ! -d "$SYNC_REPO_DIR/.git" ]]; then
  git -C "$SYNC_REPO_DIR" init
  git -C "$SYNC_REPO_DIR" branch -M main
  git -C "$SYNC_REPO_DIR" remote add origin "$SYNC_REMOTE"
fi

# Pull if remote has main already.
if git -C "$SYNC_REPO_DIR" ls-remote --exit-code --heads origin main >/dev/null 2>&1; then
  git -C "$SYNC_REPO_DIR" fetch origin main
  git -C "$SYNC_REPO_DIR" reset --hard origin/main
fi

# Export allowlisted files into SYNC_REPO_DIR.
# We rsync from workspace into sync dir, path by path.
while IFS= read -r path; do
  # strip comments/blank
  path="${path%%#*}"
  path="$(echo "$path" | xargs || true)"
  [[ -z "$path" ]] && continue

  src="$WORKSPACE_DIR/$path"
  if [[ -d "$src" ]]; then
    mkdir -p "$SYNC_REPO_DIR/$path"
    # Preserve directory paths exactly as listed in the manifest.
    rsync -a --delete --exclude '.git/' "$src/" "$SYNC_REPO_DIR/$path/"
  elif [[ -f "$src" ]]; then
    mkdir -p "$SYNC_REPO_DIR/$(dirname "$path")"
    rsync -a "$src" "$SYNC_REPO_DIR/$path"
  else
    echo "WARN: not found: $path" >&2
  fi

done < "$MANIFEST"

# Ensure we never accidentally commit workspace git metadata.
rm -rf "$SYNC_REPO_DIR/.git"/.openclaw 2>/dev/null || true

# Generate/update sync repo README from template + current change status.
README_TEMPLATE="$SCRIPT_DIR/../references/README_TEMPLATE.md"
README_GEN="$SCRIPT_DIR/generate_readme.py"
STATUS_FILE="$(mktemp)"
git -C "$SYNC_REPO_DIR" status --porcelain > "$STATUS_FILE"
if [[ -x "$README_GEN" ]] && [[ -f "$README_TEMPLATE" ]]; then
  "$README_GEN" "$SYNC_REPO_DIR" "$README_TEMPLATE" "$STATUS_FILE"
else
  echo "WARN: README generator/template missing; skipping README update" >&2
fi
rm -f "$STATUS_FILE"

# Secret scan (refuse to commit/push if likely secrets are present in the sync repo).
SCAN_SCRIPT="$SCRIPT_DIR/scan_secrets.py"
if [[ -x "$SCAN_SCRIPT" ]]; then
  set +e
  SCAN_OUT=$(SCAN_IGNORE_FILE="$SCAN_IGNORE_FILE" "$SCAN_SCRIPT" "$SYNC_REPO_DIR" 2>&1)
  SCAN_CODE=$?
  set -e
  echo "$SCAN_OUT"
  if [[ $SCAN_CODE -eq 3 ]]; then
    # Contract: exit 3 means secret-like material detected.
    exit 3
  elif [[ $SCAN_CODE -ne 0 ]]; then
    echo "WARN: secret scan failed (code $SCAN_CODE); refusing to commit" >&2
    exit 4
  fi
else
  echo "WARN: scan_secrets.py not found/executable; refusing to commit" >&2
  exit 4
fi

# Commit per group when there are changes.
if [[ -z "$(git -C "$SYNC_REPO_DIR" status --porcelain)" ]]; then
  echo "No changes to sync."
  exit 0
fi

# Use jq if available; fallback to single commit.
if command -v jq >/dev/null 2>&1; then
  mapfile -t group_names < <(jq -r '.groups[].name' "$GROUPS_JSON")

  for g in "${group_names[@]}"; do
    commit_msg=$(jq -r ".groups[] | select(.name==\"$g\") | .commitMessage" "$GROUPS_JSON")
    mapfile -t paths < <(jq -r ".groups[] | select(.name==\"$g\") | .paths[]" "$GROUPS_JSON")

    # Stage paths if they exist and have changes.
    staged_any=0
    for p in "${paths[@]}"; do
      if [[ -e "$SYNC_REPO_DIR/$p" ]]; then
        git -C "$SYNC_REPO_DIR" add -A -- "$p" || true
        staged_any=1
      fi
    done

    # If staging introduced something, commit it.
    if [[ $staged_any -eq 1 ]] && [[ -n "$(git -C "$SYNC_REPO_DIR" diff --cached --name-only)" ]]; then
      git -C "$SYNC_REPO_DIR" commit -m "$commit_msg" -m "$(date -u +%F\ %T) UTC"
    else
      # Reset index for this group so later groups can stage cleanly.
      git -C "$SYNC_REPO_DIR" reset
    fi
  done

  # Any remaining changes not covered by groups.
  if [[ -n "$(git -C "$SYNC_REPO_DIR" status --porcelain)" ]]; then
    git -C "$SYNC_REPO_DIR" add -A
    git -C "$SYNC_REPO_DIR" commit -m "Sync: misc" -m "$(date -u +%F\ %T) UTC"
  fi
else
  git -C "$SYNC_REPO_DIR" add -A
  git -C "$SYNC_REPO_DIR" commit -m "Sync context" -m "$(date -u +%F\ %T) UTC"
fi

git -C "$SYNC_REPO_DIR" push -u origin main
echo "Synced to $SYNC_REMOTE"
```

