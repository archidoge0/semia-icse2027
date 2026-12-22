---
name: home-assistant-control
description: Control and inspect Home Assistant via REST API for entities, states, services, scenes, scripts, and automations. Use when the user asks to turn devices on/off, set values like brightness or temperature, trigger scenes/scripts/automations, or check current home/sensor status.
homepage: https://github.com/Hogar23/home-assistant-control
metadata:
  {
    "openclaw": {
      "emoji": "🏠",
      "requires": {
        "bins": ["bash", "curl", "jq"],
        "env": ["HA_TOKEN", "HA_URL_PUBLIC"]
      }
    }
  }
---

# Home Assistant Control

Use Home Assistant REST API with a long-lived access token.

## Requirements

### For skill users (runtime)

- `bash`
- `curl`
- `jq`
- Home Assistant long-lived token (`HA_TOKEN`)
- Home Assistant public base URL (`HA_URL_PUBLIC`)

### For skill maintainers (packaging/validation)

- `python3`
- `pyyaml` (required by `skill-creator` validator/packager scripts)

## Required environment variables

- `HA_TOKEN` (required)
- `HA_URL_PUBLIC` (required; canonical target and fallback)
- Optional URL behavior:
  - if `HA_URL_LOCAL` is set (and no `HA_URL` override), local is tried first, then fallback to `HA_URL_PUBLIC`
  - `HA_URL` is an explicit override (if set, used directly)

## Secrets handling (publish-safe)

- Keep keys/URLs in an external file, not in the skill folder.
- Set `HA_ENV_FILE=/absolute/path/to/file.env` when you want file-based secret loading.
- If `HA_ENV_FILE` is not set, scripts only use environment variables already present in the shell.
- `scripts/ha_call.sh` and `scripts/self_check.sh` load env file only when `HA_ENV_FILE` is provided.

## Core workflow

1. Parse the user request into target entity/service + desired action.
2. Check `references/naming-context.md` for manual alias mappings first.
3. Verify entity exists before changing state.
4. Execute service call.
5. Re-check state and report outcome clearly.

## Useful endpoints

- List states: `GET /api/states`
- Single state: `GET /api/states/{entity_id}`
- Call service: `POST /api/services/{domain}/{service}`

Headers:

- `Authorization: Bearer $HA_TOKEN`
- `Content-Type: application/json`

## Scripts

- `scripts/ha_env.sh` — loads env file only when `HA_ENV_FILE` is explicitly set, using safe KEY=VALUE parsing (no `source`/`eval`).
- `scripts/ha_call.sh` — generic API caller for Home Assistant.
- `scripts/fill_entities_md.sh` — generate `references/entities.md` from `GET /api/states`.
  - Full map: `./scripts/fill_entities_md.sh`
  - Filter domains: `./scripts/fill_entities_md.sh --domains light,switch,climate,sensor`
- `scripts/save_naming_context.sh` — refresh `references/naming-context.md` for user-specific naming.
  - `./scripts/save_naming_context.sh`
- `scripts/ha_entity_find.sh` — search entities by partial entity id or friendly name.
  - `./scripts/ha_entity_find.sh kitchen`
  - `./scripts/ha_entity_find.sh temp --domains sensor,climate --limit 30`
- `scripts/ha_safe_action.sh` — execute service actions with safety checks and risk confirmation.
  - `./scripts/ha_safe_action.sh light turn_on light.kitchen '{"brightness_pct":60}'`
  - `./scripts/ha_safe_action.sh lock unlock lock.front_door --dry-run`
  - Add `--yes` to bypass interactive confirmation for risky domains.
- `scripts/self_check.sh` — verify prerequisites and API connectivity/auth before running actions.
  - `./scripts/self_check.sh`

## Safety

- Confirm before high-impact actions (locks, alarms, garage/doors, heating shutdown).
- Do not print raw token values.
- If target entity is ambiguous, ask a follow-up question.
- Keep API paths scoped to Home Assistant endpoints only (`/api/...`).
- Use only HTTP(S) Home Assistant base URLs (`HA_URL*`), prefer HTTPS for public access.
- Avoid code execution when loading env files: parse key/value pairs, do not use `source` on untrusted paths.

## Reference files

- `references/entities.md` — entity inventory
- `references/naming-context.md` — user alias memory for natural names (e.g. "living room light")

## Publishing notes

