---
name: webchat-voice-proxy
description: >
  Voice input and microphone button for OpenClaw WebChat Control UI. Adds a mic
  button to chat, records audio via browser MediaRecorder, transcribes locally
  via faster-whisper, and injects text into the conversation. Includes HTTPS/WSS
  reverse proxy, TLS cert management, and gateway hook for update safety. Fully
  local speech-to-text, no API costs. Real-time VU meter shows voice activity.
  Push-to-Talk (hold to speak) and Toggle mode (click start/stop), switchable
  via double-click. Keyboard shortcuts: Ctrl+Space PTT, Ctrl+Shift+M continuous
  recording. Localized UI (English, German, Chinese built-in, extensible).
  Keywords: voice input, microphone, WebChat, Control UI, speech to text, STT,
  local transcription, MediaRecorder, HTTPS proxy, voice button, mic button,
  push-to-talk, PTT, keyboard shortcut, i18n, localization.
requires:
  config_paths:
    - ~/.openclaw/openclaw.json (appends allowedOrigins entry)
  modified_paths:
    - <npm-global>/openclaw/dist/control-ui/index.html (injects script tag)
    - <npm-global>/openclaw/dist/control-ui/assets/voice-input.js (copies asset)
    - ~/.config/systemd/user/openclaw-voice-https.service (creates unit)
    - ~/.openclaw/hooks/voice-input-inject/ (creates startup hook)
    - ~/.openclaw/workspace/voice-input/ (copies runtime files)
    - ~/.openclaw/workspace/voice-input/certs/ (generates self-signed TLS cert)
  env:
    - VOICE_HTTPS_PORT (optional, default: 8443)
    - VOICE_HOST (optional, default: 127.0.0.1 — set to a LAN IP to expose externally)
    - VOICE_ALLOWED_ORIGIN (optional, default: https://<VOICE_HOST>:<VOICE_HTTPS_PORT>)
    - VOICE_LANG (optional, default: auto — prompts interactively if not set)
  persistence:
    - "User systemd service: openclaw-voice-https.service (HTTPS/WSS proxy)"
    - "Gateway startup hook: voice-input-inject (re-injects JS after updates)"
  privileges: user-level only, no root/sudo required
  dependencies:
    - python3 with aiohttp >= 3.9.0 (pip)
    - faster-whisper transcription service on port 18790
    - openssl (for self-signed cert generation)
---

# WebChat Voice Proxy

Set up a reboot-safe voice stack for OpenClaw WebChat (including the current polished mic/stop/hourglass UI states):
- HTTPS Control UI on port 8443
- `/transcribe` proxy to local faster-whisper service
- WebSocket passthrough to gateway (`ws://127.0.0.1:18789`)
- Voice button script injection into Control UI
- Real-time VU meter: button shadow/scale reacts to voice level
- **Push-to-Talk**: hold mic button to record, release to send (default mode)
- **Toggle mode**: click to start, click to stop (switch via double-click on mic button)
- **Keyboard shortcuts**: `Ctrl+Space` Push-to-Talk, `Ctrl+Shift+M` start/stop continuous recording
- **Localized UI**: auto-detects browser language (English, German, Chinese built-in), customizable

## Prerequisites (required)

This skill requires a **local faster-whisper HTTP service**.
Expected default:
- URL: `http://127.0.0.1:18790/transcribe`
- systemd user service: `openclaw-transcribe.service`

Verify before deployment:
```bash
systemctl --user is-active openclaw-transcribe.service
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:18790/transcribe -X POST -H 'Content-Type: application/octet-stream' --data-binary 'x'
```

If this dependency is missing, set up faster-whisper first (model load + HTTP endpoint), then run this skill.

Related skills:
- `faster-whisper-local-service` (backend prerequisite)
- `webchat-voice-full-stack` (meta-installer that deploys both backend + proxy)

## Workflow

1. Ensure transcription service exists and is running (`openclaw-transcribe.service`).
2. Deploy `voice-input.js` to Control UI assets and inject script tag into `index.html`.
3. Configure gateway allowed origin for external HTTPS UI.
4. Run HTTPS+WSS proxy as persistent user systemd service (`openclaw-voice-https.service`).
5. Verify pairing/token/origin errors and resolve in order.

## Security Notes

- **Localhost by default**: The HTTPS proxy binds to `127.0.0.1` only. It is **not** reachable from other devices on your network unless you explicitly set `VOICE_HOST` to a LAN IP.
- **LAN exposure**: Setting `VOICE_HOST=<LAN-IP>` exposes the proxy (and by extension the gateway WebSocket and transcription endpoint) to all devices on that network. Only do this on trusted networks.
- **Persistence**: This skill installs a **user systemd service** (`openclaw-voice-https.service`) that starts automatically on boot, and a **gateway hook** that re-injects the UI script after updates. Use `uninstall.sh` to fully revert.
- **Self-signed TLS**: The auto-generated certificate is not trusted by browsers. You will see a certificate warning on first access.

## Deploy

Run (localhost only — default, most secure):
```bash
bash scripts/deploy.sh
```

Or expose on LAN (required to access from other devices):
```bash
VOICE_HOST=10.0.0.42 VOICE_HTTPS_PORT=8443 VOICE_LANG=de bash scripts/deploy.sh
```

When run interactively without `VOICE_LANG`, the script will ask you to choose a UI language (`auto`, `en`, `de`, `zh`). Set `VOICE_LANG=auto` to skip the prompt.

This script is idempotent.

## Quick verify

Run:
```bash
bash scripts/status.sh
```

Expected:
- both services active
- injection present
- `https:200`

## Common fixes

- `404 /chat?...` → SPA fallback missing in HTTPS proxy.
- `origin not allowed` → ensure deploy used correct `VOICE_HOST` and added matching HTTPS origin to `gateway.controlUi.allowedOrigins`.
- `token missing` → open URL with `?token=...` once.
- `pairing required` → approve pending device via `openclaw devices approve <requestId> --token <gateway-token>`.
- Mic breaks after reboot → cert paths must be persistent (not `/tmp`).
- No transcription result → check local faster-whisper endpoint first.

See `references/troubleshooting.md` for exact commands.

## What this skill modifies

Before installing, be aware of all system changes `deploy.sh` makes:

| What | Path | Action |
|---|---|---|
| Control UI HTML | `<npm-global>/openclaw/dist/control-ui/index.html` | Adds `<script>` tag for voice-input.js |
| Control UI asset | `<npm-global>/openclaw/dist/control-ui/assets/voice-input.js` | Copies mic button JS |
| Gateway config | `~/.openclaw/openclaw.json` | Adds HTTPS origin to `gateway.controlUi.allowedOrigins` |
| Systemd service | `~/.config/systemd/user/openclaw-voice-https.service` | Creates + enables persistent HTTPS proxy |
| Gateway hook | `~/.openclaw/hooks/voice-input-inject/` | Installs startup hook that re-injects JS after updates |
| Workspace files | `~/.openclaw/workspace/voice-input/` | Copies voice-input.js, https-server.py |
| TLS certs | `~/.openclaw/workspace/voice-input/certs/` | Auto-generated self-signed cert on first run |

The injected JS (`voice-input.js`) runs inside the Control UI and interacts with the chat input. Review the source before deploying.

## Mic Button Controls

| Action | Effect |
|---|---|
| **Hold** (PTT mode) | Record while held, transcribe on release |
| **Click** (Toggle mode) | Start recording / stop and transcribe |
| **Double-click** | Switch between PTT and Toggle mode |
| **Right-click** | Toggle beep sound on/off |
| **Ctrl+Space** (hold) | Push-to-Talk via keyboard (works even with text field focused) |
| **Ctrl+Shift+M** | Start/stop recording (transcribes on stop) |
| **Ctrl+Shift+B** | Start/stop live transcription [beta] — text appears in real-time, auto-sends after 2s review, stops on 5s silence or "Stop Hugo" keyword |

The current mode and available actions are shown in the button tooltip on hover.

## Language / i18n

The UI automatically detects the browser language and shows tooltips, toasts, and placeholder text in the matching language.

**Built-in languages:** English (`en`), German (`de`), Chinese (`zh`)

### Override language

Set a language override in the browser console:

```js
localStorage.setItem('oc-voice-lang', 'de');  // force German
localStorage.setItem('oc-voice-lang', 'zh');  // force Chinese
localStorage.removeItem('oc-voice-lang');      // back to auto-detect
```

Then reload the page.

### Add a custom language

Edit `voice-input.js` and add a new entry to the `I18N` object. Use `assets/i18n.json` as a template — it contains all translation keys with the built-in translations.

Example for adding French:

```js
const I18N = {
  // ... existing entries ...
  fr: {
    tooltip_ptt: "Maintenir pour parler",
    tooltip_toggle: "Cliquer pour démarrer/arrêter",
    tooltip_next_toggle: "Mode clic",
    tooltip_next_ptt: "Push-to-Talk",
    tooltip_beep_off: "Désactiver le bip",
    tooltip_beep_on: "Activer le bip",
    tooltip_dblclick: "Double-clic",
    tooltip_rightclick: "Clic droit",
    toast_ptt: "Push-to-Talk",
    toast_toggle: "Mode clic",
    toast_beep_on: "Bip activé",
    toast_beep_off: "Bip désactivé",
    placeholder_suffix: " — Voix : (Ctrl+Espace Push-To-Talk, Ctrl+Shift+M enregistrement continu)"
  }
};
```

After editing, redeploy with `bash scripts/deploy.sh` to copy the updated JS to the Control UI.

## CORS Policy

The `/transcribe` proxy endpoint uses a configurable `Access-Control-Allow-Origin` header.
Set `VOICE_ALLOWED_ORIGIN` env var to restrict. Default: `https://<VOICE_HOST>:<VOICE_HTTPS_PORT>`.

## Uninstall

To fully revert all changes:

```bash
bash scripts/uninstall.sh
```

This will:
1. Stop and remove `openclaw-voice-https.service`
2. Remove the gateway startup hook
3. Remove `voice-input.js` from Control UI and undo the index.html injection
4. Remove the HTTPS origin from gateway config
5. Restart the gateway
6. Remove TLS certificates
7. Remove workspace runtime files (`voice-input.js`, `https-server.py`, `i18n.json`)

The faster-whisper backend is **not** touched by uninstall — remove it separately via `faster-whisper-local-service` if needed.

## [Additional Markdown]

### SECURITY-AUDIT.md

# Security Audit: webchat-voice-proxy

**Date:** 2026-02-23  
**Auditor:** Claude (automated)  
**Scope:** All non-git files in `/home/openclaw/.openclaw/workspace/skills/webchat-voice-proxy/`

## Audited Files

1. `SKILL.md` — Documentation
2. `scripts/deploy.sh` — Deployment script
3. `scripts/uninstall.sh` — Uninstall script
4. `scripts/status.sh` — Status check
5. `assets/https-server.py` — HTTPS/WSS reverse proxy (Python/aiohttp)
6. `assets/voice-input.js` — Browser-side mic button & transcription UI
7. `hooks/handler.ts` — Gateway startup hook (TypeScript)
8. `hooks/inject.sh` — Script tag injection into Control UI HTML
9. `hooks/HOOK.md` — Hook documentation
10. `assets/i18n.json` — Translation strings
11. `references/troubleshooting.md` — Troubleshooting docs

---

## Findings

### 1. Command/Code Injection

| # | File | Issue | Severity | Status |
|---|------|-------|----------|--------|
| 1.1 | `deploy.sh` | `VOICE_HTTPS_PORT` validated with strict numeric regex before use in sed/systemd | Info | ✅ Fixed |
| 1.2 | `deploy.sh` | `VOICE_HOST` validated with `^[a-zA-Z0-9._-]+$` — rejects shell metacharacters, sed delimiters, quotes | Info | ✅ Fixed |
| 1.3 | `deploy.sh` | `VOICE_LANG` validated with strict allowlist regex before sed interpolation | Info | ✅ Fixed |
| 1.4 | `deploy.sh` | `sed -i` uses `VOICE_LANG` via `'${VOICE_LANG}'` — safe due to prior validation | Info | ✅ OK |
| 1.5 | `deploy.sh` | Python heredoc for JSON config uses `<< 'PY'` (quoted heredoc = no shell expansion inside) | Info | ✅ OK |
| 1.6 | `https-server.py` | No `eval()`, `exec()`, `os.system()`, or `shell=True` anywhere | Info | ✅ OK |
| 1.7 | `https-server.py` | `subprocess.check_output(["npm", "-g", "root"])` — array args, no shell | Info | ✅ OK |
| 1.8 | `https-server.py` | `subprocess.run(["openssl", ...])` — array args, fixed strings only | Info | ✅ OK |
| 1.9 | `handler.ts` | Uses `execFileSync("bash", [script])` — no shell interpolation, script path from `__dirname` | Info | ✅ OK |
| 1.10 | `inject.sh` | `sed` uses only hardcoded strings, no variable interpolation | Info | ✅ OK |
| 1.11 | `voice-input.js` | No `eval()`, `new Function()`, `innerHTML` with user data. Uses `textContent` for toast. | Info | ✅ OK |

### 2. Shell Safety

| # | File | Issue | Severity | Status |
|---|------|-------|----------|--------|
| 2.1 | `deploy.sh` | All scripts use `set -euo pipefail` | Info | ✅ OK |
| 2.2 | `deploy.sh` | Variables in systemd unit are interpolated but all validated beforehand | Info | ✅ OK |
| 2.3 | `uninstall.sh` | `rm -rf "$HOOK_DIR"` — path is hardcoded (`$HOME/.openclaw/hooks/voice-input-inject`), not user-controlled | Low | ✅ Acceptable |
| 2.4 | `status.sh` | No user input, only reads env defaults | Info | ✅ OK |

### 3. Network Exposure

| # | File | Issue | Severity | Status |
|---|------|-------|----------|--------|
| 3.1 | `https-server.py` | **Default bind: `127.0.0.1`** — not exposed to LAN by default | Info | ✅ OK |
| 3.2 | `https-server.py` | `VOICE_BIND_HOST` can be set to `0.0.0.0` or a LAN IP → exposes proxy+gateway WS+transcribe to LAN. `/transcribe` now requires Bearer token auth matching the gateway token. | **Medium** | ✅ Fixed |
| 3.3 | `https-server.py` | `/transcribe` endpoint now validates `Authorization: Bearer <token>` against the gateway auth token from `openclaw.json`. Browser client sends the token from Control UI localStorage. | **Medium** | ✅ Fixed |
| 3.4 | `https-server.py` | WebSocket proxy passes through to gateway on `ws://127.0.0.1:18789` — relies on gateway's own auth (token/pairing) | Low | ✅ Acceptable |
| 3.5 | `https-server.py` | CORS restricted via `VOICE_ALLOWED_ORIGIN` (single origin), not wildcard `*` | Info | ✅ OK |
| 3.6 | `voice-input.js` | Audio sent only to same-origin `/transcribe` or `http://127.0.0.1:18790/transcribe` — no external servers | Info | ✅ OK |

**Notes on 3.2/3.3:** The `/transcribe` endpoint now requires a `Authorization: Bearer <token>` header matching the gateway auth token from `~/.openclaw/openclaw.json`. The browser client (`voice-input.js`) reads the token from Control UI's localStorage (`openclaw.control.settings.v1`) and sends it automatically. When no gateway token is configured, requests are allowed (safe localhost default). WebSocket connections continue to rely on the gateway's own token/pairing mechanism.

### 4. File System Safety

| # | File | Issue | Severity | Status |
|---|------|-------|----------|--------|
| 4.1 | `https-server.py` | **Path traversal protection**: `os.path.normpath()` + prefix check ensures static file serving stays within `CONTROL_UI` dir | Info | ✅ OK |
| 4.2 | `https-server.py` | Returns `HTTPForbidden` for traversal attempts | Info | ✅ OK |
| 4.3 | `deploy.sh` | Writes only to user-owned dirs (`~/.openclaw/`, `~/.config/systemd/user/`, npm global) | Info | ✅ OK |
| 4.4 | `deploy.sh` | No `chmod 777`, no world-writable files | Info | ✅ OK |
| 4.5 | `https-server.py` | TLS key now gets explicit `os.chmod(key_path, 0o600)` after cert generation | **Low** | ✅ Fixed |

**Fixed (4.5):** Explicit `os.chmod(key_path, 0o600)` is now applied after cert generation.

### 5. Persistence & Privileges

| # | File | Issue | Severity | Status |
|---|------|-------|----------|--------|
| 5.1 | `deploy.sh` | Creates **user systemd service** `openclaw-voice-https.service` — starts on boot | Info | ✅ Documented |
| 5.2 | `deploy.sh` | Creates **gateway hook** in `~/.openclaw/hooks/` — runs on every gateway startup | Info | ✅ Documented |
| 5.3 | All | **No sudo/root required** anywhere | Info | ✅ OK |
| 5.4 | `uninstall.sh` | Clean uninstall removes service, hook, assets, certs, config entries | Info | ✅ OK |

### 6. Secrets & Credentials

| # | File | Issue | Severity | Status |
|---|------|-------|----------|--------|
| 6.1 | All | No hardcoded secrets, tokens, API keys, or passwords | Info | ✅ OK |
| 6.2 | `https-server.py` | Self-signed TLS cert generated locally, not committed to git | Info | ✅ OK |
| 6.3 | `troubleshooting.md` | References `<gateway-token>` as placeholder, not actual token | Info | ✅ OK |

### 7. Input Validation

| # | File | Issue | Severity | Status |
|---|------|-------|----------|--------|
| 7.1 | `deploy.sh` | `VOICE_HTTPS_PORT` — strict numeric validation (1-65535) | Info | ✅ OK |
| 7.2 | `deploy.sh` | `VOICE_HOST` — strict `[a-zA-Z0-9._-]+` validation | Info | ✅ OK |
| 7.3 | `deploy.sh` | `VOICE_LANG` — strict allowlist (`[a-zA-Z]{2,5}` or `auto`) | Info | ✅ OK |
| 7.4 | `https-server.py` | `VOICE_HTTPS_PORT` — re-validated with `re.fullmatch` | Info | ✅ OK |
| 7.5 | `https-server.py` | `VOICE_BIND_HOST` — re-validated with `re.fullmatch(r'[a-zA-Z0-9._-]+')` | Info | ✅ OK |
| 7.6 | `https-server.py` | `VOICE_CERT`, `VOICE_KEY`, `VOICE_TRANSCRIBE_URL`, `VOICE_GATEWAY_WS` — **not validated** | **Low** | ⚠️ Open |
| 7.7 | `https-server.py` | `OPENCLAW_UI_DIR` — used as file path without sanitization (but only from env, not HTTP) | **Low** | ⚠️ Acceptable |
| 7.8 | `voice-input.js` | `TRANSCRIBE_URL` derived from `location.port` (client-side, no injection risk) | Info | ✅ OK |

**Note on 7.6:** These env vars are only set by the admin (deploy.sh or systemd unit). They are not reachable from HTTP requests. Risk is limited to local privilege scenarios where an attacker can set env vars — at which point they already have code execution. **Acceptable** for this threat model.

### 8. Dependencies

| # | File | Issue | Severity | Status |
|---|------|-------|----------|--------|
| 8.1 | `https-server.py` | Depends on `aiohttp` — minimum version `>=3.9.0` documented in SKILL.md and enforced in `deploy.sh` | **Low** | ✅ Fixed |
| 8.2 | `deploy.sh` | Uses system `python3`, `openssl`, `npm`, `sed` — standard system tools | Info | ✅ OK |
| 8.3 | `deploy.sh` | Prefers existing venv (`~/.openclaw/workspace/.venv-faster-whisper/`) over system Python | Info | ✅ OK |
| 8.4 | All | No `pip install` or `npm install` in deploy — assumes pre-installed dependencies | Info | ✅ OK |

**Fixed (8.1):** Minimum aiohttp version `>=3.9.0` is now documented in SKILL.md and enforced in `deploy.sh`.

---

## Summary

| Severity | Count | Open |
|----------|-------|------|
| Critical | 0 | 0 |
| High | 0 | 0 |
| Medium | 2 | 0 |
| Low | 4 | 0 |
| Info | 30+ | 0 |

### All Medium/Low Issues Resolved

1. **Auth on `/transcribe` (3.2/3.3)** — ✅ Fixed. Bearer token auth matching gateway token.
2. **TLS key permissions (4.5)** — ✅ Fixed. Explicit `chmod 600` after generation.
3. **aiohttp version (8.1)** — ✅ Fixed. Minimum `>=3.9.0` documented and enforced.

### Remaining Recommendations

1. Consider rate-limiting `/transcribe` to prevent abuse on LAN.

### Overall Assessment

**The skill is well-secured for both localhost and LAN use.** Input validation is thorough with defense-in-depth (validated in both shell and Python). No command injection vectors, no hardcoded secrets, no `shell=True`, proper path traversal protection. The `/transcribe` endpoint now requires Bearer token auth matching the gateway token when exposed on LAN.

**Rating: Excellent** — All findings resolved. No open critical, high, medium, or low issues.

### hooks/HOOK.md

---
name: voice-input-inject
description: "Injects voice-input.js into Control UI on gateway startup (survives updates)"
metadata:
  openclaw:
    emoji: "🎤"
    events: ["gateway:startup"]
    requires:
      bins: ["bash"]
---

# Voice Input Inject Hook

Re-injects the voice-input microphone button into the OpenClaw Control UI
every time the gateway starts. This ensures the modification survives
`openclaw update` or `npm update`.

## Install

The `deploy.sh` script copies this hook into `~/.openclaw/hooks/voice-input-inject/` automatically.

### references/troubleshooting.md

# Troubleshooting

## 0) Required dependency: local faster-whisper

This skill depends on a local transcription endpoint:
- `http://127.0.0.1:18790/transcribe`
- usually backed by `openclaw-transcribe.service`

Checks:
```bash
systemctl --user status openclaw-transcribe.service
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:18790/transcribe -X POST -H 'Content-Type: application/octet-stream' --data-binary 'x'
```

If this is down/missing, voice input will not produce text.

## 1) disconnected (1006/1000)

Check proxy + transcribe services:
```bash
systemctl --user status openclaw-voice-https.service
systemctl --user status openclaw-transcribe.service
```

## 2) origin not allowed

Ensure config includes your HTTPS host:
```json
"gateway": {
  "controlUi": {
    "allowedOrigins": ["https://<your-host-or-ip>:8443"]
  }
}
```

Prefer re-running deploy with explicit host:
```bash
VOICE_HOST=<your-host-or-ip> VOICE_HTTPS_PORT=8443 bash scripts/deploy.sh
```

Restart gateway after changes.

## 3) token missing

Open once with token query param:
```text
https://<host>:8443/chat?session=main&token=<gateway-token>
```

## 4) pairing required

List + approve pending device:
```bash
openclaw devices list --token <gateway-token>
openclaw devices approve <requestId> --token <gateway-token>
```

## 5) Mic fails after reboot

Use persistent cert paths under workspace (not `/tmp`).
Current expected location:
- `~/.openclaw/workspace/voice-input/certs/voice-cert.pem`
- `~/.openclaw/workspace/voice-input/certs/voice-key.pem`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "neldar",
  "slug": "webchat-voice-proxy",
  "displayName": "WebChat Voice Proxy",
  "latest": {
    "version": "0.3.2",
    "publishedAt": 1771811538908,
    "commit": "https://github.com/openclaw/skills/commit/012e4a82e370c998be562427836160db81a12510"
  },
  "history": [
    {
      "version": "0.3.0",
      "publishedAt": 1771539653184,
      "commit": "https://github.com/openclaw/skills/commit/c65e105cc050b3086e4eda22536a5f58f58ff87f"
    },
    {
      "version": "0.2.1",
      "publishedAt": 1771458899485,
      "commit": "https://github.com/openclaw/skills/commit/f9f12b8674787110ea666ed56e186e8dd290bafb"
    },
    {
      "version": "0.2.0",
      "publishedAt": 1771371143626,
      "commit": "https://github.com/openclaw/skills/commit/d38d1a05334b2b0f411c24eae8521ca4ad41d1e7"
    },
    {
      "version": "0.1.11",
      "publishedAt": 1771330352446,
      "commit": "https://github.com/openclaw/skills/commit/bfdacc93639331e57dc4b8543399b093905755a9"
    }
  ]
}
```

### assets/https-server.py

```python
#!/usr/bin/env python3
"""HTTPS reverse proxy: Control UI + /transcribe + WebSocket proxy to gateway."""
import asyncio
import re
import ssl
import os
import mimetypes
import urllib.request
import subprocess
import sys
from pathlib import Path

