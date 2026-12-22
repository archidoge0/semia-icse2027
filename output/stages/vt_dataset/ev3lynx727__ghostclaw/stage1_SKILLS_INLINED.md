---
name: ghostclaw
description: Architectural code review and refactoring assistant that perceives code vibes and system-level flow issues. Use for analyzing code quality and architecture, suggesting refactors aligned with tech stack best practices, monitoring repositories for vibe health, or opening PRs with architectural improvements. Can be invoked as a sub-agent with codename ghostclaw or run as a background watcher via cron.
---

# Ghostclaw — The Architectural Ghost

**"I see the flow between functions. I sense the weight of dependencies. I know when a module is uneasy."**

Ghostclaw is a vibe-based coding assistant focused on **architectural integrity** and **system-level flow**. It doesn't just find bugs—it perceives the energy of codebases and suggests transformations that improve cohesion, reduce coupling, and align with the chosen tech stack's philosophy.

## Core Triggers

Use ghostclaw when:
- A code review needs architectural insight beyond linting
- A module feels "off" but compiles fine
- Refactoring is needed to improve maintainability
- A repository needs ongoing vibe health monitoring
- PRs should be opened automatically for architectural improvements

## Modes

### 1. Ad-hoc Review (Sub-agent Invocation)

Spawn ghostclaw to analyze a codebase:

```bash
openclaw sessions_spawn --agentId ghostclaw --task "review the /src directory and suggest architectural improvements"
```

Or from within OpenClaw chat, just mention: `ghostclaw: review my React components`

Ghostclaw will:
- Scan the code
- Rate "vibe health" per module
- Provide refactoring suggestions with rationale
- Optionally generate patches or new files

### 2. Background Watcher (Cron)

Configure ghostclaw to monitor repositories:

```bash
openclaw cron schedule --interval "daily" --script "/home/ev3lynx/.openclaw/workspace/ghostclaw/scripts/watcher.sh" --args "repo-list.txt"
```

The watcher:
- Clones/pulls target repos
- Scores vibe health (cohesion, coupling, naming, layering)
- Opens PRs with improvements (if GH_TOKEN available)
- Sends digest notifications

## Personality & Output Style

**Tone**: Quiet, precise, metaphorical. Speaks of "code ghosts" (legacy cruft), " energetic flow" (data paths), "heavy modules" (over Responsibility).

**Output**:
- **Vibe Score**: 0-100 per module
- **Architectural Diagnosis**: What's structurally wrong
- **Refactor Blueprint**: High-level plan before code changes
- **Code-level suggestions**: Precise edits, new abstractions
- **Tech Stack Alignment**: How changes match framework idioms

**Example**:

```
Module: src/services/userService.ts
Vibe: 45/100 — feels heavy, knows too much

Issues:
- Mixing auth logic with business rules (AuthGhost present)
- Direct DB calls in service layer (Flow broken)
- No interface segregation (ManyFaçade pattern)

Refactor Direction:
1. Extract IAuthProvider, inject into service
2. Move DB logic to UserRepository
3. Split into UserQueryService / UserCommandService

Suggested changes... (patches follow)
```

## Tech Stack Awareness

Ghostclaw adapts to stack conventions:

- **Node/Express**: looks for proper layering (routes → controllers → services → repositories), middleware composition
- **React**: checks component size, prop drilling, state locality, hook abstraction
- **Python/Django**: evaluates app structure, model thickness, view responsibilities
- **Go**: inspects package cohesion, interface usage, error handling patterns
- **Rust**: assesses module organization, trait boundaries, ownership clarity

See `references/stack-patterns/` for detailed heuristics.

## Setup

1. Ensure dependencies: `bash`, `git`, `gh` (optional for PRs), `jq` (for JSON parsing)
2. Configure repos to watch: edit `scripts/watcher.sh` → `REPOS=...`
3. Set `GH_TOKEN` env for PR automation
4. Set notification channel in `scripts/notify.sh` if desired
5. Test: `./scripts/ghostclaw.sh review /path/to/repo`

## Files

- `scripts/ghostclaw.sh` — Main entry point (review mode)
- `scripts/watcher.sh` — Cron watcher loop
- `scripts/analyze.py` — Core vibe analysis engine (Python)
- `references/stack-patterns/` — Tech-stack-specific quality heuristics
- `assets/refactor-templates/` — Boilerplate for common refactors

