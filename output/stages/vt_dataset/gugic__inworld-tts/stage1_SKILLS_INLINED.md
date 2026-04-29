---
name: inworld-tts
description: Text-to-speech via Inworld.ai API. Use when generating voice audio from text, creating spoken responses, or converting text to MP3/audio files. Supports multiple voices, speaking rates, and streaming for long text.
---

# Inworld TTS

Generate speech audio from text using Inworld.ai's TTS API.

## Setup

1. Get API key from https://platform.inworld.ai
2. Generate key with "Voices: Read" permission
3. Copy the "Basic (Base64)" key
4. Set environment variable:

```bash
export INWORLD_API_KEY="your-base64-key-here"
```

For persistence, add to `~/.bashrc` or `~/.clawdbot/.env`.

## Installation

```bash
# Copy skill to your skills directory
cp -r inworld-tts /path/to/your/skills/

# Make script executable
chmod +x /path/to/your/skills/inworld-tts/scripts/tts.sh

# Optional: symlink for global access
ln -sf /path/to/your/skills/inworld-tts/scripts/tts.sh /usr/local/bin/inworld-tts
```

## Usage

```bash
# Basic
./scripts/tts.sh "Hello world" output.mp3

# With options
./scripts/tts.sh "Hello world" output.mp3 --voice Dennis --rate 1.2

# Streaming (for text >4000 chars)
./scripts/tts.sh "Very long text..." output.mp3 --stream
```

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `--voice` | Dennis | Voice ID |
| `--rate` | 1.0 | Speaking rate (0.5-2.0) |
| `--temp` | 1.1 | Temperature (0.1-2.0) |
| `--model` | inworld-tts-1.5-max | Model ID |
| `--stream` | false | Use streaming endpoint |

## API Reference

| Endpoint | Use |
|----------|-----|
| `POST https://api.inworld.ai/tts/v1/voice` | Standard synthesis |
| `POST https://api.inworld.ai/tts/v1/voice:stream` | Streaming for long text |

## Requirements

- `curl` - HTTP requests
- `jq` - JSON processing  
- `base64` - Decode audio

## Examples

```bash
# Quick test
export INWORLD_API_KEY="aXM2..."
./scripts/tts.sh "Testing one two three" test.mp3
mpv test.mp3  # or any audio player

# Different voice and speed
./scripts/tts.sh "Slow and steady" slow.mp3 --rate 0.8

# Fast-paced narration
./scripts/tts.sh "Breaking news!" fast.mp3 --rate 1.5
```

## Troubleshooting

**"INWORLD_API_KEY not set"** - Export the environment variable before running.

**Empty output file** - Check API key is valid and has "Voices: Read" permission.

**Streaming issues** - Ensure `jq` supports `--unbuffered` flag.

## Links

- Inworld Platform: https://platform.inworld.ai
- API Examples: https://github.com/inworld-ai/inworld-api-examples

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gugic",
  "slug": "inworld-tts",
  "displayName": "Inworld TTS",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769800640151,
    "commit": "https://github.com/clawdbot/skills/commit/c735f3df8252f5111ba6c55eebd4c55b6e3a00a0"
  },
  "history": []
}
```

### scripts/tts.sh

```shell
#!/bin/bash
# Inworld.ai TTS - Text to Speech
# Usage: tts.sh <text> <output.mp3> [--voice NAME] [--rate FLOAT] [--temp FLOAT] [--stream]

set -euo pipefail

# Defaults
VOICE="Dennis"
RATE=1
TEMP=1.1
MODEL="inworld-tts-1.5-max"
STREAM=false

# Args
TEXT="${1:-}"
OUTPUT="${2:-output.mp3}"
shift 2 || true

while [[ $# -gt 0 ]]; do
  case $1 in
    --voice) VOICE="$2"; shift 2 ;;
    --rate) RATE="$2"; shift 2 ;;
    --temp) TEMP="$2"; shift 2 ;;
    --model) MODEL="$2"; shift 2 ;;
    --stream) STREAM=true; shift ;;
    *) shift ;;
  esac
done

if [[ -z "$TEXT" ]]; then
  echo "Usage: tts.sh <text> <output.mp3> [--voice NAME] [--rate FLOAT] [--stream]" >&2
  exit 1
fi

if [[ -z "${INWORLD_API_KEY:-}" ]]; then
  echo "Error: INWORLD_API_KEY not set" >&2
  exit 1
fi

PAYLOAD=$(cat <<EOF
{
  "text": $(echo "$TEXT" | jq -Rs .),
  "voice_id": "$VOICE",
  "audio_config": {
    "audio_encoding": "MP3",
    "speaking_rate": $RATE
  },
  "temperature": $TEMP,
  "model_id": "$MODEL"
}
EOF
)

if [[ "$STREAM" == "true" ]]; then
  curl -s --request POST \
    --url "https://api.inworld.ai/tts/v1/voice:stream" \
    --header "Authorization: Basic $INWORLD_API_KEY" \
    --header "Content-Type: application/json" \
    --data "$PAYLOAD" \
    --no-buffer \
    | jq -r --unbuffered '(.result.audioContent? // .audioContent? // empty)' \
    | base64 -d > "$OUTPUT"
else
  curl -s --request POST \
    --url "https://api.inworld.ai/tts/v1/voice" \
    --header "Authorization: Basic $INWORLD_API_KEY" \
    --header "Content-Type: application/json" \
    --data "$PAYLOAD" \
    | jq -r '.audioContent' \
    | base64 -d > "$OUTPUT"
fi

if [[ -s "$OUTPUT" ]]; then
  echo "$OUTPUT"
else
  echo "Error: No audio generated" >&2
  exit 1
fi
```

