---
name: nest-sdm
description: Control Nest thermostat, doorbell, and cameras via the Google Smart Device Management (SDM) API.
metadata:
  openclaw:
    emoji: "🏠"
    requires:
      bins: ["curl", "python3"]
---

# Nest SDM Skill

Control and monitor Google Nest devices via the Smart Device Management REST API.

## Setup

### Prerequisites

1. **Device Access Console** — Register at https://console.nest.google.com/device-access ($5 one-time fee)
2. **GCP Project** — Create at https://console.cloud.google.com with SDM API enabled
3. **OAuth Client** — Web application type with `https://www.google.com` as redirect URI
4. **SDM scope** — Add `https://www.googleapis.com/auth/sdm.service` to OAuth consent screen

### First-time Authorization

1. Build the authorization URL:
```
https://nestservices.google.com/partnerconnections/<PROJECT_ID>/auth?redirect_uri=https://www.google.com&access_type=offline&prompt=consent&client_id=<CLIENT_ID>&response_type=code&scope=https://www.googleapis.com/auth/sdm.service
```

2. Open in browser, sign in as the **device owner** Google account
3. Enable ALL device permissions, click Next, then Continue through consent
4. Copy the `code=` parameter from the redirect URL
5. Exchange for tokens:
```bash
curl -s -X POST https://oauth2.googleapis.com/token \
  -d "client_id=<CLIENT_ID>" \
  -d "client_secret=<CLIENT_SECRET>" \
  -d "code=<AUTH_CODE>" \
  -d "grant_type=authorization_code" \
  -d "redirect_uri=https://www.google.com"
```

6. Save tokens to the config file (see Configuration below)

### Configuration

Create `~/.openclaw/workspace/.nest-sdm-tokens.json`:
```json
{
  "client_id": "<your-client-id>",
  "client_secret": "<your-client-secret>",
  "project_id": "<device-access-project-id>",
  "refresh_token": "<your-refresh-token>",
  "token_type": "Bearer",
  "scope": "https://www.googleapis.com/auth/sdm.service"
}
```
Secure it: `chmod 600 ~/.openclaw/workspace/.nest-sdm-tokens.json`

## CLI Usage

```bash
# Alias for convenience
alias nest="<skill-dir>/nest-sdm.sh"
```

### Device Discovery
```bash
nest devices                    # List all devices (JSON)
nest structures                 # List structures/rooms
```

### Thermostat
```bash
nest thermostat                 # Current status (temp, humidity, mode, setpoints)
nest set-cool <°F>              # Set to COOL mode at temperature
nest set-heat <°F>              # Set to HEAT mode at temperature
nest set-range <low°F> <high°F> # Set HEATCOOL range
nest set-mode <MODE>            # HEAT | COOL | HEATCOOL | OFF
nest set-eco <MODE>             # MANUAL_ECO | OFF
nest fan-on [duration_seconds]  # Turn fan on (default: 900s / 15min)
nest fan-off                    # Turn fan off
```

### Doorbell & Cameras
```bash
nest doorbell                   # Doorbell info & capabilities
nest display                    # Kitchen display info
nest camera-stream <DEVICE_ID>  # Generate WebRTC live stream (returns SDP answer)
nest camera-image <EVENT_ID>    # Get event snapshot URL
```

### Raw API
```bash
nest api GET devices                              # Raw device list
nest api GET devices/<DEVICE_ID>                  # Single device
nest api POST devices/<DEVICE_ID>:executeCommand '{"command":"...","params":{...}}'
```

## Supported Devices

| Type | Traits | Control |
|------|--------|---------|
| THERMOSTAT | Temperature, Humidity, Mode, Eco, Fan, HVAC, Setpoint, Connectivity | Full read/write |
| DOORBELL | LiveStream, CameraImage, Person, Motion, Chime, EventImage, ClipPreview | Read + stream |
| DISPLAY | LiveStream, CameraImage, Person, Sound, Motion, EventImage | Read + stream |

## SDM API Commands Reference

### Thermostat Commands
| Command | Params |
|---------|--------|
| `ThermostatMode.SetMode` | `{"mode": "HEAT\|COOL\|HEATCOOL\|OFF"}` |
| `ThermostatTemperatureSetpoint.SetHeat` | `{"heatCelsius": <float>}` |
| `ThermostatTemperatureSetpoint.SetCool` | `{"coolCelsius": <float>}` |
| `ThermostatTemperatureSetpoint.SetRange` | `{"heatCelsius": <float>, "coolCelsius": <float>}` |
| `ThermostatEco.SetMode` | `{"mode": "MANUAL_ECO\|OFF"}` |
| `Fan.SetTimer` | `{"timerMode": "ON", "duration": "<seconds>s"}` |

### Camera Commands
| Command | Params |
|---------|--------|
| `CameraLiveStream.GenerateWebRtcStream` | `{"offerSdp": "<SDP offer>"}` |
| `CameraLiveStream.StopWebRtcStream` | `{"mediaSessionId": "<id>"}` |
| `CameraLiveStream.ExtendWebRtcStream` | `{"mediaSessionId": "<id>"}` |
| `CameraEventImage.GenerateImage` | `{"eventId": "<event-id>"}` |

## Pub/Sub Real-Time Events

Get instant alerts for doorbell presses, motion, person detection, and device state changes.

### CLI: `nest-events`

```bash
nest-events setup-check         # Verify Pub/Sub config is ready
nest-events create-topic        # Create GCP Pub/Sub topic
nest-events grant-permissions   # Grant SDM publisher role
nest-events create-subscription # Create pull subscription
nest-events poll                # Pull events once
nest-events listen              # Poll continuously (daemon)
```

### Setup Steps

1. **OAuth with Pub/Sub scope** — Run OAuth flow as your-email@example.com with `pubsub` + `cloud-platform` scopes. Save tokens to `.nest-pubsub-tokens.json`.
2. **Create topic** — `nest-events create-topic` (creates `projects/YOUR_GCP_PROJECT/topics/nest-sdm-events`)
3. **Grant permissions** — `nest-events grant-permissions` (adds `sdm-publisher@googlegroups.com`)
4. **Create subscription** — `nest-events create-subscription`
5. **Enable in Device Access Console** — https://console.nest.google.com/device-access → Enable Pub/Sub → Enter topic ID
6. **Trigger initial events** — `nest devices` (one-time API call)
7. **Start listener** — `nest-events listen`

### Event Types Supported

| Event | Alert |
|-------|-------|
| `DoorbellChime.Chime` | 🔔 DOORBELL — Someone rang! |
| `CameraPerson.Person` | 👤 Person detected at device |
| `CameraMotion.Motion` | 🏃 Motion at device |
| `CameraSound.Sound` | 🔊 Sound at device |
| `ThermostatHvac` status change | ❄️/🔥 HVAC now COOLING/HEATING |
| `ThermostatTemperatureSetpoint` | 🌡️ Setpoint changed |
| `Temperature` trait | 🌡️ Ambient temperature change |

### Configuration

**Environment Variables:**
| Variable | Description | Default |
|----------|-------------|---------|
| `NEST_PUBSUB_TOKENS` | Path to Pub/Sub OAuth tokens | `~/.openclaw/workspace/.nest-pubsub-tokens.json` |
| `TELEGRAM_BOT_TOKEN` | Bot token for alerts | from `~/.zshenv` |
| `TELEGRAM_CHAT_ID` | User/chat ID for alerts | from `~/.zshenv` |
| `POLL_INTERVAL` | Seconds between polls | 10 |
| `GCP_PROJECT` | GCP project ID | `YOUR_GCP_PROJECT` |
| `PUBSUB_TOPIC` | Topic name | `nest-sdm-events` |
| `PUBSUB_SUBSCRIPTION` | Subscription name | `nest-sdm-events-sub` |