- Keep examples generic (`example_*` IDs), no personal hostnames/tokens.
- Do not commit `.env` or any private env file with real tokens.
- Keep the skill focused: API workflow + reusable scripts + entity reference.

## [Additional Markdown]

### README.md

# OpenClaw Skill: Home Assistant Control

OpenClaw skill for controlling and inspecting Home Assistant via REST API.

## Features

- Safe service execution (`ha_safe_action.sh`) with guardrails
- Local-first URL routing with public fallback
- Entity discovery/search (`ha_entity_find.sh`)
- Entity map generation (`fill_entities_md.sh`)
- Naming-context aliases for natural commands (`references/naming-context.md`)
- Environment self-check (`self_check.sh`)

## Runtime Requirements

- bash
- curl
- jq

## Configuration

Use a private env file by explicitly pointing to it:

- set `HA_ENV_FILE=/absolute/path/to/env`
- example path: `~/.openclaw/private/home-assistant.env`

Required:

- `HA_TOKEN`
- `HA_URL_PUBLIC` (canonical target and fallback)
- Optional URL strategy:
  - optional `HA_URL_LOCAL` (tried first when override not set)
  - optional `HA_URL` (explicit override)

### Example private env file

Create a private file (example `~/.openclaw/private/home-assistant.env`), then set:

```bash
export HA_ENV_FILE="$HOME/.openclaw/private/home-assistant.env"
```

Example file content:

```env
HA_TOKEN=YOUR_LONG_LIVED_ACCESS_TOKEN
HA_URL_PUBLIC=https://your-home.example.com
# Optional local URL (tried first when HA_URL is not set)
# HA_URL_LOCAL=http://homeassistant.local:8123
# Optional explicit override (no fallback)
# HA_URL=http://homeassistant.local:8123
```

## Security model

- The scripts only call Home Assistant API paths under `/api/...`.
- Base URLs must be `http://` or `https://`.
- For remote/public access, use HTTPS.
- Secrets are loaded only when `HA_ENV_FILE` is explicitly set, and should never be committed.
- Env files are parsed as plain `KEY=VALUE` data (no `source`/shell execution).

## Main Scripts

- `scripts/self_check.sh`
- `scripts/ha_call.sh`
- `scripts/ha_safe_action.sh`
- `scripts/ha_entity_find.sh`
- `scripts/fill_entities_md.sh`
- `scripts/save_naming_context.sh`

## Package Artifact

This repo includes `home-assistant-control.skill` for direct distribution.

### references/entities.md

# Home Assistant Entity Map

Fill this with your real entities to avoid guesswork.

## Lights

- light.example_living_room

## Switches

- switch.example_boiler

## Climate

- climate.example_downstairs

## Sensors

- sensor.example_outdoor_temperature

## Scenes

- scene.example_evening

## Scripts

- script.example_good_night

## Automations

- automation.example_morning_routine

### references/naming-context.md

# Home Assistant Naming Context

Use this file to keep stable, user-specific naming mappings so commands like
"turn on living room light" resolve reliably.

## How to use

1. Run `./scripts/save_naming_context.sh` to refresh auto-detected candidates.
2. Keep `## Manual aliases` as the source of truth for your preferred names.
3. Add multiple aliases for the same entity if needed.

## Manual aliases (authoritative)

- living room light => light.example_living_room_main
- office light => switch.example_office_light
- bedroom main light => switch.example_bedroom_main_light

## Auto-detected candidates

<!-- generated by scripts/save_naming_context.sh -->


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hogar23",
  "slug": "home-assistant-control",
  "displayName": "Home Assistant Control",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771451392881,
    "commit": "https://github.com/openclaw/skills/commit/bdf5a387782834adc803422991f056dcb43fa382"
  },
  "history": []
}
```

### scripts/examples.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Usage:
#   export HA_URL_LOCAL=http://homeassistant.local:8123
#   # or export HA_URL_PUBLIC=https://your-home.example.com
#   export HA_TOKEN=...
#   ./scripts/examples.sh

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CALL="$SCRIPT_DIR/ha_call.sh"

echo "1) List all states"
"$CALL" GET /api/states | head -c 1200; echo -e "\n"

echo "2) Check one entity"
"$CALL" GET /api/states/light.example_living_room | head -c 1200; echo -e "\n"

echo "3) Turn on a light"
"$CALL" POST /api/services/light/turn_on '{"entity_id":"light.example_living_room","brightness_pct":60}'
```

