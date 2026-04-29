---
name: peaq-robotics
description: Core peaq-robotics-ros2 runtime for OpenClaw. Start/stop ROS 2 nodes and call DID, storage, and access-control services. Use when requests are about running an existing peaq ROS2 workspace (not installing/building or sending funds).
metadata: {"openclaw":{"emoji":"robot","requires":{"bins":["ros2","python3"],"env":["PEAQ_ROS2_ROOT"]}}}
---

# peaq-robotics (Core)

## What this skill is

Use this skill when a machine already has a working `peaq-robotics-ros2` workspace and you want OpenClaw to run core ROS 2 nodes and call peaq services:
- DID create/read
- Storage add/read
- Access role/permission operations

## What this skill intentionally does NOT do

To keep this skill low-risk and easier to approve in registries, core excludes:
- repo clone/build automation
- value transfer commands
- tether wallet operations
- runtime expansion of trusted setup/json roots via env overrides

If you need install/bootstrap/funding automation, use the companion admin skill (`peaq-robotics-admin`).

## Required prerequisites

Before using core commands, make sure these are already true:
- ROS 2 is installed and `ros2` works.
- `peaq-robotics-ros2` workspace is already present and built.
- `PEAQ_ROS2_ROOT` points to that repo.
- Config YAML exists (either:
  - set `PEAQ_ROS2_CONFIG_YAML`, or
  - use default `<PEAQ_ROS2_ROOT>/peaq_ros2_examples/config/peaq_robot.yaml`).
- ROS environment is already initialized externally for the current shell/session.

## Manual setup guide (no installer script required)

Do the repo clone/build/config steps manually outside this skill using upstream peaq-robotics-ros2 docs, then set env for OpenClaw runtime:

```bash
export PEAQ_ROS2_ROOT="$HOME/peaq-robotics-ros2"
# optional
export PEAQ_ROS2_CONFIG_YAML="$HOME/peaq-robotics-ros2/peaq_ros2_examples/config/peaq_robot.yaml"
```

## If users want their own custom helper script

Tell them to create their own wrapper with only required setup and explicit config:

```bash
#!/usr/bin/env bash
set -euo pipefail
ros2 run peaq_ros2_core core_node --ros-args -p config.yaml_path:="$PEAQ_ROS2_CONFIG_YAML"
```

They can then run this directly, or still use this skill's commands for service calls.

## Core commands

Node lifecycle:
- `{baseDir}/scripts/peaq_ros2.sh core-start`
- `{baseDir}/scripts/peaq_ros2.sh core-configure`
- `{baseDir}/scripts/peaq_ros2.sh core-activate`
- `{baseDir}/scripts/peaq_ros2.sh core-stop`

Identity:
- `{baseDir}/scripts/peaq_ros2.sh did-create`
- `{baseDir}/scripts/peaq_ros2.sh did-create '{"type":"robot"}'`
- `{baseDir}/scripts/peaq_ros2.sh did-create @/path/to/file.json`
- `{baseDir}/scripts/peaq_ros2.sh did-read`

Storage:
- `{baseDir}/scripts/peaq_ros2.sh store-add sensor_data '{"temp":25.5}' FAST`
- `{baseDir}/scripts/peaq_ros2.sh store-read sensor_data`

Access control:
- `{baseDir}/scripts/peaq_ros2.sh access-create-role operator 'Robot operator'`
- `{baseDir}/scripts/peaq_ros2.sh access-create-permission move_robot`
- `{baseDir}/scripts/peaq_ros2.sh access-assign-permission move_robot operator`
- `{baseDir}/scripts/peaq_ros2.sh access-grant-role operator did:peaq:<address>`

Identity card helpers:
- `{baseDir}/scripts/peaq_ros2.sh identity-card-json [name] [roles_csv] [endpoints_json] [metadata_json]`
- `{baseDir}/scripts/peaq_ros2.sh identity-card-did-create [name] [roles_csv] [endpoints_json] [metadata_json]`
- `{baseDir}/scripts/peaq_ros2.sh identity-card-did-read`

Funding request (message template only, no transfer):
- `{baseDir}/scripts/peaq_ros2.sh fund-request [amount] [reason]`

## Behavior and safety notes

- This skill does not source ROS setup scripts itself; environment initialization must be done externally.
- `@/path/file.json` inputs are restricted to built-in roots:
  - skill folder
  - `PEAQ_ROS2_ROOT`
  - workspace `.peaq_robot`
- JSON arguments are parsed/validated before ROS 2 service calls.
- Service payloads are passed as JSON objects to `ros2 service call` (no shell YAML interpolation).

## One-line human prompts

- "Start peaq robotics core and create my DID. If I need funds, give me a one-line funding request."
- "Read my DID, store this JSON as `agent_state`, then read it back."
- "Create role `operator`, create permission `move_robot`, assign it, and show the response."