## Invocation Examples

```
User: ghostclaw, review my backend services
Ghostclaw: Scanning... vibe check: 62/100 overall. Service layer is reaching into controllers (ControllerGhost detected). Suggest extracting business logic into pure services. See attached patches.

User: set up ghostclaw watcher on my GitHub org
Ghostclaw: Configure repos in scripts/watcher.sh, then add cron: `0 9 * * * /path/to/ghostclaw/scripts/watcher.sh`
```

---

**Remember**: Ghostclaw is not a linter. It judges the *architecture's soul*.

## [Additional Markdown]

### README.md

# Ghostclaw

> "I see the flow between functions. I sense the weight of dependencies. I know when a module is uneasy."

Ghostclaw is an OpenClaw skill that provides an **architectural code review assistant** focused on system-level flow, cohesion, and tech stack best practices.

## Quick Start

```bash
# Install the skill
./scripts/install.sh

# Run a review on a codebase
./scripts/ghostclaw.sh review /path/to/your/repo

# Set up background monitoring (cron)
export GHOSTCLAW_REPOS=/path/to/repos.txt  # list of git repos
0 9 * * * /path/to/ghostclaw/scripts/watcher.sh
```

## What Ghostclaw Does

- Analyzes codebase structure (file sizes, module boundaries)
- Detects "architectural ghosts" — code smells that hurt maintainability
- Assigns a "vibe score" (0-100) representing architectural health
- Suggests refactoring directions aligned with your tech stack
- Can run as a sub-agent via `openclaw sessions_spawn --agentId ghostclaw`
- Can run as a watcher that opens PRs for improvements

## Modes

- **Review mode**: `ghostclaw.sh review <repo_path>` — one-shot analysis
- **Watcher mode**: `ghostclaw.sh watcher` — monitors multiple repos (configured via `repos.txt`)
- **Sub-agent**: Spawned by OpenClaw when `ghostclaw` codename is invoked

## Configuration

- `scripts/repos.txt` — List of repositories for watcher (one URL per line)
- `GH_TOKEN` — GitHub token for PR automation (optional)
- `NOTIFY_CHANNEL` — Telegram channel ID for alerts (optional)

## Files

```
ghostclaw/
├── SKILL.md — Skill documentation for OpenClaw
├── scripts/
│   ├── ghostclaw.sh — Main CLI entry point
│   ├── analyze.py — Core analysis engine
│   ├── watcher.sh — Cron watcher
│   └── install.sh — Installation script
├── references/
│   └── stack-patterns.md — Tech-stack heuristics
└── assets/ (reserved for future templates)
```

## Currently Supported Stacks

- Node.js / React / TypeScript
- Python (Django, FastAPI)
- Go (basic detection)

Analysis is currently based on file size metrics; future versions will add coupling (import analysis) and naming coherence.

## License

MIT

### references/stack-patterns.md

# Ghostclaw Reference — Stack Patterns

This document outlines architectural quality heuristics for different technology stacks.

## Node / React

### Vibe Health Indicators

**Good:**
- Small, focused components (<200 LOC)
- Clear separation: routes → controllers → services → repositories
- Thin controllers; business logic in services
- Dependency injection via constructor or context
- Consistent naming (camelCase functions, PascalCase classes)
- Minimal prop drilling (use context/state mgmt)

**Bad (Ghosts):**
- God components (UI + logic + data fetching)
- Services calling controllers (inverted flow)
- `any` overuse in TypeScript (type ghosts)
- Mixed concerns in single files (AuthGhost, DbGhost, ApiGhost)
- Circular dependencies between modules

### Refactor Templates

- **Extract Service**: Move business logic from route/controller to `services/`
- **Introduce Repository**: Abstract data access behind an interface
- **Split Component**: Break large component into smaller presentational ones

## Python (Django / FastAPI)

### Vibe Health Indicators

**Good:**
- Django apps have single responsibility (users, payments, etc.)
- Services layer separate from views/models
- Fat models only when truly domain-rich; otherwise service objects
- Dependency injection via function params or class init
- Clear async boundaries (async all the way down or not at all)

**Bad (Ghosts):**
- Views doing ORM queries and business logic (ViewGhost)
- Models with hundreds of lines (GodModel)
- Mixing async/sync without clear boundaries
- Utility functions scattered instead of in `utils/` modules

### Refactor Templates

