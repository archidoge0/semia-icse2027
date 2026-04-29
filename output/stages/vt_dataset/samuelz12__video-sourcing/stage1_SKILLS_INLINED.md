---
name: video-sourcing
description: Run the Video Sourcing Agent with deterministic, concise chat UX for /video_sourcing using a pinned self-bootstrap runtime.
user-invocable: true
metadata: {"openclaw":{"os":["darwin","linux"],"homepage":"https://github.com/Memories-ai-labs/video-sourcing-agent","requires":{"bins":["git","uv"],"env":["GOOGLE_API_KEY","YOUTUBE_API_KEY"]}}}
---

# Video Sourcing Skill

Use this skill when the user asks to find, compare, or analyze social videos (YouTube, TikTok, Instagram, Twitter/X), or explicitly invokes `/video_sourcing`.

This workflow expects host runtime execution (sandbox mode off).
The runner auto-bootstraps a pinned runtime from `Memories-ai-labs/video-sourcing-agent@v0.2.3` when `VIDEO_SOURCING_AGENT_ROOT` is not set.

## Triggering

Run this workflow when either condition is true:

1. Message starts with `/video_sourcing`.
2. The user asks for video sourcing/trend/creator/brand analysis and wants concrete video links.

If `/video_sourcing` is used with no query body, ask for the missing query.

## Execution contract

1. Resolve query text:
   - `/video_sourcing ...` => strip `/video_sourcing` and use remaining text.
   - Free-form => use user message as query.
2. Default to compact mode:
   - `--event-detail compact`
3. If user asks for debugging/raw payloads:
   - Switch to `--event-detail verbose`

### `/video_sourcing` deterministic path

1. Build command with required args:
   - `<skill_dir>/scripts/run_video_query.sh --query "<query>" --event-detail <compact|verbose> --ux-mode three_message --progress-gate-seconds 10`
2. Start with `exec` using `background: true`.
3. Poll with `process` using `action: "poll"` every 2-4 seconds until process exits.
4. Parse NDJSON output and render only these events:
   - `started` => send: `Starting video sourcing...`
   - `ux_progress` => send concise middle progress updates from `summary` (throttled by runner)
     Send each `ux_progress` as a separate assistant message in Telegram.
   - terminal event (`complete`, `clarification_needed`, `error`) => send final message as-is
5. Do not forward raw `progress`, `tool_call`, or `tool_result` events for `/video_sourcing`.
6. Do not rewrite final answer tone/style; preserve the user's existing OpenClaw personality behavior.

Behavior target for `/video_sourcing`:

1. Fast run (<10s): 2 messages (`started`, terminal).
2. Longer run (>=10s): recurring throttled `ux_progress` updates, then terminal.

### Free-form path (non-strict)

1. Keep existing flexible behavior.
2. Build command without forcing `three_message` mode:
   - `<skill_dir>/scripts/run_video_query.sh --query "<query>" --event-detail <compact|verbose>`
3. Stream useful progress updates and final response naturally.

## Final response format

When terminal event is `complete`:

1. One short paragraph conclusion.
2. Top 3 video references only by default:
   - `title`
   - `url`
   - one-line relevance note
3. `Tools used: ...` with a compact status summary.

If fewer than 3 videos exist, show all available references.

When terminal event is `clarification_needed`:

1. Ask the clarification question directly.
2. Treat this as the final response for the current run.

When terminal event is `error`:

1. Send concise failure reason.
2. Include one actionable next step.

## Safety and fallback

1. If script fails due to missing env/tooling, explain exact missing piece (for example `VIDEO_SOURCING_AGENT_ROOT`, `uv`, or API key env var).
2. If `VIDEO_SOURCING_AGENT_ROOT` is unset, the runner uses managed path:
   - `~/.openclaw/data/video-sourcing-agent/v0.2.3`