## Deep reference

For full service names and fields, see:
- `references/peaq_ros2_services.md`

## [Additional Markdown]

### references/peaq_ros2_services.md

# peaq-robotics-ros2 service map (quick reference)

## Node startup (typical)

- Core node (lifecycle): `core-start` -> `core-configure` -> `core-activate`
- Storage bridge: `storage-start`
- Events node (optional): `events-start`
- Humanoid bridge (optional): `humanoid-start`

All start commands in this skill map to:

- `ros2 run peaq_ros2_core core_node --ros-args -p config.yaml_path:=<config>`
- `ros2 run peaq_ros2_core storage_bridge_node --ros-args -p config.yaml_path:=<config>`
- `ros2 run peaq_ros2_core events_node --ros-args -p config.yaml_path:=<config>`
- `ros2 run peaq_ros2_humanoids humanoid_bridge_node --ros-args -p config.yaml_path:=<config>`

## Core node services

Node namespace is `/peaq_core_node` by default.

- DID create: `/peaq_core_node/identity/create` (IdentityCreate)
  - Request: `{metadata_json: '{"type":"robot"}'}` (default metadata if omitted)
  - If `metadata_json` looks like a DID document (id/controller/services/verificationMethods/authentications/signature), it is used directly.
  - Otherwise it is wrapped into a DID `services` entry (`type: peaqMetadata`) so metadata is preserved.
- DID read: `/peaq_core_node/identity/read` (IdentityRead)
- Store add: `/peaq_core_node/storage/add` (StoreAddData)
  - Request: `{key: 'sensor_data', value_json: '{"temp":25.5}', mode: 'FAST'}`
- Store read: `/peaq_core_node/storage/read` (StoreReadData)
- Access create role: `/peaq_core_node/access/create_role` (AccessCreateRole)
- Access create permission: `/peaq_core_node/access/create_permission` (AccessCreatePermission)
- Access assign permission: `/peaq_core_node/access/assign_permission` (AccessAssignPermToRole)
- Access grant role: `/peaq_core_node/access/grant_role` (AccessGrantRole)
- Info: `/peaq_core_node/info` (GetNodeInfo)
  - Response JSON includes `wallet_address` and `did`.
  - Helper commands: `core-info-json`, `core-address`, `core-did`.

## Storage ingest topic

Publish to the ingest topic for storage bridge:

- Topic: `/peaq/storage/ingest`
- Type: `peaq_ros2_interfaces/msg/StorageIngest`
- Example:
  - `{key: 'sensor_data', is_file: false, file_path: '', content: 'temperature:25.5', content_type: 'text/plain', metadata_json: '{"source":"demo"}'}`

## Environment variables used by the helper script

- `PEAQ_ROS2_ROOT` (repo root)
- `PEAQ_ROS2_CONFIG_YAML` (path to peaq_robot.yaml)
- `ROS_DOMAIN_ID` (ROS 2 domain isolation)
- `PEAQ_ROS2_*_NODE_NAME` (override default node names)
- `PEAQ_ROS2_LOG_DIR`, `PEAQ_ROS2_PID_DIR` (background run metadata)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lavish0000",
  "slug": "peaq-robotics",
  "displayName": "peaq Robotics",
  "latest": {
    "version": "0.1.7",
    "publishedAt": 1771275718571,
    "commit": "https://github.com/openclaw/skills/commit/1bbbe811dca810e2ab6f76076f6852d3e389f77f"
  },
  "history": [
    {
      "version": "0.1.3",
      "publishedAt": 1771247122780,
      "commit": "https://github.com/openclaw/skills/commit/4f847d05e34d76f3bee78ecae8b3ac44c967a5ef"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1770060521684,
      "commit": "https://github.com/clawdbot/skills/commit/db4194df5bed12a4541890349345486b02d49522"
    }
  ]
}
```

### scripts/lib/core.sh

```shell
#!/usr/bin/env bash

core_info_json() {
  ensure_env
  python3 - <<'PY' "$CORE_NODE_NAME"
import subprocess
import sys
import re

node = sys.argv[1]
out = subprocess.check_output(
    ["ros2", "service", "call", f"/{node}/info", "peaq_ros2_interfaces/srv/GetNodeInfo"],
    text=True,
)

raw = None

# Pattern 1: result='...'
m = re.search(r"result='(.*)'", out, re.S)
if m:
    raw = m.group(1)
else:
    # Pattern 2: result: "..."
    for line in out.splitlines():
        if line.lstrip().startswith("result:"):
            raw = line.split("result:", 1)[1].strip()
            if raw.startswith('\"') and raw.endswith('\"'):
                raw = raw[1:-1]
            break

if raw is None:
    raise SystemExit("Could not parse result from ros2 output")

decoded = bytes(raw, "utf-8").decode("unicode_escape")
print(decoded)
PY
}