### Event Logs

Raw events are logged to `data/nest-events/events-YYYY-MM-DD.jsonl`.

### Alert Dedup

Same event type won't re-alert within 60 seconds to prevent alert fatigue.

## Important Notes

- **Token expiry:** If the GCP app is in "testing" mode, refresh tokens expire in 7 days. Publish the app to avoid re-auth.
- **Temperature:** API uses Celsius internally. The CLI handles F↔C conversion.
- **Setpoint constraints:** HEATCOOL range must have at least 1.5°C (2.7°F) gap between heat and cool setpoints.
- **Camera streams:** WebRTC only (no RTSP). Requires SDP offer/answer exchange.
- **Rate limits:** 10 queries/min per device, 10 commands/min per device.
- **Events:** Use `nest-events listen` for real-time alerts. Requires Pub/Sub setup (see above).

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tag-assistant",
  "slug": "nest-sdm",
  "displayName": "Nest SDM",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771341202961,
    "commit": "https://github.com/openclaw/skills/commit/d7bea01ebeb299365cc0c7d6991305f281504392"
  },
  "history": []
}
```

### nest-events.sh

```shell
#!/bin/bash
# nest-events.sh — Nest SDM Pub/Sub Event Listener & Telegram Forwarder
# Polls Pub/Sub subscription for doorbell presses, motion, person detection,
# and other device events, then forwards alerts to Telegram.
#
# Usage:
#   nest-events.sh listen              - Poll events continuously (daemon mode)
#   nest-events.sh poll                - Poll once, print events, exit
#   nest-events.sh setup-check         - Verify Pub/Sub config is ready
#   nest-events.sh create-topic        - Create Pub/Sub topic (requires cloud-platform scope)
#   nest-events.sh create-subscription - Create pull subscription
#   nest-events.sh grant-permissions   - Grant SDM publisher role to topic
#
# Environment:
#   NEST_SDM_TOKENS   - Path to tokens file (default: ~/.openclaw/workspace/.nest-sdm-tokens.json)
#   NEST_PUBSUB_TOKENS - Path to Pub/Sub tokens file (default: ~/.openclaw/workspace/.nest-pubsub-tokens.json)
#   TELEGRAM_BOT_TOKEN - Bot token for sending alerts
#   TELEGRAM_CHAT_ID   - Chat/user ID to send alerts to
#   POLL_INTERVAL      - Seconds between polls in listen mode (default: 10)
#   GCP_PROJECT        - GCP project ID (default: YOUR_GCP_PROJECT)
#   PUBSUB_TOPIC       - Pub/Sub topic name (default: nest-sdm-events)
#   PUBSUB_SUBSCRIPTION - Subscription name (default: nest-sdm-events-sub)

set -euo pipefail

# --- Defaults ---
TOKENS_FILE="${NEST_SDM_TOKENS:-${HOME}/.openclaw/workspace/.nest-sdm-tokens.json}"
PUBSUB_TOKENS_FILE="${NEST_PUBSUB_TOKENS:-${HOME}/.openclaw/workspace/.nest-pubsub-tokens.json}"
GCP_PROJECT="${GCP_PROJECT:-YOUR_GCP_PROJECT}"
PUBSUB_TOPIC="${PUBSUB_TOPIC:-nest-sdm-events}"
PUBSUB_SUBSCRIPTION="${PUBSUB_SUBSCRIPTION:-nest-sdm-events-sub}"
POLL_INTERVAL="${POLL_INTERVAL:-10}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
LOG_DIR="${HOME}/.openclaw/workspace/data/nest-events"

mkdir -p "$LOG_DIR"

# --- Load Telegram config from env or .zshenv ---
load_telegram_config() {
  if [ -z "${TELEGRAM_BOT_TOKEN:-}" ] || [ -z "${TELEGRAM_CHAT_ID:-}" ]; then
    # Try loading from zshenv
    if [ -f "$HOME/.zshenv" ]; then
      TELEGRAM_BOT_TOKEN="${TELEGRAM_BOT_TOKEN:-$(grep -oP 'TELEGRAM_BOT_TOKEN=\K[^ ]+' "$HOME/.zshenv" 2>/dev/null | tr -d '"'"'" || true)}"
      TELEGRAM_CHAT_ID="${TELEGRAM_CHAT_ID:-$(grep -oP 'TELEGRAM_CHAT_ID=\K[^ ]+' "$HOME/.zshenv" 2>/dev/null | tr -d '"'"'" || true)}"
    fi
  fi
}

# --- Pub/Sub Auth ---
# Pub/Sub needs a separate token with cloud-platform or pubsub scope
get_pubsub_token() {
  local tokens_file="$PUBSUB_TOKENS_FILE"

  # Method 1: OAuth tokens file (if available)
  if [ -f "$tokens_file" ]; then
    local client_id client_secret refresh_token
    client_id=$(python3 -c "import json; print(json.load(open('${tokens_file}'))['client_id'])")
    client_secret=$(python3 -c "import json; print(json.load(open('${tokens_file}'))['client_secret'])")
    refresh_token=$(python3 -c "import json; print(json.load(open('${tokens_file}'))['refresh_token'])")

    local response token
    response=$(curl -s -X POST https://oauth2.googleapis.com/token \
      -d "client_id=${client_id}" \
      -d "client_secret=${client_secret}" \
      -d "refresh_token=${refresh_token}" \
      -d "grant_type=refresh_token")

    token=$(echo "$response" | python3 -c "import sys,json; print(json.load(sys.stdin).get('access_token',''))" 2>/dev/null)

    if [ -n "$token" ]; then
      echo "$token"
      return 0
    fi
    echo "Warning: OAuth token refresh failed, trying gcloud fallback..." >&2
  fi

  # Method 2: gcloud CLI fallback
  local GCLOUD="${HOME}/.local/google-cloud-sdk/bin/gcloud"
  if [ -x "$GCLOUD" ]; then
    local token
    token=$("$GCLOUD" auth print-access-token 2>/dev/null)
    if [ -n "$token" ]; then
      echo "$token"
      return 0
    fi
  fi

  echo "Error: No Pub/Sub auth available. Need OAuth tokens or gcloud CLI." >&2
  return 1
}

# --- Telegram Alert ---
send_telegram_alert() {
  local message="$1"
  local parse_mode="${2:-Markdown}"

  if [ -z "${TELEGRAM_BOT_TOKEN:-}" ] || [ -z "${TELEGRAM_CHAT_ID:-}" ]; then
    echo "[$(date)] ALERT (no Telegram): $message"
    return 0
  fi

  curl -s -X POST "https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/sendMessage" \
    -H "Content-Type: application/json" \
    -d "$(python3 -c "
import json, sys
msg = '''${message}'''
print(json.dumps({
    'chat_id': '${TELEGRAM_CHAT_ID}',
    'text': msg,
    'parse_mode': '${parse_mode}',
    'disable_notification': False
}))
")" > /dev/null 2>&1 || echo "[$(date)] Warning: Failed to send Telegram alert" >&2
}

