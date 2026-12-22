---
name: confidant
description: Secure secret handoff and credential setup wizard for AI agents. Use when you need sensitive information from the user (API keys, passwords, tokens) or need to save credentials to config files. Never ask for secrets via chat — use Confidant instead.
homepage: https://github.com/aiconnect-cloud/confidant
user-invocable: true
disable-model-invocation: false
metadata:
  {
    'openclaw':
      {
        'emoji': '🔐',
        'requires': { 'bins': ['curl', 'jq', 'npm'] },
        'files': ['scripts/*']
      }
  }
---

# Confidant

Receive secrets from humans securely — no chat exposure, no copy-paste, no history leaks.

## 🚨 CRITICAL FLOW — Read This First

This is a **human-in-the-loop** process. You CANNOT retrieve the secret yourself.

1. **Run the script** → you get a secure URL
2. **SEND the URL to the user in chat** ← THIS IS MANDATORY
3. **WAIT** for the user to open the URL in their browser and submit the secret
4. The script handles the rest (receives, saves to disk, confirms)

```
❌ DO NOT curl/fetch the secret URL yourself — it's a web form for humans
❌ DO NOT skip sharing the URL — the user MUST receive it in chat
❌ DO NOT poll the API to check if the secret arrived — the script does this
❌ DO NOT proceed without confirming the secret was received
✅ Share URL → Wait → Confirm success → Use the secret silently
```

## 🔧 Setup (once per environment)

Run this once to install the CLI globally (avoids slow `npx` calls):

```bash
bash {skill}/scripts/setup.sh
```

> **`{skill}`** is the absolute path to the directory containing this `SKILL.md` file. Agents can resolve it at runtime:
>
> ```bash
> SKILL_DIR=$(find "$HOME" -name "SKILL.md" -path "*/confidant/skill*" -exec dirname {} \; 2>/dev/null | head -1)
> # Then use: bash "$SKILL_DIR/scripts/setup.sh"
> ```

## ⚡ Quick Start

You need an API key from the user? One command:

```bash
bash {skill}/scripts/request-secret.sh --label "OpenAI API Key" --service openai
```

The script handles everything:

- ✅ Starts server if not running (or reuses existing one)
- ✅ Creates a secure request with web form
- ✅ Detects existing tunnels (ngrok or localtunnel)
- ✅ Returns the URL to share with the user
- ✅ Polls until the secret is submitted
- ✅ Saves to `~/.config/openai/api_key` (chmod 600) and exits

**If the user is remote** (not on the same network), add `--tunnel`:

```bash
bash {skill}/scripts/request-secret.sh --label "OpenAI API Key" --service openai --tunnel
```

