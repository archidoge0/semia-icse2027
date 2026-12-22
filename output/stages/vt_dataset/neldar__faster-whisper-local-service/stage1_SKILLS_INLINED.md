---
name: faster-whisper-local-service
description: Local speech-to-text (STT) transcription service for OpenClaw using faster-whisper. Runs as HTTP microservice on localhost for voice input, microphone transcription, and speech recognition. No recurring API costs — after initial model download, runs fully local. Supports WebChat voice input, Telegram voice messages, and any OpenClaw voice workflow. Keywords: STT, speech to text, voice transcription, local transcription, whisper, faster-whisper, offline, microphone, speech recognition, voice input.
---

# Faster Whisper Local Service

Provision a local STT backend used by voice skills.

## What this sets up

- Python venv for faster-whisper
- `transcribe-server.py` HTTP endpoint at `http://127.0.0.1:18790/transcribe`
- systemd user service: `openclaw-transcribe.service`

## Important: Model download on first run

On first startup, faster-whisper downloads model weights from Hugging Face (~1.5 GB for `medium`). This requires internet access and disk space. After the initial download, models are cached locally and the service runs **fully offline**.

| Model | Download size | RAM usage |
|---|---|---|
| tiny | ~75 MB | ~400 MB |
| base | ~150 MB | ~500 MB |
| small | ~500 MB | ~800 MB |
| medium | ~1.5 GB | ~1.4 GB |
| large-v3 | ~3.0 GB | ~3.5 GB |

