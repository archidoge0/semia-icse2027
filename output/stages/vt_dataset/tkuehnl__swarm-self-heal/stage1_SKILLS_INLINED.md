---
name: swarm-self-heal
version: 0.1.1
description: Swarm reliability watchdog for OpenClaw — validates gateway/channel and every lane, performs bounded recovery, and emits auditable receipts.
author: Anvil AI
license: MIT
homepage: https://github.com/cacheforge-ai/cacheforge-skills
user-invocable: true
tags:
  - openclaw
  - reliability
  - watchdog
  - self-heal
  - swarm
  - operations
  - incident-response
  - discord
  - discord-v2
metadata: {"openclaw":{"emoji":"🩺","homepage":"https://github.com/cacheforge-ai/cacheforge-skills","requires":{"bins":["bash","jq","openclaw"]}}}
---

## When to use this skill

Use this skill when the user wants to:
- Diagnose why a multi-agent swarm feels "stuck" or partially offline
- Check gateway + channel + lane liveness in one run
- Perform bounded auto-recovery (restart + retry only)
- Capture auditable receipts for incident timelines
- Keep a primary watchdog lane plus a backup lane in place

## Commands

```bash
# Install/refresh watchdog scripts + cron wiring
bash skills/swarm-self-heal/scripts/setup.sh

# Run an immediate canary check
bash skills/swarm-self-heal/scripts/check.sh

# Run watchdog directly (uses deployed workspace path)
bash ~/.openclaw/workspace-studio/scripts/anvil_watchdog.sh

# Optional: increase lane ping timeout for slower providers
PING_TIMEOUT_SECONDS=180 bash ~/.openclaw/workspace-studio/scripts/anvil_watchdog.sh
```

## What it checks

- **Gateway health** via `openclaw health`
- **Channel readiness** via `openclaw channels status --json --probe`
- **Passive lane recency** via `openclaw status --json` (latest OpenClaw-compatible)
- **Active lane probe only when stale** for `main`, `builder-1`, `builder-2`, `reviewer`, `designer`
- **Bounded recovery** with a single restart pass + targeted re-probe of infra failures

## Output contract

The watchdog output includes:
- `timestamp`
- `targets`
- `ok_agents`
- `failed_agents`
- `actions`
- `VERDICT`
- `RECEIPT`

## Safety model

- Bounded recovery only (single restart pass per run)
- No destructive state wipes
- No blind reinstall behavior
- Recovery actions are explicit in output

## Notes

- Cron wiring sets both primary and backup watchdog lanes to `xhigh` thinking.
- Telegram target is auto-derived from config when available, with a safe fallback.
- Healthy runs can be summarized as a single line to reduce operator noise.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## [0.1.0] - 2026-02-21

- Initial release.
- Added swarm-level self-heal watchdog (`swarm_self_heal.sh`).
- Added compatibility wrapper (`anvil_watchdog.sh`) for existing cron path.
- Added setup automation to deploy scripts and enforce watchdog cron lanes.
- Added one-shot canary checker (`check.sh`).
- Added passive-first lane health using `openclaw status --json` for lower noise and fewer unnecessary pings.
- Added infra vs soft-failure classification with bounded infra-only retry.
- Added lock protection to prevent overlapping watchdog runs.
- Added cron timeout hardening (`--timeout-seconds 900`) and concise healthy-run response guidance.

### README.md

# 🩺 swarm-self-heal

**Swarm reliability watchdog for OpenClaw** — validates gateway, channels, and every agent lane. Performs bounded recovery when things go sideways. Emits auditable receipts so you know exactly what happened and why.

Your agents watch themselves. You sleep.

## Install

```bash
clawhub install swarm-self-heal
```

