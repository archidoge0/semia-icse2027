---
name: subagent-overseer
description: Monitor sub-agent health and progress via a pull-based bash daemon. Use when spawning sub-agents that need progress tracking, staleness detection, and automatic status reporting. Replaces manual heartbeat polling with a deterministic status file the agent reads every 3 minutes. Zero AI tokens for monitoring — pure OS-level process checks and filesystem diffs.
---

# Sub-Agent Overseer

Lightweight pull-based daemon that monitors sub-agent health. Writes a status file every N seconds. The heartbeat handler reads it — no push, no noise.

## Architecture

```
overseer.sh (bash, runs in background)
    ├── /proc/<pid>  → gateway alive? CPU? threads?
    ├── openclaw sessions list  → sub-agent count + ages
    ├── find -newer marker  → filesystem activity
    └── writes /tmp/overseer/status.json  (atomic mv)

heartbeat (agent, every 3min)
    └── reads /tmp/overseer/status.json → summarize or HEARTBEAT_OK
```

**Key principle:** The overseer does all data collection. The heartbeat handler does zero tool calls if the status file is fresh and healthy.

## Quick Start

### 1. Start the overseer when spawning sub-agents

```bash
setsid scripts/overseer.sh \
  --workdir /path/to/repo \
  --interval 180 \
  --max-stale 4 \
  --voice \
  &>/dev/null &
```

### 2. Heartbeat reads the status file

```bash
cat /tmp/overseer/status.json
```

### 3. Interpret the status

| Field | Meaning |
|---|---|
| `subagents.count` | Active sub-agent sessions |
| `subagents.details[].stale` | Consecutive cycles with no filesystem changes |
| `subagents.details[].status` | `active` / `idle` / `warning` / `stuck` |
| `gateway.health.alive` | Is `openclaw-gateway` running? |
| `filesystem.changes_since_last` | Files modified since last check |

### 4. Staleness thresholds (at 180s interval)

| stale count | Time | Status | Action |
|---|---|---|---|
| 0-1 | 0-3 min | `active`/`idle` | Normal |
| 2-3 | 6-9 min | `warning` | Voice alert (if --voice) |
| ≥4 | ≥12 min | `stuck` | Agent should investigate/kill |

## Heartbeat Handler Protocol

When HEARTBEAT.md fires:

1. **Read `/tmp/overseer/status.json`** — if missing or stale (>10 min), restart overseer
2. **If `subagents.count == 0` for 2+ cycles** → overseer auto-exits → reply `HEARTBEAT_OK`
3. **If all agents `active`** → brief one-line status → `HEARTBEAT_OK`
4. **If any `stuck`** → report which labels are stuck → consider killing via `subagents kill`
5. **Never cache a previous heartbeat response.** Always read the status file fresh.

## Flags

| Flag | Default | Description |
|---|---|---|
| `--interval` | 180 | Seconds between checks |
| `--workdir` | cwd | Directory to watch for file changes |
| `--labels` | (all) | Comma-separated labels to filter |
| `--max-stale` | 4 | Cycles before marking `stuck` |
| `--voice` | off | Local TTS alerts via `jarvis` command |

## How It Works (No AI Tokens)

1. **Gateway health:** Reads `/proc/<pid>/status` for CPU, memory, threads, FD count. Pure kernel data.
2. **Sub-agent list:** Single `openclaw sessions list` call per cycle. Parses grep output.
3. **Filesystem diff:** `find -newer marker` — detects any file writes in the workdir.
4. **Status file:** JSON written atomically (write to temp, `mv` into place). Any reader sees a complete file.
5. **Self-exit:** If no sub-agents for 2 consecutive cycles, the overseer stops itself.
6. **Dedup:** `flock` ensures only one overseer instance runs at a time.

## Cost

- Overseer: **$0.00** (bash + /proc + one CLI call per cycle)
- Voice alerts: **$0.00** (local sherpa-onnx via `jarvis`)
- Heartbeat reads status file: **$0.00** (one `cat` command)
- Only cost is the heartbeat model itself (qwen3 local = free)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "globalcaos",
  "slug": "subagent-overseer",
  "displayName": "Sub-Agent Overseer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771698479094,
    "commit": "https://github.com/openclaw/skills/commit/7ff84286b44839e44996f0c107e6e602dd4eb88f"
  },
  "history": []
}
```

### scripts/overseer.sh

```shell
#!/usr/bin/env bash
# subagent-overseer — Pull-based sub-agent monitor daemon.
#
# Accumulates process-level and session-level data every INTERVAL seconds.
# Writes a machine-readable status file. The heartbeat handler reads it.
# Zero AI tokens. Zero push notifications. Pure bash + /proc + openclaw CLI.
#
# Usage: overseer.sh [--interval 180] [--workdir /path] [--labels l1,l2,...] [--max-stale 4] [--voice]
# Defaults: interval=180, max-stale=4 (~12min), workdir=cwd

