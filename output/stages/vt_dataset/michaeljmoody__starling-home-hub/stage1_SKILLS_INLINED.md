---
name: starling-home-hub
description: Controls Nest and Google Home smart home devices via the Starling Home Hub's local REST API. Supports thermostats, cameras, Nest Protects, Nest × Yale locks, temperature sensors, home/away control, and Nest weather service. Use this skill when managing Nest/Google Home devices through Starling Home Hub — reading device status, setting temperatures, getting camera snapshots, locking/unlocking doors, checking smoke/CO alerts, and toggling home/away mode.
homepage: https://starlinghome.io
env:
  - name: STARLING_HUB_IP
    required: true
    secret: false
    description: Local IP address of your Starling Home Hub (e.g. 192.168.1.151)
  - name: STARLING_API_KEY
    required: true
    secret: true
    description: API key from the Starling Home Hub app (Developer Connect section)
---

# Starling Home Hub (Nest/Google Home)

> **Community skill — not affiliated with or endorsed by Starling LLC, Google, Nest, or Apple.** Nest is a trademark of Google LLC. Starling Home Hub is a product of Starling LLC. This skill requires a [Starling Home Hub](https://starlinghome.io) with firmware 8.0+ and the Developer Connect API enabled.

## Overview

Control Nest smart home devices through the Starling Home Hub Developer Connect (SDC) local REST API using the `starling.sh` script.

## Required Environment Variables

| Variable | Required | Secret | Description |
|----------|----------|--------|-------------|
| `STARLING_HUB_IP` | **Yes** | No | Local IP address of your Starling Home Hub (e.g. `192.168.1.151`) |
| `STARLING_API_KEY` | **Yes** | **Yes** | API key created in the Starling Home Hub app (Developer Connect section) |

## Setup

Set these environment variables (never hardcode keys in scripts):

```bash
export STARLING_HUB_IP="192.168.1.xxx"
export STARLING_API_KEY="your-api-key"     # From Starling Home Hub app
```

The script is at: `scripts/starling.sh`

Options: `--http` (downgrade to HTTP — not recommended), `--raw` (skip jq formatting)

**HTTPS is the default.** The script uses port 3443 unless `--http` is specified.

## Security

### API Key Management
- **Always use the `STARLING_API_KEY` env var** — never pass keys via `--key` (visible in `ps` output)
- Never store keys in scripts, SKILL.md, or version-controlled files
- Use a `.env` file with restricted permissions: `chmod 600 .env`
- Consider a secrets manager for production/automated setups

### Least Privilege
- Create API keys with minimum required permissions in the Starling Home Hub app
- Use **read-only keys** unless you need to set properties or access camera streams
- Create separate keys for different automation tasks if possible

### TLS Certificate Verification
- HTTPS is the default, but the script uses `curl -k` (skip cert verification) because Starling Home Hub uses a self-signed certificate
- This is acceptable on a **trusted local network** but increases MITM risk on untrusted networks
- To pin the hub's certificate instead: `starling.sh --cacert /path/to/hub-cert.pem status`
- When `--cacert` is provided, `-k` is not used and full certificate verification applies

### API Key in URL
- The Starling Developer Connect API requires the key as a URL query parameter (`?key=...`) — this is the API's design, not a skill choice
- URL query parameters can appear in access logs and browser history — this is mitigated by the API being local-only (no intermediary proxies/CDNs)
- Always use HTTPS to encrypt the key in transit on your local network

### Network Security
- The Starling API is **local network only** by design — no cloud exposure
- **Never port-forward** 3080 or 3443 to the internet
- Always use HTTPS (default) to prevent local network sniffing of API keys and device data

### Snapshot Handling
- Camera snapshots contain sensitive imagery — don't store in world-readable locations
- The script sets snapshot files to `chmod 600` (owner-only) automatically
- Clean up temporary snapshot files when no longer needed

## Best Practices

### Always Check Status First
Before making device calls, verify the hub is ready:
```bash
scripts/starling.sh status
```
Confirm `apiReady: true` and `connectedToNest: true` before proceeding.

### Respect Rate Limits
These limits are enforced by the Nest cloud:
- **POST** (set properties): **max once per second** per device
- **Snapshot**: **max once per 10 seconds** per camera
- **GET** (read properties/device list): no cloud rate limit (local cache)

### Idempotent Operations
Safe to retry without side effects:
- All GET operations (status, devices, device, get, snapshot)
- SET operations with the same values (setting temp to 22 when already 22)
- stream-extend (just resets the keepalive timer)

**Not idempotent:** stream-start (creates a new stream each time)

### Error Handling
The script provides actionable error messages:
- **401**: Check API key and permissions — key is never exposed in error output
- **404**: Verify device ID and property name
- **400**: Check parameter values and types

## Common Workflows

### List All Devices
```bash
scripts/starling.sh devices
```

### Read Device Properties
```bash
scripts/starling.sh device <id>          # All properties
scripts/starling.sh get <id> <property>  # Single property
```

### Set Device Properties
```bash
scripts/starling.sh set <id> key=value [key=value...]
```

### Camera Snapshots
```bash
scripts/starling.sh snapshot <id> --output photo.jpg --width 1280
```

### Camera Streaming (WebRTC)
```bash
scripts/starling.sh stream-start <id> <base64-sdp-offer>
scripts/starling.sh stream-extend <id> <stream-id>   # Every 60s
scripts/starling.sh stream-stop <id> <stream-id>
```

## Common Tasks

**Set thermostat to 22°C:**
```bash
scripts/starling.sh set <thermostat-id> targetTemperature=22
```

**Set HVAC mode:**
```bash
scripts/starling.sh set <thermostat-id> hvacMode=heat
```

**Check for motion on camera:**
```bash
scripts/starling.sh get <camera-id> motionDetected
```

**Lock/unlock a door:**
```bash
scripts/starling.sh set <lock-id> targetState=locked
```

**Get camera snapshot:**
```bash
scripts/starling.sh snapshot <camera-id> --output front-door.jpg
```

**Check smoke/CO status:**
```bash
scripts/starling.sh get <protect-id> smokeDetected
scripts/starling.sh get <protect-id> coDetected
```

**Set home/away:**
```bash
scripts/starling.sh set <home-away-id> homeState=away
```

## API Reference

See `references/api-reference.md` for full device property details, writable properties, error codes, and endpoint documentation.

## [Additional Markdown]

### references/api-reference.md

# Starling Home Hub Developer Connect API Reference

## Base URL

- HTTP: `http://<HUB_IP>:3080/api/connect/v1/`
- HTTPS: `https://<HUB_IP>:3443/api/connect/v1/`

Authentication: `?key=<API_KEY>` query parameter on all requests.

All successful responses include `"status": "OK"`.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/status` | Hub status, API version, connection state, app permissions |
| GET | `/devices` | List all Nest devices |
| GET | `/devices/{id}` | All properties of a device |
| GET | `/devices/{id}/{property}` | Single property value |
| GET | `/devices/{id}/snapshot?width=N` | Camera snapshot (JPEG). Width max 1280, default 640. Rate limit: 1/10s |
| POST | `/devices/{id}` | Set device properties (JSON body). Rate limit: 1/s |
| POST | `/devices/{id}/stream` | Start WebRTC stream. Body: `{"offer": "<base64 SDP>"}`. Returns `answer` + `streamId` |
| POST | `/devices/{id}/stream/{sid}/extend` | Keep stream alive (call every 60s, timeout 2min) |
| POST | `/devices/{id}/stream/{sid}/stop` | Stop camera stream |

## Device Types

All devices share: `type`, `id`, `where`, `name`, `serialNumber`, `structureName`

### Thermostat

| Property | Type | Writable | Notes |
|----------|------|----------|-------|
| currentTemperature | float (°C) | No | |
| backplateTemperature | float (°C) | No | |
| humidityPercent | int | No | |
| targetTemperature | float (°C) | **Yes** | |
| hvacMode | string | **Yes** | "off", "heat", "cool", "heatCool" |
| targetHeatingThresholdTemperature | float (°C) | **Yes** | For heatCool mode |
| targetCoolingThresholdTemperature | float (°C) | **Yes** | For heatCool mode |
| displayTemperatureUnits | string | **Yes** | "C" or "F" |
| ecoMode | bool | **Yes** | |
| fanRunning | bool | **Yes** | |
| hotWaterEnabled | bool | **Yes** | |
| humidifierActive | bool | **Yes** | |
| targetHumidity | int (%) | **Yes** | |
| hvacState | string | No | "off", "heating", "cooling" |
| canHeat | bool | No | |
| canCool | bool | No | |
| batteryStatus | string | No | |
| sensorSelected | string | **Yes** | |
| presetSelected | string | **Yes** | |
| tempHoldMode | string | **Yes** | |
| currentHumidifierState | string | No | "off", "idle", "humidifying", "dehumidifying" |

### Temperature Sensor

| Property | Type | Writable |
|----------|------|----------|
| batteryStatus | string | No |
| currentTemperature | float (°C) | No |

### Protect (Smoke/CO Detector)

| Property | Type | Writable | Notes |
|----------|------|----------|-------|
| batteryStatus | string | No | |
| coDetected | bool | No | |
| coStateDetail | string | No | "ok", "warn", "emergency" |
| smokeDetected | bool | No | |
| smokeStateDetail | string | No | "ok", "warn", "emergency" |
| manualTestActive | bool | No | |
| occupancyDetected | bool | No | |

### Camera

| Property | Type | Writable | Notes |
|----------|------|----------|-------|
| cameraEnabled | bool | **Yes** | |
| chimeEnabled | bool | **Yes** | Doorbell only |
| floodlightOn | bool | **Yes** | Floodlight cams only |
| motionDetected | bool | No | |
| personDetected | bool | No | |
| animalDetected | bool | No | |
| vehicleDetected | bool | No | |
| doorbellPushed | bool | No | |
| soundDetected | bool | No | |
| packageDelivered | bool | No | |
| packageRetrieved | bool | No | |
| faceDetected:name | string | No | |
| zoneActivityDetected:name | string | No | |
| garageDoorState | string | No | |
| batteryLevel | int | No | |
| batteryStatus | string | No | |
| batteryIsCharging | bool | No | |
| runningOnBattery | bool | No | |
| trickleCharging | bool | No | |
| cameraModel | string | No | |
| supportsStreaming | bool | No | |

### Nest × Yale Lock

| Property | Type | Writable | Notes |
|----------|------|----------|-------|
| targetState | string | **Yes** | "unlocked", "locked" |
| autoRelockEnabled | bool | **Yes** | |
| oneTouchLockEnabled | bool | **Yes** | |
| privacyModeEnabled | bool | **Yes** | |
| currentState | string | No | "unlocked", "locked", "jammed" |
| batteryStatus | string | No | |
| isTampered | bool | No | |
| lastLockUnlockMethod | string | No | |

### Home/Away Control

| Property | Type | Writable |
|----------|------|----------|
| homeState | string | **Yes** |

### Weather

| Property | Type | Writable |
|----------|------|----------|
| currentTemperature | float (°C) | No |
| humidityPercent | int | No |

## Error Responses

| Code | Meaning |
|------|---------|
| 400 | Bad request — missing or invalid parameters |
| 401 | Unauthorized — bad/missing API key or insufficient permissions |
| 404 | Device or property not found |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "michaeljmoody",
  "slug": "starling-home-hub",
  "displayName": "Starling Home Hub (Nest/Google Home)",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770916543631,
    "commit": "https://github.com/openclaw/skills/commit/66f6b1b95d74550f6e3c21b8770fc5e34eb0bdc2"
  },
  "history": []
}
```

### scripts/starling.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Starling Home Hub Developer Connect API wrapper
# Requires: STARLING_HUB_IP and STARLING_API_KEY env vars
#
# RATE LIMITS (enforced by Nest cloud):
#   - POST /devices/{id}        : max once per second
#   - GET  /devices/{id}/snapshot: max once per 10 seconds
# Exceeding these will result in errors from the hub.

HUB_IP="${STARLING_HUB_IP:-}"
API_KEY="${STARLING_API_KEY:-}"
USE_HTTPS=true   # HTTPS by default for security
RAW_OUTPUT=false
KEY_FROM_CLI=false
CACERT=""

# Curl timeouts to prevent hanging
CURL_TIMEOUT=(--connect-timeout 5 --max-time 30)

usage() {
  cat <<'EOF'
Usage: starling.sh [options] <command> [args...]

Options:
  --ip <IP>        Hub IP (default: $STARLING_HUB_IP)
  --key <KEY>      API key (WARNING: visible in process list; prefer $STARLING_API_KEY)
  --http           Use HTTP (port 3080) instead of HTTPS (port 3443) — NOT RECOMMENDED
  --cacert <FILE>  CA certificate for hub TLS verification (disables -k)
  --raw            Output raw JSON (skip jq formatting)
  -h, --help       Show this help

Commands:
  status                              Hub status and API version
  devices                             List all devices
  device <id>                         All properties of a device
  get <id> <property>                 Get a single property
  snapshot <id> [--width N] [--output file]   Camera snapshot (JPEG, rate limit: 1/10s)
  set <id> <key=value>...             Set device properties (rate limit: 1/s per device)
  stream-start <id> <offer>           Start WebRTC stream (base64 SDP offer)
  stream-extend <id> <stream-id>      Extend stream (call every 60s)
  stream-stop <id> <stream-id>        Stop stream
EOF
  exit "${1:-0}"
}

# --- Input Validation ---
# Only allow alphanumeric, hyphens, underscores, colons, and dots in IDs/properties
validate_id() {
  local val="$1" label="${2:-ID}"
  if [[ ! "$val" =~ ^[a-zA-Z0-9._:-]+$ ]]; then
    echo "Error: Invalid ${label} — only alphanumeric, hyphens, underscores, colons, dots allowed" >&2
    exit 1
  fi
}

# --- Error Handling ---
handle_http_error() {
  local code="$1" body="$2"
  case "$code" in
    400)
      echo "Error 400: Bad request — check parameters and property names" >&2
      echo "$body" | fmt_json >&2
      ;;
    401)
      echo "Error 401: Unauthorized — verify your API key is correct and has sufficient permissions" >&2
      echo "Tip: Check key permissions in the Starling Home Hub app" >&2
      ;;
    404)
      echo "Error 404: Device or property not found — verify the device ID and property name" >&2
      echo "$body" | fmt_json >&2
      ;;
    *)
      echo "Error $code: Unexpected response from hub" >&2
      echo "$body" | fmt_json >&2
      ;;
  esac
  exit 1
}