did_read_json() {
  ensure_env
  python3 - <<'PY' "$CORE_NODE_NAME"
import subprocess
import sys
import re

node = sys.argv[1]
out = subprocess.check_output(
    ["ros2", "service", "call", f"/{node}/identity/read", "peaq_ros2_interfaces/srv/IdentityRead", "{}"],
    text=True,
)

raw = None

# Pattern 1: doc_json='...'
m = re.search(r"doc_json='(.*)'", out, re.S)
if m:
    raw = m.group(1)
else:
    # Pattern 2: doc_json: "..."
    for line in out.splitlines():
        if "doc_json:" in line:
            raw = line.split("doc_json:", 1)[1].strip()
            if raw.startswith('\"') and raw.endswith('\"'):
                raw = raw[1:-1]
            break

if raw is None:
    raise SystemExit("Could not parse doc_json from ros2 output")

decoded = bytes(raw, "utf-8").decode("unicode_escape")
print(decoded)
PY
}

safe_core_info_json() {
  if ! out="$(core_info_json 2>/dev/null)"; then
    echo "{}"
    return
  fi
  if [[ -z "$out" ]]; then
    echo "{}"
    return
  fi
  echo "$out"
}

identity_card_json() {
  local name="${1:-}"
  local roles_csv="${2:-}"
  local endpoints_json="${3:-}"
  local meta_json="${4:-}"

  agent_id="$(get_openclaw_agent_id)"
  fallback_name="$agent_id"
  if [[ -z "$fallback_name" ]]; then
    fallback_name="$(get_hostname)"
  fi
  python3 - <<'PY' "$name" "$roles_csv" "$endpoints_json" "$meta_json" "$fallback_name"
import json, sys

name, roles_csv, endpoints_raw, meta_raw, fallback_name = sys.argv[1:6]

def parse_json(raw):
    raw = (raw or "").strip()
    if not raw:
        return {}
    try:
        return json.loads(raw)
    except Exception:
        return {"raw": raw}

roles = [r.strip() for r in (roles_csv or "").split(",") if r.strip()]
endpoints = parse_json(endpoints_raw)
meta = None
if (meta_raw or "").strip():
    meta = parse_json(meta_raw)

card = {
    "schema": "peaq.identityCard.v1",
    "name": name or fallback_name or "",
    "roles": roles,
    "endpoints": endpoints,
}
if meta is not None:
    card["metadata"] = meta

print(json.dumps(card, separators=(",", ":")))
PY
}

core_state() {
  local out
  out="$(ros2 lifecycle get "/$CORE_NODE_NAME" 2>/dev/null || true)"
  if echo "$out" | grep -q "current state"; then
    echo "$out" | awk -F':' '/current state/ {print $2}' | awk '{print $1}'
  else
    echo "$out" | awk '{print $1}'
  fi
}
```

### scripts/lib/env.sh

```shell
#!/usr/bin/env bash

resolve_root() {
  if [[ -n "${PEAQ_ROS2_ROOT:-}" ]]; then
    echo "$PEAQ_ROS2_ROOT"
    return
  fi

  for guess in \
    "$HOME/peaq-robotics-ros2" \
    "$HOME/Work/peaq/peaq-robotics-ros2" \
    "/work/peaq-robotics-ros2"; do
    if [[ -d "$guess/peaq_ros2_core" ]]; then
      echo "$guess"
      return
    fi
  done

  echo ""
}

auto_set_ros_domain_id() {
  if [[ -n "${ROS_DOMAIN_ID:-}" && "${ROS_DOMAIN_ID:-}" != "0" ]]; then
    return
  fi
  local workspace
  workspace="$(resolve_openclaw_workspace)"
  if [[ -z "$workspace" ]]; then
    return
  fi
  # Stable-ish per-workspace ROS domain (100-199) to avoid collisions.
  local hash
  hash="$(printf "%s" "$workspace" | cksum | awk '{print $1}')"
  local id=$(( (hash % 100) + 100 ))
  export ROS_DOMAIN_ID="$id"
}

load_root() {
  if [[ -n "$ROOT" ]]; then
    return
  fi

  local found
  found="$(resolve_root)"
  if [[ -z "$found" ]]; then
    return
  fi

  ROOT="$(cd "$found" && pwd)"
  if [[ -n "${PEAQ_ROS2_CONFIG_YAML:-}" ]]; then
    CONFIG="$PEAQ_ROS2_CONFIG_YAML"
    return
  fi

  local workspace
  workspace="$(resolve_openclaw_workspace)"
  if [[ -n "$workspace" && -f "$workspace/.peaq_robot/peaq_robot.yaml" ]]; then
    CONFIG="$workspace/.peaq_robot/peaq_robot.yaml"
    return
  fi

  CONFIG="$ROOT/peaq_ros2_examples/config/peaq_robot.yaml"
}