# --- Event Parsing ---
parse_event() {
  local event_data="$1"

  # Decode base64 data field
  local decoded
  decoded=$(echo "$event_data" | python3 -c "
import sys, json, base64
try:
    msg = json.load(sys.stdin)
    data = msg.get('message', {}).get('data', '')
    if data:
        decoded = base64.b64decode(data).decode('utf-8')
        print(decoded)
    else:
        print('{}')
except Exception as e:
    print(json.dumps({'error': str(e)}))
" 2>/dev/null)

  echo "$decoded"
}

format_event_alert() {
  local event_json="$1"

  python3 -c "
import json, sys
from datetime import datetime

try:
    event = json.loads('''${event_json}''')
except:
    sys.exit(0)

# Extract key fields
event_type = ''
device_name = ''
timestamp = event.get('timestamp', '')

# Parse resource traits events
resource_update = event.get('resourceUpdate', {})
traits = resource_update.get('traits', {})
events = resource_update.get('events', {})

# Device ID
resource_name = resource_update.get('name', event.get('resourceGroup', {}).get('name', ''))
# Simplify device name
if 'AVPHwEu' in resource_name:
    device_name = 'Doorbell'
elif 'AVPHwEv' in resource_name:
    device_name = 'Thermostat'
elif 'AVPHwEt' in resource_name:
    device_name = 'Kitchen Display'
else:
    device_name = resource_name.split('/')[-1][:12] if resource_name else 'Unknown'

alerts = []

# --- Doorbell Events ---
if 'sdm.devices.events.DoorbellChime.Chime' in events:
    e = events['sdm.devices.events.DoorbellChime.Chime']
    event_id = e.get('eventId', '')
    alerts.append(('🔔 *DOORBELL*', f'Someone rang the doorbell!', event_id))

# --- Person Detection ---
if 'sdm.devices.events.CameraPerson.Person' in events:
    e = events['sdm.devices.events.CameraPerson.Person']
    event_id = e.get('eventId', '')
    alerts.append(('👤 *Person Detected*', f'Person seen at {device_name}', event_id))

# --- Motion Detection ---
if 'sdm.devices.events.CameraMotion.Motion' in events:
    e = events['sdm.devices.events.CameraMotion.Motion']
    event_id = e.get('eventId', '')
    alerts.append(('🏃 *Motion Detected*', f'Motion at {device_name}', event_id))

# --- Sound Detection ---
if 'sdm.devices.events.CameraSound.Sound' in events:
    e = events['sdm.devices.events.CameraSound.Sound']
    event_id = e.get('eventId', '')
    alerts.append(('🔊 *Sound Detected*', f'Sound at {device_name}', event_id))

# --- Thermostat Events (trait changes) ---
if 'sdm.devices.traits.ThermostatHvac' in traits:
    hvac = traits['sdm.devices.traits.ThermostatHvac']
    status = hvac.get('status', 'unknown')
    emoji = '❄️' if status == 'COOLING' else '🔥' if status == 'HEATING' else '⏹️'
    alerts.append((f'{emoji} *HVAC Status*', f'Thermostat is now {status}', ''))

if 'sdm.devices.traits.ThermostatTemperatureSetpoint' in traits:
    setpoint = traits['sdm.devices.traits.ThermostatTemperatureSetpoint']
    cool = setpoint.get('coolCelsius', '')
    heat = setpoint.get('heatCelsius', '')
    parts = []
    if cool: parts.append(f'Cool: {round(cool * 9/5 + 32)}°F')
    if heat: parts.append(f'Heat: {round(heat * 9/5 + 32)}°F')
    if parts:
        alerts.append(('🌡️ *Setpoint Changed*', ' | '.join(parts), ''))

# --- Temperature Change ---
if 'sdm.devices.traits.Temperature' in traits:
    temp = traits['sdm.devices.traits.Temperature']
    ambient_c = temp.get('ambientTemperatureCelsius', '')
    if ambient_c:
        ambient_f = round(ambient_c * 9/5 + 32, 1)
        # Only alert on significant changes (skip minor fluctuations)
        # This will be handled by dedup logic
        alerts.append(('🌡️ *Temperature*', f'Ambient: {ambient_f}°F', ''))

# Format timestamp
time_str = ''
if timestamp:
    try:
        dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
        time_str = dt.strftime('%I:%M %p')
    except:
        time_str = timestamp[:19]

# Output alerts
for title, body, event_id in alerts:
    msg = f'{title}\\n{body}'
    if time_str:
        msg += f'\\n🕐 {time_str}'
    print(msg)
    print('---EVENT_SEPARATOR---')
" 2>/dev/null
}

# --- Pub/Sub Pull ---
pull_events() {
  local token
  token=$(get_pubsub_token) || return 1

  local response
  response=$(curl -s -X POST \
    "https://pubsub.googleapis.com/v1/projects/${GCP_PROJECT}/subscriptions/${PUBSUB_SUBSCRIPTION}:pull" \
    -H "Authorization: Bearer ${token}" \
    -H "Content-Type: application/json" \
    -d '{
      "maxMessages": 20
    }' 2>/dev/null)

  # Check for errors
  local error
  error=$(echo "$response" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('error',{}).get('message',''))" 2>/dev/null)
  if [ -n "$error" ] && [ "$error" != "" ]; then
    echo "Error pulling events: $error" >&2
    return 1
  fi

  # Process each message
  local ack_ids=()
  local messages
  messages=$(echo "$response" | python3 -c "
import sys, json
d = json.load(sys.stdin)
msgs = d.get('receivedMessages', [])
for m in msgs:
    ack_id = m.get('ackId', '')
    data = json.dumps(m)
    print(f'{ack_id}|||{data}')
" 2>/dev/null)

  if [ -z "$messages" ]; then
    return 0  # No messages
  fi

  local count=0
  while IFS= read -r line; do
    local ack_id="${line%%|||*}"
    local msg_data="${line#*|||}"

    # Parse the event
    local decoded
    decoded=$(echo "$msg_data" | parse_event)

    # Format alerts
    local alerts
    alerts=$(format_event_alert "$decoded")

    # Send each alert
    if [ -n "$alerts" ]; then
      while IFS= read -r alert; do
        if [ "$alert" != "---EVENT_SEPARATOR---" ] && [ -n "$alert" ]; then
          send_telegram_alert "$alert"
          echo "[$(date)] Alert sent: $(echo "$alert" | head -1)"
          ((count++)) || true
        fi
      done <<< "$alerts"
    fi

    # Collect ack IDs
    ack_ids+=("\"$ack_id\"")

    # Log raw event
    echo "$decoded" >> "${LOG_DIR}/events-$(date +%Y-%m-%d).jsonl"
  done <<< "$messages"

  # Acknowledge messages
  if [ ${#ack_ids[@]} -gt 0 ]; then
    local ack_json
    ack_json=$(printf '%s,' "${ack_ids[@]}")
    ack_json="[${ack_json%,}]"

    curl -s -X POST \
      "https://pubsub.googleapis.com/v1/projects/${GCP_PROJECT}/subscriptions/${PUBSUB_SUBSCRIPTION}:acknowledge" \
      -H "Authorization: Bearer ${token}" \
      -H "Content-Type: application/json" \
      -d "{\"ackIds\": ${ack_json}}" > /dev/null 2>&1
  fi

  echo "[$(date)] Processed ${count} alerts from ${#ack_ids[@]} messages"
}

# --- Pub/Sub Topic Management ---
create_topic() {
  local token
  token=$(get_pubsub_token) || return 1

  echo "Creating Pub/Sub topic: projects/${GCP_PROJECT}/topics/${PUBSUB_TOPIC}"
  local response
  response=$(curl -s -X PUT \
    "https://pubsub.googleapis.com/v1/projects/${GCP_PROJECT}/topics/${PUBSUB_TOPIC}" \
    -H "Authorization: Bearer ${token}" \
    -H "Content-Type: application/json" \
    -d '{}' 2>/dev/null)

  echo "$response" | python3 -c "
import sys, json
d = json.load(sys.stdin)
if 'error' in d:
    code = d['error'].get('code', '')
    msg = d['error'].get('message', '')
    if code == 409:
        print(f'Topic already exists ✅')
    else:
        print(f'Error ({code}): {msg}')
else:
    print(f'Topic created: {d.get(\"name\", \"\")} ✅')
" 2>/dev/null
}

create_subscription() {
  local token
  token=$(get_pubsub_token) || return 1

  echo "Creating subscription: projects/${GCP_PROJECT}/subscriptions/${PUBSUB_SUBSCRIPTION}"
  local response
  response=$(curl -s -X PUT \
    "https://pubsub.googleapis.com/v1/projects/${GCP_PROJECT}/subscriptions/${PUBSUB_SUBSCRIPTION}" \
    -H "Authorization: Bearer ${token}" \
    -H "Content-Type: application/json" \
    -d "{
      \"topic\": \"projects/${GCP_PROJECT}/topics/${PUBSUB_TOPIC}\",
      \"ackDeadlineSeconds\": 60,
      \"messageRetentionDuration\": \"86400s\",
      \"expirationPolicy\": {
        \"ttl\": \"2678400s\"
      }
    }" 2>/dev/null)

  echo "$response" | python3 -c "
import sys, json
d = json.load(sys.stdin)
if 'error' in d:
    code = d['error'].get('code', '')
    msg = d['error'].get('message', '')
    if code == 409:
        print(f'Subscription already exists ✅')
    else:
        print(f'Error ({code}): {msg}')
else:
    print(f'Subscription created: {d.get(\"name\", \"\")} ✅')
" 2>/dev/null
}

grant_permissions() {
  local token
  token=$(get_pubsub_token) || return 1

  echo "Granting SDM publisher permissions to topic..."
  local topic_path="projects/${GCP_PROJECT}/topics/${PUBSUB_TOPIC}"

  # Get current IAM policy
  local policy
  policy=$(curl -s -X GET \
    "https://pubsub.googleapis.com/v1/${topic_path}:getIamPolicy" \
    -H "Authorization: Bearer ${token}" 2>/dev/null)

  # Add the SDM publisher binding
  local new_policy
  new_policy=$(echo "$policy" | python3 -c "
import sys, json
policy = json.load(sys.stdin)
if 'error' in policy:
    print(json.dumps(policy))
    sys.exit(0)

bindings = policy.get('bindings', [])
# Check if already exists
for b in bindings:
    if b.get('role') == 'roles/pubsub.publisher':
        if 'group:sdm-publisher@googlegroups.com' in b.get('members', []):
            print(json.dumps({'already_set': True}))
            sys.exit(0)
        b['members'].append('group:sdm-publisher@googlegroups.com')
        policy['bindings'] = bindings
        print(json.dumps({'policy': policy}))
        sys.exit(0)

# Add new binding
bindings.append({
    'role': 'roles/pubsub.publisher',
    'members': ['group:sdm-publisher@googlegroups.com']
})
policy['bindings'] = bindings
print(json.dumps({'policy': policy}))
" 2>/dev/null)

  # Check if already set
  local already_set
  already_set=$(echo "$new_policy" | python3 -c "import sys,json; print(json.load(sys.stdin).get('already_set', False))" 2>/dev/null)
  if [ "$already_set" = "True" ]; then
    echo "SDM publisher already has access ✅"
    return 0
  fi

  # Set the new policy
  local set_policy
  set_policy=$(echo "$new_policy" | python3 -c "import sys,json; print(json.dumps(json.load(sys.stdin).get('policy', {})))" 2>/dev/null)

  local result
  result=$(curl -s -X POST \
    "https://pubsub.googleapis.com/v1/${topic_path}:setIamPolicy" \
    -H "Authorization: Bearer ${token}" \
    -H "Content-Type: application/json" \
    -d "{\"policy\": ${set_policy}}" 2>/dev/null)

  echo "$result" | python3 -c "
import sys, json
d = json.load(sys.stdin)
if 'error' in d:
    print(f'Error: {d[\"error\"].get(\"message\", \"\")}')
else:
    print('SDM publisher permissions granted ✅')
" 2>/dev/null
}

setup_check() {
  echo "=== Nest SDM Pub/Sub Setup Check ==="
  echo ""

  # Check tokens
  echo -n "1. Pub/Sub auth: "
  if [ -f "$PUBSUB_TOKENS_FILE" ]; then
    echo "✅ OAuth tokens at $PUBSUB_TOKENS_FILE"
  else
    local GCLOUD="${HOME}/.local/google-cloud-sdk/bin/gcloud"
    if [ -x "$GCLOUD" ] && "$GCLOUD" auth print-access-token &>/dev/null; then
      local gcloud_account
      gcloud_account=$("$GCLOUD" config get-value account 2>/dev/null)
      echo "✅ Using gcloud CLI fallback (${gcloud_account})"
    else
      echo "❌ No auth available. Need OAuth tokens or gcloud CLI."
      echo "   OAuth URL (use your-email@example.com):"
      local client_id
      client_id=$(python3 -c "import json; print(json.load(open('${TOKENS_FILE}'))['client_id'])" 2>/dev/null || echo "UNKNOWN")
      echo "   https://accounts.google.com/o/oauth2/v2/auth?client_id=${client_id}&redirect_uri=https://www.google.com&response_type=code&scope=https://www.googleapis.com/auth/pubsub%20https://www.googleapis.com/auth/cloud-platform&access_type=offline&prompt=consent"
    fi
  fi

  echo -n "2. Telegram config: "
  load_telegram_config
  if [ -n "${TELEGRAM_BOT_TOKEN:-}" ] && [ -n "${TELEGRAM_CHAT_ID:-}" ]; then
    echo "✅ Bot token and chat ID set"
  else
    echo "❌ Missing TELEGRAM_BOT_TOKEN or TELEGRAM_CHAT_ID"
  fi

  echo -n "3. GCP Project: "
  echo "$GCP_PROJECT"

  echo -n "4. Topic: "
  echo "projects/${GCP_PROJECT}/topics/${PUBSUB_TOPIC}"

  echo -n "5. Subscription: "
  echo "projects/${GCP_PROJECT}/subscriptions/${PUBSUB_SUBSCRIPTION}"

  echo ""
  echo "=== Setup Steps ==="
  echo "1. Run OAuth flow (browser, as your-email@example.com) → save tokens"
  echo "2. nest-events.sh create-topic"
  echo "3. nest-events.sh grant-permissions"
  echo "4. nest-events.sh create-subscription"
  echo "5. Enable events in Device Access Console (https://console.nest.google.com/device-access)"
  echo "   → Select project → Enable Pub/Sub → Enter topic: projects/${GCP_PROJECT}/topics/${PUBSUB_TOPIC}"
  echo "6. Trigger device list API call to initiate events"
  echo "7. nest-events.sh listen"
}

# --- Dedup (prevent alert fatigue) ---
DEDUP_FILE="${LOG_DIR}/.dedup-cache"
should_alert() {
  local event_key="$1"
  local now
  now=$(date +%s)
  local cooldown=60  # Don't re-alert same event type within 60s

  if [ -f "$DEDUP_FILE" ]; then
    local last_time
    last_time=$(grep "^${event_key}|" "$DEDUP_FILE" 2>/dev/null | tail -1 | cut -d'|' -f2)
    if [ -n "$last_time" ]; then
      local diff=$((now - last_time))
      if [ "$diff" -lt "$cooldown" ]; then
        return 1  # Skip
      fi
    fi
  fi

  echo "${event_key}|${now}" >> "$DEDUP_FILE"
  # Prune old entries (keep last 100)
  if [ -f "$DEDUP_FILE" ] && [ "$(wc -l < "$DEDUP_FILE")" -gt 100 ]; then
    tail -50 "$DEDUP_FILE" > "${DEDUP_FILE}.tmp"
    mv "${DEDUP_FILE}.tmp" "$DEDUP_FILE"
  fi

  return 0
}

# --- Listen Mode (Daemon) ---
listen_loop() {
  load_telegram_config
  echo "[$(date)] Nest SDM Event Listener started"
  echo "[$(date)] Polling every ${POLL_INTERVAL}s"
  echo "[$(date)] GCP Project: ${GCP_PROJECT}"
  echo "[$(date)] Subscription: ${PUBSUB_SUBSCRIPTION}"
  echo ""

  while true; do
    pull_events 2>&1 || echo "[$(date)] Pull failed, retrying in ${POLL_INTERVAL}s..."
    sleep "$POLL_INTERVAL"
  done
}

# --- Main ---
case "${1:-help}" in
  listen)
    listen_loop
    ;;
  poll)
    load_telegram_config
    pull_events
    ;;
  setup-check|check|status)
    setup_check
    ;;
  create-topic)
    create_topic
    ;;
  create-subscription|create-sub)
    create_subscription
    ;;
  grant-permissions|grant)
    grant_permissions
    ;;
  help|--help|-h)
    echo "Nest SDM Pub/Sub Event Listener"
    echo ""
    echo "Usage: $(basename "$0") <command>"
    echo ""
    echo "Commands:"
    echo "  listen              Poll events continuously (daemon mode)"
    echo "  poll                Poll once, print events, exit"
    echo "  setup-check         Verify Pub/Sub config is ready"
    echo "  create-topic        Create Pub/Sub topic"
    echo "  create-subscription Create pull subscription"
    echo "  grant-permissions   Grant SDM publisher role to topic"
    echo ""
    echo "Environment:"
    echo "  NEST_PUBSUB_TOKENS  Path to Pub/Sub OAuth tokens"
    echo "  TELEGRAM_BOT_TOKEN  Telegram bot token for alerts"
    echo "  TELEGRAM_CHAT_ID    Chat ID to send alerts to"
    echo "  POLL_INTERVAL       Seconds between polls (default: 10)"
    echo "  GCP_PROJECT         GCP project ID (default: YOUR_GCP_PROJECT)"
    ;;
  *)
    echo "Unknown command: $1. Use --help for usage." >&2
    exit 1
    ;;