# Parse global options
while [[ $# -gt 0 ]]; do
  case "$1" in
    --ip)    HUB_IP="$2"; shift 2 ;;
    --key)   API_KEY="$2"; KEY_FROM_CLI=true; shift 2 ;;
    --http)  USE_HTTPS=false; shift ;;
    --https) USE_HTTPS=true; shift ;;
    --cacert) CACERT="$2"; shift 2 ;;
    --raw)   RAW_OUTPUT=true; shift ;;
    -h|--help) usage 0 ;;
    -*) echo "Unknown option: $1" >&2; usage 1 ;;
    *)  break ;;
  esac
done

[[ -z "$HUB_IP" ]] && { echo "Error: Set STARLING_HUB_IP or use --ip" >&2; exit 1; }
[[ -z "$API_KEY" ]] && { echo "Error: Set STARLING_API_KEY env var" >&2; exit 1; }

if $KEY_FROM_CLI; then
  echo "WARNING: API key passed via --key is visible in process list (ps). Use STARLING_API_KEY env var instead." >&2
fi

if $USE_HTTPS; then
  BASE_URL="https://${HUB_IP}:3443/api/connect/v1"
  if [[ -n "$CACERT" ]]; then
    CURL_EXTRA=(--cacert "$CACERT")
  else
    # Starling Home Hub uses a self-signed cert; -k required on trusted local networks
    CURL_EXTRA=(-k)
  fi
