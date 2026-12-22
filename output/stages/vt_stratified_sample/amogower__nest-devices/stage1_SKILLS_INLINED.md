---
name: nest-devices
description: Control Nest smart home devices (thermostat, cameras, doorbell) via the Device Access API. Use when asked to check or adjust home temperature, view camera feeds, check who's at the door, monitor rooms, or set up temperature schedules.
metadata:
  clawdbot:
    emoji: "🏠"
---

# Nest Device Access

Control Nest devices via Google's Smart Device Management API.

## Setup

### 1. Google Cloud & Device Access

1. Create a Google Cloud project at [console.cloud.google.com](https://console.cloud.google.com)
2. Pay the $5 fee and create a Device Access project at [console.nest.google.com/device-access](https://console.nest.google.com/device-access)
3. Create OAuth 2.0 credentials (Web application type)
4. Add `https://www.google.com` as an authorized redirect URI
5. Link your Nest account to the Device Access project

### 2. Get Refresh Token

Run the OAuth flow to get a refresh token:

```bash
# 1. Open this URL in browser (replace CLIENT_ID and PROJECT_ID):
https://nestservices.google.com/partnerconnections/PROJECT_ID/auth?redirect_uri=https://www.google.com&access_type=offline&prompt=consent&client_id=CLIENT_ID&response_type=code&scope=https://www.googleapis.com/auth/sdm.service

# 2. Authorize and copy the 'code' parameter from the redirect URL

# 3. Exchange code for tokens:
curl -X POST https://oauth2.googleapis.com/token \
  -d "client_id=CLIENT_ID" \
  -d "client_secret=CLIENT_SECRET" \
  -d "code=AUTH_CODE" \
  -d "grant_type=authorization_code" \
  -d "redirect_uri=https://www.google.com"
```

### 3. Store Credentials

Store in 1Password or environment variables:

**1Password** (recommended):
Create an item with fields: `project_id`, `client_id`, `client_secret`, `refresh_token`

**Environment variables:**
```bash
export NEST_PROJECT_ID="your-project-id"
export NEST_CLIENT_ID="your-client-id"
export NEST_CLIENT_SECRET="your-client-secret"
export NEST_REFRESH_TOKEN="your-refresh-token"
```

## Usage

### List devices
```bash
python3 scripts/nest.py list
```

### Thermostat

```bash
# Get status
python3 scripts/nest.py get <device_id>

# Set temperature (Celsius)
python3 scripts/nest.py set-temp <device_id> 21 --unit c --type heat

# Set temperature (Fahrenheit)
python3 scripts/nest.py set-temp <device_id> 70 --unit f --type heat

# Change mode (HEAT, COOL, HEATCOOL, OFF)
python3 scripts/nest.py set-mode <device_id> HEAT

# Eco mode
python3 scripts/nest.py set-eco <device_id> MANUAL_ECO
```

### Cameras

```bash
# Generate live stream URL (RTSP, valid ~5 min)
python3 scripts/nest.py stream <device_id>
```

## Python API

```python
from nest import NestClient

client = NestClient()

# List devices
devices = client.list_devices()

# Thermostat control
client.set_heat_temperature(device_id, 21.0)  # Celsius
client.set_thermostat_mode(device_id, 'HEAT')
client.set_eco_mode(device_id, 'MANUAL_ECO')

# Camera stream
result = client.generate_stream(device_id)
rtsp_url = result['results']['streamUrls']['rtspUrl']
```

## Configuration

The script checks for credentials in this order:

1. **1Password**: Set `NEST_OP_VAULT` and `NEST_OP_ITEM` (or use defaults: vault "Alfred", item "Nest Device Access API")
2. **Environment variables**: `NEST_PROJECT_ID`, `NEST_CLIENT_ID`, `NEST_CLIENT_SECRET`, `NEST_REFRESH_TOKEN`

## Temperature Reference

| Setting | Celsius | Fahrenheit |
|---------|---------|------------|
| Eco (away) | 15-17°C | 59-63°F |
| Comfortable | 19-21°C | 66-70°F |
| Warm | 22-23°C | 72-73°F |
| Night | 17-18°C | 63-65°F |

---

## Real-Time Events (Doorbell, Motion, etc.)

For instant alerts when someone rings the doorbell or motion is detected, you need to set up Google Cloud Pub/Sub with a webhook.

### Prerequisites

- Google Cloud CLI (`gcloud`) installed and authenticated
- Cloudflare account (free tier works) for the tunnel
- Clawdbot hooks enabled in config

### 1. Enable Clawdbot Hooks

Add to your `clawdbot.json`:

```json
{
  "hooks": {
    "enabled": true,
    "token": "your-secret-token-here"
  }
}
```

Generate a token: `openssl rand -hex 24`

### 2. Create Pub/Sub Topic

```bash
gcloud config set project YOUR_GCP_PROJECT_ID

# Create topic
gcloud pubsub topics create nest-events

# Grant SDM permission to publish (both the service account and publisher group)
gcloud pubsub topics add-iam-policy-binding nest-events \
  --member="serviceAccount:sdm-prod@sdm-prod.iam.gserviceaccount.com" \
  --role="roles/pubsub.publisher"

gcloud pubsub topics add-iam-policy-binding nest-events \
  --member="group:sdm-publisher@googlegroups.com" \
  --role="roles/pubsub.publisher"
```

### 3. Link Topic to Device Access

Go to [console.nest.google.com/device-access](https://console.nest.google.com/device-access) → Your Project → Edit → Set Pub/Sub topic to:

```
projects/YOUR_GCP_PROJECT_ID/topics/nest-events
```

### 4. Set Up Cloudflare Tunnel

```bash
# Install cloudflared
curl -L -o ~/.local/bin/cloudflared https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64
chmod +x ~/.local/bin/cloudflared

# Authenticate (opens browser)
~/.local/bin/cloudflared tunnel login

# Create named tunnel
~/.local/bin/cloudflared tunnel create nest-webhook

# Note the Tunnel ID (UUID) from output
```

Create `~/.cloudflared/config.yml`:

```yaml
tunnel: nest-webhook
credentials-file: /home/YOUR_USER/.cloudflared/TUNNEL_ID.json

ingress:
  - hostname: nest.yourdomain.com
    service: http://localhost:8420
  - service: http_status:404
```

Create DNS route:

```bash
~/.local/bin/cloudflared tunnel route dns nest-webhook nest.yourdomain.com
```

### 5. Create Systemd Services

**Webhook server** (`/etc/systemd/system/nest-webhook.service`):

```ini
[Unit]
Description=Nest Pub/Sub Webhook Server
After=network.target

[Service]
Type=simple
User=YOUR_USER
Environment=CLAWDBOT_GATEWAY_URL=http://localhost:18789
Environment=CLAWDBOT_HOOKS_TOKEN=your-hooks-token-here
ExecStart=/usr/bin/python3 /path/to/skills/nest-devices/scripts/nest-webhook.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

**Cloudflare tunnel** (`/etc/systemd/system/cloudflared-nest.service`):

```ini
[Unit]
Description=Cloudflare Tunnel for Nest Webhook
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
User=YOUR_USER
ExecStart=/home/YOUR_USER/.local/bin/cloudflared tunnel run nest-webhook
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

Enable and start:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now nest-webhook cloudflared-nest
```

### 6. Create Pub/Sub Push Subscription

```bash
gcloud pubsub subscriptions create nest-events-sub \
  --topic=nest-events \
  --push-endpoint="https://nest.yourdomain.com/nest/events" \
  --ack-deadline=30
```

### 7. Test

```bash
# Test webhook endpoint
curl https://nest.yourdomain.com/health

# Simulate doorbell event
curl -X POST http://localhost:8420/nest/events \
  -H "Content-Type: application/json" \
  -d '{"message":{"data":"eyJyZXNvdXJjZVVwZGF0ZSI6eyJuYW1lIjoiZW50ZXJwcmlzZXMvdGVzdC9kZXZpY2VzL0RPT1JCRUxMLTAxIiwiZXZlbnRzIjp7InNkbS5kZXZpY2VzLmV2ZW50cy5Eb29yYmVsbENoaW1lLkNoaW1lIjp7ImV2ZW50SWQiOiJ0ZXN0In19fX0="}}'
```

### Supported Events

| Event | Behaviour |
|-------|-----------|
| `DoorbellChime.Chime` | 🔔 **Alerts** — sends photo to Telegram |
| `CameraPerson.Person` | 🚶 **Alerts** — sends photo to Telegram |
| `CameraMotion.Motion` | 📹 Logged only (no alert) |
| `CameraSound.Sound` | 🔊 Logged only (no alert) |
| `CameraClipPreview.ClipPreview` | 🎬 Logged only (no alert) |

> **Staleness filter:** Events older than 5 minutes are logged but never alerted. This prevents notification floods if queued Pub/Sub messages are delivered late.

### Image Capture

When a doorbell or person event triggers an alert:

1. **Primary:** SDM `GenerateImage` API — fast, event-specific snapshot
2. **Fallback:** RTSP live stream frame capture via `ffmpeg` (requires `ffmpeg` installed)

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `CLAWDBOT_GATEWAY_URL` | No | Gateway URL (default: `http://localhost:18789`) |
| `CLAWDBOT_HOOKS_TOKEN` | Yes | Gateway hooks token for awareness notifications |
| `OP_SVC_ACCT_TOKEN` | Yes | 1Password service account token for Nest API credentials |
| `TELEGRAM_BOT_TOKEN` | Yes | Telegram bot token for sending alerts |
| `TELEGRAM_CHAT_ID` | Yes | Telegram chat ID to receive alerts |
| `PORT` | No | Webhook server port (default: `8420`) |

### Important Setup Notes

- **Verify the full Pub/Sub topic path** in Device Access Console matches your GCP project exactly: `projects/YOUR_GCP_PROJECT_ID/topics/nest-events`
- **Use a push subscription**, not pull — the webhook expects HTTP POST delivery
- **Test end-to-end** after setup: ring the doorbell and confirm a photo arrives. Don't rely on simulated POST requests alone.

---

## Limitations

- Camera event images expire after ~5 minutes (RTSP fallback captures current frame instead)
- Real-time events require Pub/Sub setup (see above)
- Quick tunnels (without Cloudflare account) have no uptime guarantee
- Some older Nest devices may not support all features
- Motion and sound events are intentionally not alerted to avoid notification fatigue

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "amogower",
  "slug": "nest-devices",
  "displayName": "Nest Devices",
  "latest": {
    "version": "2.0.1",
    "publishedAt": 1769503256649,
    "commit": "https://github.com/clawdbot/skills/commit/04812d7a81cd53bfc92127acf8ea5b48aaf93e37"
  },
  "history": [
    {
      "version": "1.2.0",
      "publishedAt": 1769419400857,
      "commit": "https://github.com/clawdbot/skills/commit/a6e98b450420acf3d38b7109078848f6f46e8c21"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1769333123647,
      "commit": "https://github.com/clawdbot/skills/commit/c247b2dad45ed165f1d2a8d791591c4e696b10ba"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769296871088,
      "commit": "https://github.com/clawdbot/skills/commit/5cd1a03f8b6210c8753e60f117315daa8941bde3"
    }
  ]
}
```

### scripts/nest-webhook.py

```python
#!/usr/bin/env python3
"""
Nest Pub/Sub Webhook Server

Receives push messages from Google Cloud Pub/Sub for Nest device events.
For doorbell events, captures a snapshot via the SDM GenerateImage API
and sends it directly to Telegram for speed.
"""

import base64
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.request
import urllib.error
from datetime import datetime
from http.server import HTTPServer, BaseHTTPRequestHandler

# --- Config ---
GATEWAY_URL = os.environ.get('CLAWDBOT_GATEWAY_URL', 'http://localhost:18789')
HOOKS_TOKEN = os.environ.get('CLAWDBOT_HOOKS_TOKEN', '')
TELEGRAM_BOT_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN', '')
TELEGRAM_CHAT_ID = os.environ.get('TELEGRAM_CHAT_ID', '')

# 1Password token for Nest API credentials
OP_TOKEN = os.environ.get('OP_SVC_ACCT_TOKEN', '')

# Cache for Nest credentials and access token
_nest_creds = {}
_access_token = {'token': None, 'expires': 0}

EVENT_TYPES = {
    'sdm.devices.events.DoorbellChime.Chime': '🔔 Doorbell rang!',
    'sdm.devices.events.CameraMotion.Motion': '📹 Motion detected',
    'sdm.devices.events.CameraPerson.Person': '🚶 Person detected',
    'sdm.devices.events.CameraSound.Sound': '🔊 Sound detected',
    'sdm.devices.events.CameraClipPreview.ClipPreview': '🎬 Clip ready',
}


def get_nest_creds():
    """Fetch Nest API credentials from 1Password (cached)."""
    global _nest_creds
    if _nest_creds:
        return _nest_creds

    if not OP_TOKEN:
        print("[NEST] No OP_SVC_ACCT_TOKEN set")
        return None

    env = {**os.environ, 'OP_SERVICE_ACCOUNT_TOKEN': OP_TOKEN}
    op = os.path.expanduser('~/.local/bin/op')
    vault_id = 'Alfred'  # Use vault name

    try:
        fields = {}
        for field in ['project_id', 'client_id', 'client_secret', 'refresh_token']:
            result = subprocess.run(
                [op, 'read', f'op://{vault_id}/Nest Device Access API/{field}'],
                capture_output=True, text=True, env=env, timeout=10
            )
            if result.returncode != 0:
                print(f"[NEST] Failed to read {field}: {result.stderr.strip()}")
                return None
            fields[field] = result.stdout.strip()

        _nest_creds = fields
        print(f"[NEST] Credentials loaded (project: {fields['project_id'][:8]}...)")
        return fields
    except Exception as e:
        print(f"[NEST] Error loading credentials: {e}")
        return None


def get_access_token():
    """Get a valid SDM access token, refreshing if needed."""
    global _access_token

    if _access_token['token'] and time.time() < _access_token['expires']:
        return _access_token['token']

    creds = get_nest_creds()
    if not creds:
        return None

    try:
        data = urllib.parse.urlencode({
            'client_id': creds['client_id'],
            'client_secret': creds['client_secret'],
            'refresh_token': creds['refresh_token'],
            'grant_type': 'refresh_token',
        }).encode()

        req = urllib.request.Request('https://oauth2.googleapis.com/token', data=data, method='POST')
        with urllib.request.urlopen(req, timeout=10) as resp:
            result = json.loads(resp.read())
            _access_token['token'] = result['access_token']
            _access_token['expires'] = time.time() + result.get('expires_in', 3600) - 60
            return _access_token['token']
    except Exception as e:
        print(f"[NEST] Token refresh failed: {e}")
        return None


def generate_event_image(device_id, event_id):
    """Use SDM GenerateImage API to get a snapshot from a camera event."""
    token = get_access_token()
    if not token:
        return None

    try:
        url = f'https://smartdevicemanagement.googleapis.com/v1/{device_id}:executeCommand'
        payload = json.dumps({
            'command': 'sdm.devices.commands.CameraEventImage.GenerateImage',
            'params': {'event_id': event_id}
        }).encode()

        req = urllib.request.Request(url, data=payload, method='POST', headers={
            'Authorization': f'Bearer {token}',
            'Content-Type': 'application/json',
        })

        with urllib.request.urlopen(req, timeout=15) as resp:
            result = json.loads(resp.read())
            image_url = result.get('results', {}).get('url')
            image_token = result.get('results', {}).get('token')

            if not image_url:
                print(f"[IMAGE] No URL in response: {result}")
                return None

            # Download the image
            img_req = urllib.request.Request(image_url, headers={
                'Authorization': f'Basic {image_token}',
            })
            with urllib.request.urlopen(img_req, timeout=15) as img_resp:
                image_data = img_resp.read()
                print(f"[IMAGE] Downloaded {len(image_data)} bytes")
                return image_data

    except urllib.error.HTTPError as e:
        body = e.read().decode() if e.fp else ''
        print(f"[IMAGE] API error {e.code}: {body[:500]}")
        return None
    except Exception as e:
        print(f"[IMAGE] Error: {e}")
        return None


def capture_rtsp_frame(device_id):
    """Fallback: capture a frame via RTSP stream."""
    token = get_access_token()
    if not token:
        return None

    try:
        # Generate stream
        url = f'https://smartdevicemanagement.googleapis.com/v1/{device_id}:executeCommand'
        payload = json.dumps({
            'command': 'sdm.devices.commands.CameraLiveStream.GenerateRtspStream',
            'params': {}
        }).encode()

        req = urllib.request.Request(url, data=payload, method='POST', headers={
            'Authorization': f'Bearer {token}',
            'Content-Type': 'application/json',
        })

        with urllib.request.urlopen(req, timeout=15) as resp:
            result = json.loads(resp.read())
            rtsp_url = result.get('results', {}).get('streamUrls', {}).get('rtspUrl')

        if not rtsp_url:
            print("[RTSP] No stream URL returned")
            return None

        # Capture frame with ffmpeg
        with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as f:
            output_path = f.name

        subprocess.run([
            'ffmpeg', '-y', '-rtsp_transport', 'tcp',
            '-i', rtsp_url, '-frames:v', '1', '-q:v', '2',
            '-f', 'image2', output_path
        ], capture_output=True, timeout=15)

        if os.path.exists(output_path) and os.path.getsize(output_path) > 0:
            with open(output_path, 'rb') as f:
                data = f.read()
            os.unlink(output_path)
            print(f"[RTSP] Captured {len(data)} bytes")
            return data

        return None
    except Exception as e:
        print(f"[RTSP] Error: {e}")
        return None


def send_telegram_photo(image_data, caption):
    """Send a photo directly to Telegram."""
    if not TELEGRAM_BOT_TOKEN:
        print("[TELEGRAM] No bot token configured")
        return False

    try:
        import io
        boundary = '----NestWebhookBoundary'
        body = b''

        # chat_id field
        body += f'--{boundary}\r\n'.encode()
        body += b'Content-Disposition: form-data; name="chat_id"\r\n\r\n'
        body += f'{TELEGRAM_CHAT_ID}\r\n'.encode()

        # caption field
        body += f'--{boundary}\r\n'.encode()
        body += b'Content-Disposition: form-data; name="caption"\r\n\r\n'
        body += f'{caption}\r\n'.encode()

        # photo field
        body += f'--{boundary}\r\n'.encode()
        body += b'Content-Disposition: form-data; name="photo"; filename="doorbell.jpg"\r\n'
        body += b'Content-Type: image/jpeg\r\n\r\n'
        body += image_data
        body += b'\r\n'

        body += f'--{boundary}--\r\n'.encode()

        url = f'https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendPhoto'
        req = urllib.request.Request(url, data=body, method='POST', headers={
            'Content-Type': f'multipart/form-data; boundary={boundary}',
        })

        with urllib.request.urlopen(req, timeout=15) as resp:
            result = json.loads(resp.read())
            if result.get('ok'):
                print(f"[TELEGRAM] Photo sent successfully")
                return True
            else:
                print(f"[TELEGRAM] API error: {result}")
                return False

    except Exception as e:
        print(f"[TELEGRAM] Error sending photo: {e}")
        return False


def send_telegram_message(text):
    """Send a text message to Telegram."""
    if not TELEGRAM_BOT_TOKEN:
        return False

    try:
        payload = json.dumps({
            'chat_id': TELEGRAM_CHAT_ID,
            'text': text,
        }).encode()

        url = f'https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage'
        req = urllib.request.Request(url, data=payload, method='POST', headers={
            'Content-Type': 'application/json',
        })

        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read()).get('ok', False)
    except Exception as e:
        print(f"[TELEGRAM] Error: {e}")
        return False


def send_clawdbot_hook(message):
    """Notify Clawdbot via hook (for awareness, not primary delivery)."""
    if not HOOKS_TOKEN:
        return

    try:
        payload = json.dumps({
            'message': f'NEST EVENT: {message}',
            'name': 'Nest',
            'deliver': False,
        }).encode()

        req = urllib.request.Request(
            f"{GATEWAY_URL}/hooks/agent",
            data=payload, method='POST',
            headers={
                'Authorization': f'Bearer {HOOKS_TOKEN}',
                'Content-Type': 'application/json',
            },
        )
        urllib.request.urlopen(req, timeout=5)
    except Exception as e:
        print(f"[HOOK] Error: {e}")


class NestWebhookHandler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        print(f"[HTTP] {args[0]}")

    def send_json(self, data, status=200):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', len(body))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == '/health':
            self.send_json({'status': 'healthy', 'service': 'nest-webhook'})
        else:
            self.send_json({'error': 'Not found'}, 404)

    def do_POST(self):
        if self.path != '/nest/events':
            self.send_json({'error': 'Not found'}, 404)
            return

        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)

        # ACK immediately so Pub/Sub doesn't retry
        self.send_json({'status': 'ok'})

        # Process event asynchronously-ish (still in handler, but after ACK)
        try:
            envelope = json.loads(body.decode())
            pubsub_message = envelope.get('message', {})
            data_b64 = pubsub_message.get('data', '')
            data = json.loads(base64.b64decode(data_b64).decode())
        except Exception as e:
            print(f"[ERROR] Failed to decode: {e}")
            return

        print(f"[EVENT] {json.dumps(data, indent=2)}")

        # Check event age — skip stale events (>5 min old)
        event_ts_str = data.get('timestamp', '')
        if event_ts_str:
            try:
                from datetime import timezone
                # Parse ISO timestamp (may have fractional seconds)
                event_ts_str_clean = event_ts_str.replace('Z', '+00:00')
                event_time = datetime.fromisoformat(event_ts_str_clean)
                now = datetime.now(timezone.utc)
                age_seconds = (now - event_time).total_seconds()
                if age_seconds > 300:  # 5 minutes
                    print(f"[EVENT] STALE event ({age_seconds:.0f}s old) — skipping alert")
                    return
            except Exception as e:
                print(f"[EVENT] Could not parse timestamp: {e}")

        resource_update = data.get('resourceUpdate', {})
        events = resource_update.get('events', {})
        device_id = resource_update.get('name', '')

        # Which events to send to Telegram (doorbell always, person always, others log-only)
        ALERT_EVENTS = {
            'sdm.devices.events.DoorbellChime.Chime',
            'sdm.devices.events.CameraPerson.Person',
        }
        LOG_ONLY_EVENTS = {
            'sdm.devices.events.CameraMotion.Motion',
            'sdm.devices.events.CameraSound.Sound',
            'sdm.devices.events.CameraClipPreview.ClipPreview',
        }

        for event_type, event_data in events.items():
            description = EVENT_TYPES.get(event_type, f'Event: {event_type}')
            event_id = event_data.get('eventId', '')
            try:
                from datetime import timezone
                timestamp = datetime.now(timezone.utc).strftime('%H:%M:%S UTC')
            except ImportError:
                timestamp = datetime.utcnow().strftime('%H:%M:%S UTC')

            print(f"[EVENT] {description} | device: {device_id[-8:]} | eventId: {event_id[:12]}")

            # Only alert on doorbell and person events
            if event_type in LOG_ONLY_EVENTS:
                print(f"[EVENT] Logged only (not alerting): {event_type}")
                send_clawdbot_hook(description)
                continue

            # For doorbell/person events with an eventId, try to get an image
            if event_id and ('Doorbell' in event_type or 'Camera' in event_type):
                caption = f"{description}\n🕐 {timestamp}"

                # Try GenerateImage first (fast), fall back to RTSP
                image_data = generate_event_image(device_id, event_id)
                if not image_data:
                    print("[EVENT] GenerateImage failed, trying RTSP fallback...")
                    image_data = capture_rtsp_frame(device_id)

                if image_data:
                    send_telegram_photo(image_data, caption)
                else:
                    # No image available, send text alert
                    send_telegram_message(f"{description}\n🕐 {timestamp}\n⚠️ Could not capture image")
            else:
                # Non-camera event, just text
                send_telegram_message(f"{description}\n🕐 {timestamp}")

            # Notify Clawdbot for awareness (non-blocking)
            send_clawdbot_hook(description)

        # Log trait updates silently
        traits = resource_update.get('traits', {})
        if traits and not events:
            for trait_name, trait_value in traits.items():
                print(f"[TRAIT] {trait_name}: {trait_value}")