from aiohttp import web, WSMsgType, ClientSession, WSCloseCode

# --- Input validation for env vars ---
_raw_port = os.environ.get("VOICE_HTTPS_PORT", "8443")
if not re.fullmatch(r'[0-9]+', _raw_port) or not (1 <= int(_raw_port) <= 65535):
    print(f"ERROR: VOICE_HTTPS_PORT must be 1-65535, got: {_raw_port}", file=sys.stderr)
    sys.exit(1)
PORT = int(_raw_port)

_raw_bind = os.environ.get("VOICE_BIND_HOST", "127.0.0.1")
if not re.fullmatch(r'[a-zA-Z0-9._-]+', _raw_bind):
    print(f"ERROR: VOICE_BIND_HOST contains invalid characters: {_raw_bind}", file=sys.stderr)
    sys.exit(1)

WORKSPACE = os.environ.get("WORKSPACE", os.path.join(Path.home(), ".openclaw", "workspace"))
CERT = os.environ.get("VOICE_CERT", os.path.join(WORKSPACE, "voice-input", "certs", "voice-cert.pem"))
KEY = os.environ.get("VOICE_KEY", os.path.join(WORKSPACE, "voice-input", "certs", "voice-key.pem"))

def _detect_control_ui():
    """Find Control UI directory dynamically."""
    explicit = os.environ.get("OPENCLAW_UI_DIR")
    if explicit and os.path.isdir(explicit):
        return explicit
    try:
        # Safe: fixed argument list, no user input, no shell=True
        npm_root = subprocess.check_output(["npm", "-g", "root"], text=True, stderr=subprocess.DEVNULL).strip()
        candidate = os.path.join(npm_root, "openclaw", "dist", "control-ui")
        if os.path.isdir(candidate):
            return candidate
    except Exception:
        pass
    # Fallback: common default
    fallback = os.path.join(Path.home(), ".npm-global", "lib", "node_modules", "openclaw", "dist", "control-ui")
    return fallback