else
  echo "WARNING: Using unencrypted HTTP. Local network traffic can be sniffed. Use HTTPS (default) when possible." >&2
  BASE_URL="http://${HUB_IP}:3080/api/connect/v1"
  CURL_EXTRA=()
fi

fmt_json() {
  if $RAW_OUTPUT || ! command -v jq &>/dev/null; then
    cat
  else
    jq . 2>/dev/null || cat
  fi
}

# Core HTTP functions — API key passed via env-constructed URL, never as a separate arg
# All calls have connect-timeout and max-time to prevent hanging
api_get() {
  local path="$1"; shift
  local http_code body
  body=$(curl -sfS -w '\n%{http_code}' "${CURL_TIMEOUT[@]}" ${CURL_EXTRA[@]+"${CURL_EXTRA[@]}"} "$@" "${BASE_URL}${path}?key=${API_KEY}" 2>&1) || true
  http_code=$(echo "$body" | tail -1)
  body=$(echo "$body" | sed '$d')
  if [[ "$http_code" =~ ^2 ]]; then
    echo "$body"
  else
    handle_http_error "$http_code" "$body"
  fi
}

api_get_binary() {
  local path="$1"; shift
  curl -sfS "${CURL_TIMEOUT[@]}" ${CURL_EXTRA[@]+"${CURL_EXTRA[@]}"} "$@" "${BASE_URL}${path}?key=${API_KEY}" || {
    echo "Error: Failed to fetch binary data. Verify device ID and permissions." >&2
    exit 1
  }
}

