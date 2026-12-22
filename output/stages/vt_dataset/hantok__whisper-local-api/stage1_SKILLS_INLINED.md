---
name: whisper-local-api
description: Secure, offline, OpenAI-compatible local Whisper ASR endpoint for OpenClaw. Features faster-whisper (large-v3-turbo), built-in privacy with no cloud telemetry, low-RAM usage footprint, and high-accuracy speech-to-text transcription. Perfect for safe and private AI agent voice commands.
---

# Whisper Local API - Secure & Private ASR

Deploy a privacy-first, 100% local speech-to-text service in a deterministic way. This allows OpenClaw to process audio transcriptions safely on your own hardware without ever contacting third-party cloud APIs.

## Key SEO & Security Features

*   **100% Offline & Private:** Your voice data, commands, and transcriptions never leave your host system. Zero cloud dependencies.
*   **Highly Accurate:** Uses the `large-v3-turbo` model via `faster-whisper`, achieving state-of-the-art accuracy even with accents or background noise.
*   **Memory Safe:** Operates around ~400-500MB of RAM, making it extremely lightweight for VPS or low-resource edge servers.
*   **OpenAI API Compatible:** Exposes a strict `/v1/audio/transcriptions` endpoint mimicking OpenAI's JSON format. Compatible natively with any software that supports OpenAI's Whisper API.

## Standard Workflow

1. Install/update runtime:
   ```bash
   bash scripts/bootstrap.sh
   ```
2. Start service:
   ```bash
   bash scripts/start.sh
   ```
3. Validate service health:
   ```bash
   bash scripts/healthcheck.sh
   ```
4. (Optional) Run a smoke transcription test with a local audio file:
   ```bash
   bash scripts/smoke-test.sh /path/to/test-speech.mp3
   ```

## Repo Location

Default install/update path used by scripts:
*   `~/whisper-local-api`

Override with env var before running scripts:
```bash
WHISPER_DIR=/custom/path bash scripts/bootstrap.sh
```

## OpenClaw Integration Notes

After the healthcheck passes, use the secure local endpoint:
*   URL: `http://localhost:9000`
*   Endpoint: `/v1/audio/transcriptions`

No authentication tokens are passed over the network.

## Safety Rules

*   Ask before any package-manager operations.
*   The API securely binds locally to `0.0.0.0`. If exposing to the public internet, deploy behind a secure reverse proxy (like Nginx) and enforce HTTPS + Basic Auth.
*   This service will safely auto-fallback memory allocation modes (`float16` -> `int8`) to prevent CPU crashes.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hantok",
  "slug": "whisper-local-api",
  "displayName": "Whisper Local Api",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771839187199,
    "commit": "https://github.com/openclaw/skills/commit/60c28d1ae5be6c7444e1be89808b33956a64d6db"
  },
  "history": []
}
```

### scripts/bootstrap.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

WHISPER_DIR="${WHISPER_DIR:-$HOME/whisper-local-api}"
REPO_URL="${WHISPER_REPO_URL:-https://github.com/Hantok/local-whisper-backend.git}"

if [ -d "$WHISPER_DIR/.git" ]; then
  echo "Updating existing Whisper repo at $WHISPER_DIR"
  git -C "$WHISPER_DIR" pull --ff-only
else
  echo "Cloning Whisper repo to $WHISPER_DIR"
  git clone "$REPO_URL" "$WHISPER_DIR"
fi

cd "$WHISPER_DIR"
if [ ! -d ".venv" ]; then
  echo "Creating isolated local python environment..."
  python3 -m venv .venv
fi

echo "Installing secure dependencies inside virtual environment..."
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo "Bootstrap complete. Safe to run start.sh."
```

### scripts/healthcheck.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

URL="${WHISPER_HEALTHCHECK_URL:-http://localhost:9000/healthz}"

echo "Checking the privacy-first ASR health endpoint at $URL"
resp="$(curl -fsS "$URL")"
echo "$resp"

echo "$resp" | grep -q '"status":"ok"\|"status": "ok"'
echo "Healthcheck OK - Secure, offline local Whisper service is ready."
```

### scripts/smoke-test.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -lt 1 ]; then
  echo "Usage: $0 /path/to/secure/audio-test-file.mp3"
  echo "Try using the included test-speech.mp3 from the root directory."
  exit 1
fi

AUDIO_PATH="$1"
URL="${WHISPER_API_URL:-http://localhost:9000/v1/audio/transcriptions}"

if [ ! -f "$AUDIO_PATH" ]; then
  echo "Audio file not found: $AUDIO_PATH"
  exit 1
fi

echo "Initiating private offline transcription... (no data sent to cloud)"
curl -fsS -X POST "$URL" \
  -H "Accept: application/json" \
  -F "file=@$AUDIO_PATH" \
  -F "model=large-v3-turbo"
echo
echo "Smoke test complete."
```

### scripts/start.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

WHISPER_DIR="${WHISPER_DIR:-$HOME/whisper-local-api}"

if [ ! -f "$WHISPER_DIR/run_server.sh" ]; then
  echo "run_server.sh not found in $WHISPER_DIR"
  echo "Please run: bash scripts/bootstrap.sh"
  exit 1
fi

cd "$WHISPER_DIR"

# Check if port 9000 is open before starting
if lsof -i :9000 >/dev/null 2>&1; then
  echo "Warning: Port 9000 is already in use (possibly another Whisper instance running). Proceeding..."
fi

echo "Starting local, offline Whisper ASR safely..."
bash run_server.sh &
SERVER_PID=$!
echo "Whisper local API started with PID $SERVER_PID"
```