To pre-download models in an air-gapped environment, see [faster-whisper docs](https://github.com/SYSTRAN/faster-whisper#model-download).

## Security notes

- **gst-launch-1.0**: The service uses GStreamer's `decodebin` to convert incoming audio to WAV. While arguments are passed as a list (no shell injection), processing untrusted/malformed audio files carries inherent risk through GStreamer's media parsers. Ensure `gst-launch-1.0` is installed from your OS vendor's trusted packages.
- **Bind address**: The service binds to `127.0.0.1` only (not exposed externally).
- **CORS**: Restricted to a single origin by default (`https://127.0.0.1:8443`).
- **No credentials**: The skill does not request any API keys or secrets.

## Security and reproducibility defaults

- pinned package install: `faster-whisper==1.1.1` (override via env)
- explicit dependency check for `gst-launch-1.0`
- CORS is restricted to one origin by default: `https://127.0.0.1:8443` (override via env)
- configurable workspace/service paths (no hardcoded user path required)

## Deploy

```bash
bash scripts/deploy.sh
```

With custom settings:

```bash
WORKSPACE=~/.openclaw/workspace \
TRANSCRIBE_PORT=18790 \
WHISPER_MODEL_SIZE=medium \
WHISPER_LANGUAGE=auto \
TRANSCRIBE_ALLOWED_ORIGIN=https://10.0.0.42:8443 \
bash scripts/deploy.sh
```

### Language setting

Default: `auto` (auto-detect language). Set `WHISPER_LANGUAGE=de` for German-only, `en` for English-only, etc. Fixed language is faster and more accurate if you only use one language.

Idempotent: safe to run repeatedly.

## What this skill modifies

| What | Path | Action |
|---|---|---|
| Python venv | `$WORKSPACE/.venv-faster-whisper/` | Creates venv, installs faster-whisper via pip |
| Transcribe server | `$WORKSPACE/voice-input/transcribe-server.py` | Writes server script |
| Systemd service | `~/.config/systemd/user/openclaw-transcribe.service` | Creates + enables persistent service |
| Model cache | `~/.cache/huggingface/` | Downloads model weights on first run |

## Uninstall

```bash
systemctl --user stop openclaw-transcribe.service
systemctl --user disable openclaw-transcribe.service
rm -f ~/.config/systemd/user/openclaw-transcribe.service
systemctl --user daemon-reload
```

Optional full cleanup:

```bash
rm -rf ~/.openclaw/workspace/.venv-faster-whisper
rm -f ~/.openclaw/workspace/voice-input/transcribe-server.py
```

## Verify

```bash
bash scripts/status.sh
```

Expected:
- service `active`
- endpoint responds (HTTP 200/500 acceptable for invalid sample payload)

## Notes

- This skill provides backend transcription only.
- Pair with `webchat-voice-proxy` for browser mic + HTTPS/WSS integration.
- For one-step install, use `webchat-voice-full-stack` (deploys backend + proxy in order).

## [Additional Markdown]

### references/troubleshooting.md

# Troubleshooting

## service not active

```bash
systemctl --user status openclaw-transcribe.service --no-pager
journalctl --user -u openclaw-transcribe.service -n 100 --no-pager
```

## missing binary: gst-launch-1.0

Install gstreamer runtime on host:
- `gstreamer1.0-tools`
- `gstreamer1.0-libav`

## package/version control

Deploy script pins default package version:
- `faster-whisper==1.1.1`

Override if needed:

```bash
FASTER_WHISPER_VERSION=1.1.1 bash scripts/deploy.sh
```

## CORS policy

Default origin is strict (`https://127.0.0.1:8443`).
Set explicit origin for your host:

```bash
TRANSCRIBE_ALLOWED_ORIGIN=https://<host-or-ip>:8443 bash scripts/deploy.sh
```

## model tuning

Use env vars at deploy:

```bash
WHISPER_MODEL_SIZE=small WHISPER_DEVICE=cpu WHISPER_COMPUTE_TYPE=int8 bash scripts/deploy.sh
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "neldar",
  "slug": "faster-whisper-local-service",
  "displayName": "Faster Whisper Local Service",
  "latest": {
    "version": "0.1.7",
    "publishedAt": 1771811547105,
    "commit": "https://github.com/openclaw/skills/commit/2fcbbac0a6ad1f24d510481200d9bc65f7e0c1ff"
  },
  "history": [
    {
      "version": "0.1.6",
      "publishedAt": 1771368118716,
      "commit": "https://github.com/openclaw/skills/commit/d23fe2ec0b0c7ab3af51c9b87b50b41b461e9872"
    }
  ]
}
```

### scripts/deploy.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
VOICE_DIR="$WORKSPACE/voice-input"
VENV="${VENV_PATH:-$WORKSPACE/.venv-faster-whisper}"
SERVICE_FILE="$HOME/.config/systemd/user/openclaw-transcribe.service"
PYTHON_BIN="${PYTHON_BIN:-python3}"
TRANSCRIBE_PORT="${TRANSCRIBE_PORT:-18790}"
MODEL_SIZE="${WHISPER_MODEL_SIZE:-medium}"
DEVICE="${WHISPER_DEVICE:-cpu}"
COMPUTE_TYPE="${WHISPER_COMPUTE_TYPE:-int8}"
ALLOWED_ORIGIN="${TRANSCRIBE_ALLOWED_ORIGIN:-https://127.0.0.1:8443}"
LANGUAGE="${WHISPER_LANGUAGE:-auto}"
FW_VERSION="${FASTER_WHISPER_VERSION:-1.1.1}"

need_cmd() {
  command -v "$1" >/dev/null 2>&1 || {
    echo "missing dependency: $1" >&2
    exit 2
  }
}

need_cmd "$PYTHON_BIN"
need_cmd gst-launch-1.0

mkdir -p "$VOICE_DIR" "$HOME/.config/systemd/user"

if [[ ! -d "$VENV" ]]; then
  "$PYTHON_BIN" -m venv "$VENV"
fi

"$VENV/bin/pip" install --upgrade pip >/dev/null
"$VENV/bin/pip" install "faster-whisper==${FW_VERSION}" >/dev/null

cat > "$VOICE_DIR/transcribe-server.py" <<PY
#!/usr/bin/env python3
import json, tempfile, os, subprocess
from http.server import HTTPServer, BaseHTTPRequestHandler
from faster_whisper import WhisperModel

PORT=int(os.getenv('TRANSCRIBE_PORT','${TRANSCRIBE_PORT}'))
MODEL_SIZE=os.getenv('WHISPER_MODEL_SIZE','${MODEL_SIZE}')
DEVICE=os.getenv('WHISPER_DEVICE','${DEVICE}')
COMPUTE=os.getenv('WHISPER_COMPUTE_TYPE','${COMPUTE_TYPE}')
ALLOWED_ORIGIN=os.getenv('TRANSCRIBE_ALLOWED_ORIGIN','${ALLOWED_ORIGIN}')
LANGUAGE=os.getenv('WHISPER_LANGUAGE','${LANGUAGE}')

print(f'[transcribe] Loading model {MODEL_SIZE} ({DEVICE}/{COMPUTE})...')
model=WhisperModel(MODEL_SIZE, device=DEVICE, compute_type=COMPUTE)
print(f'[transcribe] Model loaded.')
print(f'[transcribe] Language: {LANGUAGE} (auto = auto-detect)')
print(f'[transcribe] Listening on http://127.0.0.1:{PORT}')

def to_wav(src, dst):
    subprocess.check_call([
      'gst-launch-1.0','-q','filesrc',f'location={src}','!','decodebin','!','audioconvert','!','audioresample','!','wavenc','!','filesink',f'location={dst}'
    ])

class H(BaseHTTPRequestHandler):
    def _cors(self):
      self.send_header('Access-Control-Allow-Origin',ALLOWED_ORIGIN)
      self.send_header('Vary','Origin')
      self.send_header('Access-Control-Allow-Methods','POST, OPTIONS')
      self.send_header('Access-Control-Allow-Headers','Content-Type')
    def do_OPTIONS(self):
      self.send_response(204); self._cors(); self.end_headers()
    def do_POST(self):
      if self.path != '/transcribe':
        self.send_response(404); self.end_headers(); return
      n=int(self.headers.get('Content-Length','0'))
      b=self.rfile.read(n)
      with tempfile.TemporaryDirectory() as d:
        src=os.path.join(d,'in.bin'); wav=os.path.join(d,'in.wav')
        open(src,'wb').write(b)
        try:
          to_wav(src,wav)
          lang_arg={'language': LANGUAGE} if LANGUAGE != 'auto' else {}
          segs,info=model.transcribe(wav, **lang_arg)
          text=' '.join(s.text.strip() for s in segs).strip()
          out=json.dumps({'text':text}).encode()
          self.send_response(200); self._cors(); self.send_header('Content-Type','application/json'); self.end_headers(); self.wfile.write(out)
        except Exception as e:
          out=json.dumps({'error':str(e)}).encode()
          self.send_response(500); self._cors(); self.send_header('Content-Type','application/json'); self.end_headers(); self.wfile.write(out)

HTTPServer(('127.0.0.1',PORT),H).serve_forever()
PY
chmod +x "$VOICE_DIR/transcribe-server.py"

cat > "$SERVICE_FILE" <<UNIT
[Unit]
Description=OpenClaw Voice Transcription Server (faster-whisper)
After=network.target

[Service]
Type=simple
Environment=TRANSCRIBE_PORT=${TRANSCRIBE_PORT}
Environment=WHISPER_MODEL_SIZE=${MODEL_SIZE}
Environment=WHISPER_DEVICE=${DEVICE}
Environment=WHISPER_COMPUTE_TYPE=${COMPUTE_TYPE}
Environment=TRANSCRIBE_ALLOWED_ORIGIN=${ALLOWED_ORIGIN}
Environment=WHISPER_LANGUAGE=${LANGUAGE}
ExecStart=${VENV}/bin/python ${VOICE_DIR}/transcribe-server.py
Restart=always
RestartSec=2

[Install]
WantedBy=default.target
UNIT

systemctl --user daemon-reload
systemctl --user enable --now openclaw-transcribe.service
systemctl --user restart openclaw-transcribe.service

echo "deploy:ok workspace=${WORKSPACE} model=${MODEL_SIZE} port=${TRANSCRIBE_PORT}"
```

### scripts/status.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

systemctl --user is-active openclaw-transcribe.service
curl -s -o /tmp/fws-health.json -w 'http:%{http_code}\n' http://127.0.0.1:18790/transcribe -X POST -H 'Content-Type: application/octet-stream' --data-binary 'x'
head -c 200 /tmp/fws-health.json || true
echo
```