api_get_param() {
  local path="$1" params="$2"; shift 2
  local http_code body
  body=$(curl -sfS -w '\n%{http_code}' "${CURL_TIMEOUT[@]}" ${CURL_EXTRA[@]+"${CURL_EXTRA[@]}"} "$@" "${BASE_URL}${path}?key=${API_KEY}&${params}" 2>&1) || true
  http_code=$(echo "$body" | tail -1)
  body=$(echo "$body" | sed '$d')
  if [[ "$http_code" =~ ^2 ]]; then
    echo "$body"
  else
    handle_http_error "$http_code" "$body"
  fi
}

api_post() {
  local path="$1" body="$2"
  local http_code resp
  resp=$(curl -sfS -w '\n%{http_code}' "${CURL_TIMEOUT[@]}" ${CURL_EXTRA[@]+"${CURL_EXTRA[@]}"} -X POST \
    -H "Content-Type: application/json" \
    -d "$body" \
    "${BASE_URL}${path}?key=${API_KEY}" 2>&1) || true
  http_code=$(echo "$resp" | tail -1)
  resp=$(echo "$resp" | sed '$d')
  if [[ "$http_code" =~ ^2 ]]; then
    echo "$resp"
  else
    handle_http_error "$http_code" "$resp"
  fi
}

