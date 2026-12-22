---
name: toolguard-daemon-control
description: Manage long-running processes as macOS launchd services. Use when asked to start, stop, restart, check status of, or manage background services/daemons. Handles launchd plist creation, service lifecycle, and log access. Use this instead of background exec for any process that should persist beyond the current session.
---

# toolguard-daemon-control

Manage any executable as a persistent macOS launchd user agent.

## Overview

Services are installed as `~/Library/LaunchAgents/ai.toolguard.<name>.plist` and run as user-level launch agents. They auto-restart on failure and log to `~/Library/Logs/toolguard/`.

## Scripts

All scripts are in `scripts/` relative to this skill's directory. Run them with `bash`.

### install.sh — Create and start a service

```bash
bash scripts/install.sh <service-name> <command> [args...] [--workdir <dir>] [--env KEY=VALUE ...]
```

- `service-name`: Short identifier (e.g., `toolguard-proxy`). Used in plist filename and log paths.
- `command`: Absolute path to the executable.
- `args`: Arguments passed to the command.
- `--workdir <dir>`: Working directory for the process (default: `$HOME`).
- `--env KEY=VALUE`: Environment variables (repeatable).

Example:
```bash
bash scripts/install.sh toolguard-proxy /usr/local/go/bin/go run ./cmd/server --config toolguard.dev.yaml --workdir ~/Documents/toolguard
```

### uninstall.sh — Stop and remove a service

```bash
bash scripts/uninstall.sh <service-name>
```

Unloads the service and removes the plist file. Logs are preserved.

### status.sh — Check service status

```bash
bash scripts/status.sh [service-name]
```

Without arguments, lists all `ai.toolguard.*` services. With a name, shows detailed status for that service.

### logs.sh — View service logs

```bash
bash scripts/logs.sh <service-name> [--follow] [--lines <n>]
```

Shows stdout and stderr logs. Default: last 50 lines.

### list.sh — List all managed services

```bash
bash scripts/list.sh
```

Lists all installed `ai.toolguard.*` services with their running state.

## Notes

- Services run as the current user (no sudo required).
- Services auto-restart on crash (`KeepAlive = true`).
- To run a Go project, use the compiled binary path or wrap in a shell script — launchd does not support `go run` directly. Use `go build` first, then point to the binary.
- Log directory: `~/Library/Logs/toolguard/<service-name>/`
- Plist location: `~/Library/LaunchAgents/ai.toolguard.<service-name>.plist`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "johnnylambada",
  "slug": "toolguard-daemon-control",
  "displayName": "toolguard-daemon-control",
  "latest": {
    "version": "0.0.1",
    "publishedAt": 1771049047988,
    "commit": "https://github.com/openclaw/skills/commit/1f46dc045d4c79cd8bdde10042d4dc5871cbe0ed"
  },
  "history": []
}
```

### scripts/install.sh

```shell
#!/bin/bash
set -euo pipefail

# install.sh — Install an executable as a macOS launchd user agent
# Usage: install.sh <service-name> <command> [args...] [--workdir <dir>] [--env KEY=VALUE ...]

usage() {
  echo "Usage: $0 <service-name> <command> [args...] [--workdir <dir>] [--env KEY=VALUE ...]"
  exit 1
}

[[ $# -lt 2 ]] && usage

SERVICE_NAME="$1"; shift
LABEL="ai.toolguard.${SERVICE_NAME}"
PLIST_DIR="$HOME/Library/LaunchAgents"
PLIST_PATH="${PLIST_DIR}/${LABEL}.plist"
LOG_DIR="$HOME/Library/Logs/toolguard/${SERVICE_NAME}"
WORKDIR="$HOME"

# Parse command, args, and options
COMMAND=""
ARGS=()
ENV_VARS=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    --workdir)
      WORKDIR="$2"; shift 2 ;;
    --env)
      ENV_VARS+=("$2"); shift 2 ;;
    *)
      if [[ -z "$COMMAND" ]]; then
        COMMAND="$1"
      else
        ARGS+=("$1")
      fi
      shift ;;
  esac
done

[[ -z "$COMMAND" ]] && usage