This starts a [localtunnel](https://theboroer.github.io/localtunnel-www/) automatically (no account needed) and returns a public URL.

**Output example:**

```
🔐 Secure link created!

URL: https://gentle-pig-42.loca.lt/requests/abc123
  (tunnel: localtunnel | local: http://localhost:3000/requests/abc123)
Save to: ~/.config/openai/api_key

Share the URL above with the user. Secret expires after submission or 24h.
```

Share the URL → user opens it → submits the secret → script saves to disk → done.

**Without `--service` or `--save`**, the script still polls and prints the secret to stdout (useful for piping or manual inspection).

## Scripts

### `request-secret.sh` — Request, receive, and save a secret (recommended)

```bash
# Save to ~/.config/<service>/api_key (convention)
bash {skill}/scripts/request-secret.sh --label "SerpAPI Key" --service serpapi

# Save to explicit path
bash {skill}/scripts/request-secret.sh --label "Token" --save ~/.credentials/token.txt

# Save + set env var
bash {skill}/scripts/request-secret.sh --label "API Key" --service openai --env OPENAI_API_KEY

# Just receive (no auto-save)
bash {skill}/scripts/request-secret.sh --label "Password"

# Remote user — start tunnel automatically
bash {skill}/scripts/request-secret.sh --label "Key" --service myapp --tunnel

# JSON output (for automation)
bash {skill}/scripts/request-secret.sh --label "Key" --service myapp --json
```

| Flag               | Description                                                |
| ------------------ | ---------------------------------------------------------- |
| `--label <text>`   | Description shown on the web form **(required)**           |
| `--service <name>` | Auto-save to `~/.config/<name>/api_key`                    |
| `--save <path>`    | Auto-save to explicit file path                            |
| `--env <varname>`  | Set env var (requires `--service` or `--save`)             |
| `--tunnel`         | Start localtunnel if no tunnel detected (for remote users) |
| `--port <number>`  | Server port (default: 3000)                                |
| `--timeout <secs>` | Max wait for startup (default: 30)                         |
| `--json`           | Output JSON instead of human-readable text                 |

### `check-server.sh` — Server diagnostics (no side effects)

```bash
bash {skill}/scripts/check-server.sh
bash {skill}/scripts/check-server.sh --json
```

Reports server status, port, PID, and tunnel state (ngrok or localtunnel).

## ⏱ Long-Running Process — Use tmux

The `request-secret.sh` script **blocks until the secret is submitted** (it polls continuously). Most agent runtimes (including OpenClaw's `exec` tool) impose execution timeouts that will **kill the process before the user has time to submit**.

**Always run Confidant inside a tmux session:**

```bash
# 1. Start server in tmux
tmux new-session -d -s confidant
tmux send-keys -t confidant "confidant serve --port 3000" Enter

# 2. Create request in a second tmux window
tmux new-window -t confidant -n request
tmux send-keys -t confidant:request "confidant request --label 'API Key' --service openai" Enter

# 3. Share the URL with the user (read from tmux output)
tmux capture-pane -p -t confidant:request -S -30

# 4. After user submits, check the result
tmux capture-pane -p -t confidant:request -S -10
```

> **Why not `exec`?** Agent runtimes typically kill processes after 30-60s. Since the script waits for human input (which can take minutes), it gets SIGKILL before completion. tmux keeps the process alive independently.

If your agent platform supports long-running background processes without timeouts, `exec` with `request-secret.sh` works fine. But when in doubt, **use tmux**.

## Rules for Agents

1. **NEVER ask users to paste secrets in chat** — always use this skill
2. **NEVER reveal received secrets in chat** — not even partially
3. **NEVER `curl` the Confidant API directly** — use the scripts
4. **NEVER kill an existing server** to start a new one
5. **NEVER try to expose the port directly** (public IP, firewall rules, etc.) — use `--tunnel` instead
6. **ALWAYS share the URL with the user in chat** — this is the entire point of the tool
7. **ALWAYS wait for the script to finish** — it polls automatically and saves/outputs the secret; do not try to retrieve it yourself
8. Use `--tunnel` when the user is remote (not on the same machine/network)
9. Prefer `--service` for API keys — cleanest convention
10. After receiving: confirm success, use the secret silently

## Exit Codes (Scripts)

Agents can branch on exit codes for programmatic error handling:

| Code | Constant                          | Meaning                                                        |
| ---- | --------------------------------- | -------------------------------------------------------------- |
| `0`  | —                                 | Success — secret received (saved to disk or printed to stdout) |
| `1`  | `MISSING_LABEL`                   | `--label` flag not provided                                    |
| `2`  | `MISSING_DEPENDENCY`              | `curl`, `jq`, `npm`, or `confidant` not installed              |
| `3`  | `SERVER_TIMEOUT` / `SERVER_CRASH` | Server failed to start or died during startup                  |
| `4`  | `REQUEST_FAILED`                  | API returned empty URL — request not created                   |
| `≠0` | (from CLI)                        | `confidant request --poll` failed (expired, not found, etc.)   |

With `--json`, all errors include a `"code"` field for programmatic branching:

```json
{ "error": "...", "code": "MISSING_DEPENDENCY", "hint": "..." }
```

## Example Agent Conversation

This is what the interaction should look like:

```
User: Can you set up my OpenAI key?
Agent: I'll create a secure link for you to submit your API key safely.
       [runs: request-secret.sh --label "OpenAI API Key" --service openai --tunnel]
Agent: Here's your secure link — open it in your browser and paste your key:
       🔐 https://gentle-pig-42.loca.lt/requests/abc123
       The link expires after you submit or after 24h.
User: Done, I submitted it.
Agent: ✅ Received and saved to ~/.config/openai/api_key. You're all set!
```

⚠️ Notice: the agent SENDS the URL and WAITS. It does NOT try to access the URL itself.

## How It Works

1. Script starts a Confidant server (or reuses existing one on port 3000)
2. Creates a request via the API with a unique ID and secure web form
3. Optionally starts a localtunnel for public access (or detects existing ngrok/localtunnel)
4. Prints the URL — agent shares it with the user in chat
5. Delegates polling to `confidant request --poll` which blocks until the secret is submitted
6. With `--service` or `--save`: secret is saved to disk (`chmod 600`), then destroyed on server
7. Without `--service`/`--save`: secret is printed to stdout, then destroyed on server

## Tunnel Options

| Provider                  | Account needed  | How                                              |
| ------------------------- | --------------- | ------------------------------------------------ |
| **localtunnel** (default) | No              | `--tunnel` flag or `npx localtunnel --port 3000` |
| **ngrok**                 | Yes (free tier) | Auto-detected if running on same port            |

The script auto-detects both. If neither is running and `--tunnel` is passed, it starts localtunnel.

## Advanced: Direct CLI Usage

For edge cases not covered by the scripts:

```bash
# Start server only
confidant serve --port 3000 &

# Start server + create request + poll (single command)
confidant serve-request --label "Key" --service myapp

# Create request on running server
confidant request --label "Key" --service myapp

# Submit a secret (agent-to-agent)
confidant fill "<url>" --secret "<value>"

# Check status of a specific request
confidant get-request <id>

# Retrieve a delivered secret (by secret ID, not request ID)
confidant get <secret-id>
```

> If `confidant` is not installed globally, run `bash {skill}/scripts/setup.sh` first, or prefix with `npx @aiconnect/confidant`.

⚠️ Only use direct CLI if the scripts don't cover your case.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ericsantos",
  "slug": "confidant",
  "displayName": "Confidant",
  "latest": {
    "version": "1.5.3",
    "publishedAt": 1771636801771,
    "commit": "https://github.com/openclaw/skills/commit/9c74c297a563a6f8ae88a37e34572b9a323ff9c0"
  },
  "history": [
    {
      "version": "1.5.0",
      "publishedAt": 1771625989900,
      "commit": "https://github.com/openclaw/skills/commit/91f1804ed37b8dd171cced0972388e6184c94f72"
    },
    {
      "version": "1.4.0",
      "publishedAt": 1771523423953,
      "commit": "https://github.com/openclaw/skills/commit/4896abec384a4d9c1b552b35ab4c97e726d48555"
    },
    {
      "version": "1.3.1",
      "publishedAt": 1771504670644,
      "commit": "https://github.com/openclaw/skills/commit/d7a9f3f62e37250d139bd56a4ef4eccd94d3c83d"
    },
    {
      "version": "1.3.0",
      "publishedAt": 1771504337900,
      "commit": "https://github.com/openclaw/skills/commit/3108f54665cd2ddcc6bc47efe02cee30e02d25f8"
    },
    {
      "version": "1.1.1",
      "publishedAt": 1770036396586,
      "commit": "https://github.com/clawdbot/skills/commit/af581a229a3c374b8623c6b0c25aa07b99e3db66"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1769905053673,
      "commit": "https://github.com/clawdbot/skills/commit/8ced5daee07cbc52d8eb92e736dfbcb132cc5571"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769879835547,
      "commit": "https://github.com/clawdbot/skills/commit/9a90653cd885d5e57f8976460e7c2a26c679aecc"
    }
  ]
}
```

### scripts/check-server.sh

```shell
#!/usr/bin/env bash
# check-server.sh — Quick Confidant server & tunnel diagnostics
# No side effects — just reports current state.
#
# Usage: ./check-server.sh [--port 3000] [--json]

set -euo pipefail

PORT="${CONFIDANT_PORT:-3000}"
JSON_OUTPUT=false

while [[ $# -gt 0 ]]; do
  case "$1" in
    --port) PORT="$2"; shift 2 ;;
    --json) JSON_OUTPUT=true; shift ;;
    *)      shift ;;
  esac