set -euo pipefail

# ── Defaults ──────────────────────────────────────────────────────────────────
INTERVAL=180
WORKDIR="$(pwd)"
LABELS=""
MAX_STALE=4
VOICE=false
STATUS_DIR="/tmp/overseer"
LOGFILE="/tmp/overseer/overseer.log"

# ── Parse args ────────────────────────────────────────────────────────────────
while [[ $# -gt 0 ]]; do
    case "$1" in
        --interval)  INTERVAL="$2";   shift 2 ;;
        --workdir)   WORKDIR="$2";    shift 2 ;;
        --labels)    LABELS="$2";     shift 2 ;;
        --max-stale) MAX_STALE="$2";  shift 2 ;;
        --voice)     VOICE=true;      shift   ;;
        --help|-h)
            echo "Usage: overseer.sh [--interval SEC] [--workdir DIR] [--labels l1,l2] [--max-stale N] [--voice]"
            exit 0 ;;
        *) echo "Unknown arg: $1" >&2; exit 1 ;;
    esac
done

mkdir -p "$STATUS_DIR"

# ── Locking (one overseer per machine) ────────────────────────────────────────
LOCKFILE="$STATUS_DIR/overseer.lock"
exec 200>"$LOCKFILE"
if ! flock -n 200; then
    echo "Another overseer is already running. Exiting." >&2
    exit 0
fi

log() { echo "$(date -Iseconds) $*" >> "$LOGFILE"; }
log "Started: interval=${INTERVAL}s workdir=$WORKDIR labels=$LABELS max-stale=$MAX_STALE"

# ── Gateway PID detection ─────────────────────────────────────────────────────
find_gateway_pid() {
    pgrep -f "openclaw-gateway" | head -1 || echo ""
}