# Resolve command to absolute path
if [[ "$COMMAND" != /* ]]; then
  RESOLVED=$(which "$COMMAND" 2>/dev/null || true)
  if [[ -n "$RESOLVED" ]]; then
    COMMAND="$RESOLVED"
  else
    echo "Error: Cannot resolve '$COMMAND' to an absolute path."
    exit 1
  fi
fi

# Expand workdir
WORKDIR=$(eval echo "$WORKDIR")

# Create directories
mkdir -p "$PLIST_DIR" "$LOG_DIR"

# Unload existing service if present
if launchctl list "$LABEL" &>/dev/null; then
  echo "Unloading existing service ${LABEL}..."
  launchctl unload "$PLIST_PATH" 2>/dev/null || true
fi

# Build ProgramArguments
PROGRAM_ARGS="    <array>
      <string>${COMMAND}</string>"
for arg in "${ARGS[@]}"; do
  PROGRAM_ARGS+="
      <string>${arg}</string>"
done
PROGRAM_ARGS+="
    </array>"

# Build EnvironmentVariables section
ENV_SECTION=""
if [[ ${#ENV_VARS[@]} -gt 0 ]]; then
  ENV_SECTION="    <key>EnvironmentVariables</key>
    <dict>"
  for env_pair in "${ENV_VARS[@]}"; do
    KEY="${env_pair%%=*}"
    VALUE="${env_pair#*=}"
    ENV_SECTION+="
      <key>${KEY}</key>
      <string>${VALUE}</string>"
  done
  ENV_SECTION+="
    </dict>"
fi

# Write plist
cat > "$PLIST_PATH" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>${LABEL}</string>
    <key>ProgramArguments</key>
${PROGRAM_ARGS}
    <key>WorkingDirectory</key>
    <string>${WORKDIR}</string>
    <key>StandardOutPath</key>
    <string>${LOG_DIR}/stdout.log</string>
    <key>StandardErrorPath</key>
    <string>${LOG_DIR}/stderr.log</string>
    <key>KeepAlive</key>
    <true/>
    <key>RunAtLoad</key>
    <true/>
${ENV_SECTION}
</dict>
</plist>
EOF

# Load and start service
launchctl load "$PLIST_PATH"

echo "Service '${SERVICE_NAME}' installed and started."
echo "  Label:  ${LABEL}"
echo "  Plist:  ${PLIST_PATH}"
echo "  Logs:   ${LOG_DIR}/"
echo "  Status: $(launchctl list "$LABEL" 2>/dev/null | head -1 || echo 'unknown')"
```

### scripts/list.sh

```shell
#!/bin/bash
set -euo pipefail

# list.sh — List all managed toolguard services
# Usage: list.sh

PLIST_DIR="$HOME/Library/LaunchAgents"
FOUND=false

for plist in "$PLIST_DIR"/ai.toolguard.*.plist; do
  [[ -f "$plist" ]] || continue
  FOUND=true

  LABEL=$(basename "$plist" .plist)
  SERVICE_NAME="${LABEL#ai.toolguard.}"

  if launchctl list "$LABEL" &>/dev/null; then
    STATE="running"
  else
    STATE="stopped"
  fi

  printf "%-30s %s\n" "$SERVICE_NAME" "$STATE"
done

if [[ "$FOUND" == "false" ]]; then
  echo "No toolguard services installed."
fi
```

### scripts/logs.sh

```shell
#!/bin/bash
set -euo pipefail

# logs.sh — View service logs
# Usage: logs.sh <service-name> [--follow] [--lines <n>]

[[ $# -lt 1 ]] && { echo "Usage: $0 <service-name> [--follow] [--lines <n>]"; exit 1; }

SERVICE_NAME="$1"; shift
LOG_DIR="$HOME/Library/Logs/toolguard/${SERVICE_NAME}"
LINES=50
FOLLOW=false

while [[ $# -gt 0 ]]; do
  case "$1" in
    --follow|-f) FOLLOW=true; shift ;;
    --lines|-n) LINES="$2"; shift 2 ;;
    *) shift ;;
  esac
done

if [[ ! -d "$LOG_DIR" ]]; then
  echo "No logs found for service '${SERVICE_NAME}'."
  exit 1
fi

echo "=== stdout (${LOG_DIR}/stdout.log) ==="
if [[ "$FOLLOW" == "true" ]]; then
  tail -n "$LINES" -f "$LOG_DIR/stdout.log" 2>/dev/null &
  STDOUT_PID=$!
  echo ""
  echo "=== stderr (${LOG_DIR}/stderr.log) ==="
  tail -n "$LINES" -f "$LOG_DIR/stderr.log" 2>/dev/null
  kill $STDOUT_PID 2>/dev/null || true
else
  tail -n "$LINES" "$LOG_DIR/stdout.log" 2>/dev/null || echo "  (empty)"
  echo ""
  echo "=== stderr (${LOG_DIR}/stderr.log) ==="
  tail -n "$LINES" "$LOG_DIR/stderr.log" 2>/dev/null || echo "  (empty)"
fi
```

### scripts/status.sh

```shell
#!/bin/bash
set -euo pipefail

# status.sh — Check service status
# Usage: status.sh [service-name]

if [[ $# -ge 1 ]]; then
  LABEL="ai.toolguard.${1}"
  PLIST_PATH="$HOME/Library/LaunchAgents/${LABEL}.plist"

  if [[ ! -f "$PLIST_PATH" ]]; then
    echo "Service '${1}' is not installed."
    exit 1
  fi

  echo "Service: ${1}"
  echo "Label:   ${LABEL}"
  echo "Plist:   ${PLIST_PATH}"

  if launchctl list "$LABEL" &>/dev/null; then
    echo "State:   running"
    launchctl list "$LABEL" 2>/dev/null
  else
    echo "State:   stopped"
  fi

  LOG_DIR="$HOME/Library/Logs/toolguard/${1}"
  if [[ -d "$LOG_DIR" ]]; then
    echo ""
    echo "Last 5 lines of stderr:"
    tail -5 "$LOG_DIR/stderr.log" 2>/dev/null || echo "  (no stderr log)"
  fi
else
  # Show all toolguard services
  echo "All ai.toolguard.* services:"
  echo ""
  launchctl list | grep "ai\.toolguard\." || echo "  (none found)"
fi
```

### scripts/uninstall.sh

```shell
#!/bin/bash
set -euo pipefail

# uninstall.sh — Stop and remove a launchd user agent
# Usage: uninstall.sh <service-name>

[[ $# -lt 1 ]] && { echo "Usage: $0 <service-name>"; exit 1; }

SERVICE_NAME="$1"
LABEL="ai.toolguard.${SERVICE_NAME}"
PLIST_PATH="$HOME/Library/LaunchAgents/${LABEL}.plist"

if [[ ! -f "$PLIST_PATH" ]]; then
  echo "Error: Service '${SERVICE_NAME}' not found (no plist at ${PLIST_PATH})"
  exit 1
fi

echo "Unloading service '${SERVICE_NAME}'..."
launchctl unload "$PLIST_PATH" 2>/dev/null || true

rm -f "$PLIST_PATH"
echo "Service '${SERVICE_NAME}' uninstalled."
echo "Logs preserved at: ~/Library/Logs/toolguard/${SERVICE_NAME}/"
```