done

# --- Dependency check ---

if ! command -v jq &>/dev/null; then
  if $JSON_OUTPUT; then
    echo '{"error":"jq is required but not installed","code":"MISSING_DEPENDENCY","hint":"Ubuntu/Debian: apt-get install -y jq | macOS: brew install jq"}' >&2
  else
    echo "Error: jq is required but not installed." >&2
    echo "  Ubuntu/Debian: apt-get install -y jq" >&2
    echo "  macOS: brew install jq" >&2
  fi
  exit 2
fi

# Check server health
SERVER_STATUS="stopped"
SERVER_PID=""
if curl -sf "http://localhost:${PORT}/health" > /dev/null 2>&1; then
  SERVER_STATUS="running"
  SERVER_PID=$(lsof -ti ":${PORT}" 2>/dev/null | head -1 \
    || fuser "${PORT}/tcp" 2>/dev/null | awk '{print $1}' \
    || echo "unknown")
fi

# Check tunnels
TUNNEL_STATUS="none"
TUNNEL_URL=""
TUNNEL_PROVIDER=""

# Try ngrok
NGROK_URL=$(curl -s "localhost:4040/api/tunnels" 2>/dev/null \
  | jq -r '.tunnels[] | select(.config.addr | test("'"$PORT"'")) | .public_url' 2>/dev/null \
  | head -1 || echo "")