# ── Process-level health (no AI, no API — pure /proc) ────────────────────────
proc_health() {
    local pid="$1"
    if [[ -z "$pid" || ! -d "/proc/$pid" ]]; then
        echo '{"alive":false}'
        return
    fi
    local cpu mem threads state uptime_sec
    # CPU + MEM from ps
    read -r cpu mem < <(ps -p "$pid" -o %cpu,%mem --no-headers 2>/dev/null || echo "0 0")
    # Thread count from /proc
    threads=$(ls /proc/"$pid"/task 2>/dev/null | wc -l || echo 0)
    # Process state
    state=$(awk '/^State:/ {print $2}' /proc/"$pid"/status 2>/dev/null || echo "?")
    # Uptime
    uptime_sec=$(ps -p "$pid" -o etimes --no-headers 2>/dev/null | tr -d ' ' || echo 0)
    # FD count (proxy for activity)
    local fd_count
    fd_count=$(ls /proc/"$pid"/fd 2>/dev/null | wc -l || echo 0)

    cat <<-EOF
{"alive":true,"cpu":${cpu// /},"mem":${mem// /},"threads":$threads,"state":"$state","uptime_sec":$uptime_sec,"fd_count":$fd_count}
EOF
}

# ── Session-level sub-agent enumeration (one CLI call per cycle) ──────────────
list_subagents() {
    # Returns lines: label|age|model|tokens
    # Filter to recent sessions only (just now, seconds, or minutes — not hours/days)
    openclaw sessions list 2>/dev/null | grep "subag" | \
        grep -E "(just now|[0-9]+s ago|[0-9]+m ago)" | \
        while read -r kind key age model tokens flags; do
            local label="${key##*:}"
            label="${label:0:20}"
            echo "${label}|${age}|${model}|${tokens}"
        done
}

# ── Filesystem diff (cheap: find + stat) ──────────────────────────────────────
MARKER="$STATUS_DIR/fs-marker"
touch "$MARKER"

fs_changes() {
    find "$WORKDIR" -type f \
        -not -path '*/node_modules/*' \
        -not -path '*/.git/objects/*' \
        -not -path '*/dist/*' \
        -newer "$MARKER" \
        2>/dev/null | wc -l
}

fs_recent_files() {
    find "$WORKDIR" -type f \
        -not -path '*/node_modules/*' \
        -not -path '*/.git/objects/*' \
        -not -path '*/dist/*' \
        -newer "$MARKER" \
        2>/dev/null | xargs -I{} basename {} | sort -u | head -5 | tr '\n' ',' | sed 's/,$//'
}

# ── Per-label stale tracking ─────────────────────────────────────────────────
declare -A STALE_COUNTS

get_stale() { echo "${STALE_COUNTS[$1]:-0}"; }
set_stale() { STALE_COUNTS[$1]="$2"; }

# ── Main loop ─────────────────────────────────────────────────────────────────
CYCLE=0
while true; do
    CYCLE=$((CYCLE + 1))
    NOW=$(date -Iseconds)

    # 1. Gateway health
    GW_PID=$(find_gateway_pid)
    GW_HEALTH=$(proc_health "$GW_PID")

    # 2. Active sub-agents
    SUBAGENTS=$(list_subagents)
    SUBAGENT_COUNT=$(echo "$SUBAGENTS" | grep -c . || echo 0)

    # 3. Filesystem activity
    CHANGED=$(fs_changes)
    RECENT=$(fs_recent_files)

    # 4. Per-label staleness
    LABEL_STATUS=""
    if [[ -n "$SUBAGENTS" ]]; then
        while IFS='|' read -r label age model tokens; do
            [[ -z "$label" ]] && continue
            prev_stale=$(get_stale "$label")
            if [[ "$CHANGED" -gt 0 ]]; then
                set_stale "$label" 0
                LABEL_STATUS="${LABEL_STATUS}{\"label\":\"$label\",\"age\":\"$age\",\"stale\":0,\"status\":\"active\"},"
            else
                new_stale=$((prev_stale + 1))
                set_stale "$label" "$new_stale"
                local_status="idle"
                if [[ "$new_stale" -ge "$MAX_STALE" ]]; then
                    local_status="stuck"
                elif [[ "$new_stale" -ge 2 ]]; then
                    local_status="warning"
                fi
                LABEL_STATUS="${LABEL_STATUS}{\"label\":\"$label\",\"age\":\"$age\",\"stale\":$new_stale,\"status\":\"$local_status\"},"
            fi
        done <<< "$SUBAGENTS"
    fi
    # Trim trailing comma
    LABEL_STATUS="${LABEL_STATUS%,}"

    # 5. Write status file (atomic via temp + mv)
    STATUS_FILE="$STATUS_DIR/status.json"
    TMP_STATUS=$(mktemp "$STATUS_DIR/status.XXXXXX")
    cat > "$TMP_STATUS" <<-STATUSEOF
{
  "timestamp": "$NOW",
  "cycle": $CYCLE,
  "interval_sec": $INTERVAL,
  "gateway": { "pid": ${GW_PID:-null}, "health": $GW_HEALTH },
  "subagents": { "count": $SUBAGENT_COUNT, "details": [$LABEL_STATUS] },
  "filesystem": { "changes_since_last": $CHANGED, "recent_files": "$RECENT" },
  "max_stale_threshold": $MAX_STALE
}
STATUSEOF
    mv "$TMP_STATUS" "$STATUS_FILE"

    # 6. Append to rolling log (last 100 entries kept)
    echo "$NOW cycle=$CYCLE agents=$SUBAGENT_COUNT fs_changes=$CHANGED gw_pid=${GW_PID:-none}" >> "$LOGFILE"
    tail -100 "$LOGFILE" > "$LOGFILE.tmp" && mv "$LOGFILE.tmp" "$LOGFILE"

    # 7. Voice summary (optional, local only)
    if [[ "$VOICE" == "true" ]] && command -v jarvis &>/dev/null; then
        if [[ "$SUBAGENT_COUNT" -eq 0 ]]; then
            # No agents — stay silent after first announcement
            if [[ "$CYCLE" -eq 1 ]]; then
                setsid jarvis "No active sub-agents. Overseer watching." &>/dev/null &
            fi
        elif [[ "$CHANGED" -gt 0 ]]; then
            setsid jarvis "$SUBAGENT_COUNT agents active. $CHANGED files changed: $RECENT." &>/dev/null &
        else
            # Check if any stuck
            STUCK_COUNT=$(echo "$LABEL_STATUS" | grep -o '"stuck"' | wc -l || echo 0)
            if [[ "$STUCK_COUNT" -gt 0 ]]; then
                setsid jarvis "Warning: $STUCK_COUNT agents appear stuck. No file changes." &>/dev/null &
            fi
        fi
    fi

    # 8. Reset marker
    touch "$MARKER"

    # 9. Exit if no sub-agents for 2 consecutive cycles
    if [[ "$SUBAGENT_COUNT" -eq 0 ]]; then
        if [[ "${PREV_EMPTY:-0}" -eq 1 ]]; then
            log "No sub-agents for 2 cycles. Exiting."
            break
        fi
        PREV_EMPTY=1
    else
        PREV_EMPTY=0
    fi

    sleep "$INTERVAL"
done

# Cleanup
rm -f "$LOCKFILE" "$MARKER"
log "Overseer stopped after $CYCLE cycles."
```