### scripts/fill_entities_md.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Generate references/entities.md from Home Assistant GET /api/states
# Usage:
#   export HA_URL_LOCAL=http://homeassistant.local:8123
#   # or export HA_URL_PUBLIC=https://your-home.example.com
#   export HA_TOKEN=...
#   ./scripts/fill_entities_md.sh
#   ./scripts/fill_entities_md.sh /custom/path/entities.md
#   ./scripts/fill_entities_md.sh --domains light,switch,climate,sensor
#   ./scripts/fill_entities_md.sh /custom/path/entities.md --domains light,switch

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CALL="$SCRIPT_DIR/ha_call.sh"
OUT_FILE="$SCRIPT_DIR/../references/entities.md"
DOMAINS=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --domains)
      DOMAINS="${2:-}"
      shift 2
      ;;
    *)
      OUT_FILE="$1"
      shift
      ;;
  esac
done

if ! command -v jq >/dev/null 2>&1; then
  echo "Error: jq is required. Install jq and try again." >&2
  exit 1
fi

TMP_JSON="$(mktemp)"
trap 'rm -f "$TMP_JSON"' EXIT

"$CALL" GET /api/states > "$TMP_JSON"

JQ_FILTER='map(select(.entity_id != null))'
if [[ -n "$DOMAINS" ]]; then
  JQ_FILTER+=" | map(select((.entity_id | split(\".\")[0]) as \$d | (\"$DOMAINS\" | split(\",\") | index(\$d))))"
fi
JQ_FILTER+=" | sort_by(.entity_id) | group_by(.entity_id | split(\".\")[0]) | .[] | \"## \" + (.[0].entity_id | split(\".\")[0] | ascii_upcase), \"\", (.[] | \"- `\" + .entity_id + \"`\" + (if (.attributes.friendly_name // \"\") != \"\" then \" — \" + .attributes.friendly_name else \"\" end)), \"\""

{
  echo "# Home Assistant Entity Map"
  echo
  echo "Auto-generated from \`GET /api/states\` on $(date '+%Y-%m-%d %H:%M:%S %Z')."
  if [[ -n "$DOMAINS" ]]; then
    echo "Filtered domains: \`$DOMAINS\`"
  fi
  echo
  jq -r "$JQ_FILTER" "$TMP_JSON"
} > "$OUT_FILE"

echo "Wrote entity map to: $OUT_FILE"
```

### scripts/ha_call.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck disable=SC1091
source "$SCRIPT_DIR/ha_env.sh"

: "${HA_TOKEN:?Missing HA_TOKEN}"
: "${HA_URL_PUBLIC:?Missing HA_URL_PUBLIC}"

METHOD="${1:-GET}"   # GET/POST
METHOD="$(printf '%s' "$METHOD" | tr '[:lower:]' '[:upper:]')"
PATH_PART="${2:-/api/states}"
DATA="${3:-}"

if [[ "$METHOD" != "GET" && "$METHOD" != "POST" ]]; then
  echo "Error: Unsupported method '$METHOD'. Use GET or POST." >&2
  exit 1
fi

if [[ "$PATH_PART" != /api/* ]]; then
  echo "Error: Path must start with /api/ (got: $PATH_PART)" >&2
  exit 1
fi

# URL resolution:
# 1) HA_URL (explicit override; no fallback)
# 2) HA_URL_LOCAL (preferred)
# 3) HA_URL_PUBLIC (fallback if local transport fails)

CANDIDATES=()
if [[ -n "${HA_URL:-}" ]]; then
  CANDIDATES+=("${HA_URL%/}")
elif [[ -n "${HA_URL_LOCAL:-}" ]]; then
  CANDIDATES+=("${HA_URL_LOCAL%/}")
  if [[ -n "${HA_URL_PUBLIC:-}" && "${HA_URL_PUBLIC%/}" != "${HA_URL_LOCAL%/}" ]]; then
    CANDIDATES+=("${HA_URL_PUBLIC%/}")
  fi
else
  CANDIDATES+=("${HA_URL_PUBLIC%/}")
fi

for base in "${CANDIDATES[@]}"; do
  if [[ "$base" != http://* && "$base" != https://* ]]; then
    echo "Error: Invalid URL scheme in '$base'. Use http:// or https://" >&2
    exit 1
  fi
done

attempt_request() {
  local base_url="$1"

  if [[ "$METHOD" == "GET" ]]; then
    curl -sS \
      --connect-timeout 8 \
      --max-time 20 \
      -H "Authorization: Bearer $HA_TOKEN" \
      -H "Content-Type: application/json" \
      "$base_url$PATH_PART"
  else
    curl -sS -X "$METHOD" \
      --connect-timeout 8 \
      --max-time 20 \
      -H "Authorization: Bearer $HA_TOKEN" \
      -H "Content-Type: application/json" \
      -d "$DATA" \
      "$base_url$PATH_PART"
  fi
}

LAST_ERR=""
for i in "${!CANDIDATES[@]}"; do
  base="${CANDIDATES[$i]}"
  if output="$(attempt_request "$base" 2>&1)"; then
    if [[ "$i" -gt 0 ]]; then
      echo "[ha_call] Switched to fallback URL: $base" >&2
    fi
    printf '%s' "$output"
    exit 0
  fi
  LAST_ERR="$output"
  # Fallback is only for transport-level errors (DNS/refused/timeout/etc).
  # HTTP API errors are handled by caller scripts based on response body.
  if [[ "$i" -lt $((${#CANDIDATES[@]} - 1)) ]]; then
    echo "[ha_call] Primary URL failed, trying fallback..." >&2
  fi
done

echo "$LAST_ERR" >&2
exit 1
```

