---
slug: ollama-memory-embeddings
version: "1.0.4"
display_name: Ollama Memory Embeddings
displayName: Ollama Memory Embeddings
name: ollama-memory-embeddings
description: >
  Configure OpenClaw memory search to use Ollama as the embeddings server
  (OpenAI-compatible /v1/embeddings) instead of the built-in node-llama-cpp
  local GGUF loading. Includes interactive model selection and optional import
  of an existing local embedding GGUF into Ollama.
---

# Ollama Memory Embeddings

This skill configures OpenClaw memory search to use Ollama as the **embeddings
server** via its OpenAI-compatible `/v1/embeddings` endpoint.

> **Embeddings only.** This skill does not affect chat/completions routing —
> it only changes how memory-search embedding vectors are generated.

## What it does

- Installs this skill under `~/.openclaw/skills/ollama-memory-embeddings`
- Verifies Ollama is installed and reachable
- Lets the user choose an embedding model:
  - `embeddinggemma` (default — closest to OpenClaw built-in)
  - `nomic-embed-text` (strong quality, efficient)
  - `all-minilm` (smallest/fastest)
  - `mxbai-embed-large` (highest quality, larger)
- Optionally imports an existing local embedding GGUF into Ollama via
  `ollama create` (currently detects embeddinggemma, nomic-embed, all-minilm,
  and mxbai-embed GGUFs in known cache directories)
- Normalizes model names (handles `:latest` tag automatically)
- Updates `agents.defaults.memorySearch` in OpenClaw config (surgical — only
  touches keys this skill owns):
  - `provider = "openai"`
  - `model = <selected model>:latest`
  - `remote.baseUrl = "http://127.0.0.1:11434/v1/"`
  - `remote.apiKey = "ollama"` (required by client, ignored by Ollama)
- Performs a post-write config sanity check (reads back and validates JSON)
- Optionally restarts the OpenClaw gateway (with detection of available
  restart methods: `openclaw gateway restart`, systemd, launchd)
- Optional memory reindex during install (`openclaw memory index --force --verbose`)
- Runs a two-step verification:
  1. Checks model exists in `ollama list`
  2. Calls the embeddings endpoint and validates the response
- Adds an idempotent drift-enforcement command (`enforce.sh`)
- Adds optional config drift auto-healing watchdog (`watchdog.sh`)

## Install

```bash
bash ~/.openclaw/skills/ollama-memory-embeddings/install.sh
```

From this repository:

```bash
bash skills/ollama-memory-embeddings/install.sh
```

## Non-interactive usage

```bash
bash ~/.openclaw/skills/ollama-memory-embeddings/install.sh \
  --non-interactive \
  --model embeddinggemma \
  --reindex-memory auto
```

Bulletproof setup (install watchdog):

```bash
bash ~/.openclaw/skills/ollama-memory-embeddings/install.sh \
  --non-interactive \
  --model embeddinggemma \
  --reindex-memory auto \
  --install-watchdog \
  --watchdog-interval 60
```

> **Note:** In non-interactive mode, `--import-local-gguf auto` is treated as
> `no` (safe default). Use `--import-local-gguf yes` to explicitly opt in.

Options:

- `--model <id>`: one of `embeddinggemma`, `nomic-embed-text`, `all-minilm`, `mxbai-embed-large`
- `--import-local-gguf <auto|yes|no>`: default `no` (safer default; opt in with `yes`)
- `--import-model-name <name>`: default `embeddinggemma-local`
- `--restart-gateway <yes|no>`: default `no` (restart only when explicitly requested)
- `--skip-restart`: deprecated alias for `--restart-gateway no`
- `--openclaw-config <path>`: config file path override
- `--install-watchdog`: install launchd drift auto-heal watchdog (macOS)
- `--watchdog-interval <sec>`: watchdog interval (default 60)
- `--reindex-memory <auto|yes|no>`: memory rebuild mode (default `auto`)
- `--dry-run`: print planned changes and commands; make no modifications

## Verify

```bash
~/.openclaw/skills/ollama-memory-embeddings/verify.sh
```

Use `--verbose` to dump raw API response on failure:

```bash
~/.openclaw/skills/ollama-memory-embeddings/verify.sh --verbose
```

## Drift enforcement and auto-heal

Manually enforce desired state (safe to run repeatedly):

```bash
~/.openclaw/skills/ollama-memory-embeddings/enforce.sh \
  --model embeddinggemma \
  --openclaw-config ~/.openclaw/openclaw.json
```

Check for drift only:

```bash
~/.openclaw/skills/ollama-memory-embeddings/enforce.sh \
  --check-only \
  --model embeddinggemma
```

Run watchdog once (check + heal):

```bash
~/.openclaw/skills/ollama-memory-embeddings/watchdog.sh \
  --once \
  --model embeddinggemma
```

Install watchdog via launchd (macOS):

```bash
~/.openclaw/skills/ollama-memory-embeddings/watchdog.sh \
  --install-launchd \
  --model embeddinggemma \
  --interval-sec 60
```

## GGUF detection scope

The installer searches for embedding GGUFs matching these patterns in known
cache directories (`~/.node-llama-cpp/models`, `~/.cache/node-llama-cpp/models`,
`~/.cache/openclaw/models`):

- `*embeddinggemma*.gguf`
- `*nomic-embed*.gguf`
- `*all-minilm*.gguf`
- `*mxbai-embed*.gguf`

Other embedding GGUFs are not auto-detected. You can always import manually:

```bash
ollama create my-model -f /path/to/Modelfile
```

## Notes

- This does not modify OpenClaw package code. It only updates user config.
- A timestamped backup of config is written before changes.
- If no local GGUF exists, install proceeds by pulling the selected model from Ollama.
- Model names are normalized with `:latest` tag for consistent Ollama interaction.
- If embedding model changes, rebuild/re-embed existing memory vectors to avoid
  retrieval mismatch across incompatible vector spaces.
- With `--reindex-memory auto`, installer reindexes only when the effective
  embedding fingerprint changed (`provider`, `model`, `baseUrl`, `apiKey presence`).
- Drift checks require a non-empty apiKey but do not require a literal `"ollama"` value.
- Config backups are created only when a write is needed.
- Legacy schema fallback is supported: if `agents.defaults.memorySearch` is absent,
  the enforcer reads known legacy paths and mirrors writes to preserve compatibility.

## [Additional Markdown]

### LICENSE.md

MIT License

Copyright (c) 2026 vidarbrekke

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

### README.md

# ollama-memory-embeddings

Installable OpenClaw skill to use **Ollama as the embeddings server** for
memory search (OpenAI-compatible `/v1/embeddings`).

> **Embeddings only** — chat/completions routing is not affected.