esac
```

### nest-sdm.sh

```shell
#!/bin/bash
# nest-sdm.sh — Nest Smart Device Management CLI
# Controls thermostat, doorbell, and cameras via Google SDM REST API.
#
# Usage:
#   nest-sdm.sh devices                   - List all devices (JSON)
#   nest-sdm.sh structures                - List structures/rooms
#   nest-sdm.sh thermostat                - Thermostat status (human-readable)
#   nest-sdm.sh set-cool <°F>             - Set COOL mode at temp
#   nest-sdm.sh set-heat <°F>             - Set HEAT mode at temp
#   nest-sdm.sh set-range <low°F> <hi°F>  - Set HEATCOOL range
#   nest-sdm.sh set-mode <MODE>           - Set mode (HEAT|COOL|HEATCOOL|OFF)
#   nest-sdm.sh set-eco <MODE>            - Set eco mode (MANUAL_ECO|OFF)
#   nest-sdm.sh fan-on [seconds]          - Turn fan on (default 900s)
#   nest-sdm.sh fan-off                   - Turn fan off
#   nest-sdm.sh doorbell                  - Doorbell info
#   nest-sdm.sh display                   - Kitchen display info
#   nest-sdm.sh api <METHOD> <path> [body] - Raw API call

set -euo pipefail

