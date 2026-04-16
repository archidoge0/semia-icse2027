---
name: telegram-voice-to-voice-macos
description: "Telegram voice-to-voice for macOS Apple Silicon: transcribe inbound .ogg voice notes with yap (Speech.framework) and reply with Telegram voice notes via say+ffmpeg. Not compatible with Linux/Windows."
metadata: {"openclaw":{"os":["darwin"],"requires":{"bins":["yap","ffmpeg","say","defaults"]}}}
---

# Telegram voice-to-voice (macOS Apple Silicon only)

This is an **OpenClaw skill**.

## Requirements

- macOS on Apple Silicon.
- `yap` CLI available in `PATH` (Speech.framework transcription).
  - Project: https://github.com/finnvoor/yap (by finnvoor)
- `ffmpeg` available in `PATH`.

## Compatibility note (important)

This skill is **macOS-only** (uses `say` + Speech.framework). The skill registry cannot enforce OS restrictions, so installing/running it on Linux/Windows will result in runtime failures.

## Persistent reply mode (voice vs text)

Store a small per-user preference file in the workspace:

- State file: `voice_state/telegram.json`
- Key: Telegram sender user id (string)
- Values:
  - `"voice"` (default): reply with a Telegram voice note
  - `"text"`: reply with a single text message

If the file does not exist or the sender id is missing: assume `"voice"`.

### Toggle commands

If an inbound **text** message is exactly:

- `/audio off` → set state to `"text"` and confirm with a short text reply.
- `/audio on` → set state to `"voice"` and confirm with a short text reply.

## Getting the inbound audio (.ogg)

Telegram voice notes often show up as `<media:audio>` in message text.
OpenClaw saves the attachment to disk (typically `.ogg`) under:

- `~/.openclaw/media/inbound/`

Recommended approach:

1) If the inbound message context includes an attachment path, use it.
2) Otherwise, take the most recent `*.ogg` from `~/.openclaw/media/inbound/`.

## Transcription

Default locale: **macOS system locale**.

Optional env:

- `YAP_LOCALE` — override the transcription locale (e.g. `it-IT`, `en-US`).

Preferred:

- `yap transcribe --locale "${YAP_LOCALE:-<system>}" <path.ogg>`
  - If `YAP_LOCALE` is not set, the helper script will use the macOS system locale (from `defaults read -g AppleLocale`).

If transcription fails or is empty: ask the user to repeat or send text.

Helper script:

- `scripts/transcribe_telegram_ogg.sh [path.ogg]`

## Reply behavior

### Mode: voice (default)

Voice default: **SYSTEM** (uses the current macOS system voice). You can override by passing a specific voice name to the helper script.

1) Generate the reply text.
2) Convert reply text to an OGG/Opus voice note using:

- `scripts/tts_telegram_voice.sh "<reply text>" [SYSTEM|VoiceName]`

The script prints the generated `.ogg` path to stdout.

3) Send the `.ogg` back to Telegram as a **voice note** (not a generic audio file):

- use the `message` tool with `asVoice: true` and `media: <path.ogg>`
- optionally set `replyTo` to thread the response

Notes:

- Use `SYSTEM` to rely on the current macOS system voice (recommended).

### Mode: text

Reply with a single text message:

- `Transcription: <...>`
- `Reply: <...>`

## [Additional Markdown]

### README.md

# telegram-voice-to-voice-macos

An **OpenClaw skill** for a Telegram voice-to-voice workflow on **macOS Apple Silicon only**.

It handles inbound Telegram voice notes (`.ogg`), transcribes locally with `yap` (Speech.framework), generates a reply, and sends the reply back as a Telegram **voice note** using macOS `say` + `ffmpeg`.

## Requirements

- macOS on Apple Silicon
- `yap` in `PATH` (Speech.framework transcription)
  - https://github.com/finnvoor/yap
- `ffmpeg` in `PATH`

## Compatibility

This skill is **macOS-only** (uses `say` and Speech.framework). The registry cannot enforce OS restrictions, so running it on Linux/Windows will fail at runtime.

## Configuration

### Transcription locale

- If `YAP_LOCALE` is set, it will be used (e.g. `it-IT`, `en-US`).
- If `YAP_LOCALE` is not set, the helper script falls back to the **macOS system locale** (from `defaults read -g AppleLocale`).