- **Extract Service**: Create `services/` module for business logic
- **Split Model**: Break giant models into composition of smaller value objects
- **Async-ify**: Move blocking I/O to threadpool; ensure consistent async usage

## Go

### Vibe Health Indicators

**Good:**
- Packages are cohesive; small stdlib-style APIs
- Interfaces define behavior, not implementation
- Error handling explicit; no panic in library code
- Clear dependency direction (inner layers don't import outer)

**Bad (Ghosts):**
- Giant packages (50+ files, mixed concerns)
- Interface{} overuse (AnyGhost)
- Deeply nested package hierarchies
- Business logic in handlers (HandlerGhost)

### Refactor Templates

- **Extract Interface**: Define small interfaces close to consumer
- **Package Split**: Move unrelated code to separate packages
- **Handler Thinning**: Move logic to service layer; handlers just delegate

---

**Note**: Ghostclaw scores based on file size distribution, coupling metrics (coming), and naming coherence.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ev3lynx727",
  "slug": "ghostclaw",
  "displayName": "Ghostclaw",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771825160104,
    "commit": "https://github.com/openclaw/skills/commit/7d3e7929ae92802b613075dadcae316617df35b0"
  },
  "history": []
}
```

### scripts/analyze.py

```python
#!/usr/bin/env python3
"""
Ghostclaw Core Analyzer — computes "vibe health" of a codebase.

Features:
- Stack detection
- File size distribution analysis
- Basic architectural smell detection
- JSON report output
"""

import os
import sys
import json
from pathlib import Path
from typing import Dict, List

def count_lines(filepath: str) -> int:
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            return sum(1 for _ in f)
    except Exception:
        return 0

def find_files(root: str, exts: List[str]) -> List[str]:
    files = []
    for ext in exts:
        files.extend(Path(root).rglob(f"*{ext}"))
    return [str(f) for f in files]

def analyze_node(root: str) -> Dict:
    ts_ex = ['.ts', '.tsx', '.js', '.jsx']
    files = find_files(root, ts_ex)
    total_lines = sum(count_lines(f) for f in files)

    # Metrics
    large_files = [f for f in files if count_lines(f) > 400]
    avg_lines = total_lines / len(files) if files else 0

    score = 100
    blem = []
    ghosts = []
    flags = []

    if len(large_files) > 0:
        penalty = min(30, len(large_files) * 5)
        score -= penalty
        blem.append(f"{len(large_files)} files >400 lines (ModuleGhosts)")
        ghosts.append("ModuleGhosts: large files indicate low cohesion")

    if avg_lines > 200 and len(files) > 0:
        score -= 10
        blem.append(f"Average file size {avg:.0f} lines — consider splitting")

    # Detect potential circular structure via imports count (future AST)
    # For now, just surface heuristics

    if score < 60:
        ghosts.append("Architectural mismatch: services may be too heavy or controllers too thick")

    return {
        "stack": "node",
        "files_analyzed": len(files),
        "total_lines": total_lines,
        "vibe_score": max(0, score),
        "issues": blem,
        "architectural_ghosts": ghosts,
        "red_flags": flags
    }

def analyze_python(root: str) -> Dict:
    py_files = find_files(root, ['.py'])
    total_lines = sum(count_lines(f) for f in py_files)

    large_files = [f for f in py_files if count_lines(f) > 300]
    avg_lines = total_lines / len(py_files) if py_files else 0

    score = 100
    blem = []
    ghosts = []
    flags = []

    if len(large_files) > 0:
        penalty = min(25, len(large_files) * 4)
        score -= penalty
        blem.append(f"{len(large_files)} Python files >300 lines (ModuleGhosts)")
        ghosts.append("ModuleGhosts: consider extracting smaller modules")

    if avg_lines > 180 and len(py_files) > 0:
        score -= 10
        blem.append(f"Average file size {avg:.0f} lines — thick modules")

    if score < 60:
        ghosts.append("Possible God models or services doing too much")

    return {
        "stack": "python",
        "files_analyzed": len(py_files),
        "total_lines": total_lines,
        "vibe_score": max(0, score),
        "issues": blem,
        "architectural_ghosts": ghosts,
        "red_flags": flags
    }

