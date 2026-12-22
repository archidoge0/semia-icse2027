---
name: local-whisper-cpp
description: Local speech-to-text using whisper-cli (whisper.cpp).
metadata:
  {
    "openclaw":
      {
        "emoji": "🌬️",
        "requires": { "bins": ["whisper-cli"] },
      },
  }
---

# Local Whisper (cpp)

Transcribe audio files locally using `whisper-cli` and the `large-v3-turbo` model.

## Usage

You can use the wrapper script:
- `scripts/whisper-local.sh <audio-file>`

Or call the binary directly:
- `whisper-cli -m /usr/share/whisper.cpp-model-large-v3-turbo/ggml-large-v3-turbo.bin -f <file> -l auto -nt`

## Scripts

- **Location:** `scripts/whisper-local.sh` (inside skill folder)
- **Model:** `/usr/share/whisper.cpp-model-large-v3-turbo/ggml-large-v3-turbo.bin`
- **GPU:** Enabled via `whisper-cli`.

## Setup

Download the model to `/usr/share/whisper.cpp-model-large-v3-turbo/`:
```bash
wget https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-large-v3-turbo.bin?download=true -O /usr/share/whisper.cpp-model-large-v3-turbo/ggml-large-v3-turbo.bin
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wuxxin",
  "slug": "local-whisper-cpp",
  "displayName": "Local Whisper (cpp)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771263811264,
    "commit": "https://github.com/openclaw/skills/commit/5455f8c526588261a8b248b15f865a6c0f2e8125"
  },
  "history": []
}
```

### scripts/whisper-local.sh

```shell
#!/bin/bash
# whisper-local.sh - Local Whisper transcription using whisper-cli (HIP GPU)
# Path to model: /usr/share/whisper.cpp-model-large-v3-turbo/ggml-large-v3-turbo.bin

MODEL="/usr/share/whisper.cpp-model-large-v3-turbo/ggml-large-v3-turbo.bin"
THREADS=$(nproc)

if [ -z "$1" ]; then
    echo "Usage: $0 <audio-file> [options]"
    exit 1
fi

FILE="$1"
shift

# Default options: auto-detect language, use GPU (implicit in whisper-cli unless -ng is used), no timestamps for cleaner text
# We use flash attention (-fa) for performance as it's default true in help but good to be explicit.
whisper-cli -m "$MODEL" -f "$FILE" -t "$THREADS" -l auto -nt -fa "$@"
```