This skill is available on [GitHub](https://github.com/vidarbrekke/OpenClaw-Ollama-Memory-Embeddings) under the MIT license.

## Features

- Interactive embedding model selection:
  - `embeddinggemma` (default — closest to OpenClaw built-in)
  - `nomic-embed-text` (strong quality, efficient)
  - `all-minilm` (smallest/fastest)
  - `mxbai-embed-large` (highest quality, larger)
- Optional import of a local embedding GGUF into Ollama (`ollama create`)
  - Detects: embeddinggemma, nomic-embed, all-minilm, mxbai-embed GGUFs
- Model name normalization (handles `:latest` tag automatically)
- Surgical OpenClaw config update (`agents.defaults.memorySearch`)
- Post-write config sanity check
- Smart gateway restart (detects available restart method)
- Two-step verification: model existence + endpoint response
- Non-interactive mode for automation (GGUF import is opt-in)
- Optional memory reindex during install (`--reindex-memory auto|yes|no`)
- Idempotent drift enforcement (`enforce.sh`)
- Optional auto-heal watchdog (`watchdog.sh`, launchd on macOS)
- Read-only audit report (`audit.sh`) — JSON or text, no config changes
- Optional structured logging (`LOG_FORMAT=json` for ndjson to stderr)

## Install

```bash
bash ~/.openclaw/skills/ollama-memory-embeddings/install.sh
```

Safer defaults are used unless explicitly overridden:
- No gateway restart (`--restart-gateway no`)
- No local GGUF scan/import (`--import-local-gguf no`)
- No watchdog install (unless `--install-watchdog`)

Preview everything without changing anything:

```bash
bash ~/.openclaw/skills/ollama-memory-embeddings/install.sh --dry-run
```

Bulletproof install (enforce + watchdog):

```bash
bash ~/.openclaw/skills/ollama-memory-embeddings/install.sh \
  --non-interactive \
  --model embeddinggemma \
  --reindex-memory auto \
  --install-watchdog \
  --watchdog-interval 60
```

From repo (run from project root):

```bash
bash dist/install.sh
```

## Non-interactive example

```bash
bash ~/.openclaw/skills/ollama-memory-embeddings/install.sh \
  --non-interactive \
  --model embeddinggemma \
  --reindex-memory auto \
  --import-local-gguf yes   # explicit opt-in; "auto" = "no" in non-interactive
```

## Verify

```bash
~/.openclaw/skills/ollama-memory-embeddings/verify.sh
~/.openclaw/skills/ollama-memory-embeddings/verify.sh --verbose   # dump raw response on failure
```

## Drift guard and self-heal

One-time check/heal:

```bash
~/.openclaw/skills/ollama-memory-embeddings/watchdog.sh --once --model embeddinggemma
```

Manual enforce (idempotent):

```bash
~/.openclaw/skills/ollama-memory-embeddings/enforce.sh --model embeddinggemma
```

Install launchd watchdog (macOS):

```bash
~/.openclaw/skills/ollama-memory-embeddings/watchdog.sh \
  --install-launchd \
  --model embeddinggemma \
  --interval-sec 60
```

Remove launchd watchdog:

```bash
~/.openclaw/skills/ollama-memory-embeddings/watchdog.sh --uninstall-launchd
```

## Uninstall / Revert

Best-effort revert using latest config backup:

```bash
~/.openclaw/skills/ollama-memory-embeddings/uninstall.sh
```

Optional restart after revert:

```bash
~/.openclaw/skills/ollama-memory-embeddings/uninstall.sh --restart-gateway yes
```

## Verify memory/embeddings (troubleshooting)

If an agent reports it can’t confirm memory/embeddings (e.g. “Operation not allowed” when running diagnostics), possible causes include tool permissions, gateway state, or a transient error—not necessarily a problem with the embeddings service. You can verify locally:

1. **Skill verification** (reads config, calls Ollama):
   ```bash
   ~/.openclaw/skills/ollama-memory-embeddings/verify.sh
   ~/.openclaw/skills/ollama-memory-embeddings/verify.sh --verbose   # dump response on failure
   ```
2. **Model present in Ollama:**
   ```bash
   ollama list
   ollama show nomic-embed-text   # or embeddinggemma, etc.
   ```
3. **Direct endpoint check:**
   ```bash
   curl -s -X POST http://127.0.0.1:11434/v1/embeddings \
     -H "Content-Type: application/json" \
     -d '{"model":"nomic-embed-text:latest","input":"test"}' | head -c 200
   ```
   A valid response includes `"object":"list"` and `"embedding":[...]`.

Common causes of memory search failure:
- **Model not in Ollama:** config says e.g. `nomic-embed-text:latest` but `ollama list` doesn’t show it → run `ollama pull nomic-embed-text`.
- **Wrong `provider`:** OpenClaw only accepts `memorySearch.provider: "openai"` for OpenAI-compatible endpoints (e.g. Ollama). Any other value (e.g. `remote`) causes config validation to fail (“Invalid input”) and can prevent the gateway from starting. Run `enforce.sh` to fix.
- **Ollama down or unreachable:** start Ollama and ensure `baseUrl` (e.g. `http://127.0.0.1:11434/v1/`) is correct.

## Audit (read-only)

Report commands, config drift, and recommended actions without changing anything:

```bash
~/.openclaw/skills/ollama-memory-embeddings/audit.sh
```

- **JSON** (default): one object to stdout (schema version 1.0.0; see project repo for full contract).
- **Text**: set `AUDIT_OUTPUT=text` for a human-readable summary.
- **Desired state**: set `AUDIT_MODEL` and `AUDIT_BASE_URL` to compare against specific values; exit 0 only when status is `ok`.

## Important: re-embed when changing model

If you switch embedding model, existing vectors may be incompatible with the new
vector space. Rebuild/re-embed your memory index after model changes to avoid
retrieval quality regressions.

Installer behavior:
- `--reindex-memory auto` (default): reindex only when embedding fingerprint changed (`provider`, `model`, `baseUrl`, `apiKey presence`).
- `--reindex-memory yes`: always run `openclaw memory index --force --verbose`.
- `--reindex-memory no`: never reindex automatically.

Notes:
- **Logging**: set `LOG_FORMAT=json` to emit one JSON log line per message (ndjson) to stderr: `{"ts":"...","level":"INFO|WARN|ERROR","msg":"..."}` for CI/automation.
- `enforce.sh --check-only` treats apiKey drift as **missing apiKey** (empty), not strict equality to `"ollama"`.
- Backups are created only when config changes are actually written.
- Legacy config fallback supported: if canonical `agents.defaults.memorySearch` is missing,
  scripts read known legacy paths and mirror updates for compatibility.

### SECURITY.md

# Security and Behavior Notes

This skill is shell-based and modifies local OpenClaw config. It is designed to be bounded, explicit, and reversible.

## Safe defaults

- `install.sh` defaults:
  - `--restart-gateway no`
  - `--import-local-gguf no`
  - watchdog not installed unless `--install-watchdog` is provided
- Use `--dry-run` to preview planned writes and commands without changing anything.

## Entry points

- `install.sh` - install and configure memory embeddings provider
- `verify.sh` - endpoint and model verification only
- `enforce.sh` - idempotent config enforcement with lock protection
- `watchdog.sh` - optional drift healing and optional launchd install
- `audit.sh` - read-only report (no mutation)
- `uninstall.sh` - best-effort revert using latest config backup

## External commands used

- Required: `bash`, `node`, `curl`, `ollama`
- Optional: `openclaw`, `launchctl`, `plutil`, `systemctl`

## Files and paths touched

- Reads/writes OpenClaw config (default): `~/.openclaw/openclaw.json`
- Backup files: `~/.openclaw/openclaw.json.bak.*`
- Installed skill files: `~/.openclaw/skills/ollama-memory-embeddings/`
- Optional watchdog plist (macOS): `~/Library/LaunchAgents/bot.molt.openclaw.embedding-guard.plist`
- Optional watchdog logs: `~/.openclaw/logs/embedding-guard.*.log`

## Network behavior

- Intended endpoint is local loopback Ollama (`http://127.0.0.1:11434`).
- Verification calls the configured embeddings endpoint.
- No data upload behavior is implemented.

## Persistence behavior

- Persistence is optional and explicit via `watchdog.sh --install-launchd` (or `install.sh --install-watchdog`).
- Remove persistence via `watchdog.sh --uninstall-launchd` or `uninstall.sh`.


## [Inlined Source Files]

### VERSION.txt

```text
1.0.4
```

### _meta.json

```json
{
  "owner": "vidarbrekke",
  "slug": "ollama-memory-embeddings",
  "displayName": "Ollama Memory Embeddings",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1770948602442,
    "commit": "https://github.com/openclaw/skills/commit/708e70a327d0d443010dac541838cf93892b8e0b"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1770813832556,
      "commit": "https://github.com/openclaw/skills/commit/03b815036e35e7e10bfcb8ba68cbd063c182c3ce"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770753165126,
      "commit": "https://github.com/openclaw/skills/commit/cd2c2de209ff74009232341528edb53e88270637"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770747527476,
      "commit": "https://github.com/openclaw/skills/commit/40f91266e464167fb4ecf89c476edd9289818e7e"
    }
  ]
}
```

### audit.sh

```shell
#!/usr/bin/env bash
# Read-only audit: report commands, config drift, and recommended actions (no execution).
# Output: JSON per AUDIT_REPORT_CONTRACT (schemaVersion 1.0.0).
set -euo pipefail
IFS=$'\n\t'

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COMMON_SH="${SCRIPT_DIR}/lib/common.sh"
CONFIG_CLI="${SCRIPT_DIR}/lib/config.js"
if [ ! -f "${COMMON_SH}" ] || [ ! -f "${CONFIG_CLI}" ]; then
  echo '{"schemaVersion":"1.0.0","status":"fail","error":"missing lib"}' >&2
  exit 1
fi
source "${COMMON_SH}"

CONFIG_PATH="${OPENCLAW_CONFIG_PATH:-${HOME}/.openclaw/openclaw.json}"
AUDIT_MODEL="${AUDIT_MODEL:-embeddinggemma:latest}"
AUDIT_BASE_URL="${AUDIT_BASE_URL:-http://127.0.0.1:11434/v1/}"
OUTPUT_FORMAT="${AUDIT_OUTPUT:-json}"

require_cmd node

# Normalize base URL for comparison (trailing /v1/)
_normalize_url() {
  local u="${1%/}"
  [[ "$u" != */v1 ]] && u="${u}/v1"
  echo "${u}/"
}

AUDIT_BASE_NORM="$(normalize_base_url "$AUDIT_BASE_URL")"

# Detect a single command: path and version (first line of --version or similar).
_detect_cmd() {
  local name="$1"
  local required="${2:-1}"
  local path version
  path="$(command -v "$name" 2>/dev/null)" || true
  if [ -z "$path" ]; then
    printf 'missing\t\t\t%s\n' "$required"
    return
  fi
  version=""
  case "$name" in
    node)   version="$("$path" --version 2>/dev/null | head -n1 | tr -d '\n')" || true ;;
    ollama) version="$("$path" --version 2>/dev/null | head -n1 | tr -d '\n')" || true ;;
    curl)   version="$("$path" --version 2>/dev/null | head -n1 | tr -d '\n')" || true ;;
    openclaw) version="$("$path" --version 2>/dev/null | head -n1 | tr -d '\n')" || version="unknown" ;;
    *)      version="unknown" ;;
  esac
  printf 'detected\t%s\t%s\t%s\n' "$path" "${version:-unknown}" "$required"
}

# Build commands.detected, .missing, .broken (sorted).
detected=()
missing=()
broken=()

for cmd in node ollama curl openclaw; do
  required=1
  [ "$cmd" = "openclaw" ] && required=0
  IFS=$'\t' read -r status path version req < <( _detect_cmd "$cmd" "$required" )
  if [ "$status" = "missing" ]; then
    if [ "$req" -eq 1 ]; then
      broken+=( "$(printf '{"name":"%s","required":true}' "$cmd")" )
    else
      missing+=( "$(printf '{"name":"%s","required":false}' "$cmd")" )
    fi
  else
    detected+=( "$(printf '{"name":"%s","path":"%s","version":"%s"}' "$cmd" "${path//\"/\\\"}" "${version//\"/\\\"}")" )
  fi
done

# Drift: run config.js check-drift
drift_detected="false"
drift_json="null"
if [ -f "$CONFIG_PATH" ]; then
  set +e
  node "${CONFIG_CLI}" check-drift "${CONFIG_PATH}" "${AUDIT_MODEL}" "${AUDIT_BASE_NORM}" >/dev/null 2>&1
  drift_status=$?
  set -e
  if [ "$drift_status" -eq 10 ]; then
    drift_detected="true"
    current_fp="$(node "${CONFIG_CLI}" fingerprint "$CONFIG_PATH")"
    drift_json="$(printf '{"detected":true,"expected":{"provider":"openai","model":"%s","baseUrl":"%s","apiKeyPolicy":"non-empty"},"actual":%s}' "$AUDIT_MODEL" "$AUDIT_BASE_NORM" "$current_fp")"
  fi
else
  drift_detected="true"
  drift_json='{"detected":true,"error":"config file not found"}'
fi

# Status and summary
status="ok"
issues_total=0
critical=0
high=0
medium=0
low=0
if [ ${#broken[@]} -gt 0 ]; then
  status="fail"
  critical=${#broken[@]}
  issues_total=$((issues_total + critical))
fi
if [ "$drift_detected" = "true" ]; then
  [ "$status" = "ok" ] && status="warn"
  high=$((high + 1))
  issues_total=$((issues_total + 1))
fi
if [ ${#missing[@]} -gt 0 ]; then
  [ "$status" = "ok" ] && status="warn"
  low=$((low + ${#missing[@]}))
  issues_total=$((issues_total + ${#missing[@]}))
fi

# Recommended actions (audit-only: never autoExecutable)
recommended=()
if [ "$drift_detected" = "true" ]; then
  recommended+=( '{"id":"fix_drift","priority":"high","description":"Run enforce.sh to apply desired memorySearch config","autoExecutable":false}' )
fi
if [ ${#broken[@]} -gt 0 ]; then
  recommended+=( '{"id":"install_missing_commands","priority":"high","description":"Install missing required commands (node, ollama, curl)","autoExecutable":false}' )
fi

# Sort recommended by priority then id (already ordered)
# Build JSON arrays (bash 4+ associative order; we build by hand for portability)
detected_str="["
for i in "${!detected[@]}"; do
  [ "$i" -gt 0 ] && detected_str+=","
  detected_str+="${detected[$i]}"
done
detected_str+="]"

missing_str="["
for i in "${!missing[@]}"; do
  [ "$i" -gt 0 ] && missing_str+=","
  missing_str+="${missing[$i]}"
done
missing_str+="]"

broken_str="["
for i in "${!broken[@]}"; do
  [ "$i" -gt 0 ] && broken_str+=","
  broken_str+="${broken[$i]}"
done
broken_str+="]"

rec_str="["
for i in "${!recommended[@]}"; do
  [ "$i" -gt 0 ] && rec_str+=","
  rec_str+="${recommended[$i]}"
done
rec_str+="]"

generated_at="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
host="$(hostname 2>/dev/null || echo "unknown")"
os="$(uname -s 2>/dev/null || echo "unknown")"
arch="$(uname -m 2>/dev/null || echo "unknown")"

# Emit single JSON object (one line for ndjson, or pretty for human)
if [ "$OUTPUT_FORMAT" = "text" ]; then
  status_upper="$(echo "$status" | tr '[:lower:]' '[:upper:]')"
  echo "Audit Status: ${status_upper} (${issues_total} findings: ${critical} critical, ${high} high, ${medium} medium, ${low} low)"
  echo ""
  echo "Environment:"
  echo "- Host: ${host} (${os}/${arch})"
  echo "- Config: ${CONFIG_PATH}"
  echo ""
  echo "Commands: detected ${#detected[@]}, missing ${#missing[@]}, broken ${#broken[@]}"
  echo ""
  if [ "$drift_detected" = "true" ]; then
    echo "Config Drift: detected (run enforce.sh to fix)"
  else
    echo "Config Drift: none"
  fi
  echo ""
  echo "Note: Audit-only mode did not execute any changes."
else
  cat <<EOF
{
  "schemaVersion": "1.0.0",
  "generatedAt": "${generated_at}",
  "tool": { "name": "ollama-memory-embeddings-audit", "version": "1.0.0" },
  "target": {
    "host": "${host}",
    "os": "${os}",
    "arch": "${arch}",
    "configPath": "${CONFIG_PATH}"
  },
  "status": "${status}",
  "summary": {
    "issuesTotal": ${issues_total},
    "critical": ${critical},
    "high": ${high},
    "medium": ${medium},
    "low": ${low}
  },
  "commands": {
    "detected": ${detected_str},
    "missing": ${missing_str},
    "broken": ${broken_str}
  },
  "drift": ${drift_json},
  "recommendedActions": ${rec_str},
  "notes": ["Audit-only mode did not execute any changes."]
}
EOF
fi

[ "$status" = "ok" ] && exit 0 || exit 1
```

### enforce.sh

```shell
#!/usr/bin/env bash
# Enforce OpenClaw memorySearch to use Ollama embeddings settings.
# Idempotent: safe to run repeatedly.
set -euo pipefail
IFS=$'\n\t'

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COMMON_SH="${SCRIPT_DIR}/lib/common.sh"
CONFIG_CLI="${SCRIPT_DIR}/lib/config.js"
if [ ! -f "${COMMON_SH}" ]; then
  echo "[ERROR] Missing shared helper: ${COMMON_SH}" >&2
  exit 1
fi
if [ ! -f "${CONFIG_CLI}" ]; then
  echo "[ERROR] Missing config helper: ${CONFIG_CLI}" >&2
  exit 1
fi
source "${COMMON_SH}"

MODEL=""
BASE_URL="http://127.0.0.1:11434/v1/"
CONFIG_PATH="${OPENCLAW_CONFIG_PATH:-${HOME}/.openclaw/openclaw.json}"
CHECK_ONLY=0
QUIET=0
RESTART_ON_CHANGE=0
API_KEY_VALUE="ollama"
LOCK_TIMEOUT_SEC="${OPENCLAW_LOCK_TIMEOUT_SEC:-30}"
LOCK_STALE_SEC="${OPENCLAW_LOCK_STALE_SEC:-600}"
LOCK_DIR=""
LOCK_HELD=0

usage() {
  cat <<'EOF'
Usage:
  enforce.sh [options]

Options:
  --model <id>              embedding model id (required unless already in config)
  --base-url <url>          Ollama OpenAI-compatible base URL (default: http://127.0.0.1:11434/v1/)
  --openclaw-config <path>  OpenClaw config path (default: ~/.openclaw/openclaw.json)
  --api-key-value <value>   apiKey to set if missing (default: ollama)
  --check-only              exit non-zero if drift is detected, do not modify config
  --restart-on-change       restart gateway if config was changed
  --quiet                   suppress non-error output
  --help                    show help

Exit codes:
  0  success (no drift or drift healed)
  10 drift detected in --check-only mode
  1  error
EOF
}

while [ $# -gt 0 ]; do
  case "$1" in
    --model) MODEL="$2"; shift 2 ;;
    --base-url) BASE_URL="$2"; shift 2 ;;
    --openclaw-config) CONFIG_PATH="$2"; shift 2 ;;
    --api-key-value) API_KEY_VALUE="$2"; shift 2 ;;
    --check-only) CHECK_ONLY=1; shift ;;
    --restart-on-change) RESTART_ON_CHANGE=1; shift ;;
    --quiet) QUIET=1; shift ;;
    --help|-h) usage; exit 0 ;;
    *) echo "Unknown option: $1"; usage; exit 1 ;;
  esac
done

restart_gateway() {
  if ! command -v openclaw >/dev/null 2>&1; then
    log_info "openclaw CLI not found; skip restart."
    return 0
  fi
  if openclaw gateway restart 2>/dev/null; then
    log_info "Gateway restarted."
    return 0
  fi
  log_warn "openclaw gateway restart failed; restart manually."
  return 1
}

require_cmd node

mkdir -p "$(dirname "$CONFIG_PATH")"
[ -f "$CONFIG_PATH" ] || echo "{}" > "$CONFIG_PATH"

BASE_URL_NORM="$(normalize_base_url "$BASE_URL")"

release_lock() {
  if [ "${LOCK_HELD}" -eq 1 ] && [ -n "${LOCK_DIR}" ] && [ -d "${LOCK_DIR}" ]; then
    rm -rf "${LOCK_DIR}" || true
  fi
  LOCK_HELD=0
}
trap release_lock EXIT INT TERM

acquire_lock() {
  LOCK_DIR="${CONFIG_PATH}.lock"
  local start_epoch now_epoch waited lock_started lock_pid lock_age
  start_epoch="$(date +%s)"
  while ! mkdir "${LOCK_DIR}" 2>/dev/null; do
    now_epoch="$(date +%s)"
    waited=$((now_epoch - start_epoch))
    if [ "${waited}" -ge "${LOCK_TIMEOUT_SEC}" ]; then
      log_err "Timed out waiting for lock: ${LOCK_DIR} (waited ${LOCK_TIMEOUT_SEC}s)"
      return 1
    fi

    lock_started=""
    lock_pid=""
    if [ -f "${LOCK_DIR}/meta" ]; then
      lock_started="$(awk -F= '/^started_epoch=/{print $2}' "${LOCK_DIR}/meta" 2>/dev/null || true)"
      lock_pid="$(awk -F= '/^pid=/{print $2}' "${LOCK_DIR}/meta" 2>/dev/null || true)"
    fi
    lock_age=0
    if [ -n "${lock_started}" ] 2>/dev/null; then
      lock_age=$((now_epoch - lock_started))
    fi

    # Stale lock recovery: timed out lock or dead PID.
    if [ "${lock_age}" -ge "${LOCK_STALE_SEC}" ] || { [ -n "${lock_pid}" ] && ! kill -0 "${lock_pid}" 2>/dev/null; }; then
      log_warn "Recovering stale lock at ${LOCK_DIR}"
      rm -rf "${LOCK_DIR}" || true
      continue
    fi
    sleep 1
  done

  {
    printf 'pid=%s\n' "$$"
    printf 'started_epoch=%s\n' "$(date +%s)"
    printf 'started_utc=%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
    printf 'host=%s\n' "$(hostname 2>/dev/null || echo unknown)"
  } > "${LOCK_DIR}/meta"
  LOCK_HELD=1
}

# If model omitted, try current config model; otherwise enforce requires explicit model.
if [ -z "$MODEL" ]; then
  MODEL="$(node "${CONFIG_CLI}" resolve-model "$CONFIG_PATH")"
fi

if [ -z "$MODEL" ]; then
  echo "ERROR: no model provided and no existing memorySearch.model in config."
  exit 1
fi
MODEL_NORM="$(normalize_model "$MODEL")"
if [ -z "$API_KEY_VALUE" ]; then
  echo "ERROR: --api-key-value must be non-empty."
  exit 1
fi

export CONFIG_PATH MODEL_NORM BASE_URL_NORM API_KEY_VALUE
if [ "$CHECK_ONLY" -eq 1 ]; then
  set +e
  node "${CONFIG_CLI}" check-drift "${CONFIG_PATH}" "${MODEL_NORM}" "${BASE_URL_NORM}"
  status=$?
  set -e
  if [ "$status" -eq 0 ]; then
    log_info "No drift detected."
    exit 0
  elif [ "$status" -eq 10 ]; then
    log_info "Drift detected."
    exit 10
  else
    log_err "drift check failed."
    exit 1
  fi
fi

if ! acquire_lock; then
  exit 1
fi

set +e
PLAN_OUT="$(node "${CONFIG_CLI}" plan-enforce "${CONFIG_PATH}" "${MODEL_NORM}" "${BASE_URL_NORM}" "${API_KEY_VALUE}")"
status=$?
set -e

if [ "$status" -ne 0 ]; then
  log_err "failed to plan memorySearch enforcement."
  exit 1
fi

CHANGED="$(printf "%s\n" "$PLAN_OUT" | sed -n '1p')"
PROVIDER_NOW="$(printf "%s\n" "$PLAN_OUT" | sed -n '2p')"
MODEL_NOW="$(printf "%s\n" "$PLAN_OUT" | sed -n '3p')"
BASE_NOW="$(printf "%s\n" "$PLAN_OUT" | sed -n '4p')"
APIKEY_NOW="$(printf "%s\n" "$PLAN_OUT" | sed -n '5p')"
ACTIVE_PATH="$(printf "%s\n" "$PLAN_OUT" | sed -n '6p')"
MIRRORING_LEGACY="$(printf "%s\n" "$PLAN_OUT" | sed -n '7p')"

if [ "$CHANGED" = "changed" ]; then
  BACKUP_PATH="${CONFIG_PATH}.bak.$(date -u +%Y-%m-%dT%H-%M-%SZ)"
  cp "$CONFIG_PATH" "$BACKUP_PATH"
  node "${CONFIG_CLI}" apply-enforce "${CONFIG_PATH}" "${MODEL_NORM}" "${BASE_URL_NORM}" "${API_KEY_VALUE}"
fi

log_info "Config: ${CONFIG_PATH}"
if [ "$CHANGED" = "changed" ]; then
  log_info "Backup: ${BACKUP_PATH}"
fi
log_info "provider=${PROVIDER_NOW}"
log_info "model=${MODEL_NOW}"
log_info "baseUrl=${BASE_NOW}"
log_info "apiKey=${APIKEY_NOW}"
if [ -n "$ACTIVE_PATH" ] && [ "$ACTIVE_PATH" != "agents.defaults.memorySearch" ]; then
  log_info "legacyPathDetected=${ACTIVE_PATH}"
fi
if [ "$MIRRORING_LEGACY" = "yes" ]; then
  log_info "legacyMirrored=yes"
fi

if [ "$CHANGED" = "changed" ]; then
  log_info "Drift healed: memorySearch settings updated."
  if [ "$RESTART_ON_CHANGE" -eq 1 ]; then
    restart_gateway || true
  fi
else
  log_info "No changes required."
fi
```

### install.sh

```shell
#!/usr/bin/env bash
# Install and configure OpenClaw memory embeddings via Ollama.
# Can run from repo path or from ~/.openclaw/skills/ollama-memory-embeddings.
set -euo pipefail
IFS=$'\n\t'

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COMMON_SH="${SKILL_DIR}/lib/common.sh"
CONFIG_CLI="${SKILL_DIR}/lib/config.js"
if [ ! -f "${COMMON_SH}" ]; then
  echo "[ERROR] Missing shared helper: ${COMMON_SH}" >&2
  exit 1
fi
if [ ! -f "${CONFIG_CLI}" ]; then
  echo "[ERROR] Missing config helper: ${CONFIG_CLI}" >&2
  exit 1
fi
source "${COMMON_SH}"
OPENCLAW_DIR="${HOME}/.openclaw"
SKILLS_DIR="${OPENCLAW_DIR}/skills/ollama-memory-embeddings"

MODEL="${EMBEDDING_MODEL:-embeddinggemma}"
IMPORT_LOCAL_GGUF="${IMPORT_LOCAL_GGUF:-no}"  # auto|yes|no (default no for safer behavior)
IMPORT_MODEL_NAME="${IMPORT_MODEL_NAME:-embeddinggemma-local}"
NON_INTERACTIVE=0
RESTART_GATEWAY="${RESTART_GATEWAY:-no}" # yes|no (default no for safer behavior)
INSTALL_WATCHDOG=0
WATCHDOG_INTERVAL=60
REINDEX_MEMORY="auto" # auto|yes|no
CONFIG_PATH="${OPENCLAW_CONFIG_PATH:-${OPENCLAW_DIR}/openclaw.json}"
TMP_ENFORCE_LOG=""
DRY_RUN=0

usage() {
  cat <<'EOF'
Usage:
  install.sh [options]

Configures OpenClaw memory search to use Ollama as the embeddings server
(OpenAI-compatible /v1/embeddings). This is embeddings only — chat/completions
routing is not affected.

Options:
  --model <id>                embeddinggemma | nomic-embed-text | all-minilm | mxbai-embed-large
  --import-local-gguf <mode>  auto | yes | no   (default: no)
                              Use yes to explicitly scan/import a local GGUF.
  --import-model-name <name>  model name to create in Ollama (default: embeddinggemma-local)
  --openclaw-config <path>    OpenClaw config path (default: ~/.openclaw/openclaw.json)
  --non-interactive           do not prompt; use supplied/default values
  --restart-gateway <mode>    yes | no (default: no)
  --skip-restart              deprecated alias for --restart-gateway no
  --install-watchdog          install drift auto-heal watchdog via launchd (macOS)
  --watchdog-interval <sec>   watchdog check interval in seconds (default: 60)
  --reindex-memory <mode>     auto | yes | no (default: auto)
                              auto: reindex only if embedding fingerprint changed
  --dry-run                   print planned changes, then exit without modifying anything
  --help                      show help
EOF
}

while [ $# -gt 0 ]; do
  case "$1" in
    --model) MODEL="$2"; shift 2 ;;
    --import-local-gguf) IMPORT_LOCAL_GGUF="$2"; shift 2 ;;
    --import-model-name) IMPORT_MODEL_NAME="$2"; shift 2 ;;
    --openclaw-config) CONFIG_PATH="$2"; shift 2 ;;
    --non-interactive) NON_INTERACTIVE=1; shift ;;
    --restart-gateway) RESTART_GATEWAY="$2"; shift 2 ;;
    --skip-restart) RESTART_GATEWAY="no"; shift ;;
    --install-watchdog) INSTALL_WATCHDOG=1; shift ;;
    --watchdog-interval) WATCHDOG_INTERVAL="$2"; shift 2 ;;
    --reindex-memory) REINDEX_MEMORY="$2"; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    --help|-h) usage; exit 0 ;;
    *) echo "Unknown option: $1"; usage; exit 1 ;;
  esac
done

# ── Helpers ──────────────────────────────────────────────────────────────────

cleanup() {
  if [ -n "${TMP_ENFORCE_LOG:-}" ] && [ -f "${TMP_ENFORCE_LOG:-}" ]; then
    rm -f "${TMP_ENFORCE_LOG}"
  fi
}
trap cleanup EXIT INT TERM

validate_model() {
  case "$1" in
    embeddinggemma|nomic-embed-text|all-minilm|mxbai-embed-large) return 0 ;;
    *) echo "ERROR: invalid model '$1'"; exit 1 ;;
  esac
}

validate_import_mode() {
  case "$1" in
    auto|yes|no) return 0 ;;
    *) echo "ERROR: invalid import mode '$1' (expected auto|yes|no)"; exit 1 ;;
  esac
}

validate_reindex_mode() {
  case "$1" in
    auto|yes|no) return 0 ;;
    *) echo "ERROR: invalid reindex mode '$1' (expected auto|yes|no)"; exit 1 ;;
  esac
}

validate_restart_mode() {
  case "$1" in
    yes|no) return 0 ;;
    *) echo "ERROR: invalid restart mode '$1' (expected yes|no)"; exit 1 ;;
  esac
}

ollama_running() {
  curl -fsS "http://127.0.0.1:11434/api/tags" >/dev/null 2>&1
}

# Search for any embedding GGUF (embeddinggemma, nomic-embed, all-minilm, mxbai-embed).
# Currently scoped to known node-llama-cpp / OpenClaw cache directories.
find_local_embedding_gguf() {
  local dirs=(
    "$HOME/.node-llama-cpp/models"
    "$HOME/.cache/node-llama-cpp/models"
    "$HOME/.cache/openclaw/models"
  )
  local d
  for d in "${dirs[@]}"; do
    [ -d "$d" ] || continue
    while IFS= read -r -d '' file; do
      echo "$file"
      return 0
    done < <(find "$d" -type f \( \
      -name "*embeddinggemma*.gguf" -o \
      -name "*nomic-embed*.gguf" -o \
      -name "*all-minilm*.gguf" -o \
      -name "*mxbai-embed*.gguf" \
    \) -print0 2>/dev/null)
  done
  return 1
}

gguf_matches_selected_model() {
  local gguf="$1"
  local model="$2"
  case "$model" in
    embeddinggemma) [[ "$gguf" == *embeddinggemma* ]] ;;
    nomic-embed-text) [[ "$gguf" == *nomic-embed* ]] ;;
    all-minilm) [[ "$gguf" == *all-minilm* ]] ;;
    mxbai-embed-large) [[ "$gguf" == *mxbai-embed* ]] ;;
    *) return 1 ;;
  esac
}

guess_model_from_gguf() {
  local gguf="$1"
  if [[ "$gguf" == *embeddinggemma* ]]; then
    echo "embeddinggemma"
  elif [[ "$gguf" == *nomic-embed* ]]; then
    echo "nomic-embed-text"
  elif [[ "$gguf" == *all-minilm* ]]; then
    echo "all-minilm"
  elif [[ "$gguf" == *mxbai-embed* ]]; then
    echo "mxbai-embed-large"
  else
    echo "unknown"
  fi
}

prompt_model_if_needed() {
  if [ "$NON_INTERACTIVE" -eq 1 ]; then
    return 0
  fi
  echo "Choose embedding model for Ollama:"
  echo "  1) embeddinggemma (default — closest to OpenClaw built-in)"
  echo "  2) nomic-embed-text (strong quality, efficient)"
  echo "  3) all-minilm (smallest/fastest)"
  echo "  4) mxbai-embed-large (highest quality, larger)"
  printf "Selection [1-4, default 1]: "
  read -r pick
  case "${pick:-1}" in
    1) MODEL="embeddinggemma" ;;
    2) MODEL="nomic-embed-text" ;;
    3) MODEL="all-minilm" ;;
    4) MODEL="mxbai-embed-large" ;;
    *) echo "Invalid selection."; exit 1 ;;
  esac
}

# Check if model exists in Ollama (handles :latest normalization).
model_exists_in_ollama() {
  local model_tagged
  model_tagged="$(normalize_model "$1")"
  # Also check untagged form: ollama list may show either.
  # Fixed-string matching avoids regex pitfalls from model names.
  ollama list 2>/dev/null | awk 'NR>1{print $1}' | grep -qFx "${1}" 2>/dev/null || \
    ollama list 2>/dev/null | awk 'NR>1{print $1}' | grep -qFx "${model_tagged}" 2>/dev/null
}

import_gguf_to_ollama() {
  local gguf="$1"
  local name="$2"
  local tmp
  tmp="$(mktemp)"
  local old_trap
  old_trap="$(trap -p EXIT || true)"
  trap 'rm -f "$tmp"' EXIT INT TERM
  echo "FROM \"$gguf\"" > "$tmp"
  set +e
  ollama create "$name" -f "$tmp"
  local status=$?
  set -e
  rm -f "$tmp"
  if [ -n "$old_trap" ]; then
    eval "$old_trap"
  else
    trap - EXIT INT TERM
  fi
  return "$status"
}

# Detect gateway restart method.
restart_gateway() {
  # Try openclaw gateway restart first
  if openclaw gateway restart 2>/dev/null; then
    return 0
  fi

  echo ""
  echo "WARNING: 'openclaw gateway restart' did not succeed."
  echo "Please restart the gateway manually using one of:"
  echo ""
  # macOS launchd
  if [ "$(uname)" = "Darwin" ] && launchctl list 2>/dev/null | grep -q openclaw 2>/dev/null; then
    local uid
    uid="$(id -u)"
    echo "  macOS (launchd):  launchctl kickstart -k gui/${uid}/bot.molt.gateway"
  fi
  # Linux systemd
  if command -v systemctl >/dev/null 2>&1 && systemctl --user is-enabled openclaw-gateway 2>/dev/null; then
    echo "  Linux (systemd):  systemctl --user restart openclaw-gateway"
  fi
  echo "  Manual:           stop and re-run 'openclaw gateway'"
  echo ""
  return 1
}

# ── Main ─────────────────────────────────────────────────────────────────────

echo "Installing ollama-memory-embeddings..."
echo ""
echo "This configures OpenClaw memory search to use Ollama as the embeddings"
echo "server (OpenAI-compatible /v1/embeddings). Chat routing is not affected."
echo ""

require_cmd node
require_cmd curl
require_cmd ollama

# openclaw CLI is optional (needed for restart only)
if ! command -v openclaw >/dev/null 2>&1; then
  echo "NOTE: 'openclaw' CLI not found. Gateway restart will be skipped."
  RESTART_GATEWAY="no"
fi

validate_model "$MODEL"
validate_import_mode "$IMPORT_LOCAL_GGUF"
validate_reindex_mode "$REINDEX_MEMORY"
validate_restart_mode "$RESTART_GATEWAY"

if ! ollama_running; then
  log_err "Ollama is not reachable at http://127.0.0.1:11434"
  log_info "Start Ollama first, then re-run installer."
  exit 1
fi

prompt_model_if_needed
validate_model "$MODEL"

# ── GGUF detection and optional import ───────────────────────────────────────

LOCAL_GGUF=""
LOCAL_GGUF_MATCHES_MODEL=0
if [ "$IMPORT_LOCAL_GGUF" != "no" ]; then
  if LOCAL_GGUF="$(find_local_embedding_gguf)"; then
    echo "Detected local embedding GGUF:"
    echo "  $LOCAL_GGUF"
    if gguf_matches_selected_model "$LOCAL_GGUF" "$MODEL"; then
      LOCAL_GGUF_MATCHES_MODEL=1
    else
      DETECTED_GGUF_MODEL="$(guess_model_from_gguf "$LOCAL_GGUF")"
      echo "Local GGUF does not match selected model '${MODEL}' (detected: ${DETECTED_GGUF_MODEL}); skipping GGUF import prompt."
    fi
  fi
fi

MODEL_TO_USE="$MODEL"
WILL_IMPORT="no"

if [ -n "$LOCAL_GGUF" ] && [ "$LOCAL_GGUF_MATCHES_MODEL" -eq 1 ]; then
  case "$IMPORT_LOCAL_GGUF" in
    yes) WILL_IMPORT="yes" ;;
    no) WILL_IMPORT="no" ;;
    auto)
      if [ "$NON_INTERACTIVE" -eq 1 ]; then
        # In non-interactive mode, auto = no (safe default; use --import-local-gguf yes to opt in)
        WILL_IMPORT="no"
        echo "Non-interactive mode: skipping GGUF import (use --import-local-gguf yes to enable)."
      else
        printf "Import local GGUF into Ollama as '%s'? [Y/n]: " "$IMPORT_MODEL_NAME"
        read -r yn
        case "${yn:-Y}" in
          Y|y|yes|YES) WILL_IMPORT="yes" ;;
          *) WILL_IMPORT="no" ;;
        esac
      fi
      ;;
  esac
elif [ -n "$LOCAL_GGUF" ] && [ "$IMPORT_LOCAL_GGUF" = "yes" ]; then
  log_warn "--import-local-gguf yes ignored because detected GGUF does not match selected model '${MODEL}'."
fi

if [ "$WILL_IMPORT" = "yes" ]; then
  echo "Importing local GGUF into Ollama as: ${IMPORT_MODEL_NAME}"
  if import_gguf_to_ollama "$LOCAL_GGUF" "$IMPORT_MODEL_NAME"; then
    MODEL_TO_USE="$IMPORT_MODEL_NAME"
    echo "Import succeeded."
  else
    echo "WARNING: import failed. Falling back to pulling '${MODEL}'."
  fi
fi

# ── Ensure model is available in Ollama ──────────────────────────────────────

if ! model_exists_in_ollama "$MODEL_TO_USE"; then
  echo "Pulling Ollama model: ${MODEL_TO_USE}"
  ollama pull "$MODEL_TO_USE"
fi

# Normalize for config and API calls
MODEL_TO_USE_CANON="$(normalize_model "$MODEL_TO_USE")"
echo "Using model: ${MODEL_TO_USE_CANON}"

# ── Dry run plan ─────────────────────────────────────────────────────────────
if [ "$DRY_RUN" -eq 1 ]; then
  echo ""
  echo "DRY RUN: no files or services will be changed."
  echo "Would modify:"
  echo "  - ${SKILLS_DIR}/ (skill files)"
  echo "  - ${CONFIG_PATH} (OpenClaw config)"
  echo "Would set memorySearch keys:"
  echo "  - provider: openai"
  echo "  - model: ${MODEL_TO_USE_CANON}"
  echo "  - remote.baseUrl: http://127.0.0.1:11434/v1/"
  echo "  - remote.apiKey: (set)"
  echo "Would run:"
  echo "  - ${SKILLS_DIR}/enforce.sh --model ${MODEL_TO_USE_CANON} --openclaw-config ${CONFIG_PATH} --base-url http://127.0.0.1:11434/v1/"
  if [ "$RESTART_GATEWAY" = "yes" ]; then
    echo "  - gateway restart"
  else
    echo "  - gateway restart skipped (default)"
  fi
  if [ "$INSTALL_WATCHDOG" -eq 1 ]; then
    echo "  - watchdog install via launchd (${WATCHDOG_INTERVAL}s)"
  else
    echo "  - watchdog install skipped (default)"
  fi
  if [ "$IMPORT_LOCAL_GGUF" = "no" ]; then
    echo "  - local GGUF scan/import skipped (default)"
  else
    echo "  - local GGUF import mode: ${IMPORT_LOCAL_GGUF}"
  fi
  echo "  - verify endpoint"
  echo "  - memory reindex mode: ${REINDEX_MEMORY}"
  exit 0
fi

# ── Install skill files ─────────────────────────────────────────────────────

echo ""
echo "1. Skill files -> ${SKILLS_DIR}/"
mkdir -p "$SKILLS_DIR"
for f in VERSION.txt SKILL.md README.md SECURITY.md LICENSE.md install.sh verify.sh uninstall.sh; do
  if [ -f "${SKILL_DIR}/${f}" ]; then
    # Avoid copying a file onto itself when running from installed skill path.
    if [ "${SKILL_DIR}/${f}" != "${SKILLS_DIR}/${f}" ]; then
      cp "${SKILL_DIR}/${f}" "${SKILLS_DIR}/"
    fi
  fi
done
for f in enforce.sh watchdog.sh audit.sh; do
  if [ -f "${SKILL_DIR}/${f}" ]; then
    if [ "${SKILL_DIR}/${f}" != "${SKILLS_DIR}/${f}" ]; then
      cp "${SKILL_DIR}/${f}" "${SKILLS_DIR}/"
    fi
  fi
done
mkdir -p "${SKILLS_DIR}/lib"
for f in common.sh config.js; do
  if [ -f "${SKILL_DIR}/lib/${f}" ]; then
    if [ "${SKILL_DIR}/lib/${f}" != "${SKILLS_DIR}/lib/${f}" ]; then
      cp "${SKILL_DIR}/lib/${f}" "${SKILLS_DIR}/lib/"
    fi
  fi
done
chmod +x "${SKILLS_DIR}/install.sh" "${SKILLS_DIR}/verify.sh" "${SKILLS_DIR}/enforce.sh" "${SKILLS_DIR}/watchdog.sh" "${SKILLS_DIR}/audit.sh" "${SKILLS_DIR}/uninstall.sh" 2>/dev/null || true
chmod +x "${SKILLS_DIR}/lib/config.js" 2>/dev/null || true

# ── Config backup ────────────────────────────────────────────────────────────

mkdir -p "$(dirname "$CONFIG_PATH")"
if [ -f "$CONFIG_PATH" ]; then
  BACKUP_PATH="${CONFIG_PATH}.bak.$(date -u +%Y-%m-%dT%H-%M-%SZ)"
  cp "$CONFIG_PATH" "$BACKUP_PATH"
  echo "2. Config backup -> ${BACKUP_PATH}"
else
  echo "{}" > "$CONFIG_PATH"
  echo "2. Config created -> ${CONFIG_PATH}"
fi

# Capture pre-change embedding fingerprint to decide if reindex is needed.
PRE_MS="$(node "${CONFIG_CLI}" fingerprint "$CONFIG_PATH")"

# ── Enforce config (single source of truth) ───────────────────────────────────

TMP_ENFORCE_LOG="$(mktemp)"
if ! "${SKILLS_DIR}/enforce.sh" \
  --model "${MODEL_TO_USE_CANON}" \
  --openclaw-config "${CONFIG_PATH}" \
  --base-url "http://127.0.0.1:11434/v1/" >"${TMP_ENFORCE_LOG}" 2>&1; then
  log_err "Config enforcement failed."
  log_info "Last 50 lines from enforce.sh output:"
  tail -n 50 "${TMP_ENFORCE_LOG}" || true
  exit 1
fi
rm -f "${TMP_ENFORCE_LOG}"
TMP_ENFORCE_LOG=""

# ── Post-write sanity check ─────────────────────────────────────────────────

echo "3. Config updated -> ${CONFIG_PATH}"
echo ""
echo "   Verifying config write..."
if ! SANITY="$(node "${CONFIG_CLI}" sanity "$CONFIG_PATH")"; then
  log_err "config sanity check failed"
  echo "$SANITY"
  exit 1
fi
echo "   provider:  $(printf "%s\n" "$SANITY" | sed -n "s/^provider://p")"
echo "   model:     $(printf "%s\n" "$SANITY" | sed -n "s/^model://p")"
echo "   baseUrl:   $(printf "%s\n" "$SANITY" | sed -n "s/^baseUrl://p")"
echo "   apiKey:    $(printf "%s\n" "$SANITY" | sed -n "s/^apiKey://p")"

if [ "$INSTALL_WATCHDOG" -eq 1 ]; then
  echo ""
  echo "   Installing drift auto-heal watchdog..."
  if [ "$(uname)" = "Darwin" ]; then
    "${SKILLS_DIR}/watchdog.sh" \
      --install-launchd \
      --model "${MODEL_TO_USE_CANON}" \
      --openclaw-config "${CONFIG_PATH}" \
      --interval-sec "${WATCHDOG_INTERVAL}" >/dev/null
    echo "   Watchdog installed (launchd, ${WATCHDOG_INTERVAL}s interval)."
  else
    echo "   WARNING: --install-watchdog currently supports macOS launchd only."
    echo "   Run watchdog manually: ${SKILLS_DIR}/watchdog.sh --once --model ${MODEL_TO_USE_CANON}"
  fi
fi

# ── Gateway restart ──────────────────────────────────────────────────────────

if [ "$RESTART_GATEWAY" = "no" ]; then
  echo ""
  echo "4. Skipping gateway restart (--restart-gateway no)"
else
  echo ""
  echo "4. Restarting OpenClaw gateway..."
  restart_gateway || true
fi

# ── Verify embeddings endpoint ───────────────────────────────────────────────

echo ""
echo "5. Verifying Ollama embeddings endpoint..."
if "${SKILLS_DIR}/verify.sh" --model "$MODEL_TO_USE_CANON" --base-url "http://127.0.0.1:11434/v1/"; then
  echo "   Verification passed."
else
  log_warn "Verification failed. Check Ollama model and gateway logs."
fi

# ── Optional memory reindex ──────────────────────────────────────────────────

POST_MS="$(node "${CONFIG_CLI}" fingerprint "$CONFIG_PATH")"

NEEDS_REINDEX=1
if [ "$PRE_MS" = "$POST_MS" ]; then
  NEEDS_REINDEX=0
fi

RUN_REINDEX=0
case "$REINDEX_MEMORY" in
  yes) RUN_REINDEX=1 ;;
  no) RUN_REINDEX=0 ;;
  auto)
    if [ "$NEEDS_REINDEX" -eq 1 ]; then
      if [ "$NON_INTERACTIVE" -eq 1 ]; then
        RUN_REINDEX=1
      else
        echo ""
        echo "6. Embedding fingerprint changed."
        printf "   Rebuild memory index now (recommended)? [Y/n]: "
        read -r yn
        case "${yn:-Y}" in
          Y|y|yes|YES) RUN_REINDEX=1 ;;
          *) RUN_REINDEX=0 ;;
        esac
      fi
    else
      RUN_REINDEX=0
    fi
    ;;
esac

if [ "$NEEDS_REINDEX" -eq 0 ]; then
  echo ""
  echo "6. Memory reindex not needed (embedding fingerprint unchanged)."
elif [ "$RUN_REINDEX" -eq 1 ]; then
  echo ""
  echo "6. Rebuilding memory index..."
  if command -v openclaw >/dev/null 2>&1; then
    if openclaw memory index --force --verbose; then
      echo "   Memory reindex completed."
    else
      echo "   WARNING: Memory reindex failed. Run manually:"
      echo "     openclaw memory index --force --verbose"
    fi
  else
    echo "   WARNING: openclaw CLI not found; cannot run reindex automatically."
    echo "   Run manually on host with OpenClaw CLI:"
    echo "     openclaw memory index --force --verbose"
  fi
else
  echo ""
  echo "6. Skipping memory reindex."
  if [ "$NEEDS_REINDEX" -eq 1 ]; then
    echo "   Recommended command:"
    echo "     openclaw memory index --force --verbose"
  fi
fi

echo ""
echo "Done. OpenClaw memory embeddings now use Ollama."
echo ""
echo "  Model:   ${MODEL_TO_USE_CANON}"
echo "  Config:  ${CONFIG_PATH}"
echo "  Enforce: ${SKILLS_DIR}/enforce.sh"
echo "  Guard:   ${SKILLS_DIR}/watchdog.sh"
echo "  Verify:  ${SKILLS_DIR}/verify.sh"
echo ""
```

### lib/common.sh

```shell
#!/usr/bin/env bash

# Shared shell helpers for ollama-memory-embeddings scripts.

# Optional: LOG_FORMAT=json emits one JSON object per log line (ndjson) to stderr.
# Keys: ts (ISO8601), level (INFO|WARN|ERROR), msg. Enables deterministic parsing in CI/audit.
_log_json() {
  local level="$1"
  shift
  local msg="$*"
  local ts
  ts="$(date -u +%Y-%m-%dT%H:%M:%SZ 2>/dev/null || date -u +%Y-%m-%dT%H:%M:%S 2>/dev/null)"
  printf '{"ts":"%s","level":"%s","msg":"%s"}\n' "$ts" "$level" "${msg//\"/\\\"}" >&2
}

log_info() {
  local quiet="${QUIET:-0}"
  [ "$quiet" -eq 1 ] && return 0
  if [ "${LOG_FORMAT:-}" = "json" ]; then
    _log_json "INFO" "$@"
  else
    echo "[INFO] $*"
  fi
}

log_warn() {
  local quiet="${QUIET:-0}"
  [ "$quiet" -eq 1 ] && return 0
  if [ "${LOG_FORMAT:-}" = "json" ]; then
    _log_json "WARN" "$@"
  else
    echo "[WARN] $*"
  fi
}

log_err() {
  if [ "${LOG_FORMAT:-}" = "json" ]; then
    _log_json "ERROR" "$@"
  else
    echo "[ERROR] $*" >&2
  fi
}

require_cmd() {
  command -v "$1" >/dev/null 2>&1 || {
    log_err "'$1' not found in PATH."
    exit 1
  }
}

normalize_model() {
  local m="$1"
  if [[ "$m" != *:* ]]; then
    echo "${m}:latest"
  else
    echo "$m"
  fi
}

normalize_base_url() {
  local u="${1%/}"
  if [[ "$u" != */v1 ]]; then
    u="${u}/v1"
  fi
  echo "${u}/"
}
```

### lib/config.js

```javascript
#!/usr/bin/env node
"use strict";

const fs = require("fs");

const CANDIDATES = [
  { label: "agents.defaults.memorySearch", path: ["agents", "defaults", "memorySearch"] },
  { label: "memorySearch", path: ["memorySearch"] },
  { label: "agents.memorySearch", path: ["agents", "memorySearch"] },
  { label: "agents.defaults.memory.search", path: ["agents", "defaults", "memory", "search"] },
  { label: "memory.search", path: ["memory", "search"] },
];

function getAt(obj, path) {
  let cur = obj;
  for (const key of path) {
    if (!cur || typeof cur !== "object" || !(key in cur)) return undefined;
    cur = cur[key];
  }
  return cur;
}

function ensureAt(obj, path) {
  let cur = obj;
  for (const key of path) {
    if (!cur[key] || typeof cur[key] !== "object" || Array.isArray(cur[key])) cur[key] = {};
    cur = cur[key];
  }
  return cur;
}

function resolveActive(cfg) {
  const canonical = CANDIDATES[0];
  const canonicalVal = getAt(cfg, canonical.path);
  if (canonicalVal && typeof canonicalVal === "object" && !Array.isArray(canonicalVal)) return canonical;
  for (const c of CANDIDATES.slice(1)) {
    const v = getAt(cfg, c.path);
    if (v && typeof v === "object" && !Array.isArray(v)) return c;
  }
  return canonical;
}

function resolveMs(cfg) {
  const active = resolveActive(cfg);
  return { active, ms: getAt(cfg, active.path) || {} };
}

function readConfig(path) {
  try {
    return JSON.parse(fs.readFileSync(path, "utf8"));
  } catch (_) {
    return {};
  }
}

function writeConfig(path, cfg) {
  fs.writeFileSync(path, JSON.stringify(cfg, null, 2));
}

function fingerprint(ms) {
  return {
    provider: ms.provider || "",
    model: ms.model || "",
    baseUrl: ms?.remote?.baseUrl || "",
    apiKeySet: !!(ms?.remote?.apiKey || ""),
  };
}

function usage() {
  process.stderr.write(
    "Usage:\n" +
      "  config.js resolve-model <configPath>\n" +
      "  config.js resolve-model-base <configPath>\n" +
      "  config.js fingerprint <configPath>\n" +
      "  config.js check-drift <configPath> <model> <baseUrl>\n" +
      "  config.js plan-enforce <configPath> <model> <baseUrl> <apiKey>\n" +
      "  config.js apply-enforce <configPath> <model> <baseUrl> <apiKey>\n" +
      "  config.js sanity <configPath>\n",
  );
}

function planEnforce(cfg, model, base, desiredApiKey) {
  const before = JSON.stringify(cfg);
  const canonical = CANDIDATES[0];
  const active = resolveActive(cfg);
  const targets = [canonical];
  if (active.label !== canonical.label) targets.push(active);
  for (const t of targets) {
    const ms = ensureAt(cfg, t.path);
    ms.provider = "openai";
    ms.model = model;
    ms.remote = ms.remote || {};
    ms.remote.baseUrl = base;
    if (!ms.remote.apiKey) ms.remote.apiKey = desiredApiKey;
  }
  const afterObj = getAt(cfg, canonical.path) || {};
  const changed = before !== JSON.stringify(cfg);
  return {
    changed,
    providerNow: afterObj.provider || "",
    modelNow: afterObj.model || "",
    baseNow: (afterObj.remote && afterObj.remote.baseUrl) || "",
    apiKeyNow: (afterObj.remote && afterObj.remote.apiKey) ? "(set)" : "(missing)",
    activePath: active.label,
    mirroringLegacy: active.label !== canonical.label ? "yes" : "no",
    cfg,
  };
}

const cmd = process.argv[2];
if (!cmd) {
  usage();
  process.exit(1);
}

try {
  if (cmd === "resolve-model") {
    const configPath = process.argv[3];
    if (!configPath) throw new Error("missing configPath");
    const cfg = readConfig(configPath);
    const { ms } = resolveMs(cfg);
    process.stdout.write(ms.model || "");
    process.exit(0);
  }

  if (cmd === "resolve-model-base") {
    const configPath = process.argv[3];
    if (!configPath) throw new Error("missing configPath");
    const cfg = readConfig(configPath);
    const { ms } = resolveMs(cfg);
    const model = ms.model || "";
    const base = (ms?.remote?.baseUrl || "http://127.0.0.1:11434/v1/").trim();
    process.stdout.write(`${model}\n${base}\n`);
    process.exit(0);
  }

  if (cmd === "fingerprint") {
    const configPath = process.argv[3];
    if (!configPath) throw new Error("missing configPath");
    const cfg = readConfig(configPath);
    const { ms } = resolveMs(cfg);
    process.stdout.write(JSON.stringify(fingerprint(ms)));
    process.exit(0);
  }

  if (cmd === "check-drift") {
    const configPath = process.argv[3];
    const model = process.argv[4] || "";
    const base = process.argv[5] || "";
    if (!configPath || !model || !base) throw new Error("missing required args");
    const cfg = readConfig(configPath);
    const { ms } = resolveMs(cfg);
    const apiKey = ms?.remote?.apiKey || "";
    const drift =
      ms.provider !== "openai" ||
      (ms.model || "") !== model ||
      (ms?.remote?.baseUrl || "") !== base ||
      apiKey === "";
    process.exit(drift ? 10 : 0);
  }

  if (cmd === "plan-enforce") {
    const configPath = process.argv[3];
    const model = process.argv[4] || "";
    const base = process.argv[5] || "";
    const apiKey = process.argv[6] || "";
    if (!configPath || !model || !base || !apiKey) throw new Error("missing required args");
    const cfg = readConfig(configPath);
    const plan = planEnforce(cfg, model, base, apiKey);
    process.stdout.write([
      plan.changed ? "changed" : "unchanged",
      plan.providerNow,
      plan.modelNow,
      plan.baseNow,
      plan.apiKeyNow,
      plan.activePath,
      plan.mirroringLegacy,
    ].join("\n") + "\n");
    process.exit(0);
  }

  if (cmd === "apply-enforce") {
    const configPath = process.argv[3];
    const model = process.argv[4] || "";
    const base = process.argv[5] || "";
    const apiKey = process.argv[6] || "";
    if (!configPath || !model || !base || !apiKey) throw new Error("missing required args");
    const cfg = readConfig(configPath);
    const plan = planEnforce(cfg, model, base, apiKey);
    writeConfig(configPath, plan.cfg);
    process.exit(0);
  }

  if (cmd === "sanity") {
    const configPath = process.argv[3];
    if (!configPath) throw new Error("missing configPath");
    const cfg = readConfig(configPath);
    const ms = cfg?.agents?.defaults?.memorySearch || {};
    const provider = ms.provider || "(missing)";
    const model = ms.model || "(missing)";
    const baseUrl = ms?.remote?.baseUrl || "(missing)";
    const apiKeySet = ms?.remote?.apiKey ? "(set)" : "(missing)";
    process.stdout.write(
      `provider:${provider}\n` +
        `model:${model}\n` +
        `baseUrl:${baseUrl}\n` +
        `apiKey:${apiKeySet}\n`,
    );
    if (ms.provider !== "openai" || !ms.model || !ms?.remote?.baseUrl) {
      if (ms.provider && ms.provider !== "openai") {
        process.stderr.write(
          "OpenClaw expects memorySearch.provider to be 'openai' for OpenAI-compatible endpoints (e.g. Ollama). " +
            "Other values (e.g. 'remote') cause config validation to fail. Run enforce.sh to fix.\n",
        );
      }
      process.exit(1);
    }
    process.exit(0);
  }

  usage();
  process.exit(1);
} catch (err) {
  process.stderr.write(`config.js error: ${err.message}\n`);
  process.exit(1);
}
```

### uninstall.sh

```shell
#!/usr/bin/env bash
# Revert installer-managed changes where possible.
set -euo pipefail
IFS=$'\n\t'

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COMMON_SH="${SKILL_DIR}/lib/common.sh"
if [ -f "${COMMON_SH}" ]; then
  # shellcheck source=/dev/null
  source "${COMMON_SH}"
fi

OPENCLAW_DIR="${HOME}/.openclaw"
CONFIG_PATH="${OPENCLAW_CONFIG_PATH:-${OPENCLAW_DIR}/openclaw.json}"
RESTART_GATEWAY="no" # yes|no
UNINSTALL_WATCHDOG="yes" # yes|no

usage() {
  cat <<'EOF'
Usage:
  uninstall.sh [options]

Options:
  --openclaw-config <path>  OpenClaw config path (default: ~/.openclaw/openclaw.json)
  --restart-gateway <mode>  yes | no (default: no)
  --uninstall-watchdog <m>  yes | no (default: yes)
  --help                    show help
EOF
}

while [ $# -gt 0 ]; do
  case "$1" in
    --openclaw-config) CONFIG_PATH="$2"; shift 2 ;;
    --restart-gateway) RESTART_GATEWAY="$2"; shift 2 ;;
    --uninstall-watchdog) UNINSTALL_WATCHDOG="$2"; shift 2 ;;
    --help|-h) usage; exit 0 ;;
    *) echo "Unknown option: $1"; usage; exit 1 ;;
  esac
done

case "$RESTART_GATEWAY" in yes|no) ;; *) echo "Invalid --restart-gateway"; exit 1 ;; esac
case "$UNINSTALL_WATCHDOG" in yes|no) ;; *) echo "Invalid --uninstall-watchdog"; exit 1 ;; esac

echo "Uninstalling ollama-memory-embeddings changes..."

if [ "$UNINSTALL_WATCHDOG" = "yes" ] && [ -x "${SKILL_DIR}/watchdog.sh" ]; then
  if [ "$(uname -s)" = "Darwin" ]; then
    "${SKILL_DIR}/watchdog.sh" --uninstall-launchd || true
  fi
fi

if [ -f "$CONFIG_PATH" ]; then
  latest_backup="$(ls -1t "${CONFIG_PATH}".bak.* 2>/dev/null | head -n1 || true)"
  if [ -n "$latest_backup" ]; then
    cp "$latest_backup" "$CONFIG_PATH"
    echo "Restored config from backup: $latest_backup"
  else
    echo "No config backup found. Leaving config as-is: $CONFIG_PATH"
  fi
else
  echo "Config not found: $CONFIG_PATH"
fi

if [ "$RESTART_GATEWAY" = "yes" ] && command -v openclaw >/dev/null 2>&1; then
  openclaw gateway restart || true
fi

echo "Done."
```

### verify.sh

```shell
#!/usr/bin/env bash
# Verify Ollama embeddings endpoint with selected model.
# Checks: model exists in Ollama → endpoint reachable → valid embedding response.
set -euo pipefail
IFS=$'\n\t'

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COMMON_SH="${SCRIPT_DIR}/lib/common.sh"
CONFIG_CLI="${SCRIPT_DIR}/lib/config.js"
if [ ! -f "${COMMON_SH}" ]; then
  echo "[ERROR] Missing shared helper: ${COMMON_SH}" >&2
  exit 1
fi
if [ ! -f "${CONFIG_CLI}" ]; then
  echo "[ERROR] Missing config helper: ${CONFIG_CLI}" >&2
  exit 1
fi
source "${COMMON_SH}"

MODEL=""
BASE_URL=""
CONFIG_PATH="${OPENCLAW_CONFIG_PATH:-${HOME}/.openclaw/openclaw.json}"
VERBOSE=0
TMP_BODY=""
TMP_ERR=""

usage() {
  cat <<'EOF'
Usage:
  verify.sh [--model <id>] [--base-url <url>] [--openclaw-config <path>] [--verbose]

Verifies that the configured Ollama embeddings endpoint is working correctly.

Behavior:
  - If --model is omitted, reads memorySearch.model from OpenClaw config.
  - If --base-url is omitted, reads memorySearch.remote.baseUrl from config,
    then defaults to http://127.0.0.1:11434/v1/
  - Checks: (1) model exists in Ollama, (2) endpoint returns valid embedding.
  - Use --verbose to dump raw API response on failure.
EOF
}

while [ $# -gt 0 ]; do
  case "$1" in
    --model) MODEL="$2"; shift 2 ;;
    --base-url) BASE_URL="$2"; shift 2 ;;
    --openclaw-config) CONFIG_PATH="$2"; shift 2 ;;
    --verbose) VERBOSE=1; shift ;;
    --help|-h) usage; exit 0 ;;
    *) echo "Unknown option: $1"; usage; exit 1 ;;
  esac
done

cleanup() {
  if [ -n "${TMP_BODY:-}" ] && [ -f "${TMP_BODY:-}" ]; then
    rm -f "${TMP_BODY}"
  fi
  if [ -n "${TMP_ERR:-}" ] && [ -f "${TMP_ERR:-}" ]; then
    rm -f "${TMP_ERR}"
  fi
}
trap cleanup EXIT INT TERM

require_cmd node
require_cmd curl

# ── Read config if needed ────────────────────────────────────────────────────

if [ -z "$MODEL" ] || [ -z "$BASE_URL" ]; then
  MAP_OUTPUT="$(node "${CONFIG_CLI}" resolve-model-base "${CONFIG_PATH}")"
  CFG_MODEL="$(printf "%s\n" "$MAP_OUTPUT" | sed -n '1p')"
  CFG_BASE_URL="$(printf "%s\n" "$MAP_OUTPUT" | sed -n '2p')"
  [ -z "$MODEL" ] && MODEL="$CFG_MODEL"
  [ -z "$BASE_URL" ] && BASE_URL="$CFG_BASE_URL"
fi

if [ -z "$MODEL" ]; then
  echo "ERROR: Could not determine embedding model."
  echo "  Provide --model <id> or configure memorySearch.model in ${CONFIG_PATH}"
  exit 1
fi

# Normalize model tag
MODEL="$(normalize_model "$MODEL")"

# Normalize URL to .../v1 and call /embeddings
BASE_URL="${BASE_URL%/}"
if [[ "$BASE_URL" != */v1 ]]; then
  BASE_URL="${BASE_URL}/v1"
fi
EMBED_URL="${BASE_URL}/embeddings"

echo "Checking Ollama embeddings:"
echo "  URL:   ${EMBED_URL}"
echo "  Model: ${MODEL}"

# ── Step 1: Check model exists in Ollama ─────────────────────────────────────

echo ""
echo "  [1/2] Checking model availability in Ollama..."
if command -v ollama >/dev/null 2>&1; then
  if ! ollama list 2>/dev/null | awk 'NR>1{print $1}' | grep -qFx "${MODEL}" 2>/dev/null && \
     ! ollama list 2>/dev/null | awk 'NR>1{print $1}' | grep -qFx "${MODEL%%:*}" 2>/dev/null; then
    echo "  WARNING: model '${MODEL}' not found in 'ollama list'."
    echo "  The model may not be pulled. Try: ollama pull ${MODEL%%:*}"
    echo ""
    echo "  Continuing with endpoint check anyway..."
  else
    echo "  Model '${MODEL}' found in Ollama."
  fi
else
  echo "  NOTE: 'ollama' CLI not in PATH; skipping model existence check."
fi

# ── Step 2: Call embeddings endpoint ─────────────────────────────────────────

echo "  [2/2] Calling embeddings endpoint..."

PAYLOAD=$(cat <<EOF
{"model":"${MODEL}","input":"openclaw memory embeddings health check"}
EOF
)

HTTP_CODE=""
RESP=""

# Capture HTTP status and response body without mixing stderr into status code.
TMP_BODY="$(mktemp)"
TMP_ERR="$(mktemp)"
set +e
HTTP_CODE="$(curl -sS -o "$TMP_BODY" -w "%{http_code}" \
  -H "Content-Type: application/json" \
  -d "$PAYLOAD" \
  "$EMBED_URL" 2>"$TMP_ERR")"
CURL_STATUS=$?
set -e

RESP="$(<"$TMP_BODY")"
CURL_ERR="$(<"$TMP_ERR")"

if [ "$CURL_STATUS" -ne 0 ]; then
  echo "  ERROR: curl failed to reach ${EMBED_URL}"
  echo "  Is Ollama running? Check: curl http://127.0.0.1:11434/api/tags"
  if [ "$VERBOSE" -eq 1 ] && [ -n "$CURL_ERR" ]; then
    echo "  curl error: ${CURL_ERR}"
  fi
  exit 1
fi

if [ "$HTTP_CODE" != "200" ]; then
  echo "  ERROR: embeddings endpoint returned HTTP ${HTTP_CODE}"
  if [ "$VERBOSE" -eq 1 ] && [ -n "$RESP" ]; then
    echo ""
    echo "  Raw response (first 2000 chars):"
    echo "  ${RESP:0:2000}"
  fi
  # Try to extract error message
  if [ -n "$RESP" ]; then
    ERR_MSG="$(echo "$RESP" | node -e '
      let d=""; process.stdin.on("data",c=>d+=c); process.stdin.on("end",()=>{
        try { const j=JSON.parse(d); console.log(j.error||j.message||""); } catch { console.log(""); }
      });
    ' 2>/dev/null)" || true
    if [ -n "$ERR_MSG" ]; then
      echo "  Server error: ${ERR_MSG}"
    fi
  fi
  exit 1
fi

node - "$TMP_BODY" "$VERBOSE" <<'NODEOF'
const fs = require("fs");
const bodyPath = process.argv[2];
const verbose = process.argv[3] === "1";
const raw = fs.readFileSync(bodyPath, "utf8");
let body;
try { body = JSON.parse(raw); } catch {
  console.error("  ERROR: embeddings endpoint did not return valid JSON.");
  if (verbose) {
    console.error("  Raw response (first 2000 chars):");
    console.error("  " + raw.slice(0, 2000));
  }
  process.exit(1);
}

const arr = body?.data?.[0]?.embedding;
if (!Array.isArray(arr) || arr.length === 0) {
  console.error("  ERROR: embeddings response missing data[0].embedding.");
  console.error("  Top-level keys: " + Object.keys(body).join(", "));
  if (verbose) {
    console.error("  Raw response (first 2000 chars):");
    console.error("  " + raw.slice(0, 2000));
  }
  process.exit(1);
}
console.log(`  OK: received embedding vector (dims=${arr.length})`);
NODEOF
```

### watchdog.sh

```shell
#!/usr/bin/env bash
# Drift watchdog for OpenClaw memorySearch embeddings config.
set -euo pipefail
IFS=$'\n\t'

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COMMON_SH="${SKILL_DIR}/lib/common.sh"
CONFIG_CLI="${SKILL_DIR}/lib/config.js"
if [ ! -f "${COMMON_SH}" ]; then
  echo "[ERROR] Missing shared helper: ${COMMON_SH}" >&2
  exit 1
fi
if [ ! -f "${CONFIG_CLI}" ]; then
  echo "[ERROR] Missing config helper: ${CONFIG_CLI}" >&2
  exit 1
fi
source "${COMMON_SH}"
ENFORCE_SH="${SKILL_DIR}/enforce.sh"
CONFIG_PATH="${OPENCLAW_CONFIG_PATH:-${HOME}/.openclaw/openclaw.json}"
MODEL=""
BASE_URL="http://127.0.0.1:11434/v1/"
INTERVAL_SEC=60
ONCE=0
RESTART_ON_HEAL=0
INSTALL_LAUNCHD=0
UNINSTALL_LAUNCHD=0
QUIET=0

PLIST_NAME="bot.molt.openclaw.embedding-guard"
PLIST_PATH="${HOME}/Library/LaunchAgents/${PLIST_NAME}.plist"
LOG_DIR="${HOME}/.openclaw/logs"
STDOUT_LOG="${LOG_DIR}/embedding-guard.out.log"
STDERR_LOG="${LOG_DIR}/embedding-guard.err.log"

usage() {
  cat <<'EOF'
Usage:
  watchdog.sh [options]

Modes:
  --once                  run one check/heal cycle, then exit
  (default)               run continuously and check every --interval-sec
  --install-launchd       install + load launchd job (macOS)
  --uninstall-launchd     unload + remove launchd job (macOS)

Other OS guidance:
  Linux: run --once via cron/systemd timer
  Windows: not supported (bash script)

Linux cron example (every 5 min):
  */5 * * * * /bin/bash ~/.openclaw/skills/ollama-memory-embeddings/watchdog.sh --once --model embeddinggemma >/dev/null 2>&1

Options:
  --model <id>              model to enforce (required for new installs)
  --base-url <url>          base URL to enforce (default: http://127.0.0.1:11434/v1/)
  --openclaw-config <path>  config path (default: ~/.openclaw/openclaw.json)
  --interval-sec <n>        check interval (default: 60)
  --restart-on-heal         restart gateway after drift heal
  --quiet                   suppress non-error output
  --help                    show help
EOF
}

while [ $# -gt 0 ]; do
  case "$1" in
    --model) MODEL="$2"; shift 2 ;;
    --base-url) BASE_URL="$2"; shift 2 ;;
    --openclaw-config) CONFIG_PATH="$2"; shift 2 ;;
    --interval-sec) INTERVAL_SEC="$2"; shift 2 ;;
    --once) ONCE=1; shift ;;
    --restart-on-heal) RESTART_ON_HEAL=1; shift ;;
    --install-launchd) INSTALL_LAUNCHD=1; shift ;;
    --uninstall-launchd) UNINSTALL_LAUNCHD=1; shift ;;
    --quiet) QUIET=1; shift ;;
    --help|-h) usage; exit 0 ;;
    *) echo "Unknown option: $1"; usage; exit 1 ;;
  esac
done

resolve_model_if_missing() {
  if [ -n "$MODEL" ]; then
    return 0
  fi
  MODEL="$(node "${CONFIG_CLI}" resolve-model "$CONFIG_PATH")"
  if [ -z "$MODEL" ]; then
    log_err "--model is required (or set memorySearch.model first)."
    exit 1
  fi
}

xml_escape() {
  local s="$1"
  s="${s//&/&amp;}"
  s="${s//</&lt;}"
  s="${s//>/&gt;}"
  s="${s//\"/&quot;}"
  s="${s//\'/&apos;}"
  printf '%s' "$s"
}

reject_newlines() {
  local name="$1"
  local value="$2"
  if [[ "$value" == *$'\n'* ]] || [[ "$value" == *$'\r'* ]]; then
    log_err "$name must not contain newline characters."
    exit 1
  fi
}

run_cycle() {
  set +e
  "$ENFORCE_SH" \
    --check-only \
    --model "$MODEL" \
    --base-url "$BASE_URL" \
    --openclaw-config "$CONFIG_PATH" \
    --quiet
  status=$?
  set -e

  if [ "$status" -eq 0 ]; then
    log_info "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] OK: no drift"
    return 0
  fi
  if [ "$status" -ne 10 ]; then
    log_err "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] drift check failed (status $status)"
    return 1
  fi

  log_warn "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] DRIFT: healing..."
  if [ "$RESTART_ON_HEAL" -eq 1 ]; then
    "$ENFORCE_SH" --model "$MODEL" --base-url "$BASE_URL" --openclaw-config "$CONFIG_PATH" --restart-on-change --quiet
  else
    "$ENFORCE_SH" --model "$MODEL" --base-url "$BASE_URL" --openclaw-config "$CONFIG_PATH" --quiet
  fi
  log_info "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] HEALED"
}

install_launchd() {
  if [ "$(uname)" != "Darwin" ]; then
    log_err "--install-launchd is macOS only."
    echo "Linux recommendation:"
    echo "  Use cron or a systemd timer to run:"
    echo "  /bin/bash ${SKILL_DIR}/watchdog.sh --once --model <model>"
    echo "Windows: not supported (bash script)."
    exit 1
  fi
  require_cmd launchctl
  require_cmd plutil
  require_cmd node
  resolve_model_if_missing
  mkdir -p "$(dirname "$PLIST_PATH")" "$LOG_DIR"
  local shell_bin
  shell_bin="$(command -v bash)"
  reject_newlines "MODEL" "${MODEL}"
  reject_newlines "BASE_URL" "${BASE_URL}"
  reject_newlines "CONFIG_PATH" "${CONFIG_PATH}"
  reject_newlines "STDOUT_LOG" "${STDOUT_LOG}"
  reject_newlines "STDERR_LOG" "${STDERR_LOG}"
  reject_newlines "PLIST_NAME" "${PLIST_NAME}"
  reject_newlines "SKILL_DIR" "${SKILL_DIR}"
  reject_newlines "shell_bin" "${shell_bin}"
  local esc_plist_name esc_shell_bin esc_skill_dir esc_model esc_base_url esc_config_path esc_stdout_log esc_stderr_log
  esc_plist_name="$(xml_escape "${PLIST_NAME}")"
  esc_shell_bin="$(xml_escape "${shell_bin}")"
  esc_skill_dir="$(xml_escape "${SKILL_DIR}")"
  esc_model="$(xml_escape "${MODEL}")"
  esc_base_url="$(xml_escape "${BASE_URL}")"
  esc_config_path="$(xml_escape "${CONFIG_PATH}")"
  esc_stdout_log="$(xml_escape "${STDOUT_LOG}")"
  esc_stderr_log="$(xml_escape "${STDERR_LOG}")"
  local restart_flag_xml=""
  if [ "$RESTART_ON_HEAL" -eq 1 ]; then
    restart_flag_xml="    <string>--restart-on-heal</string>"
  fi
  cat > "$PLIST_PATH" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key>
  <string>${esc_plist_name}</string>
  <key>ProgramArguments</key>
  <array>
    <string>${esc_shell_bin}</string>
    <string>${esc_skill_dir}/watchdog.sh</string>
    <string>--once</string>
    <string>--model</string>
    <string>${esc_model}</string>
    <string>--base-url</string>
    <string>${esc_base_url}</string>
    <string>--openclaw-config</string>
    <string>${esc_config_path}</string>
${restart_flag_xml}
  </array>
  <key>RunAtLoad</key>
  <true/>
  <key>StartInterval</key>
  <integer>${INTERVAL_SEC}</integer>
  <key>StandardOutPath</key>
  <string>${esc_stdout_log}</string>
  <key>StandardErrorPath</key>
  <string>${esc_stderr_log}</string>
</dict>
</plist>
EOF

  if ! plutil -lint "$PLIST_PATH" >/dev/null 2>&1; then
    log_err "Generated launchd plist is invalid: ${PLIST_PATH}"
    rm -f "$PLIST_PATH"
    exit 1
  fi

  launchctl bootout "gui/$(id -u)/${PLIST_NAME}" >/dev/null 2>&1 || true
  launchctl bootstrap "gui/$(id -u)" "$PLIST_PATH"
  launchctl kickstart -k "gui/$(id -u)/${PLIST_NAME}"
  log_info "Installed launchd watchdog: ${PLIST_PATH}"
}

uninstall_launchd() {
  if [ "$(uname)" != "Darwin" ]; then
    log_err "--uninstall-launchd is macOS only."
    echo "Windows: not supported (bash script)."
    exit 1
  fi
  require_cmd launchctl
  launchctl bootout "gui/$(id -u)/${PLIST_NAME}" >/dev/null 2>&1 || true
  rm -f "$PLIST_PATH"
  log_info "Removed launchd watchdog: ${PLIST_PATH}"
}

if [ "$INSTALL_LAUNCHD" -eq 1 ] && [ "$UNINSTALL_LAUNCHD" -eq 1 ]; then
  log_err "choose only one of --install-launchd or --uninstall-launchd."
  exit 1
fi

if [ "$INSTALL_LAUNCHD" -eq 1 ]; then
  install_launchd
  exit 0
fi

if [ "$UNINSTALL_LAUNCHD" -eq 1 ]; then
  uninstall_launchd
  exit 0
fi

require_cmd node
resolve_model_if_missing

if [ "$ONCE" -eq 1 ]; then
  run_cycle
  exit 0
fi

while true; do
  run_cycle || true
  sleep "$INTERVAL_SEC"
done
```

