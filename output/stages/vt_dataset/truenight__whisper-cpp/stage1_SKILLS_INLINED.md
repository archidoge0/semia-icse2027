---
name: whisper-cpp
description: Install and use whisper.cpp (local, free/offline speech-to-text) with OpenClaw. Use when enabling inbound voice-note transcription without paid provider APIs, when configuring tools.media.audio to run a local CLI (whisper.cpp/whisper-cli), or when debugging PATH/model issues for local audio transcription.
---

# whisper-cpp (local STT for OpenClaw)

Goal: compile **whisper.cpp**, download models to `~/.cache/whisper`, create a stable CLI wrapper, then patch OpenClaw `tools.media.audio` to use it.

## 1) Build whisper.cpp

Build deps are usually already present (`git`, `cmake`, `build-essential`, `curl`). If not, install them.

You also need `ffmpeg` (for decoding Telegram voice notes / Opus → WAV).

```bash
set -e

PREFIX="$HOME/.local/share/whisper.cpp"
REPO="$PREFIX/repo"
BUILD="$REPO/build"

mkdir -p "$PREFIX"

if [ ! -d "$REPO/.git" ]; then
  git clone https://github.com/ggerganov/whisper.cpp "$REPO"
else
  git -C "$REPO" pull --ff-only
fi

cmake -S "$REPO" -B "$BUILD" -DCMAKE_BUILD_TYPE=Release
cmake --build "$BUILD" -j"$(nproc)"

# install the built CLI into ~/.local/bin so we can delete the build dir later
mkdir -p "$HOME/.local/bin"
if [ -x "$BUILD/bin/whisper-cli" ]; then
  install -m 755 "$BUILD/bin/whisper-cli" "$HOME/.local/bin/whisper-cli"
elif [ -x "$BUILD/whisper-cli" ]; then
  install -m 755 "$BUILD/whisper-cli" "$HOME/.local/bin/whisper-cli"
else
  echo "Could not find whisper-cli under: $BUILD" >&2
  exit 1
fi

"$HOME/.local/bin/whisper-cli" -h >/dev/null
```

## 2) Download models (base default, small for retry)

Models live in: `~/.cache/whisper/`

```bash
set -e
MODELS_DIR="$HOME/.cache/whisper"
mkdir -p "$MODELS_DIR"

bash "$HOME/.local/share/whisper.cpp/repo/models/download-ggml-model.sh" base  "$MODELS_DIR"
bash "$HOME/.local/share/whisper.cpp/repo/models/download-ggml-model.sh" small "$MODELS_DIR" || true
```

## 3) Create OpenClaw wrapper (stdout transcript)

Recent `whisper-cli` supports `-nt -np` to keep output clean. **Telegram voice notes are usually OGG/Opus**, so we decode to 16kHz mono WAV via `ffmpeg` first.

```bash
set -e

BIN_DIR="$HOME/.local/bin"
MODELS_DIR="$HOME/.cache/whisper"
WHISPER_CLI="$BIN_DIR/whisper-cli"

cat >"$BIN_DIR/openclaw-whisper-stt" <<EOF
#!/usr/bin/env bash
set -euo pipefail

MEDIA_PATH="\${1:?usage: openclaw-whisper-stt <audio-file>}"
MODEL_NAME="\${OPENCLAW_WHISPER_MODEL:-base}"

MODELS_DIR="$MODELS_DIR"
WHISPER_CLI="$WHISPER_CLI"

case "\$MODEL_NAME" in
  base|small) ;;
  *) echo "OPENCLAW_WHISPER_MODEL must be base|small (got: \$MODEL_NAME)" >&2; exit 2;;
 esac

MODEL_PATH="\$MODELS_DIR/ggml-\$MODEL_NAME.bin"
[ -f "\$MODEL_PATH" ] || { echo "Model not found: \$MODEL_PATH" >&2; exit 3; }

TMP_WAV=""
cleanup() { if [ -n "\$TMP_WAV" ] && [ -f "\$TMP_WAV" ]; then rm -f "\$TMP_WAV"; fi; }
trap cleanup EXIT

INPUT="\$MEDIA_PATH"
case "\${MEDIA_PATH,,}" in
  *.ogg|*.opus|*.m4a|*.mp3|*.flac|*.webm)
    TMP_WAV="\$(mktemp -t openclaw-whisper-XXXXXX.wav)"
    ffmpeg -hide_banner -loglevel error -y -i "\$MEDIA_PATH" -ar 16000 -ac 1 -c:a pcm_s16le "\$TMP_WAV"
    INPUT="\$TMP_WAV"
    ;;
  *.wav) ;;
esac

"\$WHISPER_CLI" -m "\$MODEL_PATH" -f "\$INPUT" -nt -np
EOF

chmod +x "$BIN_DIR/openclaw-whisper-stt"
"$BIN_DIR/openclaw-whisper-stt" --help >/dev/null 2>&1 || true
```

