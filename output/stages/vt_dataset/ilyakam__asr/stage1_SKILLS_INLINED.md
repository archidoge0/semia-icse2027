# Speech is Cheap (SIC) Skill

Fast, accurate, and incredibly inexpensive automatic speech-to-text transcription service.

## 🚀 Why use this skill?
- **Disruptive Pricing:** $0.06 - $0.12 per hour (2-15x cheaper than Deepgram or OpenAI).
- **Extreme Speed:** 100 minutes of audio transcribes in ~1 minute.
- **Multilingual:** Supports 100 languages with auto-detection.
- **Agent-Ready:** Designed for high-volume, automated pipelines.

## 🛠 Setup

### 1. Get an API Key
Sign up at [speechischeap.com](https://speechischeap.com). Use code `CH5` for $5 off.

### 2. Configure Authentication
This skill looks for your API key in the `SIC_API_KEY` environment variable.

Add this to your `.env` or agent config:
```bash
SIC_API_KEY=your_key_here
```

## 📖 Usage
### 🤖 TL;DR for Agents
When this skill is installed, you can transcribe any URL from an OpenClaw session and get the JSON results immediately by running:
`./skills/asr/scripts/asr.sh transcribe --url "https://example.com/audio.mp3"`

### Transcribe a URL
```bash
# Basic transcription
./skills/asr/scripts/asr.sh transcribe --url "https://example.com/audio.mp3"

# Advanced transcription with options
./skills/asr/scripts/asr.sh transcribe --url "https://example.com/audio.mp3" \
  --speakers --words --labels \
  --language "en" \
  --format "srt" \
  --private
```

### Transcribe a Local File
Perfect for processing audio already on your disk. This handles the upload automatically.
```bash
# Upload and transcribe local media
./skills/asr/scripts/asr.sh transcribe --file "./local-audio.wav"

# Upload with webhook callback
./skills/asr/scripts/asr.sh transcribe --file "./local-audio.wav" --webhook "https://mysite.com/callback"

# Note: For local files, the skill handles the multi-part upload to
# https://upload.speechischeap.com before starting the transcription.
```

### Supported Options
- `--speakers`: Enable speaker diarization
- `--words`: Enable word-level timestamps
- `--labels`: Enable audio labeling (music, noise, etc.)
- `--stream`: Enable streaming output
- `--private`: Do not store audio/transcript (privacy mode)
- `--language <code>`: ISO language code (e.g., 'en', 'es')
- `--confidence <float>`: Minimum confidence threshold (default 0.5)
- `--format <fmt>`: Output format (json, srt, vtt, webvtt)
- `--webhook <url>`: URL to receive job completion payload
- `--segment-duration <n>`: Segment duration in seconds (default 30)

### Check Job Status
```bash
./skills/asr/scripts/asr.sh status "job-id-here"
```

## 🤖 For Agents
The `asr.sh` command-line tool returns JSON by default when successful, making it easy to pipe into other tools or parse directly.

If the `SIC_API_KEY` is missing, the tool will provide a clear error message and a direct link to the signup page.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.2.0] - 2026-02-01

### Added

- Add `publish.sh` script for publishing the skill to ClawHub

### Fixed

- Ensure the script is executable by publishing it with OpenClaw

## [1.1.0] - 2026-02-01

### Changed

- Update `SKILL.md` based on feedback from an OpenClaw agent

### Fixed

- Make `asr.sh` executable

## [1.0.0] - 2026-02-01

### Added

- Main functionality for the Speech is Cheap ASR skill

### README.md

# Speech is Cheap: ClawHub ASR

ClawHub skill for transcribing audio with Speech is Cheap


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ilyakam",
  "slug": "asr",
  "displayName": "Speech is Cheap Transcribe",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1769987683772,
    "commit": "https://github.com/clawdbot/skills/commit/a255fae4cfe4ed2be84f301b8cd91a924865a46b"
  },
  "history": []
}
```

### manifest.json

```json
{
  "author": "Speech is Cheap (https://speechischeap.com)",
  "categories": [
    "ai",
    "media",
    "utility"
  ],
  "commands": {
    "asr": "scripts/asr.sh"
  },
  "description": "ClawHub skill for transcribing audio with Speech is Cheap",
  "env": [
    "SIC_API_KEY"
  ],
  "homepage": "https://speechischeap.com",
  "keywords": [
    "asr",
    "audio",
    "automatic-speech-recognition",
    "canary",
    "parakeet",
    "speech-to-text",
    "stt",
    "transcribe",
    "transcription",
    "whisper"
  ],
  "license": "MIT",
  "name": "asr",
  "repository": "https://github.com/speechischeap/clawhub-asr",
  "version": "1.2.0"
}
```

### scripts/asr.sh

```shell
#!/usr/bin/env bash