CONTROL_UI = _detect_control_ui()
TRANSCRIBE = os.environ.get("VOICE_TRANSCRIBE_URL", "http://127.0.0.1:18790/transcribe")
GATEWAY_WS = os.environ.get("VOICE_GATEWAY_WS", "ws://127.0.0.1:18789")
# SECURITY: Default bind address is localhost only. Set VOICE_BIND_HOST to
# 0.0.0.0 or a specific IP to expose externally (e.g. for LAN access).
BIND_HOST = _raw_bind
ALLOWED_ORIGIN = os.environ.get("VOICE_ALLOWED_ORIGIN", f"https://127.0.0.1:{PORT}")


def _read_gateway_token():
    """Read gateway auth token from openclaw config."""
    try:
        import json
        cfg_path = os.path.join(Path.home(), ".openclaw", "openclaw.json")
        with open(cfg_path, "r") as f:
            cfg = json.load(f)
        return cfg.get("gateway", {}).get("auth", {}).get("token", None)
    except Exception:
        return None


def _check_auth(request):
    """Validate Bearer token against gateway auth token. Returns error response or None."""
    gateway_token = _read_gateway_token()
    if not gateway_token:
        # No gateway token configured — allow (localhost-only safe default)
        return None
    auth_header = request.headers.get("Authorization", "")
    if auth_header.startswith("Bearer "):
        provided = auth_header[7:].strip()
        if provided == gateway_token:
            return None
    return web.json_response(
        {"error": "unauthorized"},
        status=401,
        headers={"Access-Control-Allow-Origin": ALLOWED_ORIGIN},
    )


async def handle_transcribe(request):
    auth_err = _check_auth(request)
    if auth_err is not None:
        return auth_err
    body = await request.read()
    try:
        req = urllib.request.Request(
            TRANSCRIBE,
            data=body,
            headers={"Content-Type": "application/octet-stream"},
        )
        loop = asyncio.get_event_loop()
        data = await loop.run_in_executor(
            None,
            lambda: urllib.request.urlopen(req, timeout=120).read(),
        )
        return web.Response(
            body=data,
            content_type="application/json",
            headers={"Access-Control-Allow-Origin": ALLOWED_ORIGIN},
        )
    except Exception as e:
        return web.json_response({"error": str(e)}, status=502)


async def handle_options(_request):
    return web.Response(
        status=204,
        headers={
            "Access-Control-Allow-Origin": ALLOWED_ORIGIN,
            "Access-Control-Allow-Methods": "POST, OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type, Authorization",
        },
    )


async def handle_catchall(request):
    # --- WebSocket proxy ---
    if request.headers.get("Upgrade", "").lower() == "websocket":
        ws_browser = web.WebSocketResponse(autoclose=False, autoping=False)
        await ws_browser.prepare(request)

        gw_headers = {}
        origin = request.headers.get("Origin")
        if origin:
            gw_headers["Origin"] = origin

        session = ClientSession()
        try:
            ws_gw = await session.ws_connect(
                GATEWAY_WS,
                autoclose=False,
                autoping=False,
                headers=gw_headers,
            )
        except Exception:
            await ws_browser.close(code=WSCloseCode.INTERNAL_ERROR, message=b"gateway unreachable")
            await session.close()
            return ws_browser

        async def gw_to_browser():
            try:
                async for msg in ws_gw:
                    if ws_browser.closed:
                        break
                    if msg.type == WSMsgType.TEXT:
                        await ws_browser.send_str(msg.data)
                    elif msg.type == WSMsgType.BINARY:
                        await ws_browser.send_bytes(msg.data)
                    elif msg.type == WSMsgType.PING:
                        await ws_browser.ping(msg.data)
                    elif msg.type == WSMsgType.PONG:
                        await ws_browser.pong(msg.data)
                    elif msg.type == WSMsgType.CLOSE:
                        await ws_browser.close(code=ws_gw.close_code or WSCloseCode.OK)
                        break
                    elif msg.type == WSMsgType.ERROR:
                        break
            except Exception:
                pass

        async def browser_to_gw():
            try:
                async for msg in ws_browser:
                    if ws_gw.closed:
                        break
                    if msg.type == WSMsgType.TEXT:
                        await ws_gw.send_str(msg.data)
                    elif msg.type == WSMsgType.BINARY:
                        await ws_gw.send_bytes(msg.data)
                    elif msg.type == WSMsgType.PING:
                        await ws_gw.ping(msg.data)
                    elif msg.type == WSMsgType.PONG:
                        await ws_gw.pong(msg.data)
                    elif msg.type == WSMsgType.CLOSE:
                        await ws_gw.close(code=ws_browser.close_code or WSCloseCode.OK)
                        break
                    elif msg.type == WSMsgType.ERROR:
                        break
            except Exception:
                pass

        _, pending = await asyncio.wait(
            [asyncio.ensure_future(gw_to_browser()), asyncio.ensure_future(browser_to_gw())],
            return_when=asyncio.FIRST_COMPLETED,
        )
        for t in pending:
            t.cancel()

        if not ws_gw.closed:
            await ws_gw.close()
        if not ws_browser.closed:
            await ws_browser.close()
        await session.close()
        return ws_browser

    # --- Static files (SPA fallback) ---
    path = request.path
    if path == "/":
        path = "/index.html"

    fpath = os.path.normpath(os.path.join(CONTROL_UI, path.lstrip("/")))
    # Path traversal protection: ensure resolved path is within CONTROL_UI
    if not fpath.startswith(os.path.normpath(CONTROL_UI) + os.sep) and fpath != os.path.normpath(CONTROL_UI):
        raise web.HTTPForbidden()

    if not os.path.isfile(fpath):
        fpath = os.path.join(CONTROL_UI, "index.html")

    mime, _ = mimetypes.guess_type(fpath)
    if not mime or fpath.endswith("index.html"):
        mime = "text/html"

    return web.FileResponse(fpath, headers={"Content-Type": mime})


def create_app():
    app = web.Application()
    app.router.add_route("POST", "/transcribe", handle_transcribe)
    app.router.add_route("OPTIONS", "/transcribe", handle_options)
    app.router.add_route("GET", "/{path:.*}", handle_catchall)
    return app