# --- Config ---
TOKENS_FILE="${NEST_SDM_TOKENS:-${HOME}/.openclaw/workspace/.nest-sdm-tokens.json}"

if [ ! -f "$TOKENS_FILE" ]; then
  echo "Error: Token file not found at $TOKENS_FILE" >&2
  echo "Run the authorization flow first. See SKILL.md for setup." >&2
  exit 1
fi

PROJECT_ID=$(python3 -c "import json; print(json.load(open('${TOKENS_FILE}'))['project_id'])")
CLIENT_ID=$(python3 -c "import json; print(json.load(open('${TOKENS_FILE}'))['client_id'])")
CLIENT_SECRET=$(python3 -c "import json; print(json.load(open('${TOKENS_FILE}'))['client_secret'])")
REFRESH_TOKEN=$(python3 -c "import json; print(json.load(open('${TOKENS_FILE}'))['refresh_token'])")

# --- Auth ---
get_token() {
  local response
  response=$(curl -s -X POST https://oauth2.googleapis.com/token \
    -d "client_id=${CLIENT_ID}" \
    -d "client_secret=${CLIENT_SECRET}" \
    -d "refresh_token=${REFRESH_TOKEN}" \
    -d "grant_type=refresh_token")

  local token
  token=$(echo "$response" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('access_token',''))" 2>/dev/null)

  if [ -z "$token" ]; then
    echo "Error: Failed to get access token. Response:" >&2
    echo "$response" >&2
    echo "" >&2
    echo "The refresh token may have expired (7-day limit in testing mode)." >&2
    echo "Re-run the authorization flow. See SKILL.md." >&2
    exit 1
  fi
  echo "$token"
}

ACCESS_TOKEN=$(get_token)
BASE_URL="https://smartdevicemanagement.googleapis.com/v1/enterprises/${PROJECT_ID}"

# --- API helpers ---
api_get() {
  curl -s -X GET "${BASE_URL}/$1" \
    -H "Authorization: Bearer ${ACCESS_TOKEN}" \
    -H "Content-Type: application/json"
}

api_post() {
  curl -s -X POST "${BASE_URL}/$1" \
    -H "Authorization: Bearer ${ACCESS_TOKEN}" \
    -H "Content-Type: application/json" \
    -d "$2"
}

# --- Temperature conversion ---
f_to_c() { python3 -c "print(round(($1 - 32) * 5/9, 1))"; }
c_to_f() { python3 -c "print(round($1 * 9/5 + 32, 1))"; }

# --- Device ID resolution ---
# Auto-discover device IDs by type, optionally filtered by --name
# Usage: get_device_id <TYPE> [name_filter]
# name_filter matches against customName or room displayName (case-insensitive, substring)
get_device_id() {
  local dtype="$1"
  local name_filter="${2:-}"
  api_get "devices" | python3 -c "
import sys, json
devices = json.load(sys.stdin).get('devices', [])
name_filter = '''${name_filter}'''.strip().lower()
matches = []
for d in devices:
    if d['type'] == 'sdm.devices.types.${dtype}':
        matches.append(d)

if not matches:
    print(f'Error: No ${dtype} device found.', file=sys.stderr)
    sys.exit(1)

if name_filter:
    filtered = []
    for d in matches:
        custom = d.get('traits', {}).get('sdm.devices.traits.Info', {}).get('customName', '').lower()
        room = (d.get('parentRelations', [{}])[0].get('displayName', '') or '').lower()
        if name_filter in custom or name_filter in room:
            filtered.append(d)
    if not filtered:
        avail = []
        for d in matches:
            custom = d.get('traits', {}).get('sdm.devices.traits.Info', {}).get('customName', '')
            room = d.get('parentRelations', [{}])[0].get('displayName', '')
            label = custom or room or '(unnamed)'
            avail.append(label)
        print(f'Error: No ${dtype} matching \"{name_filter}\". Available: {\", \".join(avail)}', file=sys.stderr)
        sys.exit(1)
    matches = filtered

print(matches[0]['name'].split('/')[-1])
"
}