### scripts/ha_entity_find.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Search Home Assistant entities by partial id/friendly_name.
#
# Usage:
#   ./scripts/ha_entity_find.sh kitchen
#   ./scripts/ha_entity_find.sh temp --domains sensor,climate
#   ./scripts/ha_entity_find.sh door --limit 30 --json

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CALL="$SCRIPT_DIR/ha_call.sh"

QUERY=""
DOMAINS=""
LIMIT=50
OUTPUT="table"

usage() {
  cat <<'EOF'
Usage: ha_entity_find.sh <query> [options]

Options:
  --domains <csv>   Filter by domain list (example: light,switch,sensor)
  --limit <n>       Max results (default: 50)
  --json            Print JSON output
  -h, --help        Show this help
EOF
}

err() { echo "Error: $*" >&2; }

while [[ $# -gt 0 ]]; do
  case "$1" in
    --domains)
      DOMAINS="${2:-}"
      shift 2
      ;;
    --limit)
      LIMIT="${2:-}"
      shift 2
      ;;
    --json)
      OUTPUT="json"
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      if [[ -z "$QUERY" ]]; then
        QUERY="$1"
      else
        QUERY+=" $1"
      fi
      shift
      ;;
  esac
done

if [[ -z "$QUERY" ]]; then
  usage
  exit 1
fi

if ! [[ "$LIMIT" =~ ^[0-9]+$ ]] || [[ "$LIMIT" -lt 1 ]]; then
  err "--limit must be a positive integer"
  exit 2
fi

if ! command -v jq >/dev/null 2>&1; then
  err "jq is required. Install jq and try again."
  exit 3
fi

TMP_JSON="$(mktemp)"
trap 'rm -f "$TMP_JSON"' EXIT

if ! "$CALL" GET /api/states > "$TMP_JSON"; then
  err "Failed to fetch /api/states from Home Assistant."
  err "Check HA_URL/HA_TOKEN and if Home Assistant is reachable."
  exit 4
fi

if ! jq empty "$TMP_JSON" >/dev/null 2>&1; then
  err "Home Assistant response is not valid JSON (possible auth/proxy error)."
  head -c 400 "$TMP_JSON" >&2 || true
  exit 5
fi

DOMAIN_JSON='[]'
if [[ -n "$DOMAINS" ]]; then
  DOMAIN_JSON="$(printf '%s' "$DOMAINS" | jq -R 'split(",") | map(gsub("^\\s+|\\s+$"; "")) | map(select(length>0))')"
fi