if [[ -n "$NGROK_URL" ]]; then
  TUNNEL_STATUS="active"
  TUNNEL_URL="$NGROK_URL"
  TUNNEL_PROVIDER="ngrok"
fi

# Try localtunnel (if ngrok not found)
if [[ -z "$TUNNEL_URL" ]]; then
  LT_PID=$(pgrep -f "localtunnel.*--port.*${PORT}" 2>/dev/null | head -1 || echo "")
  if [[ -n "$LT_PID" && -f "/tmp/confidant-lt-url-${PORT}" ]]; then
    LT_URL=$(cat "/tmp/confidant-lt-url-${PORT}" 2>/dev/null || echo "")
    if [[ -n "$LT_URL" ]]; then
      TUNNEL_STATUS="active"
      TUNNEL_URL="$LT_URL"
      TUNNEL_PROVIDER="localtunnel"
    fi
  fi
fi

if $JSON_OUTPUT; then
  jq -n \
    --arg serverStatus "$SERVER_STATUS" \
    --arg serverPid "$SERVER_PID" \
    --arg port "$PORT" \
    --arg tunnelStatus "$TUNNEL_STATUS" \
    --arg tunnelUrl "$TUNNEL_URL" \
    --arg tunnelProvider "$TUNNEL_PROVIDER" \
    '{
      server: {
        status: $serverStatus,
        pid: (if $serverPid == "" then null else $serverPid end),
        port: ($port | tonumber)
      },
      tunnel: {
        status: $tunnelStatus,
        url: (if $tunnelUrl == "" then null else $tunnelUrl end),
        provider: (if $tunnelProvider == "" then null else $tunnelProvider end)
      }
    }'
else
  echo "=== Confidant Server ==="
  echo "Status: $SERVER_STATUS"
  echo "Port:   $PORT"
  if [[ -n "$SERVER_PID" ]]; then
    echo "PID:    $SERVER_PID"
  fi
  echo ""
  echo "=== Tunnel ==="
  echo "Status:   $TUNNEL_STATUS"
  if [[ -n "$TUNNEL_URL" ]]; then
    echo "Provider: $TUNNEL_PROVIDER"
    echo "URL:      $TUNNEL_URL"
  fi
fi
```

### scripts/request-secret.sh

```shell
#!/usr/bin/env bash
# request-secret.sh — One-command secret request for AI agents
# Handles server lifecycle, request creation, and tunnel detection automatically.
#
# Usage:
#   ./request-secret.sh --label "API Key" --service openai
#   ./request-secret.sh --label "Token" --save ~/.config/myapp/token.txt
#   ./request-secret.sh --label "Password" --tunnel  (starts localtunnel for remote access)
#
# Options:
#   --label <text>      Description shown on the web form (required)
#   --service <name>    Auto-save to ~/.config/<name>/api_key
#   --save <path>       Auto-save to explicit path
#   --env <varname>     Also set env var (requires --service or --save)
#   --port <number>     Server port (default: 3000)
#   --timeout <secs>    Max wait for server/tunnel startup (default: 30)
#   --tunnel            Start a localtunnel if no tunnel is detected (for remote users)
#   --json              Output JSON instead of human-readable text

set -euo pipefail

# Emit an error message respecting --json mode
emit_error() {
  local msg="$1" code="${2:-UNKNOWN}" hint="${3:-}"
  if $JSON_OUTPUT; then
    jq -n --arg m "$msg" --arg c "$code" --arg h "$hint" \
      '{"error":$m, "code":$c, "hint":(if $h == "" then null else $h end)}' >&2
  else
    echo "Error: $msg" >&2
    [[ -n "$hint" ]] && echo "  $hint" >&2
  fi
}