# --- Argument parsing ---
# Extract --name value from arguments, return remaining args
# Sets global DEVICE_NAME variable
DEVICE_NAME=""

parse_name_flag() {
  DEVICE_NAME=""
  local new_args=()
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --name)
        DEVICE_NAME="${2:?Error: --name requires a value}"
        shift 2
        ;;
      --name=*)
        DEVICE_NAME="${1#--name=}"
        shift
        ;;
      *)
        new_args+=("$1")
        shift
        ;;
    esac
  done
  # Return remaining args via global
  REMAINING_ARGS=("${new_args[@]+"${new_args[@]}"}")
}

# --- Commands ---

cmd_devices() {
  api_get "devices" | python3 -c "
import sys, json
devices = json.load(sys.stdin).get('devices', [])
for d in devices:
    dtype = d['type'].split('.')[-1]
    name = d.get('traits', {}).get('sdm.devices.traits.Info', {}).get('customName', '')
    room = d.get('parentRelations', [{}])[0].get('displayName', 'Unknown')
    dev_id = d['name'].split('/')[-1]
    status = d.get('traits', {}).get('sdm.devices.traits.Connectivity', {}).get('status', '?')
    print(f'{dtype:<12} | {room:<15} | {name or \"(unnamed)\":<20} | {status}')
    print(f'             ID: {dev_id[:30]}...')
    print()
"
}

cmd_structures() {
  local data
  data=$(api_get "structures")
  python3 -c "
import json, sys

data = json.loads('''$(echo "$data" | sed "s/'/\\\\'/g")''')
structs = data.get('structures', [])
if not structs:
    print('No structures found.')
    sys.exit(0)

for s in structs:
    sid = s['name'].split('/')[-1]
    info = s.get('traits', {}).get('sdm.structures.traits.Info', {})
    name = info.get('customName', 'Home')
    print(f'=== {name} ===')
    print(f'  ID: {sid[:30]}...')

    rooms = s.get('traits', {}).get('sdm.structures.traits.RoomInfo', {})
    if rooms:
        print(f'  Rooms:')
        for r in rooms:
            print(f'    - {r}')
    print()
"
  # Also show devices grouped by room
  echo "Devices:"
  api_get "devices" | python3 -c "
import json, sys
from collections import defaultdict

devices = json.load(sys.stdin).get('devices', [])
rooms = defaultdict(list)
for d in devices:
    dtype = d['type'].split('.')[-1]
    room = d.get('parentRelations', [{}])[0].get('displayName', 'Unknown')
    name = d.get('traits', {}).get('sdm.devices.traits.Info', {}).get('customName', '')
    conn = d.get('traits', {}).get('sdm.devices.traits.Connectivity', {}).get('status', '?')
    rooms[room].append(f'{dtype}: {name or \"(unnamed)\"} [{conn}]')

for room, devs in sorted(rooms.items()):
    print(f'  {room}:')
    for dev in devs:
        print(f'    - {dev}')
"
}

cmd_auth_status() {
  if [ ! -f "$TOKENS_FILE" ]; then
    echo "Error: Token file not found." >&2
    exit 1
  fi

  python3 -c "
import json, os, time
from datetime import datetime, timedelta

f = '${TOKENS_FILE}'
mtime = os.path.getmtime(f)
with open(f) as fh:
    data = json.load(fh)

now = time.time()
age_s = now - mtime
age_days = age_s / 86400

# Refresh tokens expire after 7 days in testing mode
expiry_days = 7
remaining_s = (expiry_days * 86400) - age_s
remaining_days = remaining_s / 86400

last_modified = datetime.fromtimestamp(mtime).strftime('%Y-%m-%d %H:%M:%S')
expires_at = datetime.fromtimestamp(mtime + expiry_days * 86400).strftime('%Y-%m-%d %H:%M:%S')

print('=== Nest SDM Auth Status ===')
print(f'Token file:    {f}')
print(f'Last modified: {last_modified}')
print(f'Token age:     {age_days:.1f} days')
print(f'Expires:       {expires_at} (7-day testing mode)')
print()

if remaining_s <= 0:
    print('⛔ TOKEN EXPIRED — re-auth required!')
    print('   Run the authorization flow. See SKILL.md.')
elif remaining_days <= 1:
    print(f'🔴 CRITICAL: Token expires in {remaining_days:.1f} days ({int(remaining_s/3600)}h)')
    print('   Re-auth soon to avoid disruption.')
elif remaining_days <= 3:
    print(f'🟡 WARNING: Token expires in {remaining_days:.1f} days')
    print('   Consider re-authing proactively.')
else:
    print(f'🟢 OK: {remaining_days:.1f} days remaining')

print()
print(f'Project ID:    {data.get(\"project_id\", \"?\")[:30]}...')
print(f'Client ID:     {data.get(\"client_id\", \"?\")[:30]}...')
print(f'Has refresh:   {\"yes\" if data.get(\"refresh_token\") else \"NO\"}')
"
}