### TTS voice

- Default is `SYSTEM` (uses the current macOS system voice).
- You can pass a specific voice name to the TTS helper script if needed.

## Files and paths

- Inbound Telegram audio is typically saved by OpenClaw under:
  - `~/.openclaw/media/inbound/`
- Per-user reply mode state:
  - `voice_state/telegram.json`

## Behavior

- Default reply mode: `voice`
- Toggle per user via Telegram text messages:
  - `/audio off` → reply in text
  - `/audio on` → reply with voice note

## Skill instructions

See `SKILL.md` for the full, canonical behavior description used by OpenClaw.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "fiberian1981",
  "slug": "telegram-voice-to-voice-macos",
  "displayName": "Telegram Voice To Voice Macos",
  "latest": {
    "version": "0.1.3",
    "publishedAt": 1770915068838,
    "commit": "https://github.com/openclaw/skills/commit/91735a13d424ba3745774b7b0d2cb4c57c939e96"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1770627543825,
      "commit": "https://github.com/openclaw/skills/commit/5e6b92b2409fd3d597297801fc627481348e9876"
    }
  ]
}
```

### scripts/transcribe_telegram_ogg.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

OGG_PATH="${1:-}"

if [[ -z "${OGG_PATH}" ]]; then
  OGG_PATH="$(ls -t "${HOME}/.openclaw/media/inbound"/*.ogg 2>/dev/null | head -n 1 || true)"
fi

if [[ -z "${OGG_PATH}" || ! -f "${OGG_PATH}" ]]; then
  echo "ERROR: no .ogg file found (pass a path or ensure ~/.openclaw/media/inbound/*.ogg exists)" >&2
  exit 2
fi

if ! command -v yap >/dev/null 2>&1; then
  echo "ERROR: yap not found in PATH" >&2
  exit 3
fi

# Locale: if YAP_LOCALE is not set, fall back to macOS system locale.
# Example AppleLocale values: it_IT, en_US@currency=EUR
if [[ -z "${YAP_LOCALE:-}" ]]; then
  SYS_LOCALE="$(defaults read -g AppleLocale 2>/dev/null || true)"
  SYS_LOCALE="${SYS_LOCALE%%@*}"
  SYS_LOCALE="${SYS_LOCALE//_/-}"
  if [[ -n "${SYS_LOCALE}" ]]; then
    YAP_LOCALE="${SYS_LOCALE}"
  else
    YAP_LOCALE="en-US"
  fi
fi

yap transcribe --locale "${YAP_LOCALE}" "${OGG_PATH}"
```

### scripts/tts_telegram_voice.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Usage:
#   tts_telegram_voice.sh "text..." [voiceName]
# Outputs: path to .ogg (opus) on stdout.

TEXT="${1:-}"
VOICE="${2:-SYSTEM}"

if [[ -z "${TEXT}" ]]; then
  echo "ERROR: text required" >&2
  exit 2
fi

if ! command -v say >/dev/null 2>&1; then
  echo "ERROR: say not found" >&2
  exit 3
fi

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "ERROR: ffmpeg not found" >&2
  exit 4
fi

OUT_DIR="${HOME}/.openclaw/workspace/voice_out"
mkdir -p "${OUT_DIR}"

# Use a timestamp + random suffix to avoid collisions without requiring python.
TS="$(date +%s)-${RANDOM}"
AIFF="${OUT_DIR}/tts-${TS}.aiff"
OGG="${OUT_DIR}/tts-${TS}.ogg"

# Create AIFF via macOS TTS.
# If VOICE=SYSTEM, use the current system voice.
# Some macOS versions are picky about data-format flags; keep it simple.
if [[ "${VOICE}" == "SYSTEM" ]]; then
  say -o "${AIFF}" "${TEXT}"
else
  say -v "${VOICE}" -o "${AIFF}" "${TEXT}"
fi

# Convert to OGG/Opus suitable for Telegram voice notes.
ffmpeg -hide_banner -loglevel error -y \
  -i "${AIFF}" \
  -c:a libopus -b:a 32k -vbr on -compression_level 10 \
  "${OGG}"

rm -f "${AIFF}"

echo "${OGG}"
```