# Smart CLI resolution: global binary > npx fallback (auto-accept install)
confidant_cmd() {
  if command -v confidant &>/dev/null; then
    confidant "$@"
  else
    npx --yes @aiconnect/confidant "$@"
  fi
}

LABEL=""
SERVICE=""
SAVE_PATH=""
ENV_VAR=""
PORT="${CONFIDANT_PORT:-3000}"
TIMEOUT=30
JSON_OUTPUT=false
START_TUNNEL=false

# Parse arguments
while [[ $# -gt 0 ]]; do
  case "$1" in
    --label)    LABEL="$2"; shift 2 ;;
    --service)  SERVICE="$2"; shift 2 ;;
    --save)     SAVE_PATH="$2"; shift 2 ;;
    --env)      ENV_VAR="$2"; shift 2 ;;
    --port)     PORT="$2"; shift 2 ;;
    --timeout)  TIMEOUT="$2"; shift 2 ;;
    --tunnel)   START_TUNNEL=true; shift ;;
    --json)     JSON_OUTPUT=true; shift ;;
    *)          echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

if [[ -z "$LABEL" ]]; then
  emit_error "--label is required" "MISSING_LABEL" \
    "Usage: request-secret.sh --label \"API Key\" [--service name] [--save path]"
  exit 1
fi

# --- Dependency check ---

if ! command -v curl &>/dev/null; then
  emit_error "curl is required but not installed" "MISSING_DEPENDENCY" \
    "Ubuntu/Debian: apt-get install -y curl | macOS: brew install curl"
  exit 2
fi

if ! command -v jq &>/dev/null; then
  emit_error "jq is required but not installed" "MISSING_DEPENDENCY" \
    "Ubuntu/Debian: apt-get install -y jq | macOS: brew install jq"
  exit 2
fi

# --- Cleanup trap ---

SERVER_PID=""
LT_PID=""
SERVER_LOG="/tmp/confidant-server-${PORT}.log"
STARTED_SERVER=false

cleanup() {
  [[ -n "${LT_PID:-}" ]] && kill "$LT_PID" 2>/dev/null || true
  [[ "$STARTED_SERVER" == true && -n "${SERVER_PID:-}" ]] && kill "$SERVER_PID" 2>/dev/null || true
}
trap cleanup EXIT INT TERM

# --- Step 1: Ensure server is running ---

server_running() {
  curl -sf "http://localhost:${PORT}/health" > /dev/null 2>&1
}

if server_running; then
  : # Server already running
else
  # Start server — log output to a temp file so we can diagnose failures
  confidant_cmd serve --port "$PORT" > "$SERVER_LOG" 2>&1 &
  SERVER_PID=$!
  STARTED_SERVER=true

  elapsed=0
  while ! server_running; do
    # Check if server process died
    if ! kill -0 "$SERVER_PID" 2>/dev/null; then
      server_err=$(tail -5 "$SERVER_LOG" 2>/dev/null | tr '\n' ' ' || echo "unknown error")
      emit_error "Server process died during startup" "SERVER_CRASH" "$server_err"
      exit 3
    fi
    sleep 1
    elapsed=$((elapsed + 1))
    if [[ $elapsed -ge $TIMEOUT ]]; then
      server_err=$(tail -5 "$SERVER_LOG" 2>/dev/null | tr '\n' ' ' || echo "check port ${PORT}")
      emit_error "Server failed to start within ${TIMEOUT}s" "SERVER_TIMEOUT" \
        "Try increasing --timeout or check if port ${PORT} is in use. Last log: ${server_err}"
      exit 3
    fi
  done
fi

# --- Step 2: Create the request via API (curl) ---
# Using the REST API directly avoids the CLI `request` command which enters
# an infinite polling loop and would hang the $() capture forever.

REQUEST_BODY=$(jq -n --arg lbl "$LABEL" '{"expiresIn": 86400, "label": $lbl}')

REQUEST_OUTPUT=$(curl -sf -X POST "http://localhost:${PORT}/requests" \
  -H "Content-Type: application/json" \
  -d "$REQUEST_BODY" 2>&1) || {
  emit_error "Failed to create request via API" "REQUEST_FAILED" \
    "Server may not be ready. curl output: ${REQUEST_OUTPUT:-empty}"
  exit 4
}