cmd_thermostat() {
  local dev_id
  dev_id=$(get_device_id "THERMOSTAT" "$DEVICE_NAME")
  local data
  data=$(api_get "devices/${dev_id}")

  python3 -c "
import json, sys

d = json.loads('''$(echo "$data" | sed "s/'/\\\\'/g")''')
t = d['traits']

temp_c = t['sdm.devices.traits.Temperature']['ambientTemperatureCelsius']
temp_f = round(temp_c * 9/5 + 32, 1)
humidity = t['sdm.devices.traits.Humidity']['ambientHumidityPercent']
mode = t['sdm.devices.traits.ThermostatMode']['mode']
hvac = t['sdm.devices.traits.ThermostatHvac']['status']
status = t['sdm.devices.traits.Connectivity']['status']
eco = t['sdm.devices.traits.ThermostatEco']['mode']
fan_mode = t['sdm.devices.traits.Fan']['timerMode']
fan_timeout = t['sdm.devices.traits.Fan'].get('timerTimeout', '')
room = d.get('parentRelations', [{}])[0].get('displayName', 'Unknown')

sp = t.get('sdm.devices.traits.ThermostatTemperatureSetpoint', {})
setpoint = ''
if mode == 'COOL' and 'coolCelsius' in sp:
    sf = round(sp['coolCelsius'] * 9/5 + 32, 1)
    setpoint = f'Cool to {sf}°F'
elif mode == 'HEAT' and 'heatCelsius' in sp:
    sf = round(sp['heatCelsius'] * 9/5 + 32, 1)
    setpoint = f'Heat to {sf}°F'
elif mode == 'HEATCOOL':
    lo = round(sp.get('heatCelsius', 0) * 9/5 + 32, 1)
    hi = round(sp.get('coolCelsius', 0) * 9/5 + 32, 1)
    setpoint = f'Range {lo}°F – {hi}°F'

print(f'=== Nest Thermostat ({room}) ===')
print(f'Status:      {status}')
print(f'Temperature: {temp_f}°F ({temp_c}°C)')
print(f'Humidity:    {humidity}%')
print(f'Mode:        {mode}')
print(f'HVAC:        {hvac}')
print(f'Eco:         {eco}')

# Fan with timer remaining
if fan_mode == 'ON' and fan_timeout:
    from datetime import datetime, timezone
    try:
        exp = datetime.fromisoformat(fan_timeout.replace('Z', '+00:00'))
        now = datetime.now(timezone.utc)
        remaining = (exp - now).total_seconds()
        if remaining > 0:
            mins = int(remaining // 60)
            secs = int(remaining % 60)
            print(f'Fan:         ON ({mins}m {secs}s remaining)')
        else:
            print(f'Fan:         ON (timer expired)')
    except:
        print(f'Fan:         {fan_mode}')
else:
    print(f'Fan:         {fan_mode}')
if setpoint:
    print(f'Setpoint:    {setpoint}')
"
}

cmd_set_cool() {
  local temp_f="$1"
  local temp_c
  temp_c=$(f_to_c "$temp_f")
  local dev_id
  dev_id=$(get_device_id "THERMOSTAT" "$DEVICE_NAME")

  api_post "devices/${dev_id}:executeCommand" \
    "{\"command\":\"sdm.devices.commands.ThermostatMode.SetMode\",\"params\":{\"mode\":\"COOL\"}}" > /dev/null

  api_post "devices/${dev_id}:executeCommand" \
    "{\"command\":\"sdm.devices.commands.ThermostatTemperatureSetpoint.SetCool\",\"params\":{\"coolCelsius\":${temp_c}}}" > /dev/null

  echo "✅ Thermostat set to COOL at ${temp_f}°F (${temp_c}°C)"
}

cmd_set_heat() {
  local temp_f="$1"
  local temp_c
  temp_c=$(f_to_c "$temp_f")
  local dev_id
  dev_id=$(get_device_id "THERMOSTAT" "$DEVICE_NAME")

  api_post "devices/${dev_id}:executeCommand" \
    "{\"command\":\"sdm.devices.commands.ThermostatMode.SetMode\",\"params\":{\"mode\":\"HEAT\"}}" > /dev/null

  api_post "devices/${dev_id}:executeCommand" \
    "{\"command\":\"sdm.devices.commands.ThermostatTemperatureSetpoint.SetHeat\",\"params\":{\"heatCelsius\":${temp_c}}}" > /dev/null

  echo "✅ Thermostat set to HEAT at ${temp_f}°F (${temp_c}°C)"
}

cmd_set_range() {
  local lo_f="$1" hi_f="$2"
  local lo_c hi_c
  lo_c=$(f_to_c "$lo_f")
  hi_c=$(f_to_c "$hi_f")
  local dev_id
  dev_id=$(get_device_id "THERMOSTAT" "$DEVICE_NAME")

  api_post "devices/${dev_id}:executeCommand" \
    "{\"command\":\"sdm.devices.commands.ThermostatMode.SetMode\",\"params\":{\"mode\":\"HEATCOOL\"}}" > /dev/null

  api_post "devices/${dev_id}:executeCommand" \
    "{\"command\":\"sdm.devices.commands.ThermostatTemperatureSetpoint.SetRange\",\"params\":{\"heatCelsius\":${lo_c},\"coolCelsius\":${hi_c}}}" > /dev/null

  echo "✅ Thermostat set to HEATCOOL range: ${lo_f}°F – ${hi_f}°F"
}

cmd_set_mode() {
  local mode="$1"
  local dev_id
  dev_id=$(get_device_id "THERMOSTAT" "$DEVICE_NAME")

  api_post "devices/${dev_id}:executeCommand" \
    "{\"command\":\"sdm.devices.commands.ThermostatMode.SetMode\",\"params\":{\"mode\":\"${mode}\"}}" > /dev/null

  echo "✅ Thermostat mode set to ${mode}"
}

cmd_set_eco() {
  local mode="$1"
  local dev_id
  dev_id=$(get_device_id "THERMOSTAT" "$DEVICE_NAME")

  api_post "devices/${dev_id}:executeCommand" \
    "{\"command\":\"sdm.devices.commands.ThermostatEco.SetMode\",\"params\":{\"mode\":\"${mode}\"}}" > /dev/null

  echo "✅ Eco mode set to ${mode}"
}

cmd_fan_on() {
  local duration="${1:-900}"
  local dev_id
  dev_id=$(get_device_id "THERMOSTAT" "$DEVICE_NAME")

  api_post "devices/${dev_id}:executeCommand" \
    "{\"command\":\"sdm.devices.commands.Fan.SetTimer\",\"params\":{\"timerMode\":\"ON\",\"duration\":\"${duration}s\"}}" > /dev/null

  echo "✅ Fan ON for ${duration}s ($(python3 -c "print(${duration}//60)")min)"
}

cmd_fan_off() {
  local dev_id
  dev_id=$(get_device_id "THERMOSTAT" "$DEVICE_NAME")

  api_post "devices/${dev_id}:executeCommand" \
    "{\"command\":\"sdm.devices.commands.Fan.SetTimer\",\"params\":{\"timerMode\":\"OFF\"}}" > /dev/null

  echo "✅ Fan OFF"
}

cmd_camera_info() {
  local dtype="$1" label="$2"
  local dev_id
  dev_id=$(get_device_id "$dtype" "$DEVICE_NAME")
  local data
  data=$(api_get "devices/${dev_id}")

  python3 -c "
import json

d = json.loads('''$(echo "$data" | sed "s/'/\\\\'/g")''')
t = d['traits']
name = t.get('sdm.devices.traits.Info', {}).get('customName', '${label}')
room = d.get('parentRelations', [{}])[0].get('displayName', 'Unknown')

print(f'=== Nest ${label} ({name}) — {room} ===')

ls = t.get('sdm.devices.traits.CameraLiveStream', {})
if ls:
    print(f'Video:      {ls.get(\"videoCodecs\", [])}')
    print(f'Audio:      {ls.get(\"audioCodecs\", [])}')
    print(f'Protocol:   {ls.get(\"supportedProtocols\", [])}')

img = t.get('sdm.devices.traits.CameraImage', {}).get('maxImageResolution', {})
if img:
    print(f'Resolution: {img.get(\"width\",\"?\")}x{img.get(\"height\",\"?\")}')

traits = [k.split('.')[-1] for k in t.keys() if 'Info' not in k]
print(f'Traits:     {\", \".join(traits)}')
"
}

cmd_camera_stream() {
  local dtype="$1" label="$2"
  local dev_id
  dev_id=$(get_device_id "$dtype" "$DEVICE_NAME")

  # Check supported protocols
  local data
  data=$(api_get "devices/${dev_id}")
  local protocols
  protocols=$(echo "$data" | python3 -c "
import json, sys
d = json.load(sys.stdin)
ls = d.get('traits', {}).get('sdm.devices.traits.CameraLiveStream', {})
protos = ls.get('supportedProtocols', [])
print(','.join(protos))
")

  if echo "$protocols" | grep -q "RTSP"; then
    echo "Generating RTSP stream for ${label}..."
    local result
    result=$(api_post "devices/${dev_id}:executeCommand" \
      '{"command":"sdm.devices.commands.CameraLiveStream.GenerateRtspStream","params":{}}')
    python3 -c "
import json
r = json.loads('''$(echo "$result" | sed "s/'/\\\\'/g")''')
res = r.get('results', {})
print('=== RTSP Live Stream ===')
urls = res.get('streamUrls', {})
for k,v in urls.items():
    print(f'{k}: {v}')
print(f'Token:   {res.get(\"streamToken\", \"?\")[:40]}...')
print(f'Expires: {res.get(\"expiresAt\", \"?\")}')
print()
print('Play with: ffplay \"<rtspUrl>\"')
print('Note: Stream expires in 5 minutes. Use extend-stream to renew.')
"
  elif echo "$protocols" | grep -q "WEB_RTC"; then
    echo "Device supports WebRTC only (not RTSP)."
    echo ""
    echo "WebRTC requires an SDP offer/answer exchange."
    echo "Use: nest api POST devices/${dev_id}:executeCommand"
    echo "  with command: sdm.devices.commands.CameraLiveStream.GenerateWebRtcStream"
    echo "  and params: {\"offerSdp\": \"<your SDP offer>\"}"
    echo ""
    echo "Tip: Use a WebRTC client to generate the SDP offer."
  else
    echo "Error: Device does not support live streaming." >&2
    exit 1
  fi
}

cmd_extend_stream() {
  local dtype="$1" token="$2"
  local dev_id
  dev_id=$(get_device_id "$dtype" "$DEVICE_NAME")

  local result
  result=$(api_post "devices/${dev_id}:executeCommand" \
    "{\"command\":\"sdm.devices.commands.CameraLiveStream.ExtendRtspStream\",\"params\":{\"streamExtensionToken\":\"${token}\"}}")

  python3 -c "
import json
r = json.loads('''$(echo "$result" | sed "s/'/\\\\'/g")''')
res = r.get('results', {})
urls = res.get('streamUrls', {})
print('=== Stream Extended ===')
for k,v in urls.items():
    print(f'{k}: {v}')
print(f'New token: {res.get(\"streamExtensionToken\", \"?\")[:40]}...')
print(f'Expires:   {res.get(\"expiresAt\", \"?\")}')
"
}

cmd_stop_stream() {
  local dtype="$1" token="$2"
  local dev_id
  dev_id=$(get_device_id "$dtype" "$DEVICE_NAME")

  api_post "devices/${dev_id}:executeCommand" \
    "{\"command\":\"sdm.devices.commands.CameraLiveStream.StopRtspStream\",\"params\":{\"streamExtensionToken\":\"${token}\"}}" > /dev/null

  echo "✅ Stream stopped."
}

cmd_event_image() {
  local dtype="$1" event_id="$2" output="${3:-/tmp/nest-event.jpg}"
  local dev_id
  dev_id=$(get_device_id "$dtype" "$DEVICE_NAME")

  local result
  result=$(api_post "devices/${dev_id}:executeCommand" \
    "{\"command\":\"sdm.devices.commands.CameraEventImage.GenerateImage\",\"params\":{\"eventId\":\"${event_id}\"}}")

  python3 -c "
import json
r = json.loads('''$(echo "$result" | sed "s/'/\\\\'/g")''')
res = r.get('results', {})
url = res.get('url', '')
token = res.get('token', '')
if url:
    print(f'Image URL: {url}')
    print(f'Token:     {token[:40]}...')
    print(f'Download:  curl -o ${output} -H \"Authorization: Basic {token}\" \"{url}\"')
else:
    err = r.get('error', {})
    print(f'Error: {err.get(\"message\", \"Unknown error\")}')
    print('Note: Event images are only available for ~30s after the event.')
"
}

cmd_api() {
  local method="$1" path="$2" body="${3:-}"
  if [ "$method" = "GET" ]; then
    api_get "$path" | python3 -m json.tool
  elif [ "$method" = "POST" ]; then
    api_post "$path" "$body" | python3 -m json.tool
  else
    echo "Error: Unsupported method $method (use GET or POST)" >&2
    exit 1
  fi
}

# --- Main ---
# Parse --name flag from all args first
parse_name_flag "$@"
set -- "${REMAINING_ARGS[@]+"${REMAINING_ARGS[@]}"}"

case "${1:-help}" in
  devices)        cmd_devices ;;
  structures)     cmd_structures ;;
  thermostat)     cmd_thermostat ;;
  set-cool)       cmd_set_cool "${2:?Usage: nest set-cool <°F>}" ;;
  set-heat)       cmd_set_heat "${2:?Usage: nest set-heat <°F>}" ;;
  set-range)      cmd_set_range "${2:?Usage: nest set-range <low°F> <high°F>}" "${3:?Missing high temp}" ;;
  set-mode)       cmd_set_mode "${2:?Usage: nest set-mode <HEAT|COOL|HEATCOOL|OFF>}" ;;
  set-eco)        cmd_set_eco "${2:?Usage: nest set-eco <MANUAL_ECO|OFF>}" ;;
  fan-on)         cmd_fan_on "${2:-900}" ;;
  fan-off)        cmd_fan_off ;;
  doorbell)       cmd_camera_info "DOORBELL" "Doorbell" ;;
  display)        cmd_camera_info "DISPLAY" "Display" ;;
  stream-doorbell)  cmd_camera_stream "DOORBELL" "Doorbell" ;;
  stream-display)   cmd_camera_stream "DISPLAY" "Display" ;;
  extend-stream)  cmd_extend_stream "${2:?Device type}" "${3:?Stream extension token}" ;;
  stop-stream)    cmd_stop_stream "${2:?Device type}" "${3:?Stream extension token}" ;;
  event-image)    cmd_event_image "${2:?Device type (DOORBELL|DISPLAY)}" "${3:?Event ID}" "${4:-/tmp/nest-event.jpg}" ;;
  auth-status)    cmd_auth_status ;;
  api)            cmd_api "${2:?Method}" "${3:?Path}" "${4:-}" ;;
  help|*)
    cat <<'EOF'