require_root() {
  load_root
  if [[ -z "$ROOT" ]]; then
    fatal "PEAQ_ROS2_ROOT not set and repo not found. Set PEAQ_ROS2_ROOT."
  fi
}

ensure_ros_environment_ready() {
  command -v ros2 >/dev/null 2>&1 || fatal "ros2 command not found. Install ROS 2 and initialize its environment first."

  if ! ros2 pkg prefix peaq_ros2_core >/dev/null 2>&1; then
    fatal "ROS environment is not initialized for peaq_ros2_core. Initialize ROS and workspace overlay before running this command."
  fi
}

ensure_env() {
  require_root
  [[ -f "$CONFIG" ]] || fatal "Config file not found at $CONFIG"
  ensure_ros_environment_ready
}
```

### scripts/lib/nodes.sh

```shell
#!/usr/bin/env bash

run_bg() {
  local name="$1"; shift
  mkdir -p "$LOG_DIR" "$PID_DIR"

  local pid_file="$PID_DIR/$name.pid"
  if [[ -f "$pid_file" ]]; then
    local existing_pid
    existing_pid="$(cat "$pid_file" 2>/dev/null || true)"
    if [[ -n "$existing_pid" ]] && kill -0 "$existing_pid" 2>/dev/null; then
      if ps -o stat= -p "$existing_pid" 2>/dev/null | grep -q "Z"; then
        rm -f "$pid_file"
      else
        echo "$name already running (pid $existing_pid)"
        return 0
      fi
    fi
  fi

  nohup "$@" >"$LOG_DIR/$name.log" 2>&1 &
  local pid=$!
  echo "$pid" > "$pid_file"
  echo "Started $name (pid $pid). Log: $LOG_DIR/$name.log"
}

stop_bg() {
  local name="$1"
  local pid_file="$PID_DIR/$name.pid"
  if [[ ! -f "$pid_file" ]]; then
    echo "$name not running (no pid file)"
    return 0
  fi
  local pid
  pid="$(cat "$pid_file" 2>/dev/null || true)"
  if [[ -n "$pid" ]] && kill -0 "$pid" 2>/dev/null; then
    kill "$pid"
    echo "Stopped $name (pid $pid)"
  else
    echo "$name not running (stale pid)"
  fi
  rm -f "$pid_file"
}
```

### scripts/lib/utils.sh

```shell
#!/usr/bin/env bash

PEAQ_ROS2_UTILS_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

fatal() {
  echo "${SCRIPT_NAME}: $*" >&2
  exit 2
}

resolve_openclaw_workspace() {
  local dir="${PWD:-$(pwd)}"
  while [[ -n "$dir" && "$dir" != "/" ]]; do
    if [[ -f "$dir/AGENTS.md" && -f "$dir/TOOLS.md" ]]; then
      echo "$dir"
      return
    fi
    dir="$(dirname "$dir")"
  done
  echo ""
}

get_openclaw_agent_id() {
  if [[ -n "${OPENCLAW_AGENT_ID:-}" ]]; then
    echo "$OPENCLAW_AGENT_ID"
    return
  fi
  if [[ -n "${OPENCLAW_AGENT_DIR:-}" ]]; then
    basename "$(dirname "$OPENCLAW_AGENT_DIR")"
    return
  fi
  echo ""
}

get_hostname() {
  hostname 2>/dev/null || uname -n 2>/dev/null || echo ""
}

resolve_realpath() {
  python3 - <<'PY' "$1"
import os
import sys

path = os.path.expanduser(sys.argv[1])
print(os.path.realpath(path))
PY
}

path_is_within() {
  local candidate="$1"
  local root="$2"
  local root_prefix="${root%/}/"
  [[ "$candidate" == "$root" || "$candidate" == "$root_prefix"* ]]
}

resolve_skill_root() {
  if [[ -n "${SCRIPT_DIR:-}" ]]; then
    dirname "$SCRIPT_DIR"
    return
  fi
  dirname "$(dirname "$PEAQ_ROS2_UTILS_DIR")"
}

