---
name: voice-reply
version: 1.0.0
description: |
  Local text-to-speech using Piper voices via sherpa-onnx. 100% offline, no API keys required.
  Use when user asks for a voice reply, audio response, spoken answer, or wants to hear something read aloud.
  Supports multiple languages including German (thorsten) and English (ryan) voices.
  Outputs Telegram-compatible voice notes with [[audio_as_voice]] tag.
metadata:
  openclaw:
    emoji: "🎤"
    os: ["linux"]
    requires:
      bins: ["ffmpeg"]
      env: ["SHERPA_ONNX_DIR", "PIPER_VOICES_DIR"]
---

# Voice Reply

Generate voice audio replies using local Piper TTS via sherpa-onnx. Completely offline, no cloud APIs needed.

## Features

- **100% Local** - No internet connection required after setup
- **No API Keys** - Free to use, no accounts needed
- **Multi-language** - German and English voices included
- **Telegram Ready** - Outputs voice notes that display as bubbles
- **Auto-detect Language** - Automatically selects voice based on text

## Prerequisites

1. **sherpa-onnx** runtime installed
2. **Piper voice models** downloaded
3. **ffmpeg** for audio conversion

## Installation

### Quick Install

```bash
cd scripts
sudo ./install.sh
```

### Manual Installation

#### 1. Install sherpa-onnx

```bash
sudo mkdir -p /opt/sherpa-onnx
cd /opt/sherpa-onnx
curl -L -o sherpa.tar.bz2 "https://github.com/k2-fsa/sherpa-onnx/releases/download/v1.12.23/sherpa-onnx-v1.12.23-linux-x64-shared.tar.bz2"
sudo tar -xjf sherpa.tar.bz2 --strip-components=1
rm sherpa.tar.bz2
```

#### 2. Download Voice Models

```bash
sudo mkdir -p /opt/piper-voices
cd /opt/piper-voices

# German - thorsten (medium quality, natural male voice)
curl -L -o thorsten.tar.bz2 "https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-de_DE-thorsten-medium.tar.bz2"
sudo tar -xjf thorsten.tar.bz2 && rm thorsten.tar.bz2

# English - ryan (high quality, clear US male voice)
curl -L -o ryan.tar.bz2 "https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-en_US-ryan-high.tar.bz2"
sudo tar -xjf ryan.tar.bz2 && rm ryan.tar.bz2
```

#### 3. Install ffmpeg

```bash
sudo apt install -y ffmpeg
```

#### 4. Set Environment Variables

Add to your OpenClaw service or shell:

```bash
export SHERPA_ONNX_DIR="/opt/sherpa-onnx"
export PIPER_VOICES_DIR="/opt/piper-voices"
```

## Usage

```bash
{baseDir}/bin/voice-reply "Text to speak" [language]
```

### Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| text | The text to convert to speech | (required) |
| language | `de` for German, `en` for English | auto-detect |

### Examples

```bash
# German (explicit)
{baseDir}/bin/voice-reply "Hallo, ich bin dein Assistent!" de

# English (explicit)
{baseDir}/bin/voice-reply "Hello, I am your assistant!" en

# Auto-detect (detects German from umlauts and common words)
{baseDir}/bin/voice-reply "Guten Tag, wie geht es dir?"

# Auto-detect (defaults to English)
{baseDir}/bin/voice-reply "The weather is nice today."
```

## Output Format

The script outputs two lines that OpenClaw processes for Telegram:

```
[[audio_as_voice]]
MEDIA:/tmp/voice-reply-output.ogg
```

- `[[audio_as_voice]]` - Tag that tells Telegram to display as voice bubble
- `MEDIA:path` - Path to the generated OGG Opus audio file

## Available Voices

| Language | Voice | Quality | Description |
|----------|-------|---------|-------------|
| German (de) | thorsten | medium | Natural male voice, clear pronunciation |
| English (en) | ryan | high | Clear US male voice, professional tone |

## Adding More Voices

Browse available Piper voices at:
- https://rhasspy.github.io/piper-samples/
- https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models

Download and extract to `$PIPER_VOICES_DIR`, then modify the script to include the new voice.

