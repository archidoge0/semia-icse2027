---
name: local-llama-tts
description: Local text-to-speech using llama-tts (llama.cpp) and OuteTTS-1.0-0.6B model.
metadata:
  {
    "openclaw":
      {
        "emoji": "🔊",
        "requires": { "bins": ["llama-tts"] },
      },
  }
---

# Local Llama TTS

Synthesize speech locally using `llama-tts` and the `OuteTTS-1.0-0.6B` model.

## Usage

You can use the wrapper script:
- `scripts/tts-local.sh [options] "<text>"`

### Options
- `-o, --output <file>`: Output WAV file (default: `output.wav`)
- `-s, --speaker <file>`: Speaker reference file (optional)
- `-t, --temp <value>`: Temperature (default: `0.4`)

## Scripts

- **Location:** `scripts/tts-local.sh` (inside skill folder)
- **Model:** `/data/public/machine-learning/models/text-to-speach/OuteTTS-1.0-0.6B-Q4_K_M.gguf`
- **Vocoder:** `/data/public/machine-learning/models/text-to-speach/WavTokenizer-Large-75-Q4_0.gguf`
- **GPU:** Enabled via `llama-tts`.

## Setup

1. **Model:** Download from [OuteAI/OuteTTS-1.0-0.6B-GGUF](https://huggingface.co/OuteAI/OuteTTS-1.0-0.6B-GGUF/resolve/main/OuteTTS-1.0-0.6B-Q4_K_M.gguf?download=true)
2. **Vocoder:** Download from [ggml-org/WavTokenizer](https://huggingface.co/ggml-org/WavTokenizer/resolve/main/WavTokenizer-Large-75-Q5_1.gguf?download=true) (Note: Felix uses a Q4_0 version, Q5_1 is linked here as a high-quality alternative).

Place files in `/data/public/machine-learning/models/text-to-speach/` or update `scripts/tts-local.sh`.

## Sampling Configuration
The model card recommends the following settings (hardcoded in the script):
- **Temperature:** 0.4
- **Repetition Penalty:** 1.1
- **Repetition Range:** 64
- **Top-k:** 40
- **Top-p:** 0.9
- **Min-p:** 0.05

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wuxxin",
  "slug": "local-llama-tts",
  "displayName": "Local Llama TTS",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771263813545,
    "commit": "https://github.com/openclaw/skills/commit/3f13c046c8ee6ce73dcdd5346265a120a4e82907"
  },
  "history": []
}
```

### scripts/tts-local.sh

```shell
#!/bin/bash

# Configuration
MODEL="/data/public/machine-learning/models/text-to-speach/OuteTTS-1.0-0.6B-Q4_K_M.gguf"
VOCODER="/data/public/machine-learning/models/text-to-speach/WavTokenizer-Large-75-Q4_0.gguf"

# Default sampling parameters for OuteTTS 1.0
TEMP=0.4
REP_PENALTY=1.1
REP_LAST_N=64
TOP_K=40
TOP_P=0.9
MIN_P=0.05

# Usage
usage() {
    echo "Usage: $0 [options] <text>"
    echo "Options:"
    echo "  -o, --output <file>    Output WAV file (default: output.wav)"
    echo "  -s, --speaker <file>   Speaker reference file (optional)"
    echo "  -t, --temp <value>     Temperature (default: $TEMP)"
    exit 1
}

OUTPUT="output.wav"
SPEAKER_PARAM=""

while [[ "$#" -gt 0 ]]; do
    case $1 in
        -o|--output) OUTPUT="$2"; shift ;;
        -s|--speaker) SPEAKER_PARAM="--tts-speaker-file $2"; shift ;;
        -t|--temp) TEMP="$2"; shift ;;
        -h|--help) usage ;;
        *) TEXT="$1" ;;
    esac
    shift
done

if [ -z "$TEXT" ]; then
    usage
fi

# Run llama-tts
llama-tts \
    -m "$MODEL" \
    -mv "$VOCODER" \
    -p "$TEXT" \
    -o "$OUTPUT" \
    --temp "$TEMP" \
    --repeat-penalty "$REP_PENALTY" \
    --repeat-last-n "$REP_LAST_N" \
    --top-k "$TOP_K" \
    --top-p "$TOP_P" \
    --min-p "$MIN_P" \
    $SPEAKER_PARAM
```