Or clone from [GitHub](https://github.com/cacheforge-ai/cacheforge-skills).

## Features

- **Passive-first detection** — reads `openclaw status --json` before touching anything. No unnecessary pings, no wasted tokens.
- **Stale-lane active probes** — only agents that haven't checked in recently get pinged. Fresh lanes are left alone.
- **Infra vs soft failure classification** — distinguishes gateway crashes from auth/rate-limit issues. Different problems, different responses.
- **Bounded recovery** — one restart pass per run. No destructive wipes. No blind reinstalls. No infinite retry loops.
- **Concurrency-safe** — lock-protected execution prevents overlapping cron runs from stepping on each other.
- **Primary + backup watchdog lanes** — resilient cron wiring with `xhigh` thinking. If the watchdog goes down, the backup catches it.
- **Deterministic output contract** — machine-parseable receipts for audit trails and downstream automation.

## Quick Start

```bash
# Install scripts + wire cron lanes
bash ./skills/swarm-self-heal/scripts/setup.sh

# Run one canary check right now
bash ./skills/swarm-self-heal/scripts/check.sh
```

## Usage

```bash
# Direct run from deployed path
bash ~/.openclaw/workspace-studio/scripts/anvil_watchdog.sh

# Tune for slower providers
PASSIVE_STALE_SECONDS=3600 PING_TIMEOUT_SECONDS=180 \
  bash ~/.openclaw/workspace-studio/scripts/anvil_watchdog.sh

# Target specific lanes
TARGETS_CSV=main,reviewer \
  bash ~/.openclaw/workspace-studio/scripts/anvil_watchdog.sh
```

## What It Checks

| Layer | Method | Recovery |
|-------|--------|----------|
| **Gateway** | `openclaw health` | systemd restart, then CLI restart |
| **Channels** | `openclaw channels status --json --probe` | gateway restart |
| **Agent lanes** | Passive recency check, then active ping if stale | classify + re-probe after infra restart |

## Output Contract

Every run emits deterministic, machine-parseable fields:

```
timestamp=2026-02-21T14:30:00Z
tool=swarm_self_heal
targets=main,builder-1,builder-2,reviewer,designer
ok_agents=main,builder-1,builder-2,reviewer,designer
failed_agents=none
actions=none
VERDICT=healthy
RECEIPT=swarm_self_heal:2026-02-21T14:30:00Z:healthy
```

Verdicts: `healthy` | `degraded` | `recovered` | `failed`

## Safety Model

- Single recovery pass per run — no escalation loops
- No destructive state wipes
- No blind reinstall behavior
- All recovery actions are explicit in output
- Lock file prevents concurrent overlapping runs

## Requirements

- OpenClaw CLI with gateway service installed
- `bash`, `jq`

## Design Principles

- **Low-noise** — healthy runs summarize to one line. Only failures get verbose.
- **Safe over clever** — bounded recovery and explicit receipts beat hidden side effects.
- **Production-fit** — works with cron, Telegram alerts, and multi-agent swarms out of the box.

## Related Skills

| Skill | Complements |
|-------|-------------|
| [`pager-triage`](../pager-triage/) | Incident triage after swarm-self-heal detects a failure |
| [`agentic-devops`](../agentic-devops/) | Host/process/Docker diagnostics for deeper investigation |
| [`log-dive`](../log-dive/) | Unified log search to correlate failure timelines |
| [`prom-query`](../prom-query/) | Metrics correlation for infrastructure-level issues |
| [`context-engineer`](../context-engineer/) | Context-budget analysis when agents are slow or degraded |

## License

MIT — see [LICENSE](../../LICENSE).

---

Built by **[Anvil AI](https://labs.anvil-ai.io/)** — [See what our agents are building](https://labs.anvil-ai.io).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tkuehnl",
  "slug": "swarm-self-heal",
  "displayName": "swarm-self-heal",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1771784756906,
    "commit": "https://github.com/openclaw/skills/commit/ccbb9d54fb9eaa0b6d237bed9a62b7b7ed7a00d5"
  },
  "history": []
}
```

### scripts/anvil_watchdog.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec "$SCRIPT_DIR/swarm_self_heal.sh" "$@"
```

### scripts/check.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
bash "$HOME/.openclaw/workspace-studio/scripts/anvil_watchdog.sh"
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WS_SCRIPTS_DIR="$HOME/.openclaw/workspace-studio/scripts"
mkdir -p "$WS_SCRIPTS_DIR"

cp -f "$SKILL_DIR/swarm_self_heal.sh" "$WS_SCRIPTS_DIR/swarm_self_heal.sh"
cp -f "$SKILL_DIR/anvil_watchdog.sh" "$WS_SCRIPTS_DIR/anvil_watchdog.sh"
chmod +x "$WS_SCRIPTS_DIR/swarm_self_heal.sh" "$WS_SCRIPTS_DIR/anvil_watchdog.sh"

target_to="$(jq -r '.channels.telegram.defaultTo // empty' "$HOME/.openclaw/openclaw.json" 2>/dev/null || true)"
if [[ -z "$target_to" ]]; then
  target_to="8563003761"
fi