# Speech is Cheap (SIC) CLI Wrapper for OpenClaw
# Documentation: https://docs.speechischeap.com

API_BASE="https://api.speechischeap.com/v2"
UPLOAD_BASE="https://upload.speechischeap.com/v2"

# 1. Check for API Key
if [ -z "$SIC_API_KEY" ]; then
    echo "❌ Error: SIC_API_KEY environment variable is not set."
    echo "--------------------------------------------------------"
    echo "To use this skill, you need a Speech is Cheap API key."
    echo "1. Sign up at: https://speechischeap.com"
    echo "2. Copy your key."
    echo "3. Run: export SIC_API_KEY='your_key_here'"
    echo "--------------------------------------------------------"
    exit 1
fi

COMMAND=$1
shift

case "$COMMAND" in
    transcribe)
        URL=""
        FILE=""
        SPEAKERS=false
        WORDS=false
        LABELS=false
        STREAM=false
        PRIVATE=false
        LANGUAGE=""
        CONFIDENCE=0.5
        FORMAT=""
        WEBHOOK=""
        SEGMENT_DURATION=30

        while [[ "$#" -gt 0 ]]; do
            case $1 in
                --url) URL="$2"; shift ;;
                --file) FILE="$2"; shift ;;
                --speakers) SPEAKERS=true ;;
                --words) WORDS=true ;;
                --labels) LABELS=true ;;
                --stream) STREAM=true ;;
                --private) PRIVATE=true ;;
                --language) LANGUAGE="$2"; shift ;;
                --confidence) CONFIDENCE="$2"; shift ;;
                --format) FORMAT="$2"; shift ;;
                --webhook) WEBHOOK="$2"; shift ;;
                --segment-duration) SEGMENT_DURATION="$2"; shift ;;
                *) echo "Unknown parameter: $1"; exit 1 ;;
            esac
            shift
        done

        if [ -n "$URL" ]; then
            # Transcribe via URL - build JSON with input_url included
            JSON_DATA=$(cat <<EOF
{
  "input_url": "$URL",
  "can_parse_speakers": $SPEAKERS,
  "can_parse_words": $WORDS,
  "can_label_audio": $LABELS,
  "can_stream_output": $STREAM,
  "is_private": $PRIVATE,
  "language": "$LANGUAGE",
  "minimum_confidence": $CONFIDENCE,
  "output_format": "$FORMAT",
  "webhook_url": "$WEBHOOK",
  "segment_duration": $SEGMENT_DURATION
}
EOF
)
            curl -s -X POST "$API_BASE/jobs/" \
                -H "Authorization: Bearer $SIC_API_KEY" \
                -H "Content-Type: application/json" \
                -d "$JSON_DATA"
        elif [ -n "$FILE" ]; then
            # Transcribe via Upload
            curl -s -X POST "$UPLOAD_BASE/jobs/" \
                -H "Authorization: Bearer $SIC_API_KEY" \
                -F "input_file=@$FILE" \
                -F "can_parse_speakers=$SPEAKERS" \
                -F "can_parse_words=$WORDS" \
                -F "can_label_audio=$LABELS" \
                -F "can_stream_output=$STREAM" \
                -F "is_private=$PRIVATE" \
                -F "language=$LANGUAGE" \
                -F "minimum_confidence=$CONFIDENCE" \
                -F "output_format=$FORMAT" \
                -F "webhook_url=$WEBHOOK" \
                -F "segment_duration=$SEGMENT_DURATION"
        else
            echo "Usage: sic transcribe --url <url> OR --file <path>"
            exit 1
        fi
        ;;

    status)
        JOB_ID=$1
        if [ -z "$JOB_ID" ]; then
            echo "Usage: sic status <job_id>"
            exit 1
        fi
        curl -s -X GET "$API_BASE/jobs/$JOB_ID" \
            -H "Authorization: Bearer $SIC_API_KEY"
        ;;

    help|*)
        echo "Speech is Cheap (SIC) Skill"
        echo "Usage:"
        echo "  sic transcribe --url <url> [options]"
        echo "  sic transcribe --file <path> [options]"
        echo ""
        echo "  Options:"
        echo "    --speakers             Enable speaker diarization"
        echo "    --words                Enable word-level timestamps"
        echo "    --labels               Enable audio labeling"
        echo "    --stream               Enable streaming output"
        echo "    --private              Enable private mode"
        echo "    --language <code>      Set language (e.g., 'en', 'fr')"
        echo "    --confidence <float>   Set minimum confidence (default 0.5)"
        echo "    --format <fmt>         Set output format (srt, vtt, webvtt)"
        echo "    --webhook <url>        Set webhook URL for async results"
        echo "    --segment-duration <n> Set segment duration in seconds (default 30)"
        echo "  sic status <job_id>"
        ;;
esac
```

