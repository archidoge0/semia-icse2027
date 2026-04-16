---
name: cc
description: Short slash command wrapper for Claude relay sessions. Provides /cc commands like /cc on <project>, /cc tail, /cc off, and /cc <message> to interact with Claude Code through Telegram or other chat channels.
metadata: {"openclaw":{"emoji":"⚡","requires":{"bins":["tmux","claude"],"skills":["claude-relay"]}}}
---

# cc — Claude Code Quick Commands

A chat-friendly frontend for the `claude-relay` skill. Designed for Telegram and other messaging channels where typing full relay commands is cumbersome.

**Requires**: `claude-relay` skill must be installed.

## Script

Always execute the wrapper script:

```bash
{baseDir}/scripts/cc.sh <raw-args>
```

## Command reference

| Command | Action |
|---------|--------|
| `projects` / `list` | List available projects from map + project root |
| `on <project>` / `start <project>` | Start or reuse Claude session (supports fuzzy match) |
| `off [project]` / `stop [project]` | Stop session (default: last project) |
| `tail [project] [lines]` | Print recent output (default: 120 lines) |
| `status` | List active relay sessions |
| `<any text>` | Send as message to current project session |

When sending a message, if the first word resolves to a project alias with an active session, it's treated as an explicit project target with the rest as the message.

After sending a message, the script auto-waits and tails output. No need to manually tail.

## Relay mode (auto-forward)

Once a session is started (`on <project>`), enter **relay mode**:

- ALL subsequent user messages are automatically forwarded to Claude Code (no prefix needed).
- Agent acts as a pure passthrough: forward message → wait for output → return raw output. No added commentary.
- Relay mode ends when `off` is received or `/cc` menu is invoked.
- The `>> <text>` prefix still works as explicit send (strip the prefix), but is not required.
- Exception: messages that are clearly cc commands (`tail`, `off`, `status`, `projects`, `/cc`) are handled as commands, NOT forwarded.
- **No narration**: Do NOT add commentary, status text, or filler.
- **No progress messages**: Never send intermediate updates like "thinking...", "still processing...", etc.
- **Only message when**: (a) a user decision is needed, (b) the FINAL result is ready, or (c) something actually failed.
- **Batch updates**: For long processes with multiple steps, wait for the final outcome and send ONE summary.
- **Choices → Buttons**: When Claude Code output contains a numbered choice menu, convert to inline buttons with `callback_data` format `cc:reply:<number>`.
- **Long output**: If output is very long, summarize key points and offer a full tail button.

## Interactive buttons (Telegram)

When the platform supports inline buttons:

1. `/cc` (no args) → show action menu:
   - Row 1: [📋 Projects] [📊 Status]
   - Row 2: [⏹ Off]

2. `/cc on` (no project) → show project picker from projects.map

3. After successful `on <project>` → show: [📤 Tail] [⏹ Off]

4. Callback data format: `cc:on:<project>`, `cc:projects`, `cc:status`, `cc:tail`, `cc:off`

Use the `message` tool with `buttons` parameter for inline button menus.

## Critical: No duplicate messages

When using the `message` tool to send buttons/menus:
1. Do NOT write ANY text before or after the tool call
2. Your ENTIRE response must be: tool call → `NO_REPLY`
3. Any text you write becomes a SEPARATE visible message

## Environment variables