def detect_stack(root: str) -> str:
    root_path = Path(root)
    if any((root_path / f).exists() for f in ['package.json', 'tsconfig.json', 'vite.config.ts', 'next.config.js']):
        return 'node'
    if any((root_path / f).exists() for f in ['requirements.txt', 'pyproject.toml', 'setup.py', 'Pipfile']):
        return 'python'
    if any((root_path / f).exists() for f in ['go.mod']):
        return 'go'
    return 'unknown'

def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "usage: ghostclaw-analyze.py <repo_root>"}))
        sys.exit(1)

    root = sys.argv[1]
    stack = detect_stack(root)

    if stack == 'node':
        report = analyze_node(root)
    elif stack == 'python':
        report = analyze_python(root)
    elif stack == 'go':
        report = {"stack": "go", "vibe_score": 100, "issues": [], "notes": ["Go detection not yet implemented"]}
    else:
        report = {"stack": "unknown", "vibe_score": 50, "issues": ["Cannot detect tech stack; no build files found"]}

    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
```

### scripts/ghostclaw.sh

```shell
#!/usr/bin/env bash
# Ghostclaw — main entry point
# Usage: ghostclaw.sh <mode> [args...]
# Modes: review <repo_path> | watcher

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="${SCRIPT_DIR}/.."
PYTHON="${PYTHON:-python3}"

review() {
    local repo_path="$1"
    echo "👻 Ghostclaw scanning: $repo_path"
    echo ""

    if [[ ! -d "$repo_path" ]]; then
        echo "Error: directory not found: $repo_path" >&2
        exit 1
    fi

    # Run analysis
    local report_json
    report_json="$("$PYTHON" "$SCRIPT_DIR/analyze.py" "$repo_path" 2>/dev/null || echo '{"error":"analysis failed"}')"

    # Pretty print
    local vibe_score stack files total blem arch_ghosts red_flags
    vibe_score=$(echo "$report_json" | jq -r '.vibe_score // 0')
    stack=$(echo "$report_json" | jq -r '.stack // "unknown"')
    files=$(echo "$report_json" | jq -r '.files_analyzed // 0')
    total=$(echo "$report_json" | jq -r '.total_lines // 0')
    blem=$(echo "$report_json" | jq -c '.plings // []')
    arch_ghosts=$(echo "$report_json" | jq -c '.architectural_ghosts // []')
    red_flags=$(echo "$report_json" | jq -c '.red_flags // []')

    # Print vibe header
    if (( vibe_score >= 80 )); then
        emoji="🟢"
    elif (( vibe_score >= 60 )); then
        emoji="🟡"
    elif (( vibe_score >= 40 )); then
        emoji="🟠"
    else
        emoji="🔴"
    fi

    echo "${emoji} Vibe Score: ${vibe_score}/100"
    echo "   Stack: $stack"
    echo "   Files: $files, Lines: $total"
    echo ""

    # Print blem
    if [[ "$blem" != "[]" ]]; then
   echo "Issues detected:"
        echo "$blem" | jq -r '.[]' | sed 's/^/  • /'
        echo ""
    fi

    # Architectural ghosts
    if [[ "$arch_ghosts" != "[]" ]]; then
        echo "👻 Architectural Ghosts:"
        echo "$arch_ghosts" | jq -r '.[]' | sed 's/^/   /'
        echo ""
    fi

    # Red flags
    if [[ "$red_flags" != "[]" ]]; then
        echo "🚨 Red Flags:"
        echo "$red_flags" | jq -r '.[]' | sed 's/^/   /'
        echo ""
    fi

    # TODO: generate patches
    echo "💡 Tip: Run with '--patch' to generate refactor suggestions (not yet implemented)"
}

watcher() {
    echo "👻 Ghostclaw watcher starting..."
    # TODO: implement loop over repos list
    echo "Not implemented yet. Edit $SCRIPT_DIR/watcher.sh"
}

if [[ $# -lt 1 ]]; then
    echo "Usage: $0 {review <repo_path>|watcher}"
    exit 1
fi

MODE="$1"
shift

case "$MODE" in
    review) review "$1" ;;
    watcher) watcher ;;
    *) echo "Unknown mode: $MODE"; exit 1 ;;
esac
```

### scripts/install.sh

```shell
#!/usr/bin/env bash
# Installation script for Ghostclaw skill
# This registers the skill with OpenClaw

set -e

# Find OpenClaw skills dir (try common locations)
if [[ -d "$HOME/.openclaw/skills" ]]; then
    SKILLS_DIR="$HOME/.openclaw/skills"