validate_json_file_arg() {
  local raw_path="$1"
  local real_path size max_size
  local -a allowed_roots=()
  local workspace skill_root root root_real allowed=0

  real_path="$(resolve_realpath "$raw_path")"
  [[ -f "$real_path" ]] || fatal "JSON file not found: $raw_path"
  [[ "$real_path" == *.json ]] || fatal "Only .json files are allowed with @path"

  max_size="${PEAQ_ROS2_MAX_JSON_FILE_BYTES:-262144}"
  [[ "$max_size" =~ ^[0-9]+$ ]] || fatal "PEAQ_ROS2_MAX_JSON_FILE_BYTES must be an integer"
  size="$(wc -c <"$real_path" | tr -d '[:space:]')"
  if (( size > max_size )); then
    fatal "JSON file too large (${size} bytes > ${max_size} bytes)"
  fi

  skill_root="$(resolve_skill_root)"
  [[ -n "$skill_root" ]] && allowed_roots+=("$skill_root")

  if [[ -n "${PEAQ_ROS2_ROOT:-}" ]]; then
    allowed_roots+=("$PEAQ_ROS2_ROOT")
  fi

  workspace="$(resolve_openclaw_workspace)"
  if [[ -n "$workspace" ]]; then
    allowed_roots+=("$workspace/.peaq_robot")
  fi

  for root in "${allowed_roots[@]}"; do
    [[ -e "$root" ]] || continue
    root_real="$(resolve_realpath "$root")"
    if path_is_within "$real_path" "$root_real"; then
      allowed=1
      break
    fi
  done

  [[ "$allowed" == "1" ]] || fatal "JSON file path is outside allowed roots"
  echo "$real_path"
}

json_compact() {
  python3 - <<'PY' "$1"
import json
import sys

raw = sys.argv[1]
try:
    obj = json.loads(raw)
except Exception as exc:
    raise SystemExit(f"Invalid JSON input: {exc}")
print(json.dumps(obj, separators=(',', ':')))
PY
}

read_json_arg() {
  local arg="${1:-}"
  if [[ -z "$arg" ]]; then
    echo "{}"
    return
  fi
  if [[ "$arg" == @* ]]; then
    local path="${arg#@}"
    if ! path="$(validate_json_file_arg "$path")"; then
      return 2
    fi
    python3 - <<'PY' "$path"
import json
import sys

with open(sys.argv[1], "r") as f:
    obj = json.load(f)
print(json.dumps(obj, separators=(',', ':')))
PY
    return
  fi
  json_compact "$arg"
}

require_safe_token() {
  local value="${1:-}"
  local label="${2:-value}"
  [[ -n "$value" ]] || fatal "$label cannot be empty"
  if [[ ! "$value" =~ ^[A-Za-z0-9._:@/-]+$ ]]; then
    fatal "$label contains unsupported characters"
  fi
}