3. `VIDEO_SOURCING_AGENT_ROOT` remains an advanced override for local development.
4. Keep response concise and action-oriented.
5. Never fabricate video URLs or metrics.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "samuelz12",
  "slug": "video-sourcing",
  "displayName": "Video Sourcing",
  "latest": {
    "version": "0.2.4",
    "publishedAt": 1771950935482,
    "commit": "https://github.com/openclaw/skills/commit/0e5afa7360b124d057c61b5dbfd502b2e1c631a1"
  },
  "history": [
    {
      "version": "0.2.2",
      "publishedAt": 1771900365326,
      "commit": "https://github.com/openclaw/skills/commit/5b57c9dcb00694404899f1cfd9c1f4bc393931d1"
    }
  ]
}
```

### scripts/run_video_query.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

PINNED_REPO_URL="https://github.com/Memories-ai-labs/video-sourcing-agent.git"
PINNED_TAG="v0.2.3"

OPENCLAW_HOME_DIR="${OPENCLAW_HOME:-${HOME}/.openclaw}"
MANAGED_BASE_DIR="${OPENCLAW_HOME_DIR}/data/video-sourcing-agent"
MANAGED_RELEASE_DIR="${MANAGED_BASE_DIR}/${PINNED_TAG}"
LOCK_DIR="${MANAGED_RELEASE_DIR}.lock"
BOOTSTRAP_MARKER="${MANAGED_RELEASE_DIR}/.openclaw_bootstrap_complete"

log_error() {
  echo "$1" >&2
}

require_binary() {
  local bin_name="$1"
  if ! command -v "${bin_name}" >/dev/null 2>&1; then
    log_error "Required binary not found on PATH: ${bin_name}"
    exit 2
  fi
}

require_env_key() {
  local env_key="$1"
  if [[ -z "${!env_key:-}" ]]; then
    log_error "Required environment variable is not set: ${env_key}"
    log_error "Set it in OpenClaw global env vars before running /video_sourcing."
    exit 2
  fi
}

acquire_lock() {
  mkdir -p "${MANAGED_BASE_DIR}"
  local wait_seconds=0
  local max_wait_seconds=180
  while ! mkdir "${LOCK_DIR}" 2>/dev/null; do
    sleep 1
    wait_seconds=$((wait_seconds + 1))
    if (( wait_seconds >= max_wait_seconds )); then
      log_error "Timed out waiting for bootstrap lock at ${LOCK_DIR}"
      log_error "If no install is running, remove the lock directory and retry."
      exit 2
    fi
  done
  trap 'rmdir "${LOCK_DIR}" >/dev/null 2>&1 || true' EXIT
}

bootstrap_managed_runtime() {
  require_binary git
  require_binary uv

  mkdir -p "${MANAGED_BASE_DIR}"

  if [[ -d "${MANAGED_RELEASE_DIR}" && ! -d "${MANAGED_RELEASE_DIR}/.git" ]]; then
    rm -rf "${MANAGED_RELEASE_DIR}"
  fi

  if [[ ! -d "${MANAGED_RELEASE_DIR}/.git" ]]; then
    git clone --depth 1 --branch "${PINNED_TAG}" "${PINNED_REPO_URL}" "${MANAGED_RELEASE_DIR}" \
      >/dev/null 2>&1 || {
      log_error "Failed to clone ${PINNED_REPO_URL} at tag ${PINNED_TAG}."
      log_error "Check network access and that the release tag exists."
      exit 2
    }
  else
    (
      cd "${MANAGED_RELEASE_DIR}"
      git fetch --depth 1 origin "refs/tags/${PINNED_TAG}:refs/tags/${PINNED_TAG}" >/dev/null 2>&1 || true
      git checkout --detach "${PINNED_TAG}" >/dev/null 2>&1 || {
        log_error "Failed to checkout pinned runtime tag ${PINNED_TAG}."
        exit 2
      }
    )
  fi

  (
    cd "${MANAGED_RELEASE_DIR}"
    uv sync --frozen --no-dev >/dev/null 2>&1 || {
      log_error "Failed to install runtime dependencies with uv sync."
      exit 2
    }
  )
}

resolve_runtime_root() {
  if [[ -n "${VIDEO_SOURCING_AGENT_ROOT:-}" ]]; then
    if [[ ! -d "${VIDEO_SOURCING_AGENT_ROOT}" ]]; then
      log_error "VIDEO_SOURCING_AGENT_ROOT does not point to a directory: ${VIDEO_SOURCING_AGENT_ROOT}"
      exit 2
    fi
    echo "${VIDEO_SOURCING_AGENT_ROOT}"
    return 0
  fi

  if [[ -f "${BOOTSTRAP_MARKER}" && ! -f "${MANAGED_RELEASE_DIR}/pyproject.toml" ]]; then
    log_error "Managed runtime is incomplete at ${MANAGED_RELEASE_DIR}; reinitializing."
    rm -f "${BOOTSTRAP_MARKER}" || true
  fi

  if [[ ! -f "${BOOTSTRAP_MARKER}" ]]; then
    acquire_lock
    if [[ ! -f "${BOOTSTRAP_MARKER}" ]]; then
      bootstrap_managed_runtime
      if ! : > "${BOOTSTRAP_MARKER}"; then
        log_error "Failed to create bootstrap marker at ${BOOTSTRAP_MARKER}"
        exit 2
      fi
    fi
  fi

  echo "${MANAGED_RELEASE_DIR}"
}

main() {
  require_binary uv
  require_env_key GOOGLE_API_KEY
  require_env_key YOUTUBE_API_KEY

  RUNTIME_ROOT="$(resolve_runtime_root)"
  cd "${RUNTIME_ROOT}"

  uv run python -m video_sourcing_agent.integrations.openclaw_runner "$@"
}

main "$@"
```