Nest SDM CLI — Control Nest devices via Google SDM API

USAGE:
  nest <command> [args] [--name <filter>]

OPTIONS:
  --name <filter>            Target device by name or room (case-insensitive, substring match)
                             Without --name, defaults to first device of that type

THERMOSTAT:
  thermostat                 Current thermostat status (with fan timer)
  set-cool <°F>              Set COOL mode at temperature
  set-heat <°F>              Set HEAT mode at temperature
  set-range <lo°F> <hi°F>    Set HEATCOOL range
  set-mode <MODE>            HEAT | COOL | HEATCOOL | OFF
  set-eco <MODE>             MANUAL_ECO | OFF
  fan-on [seconds]           Fan on (default: 900s / 15min)
  fan-off                    Fan off

CAMERAS:
  doorbell                   Doorbell camera info
  display                    Kitchen display info
  stream-doorbell            Generate RTSP/WebRTC stream for doorbell
  stream-display             Generate RTSP/WebRTC stream for display
  extend-stream <type> <token>  Extend an active RTSP stream (5min window)
  stop-stream <type> <token>    Stop an active RTSP stream
  event-image <type> <eventId> [output]  Get image from camera event

GENERAL:
  devices                    List all devices
  structures                 List structures, rooms & devices
  auth-status                Check token age & expiry warning
  api <GET|POST> <path> [body]  Raw SDM API call

EXAMPLES:
  nest thermostat                        # Check first thermostat
  nest thermostat --name "Bedroom"       # Check specific thermostat by name/room
  nest set-cool 72 --name "Entryway"     # Cool specific thermostat to 72°F
  nest set-range 68 75                   # Heat/cool range (first thermostat)
  nest doorbell --name "Front"           # Specific doorbell
  nest stream-doorbell                   # Start doorbell camera stream
  nest auth-status                       # Check token expiry
  nest api GET devices                   # Raw device list
EOF
    ;;
esac
```