if [[ "$OUTPUT" == "json" ]]; then
  jq --arg q "$QUERY" --argjson domains "$DOMAIN_JSON" --argjson limit "$LIMIT" '
    ( $q | ascii_downcase ) as $qnorm
    | [ .[]
        | select(.entity_id != null)
        | . as $e
        | ($e.entity_id | split(".")[0]) as $domain
        | ($e.attributes.friendly_name // "") as $fname
        | (($e.entity_id + " " + $fname) | ascii_downcase) as $hay
        | select($hay | contains($qnorm))
        | select(($domains | length == 0) or ($domains | index($domain)))
        | {
            entity_id: $e.entity_id,
            domain: $domain,
            state: ($e.state // "unknown"),
            friendly_name: $fname
          }
      ]
    | sort_by(.entity_id)
    | .[:$limit]
  ' "$TMP_JSON"
else
  jq -r --arg q "$QUERY" --argjson domains "$DOMAIN_JSON" --argjson limit "$LIMIT" '
    ( $q | ascii_downcase ) as $qnorm
    | [ .[]
        | select(.entity_id != null)
        | . as $e
        | ($e.entity_id | split(".")[0]) as $domain
        | ($e.attributes.friendly_name // "") as $fname
        | (($e.entity_id + " " + $fname) | ascii_downcase) as $hay
        | select($hay | contains($qnorm))
        | select(($domains | length == 0) or ($domains | index($domain)))
        | {
            entity_id: $e.entity_id,
            domain: $domain,
            state: ($e.state // "unknown"),
            friendly_name: $fname
          }
      ]
    | sort_by(.entity_id)
    | .[:$limit]
    | if length == 0 then
        "No entities found."
      else
        ("Found " + (length|tostring) + " entities:"),
        "",
        (.[] | "- `" + .entity_id + "` [" + .domain + "] state=`" + .state + "`" + (if .friendly_name != "" then " — " + .friendly_name else "" end))
      end
  ' "$TMP_JSON"
fi
```

### scripts/ha_env.sh

```shell
#!/usr/bin/env bash
# Load Home Assistant env vars from an external file (optional).
# Behavior:
# - Loads only when HA_ENV_FILE is explicitly set.
# - Parses KEY=VALUE lines safely (no source/eval execution).
# - Imports only allowlisted keys: HA_TOKEN, HA_URL_PUBLIC, HA_URL_LOCAL, HA_URL.

set -euo pipefail

ENV_FILE="${HA_ENV_FILE:-}"

if [[ -z "$ENV_FILE" ]]; then
  exit 0
fi

if [[ ! -f "$ENV_FILE" ]]; then
  echo "Error: HA_ENV_FILE is set but file does not exist: $ENV_FILE" >&2
  exit 1
fi

if [[ ! -r "$ENV_FILE" ]]; then
  echo "Error: HA_ENV_FILE is not readable: $ENV_FILE" >&2
  exit 1
fi

allowed_key() {
  case "$1" in
    HA_TOKEN|HA_URL_PUBLIC|HA_URL_LOCAL|HA_URL) return 0 ;;
    *) return 1 ;;
  esac
}

strip_wrapping_quotes() {
  local v="$1"
  if [[ "$v" =~ ^\"(.*)\"$ ]]; then
    printf '%s' "${BASH_REMATCH[1]}"
    return
  fi
  if [[ "$v" =~ ^\'(.*)\'$ ]]; then
    printf '%s' "${BASH_REMATCH[1]}"
    return
  fi
  printf '%s' "$v"
}

while IFS= read -r raw_line || [[ -n "$raw_line" ]]; do
  line="${raw_line%$'\r'}"

  # Skip blank/comment lines
  [[ -z "${line//[[:space:]]/}" ]] && continue
  [[ "$line" =~ ^[[:space:]]*# ]] && continue

  if [[ ! "$line" =~ ^[[:space:]]*([A-Za-z_][A-Za-z0-9_]*)=(.*)$ ]]; then
    echo "Warning: Skipping invalid env line in HA_ENV_FILE: $line" >&2
    continue
  fi

  key="${BASH_REMATCH[1]}"
  value="${BASH_REMATCH[2]}"

  # Trim leading spaces in value
  value="${value#${value%%[![:space:]]*}}"
  value="$(strip_wrapping_quotes "$value")"

  if ! allowed_key "$key"; then
    echo "Warning: Ignoring unsupported key in HA_ENV_FILE: $key" >&2
    continue
  fi

  export "$key=$value"
done < "$ENV_FILE"
```

### scripts/ha_safe_action.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Execute Home Assistant service calls with guardrails for risky domains.
#
# Usage:
#   ./scripts/ha_safe_action.sh light turn_on light.kitchen '{"brightness_pct":60}'
#   ./scripts/ha_safe_action.sh lock unlock lock.front_door --yes
#   ./scripts/ha_safe_action.sh alarm_control_panel alarm_disarm alarm_control_panel.home --dry-run

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CALL="$SCRIPT_DIR/ha_call.sh"

DOMAIN="${1:-}"
SERVICE="${2:-}"
ENTITY_ID="${3:-}"
DATA_ARG="${4:-}"
shift $(( $# >= 4 ? 4 : $# )) || true

AUTO_YES=false
DRY_RUN=false

usage() {
  cat <<'EOF'
Usage: ha_safe_action.sh <domain> <service> <entity_id> [json_payload] [options]

Options:
  --yes         Skip confirmation prompts
  --dry-run     Print payload only, do not execute
  -h, --help    Show this help

Example:
  ha_safe_action.sh light turn_on light.kitchen '{"brightness_pct":60}'
EOF
}

err() { echo "Error: $*" >&2; }

for arg in "$@"; do
  case "$arg" in
    --yes) AUTO_YES=true ;;
    --dry-run) DRY_RUN=true ;;
    -h|--help) usage; exit 0 ;;
    *) err "Unknown option: $arg"; usage; exit 2 ;;
  esac
done

if [[ -z "$DOMAIN" || -z "$SERVICE" || -z "$ENTITY_ID" ]]; then
  usage
  exit 1
fi

if ! command -v jq >/dev/null 2>&1; then
  err "jq is required. Install jq and try again."
  exit 3
fi

# Validate entity format domain.object_id
if [[ "$ENTITY_ID" != *.* ]]; then
  err "entity_id must look like domain.object_id"
  exit 4
fi

ENTITY_DOMAIN="${ENTITY_ID%%.*}"
if [[ "$ENTITY_DOMAIN" != "$DOMAIN" ]]; then
  err "Domain mismatch: domain='$DOMAIN' but entity_id starts with '$ENTITY_DOMAIN'"
  exit 5
fi

# Verify entity exists and gather current state
STATE_JSON="$(mktemp)"
RESP_JSON="$(mktemp)"
trap 'rm -f "$STATE_JSON" "$RESP_JSON"' EXIT

if ! "$CALL" GET "/api/states/$ENTITY_ID" > "$STATE_JSON"; then
  err "Failed to read current state for '$ENTITY_ID'."
  err "Check entity id, HA_URL/HA_TOKEN, and Home Assistant availability."
  exit 6
fi

if ! jq empty "$STATE_JSON" >/dev/null 2>&1; then
  err "Invalid JSON while reading current state for '$ENTITY_ID'."
  head -c 400 "$STATE_JSON" >&2 || true
  exit 7
fi

if jq -e '.message? != null' "$STATE_JSON" >/dev/null 2>&1; then
  err "Home Assistant returned an API error:"
  jq -r '.message' "$STATE_JSON" >&2 || true
  exit 8
fi

CURRENT_STATE="$(jq -r '.state // "unknown"' "$STATE_JSON")"
FRIENDLY_NAME="$(jq -r '.attributes.friendly_name // ""' "$STATE_JSON")"

PAYLOAD="{}"
if [[ -n "$DATA_ARG" ]]; then
  if ! printf '%s' "$DATA_ARG" | jq -e . >/dev/null 2>&1; then
    err "json_payload is not valid JSON: $DATA_ARG"
    exit 9
  fi
  PAYLOAD="$DATA_ARG"
fi

PAYLOAD="$(jq -c --arg eid "$ENTITY_ID" '. + {entity_id: $eid}' <<<"$PAYLOAD")"

RISKY_DOMAINS=(lock alarm_control_panel cover)
RISKY=false
for d in "${RISKY_DOMAINS[@]}"; do
  if [[ "$DOMAIN" == "$d" ]]; then
    RISKY=true
    break
  fi
done

echo "Action preview:"
echo "- Entity: $ENTITY_ID${FRIENDLY_NAME:+ ($FRIENDLY_NAME)}"
echo "- Current state: $CURRENT_STATE"
echo "- Service: $DOMAIN/$SERVICE"
echo "- Payload: $PAYLOAD"

if [[ "$DRY_RUN" == true ]]; then
  echo "Dry-run enabled. No request sent."
  exit 0
fi

if [[ "$RISKY" == true && "$AUTO_YES" != true ]]; then
  echo "This action is in a risky domain ($DOMAIN)."
  read -r -p "Type YES to continue: " answer
  if [[ "$answer" != "YES" ]]; then
    echo "Cancelled."
    exit 10
  fi
fi

if ! "$CALL" POST "/api/services/$DOMAIN/$SERVICE" "$PAYLOAD" > "$RESP_JSON"; then
  err "Service call failed at transport level."
  err "Endpoint: /api/services/$DOMAIN/$SERVICE"
  exit 11
fi

if ! jq empty "$RESP_JSON" >/dev/null 2>&1; then
  err "Service response is not valid JSON."
  head -c 400 "$RESP_JSON" >&2 || true
  exit 12
fi

# HA often returns an array of changed states; also handle {message: ...} errors.
if jq -e '.message? != null' "$RESP_JSON" >/dev/null 2>&1; then
  err "Home Assistant API error:"
  jq -r '.message' "$RESP_JSON" >&2 || true
  exit 13
fi

echo "Service call accepted."

# Post-check state (best effort)
if "$CALL" GET "/api/states/$ENTITY_ID" > "$STATE_JSON" 2>/dev/null && jq empty "$STATE_JSON" >/dev/null 2>&1; then
  NEW_STATE="$(jq -r '.state // "unknown"' "$STATE_JSON")"
  echo "State after call: $NEW_STATE"
else
  echo "Warning: could not verify post-action state."
fi

echo "Response summary:"
jq -c '.' "$RESP_JSON"
```

### scripts/save_naming_context.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Build/update references/naming-context.md with entity naming hints.
#
# Usage:
#   ./scripts/save_naming_context.sh
#   ./scripts/save_naming_context.sh /custom/path/naming-context.md

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CALL="$SCRIPT_DIR/ha_call.sh"
OUT_FILE="${1:-$SCRIPT_DIR/../references/naming-context.md}"

if ! command -v jq >/dev/null 2>&1; then
  echo "Error: jq is required. Install jq and try again." >&2
  exit 1
fi

TMP_JSON="$(mktemp)"
TMP_AUTO="$(mktemp)"
trap 'rm -f "$TMP_JSON" "$TMP_AUTO"' EXIT

"$CALL" GET /api/states > "$TMP_JSON"

jq -r '
  map(select(.entity_id != null))
  | sort_by(.entity_id)
  | .[]
  | [
      (.entity_id),
      (.entity_id | gsub("[_\\.]"; " ")),
      ((.attributes.friendly_name // "") | ascii_downcase),
      (.entity_id | split(".")[0])
    ]
  | "- " + (.[0]) + "\n  - normalized: " + (.[1]) +
    (if .[2] != "" then "\n  - friendly: " + .[2] else "" end) +
    "\n  - domain: " + .[3] + "\n"
' "$TMP_JSON" > "$TMP_AUTO"

if [[ ! -f "$OUT_FILE" ]]; then
  cat > "$OUT_FILE" <<'EOF'
# Home Assistant Naming Context

Use this file to keep stable, user-specific naming mappings so commands like
"turn on living room light" resolve reliably.

## How to use

1. Run `./scripts/save_naming_context.sh` to refresh auto-detected candidates.
2. Keep `## Manual aliases` as the source of truth for your preferred names.
3. Add multiple aliases for the same entity if needed.

## Manual aliases (authoritative)

- example alias => light.example_living_room

## Auto-detected candidates

<!-- generated by scripts/save_naming_context.sh -->
EOF
fi

awk '
  BEGIN {seen=0}
  {print}
  /^<!-- generated by scripts\/save_naming_context\.sh -->$/ {seen=1; exit}
' "$OUT_FILE" > "$OUT_FILE.tmp"

{
  cat "$OUT_FILE.tmp"
  echo
  echo "Generated on $(date '+%Y-%m-%d %H:%M:%S %Z')"
  echo
  cat "$TMP_AUTO"
} > "$OUT_FILE"

rm -f "$OUT_FILE.tmp"

echo "Updated naming context: $OUT_FILE"
```

### scripts/self_check.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck disable=SC1091
source "$SCRIPT_DIR/ha_env.sh"

# Quick health check for Home Assistant skill environment.
#
# Verifies:
# - Required tools (curl, jq)
# - Required env vars (HA_TOKEN + HA_URL_PUBLIC)
# - Home Assistant reachability and auth
# - /api/states JSON response validity
#
# URL strategy:
# - If HA_URL is set: use only HA_URL.
# - Otherwise: try HA_URL_LOCAL first, then HA_URL_PUBLIC as fallback.

ok()   { echo "[OK] $*"; }
warn() { echo "[WARN] $*"; }
err()  { echo "[ERROR] $*"; }

FAIL=0

check_cmd() {
  local cmd="$1"
  if command -v "$cmd" >/dev/null 2>&1; then
    ok "Found '$cmd'"
  else
    err "Missing required command: $cmd"
    FAIL=1
  fi
}

check_env() {
  local var="$1"
  if [[ -n "${!var:-}" ]]; then
    ok "Env var set: $var"
  else
    err "Env var missing: $var"
    FAIL=1
  fi
}

echo "Running Home Assistant skill self-check..."

echo
check_cmd curl
check_cmd jq

echo
check_env HA_TOKEN
check_env HA_URL_PUBLIC

CANDIDATES=()
if [[ -n "${HA_URL:-}" ]]; then
  CANDIDATES+=("${HA_URL%/}")
  ok "URL source: HA_URL (override)"
elif [[ -n "${HA_URL_LOCAL:-}" ]]; then
  CANDIDATES+=("${HA_URL_LOCAL%/}")
  ok "URL source: HA_URL_LOCAL"
  if [[ -n "${HA_URL_PUBLIC:-}" && "${HA_URL_PUBLIC%/}" != "${HA_URL_LOCAL%/}" ]]; then
    CANDIDATES+=("${HA_URL_PUBLIC%/}")
    ok "Fallback URL configured: HA_URL_PUBLIC"
  fi
else
  CANDIDATES+=("${HA_URL_PUBLIC%/}")
  ok "URL source: HA_URL_PUBLIC"
fi

if [[ "$FAIL" -ne 0 ]]; then
  echo
  err "Pre-check failed. Fix missing dependencies/env vars first."
  exit 1
fi

TMP_BODY="$(mktemp)"
trap 'rm -f "$TMP_BODY"' EXIT

HTTP_CODE=""
USED_URL=""
LAST_TRANSPORT_ERR=""

for i in "${!CANDIDATES[@]}"; do
  base="${CANDIDATES[$i]}"
  HTTP_CODE="$(curl -sS -o "$TMP_BODY" -w "%{http_code}" \
    -H "Authorization: Bearer $HA_TOKEN" \
    -H "Content-Type: application/json" \
    "$base/api/states" 2>/tmp/ha_self_check_err.$$ || true)"

  # curl transport failure => try fallback
  if [[ "$HTTP_CODE" == "000" || -z "$HTTP_CODE" ]]; then
    LAST_TRANSPORT_ERR="$(cat /tmp/ha_self_check_err.$$ 2>/dev/null || true)"
    if [[ "$i" -lt $((${#CANDIDATES[@]} - 1)) ]]; then
      warn "Primary URL unreachable, trying fallback..."
      continue
    fi
  fi

  USED_URL="$base"
  break
done

rm -f /tmp/ha_self_check_err.$$ 2>/dev/null || true

if [[ -z "$USED_URL" ]]; then
  err "No HTTP status returned from any configured URL."
  [[ -n "$LAST_TRANSPORT_ERR" ]] && echo "$LAST_TRANSPORT_ERR" >&2
  exit 2
fi

if [[ "$USED_URL" != "${CANDIDATES[0]}" ]]; then
  warn "Switched to fallback URL: $USED_URL"
fi

case "$HTTP_CODE" in
  200)
    ok "Connected to Home Assistant API (/api/states)"
    ;;
  401|403)
    err "Authentication failed (HTTP $HTTP_CODE). Check HA_TOKEN permissions."
    head -c 300 "$TMP_BODY" 2>/dev/null || true
    exit 3
    ;;
  404)
    err "Endpoint not found (HTTP 404). Check configured URL (local often ends with :8123)"
    head -c 300 "$TMP_BODY" 2>/dev/null || true
    exit 4
    ;;
  *)
    err "Unexpected HTTP status: $HTTP_CODE"
    head -c 300 "$TMP_BODY" 2>/dev/null || true
    exit 5
    ;;
esac

if jq empty "$TMP_BODY" >/dev/null 2>&1; then
  ok "Response is valid JSON"
else
  err "Response is not valid JSON (proxy/login page?)."
  head -c 300 "$TMP_BODY" 2>/dev/null || true
  exit 6
fi

if jq -e '.message? != null' "$TMP_BODY" >/dev/null 2>&1; then
  warn "API returned message field:"
  jq -r '.message' "$TMP_BODY" || true
fi

ENTITY_COUNT="$(jq 'length' "$TMP_BODY" 2>/dev/null || echo "0")"
if [[ "$ENTITY_COUNT" =~ ^[0-9]+$ ]]; then
  ok "Entities returned: $ENTITY_COUNT"
else
  warn "Could not determine entity count"
fi

echo
echo "Self-check complete: environment looks good."
```