### Retry with small if base is bad

If the transcript quality is poor with the base model, retry the same audio with:

```bash
OPENCLAW_WHISPER_MODEL=small openclaw-whisper-stt /path/to/audio
```

(For OpenClaw inbound messages, set the env var on the service if you want small by default.)

## 4) Patch OpenClaw to use the wrapper

```bash
bash scripts/patch_openclaw_audio.sh
```

## 5) Cleanup unnecessary build files (optional)

After you’ve installed `~/.local/bin/whisper-cli` and downloaded models, you can remove the build dir (and even the repo) to save space:

```bash
rm -rf "$HOME/.local/share/whisper.cpp/repo/build"
# optional: remove full repo; you’ll need to re-clone to update/download via script again
# rm -rf "$HOME/.local/share/whisper.cpp/repo"
```

## Resources

- Config patcher: `scripts/patch_openclaw_audio.sh`
- Extra notes: `references/whispercpp-notes.md`

## [Additional Markdown]

### references/whispercpp-notes.md

# whisper.cpp notes for OpenClaw

## Why a wrapper

OpenClaw’s `tools.media.audio.models` CLI integration expects **plain transcript on stdout**.
The raw `whisper-cli` binary can print extra progress/timestamps depending on flags and version.
The wrapper `openclaw-whisper-stt` standardizes:

- model selection (`OPENCLAW_WHISPER_MODEL=base|small`)
- output formatting (writes .txt then `cat`)

## Performance guidance

- `base` is a good default for CPU-only boxes.
- `small` is more accurate but slower.

## Debug checklist

1) Confirm OpenClaw can find the wrapper:

```bash
which openclaw-whisper-stt
openclaw config get tools.media.audio.models
```

2) Run wrapper manually:

```bash
openclaw-whisper-stt /path/to/audio.wav
OPENCLAW_WHISPER_MODEL=small openclaw-whisper-stt /path/to/audio.wav
```

3) Follow logs while testing a Telegram voice note:

```bash
openclaw logs --follow
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "truenight",
  "slug": "whisper-cpp",
  "displayName": "Local Whisper",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771992424605,
    "commit": "https://github.com/openclaw/skills/commit/928e5c0c7c988f238b0dbe82c1f1e96998f95966"
  },
  "history": []
}
```

### scripts/patch_openclaw_audio.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Patch OpenClaw config to use local whisper.cpp wrapper for inbound audio STT.
# Uses `openclaw config set` (works with the current CLI).

WRAPPER_PATH="${WRAPPER_PATH:-$HOME/.local/bin/openclaw-whisper-stt}"

if [ ! -x "$WRAPPER_PATH" ]; then
  echo "Wrapper not found or not executable: $WRAPPER_PATH" >&2
  exit 2
fi

if ! command -v openclaw >/dev/null 2>&1; then
  echo "openclaw CLI not found on PATH" >&2
  exit 3
fi

echo "==> Setting tools.media.audio to use local whisper.cpp wrapper"

openclaw config set tools.media.audio.enabled true
openclaw config set tools.media.audio.maxBytes 20971520
openclaw config set --strict-json tools.media.audio.models "[
  {
    \"type\": \"cli\",
    \"command\": \"$WRAPPER_PATH\",
    \"args\": [\"{{MediaPath}}\"],
    \"timeoutSeconds\": 120
  }
]"

echo "==> Restarting gateway to apply config"
openclaw gateway restart >/dev/null

echo "[OK] Patched + restarted. Send a voice note to test."
```