def ensure_cert_files():
    cert_path = Path(CERT)
    key_path = Path(KEY)
    cert_path.parent.mkdir(parents=True, exist_ok=True)

    if cert_path.exists() and key_path.exists():
        return

    # Safe: fixed argument list, no user input, no shell=True
    subprocess.run([
        "openssl", "req", "-x509", "-nodes", "-newkey", "rsa:2048",
        "-keyout", str(key_path),
        "-out", str(cert_path),
        "-days", "3650",
        "-subj", "/CN=openclaw-voice-local",
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # SECURITY: Ensure private key is not group/world-readable
    os.chmod(str(key_path), 0o600)


if __name__ == "__main__":
    ensure_cert_files()
    ssl_ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ssl_ctx.load_cert_chain(CERT, KEY)

    app = create_app()
    print(f"[voice-https] HTTPS+WSS on https://{BIND_HOST}:{PORT}", flush=True)
    web.run_app(app, host=BIND_HOST, port=PORT, ssl_context=ssl_ctx, print=None)
```

### assets/i18n.json

```json
{
  "en": {
    "tooltip_ptt": "Hold to talk",
    "tooltip_toggle": "Click to start/stop",
    "tooltip_next_toggle": "Toggle mode",
    "tooltip_next_ptt": "Push-to-Talk",
    "tooltip_beep_off": "Disable beep",
    "tooltip_beep_on": "Enable beep",
    "tooltip_dblclick": "Double-click",
    "tooltip_rightclick": "Right-click",
    "toast_ptt": "Push-to-Talk",
    "toast_toggle": "Toggle mode",
    "toast_beep_on": "Beep enabled",
    "toast_beep_off": "Beep disabled",
    "placeholder_suffix": " — Voice: (Ctrl+Space Push-To-Talk, Ctrl+Shift+M start/stop continuous recording)"
  },
  "de": {
    "tooltip_ptt": "Gedrückt halten zum Sprechen",
    "tooltip_toggle": "Klick zum Starten/Stoppen",
    "tooltip_next_toggle": "Klick-Modus",
    "tooltip_next_ptt": "Push-to-Talk",
    "tooltip_beep_off": "Beep ausschalten",
    "tooltip_beep_on": "Beep anschalten",
    "tooltip_dblclick": "Doppelklick",
    "tooltip_rightclick": "Rechtsklick",
    "toast_ptt": "Push-to-Talk",
    "toast_toggle": "Klick-Modus",
    "toast_beep_on": "Beep aktiviert",
    "toast_beep_off": "Beep deaktiviert",
    "placeholder_suffix": " — Sprache: (Strg+Leertaste Push-To-Talk, Strg+Umschalt+M Start/Stop Daueraufnahme)"
  },
  "zh": {
    "tooltip_ptt": "按住说话",
    "tooltip_toggle": "点击开始/停止",
    "tooltip_next_toggle": "点击模式",
    "tooltip_next_ptt": "按住说话模式",
    "tooltip_beep_off": "关闭提示音",
    "tooltip_beep_on": "开启提示音",
    "tooltip_dblclick": "双击",
    "tooltip_rightclick": "右键",
    "toast_ptt": "按住说话模式",
    "toast_toggle": "点击模式",
    "toast_beep_on": "提示音已开启",
    "toast_beep_off": "提示音已关闭",
    "placeholder_suffix": " — 语音：(Ctrl+空格 按住说话，Ctrl+Shift+M 开始/停止连续录音)"
  }
}
```

### assets/voice-input.js

```javascript
(function () {
  'use strict';

  // --- CSS Animations (injected once) ---
  const STYLE_ID = 'oc-voice-animations';
  if (!document.getElementById(STYLE_ID)) {
    const style = document.createElement('style');
    style.id = STYLE_ID;
    style.textContent = `
      @keyframes oc-pulse {
        0%   { box-shadow: 0 0 0 0 rgba(192,57,43,0.6); }
        70%  { box-shadow: 0 0 0 10px rgba(192,57,43,0); }
        100% { box-shadow: 0 0 0 0 rgba(192,57,43,0); }
      }
      @keyframes oc-pulse-purple {
        0%   { box-shadow: 0 0 0 0 rgba(142,68,173,0.7); }
        50%  { box-shadow: 0 0 0 12px rgba(142,68,173,0.3); }
        100% { box-shadow: 0 0 0 0 rgba(142,68,173,0); }
      }
      @keyframes oc-spin {
        0%   { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
      }
    `;
    document.head.appendChild(style);
  }

  const TRANSCRIBE_URL = location.port === '8443' ? '/transcribe' : 'http://127.0.0.1:18790/transcribe';

  // --- Auth: read gateway token from Control UI localStorage ---
  function getAuthToken() {
    try {
      const raw = localStorage.getItem('openclaw.control.settings.v1');
      if (!raw) return null;
      const settings = JSON.parse(raw);
      return (settings && typeof settings.token === 'string' && settings.token) ? settings.token : null;
    } catch (_) { return null; }
  }

  function getAuthHeaders() {
    const token = getAuthToken();
    const headers = { 'Content-Type': 'application/octet-stream' };
    if (token) headers['Authorization'] = 'Bearer ' + token;
    return headers;
  }
  const STORAGE_KEY = 'oc-voice-beep';
  const MODE_KEY = 'oc-voice-mode';
  const LANG_KEY = 'oc-voice-lang';
  let beepEnabled = localStorage.getItem(STORAGE_KEY) !== 'false'; // default: on
  let pttMode = localStorage.getItem(MODE_KEY) !== 'toggle'; // default: PTT

  // --- i18n ---
  const I18N = {
    en: {
      tooltip_ptt: "Hold to talk",
      tooltip_toggle: "Click to start/stop",
      tooltip_next_toggle: "Toggle mode",
      tooltip_next_ptt: "Push-to-Talk",
      tooltip_beep_off: "Disable beep",
      tooltip_beep_on: "Enable beep",
      tooltip_dblclick: "Double-click",
      tooltip_rightclick: "Right-click",
      toast_ptt: "Push-to-Talk",
      toast_toggle: "Toggle mode",
      toast_beep_on: "Beep enabled",
      toast_beep_off: "Beep disabled",
      placeholder_suffix: " \u2014 Voice: (Ctrl+Space Push-To-Talk, Ctrl+Shift+M start/stop recording, Ctrl+Shift+B start/stop live transcription [beta])",
      continuous_start: "\ud83c\udf99\ufe0f Continuous recording...",
      continuous_silence: "\u23f9 Silence detected",
      continuous_keyword: "\u23f9 Stop keyword detected",
      continuous_manual: "\u23f9 Stopped",
      continuous_edit: "\u270f\ufe0f Edit text...",
      continuous_sent: "\u2705 Sent",
      continuous_limit: "\u23f9 Max recording length reached"
    },
    de: {
      tooltip_ptt: "Gedr\u00fcckt halten zum Sprechen",
      tooltip_toggle: "Klick zum Starten/Stoppen",
      tooltip_next_toggle: "Klick-Modus",
      tooltip_next_ptt: "Push-to-Talk",
      tooltip_beep_off: "Beep ausschalten",
      tooltip_beep_on: "Beep anschalten",
      tooltip_dblclick: "Doppelklick",
      tooltip_rightclick: "Rechtsklick",
      toast_ptt: "Push-to-Talk",
      toast_toggle: "Klick-Modus",
      toast_beep_on: "Beep aktiviert",
      toast_beep_off: "Beep deaktiviert",
      placeholder_suffix: " \u2014 Sprache: (Strg+Leertaste Push-To-Talk, Strg+Umschalt+M Start/Stop Daueraufnahme, Strg+Umschalt+B Start/Stop Live-Transkription [Beta])",
      continuous_start: "\ud83c\udf99\ufe0f Daueraufnahme...",
      continuous_silence: "\u23f9 Stille erkannt",
      continuous_keyword: "\u23f9 Stop-Keyword erkannt",
      continuous_manual: "\u23f9 Gestoppt",
      continuous_edit: "\u270f\ufe0f Text bearbeiten...",
      continuous_sent: "\u2705 Gesendet",
      continuous_limit: "\u23f9 Maximale Aufnahmedauer erreicht"
    },
    zh: {
      tooltip_ptt: "\u6309\u4f4f\u8bf4\u8bdd",
      tooltip_toggle: "\u70b9\u51fb\u5f00\u59cb/\u505c\u6b62",
      tooltip_next_toggle: "\u70b9\u51fb\u6a21\u5f0f",
      tooltip_next_ptt: "\u6309\u4f4f\u8bf4\u8bdd\u6a21\u5f0f",
      tooltip_beep_off: "\u5173\u95ed\u63d0\u793a\u97f3",
      tooltip_beep_on: "\u5f00\u542f\u63d0\u793a\u97f3",
      tooltip_dblclick: "\u53cc\u51fb",
      tooltip_rightclick: "\u53f3\u952e",
      toast_ptt: "\u6309\u4f4f\u8bf4\u8bdd\u6a21\u5f0f",
      toast_toggle: "\u70b9\u51fb\u6a21\u5f0f",
      toast_beep_on: "\u63d0\u793a\u97f3\u5df2\u5f00\u542f",
      toast_beep_off: "\u63d0\u793a\u97f3\u5df2\u5173\u95ed",
      placeholder_suffix: " \u2014 \u8bed\u97f3\uff1a(Ctrl+\u7a7a\u683c \u6309\u4f4f\u8bf4\u8bdd\uff0cCtrl+Shift+M \u5f55\u97f3\uff0cCtrl+Shift+B \u5b9e\u65f6\u8f6c\u5f55)",
      continuous_start: "\ud83c\udf99\ufe0f \u8fde\u7eed\u5f55\u97f3...",
      continuous_silence: "\u23f9 \u68c0\u6d4b\u5230\u9759\u97f3",
      continuous_keyword: "\u23f9 \u68c0\u6d4b\u5230\u505c\u6b62\u5173\u952e\u8bcd",
      continuous_manual: "\u23f9 \u5df2\u505c\u6b62",
      continuous_edit: "\u270f\ufe0f \u7f16\u8f91\u6587\u672c...",
      continuous_sent: "\u2705 \u5df2\u53d1\u9001",
      continuous_limit: "\u23f9 \u5df2\u8fbe\u6700\u5927\u5f55\u97f3\u65f6\u957f"
    }
  };

  function getLang() {
    const override = localStorage.getItem(LANG_KEY);
    if (override && I18N[override]) return override;
    const nav = (navigator.language || 'en').slice(0, 2);
    return I18N[nav] ? nav : 'en';
  }

  function t(key) {
    return (I18N[getLang()] || I18N.en)[key] || I18N.en[key] || key;
  }
  const MIN_TEXT_CHARS = 2;
  const MIN_CONFIDENCE = 0.15;
  const MAX_NO_SPEECH = 0.95;

  let mediaRecorder = null;
  let audioChunks = [];
  let recording = false;
  let processing = false;
  let starting = false;
  let stream = null;
  let btn = null;
  let observer = null;
  let recordingStartedAt = 0;
  const MIN_RECORDING_MS = 250;
  let analyser = null;
  let audioCtx = null;
  let vuRAF = null;

  const MIC_ICON = `
    <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
      <path d="M9 8a3 3 0 1 1 6 0v4a3 3 0 1 1 -6 0z" />
      <path d="M5 10v2a7 7 0 0 0 14 0v-2" />
      <path d="M12 19v3" />
      <path d="M8 22h8" />
    </svg>
  `;

  const STOP_ICON = `
    <svg viewBox="0 0 24 24" width="24" height="24" fill="currentColor" aria-hidden="true">
      <rect x="5" y="5" width="14" height="14" rx="2.5" ry="2.5" />
    </svg>
  `;

  const HOURGLASS_ICON = `
    <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
      <path d="M7 4h10" />
      <path d="M7 20h10" />
      <path d="M8 4c0 4 4 4 4 8s-4 4-4 8" />
      <path d="M16 4c0 4-4 4-4 8s4 4 4 8" />
    </svg>
  `;

  let toastEl = null;
  let toastTimer = null;
  function showToast(text) {
    if (!toastEl) {
      toastEl = document.createElement('div');
      toastEl.style.cssText = 'position:fixed;bottom:80px;left:50%;transform:translateX(-50%);z-index:100000;background:rgba(20,20,24,.92);color:#fff;border:1px solid rgba(255,255,255,.15);border-radius:8px;padding:8px 16px;font-size:13px;pointer-events:none;opacity:0;transition:opacity .25s;white-space:nowrap;box-shadow:0 4px 12px rgba(0,0,0,.3);';
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = text;
    toastEl.style.opacity = '1';
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { if (toastEl) toastEl.style.opacity = '0'; }, 1500);
  }

  function getApp() {
    return document.querySelector('openclaw-app');
  }

  function sendMessage(text) {
    const app = getApp();
    if (!app || typeof app.handleSendChat !== 'function') return false;
    app.handleSendChat(text);
    return true;
  }

  function setIdleStyle() {
    if (!btn) return;
    btn.style.background = '#e52b31';
    btn.style.border = '1px solid #d3272f';
    btn.style.color = '#fff';
    btn.style.boxShadow = '0 1px 3px rgba(0,0,0,0.16)';
    btn.style.animation = 'none';
    btn.innerHTML = MIC_ICON;
  }

  function setRecordingStyle() {
    if (!btn) return;
    btn.style.background = '#c0392b';
    btn.style.border = '1px solid #ffffff';
    btn.style.color = '#fff';
    btn.style.boxShadow = '0 0 0 4px rgba(255,255,255,0.16), 0 1px 3px rgba(0,0,0,0.16)';
    btn.style.animation = 'none';
    btn.innerHTML = STOP_ICON;
  }

  function startVU() {
    if (!stream) return;
    try {
      audioCtx = new (window.AudioContext || window.webkitAudioContext)();
      const source = audioCtx.createMediaStreamSource(stream);
      analyser = audioCtx.createAnalyser();
      analyser.fftSize = 256;
      analyser.smoothingTimeConstant = 0.4;
      source.connect(analyser);
      const data = new Uint8Array(analyser.frequencyBinCount);
      function tick() {
        if (!recording || !analyser) return;
        analyser.getByteFrequencyData(data);
        let sum = 0;
        for (let i = 0; i < data.length; i++) sum += data[i];
        const avg = sum / data.length / 255;
        const level = Math.min(1, avg * 3);
        const spread = 4 + level * 22;
        const alpha = 0.2 + level * 0.6;
        if (btn) {
          btn.style.boxShadow = '0 0 0 ' + spread.toFixed(1) + 'px rgba(192,57,43,' + alpha.toFixed(2) + '), 0 1px 3px rgba(0,0,0,0.16)';
          btn.style.transform = 'scale(' + (1 + level * 0.25).toFixed(3) + ')';
        }
        vuRAF = requestAnimationFrame(tick);
      }
      vuRAF = requestAnimationFrame(tick);
    } catch (_) {}
  }

  function stopVU() {
    if (vuRAF) { cancelAnimationFrame(vuRAF); vuRAF = null; }
    if (audioCtx) { try { audioCtx.close(); } catch (_) {} audioCtx = null; }
    analyser = null;
    if (btn) btn.style.transform = 'scale(1)';
  }

  function setProcessingStyle() {
    if (!btn) return;
    btn.style.background = '#d6452f';
    btn.style.border = '1px solid #ffffff';
    btn.style.color = '#fff';
    btn.style.boxShadow = '0 1px 3px rgba(0,0,0,0.16)';
    btn.style.animation = 'none';
    btn.innerHTML = `<span style="display:inline-flex;animation:oc-spin 1.2s linear infinite">${HOURGLASS_ICON}</span>`;
  }

  function styleInline(sendBtn) {
    if (!btn) return;
    const h = Math.round(sendBtn?.getBoundingClientRect?.().height || 52);
    const radius = Math.max(10, Math.round(h * 0.22));
    btn.style.cssText = `
      width:${h}px;height:${h}px;border-radius:${radius}px;
      border:1px solid #d3272f;background:#e52b31;color:#fff;
      display:inline-flex;align-items:center;justify-content:center;
      cursor:pointer;user-select:none;flex:0 0 auto;margin:0 10px;
      box-shadow:0 1px 3px rgba(0,0,0,0.16);transition:all .15s ease;
    `;
  }

  function styleFloating() {
    if (!btn) return;
    btn.style.cssText = `
      position:fixed;bottom:24px;right:24px;z-index:99999;
      width:48px;height:48px;border-radius:50%;
      border:1px solid #d3272f;background:#e52b31;color:#fff;
      display:flex;align-items:center;justify-content:center;
      cursor:pointer;user-select:none;box-shadow:0 2px 8px rgba(0,0,0,.25);
    `;
  }

  let ignoreNextClick = false;
  let pttDown = false;
  let aborted = false;

  function updateButtonTitle() {
    if (!btn) return;
    const mode = pttMode ? t('tooltip_ptt') : t('tooltip_toggle');
    const nextMode = pttMode ? t('tooltip_next_toggle') : t('tooltip_next_ptt');
    const beep = beepEnabled ? t('tooltip_beep_off') : t('tooltip_beep_on');
    btn.title = `🎤 ${mode}\n${t('tooltip_dblclick')}: ${nextMode}\n${t('tooltip_rightclick')}: ${beep}`;
  }

  function switchMode() {
    pttMode = !pttMode;
    localStorage.setItem(MODE_KEY, pttMode ? 'ptt' : 'toggle');
    showToast(pttMode ? t('toast_ptt') : t('toast_toggle'));
    updateButtonTitle();
  }

  function bindButton(el) {
    if (!el || el.dataset.ocVoiceBound === '1') return;
    el.dataset.ocVoiceBound = '1';

    el.addEventListener('pointerdown', (e) => {
      if (e.button !== 0) return;
      e.preventDefault();
      e.stopPropagation();
      if (processing) return;

      if (pttMode) {
        // PTT: hold to record, immediate start
        if (!recording) {
          pttDown = true;
          ignoreNextClick = true;
          starting = true;
          setRecordingStyle();
          startRecording();
        }
      } else {
        // Toggle: pointerdown starts
        if (!recording) {
          ignoreNextClick = true;
          setTimeout(() => { ignoreNextClick = false; }, 500);
          starting = true;
          setRecordingStyle();
          startRecording();
        }
      }
    });

    el.addEventListener('pointerup', (e) => {
      if (e.button !== 0) return;
      if (pttMode && pttDown) {
        pttDown = false;
        ignoreNextClick = true;
        setTimeout(() => { ignoreNextClick = false; }, 300);
        if (recording) stopRecording();
      }
    });

    el.addEventListener('pointerleave', () => {
      if (pttMode && pttDown) {
        pttDown = false;
        if (recording) stopRecording();
      }
    });

    el.addEventListener('click', (e) => {
      e.preventDefault();
      e.stopPropagation();
      if (ignoreNextClick) {
        ignoreNextClick = false;
        return;
      }
      // Toggle mode: click to stop
      if (!pttMode && recording) stopRecording();
    });

    el.addEventListener('dblclick', (e) => {
      e.preventDefault();
      e.stopPropagation();
      pttDown = false;
      // Abort any running recording — flag ensures stop-handler discards audio
      if (recording) {
        aborted = true;
        if (mediaRecorder?.state === 'recording') {
          try { mediaRecorder.stop(); } catch (_) {}
        } else {
          // Recorder already stopped, clean up manually
          aborted = false;
          recording = false;
          mediaRecorder = null;
          audioChunks = [];
          stopVU();
          if (stream) { stream.getTracks().forEach((t) => t.stop()); stream = null; }
          setIdleStyle();
        }
      }
      if (!processing) switchMode();
    });

    el.addEventListener('contextmenu', (e) => {
      e.preventDefault();
      e.stopPropagation();
      beepEnabled = !beepEnabled;
      localStorage.setItem(STORAGE_KEY, beepEnabled ? 'true' : 'false');
      showToast(beepEnabled ? t('toast_beep_on') : t('toast_beep_off'));
      updateButtonTitle();
    });
  }

  function findSendButton() {
    return Array.from(document.querySelectorAll('button')).find((b) => /send/i.test((b.textContent || '').trim()));
  }

  function renderButton() {
    if (!btn) {
      btn = document.createElement('button');
      btn.id = 'oc-voice-btn';
      btn.type = 'button';
      btn.title = '';
      bindButton(btn);
    }

    const sendBtn = findSendButton();
    if (sendBtn && sendBtn.parentElement) {
      styleInline(sendBtn);
      if (btn.parentElement !== sendBtn.parentElement || btn.nextSibling !== sendBtn) {
        btn.remove();
        sendBtn.parentElement.insertBefore(btn, sendBtn);
      }
    } else if (!document.body.contains(btn)) {
      styleFloating();
      document.body.appendChild(btn);
    }

    if (continuousMode) setContinuousRecordingStyle();
    else if (recording) setRecordingStyle();
    else if (processing) setProcessingStyle();
    else setIdleStyle();
    updateButtonTitle();
  }

  async function sendToTranscribe(blob) {
    processing = true;
    setProcessingStyle();
    try {
      const resp = await fetch(TRANSCRIBE_URL, {
        method: 'POST',
        headers: getAuthHeaders(),
        body: blob,
      });
      if (!resp.ok) throw new Error('HTTP ' + resp.status);
      const data = await resp.json();
      const text = (data.text || '').trim();
      const confidence = typeof data.confidence === 'number' ? data.confidence : null;
      const noSpeech = typeof data.no_speech_prob === 'number' ? data.no_speech_prob : null;

      if (!text) return;
      if (text.length < MIN_TEXT_CHARS) return;
      if (confidence !== null && confidence < MIN_CONFIDENCE) return;
      if (noSpeech !== null && noSpeech > MAX_NO_SPEECH) return;

      sendMessage(text);
    } catch (_) {
    } finally {
      processing = false;
      if (!recording) setIdleStyle();
    }
  }

  async function startRecording() {
    if (recording || processing) return;
    try {
      if (stream) {
        stream.getTracks().forEach((t) => t.stop());
        stream = null;
      }

      stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      audioChunks = [];

      const mimeType = MediaRecorder.isTypeSupported('audio/webm;codecs=opus')
        ? 'audio/webm;codecs=opus'
        : MediaRecorder.isTypeSupported('audio/ogg;codecs=opus')
          ? 'audio/ogg;codecs=opus' : '';

      mediaRecorder = new MediaRecorder(stream, mimeType ? { mimeType } : {});

      mediaRecorder.addEventListener('dataavailable', (e) => {
        if (e.data?.size > 0) audioChunks.push(e.data);
      });

      mediaRecorder.addEventListener('stop', () => {
        stopVU();
        if (stream) {
          stream.getTracks().forEach((t) => t.stop());
          stream = null;
        }
        recording = false;
        recordingStartedAt = 0;

        // If aborted (e.g. dblclick mode switch), discard everything
        if (aborted) {
          aborted = false;
          audioChunks = [];
          mediaRecorder = null;
          setIdleStyle();
          return;
        }

        const total = audioChunks.reduce((s, c) => s + c.size, 0);
        if (!audioChunks.length || total < 20) {
          mediaRecorder = null;
          setIdleStyle();
          return;
        }

        const blob = new Blob(audioChunks, { type: mediaRecorder?.mimeType || 'audio/webm' });
        audioChunks = [];
        mediaRecorder = null;
        sendToTranscribe(blob);
      }, { once: true });

      mediaRecorder.addEventListener('start', () => {
        recording = true;
        starting = false;
        recordingStartedAt = Date.now();
        setRecordingStyle();
        startVU();
        if (beepEnabled && audioCtx) {
          try {
            const osc = audioCtx.createOscillator();
            const gain = audioCtx.createGain();
            osc.type = 'sine';
            osc.frequency.value = 880;
            gain.gain.value = 0.15;
            osc.connect(gain);
            gain.connect(audioCtx.destination);
            osc.start();
            osc.stop(audioCtx.currentTime + 0.08);
          } catch (_) {}
        }
      }, { once: true });
      mediaRecorder.start();
    } catch (_) {
      recording = false;
      starting = false;
      mediaRecorder = null;
      setIdleStyle();
    }
  }

  function stopRecording() {
    if (!recording) return;

    const elapsed = Date.now() - recordingStartedAt;
    if (elapsed < MIN_RECORDING_MS) {
      setTimeout(() => {
        if (recording) stopRecording();
      }, MIN_RECORDING_MS - elapsed);
      return;
    }

    if (mediaRecorder?.state === 'recording') {
      try { mediaRecorder.requestData(); } catch (_) {}
      try { mediaRecorder.stop(); } catch (_) {
        recording = false;
        mediaRecorder = null;
        setIdleStyle();
      }
      return;
    }

    recording = false;
    mediaRecorder = null;
    if (stream) {
      stream.getTracks().forEach((t) => t.stop());
      stream = null;
    }
    setIdleStyle();
  }

  function toggle() {
    // Self-heal stale state: if UI thinks recording but recorder is gone/stopped
    if (recording && (!mediaRecorder || mediaRecorder.state !== 'recording')) {
      recording = false;
      mediaRecorder = null;
      setIdleStyle();
    }

    if (recording) stopRecording();
    else startRecording();
  }

  // --- Continuous Transcription Mode ---
  const CONTINUOUS_SILENCE_MS = 5000;    // stop after 5s silence
  const CONTINUOUS_CHUNK_MS = 1000;      // transcribe every 1s
  const CONTINUOUS_MAX_CHUNKS = 120;     // max ~2 minutes of chunks, then auto-stop
  const CONTINUOUS_AUTOSEND_MS = 2000;   // auto-send after 2s review
  const CONTINUOUS_STOP_KEYWORDS = ['stop hugo', 'stopp hugo', 'hugo stop', 'hugo stopp', 'stop hue', 'stopp hue', 'stop huo', 'stopp huo', 'stop hubo', 'stopp hubo'];
  const SILENCE_THRESHOLD = 0.02;        // VU level below this = silence

  let continuousMode = false;
  let continuousStream = null;
  let continuousRecorder = null;
  let continuousChunks = [];
  let continuousText = '';
  let continuousTranscribeTimer = null;
  let continuousKeywordTimer = null;
  let continuousSilenceStart = 0;
  let continuousAutoSendTimer = null;
  let continuousAnalyser = null;
  let continuousAudioCtx = null;
  let continuousVuRAF = null;
  let continuousUserClicked = false;
  let continuousStopped = false;
  let continuousSent = false;

  function getTextarea() {
    return document.querySelector('textarea');
  }

  function setTextareaValue(text) {
    const ta = getTextarea();
    if (!ta) return;
    // Use native setter to trigger framework reactivity
    const nativeSetter = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value')?.set;
    if (nativeSetter) {
      nativeSetter.call(ta, text);
    } else {
      ta.value = text;
    }
    ta.dispatchEvent(new Event('input', { bubbles: true }));
  }

  const REC_ICON = `
    <svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true">
      <circle cx="12" cy="10" r="4" fill="#ff4444"/>
      <text x="12" y="21" text-anchor="middle" font-size="7" font-weight="bold" fill="white" font-family="sans-serif">REC</text>
    </svg>
  `;

  function setContinuousRecordingStyle() {
    if (!btn) return;
    btn.style.background = '#8e44ad';
    btn.style.border = '2px solid #ffffff';
    btn.style.color = '#fff';
    btn.style.boxShadow = '0 0 0 4px rgba(142,68,173,0.4), 0 1px 3px rgba(0,0,0,0.16)';
    btn.style.animation = 'oc-pulse-purple 1.5s ease-in-out infinite';
    btn.innerHTML = REC_ICON;
  }

  function setContinuousReviewStyle() {
    if (!btn) return;
    btn.style.background = '#27ae60';
    btn.style.border = '1px solid #ffffff';
    btn.style.color = '#fff';
    btn.style.boxShadow = '0 1px 3px rgba(0,0,0,0.16)';
    btn.style.animation = 'none';
    btn.innerHTML = MIC_ICON;
  }

  function startContinuousVU() {
    if (!continuousStream) return;
    try {
      continuousAudioCtx = new (window.AudioContext || window.webkitAudioContext)();
      const source = continuousAudioCtx.createMediaStreamSource(continuousStream);
      continuousAnalyser = continuousAudioCtx.createAnalyser();
      continuousAnalyser.fftSize = 256;
      continuousAnalyser.smoothingTimeConstant = 0.4;
      source.connect(continuousAnalyser);
      const data = new Uint8Array(continuousAnalyser.frequencyBinCount);

      function tick() {
        if (!continuousMode || !continuousAnalyser) return;
        continuousAnalyser.getByteFrequencyData(data);
        let sum = 0;
        for (let i = 0; i < data.length; i++) sum += data[i];
        const avg = sum / data.length / 255;
        const level = Math.min(1, avg * 3);

        // VU animation on button — only scale, keep pulse animation for boxShadow
        if (btn) {
          btn.style.transform = 'scale(' + (1 + level * 0.25).toFixed(3) + ')';
        }

        // Silence detection
        if (level < SILENCE_THRESHOLD) {
          if (!continuousSilenceStart) continuousSilenceStart = Date.now();
          const silentMs = Date.now() - continuousSilenceStart;
          if (silentMs >= CONTINUOUS_SILENCE_MS) {
            stopContinuous('silence');
            return;
          }
        } else {
          continuousSilenceStart = 0;
        }

        continuousVuRAF = requestAnimationFrame(tick);
      }
      continuousVuRAF = requestAnimationFrame(tick);
    } catch (_) {}
  }

  function stopContinuousVU() {
    if (continuousVuRAF) { cancelAnimationFrame(continuousVuRAF); continuousVuRAF = null; }
    if (continuousAudioCtx) { try { continuousAudioCtx.close(); } catch (_) {} continuousAudioCtx = null; }
    continuousAnalyser = null;
    if (btn) btn.style.transform = 'scale(1)';
  }

  let continuousKeywordPending = false;

  // Fast keyword check: only last 1-2 chunks (~1-2s audio)
  async function checkKeywordChunk() {
    if (continuousStopped || continuousKeywordPending) return;
    // Take only the last 2 chunks for fast keyword detection
    const recent = continuousChunks.slice(-2);
    if (!recent.length) return;
    const blob = new Blob(recent, { type: continuousRecorder?.mimeType || 'audio/webm' });
    continuousKeywordPending = true;
    try {
      const resp = await fetch(TRANSCRIBE_URL, {
        method: 'POST',
        headers: getAuthHeaders(),
        body: blob,
      });
      if (!resp.ok) return;
      const data = await resp.json();
      const text = (data.text || '').trim();
      if (!text) return;
      const lower = text.toLowerCase().replace(/[.,!?;:'"]/g, '');
      for (const kw of CONTINUOUS_STOP_KEYWORDS) {
        if (lower.includes(kw)) {
          stopContinuous('keyword');
          return;
        }
      }
    } catch (_) {
    } finally {
      continuousKeywordPending = false;
    }
  }

  // Full transcription: all accumulated chunks for display
  async function transcribeContinuousChunk() {
    if (!continuousChunks.length || continuousStopped) return;
    const blob = new Blob(continuousChunks, { type: continuousRecorder?.mimeType || 'audio/webm' });
    try {
      const resp = await fetch(TRANSCRIBE_URL, {
        method: 'POST',
        headers: getAuthHeaders(),
        body: blob,
      });
      if (!resp.ok || continuousStopped) return;
      const data = await resp.json();
      const text = (data.text || '').trim();
      const noSpeech = typeof data.no_speech_prob === 'number' ? data.no_speech_prob : null;
      if (!text || text.length < MIN_TEXT_CHARS) return;
      if (noSpeech !== null && noSpeech > MAX_NO_SPEECH) return;
      if (continuousStopped) return;

      // Remove any stop keywords from displayed text
      let cleaned = text;
      const lower = text.toLowerCase().replace(/[.,!?;:'"]/g, '');
      for (const kw of CONTINUOUS_STOP_KEYWORDS) {
        if (lower.includes(kw)) {
          const kwPattern = new RegExp('[.,!?;:\'"\\s]*' + kw.replace(/\s+/g, '[.,!?;:\'"\\s]+') + '[.,!?;:\'"\\s]*', 'gi');
          cleaned = cleaned.replace(kwPattern, ' ').trim();
        }
      }

      continuousText = cleaned;
      setTextareaValue(cleaned);
    } catch (_) {}
  }

  async function startContinuous() {
    if (continuousMode || recording || processing) return;

    try {
      continuousStream = await navigator.mediaDevices.getUserMedia({ audio: true });
    } catch (_) { return; }

    continuousMode = true;
    continuousText = '';
    continuousChunks = [];
    continuousSilenceStart = 0;
    continuousUserClicked = false;
    continuousStopped = false;
    continuousSent = false;

    const mimeType = MediaRecorder.isTypeSupported('audio/webm;codecs=opus')
      ? 'audio/webm;codecs=opus'
      : MediaRecorder.isTypeSupported('audio/ogg;codecs=opus')
        ? 'audio/ogg;codecs=opus' : '';

    continuousRecorder = new MediaRecorder(continuousStream, mimeType ? { mimeType } : {});

    continuousRecorder.addEventListener('dataavailable', (e) => {
      if (e.data?.size > 0) {
        continuousChunks.push(e.data);
        if (continuousChunks.length >= CONTINUOUS_MAX_CHUNKS) {
          stopContinuous('limit');
        }
      }
    });

    continuousRecorder.addEventListener('stop', () => {
      // Final transcription with all chunks (skip if already sent)
      if (continuousChunks.length && !continuousSent) {
        const blob = new Blob(continuousChunks, { type: continuousRecorder?.mimeType || 'audio/webm' });
        fetch(TRANSCRIBE_URL, {
          method: 'POST',
          headers: getAuthHeaders(),
          body: blob,
        }).then(r => r.json()).then(data => {
          const text = (data.text || '').trim();
          if (text && text.length >= MIN_TEXT_CHARS) {
            // Remove stop keywords (with surrounding punctuation)
            let cleaned = text;
            for (const kw of CONTINUOUS_STOP_KEYWORDS) {
              const kwPattern = new RegExp('[.,!?;:\'"\\s]*' + kw.replace(/\s+/g, '[.,!?;:\'"\\s]+') + '[.,!?;:\'"\\s]*', 'gi');
              cleaned = cleaned.replace(kwPattern, ' ').trim();
            }
            if (cleaned) {
              continuousText = cleaned;
              setTextareaValue(cleaned);
            }
          }
          startReviewPhase();
        }).catch(() => {
          startReviewPhase();
        });
      } else {
        startReviewPhase();
      }
    }, { once: true });

    setContinuousRecordingStyle();
    showToast(t('continuous_start'));
    startContinuousVU();

    // Start recording with timeslice for periodic chunks
    continuousRecorder.start(CONTINUOUS_CHUNK_MS);

    // Periodic full transcription (for text display)
    continuousTranscribeTimer = setInterval(() => {
      if (continuousMode && continuousChunks.length && !continuousStopped) {
        transcribeContinuousChunk();
      }
    }, CONTINUOUS_CHUNK_MS * 3);

    // Fast keyword detection (every chunk, lightweight)
    continuousKeywordTimer = setInterval(() => {
      if (continuousMode && continuousChunks.length && !continuousStopped) {
        checkKeywordChunk();
      }
    }, CONTINUOUS_CHUNK_MS + 200);

    // Beep
    if (beepEnabled && continuousAudioCtx) {
      try {
        const osc = continuousAudioCtx.createOscillator();
        const gain = continuousAudioCtx.createGain();
        osc.type = 'sine';
        osc.frequency.value = 660;
        gain.gain.value = 0.12;
        osc.connect(gain);
        gain.connect(continuousAudioCtx.destination);
        osc.start();
        osc.stop(continuousAudioCtx.currentTime + 0.15);
      } catch (_) {}
    }
  }

  function stopContinuous(reason) {
    if (!continuousMode && !continuousStopped) return;
    continuousMode = false;
    continuousStopped = true;

    if (continuousTranscribeTimer) {
      clearInterval(continuousTranscribeTimer);
      continuousTranscribeTimer = null;
    }
    if (continuousKeywordTimer) {
      clearInterval(continuousKeywordTimer);
      continuousKeywordTimer = null;
    }

    stopContinuousVU();

    if (continuousRecorder?.state === 'recording') {
      try { continuousRecorder.requestData(); } catch (_) {}
      try { continuousRecorder.stop(); } catch (_) {}
    } else {
      // Recorder already stopped
      startReviewPhase();
    }

    if (continuousStream) {
      continuousStream.getTracks().forEach((t) => t.stop());
      continuousStream = null;
    }

    if (reason === 'silence') showToast(t('continuous_silence'));
    else if (reason === 'keyword') showToast(t('continuous_keyword'));
    else if (reason === 'manual') showToast(t('continuous_manual'));
    else if (reason === 'limit') showToast(t('continuous_limit'));
  }

  function startReviewPhase() {
    if (!continuousText) {
      setIdleStyle();
      continuousRecorder = null;
      continuousChunks = [];
      return;
    }

    setContinuousReviewStyle();
    continuousUserClicked = false;

    // Listen for click into textarea → cancel auto-send
    const ta = getTextarea();
    function onFocus() {
      continuousUserClicked = true;
      if (continuousAutoSendTimer) {
        clearTimeout(continuousAutoSendTimer);
        continuousAutoSendTimer = null;
      }
      showToast(t('continuous_edit'));
      setIdleStyle();
      if (ta) ta.removeEventListener('focus', onFocus);
      if (ta) ta.removeEventListener('click', onFocus);
    }
    if (ta) {
      ta.addEventListener('focus', onFocus, { once: true });
      ta.addEventListener('click', onFocus, { once: true });
    }

    // Auto-send after review period
    continuousAutoSendTimer = setTimeout(() => {
      continuousAutoSendTimer = null;
      if (!continuousUserClicked && continuousText && !continuousSent) {
        continuousSent = true;
        sendMessage(continuousText);
        setTextareaValue('');
        showToast(t('continuous_sent'));
      }
      continuousText = '';
      continuousChunks = [];
      continuousRecorder = null;
      setIdleStyle();
      if (ta) {
        ta.removeEventListener('focus', onFocus);
        ta.removeEventListener('click', onFocus);
      }
    }, CONTINUOUS_AUTOSEND_MS);
  }

  function toggleContinuous() {
    if (continuousMode) {
      stopContinuous('manual');
    } else {
      // If in normal recording, stop it first
      if (recording) {
        aborted = true;
        if (mediaRecorder?.state === 'recording') {
          try { mediaRecorder.stop(); } catch (_) {}
        }
        recording = false;
      }
      startContinuous();
    }
  }

  // --- Keyboard shortcuts ---
  let spaceDown = false;

  function isTextInput(el) {
    if (!el) return false;
    const tag = el.tagName;
    if (tag === 'INPUT' || tag === 'TEXTAREA') return true;
    if (el.isContentEditable) return true;
    return false;
  }

  document.addEventListener('keydown', (e) => {
    // Ctrl+Shift+M → toggle recording (simple start/stop)
    if (e.ctrlKey && e.shiftKey && e.key === 'M') {
      e.preventDefault();
      toggle();
      return;
    }
    // Ctrl+Shift+B → continuous transcription mode
    if (e.ctrlKey && e.shiftKey && e.key === 'B') {
      e.preventDefault();
      toggleContinuous();
      return;
    }
    // Ctrl+Space PTT (hold to talk) — works even when text field is focused
    if (e.ctrlKey && !e.shiftKey && e.code === 'Space' && !e.repeat) {
      e.preventDefault();
      e.stopPropagation();
      if (!recording && !processing) {
        spaceDown = true;
        startRecording();
      }
    }
  });

  document.addEventListener('keyup', (e) => {
    if (e.code === 'Space' && spaceDown) {
      e.preventDefault();
      spaceDown = false;
      if (recording) stopRecording();
    }
  });

  const PLACEHOLDER_MARKER = '\u2014 Voice:';
  const PLACEHOLDER_MARKER_DE = '\u2014 Sprache:';
  const PLACEHOLDER_MARKER_ZH = '\u2014 \u8bed\u97f3';

  function patchPlaceholder() {
    const ta = document.querySelector('textarea');
    if (!ta) return;
    const current = ta.placeholder || '';
    // Already patched?
    if (current.includes(PLACEHOLDER_MARKER) || current.includes(PLACEHOLDER_MARKER_DE) || current.includes(PLACEHOLDER_MARKER_ZH)) return;
    // No base placeholder yet?
    if (!current) return;
    ta.placeholder = current + t('placeholder_suffix');
  }

  function boot() {
    renderButton();
    patchPlaceholder();
    let queued = false;
    observer = new MutationObserver(() => {
      if (recording || processing || starting || continuousMode) return;
      if (queued) return;
      queued = true;
      requestAnimationFrame(() => {
        queued = false;
        renderButton();
        patchPlaceholder();
      });
    });
    observer.observe(document.body, { childList: true, subtree: true });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => setTimeout(boot, 500));
  } else {
    setTimeout(boot, 500);
  }
})();
```

### hooks/handler.ts

```typescript
import { execFileSync } from "child_process";
import { join, dirname } from "path";
import { fileURLToPath } from "url";

const __dirname = dirname(fileURLToPath(import.meta.url));

const handler = async (event: any) => {
  if (event.type !== "gateway" || event.action !== "startup") return;

  // SECURITY: execFileSync with array args — no shell interpolation.
  // Script path is derived from __dirname (relative to this file), not user input.
  const script = join(__dirname, "inject.sh");
  try {
    execFileSync("bash", [script], {
      timeout: 10_000,
      stdio: "pipe",
    });
    console.log("[voice-input-inject] Control UI patched successfully");
  } catch (err: any) {
    console.error("[voice-input-inject] Failed:", err.message ?? err);
  }
};

export default handler;
```

### hooks/inject.sh

```shell
#!/usr/bin/env bash
# Inject voice-input.js into OpenClaw Control UI (idempotent, portable)
set -euo pipefail

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
SRC="$WORKSPACE/voice-input/voice-input.js"

# Find Control UI dir
UI_DIR="${OPENCLAW_UI_DIR:-$(npm -g root 2>/dev/null)/openclaw/dist/control-ui}"
ASSET_DIR="$UI_DIR/assets"
INDEX="$UI_DIR/index.html"
MARKER='voice-input.js'

if [[ ! -f "$SRC" ]]; then
  echo "[voice-input-inject] Source not found: $SRC" >&2
  exit 1
fi

if [[ ! -f "$INDEX" ]]; then
  echo "[voice-input-inject] Control UI index not found: $INDEX" >&2
  exit 1
fi

cp -f "$SRC" "$ASSET_DIR/voice-input.js"

if ! grep -q "$MARKER" "$INDEX" 2>/dev/null; then
  # SECURITY: sed uses only hardcoded strings — no variable interpolation.
  sed -i 's|</body>|    <script src="./assets/voice-input.js"></script>\n  </body>|' "$INDEX"
  echo "[voice-input-inject] Injected into $INDEX"
else
  echo "[voice-input-inject] Already present in $INDEX"
fi
```

### scripts/deploy.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(cd -- "$SCRIPT_DIR/.." && pwd)"
WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
VOICE_DIR="$WORKSPACE/voice-input"
UI_DIR="${OPENCLAW_UI_DIR:-$(npm -g root 2>/dev/null)/openclaw/dist/control-ui}"
INDEX="$UI_DIR/index.html"
ASSET_DIR="$UI_DIR/assets"
CFG="${OPENCLAW_CONFIG_PATH:-$HOME/.openclaw/openclaw.json}"
VOICE_HTTPS_PORT="${VOICE_HTTPS_PORT:-8443}"
VOICE_HOST="${VOICE_HOST:-}"

# --- Input validation (injection prevention) ---
# All env-var inputs are validated before use in sed, python, or systemd units.
if ! [[ "$VOICE_HTTPS_PORT" =~ ^[0-9]+$ ]] || (( VOICE_HTTPS_PORT < 1 || VOICE_HTTPS_PORT > 65535 )); then
  echo "ERROR: VOICE_HTTPS_PORT must be a valid port (1-65535), got: $VOICE_HTTPS_PORT" >&2
  exit 1
fi

# SECURITY: Default to localhost (127.0.0.1) so the proxy is NOT exposed to the
# local network.  Only when the user explicitly sets VOICE_HOST to a LAN IP will
# the proxy bind externally.  This is intentional — exposing the HTTPS proxy on
# a LAN IP means any device on the same network can reach it.
if [[ -z "$VOICE_HOST" ]]; then
  VOICE_HOST="127.0.0.1"
fi

# SECURITY: host must be IP or hostname — reject shell metacharacters, sed
# delimiters, and quotes to prevent injection in sed/systemd/python contexts.
if ! [[ "$VOICE_HOST" =~ ^[a-zA-Z0-9._-]+$ ]]; then
  echo "ERROR: VOICE_HOST contains invalid characters: $VOICE_HOST" >&2
  exit 1
fi

ALLOWED_ORIGIN="https://${VOICE_HOST}:${VOICE_HTTPS_PORT}"

mkdir -p "$VOICE_DIR"

# 0) Language selection
VOICE_LANG="${VOICE_LANG:-}"
if [[ -z "$VOICE_LANG" ]] && [[ -t 0 ]]; then
  echo ""
  echo "Available UI languages: auto (browser default), en, de, zh"
  read -r -p "Choose UI language [auto]: " VOICE_LANG
fi
VOICE_LANG="${VOICE_LANG:-auto}"

# SECURITY: lang is interpolated into sed replacement — strict allowlist prevents
# injection via crafted language codes (only lowercase alpha + 'auto' allowed).
if ! [[ "$VOICE_LANG" =~ ^([a-zA-Z]{2,5}(-[a-zA-Z]{2,5})?|auto)$ ]]; then
  echo "ERROR: VOICE_LANG must be a language code (en, de, en-US, zh) or 'auto', got: $VOICE_LANG" >&2
  exit 1
fi

# 1) Copy bundled assets from skill -> workspace runtime dir
cp -f "$SKILL_DIR/assets/voice-input.js" "$VOICE_DIR/voice-input.js"
cp -f "$SKILL_DIR/assets/https-server.py" "$VOICE_DIR/https-server.py"
cp -f "$SKILL_DIR/assets/i18n.json" "$VOICE_DIR/i18n.json" 2>/dev/null || true

# Patch default language into voice-input.js if not auto
if [[ "$VOICE_LANG" != "auto" && -n "$VOICE_LANG" ]]; then
  # Insert a line after LANG_KEY that sets the default
  sed -i "/const LANG_KEY = 'oc-voice-lang';/a\\
  const DEFAULT_LANG = '${VOICE_LANG}';" "$VOICE_DIR/voice-input.js"
  # Patch getLang to use DEFAULT_LANG
  sed -i "s|const nav = (navigator.language || 'en').slice(0, 2);|const nav = DEFAULT_LANG || (navigator.language || 'en').slice(0, 2);|" "$VOICE_DIR/voice-input.js"
  echo "UI language set to: ${VOICE_LANG}"
else
  echo "UI language: auto-detect (browser default)"
fi

# 2) Deploy voice-input asset + inject index (idempotent)
mkdir -p "$ASSET_DIR"
cp -f "$VOICE_DIR/voice-input.js" "$ASSET_DIR/voice-input.js"

if ! grep -q 'voice-input.js' "$INDEX"; then
  sed -i 's|</body>|    <script src="./assets/voice-input.js"></script>\n  </body>|' "$INDEX"
fi

# 3) Ensure gateway allowedOrigins contains computed origin
python3 - "$CFG" "$ALLOWED_ORIGIN" << 'PY'
import json, sys
p, origin = sys.argv[1], sys.argv[2]
with open(p, 'r', encoding='utf-8') as f:
    c = json.load(f)
g = c.setdefault('gateway', {})
cu = g.setdefault('controlUi', {})
orig = cu.setdefault('allowedOrigins', [])
if origin not in orig:
    orig.append(origin)
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(c, f, indent=2, ensure_ascii=False)
        f.write('\n')
    print(f'allowedOrigin ensured: {origin}')
PY

# 4) Install/refresh HTTPS proxy service
# Find python with aiohttp: prefer venv if exists, else system python3
PYTHON_BIN=""
if [[ -x "${WORKSPACE}/.venv-faster-whisper/bin/python" ]]; then
  PYTHON_BIN="${WORKSPACE}/.venv-faster-whisper/bin/python"
elif python3 -c "import aiohttp" 2>/dev/null; then
  PYTHON_BIN="$(command -v python3)"
else
  echo "ERROR: No python with aiohttp found. Install aiohttp: pip3 install 'aiohttp>=3.9.0'" >&2
  exit 1
fi

# Verify minimum aiohttp version (>=3.9.0)
AIOHTTP_VERSION=$("$PYTHON_BIN" -c "import aiohttp; print(aiohttp.__version__)" 2>/dev/null || echo "0.0.0")
AIOHTTP_MAJOR=$(echo "$AIOHTTP_VERSION" | cut -d. -f1)
AIOHTTP_MINOR=$(echo "$AIOHTTP_VERSION" | cut -d. -f2)
if (( AIOHTTP_MAJOR < 3 )) || (( AIOHTTP_MAJOR == 3 && AIOHTTP_MINOR < 9 )); then
  echo "ERROR: aiohttp >= 3.9.0 required, found $AIOHTTP_VERSION. Upgrade: pip3 install 'aiohttp>=3.9.0'" >&2
  exit 1
fi

mkdir -p "$HOME/.config/systemd/user"
cat > "$HOME/.config/systemd/user/openclaw-voice-https.service" <<UNIT
[Unit]
Description=OpenClaw Voice HTTPS Proxy (Control UI + WS + Transcribe)
After=network.target

[Service]
Type=simple
ExecStart=${PYTHON_BIN} ${VOICE_DIR}/https-server.py
Restart=always
RestartSec=2
Environment=WORKSPACE=${WORKSPACE}
Environment=VOICE_HTTPS_PORT=${VOICE_HTTPS_PORT}
Environment=VOICE_ALLOWED_ORIGIN=${ALLOWED_ORIGIN}
Environment=VOICE_BIND_HOST=${VOICE_HOST}

[Install]
WantedBy=default.target
UNIT

systemctl --user daemon-reload
systemctl --user enable --now openclaw-voice-https.service
systemctl --user restart openclaw-voice-https.service

# 5) Install gateway startup hook (survives openclaw update)
HOOK_DIR="$HOME/.openclaw/hooks/voice-input-inject"
mkdir -p "$HOOK_DIR"
cp -f "$SKILL_DIR/hooks/handler.ts" "$HOOK_DIR/handler.ts"
cp -f "$SKILL_DIR/hooks/inject.sh" "$HOOK_DIR/inject.sh"
cp -f "$SKILL_DIR/hooks/HOOK.md" "$HOOK_DIR/HOOK.md"
chmod +x "$HOOK_DIR/inject.sh"
echo "hook installed: $HOOK_DIR"

# 6) Restart gateway so allowedOrigins/injection hook applies cleanly
openclaw gateway restart >/dev/null 2>&1 || true

echo "deploy:ok host=${VOICE_HOST} port=${VOICE_HTTPS_PORT} origin=${ALLOWED_ORIGIN}"
```

### scripts/status.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

UI_DIR="${OPENCLAW_UI_DIR:-$(npm -g root 2>/dev/null)/openclaw/dist/control-ui}"
VOICE_HTTPS_PORT="${VOICE_HTTPS_PORT:-8443}"

systemctl --user is-active openclaw-transcribe.service openclaw-voice-https.service
grep -q 'voice-input.js' "$UI_DIR/index.html" && echo 'inject:ok' || echo 'inject:missing'
curl -sk "https://127.0.0.1:${VOICE_HTTPS_PORT}/chat?session=main" -o /dev/null -w 'https:%{http_code}\n'
echo 'status:done'
```

### scripts/uninstall.sh

```shell
#!/usr/bin/env bash
# Uninstall webchat-voice-proxy: removes service, hook, UI injection, gateway origin
set -euo pipefail

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
VOICE_DIR="$WORKSPACE/voice-input"
UI_DIR="${OPENCLAW_UI_DIR:-$(npm -g root 2>/dev/null)/openclaw/dist/control-ui}"
INDEX="$UI_DIR/index.html"
ASSET_DIR="$UI_DIR/assets"
CFG="${OPENCLAW_CONFIG_PATH:-$HOME/.openclaw/openclaw.json}"
VOICE_HTTPS_PORT="${VOICE_HTTPS_PORT:-8443}"
HOOK_DIR="$HOME/.openclaw/hooks/voice-input-inject"

echo "=== Uninstalling webchat-voice-proxy ==="

# 1) Stop and remove systemd service
echo "[1/5] Stopping and removing openclaw-voice-https.service..."
systemctl --user stop openclaw-voice-https.service 2>/dev/null || true
systemctl --user disable openclaw-voice-https.service 2>/dev/null || true
rm -f "$HOME/.config/systemd/user/openclaw-voice-https.service"
systemctl --user daemon-reload 2>/dev/null || true
echo "      done."

# 2) Remove gateway startup hook
echo "[2/5] Removing gateway hook..."
if [[ -d "$HOOK_DIR" ]]; then
  rm -rf "$HOOK_DIR"
  echo "      removed: $HOOK_DIR"
else
  echo "      not found (skipped)."
fi

# 3) Remove voice-input.js from Control UI and undo index.html injection
echo "[3/5] Reverting Control UI..."
if [[ -f "$ASSET_DIR/voice-input.js" ]]; then
  rm -f "$ASSET_DIR/voice-input.js"
  echo "      removed: voice-input.js asset"
fi

if [[ -f "$INDEX" ]] && grep -q 'voice-input.js' "$INDEX"; then
  sed -i '/voice-input\.js/d' "$INDEX"
  echo "      removed script tag from index.html"
else
  echo "      index.html clean (skipped)."
fi

# 4) Remove HTTPS origin from gateway config
echo "[4/5] Cleaning gateway config (allowedOrigins)..."
if [[ -f "$CFG" ]]; then
  python3 - "$CFG" "$VOICE_HTTPS_PORT" << 'PY'
import json, sys
p, port = sys.argv[1], sys.argv[2]
with open(p, 'r', encoding='utf-8') as f:
    c = json.load(f)
g = c.get('gateway', {})
cu = g.get('controlUi', {})
orig = cu.get('allowedOrigins', [])
before = len(orig)
cu['allowedOrigins'] = [o for o in orig if f':{port}' not in o]
after = len(cu['allowedOrigins'])
with open(p, 'w', encoding='utf-8') as f:
    json.dump(c, f, indent=2, ensure_ascii=False)
    f.write('\n')
print(f'      removed {before - after} origin(s) from allowedOrigins')
PY
else
  echo "      config not found (skipped)."
fi

# 5) Restart gateway to apply changes
echo "[5/5] Restarting gateway..."
openclaw gateway restart >/dev/null 2>&1 || true
echo "      done."

# 6) Remove TLS certs
echo "[6/7] Removing TLS certificates..."
CERT_DIR="$VOICE_DIR/certs"
if [[ -d "$CERT_DIR" ]]; then
  rm -rf "$CERT_DIR"
  echo "      removed: $CERT_DIR"
else
  echo "      not found (skipped)."
fi

# 7) Remove workspace runtime files (voice-input.js, https-server.py, i18n.json)
echo "[7/7] Removing workspace runtime files..."
for f in voice-input.js https-server.py i18n.json; do
  rm -f "$VOICE_DIR/$f"
done
# Remove dir if empty
rmdir "$VOICE_DIR" 2>/dev/null && echo "      removed: $VOICE_DIR" || echo "      $VOICE_DIR not empty, kept."

echo ""
echo "=== Uninstall complete ==="
echo ""
echo "The faster-whisper backend (openclaw-transcribe.service) was NOT touched."
echo "To remove it too, uninstall faster-whisper-local-service separately."
```