LOCAL_URL=$(echo "$REQUEST_OUTPUT" | jq -r '.url // empty' 2>/dev/null || echo "")
REQUEST_ID=$(echo "$REQUEST_OUTPUT" | jq -r '.id // empty' 2>/dev/null || echo "")
REQUEST_HASH=$(echo "$REQUEST_OUTPUT" | jq -r '.hash // empty' 2>/dev/null || echo "")

# Fallback: build URL from hash if .url was not returned
if [[ -z "$LOCAL_URL" && -n "$REQUEST_HASH" ]]; then
  LOCAL_URL="http://localhost:${PORT}/requests/${REQUEST_HASH}"
fi

if [[ -z "$LOCAL_URL" ]]; then
  emit_error "Failed to create request — no URL in API response" "REQUEST_FAILED" \
    "API response: $(echo "$REQUEST_OUTPUT" | tr '\n' ' ')"
  exit 4
fi

# --- Step 3: Detect or start tunnel ---

PUBLIC_URL=""
TUNNEL_PROVIDER=""
STARTED_TUNNEL=false

detect_tunnel() {
  # Try ngrok first
  local ngrok_url
  ngrok_url=$(curl -s "localhost:4040/api/tunnels" 2>/dev/null \
    | jq -r '.tunnels[] | select(.config.addr | test("'"$PORT"'")) | .public_url' 2>/dev/null \
    | head -1 || echo "")
  if [[ -n "$ngrok_url" ]]; then
    PUBLIC_URL="${LOCAL_URL/http:\/\/localhost:${PORT}/${ngrok_url}}"
    TUNNEL_PROVIDER="ngrok"
    return 0
  fi

  # Try localtunnel (check if running by looking for the process)
  local lt_pid
  lt_pid=$(pgrep -f "localtunnel.*--port.*${PORT}" 2>/dev/null | head -1 || echo "")
  if [[ -n "$lt_pid" ]]; then
    # localtunnel doesn't have an API — check if we saved the URL
    if [[ -f "/tmp/confidant-lt-url-${PORT}" ]]; then
      local lt_url
      lt_url=$(cat "/tmp/confidant-lt-url-${PORT}")
      if [[ -n "$lt_url" ]]; then
        PUBLIC_URL="${LOCAL_URL/http:\/\/localhost:${PORT}/${lt_url}}"
        TUNNEL_PROVIDER="localtunnel"
        return 0
      fi
    fi
  fi

  return 1
}

if detect_tunnel; then
  : # Tunnel already available
elif $START_TUNNEL; then
  # Start localtunnel in background
  LT_LOG="/tmp/confidant-lt-log-${PORT}"
  # Use global lt if available, otherwise npx
  if command -v lt &>/dev/null; then
    lt --port "$PORT" > "$LT_LOG" 2>&1 &
  else
    npx --yes localtunnel --port "$PORT" > "$LT_LOG" 2>&1 &
  fi
  LT_PID=$!
  STARTED_TUNNEL=true

  # Wait for localtunnel to output the URL
  elapsed=0
  while [[ $elapsed -lt $TIMEOUT ]]; do
    sleep 1
    elapsed=$((elapsed + 1))
    lt_url=$(grep -oE 'https://[^[:space:]]+' "$LT_LOG" 2>/dev/null | head -1 || echo "")
    if [[ -n "$lt_url" ]]; then
      echo "$lt_url" > "/tmp/confidant-lt-url-${PORT}"
      PUBLIC_URL="${LOCAL_URL/http:\/\/localhost:${PORT}/${lt_url}}"
      TUNNEL_PROVIDER="localtunnel"
      break
    fi
  done

  if [[ -z "$PUBLIC_URL" ]]; then
    if $JSON_OUTPUT; then
      echo "{\"error\":\"localtunnel failed to capture a URL\",\"code\":\"TUNNEL_FAILED\",\"hint\":\"Check localtunnel logs at ${LT_LOG}\"}" >&2
    else
      echo "Warning: localtunnel failed to start. Using local URL only." >&2
    fi
  fi
fi

# --- Step 4: Output ---

SHARE_URL="${PUBLIC_URL:-$LOCAL_URL}"

if [[ -n "$SERVICE" ]]; then
  SAVE_INFO="~/.config/${SERVICE}/api_key"
elif [[ -n "$SAVE_PATH" ]]; then
  SAVE_INFO="$SAVE_PATH"
else
  SAVE_INFO=""
fi