## Troubleshooting

### "TTS binary not found"
Ensure `SHERPA_ONNX_DIR` is set and contains `bin/sherpa-onnx-offline-tts`.

### "Failed to generate audio"
Check that voice model files exist: `*.onnx`, `tokens.txt`, `espeak-ng-data/`

### Audio plays as file instead of voice bubble
Ensure the output includes `[[audio_as_voice]]` tag on its own line before the `MEDIA:` line.

## Credits

- [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) - Offline speech processing
- [Piper](https://github.com/rhasspy/piper) - Fast local TTS voices
- [Thorsten Voice](https://github.com/thorstenMueller/Thorsten-Voice) - German voice dataset

## [Additional Markdown]

### README.md

# voice-reply

**Local Text-to-Speech for OpenClaw using Piper voices via sherpa-onnx**

Generate voice audio replies that work as Telegram voice notes - 100% offline, no API keys required.

## Features

- **100% Local** - No internet connection required after setup
- **No API Keys** - Completely free, no accounts needed
- **Multi-language** - German and English voices included (more available)
- **Telegram Ready** - Outputs as voice bubbles, not file attachments
- **Auto-detect Language** - Automatically selects the right voice

## Quick Start

### 1. Install Dependencies

```bash
cd scripts
sudo ./install.sh
```

This installs:
- sherpa-onnx runtime (~28 MB)
- German voice "thorsten" (~64 MB)
- English voice "ryan" (~110 MB)
- ffmpeg (if not present)

### 2. Add to OpenClaw

Copy the skill to your OpenClaw skills directory:

```bash
cp -r . ~/.openclaw/skills/voice-reply
```

### 3. Use It

Ask your OpenClaw agent:
- "Reply with a voice message"
- "Say that as audio"
- "Read this aloud: Hello world"

Or call directly:
```bash
/voice_reply "Hello, how are you?" en
```

## Voices

| Language | Voice | Quality | Size |
|----------|-------|---------|------|
| German | thorsten | medium | 64 MB |
| English | ryan | high | 110 MB |

More voices available at [Piper Samples](https://rhasspy.github.io/piper-samples/).

## Requirements

- Linux (Ubuntu 22.04+ recommended)
- ~200 MB disk space
- ~500 MB RAM during synthesis
- ffmpeg

## How It Works

1. Text is converted to speech using sherpa-onnx with Piper VITS models
2. WAV output is converted to OGG Opus (Telegram voice format)
3. Output includes `[[audio_as_voice]]` tag for Telegram voice bubbles

## Credits

- [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) - Offline speech processing
- [Piper](https://github.com/rhasspy/piper) - Fast local neural TTS
- [Thorsten Voice](https://github.com/thorstenMueller/Thorsten-Voice) - German voice dataset (CC0)

## License

MIT License


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "stolot0mt0m",
  "slug": "voice-reply",
  "displayName": "Voice Reply",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770046947534,
    "commit": "https://github.com/clawdbot/skills/commit/124d6a84490df4ef3797c6b678611d6e5bb9f206"
  },
  "history": []
}
```

### scripts/install.sh

```shell
#!/bin/bash
# voice-reply skill - Installation Script
# Installs sherpa-onnx runtime and Piper voice models
#
# Usage: sudo ./install.sh [--german-only|--english-only|--all]

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}=== Voice Reply Skill Installer ===${NC}"
echo ""

# Check if running as root
if [ "$EUID" -ne 0 ]; then
    echo -e "${RED}Error: Please run as root (sudo ./install.sh)${NC}"
    exit 1
fi

# Parse arguments
INSTALL_GERMAN=true
INSTALL_ENGLISH=true

case "${1:-all}" in
    --german-only)
        INSTALL_ENGLISH=false
        ;;
    --english-only)
        INSTALL_GERMAN=false
        ;;
    --all|"")
        ;;
    *)
        echo "Usage: $0 [--german-only|--english-only|--all]"
        exit 1
        ;;
esac

# Install ffmpeg if not present
echo -e "${YELLOW}[1/4] Checking ffmpeg...${NC}"
if ! command -v ffmpeg &> /dev/null; then
    echo "Installing ffmpeg..."
    apt update && apt install -y ffmpeg