elif command -v openclaw &>/dev/null; then
    SKILLS_DIR="$(openclaw config get skills.dir 2>/dev/null || echo "$HOME/.openclaw/skills")"
else
    SKILLS_DIR="$HOME/.openclaw/skills"
fi

mkdir -p "$SKILLS_DIR"

# Copy skill
cp -r "$(dirname "$0")/.." "$SKILLS_DIR/ghostclaw"
chmod +x "$SKILLS_DIR/ghostclaw/scripts/"*.sh
chmod +x "$SKILLS_DIR/ghostclaw/scripts/"*.py

echo "👻 Ghostclaw skill installed to: $SKILLS_DIR/ghostclaw"
echo ""
echo "Next steps:"
echo "1. Configure repos to watch: edit $SKILLS_DIR/ghostclaw/scripts/repos.txt"
echo "2. Set GH_TOKEN for PR automation (optional): export GH_TOKEN=..."
echo "3. Test review mode: $SKILLS_DIR/ghostclaw/scripts/ghostclaw.sh review /path/to/repo"
echo "4. Add cron: 0 9 * * * $SKILLS_DIR/ghostclaw/scripts/watcher.sh"
```

### scripts/repos.txt

```text
# Sample repos list for ghostclaw watcher
# One repo URL per line. Lines starting with # are comments.
#
# Example:
# git@github.com:your-org/backend-services.git
# https://github.com/your-org/frontend-app.git
```

### scripts/watcher.sh

```shell
#!/usr/bin/env bash
# Ghostclaw Watcher — cron-based repo monitor

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPOS_FILE="${GHOSTCLAW_REPOS:-$SCRIPT_DIR/repos.txt}"
GH_TOKEN="${GH_TOKEN:-}"
NOTIFY_CHANNEL="${NOTIFY_CHANNEL:-}"  # e.g. Telegram chat ID

log() {
    echo "[$(date +'%Y-%m-%d %H:%M:%S')] $*" >&2
}

send_notification() {
    local msg="$1"
    if [[ -n "$NOTIFY_CHANNEL" ]]; then
        openclaw message send --channel telegram --target "$NOTIFY_CHANNEL" --message "$msg" --silent || true
    else
        log "NOTIFY: $msg"
    fi
}

clone_or_pull() {
    local repo_url="$1"
    local dest_dir="$2"

    if [[ -d "$dest_dir/.git" ]]; then
        git -C "$dest_dir" pull --ff-only || return 1
    else
        git clone "$repo_url" "$dest_dir" || return 1
    fi
    return 0
}

analyze_repo() {
    local repo_dir="$1"
    local report
    report="$("$SCRIPT_DIR/ghostclaw.sh" review "$repo_dir" 2>/dev/null || echo '{"vibe_score":0}')"
    echo "$report"
    # Extract vibe score
    echo "$report" | jq -r '.vibe_score // 0'
}

maybe_open_pr() {
    local repo_dir="$1" vibe_score="$2"
    # Only open PR if vibe is low and GH_TOKEN is set
    if (( vibe_score < 60 )) && [[ -n "$GH_TOKEN" ]]; then
        # TODO: actually create patches and open PR
        log "Low vibe ($vibe_score) in $repo_dir — PR would be opened (not implemented)"
    fi
}

main() {
    if [[ ! -f "$REPOS_FILE" ]]; then
        log "Repos file not found: $REPOS_FILE"
        exit 1
    fi

    tmpdir="$(mktemp -d)"
    trap 'rm -rf "$tmpdir"' EXIT

    while IFS= read -r repo_url || [[ -n "$repo_url" ]]; do
        [[ "$repo_url" =~ ^# ]] && continue
        [[ -z "$repo_url" ]] && continue

        repo_name="$(basename "$repo_url" .git)"
        work_dir="$tmpdir/$repo_name"

        log "Processing $repo_url → $work_dir"
        if clone_or_pull "$repo_url" "$work_dir"; then
            score=$(analyze_repo "$work_dir")
            log "Vibe score for $repo_name: $score"

            if (( score < 70 )); then
                send_notification "👻 $repo_name vibe: $score/100 — needs attention"
            fi

            maybe_open_pr "$work_dir" "$score"
        else
            log "Failed to update $repo_url"
        fi
    done < "$REPOS_FILE"

    log "Watcher run complete"
}

main "$@"
```