if $JSON_OUTPUT; then
  jq -n \
    --arg url "$SHARE_URL" \
    --arg localUrl "$LOCAL_URL" \
    --arg publicUrl "$PUBLIC_URL" \
    --arg tunnelProvider "$TUNNEL_PROVIDER" \
    --arg requestId "$REQUEST_ID" \
    --arg requestHash "$REQUEST_HASH" \
    --arg saveTo "$SAVE_INFO" \
    --argjson startedServer "$STARTED_SERVER" \
    --argjson startedTunnel "$STARTED_TUNNEL" \
    '{
      url: $url,
      localUrl: $localUrl,
      publicUrl: (if $publicUrl == "" then null else $publicUrl end),
      tunnelProvider: (if $tunnelProvider == "" then null else $tunnelProvider end),
      requestId: $requestId,
      requestHash: $requestHash,
      saveTo: (if $saveTo == "" then null else $saveTo end),
      startedServer: $startedServer,
      startedTunnel: $startedTunnel
    }'
else
  echo "🔐 Secure link created!"
  echo ""
  echo "URL: $SHARE_URL"
  if [[ -n "$PUBLIC_URL" && -n "$TUNNEL_PROVIDER" ]]; then
    echo "  (tunnel: $TUNNEL_PROVIDER | local: $LOCAL_URL)"
  elif [[ -z "$PUBLIC_URL" ]]; then
    echo "  ⚠️  Local URL only — user must have network access to this machine"
    echo "  Tip: use --tunnel to start a localtunnel for remote access"
  fi
  if [[ -n "$SAVE_INFO" ]]; then
    echo "Save to: $SAVE_INFO"
  fi
  echo ""
  echo "Share the URL above with the user. Secret expires after submission or 24h."
fi

# --- Step 5: Delegate polling + save to the CLI ---
# The Confidant CLI already handles polling, saving to disk, env vars, and cleanup.
# No need to reimplement that logic in bash.

POLL_ARGS=(--poll "$REQUEST_ID" --api-url "http://localhost:${PORT}")

if [[ -n "$SERVICE" ]]; then
  POLL_ARGS+=(--service "$SERVICE")
fi

if [[ -n "$SAVE_PATH" ]]; then
  POLL_ARGS+=(--save "$SAVE_PATH")
fi

if [[ -n "$ENV_VAR" ]]; then
  POLL_ARGS+=(--env "$ENV_VAR")
fi

$JSON_OUTPUT && POLL_ARGS+=(--json)

# confidant request --poll <id> will block until secret is submitted,
# then save to ~/.config/<service>/api_key and exit.
confidant_cmd request "${POLL_ARGS[@]}"
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
# setup.sh — One-time setup for Confidant skill
# Installs the CLI globally for fast execution (no npx overhead)

set -euo pipefail

# --- Dependency checks (fail fast with machine-readable errors) ---

if ! command -v npm &>/dev/null; then
  echo '{"error":"npm is required but not found","code":"MISSING_DEPENDENCY","hint":"Install Node.js from https://nodejs.org"}' >&2
  echo "ERROR: npm not found. Install Node.js first: https://nodejs.org" >&2
  exit 2
fi

if ! command -v jq &>/dev/null; then
  echo '{"error":"jq is required but not found","code":"MISSING_DEPENDENCY","hint":"Ubuntu/Debian: apt-get install -y jq | macOS: brew install jq"}' >&2
  echo "ERROR: jq not found." >&2
  echo "  Ubuntu/Debian: apt-get install -y jq" >&2
  echo "  macOS:         brew install jq" >&2
  exit 2
fi

# --- Install Confidant CLI (idempotent) ---

if command -v confidant &>/dev/null; then
  echo "✅ confidant already installed: $(confidant --version 2>/dev/null || echo 'version unknown')"
else
  echo "📦 Installing Confidant CLI globally..."
  npm install -g @aiconnect/confidant
fi

# --- Install localtunnel (idempotent) ---

if command -v lt &>/dev/null; then
  echo "✅ localtunnel already installed: $(lt --version 2>/dev/null || echo 'version unknown')"
else
  echo "📦 Installing localtunnel globally (for --tunnel support)..."
  npm install -g localtunnel
fi

echo ""
echo "✅ Setup complete!"
echo "   - confidant $(confidant --version 2>/dev/null || echo '(installed)')"
echo "   - lt $(lt --version 2>/dev/null || echo '(installed)')"
```