else
    echo "ffmpeg already installed."
fi

# Install sherpa-onnx
echo ""
echo -e "${YELLOW}[2/4] Installing sherpa-onnx runtime...${NC}"
SHERPA_VERSION="v1.12.23"
SHERPA_DIR="/opt/sherpa-onnx"

if [ -x "$SHERPA_DIR/bin/sherpa-onnx-offline-tts" ]; then
    echo "sherpa-onnx already installed at $SHERPA_DIR"
else
    mkdir -p "$SHERPA_DIR"
    cd "$SHERPA_DIR"
    echo "Downloading sherpa-onnx $SHERPA_VERSION..."
    curl -L -o sherpa.tar.bz2 "https://github.com/k2-fsa/sherpa-onnx/releases/download/${SHERPA_VERSION}/sherpa-onnx-${SHERPA_VERSION}-linux-x64-shared.tar.bz2"
    echo "Extracting..."
    tar -xjf sherpa.tar.bz2 --strip-components=1
    rm sherpa.tar.bz2
    echo -e "${GREEN}sherpa-onnx installed successfully.${NC}"
fi

# Install voice models
echo ""
echo -e "${YELLOW}[3/4] Installing Piper voice models...${NC}"
VOICES_DIR="/opt/piper-voices"
mkdir -p "$VOICES_DIR"
cd "$VOICES_DIR"

if [ "$INSTALL_GERMAN" = true ]; then
    if [ -d "$VOICES_DIR/vits-piper-de_DE-thorsten-medium" ]; then
        echo "German voice (thorsten) already installed."
    else
        echo "Downloading German voice (thorsten-medium)..."
        curl -L -o thorsten.tar.bz2 "https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-de_DE-thorsten-medium.tar.bz2"
        tar -xjf thorsten.tar.bz2
        rm thorsten.tar.bz2
        echo -e "${GREEN}German voice installed.${NC}"
    fi
fi

if [ "$INSTALL_ENGLISH" = true ]; then
    if [ -d "$VOICES_DIR/vits-piper-en_US-ryan-high" ]; then
        echo "English voice (ryan) already installed."
    else
        echo "Downloading English voice (ryan-high)..."
        curl -L -o ryan.tar.bz2 "https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-en_US-ryan-high.tar.bz2"
        tar -xjf ryan.tar.bz2
        rm ryan.tar.bz2
        echo -e "${GREEN}English voice installed.${NC}"
    fi
fi

# Configuration info
echo ""
echo -e "${YELLOW}[4/4] Configuration...${NC}"
echo ""
echo "Add these environment variables to your OpenClaw service:"
echo ""
echo -e "${GREEN}  SHERPA_ONNX_DIR=/opt/sherpa-onnx${NC}"
echo -e "${GREEN}  PIPER_VOICES_DIR=/opt/piper-voices${NC}"
echo ""

# Test installation
echo -e "${YELLOW}Testing installation...${NC}"
TEST_OUTPUT=$("$SHERPA_DIR/bin/sherpa-onnx-offline-tts" \
    --vits-model="$VOICES_DIR/vits-piper-de_DE-thorsten-medium/de_DE-thorsten-medium.onnx" \
    --vits-tokens="$VOICES_DIR/vits-piper-de_DE-thorsten-medium/tokens.txt" \
    --vits-data-dir="$VOICES_DIR/vits-piper-de_DE-thorsten-medium/espeak-ng-data" \
    --output-filename="/tmp/test-voice-reply.wav" \
    "Test" 2>&1 || true)

if [ -f "/tmp/test-voice-reply.wav" ]; then
    rm /tmp/test-voice-reply.wav
    echo -e "${GREEN}Installation successful!${NC}"
else
    echo -e "${RED}Warning: Test failed. Please check the installation.${NC}"
fi

echo ""
echo -e "${GREEN}=== Installation Complete ===${NC}"
echo ""
echo "Disk usage:"
du -sh "$SHERPA_DIR" "$VOICES_DIR" 2>/dev/null || true
```