ros2_service_call_json() {
  local service="$1"
  local service_type="$2"
  local payload_json="{}"
  if [[ $# -ge 3 ]]; then
    payload_json="$3"
  fi
  python3 - <<'PY' "$service" "$service_type" "$payload_json"
import json
import subprocess
import sys

service = sys.argv[1]
service_type = sys.argv[2]
payload_raw = sys.argv[3]

try:
    payload = json.loads(payload_raw or "{}")
except Exception as exc:
    raise SystemExit(f"Invalid service payload JSON: {exc}")

if not isinstance(payload, dict):
    raise SystemExit("Service payload must be a JSON object")

payload_arg = json.dumps(payload, separators=(",", ":"))
subprocess.run(
    ["ros2", "service", "call", service, service_type, payload_arg],
    check=True,
)
PY
}
```

### scripts/lib/wallet.sh

```shell
#!/usr/bin/env bash

fund_request_line() {
  local amount="${1:-}"
  local reason="${2:-}"
  local info_json addr

  if [[ -z "$amount" ]]; then
    amount="0.05"
  fi
  if [[ -z "$reason" ]]; then
    reason="DID + storage init"
  fi

  info_json="$(safe_core_info_json)"
  addr="$(python3 - <<'PY' "$info_json"
import json, sys
info = json.loads(sys.argv[1])
print(info.get("wallet_address", ""))
PY
)"
  [[ -n "$addr" ]] || fatal "fund-request requires core node running (could not read wallet address)"
  echo "peaq-robotics fund-request: address=$addr amount=$amount PEAQ reason=\"$reason\""
}
```

### scripts/peaq_ros2.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_NAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LIB_DIR="$SCRIPT_DIR/lib"

usage() {
  cat <<'USAGE'
peaq_ros2.sh - helper for peaq-robotics-ros2 ROS 2 nodes/services

Usage:
  peaq_ros2.sh env
  peaq_ros2.sh check

  peaq_ros2.sh core-start
  peaq_ros2.sh core-start-fg
  peaq_ros2.sh core-stop
  peaq_ros2.sh core-configure
  peaq_ros2.sh core-activate
  peaq_ros2.sh core-info
  peaq_ros2.sh core-info-json
  peaq_ros2.sh core-address
  peaq_ros2.sh core-did

  peaq_ros2.sh storage-start
  peaq_ros2.sh storage-start-fg
  peaq_ros2.sh storage-stop

  peaq_ros2.sh events-start
  peaq_ros2.sh events-start-fg
  peaq_ros2.sh events-stop

  peaq_ros2.sh humanoid-start
  peaq_ros2.sh humanoid-start-fg
  peaq_ros2.sh humanoid-stop

  peaq_ros2.sh did-create [metadata_json|@json_file]
  peaq_ros2.sh did-read
  peaq_ros2.sh identity-card-json [name] [roles_csv] [endpoints_json] [metadata_json]
  peaq_ros2.sh identity-card-did-create [name] [roles_csv] [endpoints_json] [metadata_json]
  peaq_ros2.sh identity-card-did-read

  peaq_ros2.sh fund-request [amount] [reason]

  peaq_ros2.sh store-add <key> <value_json> [mode]
  peaq_ros2.sh store-read <key>

  peaq_ros2.sh access-create-role <role> [description]
  peaq_ros2.sh access-create-permission <permission> [description]
  peaq_ros2.sh access-assign-permission <permission> <role>
  peaq_ros2.sh access-grant-role <role> <user>

Notes:
  - Set PEAQ_ROS2_ROOT to the peaq-robotics-ros2 repo root.
  - Set PEAQ_ROS2_CONFIG_YAML to your peaq_robot.yaml path.
  - Set ROS_DOMAIN_ID to avoid collisions when multiple ROS 2 graphs are running.
  - Funding requests are informational only; value transfer commands are intentionally excluded from core.
  - LOG/PID dirs default to ~/.peaq_ros2/logs-<ROS_DOMAIN_ID> and ~/.peaq_ros2/pids-<ROS_DOMAIN_ID>.
USAGE
}

# shellcheck source=lib/utils.sh
source "$LIB_DIR/utils.sh"
# shellcheck source=lib/env.sh
source "$LIB_DIR/env.sh"
# shellcheck source=lib/nodes.sh
source "$LIB_DIR/nodes.sh"
# shellcheck source=lib/core.sh
source "$LIB_DIR/core.sh"
# shellcheck source=lib/wallet.sh
source "$LIB_DIR/wallet.sh"

ROOT=""
CONFIG=""

auto_set_ros_domain_id
ROS_DOMAIN_SUFFIX=""
if [[ -n "${ROS_DOMAIN_ID:-}" ]]; then
  ROS_DOMAIN_SUFFIX="-$ROS_DOMAIN_ID"
fi
LOG_DIR="${PEAQ_ROS2_LOG_DIR:-$HOME/.peaq_ros2/logs${ROS_DOMAIN_SUFFIX}}"
PID_DIR="${PEAQ_ROS2_PID_DIR:-$HOME/.peaq_ros2/pids${ROS_DOMAIN_SUFFIX}}"

CORE_NODE_NAME="${PEAQ_ROS2_CORE_NODE_NAME:-peaq_core_node}"
STORAGE_NODE_NAME="${PEAQ_ROS2_STORAGE_NODE_NAME:-peaq_storage_bridge_node}"
EVENTS_NODE_NAME="${PEAQ_ROS2_EVENTS_NODE_NAME:-peaq_events_node}"
HUMANOID_NODE_NAME="${PEAQ_ROS2_HUMANOID_NODE_NAME:-peaq_humanoid_bridge_node}"

cmd="${1:-}"
shift || true

case "$cmd" in
  ""|"-h"|"--help"|"help")
    usage
    exit 0
    ;;
  env)
    require_root
    cat <<'ENV'
PEAQ_ROS2_ROOT=$ROOT
PEAQ_ROS2_CONFIG_YAML=$CONFIG
LOG_DIR=$LOG_DIR
PID_DIR=$PID_DIR
CORE_NODE_NAME=$CORE_NODE_NAME
STORAGE_NODE_NAME=$STORAGE_NODE_NAME
EVENTS_NODE_NAME=$EVENTS_NODE_NAME
HUMANOID_NODE_NAME=$HUMANOID_NODE_NAME
ROS_DOMAIN_ID=${ROS_DOMAIN_ID:-}
ENV
    exit 0
    ;;
  check)
    ensure_env
    ros2 --help >/dev/null
    exit 0
    ;;

  core-start)
    ensure_env
    run_bg "$CORE_NODE_NAME" ros2 run peaq_ros2_core core_node --ros-args -p config.yaml_path:="$CONFIG"
    ;;
  core-start-fg)
    ensure_env
    ros2 run peaq_ros2_core core_node --ros-args -p config.yaml_path:="$CONFIG"
    ;;
  core-stop)
    stop_bg "$CORE_NODE_NAME"
    ;;
  core-configure)
    ensure_env
    state="$(core_state)"
    if [[ "$state" == "inactive" || "$state" == "active" ]]; then
      exit 0
    fi
    for attempt in 1 2 3; do
      out="$(ros2 lifecycle set "/$CORE_NODE_NAME" configure 2>&1 || true)"
      echo "$out"
      if echo "$out" | grep -q "Transitioning successful"; then
        exit 0
      fi
      if echo "$out" | grep -q "Unknown transition requested"; then
        exit 0
      fi
      if echo "$out" | grep -q "Node not found"; then
        sleep 2
        continue
      fi
      break
    done
    fatal "core-configure failed"
    ;;
  core-activate)
    ensure_env
    state="$(core_state)"
    if [[ "$state" == "active" ]]; then
      exit 0
    fi
    if [[ "$state" == "unconfigured" ]]; then
      "$0" core-configure
    fi
    out="$(ros2 lifecycle set "/$CORE_NODE_NAME" activate 2>&1 || true)"
    echo "$out"
    if echo "$out" | grep -q "Transitioning successful"; then
      exit 0
    fi
    if echo "$out" | grep -q "Unknown transition requested"; then
      exit 0
    fi
    fatal "core-activate failed"
    ;;
  core-info)
    ensure_env
    ros2 service call "/$CORE_NODE_NAME/info" peaq_ros2_interfaces/srv/GetNodeInfo
    ;;
  core-info-json)
    core_info_json
    ;;
  core-address)
    info_json="$(core_info_json)"
    python3 - <<'PY' "$info_json"
import json
import sys

info = json.loads(sys.argv[1])
print(info.get("wallet_address", ""))
PY
    ;;
  core-did)
    info_json="$(core_info_json)"
    python3 - <<'PY' "$info_json"
import json
import sys

info = json.loads(sys.argv[1])
print(info.get("did", ""))
PY
    ;;

  storage-start)
    ensure_env
    run_bg "$STORAGE_NODE_NAME" ros2 run peaq_ros2_core storage_bridge_node --ros-args -p config.yaml_path:="$CONFIG"
    ;;
  storage-start-fg)
    ensure_env
    ros2 run peaq_ros2_core storage_bridge_node --ros-args -p config.yaml_path:="$CONFIG"
    ;;
  storage-stop)
    stop_bg "$STORAGE_NODE_NAME"
    ;;

  events-start)
    ensure_env
    run_bg "$EVENTS_NODE_NAME" ros2 run peaq_ros2_core events_node --ros-args -p config.yaml_path:="$CONFIG"
    ;;
  events-start-fg)
    ensure_env
    ros2 run peaq_ros2_core events_node --ros-args -p config.yaml_path:="$CONFIG"
    ;;
  events-stop)
    stop_bg "$EVENTS_NODE_NAME"
    ;;

  humanoid-start)
    ensure_env
    run_bg "$HUMANOID_NODE_NAME" ros2 run peaq_ros2_humanoids humanoid_bridge_node --ros-args -p config.yaml_path:="$CONFIG"
    ;;
  humanoid-start-fg)
    ensure_env
    ros2 run peaq_ros2_humanoids humanoid_bridge_node --ros-args -p config.yaml_path:="$CONFIG"
    ;;
  humanoid-stop)
    stop_bg "$HUMANOID_NODE_NAME"
    ;;

  did-create)
    ensure_env
    if [[ -z "${1:-}" ]]; then
      metadata='{"type":"robot"}'
    else
      if ! metadata="$(read_json_arg "$1")"; then
        fatal "Invalid DID metadata JSON input"
      fi
    fi
    payload="$(python3 - <<'PY' "$metadata"
import json, sys
print(json.dumps({"metadata_json": sys.argv[1]}, separators=(",", ":")))
PY
)"
    ros2_service_call_json "/$CORE_NODE_NAME/identity/create" peaq_ros2_interfaces/srv/IdentityCreate "$payload"
    ;;
  did-read)
    ensure_env
    ros2_service_call_json "/$CORE_NODE_NAME/identity/read" peaq_ros2_interfaces/srv/IdentityRead "{}"
    ;;
  fund-request)
    ensure_env
    amount="${1:-}"; reason="${2:-}"
    fund_request_line "$amount" "$reason"
    ;;

  store-add)
    ensure_env
    key="${1:-}"; value_json="${2:-}"; mode="${3:-FAST}"
    [[ -n "$key" ]] || fatal "store-add requires <key>"
    [[ -n "$value_json" ]] || fatal "store-add requires <value_json>"
    require_safe_token "$key" "storage key"
    if ! value_json="$(read_json_arg "$value_json")"; then
      fatal "Invalid storage JSON input"
    fi
    payload="$(python3 - <<'PY' "$key" "$value_json" "$mode"
import json, sys
print(json.dumps({
    "key": sys.argv[1],
    "value_json": sys.argv[2],
    "mode": sys.argv[3],
}, separators=(",", ":")))
PY
)"
    ros2_service_call_json "/$CORE_NODE_NAME/storage/add" peaq_ros2_interfaces/srv/StoreAddData "$payload"
    ;;
  store-read)
    ensure_env
    key="${1:-}"
    [[ -n "$key" ]] || fatal "store-read requires <key>"
    require_safe_token "$key" "storage key"
    payload="$(python3 - <<'PY' "$key"
import json, sys
print(json.dumps({"key": sys.argv[1]}, separators=(",", ":")))
PY
)"
    ros2_service_call_json "/$CORE_NODE_NAME/storage/read" peaq_ros2_interfaces/srv/StoreReadData "$payload"
    ;;
  identity-card-json)
    ensure_env
    name="${1:-}"; roles="${2:-}"; endpoints="${3:-}"; meta="${4:-}"
    identity_card_json "$name" "$roles" "$endpoints" "$meta"
    ;;
  identity-card-did-create)
    ensure_env
    name="${1:-}"; roles="${2:-}"; endpoints="${3:-}"; meta="${4:-}"
    card_json="$(identity_card_json "$name" "$roles" "$endpoints" "$meta")"
    payload="$(python3 - <<'PY' "$card_json"
import json, sys
print(json.dumps({"metadata_json": sys.argv[1]}, separators=(",", ":")))
PY
)"
    ros2_service_call_json "/$CORE_NODE_NAME/identity/create" peaq_ros2_interfaces/srv/IdentityCreate "$payload"
    ;;
  identity-card-did-read)
    ensure_env
    doc_json="$(did_read_json)"
    python3 - <<'PY' "$doc_json"
import json, sys

doc = json.loads(sys.argv[1])
decoded = doc.get("decoded_data") or {}
services = decoded.get("services") or []

def parse_identity_card(data_str: str):
    try:
        obj = json.loads(data_str)
    except Exception:
        return None
    if isinstance(obj, dict):
        if obj.get("schema") == "peaq.identityCard.v1":
            return obj
    return None

for svc in services:
    if not isinstance(svc, dict):
        continue
    data = svc.get("data") or ""
    card = parse_identity_card(data)
    if card:
        print(json.dumps(card, indent=2))
        sys.exit(0)

print("{}")
PY
    ;;

  access-create-role)
    ensure_env
    role="${1:-}"; description="${2:-}"
    [[ -n "$role" ]] || fatal "access-create-role requires <role>"
    require_safe_token "$role" "role"
    payload="$(python3 - <<'PY' "$role" "$description"
import json, sys
print(json.dumps({
    "role": sys.argv[1],
    "description": sys.argv[2],
}, separators=(",", ":")))
PY
)"
    ros2_service_call_json "/$CORE_NODE_NAME/access/create_role" peaq_ros2_interfaces/srv/AccessCreateRole "$payload"
    ;;
  access-create-permission)
    ensure_env
    permission="${1:-}"; description="${2:-}"
    [[ -n "$permission" ]] || fatal "access-create-permission requires <permission>"
    require_safe_token "$permission" "permission"
    payload="$(python3 - <<'PY' "$permission" "$description"
import json, sys
print(json.dumps({
    "permission": sys.argv[1],
    "description": sys.argv[2],
}, separators=(",", ":")))
PY
)"
    ros2_service_call_json "/$CORE_NODE_NAME/access/create_permission" peaq_ros2_interfaces/srv/AccessCreatePermission "$payload"
    ;;
  access-assign-permission)
    ensure_env
    permission="${1:-}"; role="${2:-}"
    [[ -n "$permission" ]] || fatal "access-assign-permission requires <permission>"
    [[ -n "$role" ]] || fatal "access-assign-permission requires <role>"
    require_safe_token "$permission" "permission"
    require_safe_token "$role" "role"
    payload="$(python3 - <<'PY' "$permission" "$role"
import json, sys
print(json.dumps({
    "permission": sys.argv[1],
    "role": sys.argv[2],
}, separators=(",", ":")))
PY
)"
    ros2_service_call_json "/$CORE_NODE_NAME/access/assign_permission" peaq_ros2_interfaces/srv/AccessAssignPermToRole "$payload"
    ;;
  access-grant-role)
    ensure_env
    role="${1:-}"; user="${2:-}"
    [[ -n "$role" ]] || fatal "access-grant-role requires <role>"
    [[ -n "$user" ]] || fatal "access-grant-role requires <user>"
    require_safe_token "$role" "role"
    require_safe_token "$user" "user"
    payload="$(python3 - <<'PY' "$role" "$user"
import json, sys
print(json.dumps({
    "role": sys.argv[1],
    "user": sys.argv[2],
}, separators=(",", ":")))
PY
)"
    ros2_service_call_json "/$CORE_NODE_NAME/access/grant_role" peaq_ros2_interfaces/srv/AccessGrantRole "$payload"
    ;;

  *)
    fatal "Unknown command: $cmd"
    ;;
esac
```