# Need urllib.parse for token refresh
import urllib.parse


def main():
    port = int(os.environ.get('PORT', 8420))
    print(f"Starting Nest webhook server on port {port}")
    print(f"Gateway URL: {GATEWAY_URL}")
    print(f"Hooks token: {'set' if HOOKS_TOKEN else 'NOT SET'}")
    print(f"Telegram bot: {'set' if TELEGRAM_BOT_TOKEN else 'NOT SET'}")
    print(f"Telegram chat: {TELEGRAM_CHAT_ID}")

    # Pre-warm credentials
    get_nest_creds()

    server = HTTPServer(('0.0.0.0', port), NestWebhookHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
        server.shutdown()


if __name__ == '__main__':
    main()
```

### scripts/nest.py

```python
#!/usr/bin/env python3
"""
Nest Device Access API client.
Supports credentials from 1Password or environment variables.
"""

import argparse
import json
import os
import subprocess
import sys

import requests

def get_credentials():
    """
    Retrieve Nest API credentials from 1Password or environment variables.
    
    1Password config (optional):
      - NEST_OP_VAULT: vault name (default: "Alfred")
      - NEST_OP_ITEM: item name (default: "Nest Device Access API")
      - OP_SERVICE_ACCOUNT_TOKEN or OP_TOKEN_*: 1Password token
    
    Environment variables (fallback):
      - NEST_PROJECT_ID
      - NEST_CLIENT_ID
      - NEST_CLIENT_SECRET
      - NEST_REFRESH_TOKEN
    """
    # Try 1Password first
    op_token = None
    for key in os.environ:
        if key.startswith('OP_TOKEN_') or key == 'OP_SERVICE_ACCOUNT_TOKEN':
            op_token = os.environ[key]
            break
    
    if op_token:
        vault = os.environ.get('NEST_OP_VAULT', 'Alfred')
        item = os.environ.get('NEST_OP_ITEM', 'Nest Device Access API')
        
        # Find op binary
        op_path = None
        for path in [os.path.expanduser('~/.local/bin/op'), '/usr/local/bin/op', 'op']:
            try:
                subprocess.run([path, '--version'], capture_output=True, check=True)
                op_path = path
                break
            except (subprocess.CalledProcessError, FileNotFoundError):
                continue
        
        if op_path:
            try:
                result = subprocess.run(
                    [op_path, 'item', 'get', item, '--vault', vault, '--format', 'json'],
                    capture_output=True, text=True,
                    env={**os.environ, 'OP_SERVICE_ACCOUNT_TOKEN': op_token}
                )
                if result.returncode == 0:
                    item_data = json.loads(result.stdout)
                    return {f['label']: f.get('value', '') for f in item_data['fields']}
            except Exception:
                pass  # Fall through to env vars
    
    # Fall back to environment variables
    required = ['NEST_PROJECT_ID', 'NEST_CLIENT_ID', 'NEST_CLIENT_SECRET', 'NEST_REFRESH_TOKEN']
    missing = [k for k in required if not os.environ.get(k)]
    
    if missing:
        raise RuntimeError(
            f"Missing credentials. Set environment variables: {', '.join(missing)}\n"
            "Or configure 1Password with OP_SERVICE_ACCOUNT_TOKEN"
        )
    
    return {
        'project_id': os.environ['NEST_PROJECT_ID'],
        'client_id': os.environ['NEST_CLIENT_ID'],
        'client_secret': os.environ['NEST_CLIENT_SECRET'],
        'refresh_token': os.environ['NEST_REFRESH_TOKEN'],
    }

def get_access_token(creds):
    """Get a fresh access token using the refresh token."""
    response = requests.post('https://oauth2.googleapis.com/token', data={
        'client_id': creds['client_id'],
        'client_secret': creds['client_secret'],
        'refresh_token': creds['refresh_token'],
        'grant_type': 'refresh_token'
    })
    response.raise_for_status()
    return response.json()['access_token']

class NestClient:
    """Client for the Nest Smart Device Management API."""
    
    BASE_URL = 'https://smartdevicemanagement.googleapis.com/v1'
    
    def __init__(self, creds=None):
        """
        Initialize the client.
        
        Args:
            creds: Optional dict with project_id, client_id, client_secret, refresh_token.
                   If not provided, credentials are loaded from 1Password or env vars.
        """
        self.creds = creds or get_credentials()
        self.project_id = self.creds['project_id']
        self.access_token = get_access_token(self.creds)
        self.headers = {'Authorization': f'Bearer {self.access_token}'}
    
    def _request(self, method, path, **kwargs):
        url = f"{self.BASE_URL}/enterprises/{self.project_id}{path}"
        response = requests.request(method, url, headers=self.headers, **kwargs)
        response.raise_for_status()
        return response.json() if response.text else {}
    
    def list_devices(self):
        """List all devices."""
        return self._request('GET', '/devices').get('devices', [])
    
    def get_device(self, device_id):
        """Get a specific device by ID."""
        return self._request('GET', f'/devices/{device_id}')
    
    def execute_command(self, device_id, command, params=None):
        """Execute a command on a device."""
        body = {'command': command, 'params': params or {}}
        return self._request('POST', f'/devices/{device_id}:executeCommand', json=body)
    
    # ─── Thermostat ────────────────────────────────────────────────────────────
    
    def set_thermostat_mode(self, device_id, mode):
        """Set thermostat mode: HEAT, COOL, HEATCOOL, OFF."""
        return self.execute_command(
            device_id, 
            'sdm.devices.commands.ThermostatMode.SetMode', 
            {'mode': mode}
        )
    
    def set_heat_temperature(self, device_id, temp_celsius):
        """Set heat setpoint in Celsius."""
        return self.execute_command(
            device_id,
            'sdm.devices.commands.ThermostatTemperatureSetpoint.SetHeat',
            {'heatCelsius': temp_celsius}
        )
    
    def set_cool_temperature(self, device_id, temp_celsius):
        """Set cool setpoint in Celsius."""
        return self.execute_command(
            device_id,
            'sdm.devices.commands.ThermostatTemperatureSetpoint.SetCool',
            {'coolCelsius': temp_celsius}
        )
    
    def set_heat_cool_temperature(self, device_id, heat_celsius, cool_celsius):
        """Set both heat and cool setpoints for HEATCOOL mode."""
        return self.execute_command(
            device_id,
            'sdm.devices.commands.ThermostatTemperatureSetpoint.SetRange',
            {'heatCelsius': heat_celsius, 'coolCelsius': cool_celsius}
        )
    
    def set_eco_mode(self, device_id, mode):
        """Set eco mode: MANUAL_ECO or OFF."""
        return self.execute_command(
            device_id,
            'sdm.devices.commands.ThermostatEco.SetMode',
            {'mode': mode}
        )
    
    # ─── Camera ────────────────────────────────────────────────────────────────
    
    def generate_stream(self, device_id):
        """Generate a live stream URL for a camera (RTSP)."""
        return self.execute_command(
            device_id,
            'sdm.devices.commands.CameraLiveStream.GenerateRtspStream'
        )
    
    def generate_webrtc_stream(self, device_id, offer_sdp):
        """Generate a WebRTC stream for a camera."""
        return self.execute_command(
            device_id,
            'sdm.devices.commands.CameraLiveStream.GenerateWebRtcStream',
            {'offerSdp': offer_sdp}
        )
    
    def extend_stream(self, device_id, stream_token):
        """Extend an active RTSP stream."""
        return self.execute_command(
            device_id,
            'sdm.devices.commands.CameraLiveStream.ExtendRtspStream',
            {'streamExtensionToken': stream_token}
        )
    
    def stop_stream(self, device_id, stream_token):
        """Stop an active stream."""
        return self.execute_command(
            device_id,
            'sdm.devices.commands.CameraLiveStream.StopRtspStream',
            {'streamExtensionToken': stream_token}
        )


def format_device(device):
    """Format device info for display."""
    name = device['name'].split('/')[-1]
    device_type = device['type'].split('.')[-1]
    traits = device.get('traits', {})
    
    info = {'id': name, 'type': device_type}
    
    if 'sdm.devices.traits.Info' in traits:
        info['custom_name'] = traits['sdm.devices.traits.Info'].get('customName', '')
    
    if 'sdm.devices.traits.Temperature' in traits:
        temp = traits['sdm.devices.traits.Temperature'].get('ambientTemperatureCelsius')
        if temp:
            info['temperature_c'] = round(temp, 1)
            info['temperature_f'] = round(temp * 9/5 + 32, 1)
    
    if 'sdm.devices.traits.Humidity' in traits:
        info['humidity'] = traits['sdm.devices.traits.Humidity'].get('ambientHumidityPercent')
    
    if 'sdm.devices.traits.ThermostatMode' in traits:
        info['mode'] = traits['sdm.devices.traits.ThermostatMode'].get('mode')
        info['available_modes'] = traits['sdm.devices.traits.ThermostatMode'].get('availableModes', [])
    
    if 'sdm.devices.traits.ThermostatTemperatureSetpoint' in traits:
        setpoint = traits['sdm.devices.traits.ThermostatTemperatureSetpoint']
        if 'heatCelsius' in setpoint:
            info['heat_setpoint_c'] = round(setpoint['heatCelsius'], 1)
        if 'coolCelsius' in setpoint:
            info['cool_setpoint_c'] = round(setpoint['coolCelsius'], 1)
    
    if 'sdm.devices.traits.ThermostatHvac' in traits:
        info['hvac_status'] = traits['sdm.devices.traits.ThermostatHvac'].get('status')
    
    if 'sdm.devices.traits.ThermostatEco' in traits:
        eco = traits['sdm.devices.traits.ThermostatEco']
        info['eco_mode'] = eco.get('mode')
        if 'heatCelsius' in eco:
            info['eco_heat_c'] = eco['heatCelsius']
        if 'coolCelsius' in eco:
            info['eco_cool_c'] = eco['coolCelsius']
    
    if 'sdm.devices.traits.CameraLiveStream' in traits:
        info['live_stream'] = True
        info['stream_protocols'] = traits['sdm.devices.traits.CameraLiveStream'].get('supportedProtocols', [])
    
    if 'sdm.devices.traits.CameraEventImage' in traits:
        info['event_image'] = True
    
    return info


def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9


def main():
    parser = argparse.ArgumentParser(description='Nest Device Access API client')
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    # List devices
    subparsers.add_parser('list', help='List all devices')
    
    # Get device
    get_parser = subparsers.add_parser('get', help='Get device details')
    get_parser.add_argument('device_id', help='Device ID')
    
    # Set temperature
    temp_parser = subparsers.add_parser('set-temp', help='Set thermostat temperature')
    temp_parser.add_argument('device_id', help='Device ID')
    temp_parser.add_argument('temperature', type=float, help='Temperature')
    temp_parser.add_argument('--unit', choices=['c', 'f'], default='c', help='Unit (c/f)')
    temp_parser.add_argument('--type', choices=['heat', 'cool'], default='heat', help='Setpoint type')
    
    # Set mode
    mode_parser = subparsers.add_parser('set-mode', help='Set thermostat mode')
    mode_parser.add_argument('device_id', help='Device ID')
    mode_parser.add_argument('mode', choices=['HEAT', 'COOL', 'HEATCOOL', 'OFF'], help='Mode')
    
    # Set eco
    eco_parser = subparsers.add_parser('set-eco', help='Set eco mode')
    eco_parser.add_argument('device_id', help='Device ID')
    eco_parser.add_argument('mode', choices=['MANUAL_ECO', 'OFF'], help='Eco mode')
    
    # Camera stream
    stream_parser = subparsers.add_parser('stream', help='Generate camera stream URL')
    stream_parser.add_argument('device_id', help='Device ID')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    try:
        client = NestClient()
        
        if args.command == 'list':
            devices = client.list_devices()
            print(json.dumps([format_device(d) for d in devices], indent=2))
        
        elif args.command == 'get':
            device = client.get_device(args.device_id)
            print(json.dumps(format_device(device), indent=2))
        
        elif args.command == 'set-temp':
            temp = args.temperature
            if args.unit == 'f':
                temp = fahrenheit_to_celsius(temp)
            
            if args.type == 'heat':
                client.set_heat_temperature(args.device_id, temp)
            else:
                client.set_cool_temperature(args.device_id, temp)
            print(json.dumps({'success': True, 'setpoint_c': round(temp, 1)}))
        
        elif args.command == 'set-mode':
            client.set_thermostat_mode(args.device_id, args.mode)
            print(json.dumps({'success': True, 'mode': args.mode}))
        
        elif args.command == 'set-eco':
            client.set_eco_mode(args.device_id, args.mode)
            print(json.dumps({'success': True, 'eco_mode': args.mode}))
        
        elif args.command == 'stream':
            result = client.generate_stream(args.device_id)
            print(json.dumps(result, indent=2))
    
    except Exception as e:
        print(json.dumps({'error': str(e)}), file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
```