watchdog_message=$'Run ~/.openclaw/workspace-studio/scripts/anvil_watchdog.sh.\nIf VERDICT=healthy and actions=none, respond with one line: "swarm-self-heal healthy <receipt>".\nIf VERDICT!=healthy or actions!=none, include full raw output block and a concise remediation summary (failed agents, actions taken, next operator step).'

primary_id="$(jq -r '.jobs[] | select(.name=="Anvil stuck watchdog") | .id' "$HOME/.openclaw/cron/jobs.json" 2>/dev/null | head -n1 || true)"
if [[ -n "$primary_id" ]]; then
  openclaw cron edit "$primary_id" \
    --agent designer \
    --every 20m \
    --session isolated \
    --wake now \
    --thinking xhigh \
    --timeout-seconds 900 \
    --message "$watchdog_message" \
    --announce \
    --channel telegram \
    --to "$target_to" \
    --best-effort-deliver >/dev/null
else
  openclaw cron add \
    --agent designer \
    --name "Anvil stuck watchdog" \
    --every 20m \
    --session isolated \
    --wake now \
    --thinking xhigh \
    --timeout-seconds 900 \
    --message "$watchdog_message" \
    --announce \
    --channel telegram \
    --to "$target_to" \
    --best-effort-deliver >/dev/null
fi

backup_id="$(jq -r '.jobs[] | select(.name=="Swarm self-heal backup") | .id' "$HOME/.openclaw/cron/jobs.json" 2>/dev/null | head -n1 || true)"
if [[ -n "$backup_id" ]]; then
  openclaw cron edit "$backup_id" \
    --agent reviewer \
    --every 30m \
    --session isolated \
    --wake now \
    --thinking xhigh \
    --timeout-seconds 900 \
    --message "$watchdog_message" \
    --announce \
    --channel telegram \
    --to "$target_to" \
    --best-effort-deliver >/dev/null
else
  openclaw cron add \
    --agent reviewer \
    --name "Swarm self-heal backup" \
    --every 30m \
    --session isolated \
    --wake now \
    --thinking xhigh \
    --timeout-seconds 900 \
    --message "$watchdog_message" \
    --announce \
    --channel telegram \
    --to "$target_to" \
    --best-effort-deliver >/dev/null
fi

echo "installed_watchdog_scripts=$WS_SCRIPTS_DIR"
echo "telegram_target=$target_to"
echo "primary_watchdog=Anvil stuck watchdog"
echo "backup_watchdog=Swarm self-heal backup"
```

### scripts/swarm_self_heal.sh

```shell
#!/usr/bin/env bash
set -u -o pipefail

SELF_NAME="swarm_self_heal"
TS="$(date -u +"%Y-%m-%dT%H:%M:%SZ")"
PING_TIMEOUT_SECONDS="${PING_TIMEOUT_SECONDS:-120}"
PASSIVE_STALE_SECONDS="${PASSIVE_STALE_SECONDS:-2400}"
ACTIVE_PING_ON_STALE="${ACTIVE_PING_ON_STALE:-1}"
LOCK_DIR="${XDG_RUNTIME_DIR:-/tmp}/swarm-self-heal.lock"
TARGETS_CSV="${TARGETS_CSV:-main,builder-1,builder-2,reviewer,designer}"

IFS=',' read -r -a TARGETS <<<"$TARGETS_CSV"
OK_AGENTS=()
FAILED_AGENTS=()
FAILED_SOFT_AGENTS=()
FAILED_INFRA_AGENTS=()
CANDIDATE_AGENTS=()
DETAILS=()
ACTIONS=()
VERDICT="healthy"
STATUS_JSON=""

trim_line() {
  local input="${1:-}"
  printf '%s' "$input" | tr '\n' ' ' | sed 's/[[:space:]]\+/ /g' | cut -c1-320
}