| Variable | Default | Description |
|----------|---------|-------------|
| `CLAUDE_RELAY_DIR` | (auto-detected) | Path to claude-relay skill directory |
| `CLAUDE_RELAY_ROOT` | `$HOME/projects` | Root directory for project discovery |
| `CLAUDE_RELAY_MAP` | `<relay-skill-dir>/projects.map` | Path to project alias map file |

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "artwalker",
  "slug": "cc",
  "displayName": "CC - Claude Code Telegram Controller",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771895407089,
    "commit": "https://github.com/openclaw/skills/commit/322a98559c489f2763c76be51e90db3d96d6a232"
  },
  "history": []
}
```

### scripts/cc.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# === Binary discovery (override via env) ===
BASH_BIN="${BASH_BIN:-$(command -v bash 2>/dev/null || true)}"
TMUX="${TMUX:-$(command -v tmux 2>/dev/null || true)}"
FIND="${FIND:-$(command -v find 2>/dev/null || true)}"
SORT="${SORT:-$(command -v sort 2>/dev/null || true)}"
AWK="${AWK:-$(command -v awk 2>/dev/null || true)}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Locate relay.sh: env > sibling skill dir > managed skills
find_relay() {
  # 1. Explicit env
  if [[ -n "${CLAUDE_RELAY_DIR:-}" ]]; then
    local candidate="${CLAUDE_RELAY_DIR}/scripts/relay.sh"
    [[ -f "${candidate}" ]] && { echo "${candidate}"; return 0; }
  fi

  # 2. Sibling skill directory (workspace or managed layout)
  local sibling
  sibling="$(cd "${SCRIPT_DIR}/../../claude-relay/scripts" 2>/dev/null && pwd)/relay.sh"
  [[ -f "${sibling}" ]] && { echo "${sibling}"; return 0; }

  # 3. OpenClaw managed skills directory
  local state_dir="${OPENCLAW_STATE_DIR:-${XDG_STATE_HOME:-$HOME/.local/state}/openclaw}"
  for search_dir in "${state_dir}/workspace/skills" "${state_dir}/skills"; do
    local managed="${search_dir}/claude-relay/scripts/relay.sh"
    [[ -f "${managed}" ]] && { echo "${managed}"; return 0; }
  done

  return 1
}

RELAY="$(find_relay)" || {
  echo "claude-relay skill not found. Install it first: openclaw skills install claude-relay" >&2
  exit 2
}

# Locate projects.map from relay skill dir
RELAY_SKILL_DIR="$(cd "$(dirname "${RELAY}")/.." && pwd)"
MAP_FILE="${CLAUDE_RELAY_MAP:-${RELAY_SKILL_DIR}/projects.map}"
PROJECT_ROOT="${CLAUDE_RELAY_ROOT:-${HOME}/projects}"

first="${1:-}"
shift || true

run_relay() {
  ${BASH_BIN} "${RELAY}" "$@"
}

generate_project_pairs() {
  {
    if [[ -f "${MAP_FILE}" ]]; then
      ${AWK} -F'=' '
        /^[[:space:]]*#/ { next }
        /^[[:space:]]*$/ { next }
        {
          k=$1
          v=substr($0, index($0, "=")+1)
          gsub(/^[[:space:]]+|[[:space:]]+$/, "", k)
          gsub(/^[[:space:]]+|[[:space:]]+$/, "", v)
          if (k != "" && v != "") print k "|" v
        }
      ' "${MAP_FILE}"
    fi

    if [[ -d "${PROJECT_ROOT}" ]]; then
      ${FIND} "${PROJECT_ROOT}" -mindepth 1 -maxdepth 1 -type d ! -name '.*' -printf '%f|%p\n' 2>/dev/null
    fi
  } | ${AWK} -F'|' '
      NF >= 2 && $1 != "" && $2 != "" {
        key=tolower($1)
        if (!seen[key]++) print $1 "|" $2
      }
    '
}

list_projects() {
  local lines
  lines="$(generate_project_pairs | ${SORT} -f || true)"
  if [[ -z "${lines}" ]]; then
    echo "no projects found"
    return 0
  fi
  echo "available projects:"
  while IFS='|' read -r alias path; do
    [[ -n "${alias}" && -n "${path}" ]] || continue
    printf ' - %-22s %s\n' "${alias}" "${path}"
  done <<< "${lines}"
}

resolve_project_keyword() {
  local key="${1:-}"
  [[ -n "${key}" ]] || return 1

  if [[ "${key}" == /* ]]; then
    [[ -d "${key}" ]] || {
      echo "directory not found: ${key}" >&2
      return 1
    }
    echo "${key}"
    return 0
  fi

  # Exact alias match (case-sensitive)
  local exact
  exact="$(generate_project_pairs | ${AWK} -F'|' -v k="${key}" '$1==k {print $2; exit}')"
  if [[ -n "${exact}" ]]; then
    echo "${exact}"
    return 0
  fi

  # Case-insensitive exact alias match
  mapfile -t exact_ci < <(generate_project_pairs | ${AWK} -F'|' -v k="${key,,}" 'tolower($1)==k {print $2}')
  if (( ${#exact_ci[@]} == 1 )); then
    echo "${exact_ci[0]}"
    return 0
  fi
  if (( ${#exact_ci[@]} > 1 )); then
    echo "ambiguous project key '${key}'" >&2
    return 1
  fi

  # Fuzzy alias/path contains
  mapfile -t fuzzy < <(generate_project_pairs | ${AWK} -F'|' -v k="${key,,}" 'index(tolower($1),k)>0 || index(tolower($2),k)>0 {print $1 "|" $2}')
  if (( ${#fuzzy[@]} == 1 )); then
    echo "${fuzzy[0]#*|}"
    return 0
  fi
  if (( ${#fuzzy[@]} > 1 )); then
    echo "ambiguous project '${key}', candidates:" >&2
    for row in "${fuzzy[@]}"; do
      local a p
      a="${row%%|*}"
      p="${row#*|}"
      printf ' - %-22s %s\n' "${a}" "${p}" >&2
    done
    return 1
  fi

  return 1
}

case "${first}" in
  projects|list)
    list_projects
    ;;
  on|start)
    keyword="${1:-}"
    [[ -n "${keyword}" ]] || { echo "usage: /cc on <project-or-keyword>" >&2; exit 1; }
    resolved="$(resolve_project_keyword "${keyword}")" || exit 1
    run_relay start "${resolved}"
    ;;
  off|stop)
    # project optional; relay defaults to last project
    if [[ $# -gt 0 ]]; then
      if resolved="$(resolve_project_keyword "$1" 2>/dev/null)"; then
        run_relay stop "${resolved}"
      else
        run_relay stop "$1"
      fi
    else
      run_relay stop
    fi
    ;;
  tail)
    if [[ $# -eq 0 ]]; then
      run_relay tail "" 120
    elif [[ $# -eq 1 ]]; then
      # Could be project keyword or lines
      if [[ "$1" =~ ^[0-9]+$ ]]; then
        run_relay tail "" "$1"
      else
        if resolved="$(resolve_project_keyword "$1" 2>/dev/null)"; then
          run_relay tail "${resolved}" 120
        else
          run_relay tail "$1" 120
        fi
      fi
    else
      target="$1"
      lines="$2"
      if resolved="$(resolve_project_keyword "${target}" 2>/dev/null)"; then
        run_relay tail "${resolved}" "${lines}"
      else
        run_relay tail "${target}" "${lines}"
      fi
    fi
    ;;
  status)
    run_relay status
    ;;
  "")
    echo "usage: /cc on <project> | /cc projects | /cc tail [project] [lines] | /cc off [project] | /cc <message>" >&2
    exit 1
    ;;
  *)
    # Default send mode:
    # - If first token resolves to an ACTIVE project session, use it as explicit target.
    # - Else send full raw text to last project session.
    if resolved="$(resolve_project_keyword "${first}" 2>/dev/null)"; then
      if session_name="$(${BASH_BIN} "${RELAY}" session "${resolved}" 2>/dev/null)" && ${TMUX} has-session -t "${session_name}" 2>/dev/null; then
        msg="$*"
        [[ -n "${msg}" ]] || { echo "message required after project name" >&2; exit 1; }
        run_relay send "${resolved}" "${msg}"
        exit 0
      fi
    fi

    msg="${first}"
    if [[ $# -gt 0 ]]; then
      msg+=" $*"
    fi
    run_relay send "" "${msg}"
    ;;
esac
```