CMD="${1:-}"; shift || true

case "$CMD" in
  status)
    api_get "/status" | fmt_json
    ;;

  devices)
    api_get "/devices" | fmt_json
    ;;

  device)
    [[ -z "${1:-}" ]] && { echo "Usage: starling.sh device <id>" >&2; exit 1; }
    validate_id "$1" "device ID"
    api_get "/devices/$1" | fmt_json
    ;;

  get)
    [[ -z "${1:-}" || -z "${2:-}" ]] && { echo "Usage: starling.sh get <id> <property>" >&2; exit 1; }
    validate_id "$1" "device ID"
    validate_id "$2" "property name"
    api_get "/devices/$1/$2" | fmt_json
    ;;

  snapshot)
    # RATE LIMIT: Once per 10 seconds per camera. Nest cloud enforced.
    [[ -z "${1:-}" ]] && { echo "Usage: starling.sh snapshot <id> [--width N] [--output file]" >&2; exit 1; }
    DEV_ID="$1"; shift
    validate_id "$DEV_ID" "device ID"
    WIDTH=640
    OUTPUT=""
    while [[ $# -gt 0 ]]; do
      case "$1" in
        --width)  WIDTH="$2"; shift 2 ;;
        --output) OUTPUT="$2"; shift 2 ;;
        *) echo "Unknown snapshot option: $1" >&2; exit 1 ;;
      esac
    done
    # Validate width is numeric
    [[ ! "$WIDTH" =~ ^[0-9]+$ ]] && { echo "Error: --width must be a number (max 1280)" >&2; exit 1; }
    if [[ -n "$OUTPUT" ]]; then
      api_get_binary "/devices/${DEV_ID}/snapshot" -o "$OUTPUT" --max-time 60
      # Restrict file permissions — snapshots are sensitive
      chmod 600 "$OUTPUT" 2>/dev/null || true
      echo "Saved snapshot to $OUTPUT (permissions: owner-only)"
    else
      api_get_binary "/devices/${DEV_ID}/snapshot"
    fi
    ;;

  set)
    # RATE LIMIT: Once per second per device. Nest cloud enforced.
    [[ -z "${1:-}" ]] && { echo "Usage: starling.sh set <id> <key=value>..." >&2; exit 1; }
    DEV_ID="$1"; shift
    validate_id "$DEV_ID" "device ID"
    [[ $# -eq 0 ]] && { echo "Error: No properties specified" >&2; exit 1; }
    # Build JSON from key=value pairs
    JSON="{"
    FIRST=true
    for kv in "$@"; do
      KEY="${kv%%=*}"
      VAL="${kv#*=}"
      validate_id "$KEY" "property name"
      $FIRST || JSON+=","
      FIRST=false
      # Auto-detect type: bool, number, or string
      case "$VAL" in
        true|false)    JSON+="\"$KEY\":$VAL" ;;
        ''|*[!0-9.-]*) JSON+="\"$KEY\":\"$VAL\"" ;;
        *)             JSON+="\"$KEY\":$VAL" ;;
      esac
    done
    JSON+="}"
    api_post "/devices/${DEV_ID}" "$JSON" | fmt_json
    ;;

  stream-start)
    [[ -z "${1:-}" || -z "${2:-}" ]] && { echo "Usage: starling.sh stream-start <id> <base64-sdp-offer>" >&2; exit 1; }
    validate_id "$1" "device ID"
    api_post "/devices/$1/stream" "{\"offer\":\"$2\"}" | fmt_json
    ;;

  stream-extend)
    [[ -z "${1:-}" || -z "${2:-}" ]] && { echo "Usage: starling.sh stream-extend <id> <stream-id>" >&2; exit 1; }
    validate_id "$1" "device ID"
    validate_id "$2" "stream ID"
    api_post "/devices/$1/stream/$2/extend" "{}" | fmt_json
    ;;

  stream-stop)
    [[ -z "${1:-}" || -z "${2:-}" ]] && { echo "Usage: starling.sh stream-stop <id> <stream-id>" >&2; exit 1; }
    validate_id "$1" "device ID"
    validate_id "$2" "stream ID"
    api_post "/devices/$1/stream/$2/stop" "{}" | fmt_json
    ;;

  ""|help)
    usage 0
    ;;

  *)
    echo "Unknown command: $CMD" >&2
    usage 1
    ;;
esac
```