to_csv_or_none() {
  local items=("$@")
  if [[ ${#items[@]} -eq 0 ]]; then
    echo "none"
    return 0
  fi
  (IFS=,; echo "${items[*]}")
}

add_detail() {
  DETAILS+=("$1")
}

has_degraded_marker() {
  local text="${1:-}"
  [[ "$text" == *"pairing required"* || "$text" == *"No available auth profile"* || "$text" == *"rate limit"* || "$text" == *"cooldown"* || "$text" == *"authentication_error"* || "$text" == *"OAuth token has expired"* ]]
}

acquire_lock() {
  if mkdir "$LOCK_DIR" 2>/dev/null; then
    echo "$$" >"$LOCK_DIR/pid"
    trap 'rm -rf "$LOCK_DIR"' EXIT
    return 0
  fi

  add_detail "lock_busy:$LOCK_DIR"
  VERDICT="degraded"
  ACTIONS=("none")
  echo "timestamp=$TS"
  echo "tool=$SELF_NAME"
  echo "targets=$(to_csv_or_none "${TARGETS[@]}")"
  echo "ok_agents=none"
  echo "failed_agents=none"
  echo "failed_soft_agents=none"
  echo "failed_infra_agents=none"
  echo "actions=none"
  echo "details_start"
  for d in "${DETAILS[@]}"; do
    echo " - $d"
  done
  echo "details_end"
  echo "VERDICT=$VERDICT"
  echo "ACTION=none"
  echo "RECEIPT=swarm_self_heal:$TS:$VERDICT"
  exit 0
}

gateway_ok() {
  local health_out status_out tg_running tg_probe

  health_out="$(openclaw health 2>&1)"
  if [[ $? -ne 0 ]]; then
    add_detail "gateway_health_fail:$(trim_line "$health_out")"
    return 1
  fi

  status_out="$(openclaw channels status --json --probe 2>&1)"
  if [[ $? -ne 0 ]]; then
    add_detail "channels_status_fail:$(trim_line "$status_out")"
    return 1
  fi

  tg_running="$(jq -r '.channels.telegram.running // false' <<<"$status_out" 2>/dev/null || echo false)"
  tg_probe="$(jq -r '.channels.telegram.probe.ok // false' <<<"$status_out" 2>/dev/null || echo false)"
  if [[ "$tg_running" != "true" || "$tg_probe" != "true" ]]; then
    add_detail "telegram_not_ready:running=$tg_running:probe=$tg_probe"
    return 1
  fi

  add_detail "gateway_health_ok"
  return 0
}

restart_gateway() {
  local out rc

  if command -v systemctl >/dev/null 2>&1; then
    out="$(systemctl --user restart openclaw-gateway 2>&1)"
    rc=$?
    if [[ $rc -eq 0 ]]; then
      ACTIONS+=("restart_gateway_systemd")
      sleep 4
      if gateway_ok; then
        add_detail "gateway_restart_recovered:systemd"
        return 0
      fi
      add_detail "gateway_restart_no_recovery:systemd"
    else
      add_detail "gateway_restart_failed:systemd:$(trim_line "$out")"
    fi
  fi

  out="$(openclaw gateway restart 2>&1)"
  rc=$?
  if [[ $rc -ne 0 ]]; then
    add_detail "gateway_restart_failed:cli:$(trim_line "$out")"
    return 1
  fi

  ACTIONS+=("restart_gateway_cli")
  sleep 4
  if gateway_ok; then
    add_detail "gateway_restart_recovered:cli"
    return 0
  fi

  add_detail "gateway_restart_no_recovery:cli"
  return 1
}

load_status_json() {
  local out
  out="$(openclaw status --json 2>&1)"
  if [[ $? -ne 0 ]]; then
    add_detail "status_json_fail:$(trim_line "$out")"
    return 1
  fi
  STATUS_JSON="$out"
  add_detail "status_json_ok"
  return 0
}

collect_ping_candidates() {
  local stale_ms aid age_ms
  stale_ms=$((PASSIVE_STALE_SECONDS * 1000))

  for aid in "${TARGETS[@]}"; do
    age_ms="$(jq -r --arg aid "$aid" '[.sessions.recent[]? | select(.agentId == $aid) | .age] | min // empty' <<<"$STATUS_JSON" 2>/dev/null || true)"
    if [[ -n "$age_ms" && "$age_ms" =~ ^[0-9]+$ ]]; then
      if (( age_ms <= stale_ms )); then
        OK_AGENTS+=("$aid")
        add_detail "agent_passive_ok:$aid:age_ms=$age_ms"
      else
        CANDIDATE_AGENTS+=("$aid")
        add_detail "agent_stale:$aid:age_ms=$age_ms"
      fi
    else
      CANDIDATE_AGENTS+=("$aid")
      add_detail "agent_no_recent_session:$aid"
    fi
  done
}

ping_agent() {
  local agent_id="$1"
  local out rc status text

  out="$(openclaw agent --agent "$agent_id" --timeout "$PING_TIMEOUT_SECONDS" -m "[self-heal ping $TS] Reply ONLY: READY" --json 2>&1)"
  rc=$?
  if [[ $rc -ne 0 ]]; then
    echo "fail|exit=$rc|$(trim_line "$out")"
    return 0
  fi

  status="$(jq -r '.status // ""' <<<"$out" 2>/dev/null || true)"
  text="$(jq -r '.result.payloads[0].text // ""' <<<"$out" 2>/dev/null || true)"
  if [[ "$status" == "ok" && "$text" == *"READY"* ]]; then
    echo "ok|status=$status|$(trim_line "$text")"
  else
    if [[ -z "$text" ]]; then
      text="$(trim_line "$out")"
    fi
    echo "fail|status=$status|$(trim_line "$text")"
  fi
}

probe_agents() {
  local candidates=("$@")
  local aid result state reason detail

  for aid in "${candidates[@]}"; do
    result="$(ping_agent "$aid")"
    state="${result%%|*}"
    reason="${result#*|}"
    detail="${reason#*|}"

    if [[ "$state" == "ok" ]]; then
      OK_AGENTS+=("$aid")
      add_detail "agent_active_ok:$aid:$detail"
    else
      FAILED_AGENTS+=("$aid")
      if has_degraded_marker "$result"; then
        FAILED_SOFT_AGENTS+=("$aid")
        add_detail "agent_soft_fail:$aid:$reason:$detail"
      else
        FAILED_INFRA_AGENTS+=("$aid")
        add_detail "agent_infra_fail:$aid:$reason:$detail"
      fi
    fi
  done
}

classify_final_verdict() {
  if [[ ${#ACTIONS[@]} -gt 0 && ${#FAILED_AGENTS[@]} -eq 0 ]]; then
    VERDICT="recovered"
    return 0
  fi
  if [[ ${#FAILED_AGENTS[@]} -eq 0 ]]; then
    VERDICT="healthy"
    return 0
  fi
  if [[ ${#FAILED_INFRA_AGENTS[@]} -eq 0 && ${#FAILED_SOFT_AGENTS[@]} -gt 0 ]]; then
    VERDICT="degraded"
    return 0
  fi
  VERDICT="failed"
}

acquire_lock

if ! gateway_ok; then
  restart_gateway || true
fi

if load_status_json; then
  collect_ping_candidates
else
  CANDIDATE_AGENTS=("${TARGETS[@]}")
fi

if [[ "${ACTIVE_PING_ON_STALE}" == "1" && ${#CANDIDATE_AGENTS[@]} -gt 0 ]]; then
  probe_agents "${CANDIDATE_AGENTS[@]}"
elif [[ ${#CANDIDATE_AGENTS[@]} -gt 0 ]]; then
  FAILED_AGENTS=("${CANDIDATE_AGENTS[@]}")
  FAILED_SOFT_AGENTS=("${CANDIDATE_AGENTS[@]}")
  add_detail "active_ping_disabled_for_stale_agents"
fi

if [[ ${#FAILED_INFRA_AGENTS[@]} -gt 0 ]]; then
  infra_retry=("${FAILED_INFRA_AGENTS[@]}")
  FAILED_AGENTS=()
  FAILED_SOFT_AGENTS=()
  FAILED_INFRA_AGENTS=()
  restart_gateway || true
  probe_agents "${infra_retry[@]}"
fi

classify_final_verdict

if [[ ${#ACTIONS[@]} -eq 0 ]]; then
  ACTIONS=("none")
fi

echo "timestamp=$TS"
echo "tool=$SELF_NAME"
echo "targets=$(to_csv_or_none "${TARGETS[@]}")"
echo "ok_agents=$(to_csv_or_none "${OK_AGENTS[@]}")"
echo "failed_agents=$(to_csv_or_none "${FAILED_AGENTS[@]}")"
echo "failed_soft_agents=$(to_csv_or_none "${FAILED_SOFT_AGENTS[@]}")"
echo "failed_infra_agents=$(to_csv_or_none "${FAILED_INFRA_AGENTS[@]}")"
echo "actions=$(to_csv_or_none "${ACTIONS[@]}")"
echo "details_start"
for d in "${DETAILS[@]}"; do
  echo " - $d"
done
echo "details_end"
echo "VERDICT=$VERDICT"
echo "ACTION=$(to_csv_or_none "${ACTIONS[@]}")"
echo "RECEIPT=swarm_self_heal:$TS:$VERDICT"

exit 0
```

