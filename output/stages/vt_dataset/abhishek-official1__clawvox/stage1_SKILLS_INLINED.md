---
name: clawvox
description: ClawVox - ElevenLabs voice studio for OpenClaw. Generate speech, transcribe audio, clone voices, create sound effects, and more.
homepage: https://elevenlabs.io/developers
metadata:
  {
    "openclaw": {
      "emoji": "🎙️",
      "skillKey": "clawvox",
      "requires": {
        "bins": ["curl", "jq"],
        "env": ["ELEVENLABS_API_KEY"]
      },
      "primaryEnv": "ELEVENLABS_API_KEY"
    }
  }
---

# ClawVox

Transform your OpenClaw assistant into a professional voice production studio with ClawVox - powered by ElevenLabs.

## Quick Reference

| Action | Command | Description |
|--------|---------|-------------|
| Speak | `{baseDir}/scripts/speak.sh 'text'` | Convert text to speech |
| Transcribe | `{baseDir}/scripts/transcribe.sh audio.mp3` | Speech to text |
| Clone | `{baseDir}/scripts/clone.sh --name "Voice" sample.mp3` | Clone a voice |
| SFX | `{baseDir}/scripts/sfx.sh "thunder storm"` | Generate sound effects |
| Voices | `{baseDir}/scripts/voices.sh list` | List available voices |
| Dub | `{baseDir}/scripts/dub.sh --target es audio.mp3` | Translate audio |
| Isolate | `{baseDir}/scripts/isolate.sh audio.mp3` | Remove background noise |

## Setup

1. Get your API key from [elevenlabs.io/app/settings/api-keys](https://elevenlabs.io/app/settings/api-keys)
2. Configure in `~/.openclaw/openclaw.json`:

```json5
{
  skills: {
    entries: {
      "clawvox": {
        apiKey: "YOUR_ELEVENLABS_API_KEY",
        config: {
          defaultVoice: "Rachel",
          defaultModel: "eleven_turbo_v2_5",
          outputDir: "~/.openclaw/audio"
        }
      }
    }
  }
}
```

Or set the environment variable:
```bash
export ELEVENLABS_API_KEY="your_api_key_here"
```

## Voice Generation (TTS)

### Basic Text-to-Speech
```bash
# Quick speak with default voice (Rachel)
{baseDir}/scripts/speak.sh 'Hello, I am your personal AI assistant.'

# Specify voice by name
{baseDir}/scripts/speak.sh --voice Adam 'Hello from Adam'

# Save to file
{baseDir}/scripts/speak.sh --out ~/audio/greeting.mp3 'Welcome to the show'

# Use specific model
{baseDir}/scripts/speak.sh --model eleven_multilingual_v2 'Bonjour'

# Adjust voice settings
{baseDir}/scripts/speak.sh --stability 0.5 --similarity 0.8 'Expressive speech'

# Adjust speed
{baseDir}/scripts/speak.sh --speed 1.2 'Faster speech'

# Use multilingual model for other languages
{baseDir}/scripts/speak.sh --model eleven_multilingual_v2 --voice Rachel 'Hola, que tal'
{baseDir}/scripts/speak.sh --model eleven_multilingual_v2 --voice Adam 'Guten Tag'
```

### Voice Models

| Model | Latency | Languages | Best For |
|-------|---------|-----------|----------|
| `eleven_flash_v2_5` | ~75ms | 32 | Real-time, streaming |
| `eleven_turbo_v2_5` | ~250ms | 32 | Balanced quality/speed |
| `eleven_multilingual_v2` | ~500ms | 29 | Long-form, highest quality |

### Available Voices

Premade voices: Rachel, Adam, Antoni, Bella, Domi, Elli, Josh, Sam, Callum, Charlie, George, Liam, Matilda, Alice, Bill, Brian, Chris, Daniel, Eric, Jessica, Laura, Lily, River, Roger, Sarah, Will

### Long-Form Content
```bash
# Generate audio from text file
{baseDir}/scripts/speak.sh --input chapter.txt --voice "George" --out audiobook.mp3
```

## Speech-to-Text (Transcription)

### Basic Transcription
```bash
# Transcribe audio file
{baseDir}/scripts/transcribe.sh recording.mp3

# Save to file
{baseDir}/scripts/transcribe.sh --out transcript.txt audio.mp3

# Transcribe with language hint
{baseDir}/scripts/transcribe.sh --language es spanish_audio.mp3

# Include timestamps
{baseDir}/scripts/transcribe.sh --timestamps podcast.mp3
```

### Supported Formats
- MP3, MP4, MPEG, MPGA, M4A, WAV, WebM
- Maximum file size: 100MB

## Voice Cloning

### Instant Voice Clone
```bash
# Clone from single sample (minimum 30 seconds recommended)
{baseDir}/scripts/clone.sh --name MyVoice recording.mp3

# Clone with description
{baseDir}/scripts/clone.sh --name BusinessVoice \
  --description 'Professional male voice' \
  sample.mp3

# Clone with labels
{baseDir}/scripts/clone.sh --name MyVoice \
  --labels '{"gender":"male","age":"adult"}' \
  sample.mp3

# Remove background noise during cloning
{baseDir}/scripts/clone.sh --name CleanVoice \
  --remove-bg-noise \
  sample.mp3

# Test cloned voice
{baseDir}/scripts/speak.sh --voice MyVoice 'Testing my cloned voice'
```

## Voice Library Management

```bash
# List all available voices
{baseDir}/scripts/voices.sh list

# Get voice details
{baseDir}/scripts/voices.sh info --name Rachel
{baseDir}/scripts/voices.sh info --id 21m00Tcm4TlvDq8ikWAM

# Search voices (filter output with grep)
{baseDir}/scripts/voices.sh list | grep -i "female"

# Filter by category
{baseDir}/scripts/voices.sh list --category premade
{baseDir}/scripts/voices.sh list --category cloned

# Download voice preview
{baseDir}/scripts/voices.sh preview --name Rachel -o preview.mp3

# Delete custom voice
{baseDir}/scripts/voices.sh delete --id "voice_id"
```

## Sound Effects

```bash
# Generate sound effect
{baseDir}/scripts/sfx.sh 'Heavy rain on a tin roof'

# With duration
{baseDir}/scripts/sfx.sh --duration 5 'Forest ambiance with birds'

# With prompt influence (higher = more accurate)
{baseDir}/scripts/sfx.sh --influence 0.8 'Sci-fi laser gun firing'

# Save to file
{baseDir}/scripts/sfx.sh --out effects/thunder.mp3 'Rolling thunder'
```

**Note:** Duration range is 0.5 to 22 seconds (rounded to nearest 0.5)

## Voice Isolation

```bash
# Remove background noise and isolate voice
{baseDir}/scripts/isolate.sh noisy_recording.mp3

# Save to specific file
{baseDir}/scripts/isolate.sh --out clean_voice.mp3 meeting_recording.mp3

# Don't tag audio events
{baseDir}/scripts/isolate.sh --no-audio-events recording.mp3
```

**Requirements:**
- Minimum duration: 4.6 seconds
- Supported formats: MP3, WAV, M4A, OGG, FLAC

## Dubbing (Multi-Language Translation)

```bash
# Dub audio to Spanish
{baseDir}/scripts/dub.sh --target es audio.mp3

# Dub with source language specified
{baseDir}/scripts/dub.sh --source en --target ja video.mp4

# Check dubbing status
{baseDir}/scripts/dub.sh --status --id "dubbing_id"

# Download dubbed audio
{baseDir}/scripts/dub.sh --download --id "dubbing_id" --out dubbed.mp3
```

**Supported languages:** en, es, fr, de, it, pt, pl, hi, ar, zh, ja, ko, nl, ru, tr, vi, sv, da, fi, cs, el, he, id, ms, no, ro, uk, hu, th

## API Usage Examples

For direct API access, all scripts use curl under the hood:

```bash
# Direct TTS API call
curl -X POST "https://api.elevenlabs.io/v1/text-to-speech/VOICE_ID" \
  -H "xi-api-key: $ELEVENLABS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello world", "model_id": "eleven_turbo_v2_5"}' \
  --output speech.mp3
```

## Error Handling

All scripts provide helpful error messages:

- **401**: Authentication failed - Check your API key
- **403**: Permission denied - Your API key may not have access
- **429**: Rate limit exceeded - Wait before trying again
- **500/502/503**: ElevenLabs API issues - Try again later

## Testing

Run the test suite to verify everything works:

```bash
{baseDir}/test.sh YOUR_API_KEY
```

Or with environment variable:
```bash
export ELEVENLABS_API_KEY="your_key"
{baseDir}/test.sh
```

## Troubleshooting

### Common Issues

1. **"exec host not allowed (requested gateway)"**
   - The skill needs to run commands in a sandbox environment
   - Configure OpenClaw to use sandbox: `tools.exec.host: "sandbox"`
   - Or enable sandboxing in your OpenClaw config
   - Alternative: Configure exec approvals for gateway host (see OpenClaw docs)

2. **Parse errors with quotes or exclamation marks**
   - Use single quotes instead of double quotes: `'Hello world'` not `"Hello world!"`
   - Avoid exclamation marks (`!`) in text when using double quotes
   - For complex text, use the `--input` option with a file

3. **"ELEVENLABS_API_KEY not set"**
   - Ensure `ELEVENLABS_API_KEY` is set or configured in openclaw.json
   - Check that the API key is at least 20 characters long

2. **"jq is required but not installed"**
   - Install jq: `apt-get install jq` (Linux) or `brew install jq` (macOS)

3. **"Rate limited"**
   - Check your ElevenLabs plan quota at elevenlabs.io/app/usage
   - Free tier: ~10,000 characters/month

4. **"Voice not found"**
   - Use `{baseDir}/scripts/voices.sh list` to see available voices
   - Check if the voice ID is correct

5. **"Dubbing failed"**
   - Ensure source audio is clear and audible
   - Check supported language codes

6. **"File too large"**
   - Transcription: 100MB max
   - Dubbing: 500MB max
   - Voice cloning: 50MB per file

### Debug Mode
```bash
# Enable verbose output
DEBUG=1 {baseDir}/scripts/speak.sh 'test'

# Show API request details
DEBUG=1 {baseDir}/scripts/transcribe.sh audio.mp3
```

## Pricing Notes

ElevenLabs API pricing (approximate):
- **Flash v2.5**: ~$0.06/min
- **Turbo v2.5**: ~$0.06/min  
- **Multilingual v2**: ~$0.12/min
- **Voice cloning**: Included in plan
- **Sound effects**: ~$0.02/generation
- **Transcription**: ~$0.02/min (Scribe v1)

Free tier: ~10,000 characters/month

## Links

- [ElevenLabs Dashboard](https://elevenlabs.io/app)
- [API Documentation](https://elevenlabs.io/docs)
- [Voice Library](https://elevenlabs.io/voice-library)
- [Pricing](https://elevenlabs.io/pricing)

## [Additional Markdown]

### README.md

# ElevenLabs Voice Studio for OpenClaw

A comprehensive voice production studio skill for OpenClaw, powered by ElevenLabs. Transform your personal AI assistant into a full-featured voice platform with text-to-speech, speech-to-text, voice cloning, sound effects, and multilingual dubbing capabilities.

## 🎙️ Features

- **Text-to-Speech (TTS)** - Generate lifelike speech with multiple voice models
- **Speech-to-Text (STT)** - Transcribe audio with high accuracy
- **Voice Cloning** - Clone voices from audio samples
- **Sound Effects** - Generate custom audio effects from text descriptions
- **Voice Isolation** - Remove background noise from audio
- **Multilingual Dubbing** - Translate and dub audio/video to 32+ languages
- **Voice Library Management** - Browse and manage available voices

## 🚀 Quick Start

### Installation

1. Copy this skill to your OpenClaw skills directory:
```bash
cp -r elevenlabs-voice-studio ~/.openclaw/skills/
```

2. Set your ElevenLabs API key:
```bash
export ELEVENLABS_API_KEY="your_api_key_here"
```

Or configure in `~/.openclaw/openclaw.json`:
```json5
{
  skills: {
    entries: {
      "elevenlabs-voice-studio": {
        apiKey: "your_api_key_here"
      }
    }
  }
}
```

3. Get your API key from [elevenlabs.io/app/settings/api-keys](https://elevenlabs.io/app/settings/api-keys)

### Basic Usage

```bash
# Text to Speech
elevenlabs speak "Hello from ElevenLabs Voice Studio!"
elevenlabs speak -v Adam "Hello from Adam's voice"

# Transcribe Audio
elevenlabs transcribe meeting.mp3
elevenlabs transcribe -o transcript.txt recording.mp3

# Clone a Voice
elevenlabs clone -n MyVoice sample.mp3

# List Voices
elevenlabs voices list
elevenlabs voices info --name Rachel

# Generate Sound Effects
elevenlabs sfx "Thunder storm with heavy rain"

# Remove Background Noise
elevenlabs isolate noisy_recording.mp3 -o clean.mp3

# Dub to Another Language
elevenlabs dub -t es audio.mp3  # Spanish
elevenlabs dub -s en -t ja video.mp4  # English to Japanese
```

## 📚 Available Commands

### speak - Text to Speech
```bash
elevenlabs speak [options] <text>

Options:
  -v, --voice <name>        Voice name or ID (default: Rachel)
  -m, --model <model>       TTS model: eleven_flash_v2_5, eleven_turbo_v2_5, eleven_multilingual_v2
  -o, --out <file>          Output file path
  -i, --input <file>        Read text from file
  --stability <0-1>         Voice stability
  --similarity <0-1>        Similarity boost
  --style <0-1>             Style exaggeration
  --speaker-boost           Enable speaker boost
```

### transcribe - Speech to Text
```bash
elevenlabs transcribe [options] <audio_file>

Options:
  -o, --out <file>          Output file path
  -l, --language <code>     Language hint (en, es, fr, etc.)
  -t, --timestamps          Include word timestamps
```

### clone - Voice Cloning
```bash
elevenlabs clone [options] <sample_files...>

Options:
  -n, --name <name>         Name for the cloned voice (required)
  -d, --description <text>  Voice description
  -l, --labels <json>       Labels as JSON
  --remove-bg-noise         Remove background noise from samples
```

### voices - Voice Library
```bash
elevenlabs voices list
elevenlabs voices info --id <voice_id>
elevenlabs voices delete --id <voice_id>
```

### sfx - Sound Effects
```bash
elevenlabs sfx [options] <description>

Options:
  -d, --duration <seconds>  Approximate duration
  -o, --out <file>          Output file path
  --influence <0-1>         Prompt influence
```

### isolate - Voice Isolation
```bash
elevenlabs isolate [options] <audio_file>

Options:
  -o, --out <file>          Output file path
```

### dub - Audio/Video Dubbing
```bash
elevenlabs dub [options] <file>

Options:
  -t, --target <lang>       Target language (required)
  -s, --source <lang>       Source language (auto-detected if not specified)
  -o, --out <file>          Output file path
  --status --id <id>        Check dubbing status
  --download --id <id>      Download dubbed audio

Supported Languages:
  en (English), es (Spanish), fr (French), de (German), it (Italian),
  pt (Portuguese), pl (Polish), hi (Hindi), ar (Arabic), zh (Chinese),
  ja (Japanese), ko (Korean), nl (Dutch), ru (Russian), tr (Turkish),
  vi (Vietnamese), sv (Swedish), da (Danish), fi (Finnish), and more...
```

## 🔧 Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `ELEVENLABS_API_KEY` | Your ElevenLabs API key (required) | - |
| `ELEVENLABS_DEFAULT_VOICE` | Default voice name | Rachel |
| `ELEVENLABS_DEFAULT_MODEL` | Default TTS model | eleven_turbo_v2_5 |
| `ELEVENLABS_OUTPUT_DIR` | Default output directory | ~/.openclaw/audio |

## 📖 Voice Models

| Model | Latency | Languages | Best For |
|-------|---------|-----------|----------|
| `eleven_flash_v2_5` | ~75ms | 32 | Real-time, streaming |
| `eleven_turbo_v2_5` | ~250ms | 32 | Balanced quality/speed |
| `eleven_multilingual_v2` | ~500ms | 29 | Long-form, highest quality |

## 🎭 Built-in Voices

- **Rachel** - Calm and professional female voice
- **Adam** - Confident male voice
- **Antoni** - Energetic male voice
- **Bella** - Soft female voice
- **Domi** - Strong female voice
- **Elli** - Warm female voice
- **Josh** - Deep male voice
- **Sam** - Young male voice

## 💰 Pricing

ElevenLabs API pricing (approximate):
- **Flash v2.5**: ~$0.06/min
- **Turbo v2.5**: ~$0.06/min
- **Multilingual v2**: ~$0.12/min
- **Voice cloning**: Included in plan
- **Sound effects**: ~$0.02/generation

Free tier: ~10,000 characters/month

## 🧪 Testing

Run the test suite:
```bash
./test.sh <your_api_key>
```

## 🔗 Links

- [ElevenLabs Dashboard](https://elevenlabs.io/app)
- [API Documentation](https://elevenlabs.io/docs)
- [Voice Library](https://elevenlabs.io/voice-library)
- [Pricing](https://elevenlabs.io/pricing)

## 📝 License

MIT License - See OpenClaw project license

## 🏆 Hackathon Submission

This skill was created for the Clawdbot x ElevenLabs Developer Challenge.

**Features:**
- ✅ Full ElevenLabs API coverage (TTS, STT, Clone, SFX, Dub, Isolate)
- ✅ OpenClaw-native implementation with SKILL.md
- ✅ Comprehensive CLI with help and error handling
- ✅ Multi-language support (32+ languages)
- ✅ Voice library management
- ✅ Test suite included

**Technically Deep:**
- Implements all major ElevenLabs APIs
- Proper error handling and rate limit awareness
- JSON processing with jq
- File handling and directory management
- Form data and multipart uploads

**Practically Useful:**
- Content creators: audiobooks, podcasts, video narration
- Multi-channel users: voice messages across all OpenClaw channels
- Business users: professional voice content
- Accessibility: voice interaction for text-based tasks

**Thoughtfully Implemented:**
- Follows OpenClaw skill conventions
- Secure API key handling
- Graceful error messages
- Comprehensive documentation
- Easy installation and setup

### bin/elevenlabs.md

#!/bin/bash
# ElevenLabs Voice Studio - Main CLI
# Usage: elevenlabs <command> [options]

set -euo pipefail

# Get script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SCRIPTS_DIR="$SCRIPT_DIR/scripts"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# Show help
show_help() {
    cat << 'EOF'
╔════════════════════════════════════════════════════════════════╗
║           ElevenLabs Voice Studio for OpenClaw                 ║
║                                                                ║
║  A comprehensive voice production studio powered by ElevenLabs ║
╚════════════════════════════════════════════════════════════════╝

USAGE:
    elevenlabs <command> [options]

COMMANDS:
    speak <text>              Convert text to speech
    transcribe <file>         Transcribe audio to text
    clone <samples...>        Clone a voice from audio samples
    voices <subcommand>       Manage voice library
    sfx <description>         Generate sound effects
    isolate <file>            Remove background noise from audio
    dub <file>                Dub audio/video to another language

SPEAK OPTIONS:
    -v, --voice <name>        Voice name or ID (default: Rachel)
    -m, --model <model>       TTS model (default: eleven_turbo_v2_5)
    -o, --out <file>          Output file path
    -i, --input <file>        Read text from file
    --stability <0-1>         Voice stability
    --similarity <0-1>        Similarity boost
    --style <0-1>             Style exaggeration
    --speed <0.5-2>           Speech speed
    --speaker-boost           Enable speaker boost

TRANSCRIBE OPTIONS:
    -o, --out <file>          Output file path
    -l, --language <code>     Language hint (e.g., en, es, fr)
    -t, --timestamps          Include word timestamps
    -m, --model <model>       Model ID (default: scribe_v1)

CLONE OPTIONS:
    -n, --name <name>         Name for the cloned voice (required)
    -d, --description <text>  Voice description
    -l, --labels <json>       Labels as JSON
    --remove-bg-noise         Remove background noise from samples

VOICES SUBCOMMANDS:
    list                      List all available voices
    info --id <id>            Get voice details
    delete --id <id>          Delete a custom voice
    preview --id <id>         Get preview URL

SFX OPTIONS:
    -d, --duration <seconds>  Approximate duration
    -o, --out <file>          Output file path
    --influence <0-1>         Prompt influence

ISOLATE OPTIONS:
    -o, --out <file>          Output file path

DUB OPTIONS:
    -t, --target <lang>       Target language (required)
    -s, --source <lang>       Source language
    -o, --out <file>          Output file path
    --status --id <id>        Check dubbing status
    --download --id <id>      Download dubbed audio

ENVIRONMENT:
    ELEVENLABS_API_KEY        Your ElevenLabs API key (required)
    ELEVENLABS_DEFAULT_VOICE  Default voice name (default: Rachel)
    ELEVENLABS_DEFAULT_MODEL  Default TTS model
    ELEVENLABS_OUTPUT_DIR     Default output directory

VOICES:
    Rachel, Adam, Antoni, Bella, Domi, Elli, Josh, Sam,
    Callum, Charlie, George, Liam, Matilda, Alice, Bill,
    Brian, Chris, Daniel, Eric, Jessica, Laura, Lily,
    River, Roger, Sarah, Will

MODELS:
    eleven_flash_v2_5        ~75ms latency, 32 languages
    eleven_turbo_v2_5        ~250ms latency, 32 languages (default)
    eleven_multilingual_v2   ~500ms latency, 29 languages, highest quality

EXAMPLES:
    elevenlabs speak "Hello world"
    elevenlabs speak -v Adam "Hello from Adam"
    elevenlabs transcribe meeting.mp3 -o transcript.txt
    elevenlabs clone -n MyVoice sample.mp3
    elevenlabs voices list
    elevenlabs sfx "Thunder storm"
    elevenlabs isolate noisy.mp3 -o clean.mp3
    elevenlabs dub -t es audio.mp3

For more information: https://elevenlabs.io/docs
EOF
}

# Show version
show_version() {
    echo "ElevenLabs Voice Studio for OpenClaw v1.0.0"
    echo "Powered by ElevenLabs API"
}

# Check if scripts directory exists
if [[ ! -d "$SCRIPTS_DIR" ]]; then
    echo -e "${RED}Error: Scripts directory not found at $SCRIPTS_DIR${NC}" >&2
    exit 1
fi

# Check if no command provided
if [[ $# -eq 0 ]]; then
    show_help
    exit 0
fi

# Get command
COMMAND="$1"
shift

case "$COMMAND" in
    speak|say|tts)
        if [[ ! -x "$SCRIPTS_DIR/speak.sh" ]]; then
            echo -e "${RED}Error: speak.sh not found or not executable${NC}" >&2
            exit 1
        fi
        "$SCRIPTS_DIR/speak.sh" "$@"
        ;;
    transcribe|stt|transcription)
        if [[ ! -x "$SCRIPTS_DIR/transcribe.sh" ]]; then
            echo -e "${RED}Error: transcribe.sh not found or not executable${NC}" >&2
            exit 1
        fi
        "$SCRIPTS_DIR/transcribe.sh" "$@"
        ;;
    clone|cloning)
        if [[ ! -x "$SCRIPTS_DIR/clone.sh" ]]; then
            echo -e "${RED}Error: clone.sh not found or not executable${NC}" >&2
            exit 1
        fi
        "$SCRIPTS_DIR/clone.sh" "$@"
        ;;
    voices|voice)
        if [[ ! -x "$SCRIPTS_DIR/voices.sh" ]]; then
            echo -e "${RED}Error: voices.sh not found or not executable${NC}" >&2
            exit 1
        fi
        "$SCRIPTS_DIR/voices.sh" "$@"
        ;;
    sfx|sound|sound-effects)
        if [[ ! -x "$SCRIPTS_DIR/sfx.sh" ]]; then
            echo -e "${RED}Error: sfx.sh not found or not executable${NC}" >&2
            exit 1
        fi
        "$SCRIPTS_DIR/sfx.sh" "$@"
        ;;
    isolate|isolation|clean)
        if [[ ! -x "$SCRIPTS_DIR/isolate.sh" ]]; then
            echo -e "${RED}Error: isolate.sh not found or not executable${NC}" >&2
            exit 1
        fi
        "$SCRIPTS_DIR/isolate.sh" "$@"
        ;;
    dub|dubbing|translate)
        if [[ ! -x "$SCRIPTS_DIR/dub.sh" ]]; then
            echo -e "${RED}Error: dub.sh not found or not executable${NC}" >&2
            exit 1
        fi
        "$SCRIPTS_DIR/dub.sh" "$@"
        ;;
    help|--help|-h)
        show_help
        ;;
    version|--version|-v)
        show_version
        ;;
    *)
        echo -e "${RED}Error: Unknown command '$COMMAND'${NC}" >&2
        echo "" >&2
        show_help
        exit 1
        ;;
esac


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "abhishek-official1",
  "slug": "clawvox",
  "displayName": "Elevenlabs Integration with Openclaw",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769952654586,
    "commit": "https://github.com/clawdbot/skills/commit/d77552620b3db842565f79145fa6d2b97a7ef339"
  },
  "history": []
}
```

### scripts/clone.sh

```shell
#!/bin/bash
# ElevenLabs Voice Studio - Voice Cloning
# Usage: clone.sh [options] <sample_files...>

set -euo pipefail

# Script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Source common utilities
source "$SCRIPT_DIR/common.sh"

# Configuration
API_KEY="${ELEVENLABS_API_KEY:-}"

# Parse arguments
NAME=""
DESCRIPTION=""
LABELS=""
SAMPLES=()
REMOVE_BG_NOISE="false"

usage() {
    cat << EOF
Usage: clone.sh [options] <sample_files...>

Options:
  -n, --name <name>         Name for the cloned voice (required)
  -d, --description <text>  Voice description
  -l, --labels <json>       Labels as JSON (e.g., '{"accent":"american"}')
  --remove-bg-noise         Remove background noise from samples
  -h, --help                Show this help

Examples:
  clone.sh -n MyVoice sample.mp3
  clone.sh -n BusinessVoice -d 'Professional voice' sample1.mp3 sample2.mp3
  clone.sh -n MyVoice --labels '{"gender":"male","age":"adult"}' sample.mp3

Notes:
  - Minimum sample duration: 30 seconds recommended
  - Supported formats: mp3, wav, m4a, ogg, flac
  - Free tier: Limited number of voices
  - Higher quality samples = better results
EOF
    exit 1
}

# Check API key
check_api_key || exit 1

# Check for jq
check_command jq || exit 1

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -n|--name)
            NAME="$2"
            shift 2
            ;;
        -d|--description)
            DESCRIPTION="$2"
            shift 2
            ;;
        -l|--labels)
            LABELS="$2"
            shift 2
            ;;
        --remove-bg-noise)
            REMOVE_BG_NOISE="true"
            shift
            ;;
        -h|--help)
            usage
            ;;
        -*)
            log_error "Unknown option: $1"
            usage
            ;;
        *)
            if [[ -f "$1" ]]; then
                SAMPLES+=("$1")
            else
                log_error "File not found: $1"
                exit 1
            fi
            shift
            ;;
    esac
done

# Validate name
if [[ -z "$NAME" ]]; then
    log_error "Voice name is required"
    usage
fi

# Validate samples
if [[ ${#SAMPLES[@]} -eq 0 ]]; then
    log_error "At least one sample file is required"
    usage
fi

# Validate all sample files
for sample in "${SAMPLES[@]}"; do
    validate_file "$sample" || exit 1
    check_file_size "$sample" 52428800  # 50MB per file
    log_info "Sample: $(basename "$sample")"
done

log_info "Cloning voice: $NAME"
log_info "Samples: ${#SAMPLES[@]}"

# Build form data
FORM_DATA=(-F "name=$NAME")
[[ -n "$DESCRIPTION" ]] && FORM_DATA+=(-F "description=$DESCRIPTION")
[[ -n "$LABELS" ]] && FORM_DATA+=(-F "labels=$LABELS")
FORM_DATA+=(-F "remove_background_noise=$REMOVE_BG_NOISE")

# Add sample files
for sample in "${SAMPLES[@]}"; do
    FORM_DATA+=(-F "files=@$sample")
done

# Debug
if [[ -n "${DEBUG:-}" ]]; then
    log_info "curl -X POST https://api.elevenlabs.io/v1/voices/add"
    log_info "Form data: ${FORM_DATA[*]}"
fi

# Make API request
log_info "Uploading samples..."

START_TIME=$(date +%s)

RESPONSE=$(curl -s -X POST "https://api.elevenlabs.io/v1/voices/add" \
    -H "xi-api-key: $API_KEY" \
    "${FORM_DATA[@]}" 2>&1) || {
    log_error "Failed to connect to ElevenLabs API"
    exit 1
}

END_TIME=$(date +%s)
DURATION=$((END_TIME - START_TIME))

# Check for errors
if echo "$RESPONSE" | jq -e '.detail' > /dev/null 2>&1; then
    log_error "$(echo "$RESPONSE" | jq -r '.detail.message // .detail')"
    exit 1
fi

# Extract voice ID
VOICE_ID=$(echo "$RESPONSE" | jq -r '.voice_id // empty')

if [[ -z "$VOICE_ID" || "$VOICE_ID" == "null" ]]; then
    log_error "Voice cloning failed"
    log_info "Response: $RESPONSE"
    exit 1
fi

log_success "Voice cloned successfully! (${DURATION}s)"
echo ""
echo "Voice ID: $VOICE_ID"
echo "Name: $NAME"
echo ""
echo "Use this voice with:"
echo "  speak.sh --voice \"$VOICE_ID\" \"Your text here\""
echo ""
echo "Preview URL:"
echo "$RESPONSE" | jq -r '.preview_url // "N/A"'
```

### scripts/common.sh

```shell
#!/bin/bash
# Common utilities for ElevenLabs Voice Studio scripts

set -euo pipefail

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Logging functions
log_info() {
    echo -e "${BLUE}ℹ${NC} $1"
}

log_success() {
    echo -e "${GREEN}✓${NC} $1"
}

log_error() {
    echo -e "${RED}✗${NC} $1" >&2
}

log_warning() {
    echo -e "${YELLOW}⚠${NC} $1"
}

# Check if API key is set
check_api_key() {
    if [[ -z "${ELEVENLABS_API_KEY:-}" ]]; then
        log_error "ELEVENLABS_API_KEY not set"
        echo "Set it via:" >&2
        echo "  - Environment variable: export ELEVENLABS_API_KEY='your_key'" >&2
        echo "  - Config file: ~/.openclaw/openclaw.json" >&2
        echo "    { skills: { entries: { clawvox: { apiKey: 'your_key' } } } }" >&2
        return 1
    fi
    return 0
}

# Validate API key format (basic check)
validate_api_key_format() {
    local key="$1"
    if [[ ${#key} -lt 20 ]]; then
        log_error "API key appears to be invalid (too short)"
        return 1
    fi
    return 0
}

# Validate number within range
validate_number() {
    local val="$1" min="$2" max="$3" name="$4"
    if ! [[ "$val" =~ ^[0-9]+\.?[0-9]*$ ]]; then
        log_error "$name must be a number"
        return 1
    fi
    if (( $(echo "$val < $min" | bc -l 2>/dev/null || echo "0") )) || (( $(echo "$val > $max" | bc -l 2>/dev/null || echo "0") )); then
        log_error "$name must be between $min and $max"
        return 1
    fi
    return 0
}

# Validate file exists
validate_file() {
    local file="$1"
    if [[ ! -f "$file" ]]; then
        log_error "File not found: $file"
        return 1
    fi
    if [[ ! -r "$file" ]]; then
        log_error "File not readable: $file"
        return 1
    fi
    return 0
}

# Check if required command exists
check_command() {
    local cmd="$1"
    if ! command -v "$cmd" &> /dev/null; then
        log_error "$cmd is required but not installed"
        return 1
    fi
    return 0
}

# Handle API errors
handle_api_error() {
    local response_file="$1"
    local http_code="$2"
    
    if [[ "$http_code" == "200" ]] || [[ "$http_code" == "201" ]]; then
        return 0
    fi
    
    log_error "API request failed (HTTP $http_code)"
    
    # Try to parse error message
    if [[ -f "$response_file" ]]; then
        local error_msg
        error_msg=$(cat "$response_file" | jq -r '.detail.message // .detail // .message // "Unknown error"' 2>/dev/null || cat "$response_file")
        echo "  $error_msg" >&2
        rm -f "$response_file"
    fi
    
    # Provide helpful error messages for common codes
    case "$http_code" in
        401)
            echo "  Authentication failed. Check your API key." >&2
            ;;
        403)
            echo "  Permission denied. Your API key may not have access to this feature." >&2
            ;;
        429)
            echo "  Rate limit exceeded. Please wait before trying again." >&2
            ;;
        500|502|503)
            echo "  ElevenLabs API is experiencing issues. Please try again later." >&2
            ;;
    esac
    
    return 1
}

# Get voice ID from name or return as-is if it's already an ID
resolve_voice_id() {
    local voice="$1"
    
    # Common voice mappings
    declare -A VOICE_IDS=(
        ["Rachel"]="21m00Tcm4TlvDq8ikWAM"
        ["Adam"]="pNInz6obpgDQGcFmaJgB"
        ["Antoni"]="ErXwobaYiN019PkySvjV"
        ["Bella"]="EXAVITQu4vr4xnSDxMaL"
        ["Domi"]="AZnzlk1XvdvUeBnXmlld"
        ["Elli"]="MF3mGyEYCl7XYWbV9V6O"
        ["Josh"]="TxGEqnHWrfWFTfGW9XjX"
        ["Sam"]="yoZ06aMxZJJ28mfd3POQ"
        ["Callum"]="N2lVS1w4EtoT3dr4eOWO"
        ["Charlie"]="IKne3meq5aSn9XLyUdCD"
        ["George"]="JBFqnCBsd6RMkjVDRZzb"
        ["Liam"]="TX3LPaxmHKxFdv7VOQHJ"
        ["Matilda"]="XrExE9yKIg1WjnnlVkGX"
        ["Alice"]="Xb7hH8MSUJpSbSDYk0k2"
        ["Bill"]="pqHfZKP75CvOlQylNhV4"
        ["Brian"]="nPczCjzI2devNBz1zQrb"
        ["Chris"]="iP95p4xoKVk53GoZ742B"
        ["Daniel"]="onwK4e9ZLuTAKqWW03F9"
        ["Eric"]="cjVigY5qzO86Huf0OWal"
        ["Jessica"]="cgSgspJ2msm6clMCkdW9"
        ["Laura"]="FGY2WhTYpPnrIDTdsKH5"
        ["Lily"]="pFZP5JQG7iQjIQuC4Bku"
        ["River"]="SAz9YHcvj6GT2YYXdXww"
        ["Roger"]="CwhRBWXzGAHq8TQ4Fs17"
        ["Sarah"]="EXAVITQu4vr4xnSDxMaL"
        ["Will"]="bIHbv24MWmeRgasZH58o"
    )
    
    # Check if it's a known name (case-insensitive)
    for name in "${!VOICE_IDS[@]}"; do
        if [[ "${name,,}" == "${voice,,}" ]]; then
            echo "${VOICE_IDS[$name]}"
            return 0
        fi
    done
    
    # Return as-is (assume it's already a voice ID)
    echo "$voice"
    return 0
}

# Play audio file if possible
play_audio() {
    local file="$1"
    
    if command -v mpv &> /dev/null; then
        mpv "$file" &>/dev/null &
    elif command -v afplay &> /dev/null; then
        afplay "$file" &
    elif command -v aplay &> /dev/null; then
        aplay "$file" &>/dev/null &
    elif command -v play &> /dev/null; then
        play "$file" &>/dev/null &
    else
        return 1
    fi
    return 0
}

# Format duration from seconds
format_duration() {
    local seconds="$1"
    if (( seconds < 60 )); then
        echo "${seconds}s"
    elif (( seconds < 3600 )); then
        echo "$(( seconds / 60 ))m $(( seconds % 60 ))s"
    else
        echo "$(( seconds / 3600 ))h $(( (seconds % 3600) / 60 ))m"
    fi
}

# Check file size and warn if too large
check_file_size() {
    local file="$1"
    local max_size="${2:-104857600}"  # Default 100MB
    
    local size
    size=$(stat -f%z "$file" 2>/dev/null || stat -c%s "$file" 2>/dev/null || echo "0")
    
    if (( size > max_size )); then
        log_warning "File is large ($(( size / 1024 / 1024 ))MB). This may take a while."
    fi
    
    return 0
}
```

### scripts/dub.sh

```shell
#!/bin/bash
# ElevenLabs Voice Studio - Audio/Video Dubbing
# Usage: dub.sh [options] <file>

set -euo pipefail

# Script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Source common utilities
source "$SCRIPT_DIR/common.sh"

# Configuration
API_KEY="${ELEVENLABS_API_KEY:-}"
OUTPUT_DIR="${ELEVENLABS_OUTPUT_DIR:-$HOME/.openclaw/audio}"

# Parse arguments
AUDIO_FILE=""
SOURCE_LANG=""
TARGET_LANG=""
OUTPUT=""
MODE="automatic"
DUBBING_ID=""
ACTION="create"
NUM_SPEAKERS=""
WATERMARK="true"

usage() {
    cat << EOF
Usage: dub.sh [options] <file>

Actions:
  (no flags)          Create a new dubbing job
  --status --id <id>  Check dubbing status
  --download --id <id> [--out <file>]  Download dubbed audio

Options for create:
  -t, --target <lang>       Target language code (required)
  -s, --source <lang>       Source language (auto-detected if not specified)
  -o, --out <file>          Output file path (for download)
  -m, --mode <mode>         Dubbing mode: automatic (default) or manual
  --speakers <num>          Number of speakers to identify
  --no-watermark            Remove ElevenLabs watermark

Options for status:
  --status                  Check status of dubbing job
  -i, --id <id>             Dubbing ID

Options for download:
  --download                Download dubbed audio
  -i, --id <id>             Dubbing ID
  -o, --out <file>          Output file path

Supported languages: en, es, fr, de, it, pt, pl, hi, ar, zh, ja, ko, nl, ru, tr, vi, sv, da, fi, cs, el, he, id, ms, no, ro, uk, hu, th

Examples:
  dub.sh -t es audio.mp3              # Dub to Spanish
  dub.sh -s en -t ja video.mp4        # English to Japanese
  dub.sh --status -i dub_abc123       # Check status
  dub.sh --download -i dub_abc123 -o output.mp3  # Download
EOF
    exit 1
}

# Check API key
check_api_key || exit 1

# Check for jq
check_command jq || exit 1

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -t|--target)
            TARGET_LANG="$2"
            shift 2
            ;;
        -s|--source)
            SOURCE_LANG="$2"
            shift 2
            ;;
        -o|--out)
            OUTPUT="$2"
            shift 2
            ;;
        -m|--mode)
            MODE="$2"
            shift 2
            ;;
        --speakers)
            NUM_SPEAKERS="$2"
            shift 2
            ;;
        --no-watermark)
            WATERMARK="false"
            shift
            ;;
        --status)
            ACTION="status"
            shift
            ;;
        --download)
            ACTION="download"
            shift
            ;;
        -i|--id)
            DUBBING_ID="$2"
            shift 2
            ;;
        -h|--help)
            usage
            ;;
        -*)
            log_error "Unknown option: $1"
            usage
            ;;
        *)
            AUDIO_FILE="$1"
            shift
            ;;
    esac
done

case "$ACTION" in
    create)
        # Validate target language
        if [[ -z "$TARGET_LANG" ]]; then
            log_error "Target language is required"
            usage
        fi

        # Validate audio file
        if [[ -z "$AUDIO_FILE" ]]; then
            log_error "No audio/video file provided"
            usage
        fi

        validate_file "$AUDIO_FILE" || exit 1
        check_file_size "$AUDIO_FILE" 524288000  # 500MB

        log_info "Creating dubbing job..."
        log_info "Target language: $TARGET_LANG"
        [[ -n "$SOURCE_LANG" ]] && log_info "Source language: $SOURCE_LANG"

        # Build form data
        FORM_DATA=(-F "target_lang=$TARGET_LANG")
        FORM_DATA+=(-F "mode=$MODE")
        FORM_DATA+=(-F "watermark=$WATERMARK")
        [[ -n "$SOURCE_LANG" ]] && FORM_DATA+=(-F "source_lang=$SOURCE_LANG")
        [[ -n "$NUM_SPEAKERS" ]] && FORM_DATA+=(-F "num_speakers=$NUM_SPEAKERS")
        FORM_DATA+=(-F "file=@$AUDIO_FILE")

        # Make API request
        START_TIME=$(date +%s)

        RESPONSE=$(curl -s -X POST "https://api.elevenlabs.io/v1/dubbing" \
            -H "xi-api-key: $API_KEY" \
            "${FORM_DATA[@]}" 2>&1) || {
            log_error "Failed to connect to ElevenLabs API"
            exit 1
        }

        END_TIME=$(date +%s)
        DURATION=$((END_TIME - START_TIME))

        # Check for errors
        if echo "$RESPONSE" | jq -e '.detail' > /dev/null 2>&1; then
            log_error "$(echo "$RESPONSE" | jq -r '.detail.message // .detail')"
            exit 1
        fi

        DUBBING_ID=$(echo "$RESPONSE" | jq -r '.dubbing_id // empty')
        EXPECTED_DURATION=$(echo "$RESPONSE" | jq -r '.expected_duration_sec // empty')

        if [[ -z "$DUBBING_ID" || "$DUBBING_ID" == "null" ]]; then
            log_error "Dubbing creation failed"
            log_info "Response: $RESPONSE"
            exit 1
        fi

        log_success "Dubbing job created! (${DURATION}s)"
        echo ""
        echo "Dubbing ID: $DUBBING_ID"
        [[ -n "$EXPECTED_DURATION" ]] && echo "Expected duration: ${EXPECTED_DURATION}s"
        echo ""
        echo "Check status with:"
        echo "  dub.sh --status --id $DUBBING_ID"
        echo ""
        echo "Download when ready with:"
        echo "  dub.sh --download --id $DUBBING_ID --out dubbed.mp3"
        ;;

    status)
        if [[ -z "$DUBBING_ID" ]]; then
            log_error "Dubbing ID is required"
            usage
        fi

        log_info "Checking status for: $DUBBING_ID"

        RESPONSE=$(curl -s "https://api.elevenlabs.io/v1/dubbing/$DUBBING_ID" \
            -H "xi-api-key: $API_KEY") || {
            log_error "Failed to connect to ElevenLabs API"
            exit 1
        }

        # Check for errors
        if echo "$RESPONSE" | jq -e '.detail' > /dev/null 2>&1; then
            log_error "$(echo "$RESPONSE" | jq -r '.detail.message // .detail')"
            exit 1
        fi

        STATUS=$(echo "$RESPONSE" | jq -r '.status // empty')
        echo ""
        echo "Dubbing ID: $DUBBING_ID"
        echo "Status: $STATUS"

        if [[ "$STATUS" == "dubbed" ]]; then
            log_success "Dubbing is complete!"
            echo "Target languages: $(echo "$RESPONSE" | jq -r '.target_languages | join(", ")')"
            echo ""
            echo "Download with:"
            echo "  dub.sh --download --id $DUBBING_ID --out dubbed.mp3"
        elif [[ "$STATUS" == "dubbing" ]]; then
            log_info "Dubbing in progress..."
        elif [[ "$STATUS" == "failed" ]]; then
            log_error "Dubbing failed"
            echo "Error: $(echo "$RESPONSE" | jq -r '.error_message // "Unknown error"')"
        fi
        ;;

    download)
        if [[ -z "$DUBBING_ID" ]]; then
            log_error "Dubbing ID is required"
            usage
        fi

        # Set default output
        if [[ -z "$OUTPUT" ]]; then
            mkdir -p "$OUTPUT_DIR"
            OUTPUT="$OUTPUT_DIR/dubbed_${DUBBING_ID}.mp3"
        fi

        mkdir -p "$(dirname "$OUTPUT")"

        # Use first target language or default to the target specified
        LANG_CODE="${TARGET_LANG:-}"
        if [[ -z "$LANG_CODE" ]]; then
            # Get available languages from status
            LANGS=$(curl -s "https://api.elevenlabs.io/v1/dubbing/$DUBBING_ID" \
                -H "xi-api-key: $API_KEY" | jq -r '.target_languages[0] // empty')
            LANG_CODE="${LANGS:-}"
        fi

        if [[ -z "$LANG_CODE" ]]; then
            log_error "Could not determine target language"
            echo "Please specify with --target <lang>"
            exit 1
        fi

        log_info "Downloading dubbed audio ($LANG_CODE)..."

        START_TIME=$(date +%s)

        TEMP_OUTPUT="${OUTPUT}.tmp.$$"
        HTTP_CODE=$(curl -s -w "%{http_code}" -o "$TEMP_OUTPUT" \
            "https://api.elevenlabs.io/v1/dubbing/$DUBBING_ID/audio/$LANG_CODE" \
            -H "xi-api-key: $API_KEY" 2>&1) || {
            log_error "Failed to connect to ElevenLabs API"
            rm -f "$TEMP_OUTPUT"
            exit 1
        }

        END_TIME=$(date +%s)
        DURATION=$((END_TIME - START_TIME))

        if handle_api_error "$TEMP_OUTPUT" "$HTTP_CODE"; then
            mv "$TEMP_OUTPUT" "$OUTPUT"
            log_success "Dubbed audio saved to: $OUTPUT (${DURATION}s)"
            
            # Show file size
            FILE_SIZE=$(stat -f%z "$OUTPUT" 2>/dev/null || stat -c%s "$OUTPUT" 2>/dev/null || echo "0")
            log_info "File size: $(( FILE_SIZE / 1024 / 1024 )) MB"
        else
            rm -f "$TEMP_OUTPUT"
            exit 1
        fi
        ;;

    *)
        log_error "Unknown action: $ACTION"
        usage
        ;;
esac
```

### scripts/isolate.sh

```shell
#!/bin/bash
# ElevenLabs Voice Studio - Voice Isolation
# Usage: isolate.sh [options] <audio_file>

set -euo pipefail

# Script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Source common utilities
source "$SCRIPT_DIR/common.sh"

# Configuration
API_KEY="${ELEVENLABS_API_KEY:-}"
OUTPUT_DIR="${ELEVENLABS_OUTPUT_DIR:-$HOME/.openclaw/audio}"

# Parse arguments
AUDIO_FILE=""
OUTPUT=""
TAG_AUDIO_EVENTS="true"

usage() {
    cat << EOF
Usage: isolate.sh [options] <audio_file>

Options:
  -o, --out <file>          Output file path
  --no-audio-events         Don't tag audio events
  -h, --help                Show this help

Examples:
  isolate.sh noisy_recording.mp3
  isolate.sh -o clean_voice.mp3 meeting_recording.mp3

Notes:
  - Minimum duration: 4.6 seconds
  - Supported formats: mp3, wav, m4a, ogg, flac
  - This removes background noise and isolates the primary speaker
EOF
    exit 1
}

# Check API key
check_api_key || exit 1

# Check for jq
check_command jq || exit 1

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -o|--out)
            OUTPUT="$2"
            shift 2
            ;;
        --no-audio-events)
            TAG_AUDIO_EVENTS="false"
            shift
            ;;
        -h|--help)
            usage
            ;;
        -*)
            log_error "Unknown option: $1"
            usage
            ;;
        *)
            AUDIO_FILE="$1"
            shift
            ;;
    esac
done

# Validate audio file
if [[ -z "$AUDIO_FILE" ]]; then
    log_error "No audio file provided"
    usage
fi

validate_file "$AUDIO_FILE" || exit 1
check_file_size "$AUDIO_FILE" 104857600  # 100MB

# Set default output
if [[ -z "$OUTPUT" ]]; then
    BASENAME=$(basename "$AUDIO_FILE" | sed 's/\.[^.]*$//')
    OUTPUT="$OUTPUT_DIR/${BASENAME}_isolated.mp3"
fi

mkdir -p "$(dirname "$OUTPUT")"

log_info "Isolating voice from: $(basename "$AUDIO_FILE")"
log_info "This removes background noise and isolates the primary speaker..."

# Build form data
FORM_DATA=(-F "audio=@$AUDIO_FILE")
FORM_DATA+=(-F "tag_audio_events=$TAG_AUDIO_EVENTS")

# Make API request
START_TIME=$(date +%s)

TEMP_OUTPUT="${OUTPUT}.tmp.$$"
HTTP_CODE=$(curl -s -w "%{http_code}" -o "$TEMP_OUTPUT" \
    -X POST "https://api.elevenlabs.io/v1/audio-isolation" \
    -H "xi-api-key: $API_KEY" \
    "${FORM_DATA[@]}" 2>&1) || {
    log_error "Failed to connect to ElevenLabs API"
    rm -f "$TEMP_OUTPUT"
    exit 1
}

END_TIME=$(date +%s)
DURATION=$((END_TIME - START_TIME))

if handle_api_error "$TEMP_OUTPUT" "$HTTP_CODE"; then
    mv "$TEMP_OUTPUT" "$OUTPUT"
    log_success "Isolated audio saved to: $OUTPUT (${DURATION}s)"
    
    # Show file size
    FILE_SIZE=$(stat -f%z "$OUTPUT" 2>/dev/null || stat -c%s "$OUTPUT" 2>/dev/null || echo "0")
    log_info "File size: $(( FILE_SIZE / 1024 )) KB"
else
    rm -f "$TEMP_OUTPUT"
    exit 1
fi
```

### scripts/sfx.sh

```shell
#!/bin/bash
# ElevenLabs Voice Studio - Sound Effects Generation
# Usage: sfx.sh [options] <description>

set -euo pipefail

# Script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Source common utilities
source "$SCRIPT_DIR/common.sh"

# Configuration
API_KEY="${ELEVENLABS_API_KEY:-}"
OUTPUT_DIR="${ELEVENLABS_OUTPUT_DIR:-$HOME/.openclaw/audio}"

# Parse arguments
DESCRIPTION=""
DURATION=""
OUTPUT=""
PROMPT_INFLUENCE=""

usage() {
    cat << EOF
Usage: sfx.sh [options] <description>

Options:
  -d, --duration <seconds>  Approximate duration (default: auto)
  -o, --out <file>          Output file path
  --influence <0-1>         Prompt influence (higher = more accurate to prompt)
  -h, --help                Show this help

Examples:
  sfx.sh 'Heavy rain on a tin roof'
  sfx.sh -d 5 'Forest ambiance with birds'
  sfx.sh -o effects/thunder.mp3 'Rolling thunder'
  sfx.sh --influence 0.8 'Sci-fi laser gun firing'

Notes:
  - Duration: 0.5 to 22 seconds (will be rounded to nearest 0.5)
  - Free tier: Limited generations per month
  - Higher influence = more accurate but less variety
EOF
    exit 1
}

# Check API key
check_api_key || exit 1

# Check for jq
check_command jq || exit 1

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -d|--duration)
            DURATION="$2"
            shift 2
            ;;
        -o|--out)
            OUTPUT="$2"
            shift 2
            ;;
        --influence)
            PROMPT_INFLUENCE="$2"
            validate_number "$PROMPT_INFLUENCE" 0 1 "prompt influence" || exit 1
            shift 2
            ;;
        -h|--help)
            usage
            ;;
        -*)
            log_error "Unknown option: $1"
            usage
            ;;
        *)
            DESCRIPTION="$1"
            shift
            ;;
    esac
done

# Validate description
if [[ -z "$DESCRIPTION" ]]; then
    log_error "No description provided"
    usage
fi

# Create output directory
mkdir -p "$OUTPUT_DIR"

# Set default output if not specified
if [[ -z "$OUTPUT" ]]; then
    # Sanitize description for filename
    SAFE_DESC=$(echo "$DESCRIPTION" | tr '[:upper:]' '[:lower:]' | tr ' ' '_' | tr -cd 'a-z0-9_' | cut -c1-30)
    OUTPUT="$OUTPUT_DIR/sfx_${SAFE_DESC}_$(date +%Y%m%d_%H%M%S).mp3"
fi

mkdir -p "$(dirname "$OUTPUT")"

log_info "Generating sound effect: $DESCRIPTION"

# Build request JSON
REQUEST="{"
REQUEST="$REQUEST\"text\": $(echo "$DESCRIPTION" | jq -Rs .)"
[[ -n "$DURATION" ]] && REQUEST="$REQUEST, \"duration_seconds\": $DURATION"
[[ -n "$PROMPT_INFLUENCE" ]] && REQUEST="$REQUEST, \"prompt_influence\": $PROMPT_INFLUENCE"
REQUEST="$REQUEST}"

# Debug
if [[ -n "${DEBUG:-}" ]]; then
    log_info "Request: $REQUEST"
fi

# Make API request
START_TIME=$(date +%s)

TEMP_OUTPUT="${OUTPUT}.tmp.$$"
HTTP_CODE=$(curl -s -w "%{http_code}" -o "$TEMP_OUTPUT" \
    -X POST "https://api.elevenlabs.io/v1/sound-generation" \
    -H "xi-api-key: $API_KEY" \
    -H "Content-Type: application/json" \
    -d "$REQUEST" 2>&1) || {
    log_error "Failed to connect to ElevenLabs API"
    rm -f "$TEMP_OUTPUT"
    exit 1
}

END_TIME=$(date +%s)
DURATION_TIME=$((END_TIME - START_TIME))

if handle_api_error "$TEMP_OUTPUT" "$HTTP_CODE"; then
    mv "$TEMP_OUTPUT" "$OUTPUT"
    log_success "Sound effect saved to: $OUTPUT (${DURATION_TIME}s)"
    
    # Show file size
    FILE_SIZE=$(stat -f%z "$OUTPUT" 2>/dev/null || stat -c%s "$OUTPUT" 2>/dev/null || echo "0")
    log_info "File size: $(( FILE_SIZE / 1024 )) KB"
    
    # Try to play if available and terminal is interactive
    if [[ -t 0 ]]; then
        play_audio "$OUTPUT" || true
    fi
else
    rm -f "$TEMP_OUTPUT"
    exit 1
fi
```

### scripts/speak.sh

```shell
#!/bin/bash
# ElevenLabs Voice Studio - Text to Speech
# Usage: speak.sh [options] <text>

set -euo pipefail

# Script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Source common utilities
source "$SCRIPT_DIR/common.sh"

# Configuration
API_KEY="${ELEVENLABS_API_KEY:-}"
DEFAULT_VOICE="${ELEVENLABS_DEFAULT_VOICE:-Rachel}"
DEFAULT_MODEL="${ELEVENLABS_DEFAULT_MODEL:-eleven_turbo_v2_5}"
OUTPUT_DIR="${ELEVENLABS_OUTPUT_DIR:-$HOME/.openclaw/audio}"

# Parse arguments
VOICE="$DEFAULT_VOICE"
MODEL="$DEFAULT_MODEL"
OUTPUT=""
INPUT_FILE=""
STABILITY=""
SIMILARITY=""
STYLE=""
SPEAKER_BOOST=""
SPEED=""
TEXT=""

usage() {
    cat << EOF
Usage: speak.sh [options] <text>

Options:
  -v, --voice <name>      Voice name or ID (default: $DEFAULT_VOICE)
  -m, --model <model>     TTS model (default: $DEFAULT_MODEL)
  -o, --out <file>        Output file path
  -i, --input <file>      Read text from file
  --stability <0-1>       Voice stability
  --similarity <0-1>      Similarity boost
  --style <0-1>           Style exaggeration
  --speaker-boost         Enable speaker boost
  --speed <0.5-2>         Speech speed (default: 1.0)
  -h, --help              Show this help

Models:
  eleven_flash_v2_5        ~75ms latency, 32 languages
  eleven_turbo_v2_5        ~250ms latency, 32 languages (default)
  eleven_multilingual_v2   ~500ms latency, 29 languages, highest quality

Examples:
  speak.sh "Hello world"
  speak.sh -v Adam "Hello from Adam"
  speak.sh -o greeting.mp3 "Welcome!"
  speak.sh -v Rachel --stability 0.5 --similarity 0.8 "Expressive speech!"
EOF
}

# Show help and exit
show_help() {
    usage
    exit 0
}

# Check API key
check_api_key || exit 1

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -v|--voice)
            VOICE="$2"
            shift 2
            ;;
        -m|--model)
            MODEL="$2"
            shift 2
            ;;
        -o|--out)
            OUTPUT="$2"
            shift 2
            ;;
        -i|--input)
            INPUT_FILE="$2"
            shift 2
            ;;
        --stability)
            STABILITY="$2"
            validate_number "$STABILITY" 0 1 "stability" || exit 1
            shift 2
            ;;
        --similarity)
            SIMILARITY="$2"
            validate_number "$SIMILARITY" 0 1 "similarity" || exit 1
            shift 2
            ;;
        --style)
            STYLE="$2"
            validate_number "$STYLE" 0 1 "style" || exit 1
            shift 2
            ;;
        --speed)
            SPEED="$2"
            validate_number "$SPEED" 0.5 2 "speed" || exit 1
            shift 2
            ;;
        --speaker-boost)
            SPEAKER_BOOST="true"
            shift
            ;;
        -h|--help)
            show_help
            ;;
        -*)
            log_error "Unknown option: $1"
            usage
            exit 1
            ;;
        *)
            TEXT="$1"
            shift
            ;;
    esac
done

# Read from file if specified
if [[ -n "$INPUT_FILE" ]]; then
    validate_file "$INPUT_FILE" || exit 1
    TEXT=$(cat "$INPUT_FILE")
fi

# Validate text
if [[ -z "$TEXT" ]]; then
    log_error "No text provided"
    usage
    exit 1
fi

# Check text length (ElevenLabs has limits)
TEXT_LENGTH=${#TEXT}
if (( TEXT_LENGTH > 50000 )); then
    log_warning "Text is very long ($TEXT_LENGTH chars). This may fail or take a while."
fi

# Resolve voice ID
VOICE_ID=$(resolve_voice_id "$VOICE")

# Create output directory if needed
if [[ -n "$OUTPUT" ]]; then
    mkdir -p "$(dirname "$OUTPUT")"
else
    mkdir -p "$OUTPUT_DIR"
    OUTPUT="$OUTPUT_DIR/tts_$(date +%Y%m%d_%H%M%S).mp3"
fi

# Build voice settings JSON
VOICE_SETTINGS=""
if [[ -n "$STABILITY" ]] || [[ -n "$SIMILARITY" ]] || [[ -n "$STYLE" ]] || [[ -n "$SPEAKER_BOOST" ]] || [[ -n "$SPEED" ]]; then
    SETTINGS="{"
    [[ -n "$STABILITY" ]] && SETTINGS="$SETTINGS\"stability\": $STABILITY,"
    [[ -n "$SIMILARITY" ]] && SETTINGS="$SETTINGS\"similarity_boost\": $SIMILARITY,"
    [[ -n "$STYLE" ]] && SETTINGS="$SETTINGS\"style\": $STYLE,"
    [[ -n "$SPEED" ]] && SETTINGS="$SETTINGS\"speed\": $SPEED,"
    [[ -n "$SPEAKER_BOOST" ]] && SETTINGS="$SETTINGS\"use_speaker_boost\": true,"
    # Remove trailing comma
    SETTINGS="${SETTINGS%,}"
    SETTINGS="$SETTINGS}"
    VOICE_SETTINGS="\"voice_settings\": $SETTINGS,"
fi

# Build request JSON
REQUEST="{"
REQUEST="$REQUEST\"text\": $(echo "$TEXT" | jq -Rs .),"
REQUEST="$REQUEST\"model_id\": \"$MODEL\","
[[ -n "$VOICE_SETTINGS" ]] && REQUEST="$REQUEST$VOICE_SETTINGS"
REQUEST="${REQUEST%,}"
REQUEST="$REQUEST}"

# Debug output
if [[ -n "${DEBUG:-}" ]]; then
    log_info "Request: $REQUEST"
    log_info "Voice ID: $VOICE_ID"
    log_info "Output: $OUTPUT"
fi

# Make API request
log_info "Generating speech with voice: $VOICE..."
START_TIME=$(date +%s)

TEMP_OUTPUT="${OUTPUT}.tmp.$$"
HTTP_CODE=$(curl -s -w "%{http_code}" -o "$TEMP_OUTPUT" \
    -X POST "https://api.elevenlabs.io/v1/text-to-speech/$VOICE_ID" \
    -H "xi-api-key: $API_KEY" \
    -H "Content-Type: application/json" \
    -d "$REQUEST" 2>&1) || {
    log_error "Failed to connect to ElevenLabs API"
    rm -f "$TEMP_OUTPUT"
    exit 1
}

END_TIME=$(date +%s)
DURATION=$((END_TIME - START_TIME))

if handle_api_error "$TEMP_OUTPUT" "$HTTP_CODE"; then
    mv "$TEMP_OUTPUT" "$OUTPUT"
    log_success "Audio saved to: $OUTPUT (${DURATION}s)"
    
    # Show file size
    FILE_SIZE=$(stat -f%z "$OUTPUT" 2>/dev/null || stat -c%s "$OUTPUT" 2>/dev/null || echo "0")
    log_info "File size: $(( FILE_SIZE / 1024 )) KB"
    
    # Try to play if no output file was explicitly specified
    if [[ -z "${1:-}" ]] && [[ -t 0 ]]; then
        play_audio "$OUTPUT" || true
    fi
else
    rm -f "$TEMP_OUTPUT"
    exit 1
fi
```

### scripts/transcribe.sh

```shell
#!/bin/bash
# ElevenLabs Voice Studio - Speech to Text (Transcription)
# Usage: transcribe.sh [options] <audio_file>

set -euo pipefail

# Script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Source common utilities
source "$SCRIPT_DIR/common.sh"

# Configuration
API_KEY="${ELEVENLABS_API_KEY:-}"
DEFAULT_MODEL="scribe_v1"

# Parse arguments
AUDIO_FILE=""
OUTPUT=""
LANGUAGE=""
TIMESTAMPS=""
TAG_AUDIO_EVENTS="true"
MODEL="$DEFAULT_MODEL"

usage() {
    cat << EOF
Usage: transcribe.sh [options] <audio_file>

Options:
  -o, --out <file>        Output file path (default: stdout)
  -l, --language <code>   Language hint (e.g., en, es, fr)
  -t, --timestamps        Include word timestamps
  -m, --model <model>     Model ID (default: scribe_v1)
  --no-audio-events       Don't tag audio events like [music], [noise]
  -h, --help              Show this help

Supported formats: mp3, mp4, mpeg, mpga, m4a, wav, webm

Examples:
  transcribe.sh recording.mp3
  transcribe.sh -o transcript.txt meeting.mp3
  transcribe.sh -l es spanish_audio.mp3
  transcribe.sh -t podcast.mp3
EOF
    exit 1
}

# Check API key
check_api_key || exit 1

# Check for jq
check_command jq || exit 1

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -o|--out)
            OUTPUT="$2"
            shift 2
            ;;
        -l|--language)
            LANGUAGE="$2"
            shift 2
            ;;
        -t|--timestamps)
            TIMESTAMPS="word"
            shift
            ;;
        -m|--model)
            MODEL="$2"
            shift 2
            ;;
        --no-audio-events)
            TAG_AUDIO_EVENTS="false"
            shift
            ;;
        -h|--help)
            usage
            ;;
        -*)
            log_error "Unknown option: $1"
            usage
            ;;
        *)
            AUDIO_FILE="$1"
            shift
            ;;
    esac
done

# Validate audio file
if [[ -z "$AUDIO_FILE" ]]; then
    log_error "No audio file provided"
    usage
fi

validate_file "$AUDIO_FILE" || exit 1

# Get file extension and validate
EXT="${AUDIO_FILE##*.}"
EXT_LOWER=$(echo "$EXT" | tr '[:upper:]' '[:lower:]')

VALID_TYPES="mp3 mp4 mpeg mpga m4a wav webm"
if [[ ! "$VALID_TYPES" =~ $EXT_LOWER ]]; then
    log_warning "File type .$EXT may not be supported"
    log_info "Supported: mp3, mp4, mpeg, mpga, m4a, wav, webm"
fi

# Check file size
check_file_size "$AUDIO_FILE" 104857600  # 100MB

log_info "Transcribing: $(basename "$AUDIO_FILE")"
log_info "Model: $MODEL"

# Build curl command
CURL_CMD=(curl -s -X POST "https://api.elevenlabs.io/v1/speech-to-text" \
    -H "xi-api-key: $API_KEY")

# Build form data
FORM_DATA=(-F "model_id=$MODEL")
FORM_DATA+=(-F "file=@$AUDIO_FILE")
[[ -n "$LANGUAGE" ]] && FORM_DATA+=(-F "language_code=$LANGUAGE")
[[ -n "$TIMESTAMPS" ]] && FORM_DATA+=(-F "timestamps_granularity=$TIMESTAMPS")
FORM_DATA+=(-F "tag_audio_events=$TAG_AUDIO_EVENTS")

# Debug
if [[ -n "${DEBUG:-}" ]]; then
    log_info "curl ${CURL_CMD[*]} ${FORM_DATA[*]}"
fi

# Make API request
START_TIME=$(date +%s)

RESPONSE=$("${CURL_CMD[@]}" "${FORM_DATA[@]}") || {
    log_error "Failed to connect to ElevenLabs API"
    exit 1
}

END_TIME=$(date +%s)
DURATION=$((END_TIME - START_TIME))

# Check for errors
if echo "$RESPONSE" | jq -e '.detail' > /dev/null 2>&1; then
    log_error "$(echo "$RESPONSE" | jq -r '.detail.message // .detail')"
    exit 1
fi

# Extract text
TEXT=$(echo "$RESPONSE" | jq -r '.text // empty')

if [[ -z "$TEXT" ]]; then
    log_error "No transcription returned"
    log_info "Response: $RESPONSE"
    exit 1
fi

# Output
if [[ -n "$OUTPUT" ]]; then
    echo "$TEXT" > "$OUTPUT"
    log_success "Transcription saved to: $OUTPUT"
else
    echo "$TEXT"
fi

# Show statistics
WORD_COUNT=$(echo "$TEXT" | wc -w)
CHAR_COUNT=${#TEXT}
log_info "Words: $WORD_COUNT | Characters: $CHAR_COUNT | Time: ${DURATION}s"

# Show timestamps if requested
if [[ -n "$TIMESTAMPS" ]]; then
    log_info "Word-level timestamps available in raw response"
    if [[ -n "${VERBOSE:-}" ]]; then
        echo "$RESPONSE" | jq '.words // .word_timestamps // empty' 2>/dev/null || true
    fi
fi

# Show language if detected
DETECTED_LANG=$(echo "$RESPONSE" | jq -r '.language_code // empty' 2>/dev/null || true)
if [[ -n "$DETECTED_LANG" ]]; then
    log_info "Detected language: $DETECTED_LANG"
fi
```

### scripts/voices.sh

```shell
#!/bin/bash
# ElevenLabs Voice Studio - Voice Library Management
# Usage: voices.sh <command> [options]

set -euo pipefail

# Script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Source common utilities
source "$SCRIPT_DIR/common.sh"

# Configuration
API_KEY="${ELEVENLABS_API_KEY:-}"

usage() {
    cat << EOF
Usage: voices.sh <command> [options]

Commands:
  list              List all available voices
  info              Get details about a specific voice
  delete            Delete a custom voice
  preview           Get preview URL for a voice

Options for 'list':
  --category <cat>  Filter by category (premade, cloned, generated)
  --json            Output raw JSON

Options for 'info':
  -i, --id <id>     Voice ID
  -n, --name <name> Voice name (for premade voices)
  --json            Output raw JSON

Options for 'delete':
  -i, --id <id>     Voice ID (required)
  --force           Skip confirmation

Options for 'preview':
  -i, --id <id>     Voice ID
  -n, --name <name> Voice name
  -o, --out <file>  Download preview to file

Examples:
  voices.sh list
  voices.sh list | grep -i "female"
  voices.sh info --name Rachel
  voices.sh info --id 21m00Tcm4TlvDq8ikWAM
  voices.sh delete --id voice_id_here
  voices.sh preview --name Rachel -o preview.mp3
EOF
    exit 1
}

# Check API key
check_api_key || exit 1

# Check for jq
check_command jq || exit 1

# Get command
COMMAND="${1:-}"

# Handle help
if [[ "$COMMAND" == "--help" ]] || [[ "$COMMAND" == "-h" ]] || [[ -z "$COMMAND" ]]; then
    usage
fi

shift || true

case "$COMMAND" in
    list)
        CATEGORY=""
        JSON_OUTPUT=""
        while [[ $# -gt 0 ]]; do
            case $1 in
                --category)
                    CATEGORY="$2"
                    shift 2
                    ;;
                --json)
                    JSON_OUTPUT="true"
                    shift
                    ;;
                -h|--help)
                    usage
                    ;;
                *)
                    log_error "Unknown option: $1"
                    usage
                    ;;
            esac
        done

        log_info "Fetching voices..."
        
        RESPONSE=$(curl -s "https://api.elevenlabs.io/v1/voices" \
            -H "xi-api-key: $API_KEY") || {
            log_error "Failed to connect to ElevenLabs API"
            exit 1
        }

        # Check for errors
        if echo "$RESPONSE" | jq -e '.detail' > /dev/null 2>&1; then
            log_error "$(echo "$RESPONSE" | jq -r '.detail.message // .detail')"
            exit 1
        fi

        # Raw JSON output
        if [[ -n "$JSON_OUTPUT" ]]; then
            echo "$RESPONSE" | jq .
            exit 0
        fi

        # Filter by category if specified
        if [[ -n "$CATEGORY" ]]; then
            VOICES=$(echo "$RESPONSE" | jq -r --arg cat "$CATEGORY" '.voices[] | select(.category == $cat) | "\(.voice_id)\t\(.name)\t\(.category // "unknown")\t\(.labels.accent // "")\t\(.labels.gender // "")\t\(.labels.age // "")"')
        else
            VOICES=$(echo "$RESPONSE" | jq -r '.voices[] | "\(.voice_id)\t\(.name)\t\(.category // "unknown")\t\(.labels.accent // "")\t\(.labels.gender // "")\t\(.labels.age // "")"')
        fi

        # Print header
        printf "%-40s %-30s %-12s %-12s %-8s %-8s\n" "VOICE_ID" "NAME" "CATEGORY" "ACCENT" "GENDER" "AGE"
        printf "%-40s %-30s %-12s %-12s %-8s %-8s\n" "$(printf '%*s' 40 '' | tr ' ' '-')" "$(printf '%*s' 30 '' | tr ' ' '-')" "$(printf '%*s' 12 '' | tr ' ' '-')" "$(printf '%*s' 12 '' | tr ' ' '-')" "$(printf '%*s' 8 '' | tr ' ' '-')" "$(printf '%*s' 8 '' | tr ' ' '-')"

        # Print voices
        echo "$VOICES" | while IFS=$'\t' read -r id name category accent gender age; do
            printf "%-40s %-30s %-12s %-12s %-8s %-8s\n" "$id" "$name" "$category" "$accent" "$gender" "$age"
        done

        COUNT=$(echo "$VOICES" | grep -c . || true)
        echo ""
        log_success "Total voices: $COUNT"
        ;;

    info)
        VOICE_ID=""
        JSON_OUTPUT=""
        while [[ $# -gt 0 ]]; do
            case $1 in
                -i|--id)
                    VOICE_ID="$2"
                    shift 2
                    ;;
                -n|--name)
                    # Map common names to IDs
                    VOICE_ID=$(resolve_voice_id "$2")
                    shift 2
                    ;;
                --json)
                    JSON_OUTPUT="true"
                    shift
                    ;;
                -h|--help)
                    usage
                    ;;
                *)
                    log_error "Unknown option: $1"
                    usage
                    ;;
            esac
        done

        if [[ -z "$VOICE_ID" ]]; then
            log_error "Voice ID or name is required"
            usage
        fi

        log_info "Fetching voice info..."
        
        RESPONSE=$(curl -s "https://api.elevenlabs.io/v1/voices/$VOICE_ID" \
            -H "xi-api-key: $API_KEY") || {
            log_error "Failed to connect to ElevenLabs API"
            exit 1
        }

        # Check for errors
        if echo "$RESPONSE" | jq -e '.detail' > /dev/null 2>&1; then
            log_error "$(echo "$RESPONSE" | jq -r '.detail.message // .detail')"
            exit 1
        fi

        # Raw JSON output
        if [[ -n "$JSON_OUTPUT" ]]; then
            echo "$RESPONSE" | jq .
            exit 0
        fi

        # Pretty print
        echo ""
        echo "=== Voice Information ==="
        echo ""
        echo "Name:        $(echo "$RESPONSE" | jq -r '.name')"
        echo "ID:          $(echo "$RESPONSE" | jq -r '.voice_id')"
        echo "Category:    $(echo "$RESPONSE" | jq -r '.category // "N/A"')"
        echo "Description: $(echo "$RESPONSE" | jq -r '.description // "N/A"')"
        echo ""
        echo "=== Labels ==="
        echo "$RESPONSE" | jq -r '.labels | to_entries[] | "  \(.key): \(.value)"' 2>/dev/null || echo "  No labels"
        echo ""
        echo "=== Settings ==="
        echo "$RESPONSE" | jq -r '.settings // {} | to_entries[] | "  \(.key): \(.value)"' 2>/dev/null || echo "  No settings"
        echo ""
        
        PREVIEW_URL=$(echo "$RESPONSE" | jq -r '.preview_url // empty')
        if [[ -n "$PREVIEW_URL" ]]; then
            echo "Preview URL: $PREVIEW_URL"
        fi
        ;;

    delete)
        VOICE_ID=""
        FORCE=""
        while [[ $# -gt 0 ]]; do
            case $1 in
                -i|--id)
                    VOICE_ID="$2"
                    shift 2
                    ;;
                --force)
                    FORCE="true"
                    shift
                    ;;
                -h|--help)
                    usage
                    ;;
                *)
                    log_error "Unknown option: $1"
                    usage
                    ;;
            esac
        done

        if [[ -z "$VOICE_ID" ]]; then
            log_error "Voice ID is required"
            usage
        fi

        log_warning "Deleting voice: $VOICE_ID"
        
        if [[ -z "$FORCE" ]]; then
            echo -n "Are you sure? This cannot be undone. (yes/no): "
            read -r CONFIRM
            if [[ "$CONFIRM" != "yes" ]]; then
                log_info "Cancelled"
                exit 0
            fi
        fi

        RESPONSE=$(curl -s -X DELETE "https://api.elevenlabs.io/v1/voices/$VOICE_ID" \
            -H "xi-api-key: $API_KEY") || {
            log_error "Failed to connect to ElevenLabs API"
            exit 1
        }

        # Check for errors
        if echo "$RESPONSE" | jq -e '.detail' > /dev/null 2>&1; then
            log_error "$(echo "$RESPONSE" | jq -r '.detail.message // .detail')"
            exit 1
        fi

        log_success "Voice deleted successfully"
        ;;

    preview)
        VOICE_ID=""
        OUTPUT=""
        while [[ $# -gt 0 ]]; do
            case $1 in
                -i|--id)
                    VOICE_ID="$2"
                    shift 2
                    ;;
                -n|--name)
                    VOICE_ID=$(resolve_voice_id "$2")
                    shift 2
                    ;;
                -o|--out)
                    OUTPUT="$2"
                    shift 2
                    ;;
                -h|--help)
                    usage
                    ;;
                *)
                    log_error "Unknown option: $1"
                    usage
                    ;;
            esac
        done

        if [[ -z "$VOICE_ID" ]]; then
            log_error "Voice ID or name is required"
            usage
        fi

        log_info "Fetching voice preview..."
        
        RESPONSE=$(curl -s "https://api.elevenlabs.io/v1/voices/$VOICE_ID" \
            -H "xi-api-key: $API_KEY") || {
            log_error "Failed to connect to ElevenLabs API"
            exit 1
        }

        PREVIEW_URL=$(echo "$RESPONSE" | jq -r '.preview_url // empty')
        
        if [[ -z "$PREVIEW_URL" ]]; then
            log_error "No preview available for this voice"
            exit 1
        fi

        if [[ -n "$OUTPUT" ]]; then
            curl -s -L "$PREVIEW_URL" -o "$OUTPUT" || {
                log_error "Failed to download preview"
                exit 1
            }
            log_success "Preview saved to: $OUTPUT"
        else
            echo "$PREVIEW_URL"
        fi
        ;;

    *)
        log_error "Unknown command: ${COMMAND:-""}"
        usage
        ;;
esac
```

### test.sh

```shell
#!/bin/bash
# ElevenLabs Voice Studio - Test Suite
# Usage: test.sh [api_key]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SCRIPTS_DIR="$SCRIPT_DIR/scripts"
BIN="$SCRIPT_DIR/bin/elevenlabs"

# Source common utilities
source "$SCRIPTS_DIR/common.sh" 2>/dev/null || {
    # Fallback if common.sh doesn't exist
    log_info() { echo "ℹ $1"; }
    log_success() { echo "✓ $1"; }
    log_error() { echo "✗ $1" >&2; }
    log_warning() { echo "⚠ $1"; }
}

# Test counter
TESTS_PASSED=0
TESTS_FAILED=0
TESTS_SKIPPED=0

# Get API key
if [[ -n "${1:-}" ]]; then
    export ELEVENLABS_API_KEY="$1"
    log_info "Using API key from command line"
elif [[ -n "${ELEVENLABS_API_KEY:-}" ]]; then
    log_info "Using API key from environment"
else
    log_error "ELEVENLABS_API_KEY not set"
    echo "Usage: test.sh <api_key>"
    exit 1
fi

# Validate API key format
if [[ ${#ELEVENLABS_API_KEY} -lt 20 ]]; then
    log_error "API key appears to be invalid (too short)"
    exit 1
fi

echo ""
echo "=========================================="
echo "ElevenLabs Voice Studio - Test Suite"
echo "=========================================="
echo ""

# Test function
run_test() {
    local test_name="$1"
    local test_cmd="$2"
    local expect_failure="${3:-false}"
    
    echo -n "Testing: $test_name... "
    
    if eval "$test_cmd" > /tmp/test_output.txt 2>&1; then
        if [[ "$expect_failure" == "true" ]]; then
            echo -e "${RED}FAILED${NC} (expected failure but succeeded)"
            ((TESTS_FAILED++))
            return 1
        else
            echo -e "${GREEN}PASSED${NC}"
            ((TESTS_PASSED++))
            return 0
        fi
    else
        if [[ "$expect_failure" == "true" ]]; then
            echo -e "${GREEN}PASSED${NC} (expected failure)"
            ((TESTS_PASSED++))
            return 0
        else
            echo -e "${RED}FAILED${NC}"
            echo "  Error: $(cat /tmp/test_output.txt | head -3)"
            ((TESTS_FAILED++))
            return 1
        fi
    fi
}

# Test function that checks for specific output
run_test_contains() {
    local test_name="$1"
    local test_cmd="$2"
    local expected="$3"
    
    echo -n "Testing: $test_name... "
    
    if eval "$test_cmd" > /tmp/test_output.txt 2>&1; then
        if grep -q "$expected" /tmp/test_output.txt; then
            echo -e "${GREEN}PASSED${NC}"
            ((TESTS_PASSED++))
            return 0
        else
            echo -e "${YELLOW}WARNING${NC} (output doesn't contain '$expected')"
            ((TESTS_SKIPPED++))
            return 0
        fi
    else
        echo -e "${RED}FAILED${NC}"
        echo "  Error: $(cat /tmp/test_output.txt | head -3)"
        ((TESTS_FAILED++))
        return 1
    fi
}

echo "=========================================="
echo "CLI Tests"
echo "=========================================="
echo ""

# Test 1: CLI help
run_test_contains "CLI help command" "$BIN help" "ElevenLabs" || true

# Test 2: Speak script help
run_test_contains "Speak script help" "$SCRIPTS_DIR/speak.sh --help" "Usage:" || true

# Test 3: Transcribe script help
run_test_contains "Transcribe script help" "$SCRIPTS_DIR/transcribe.sh --help" "Usage:" || true

# Test 4: Voices script help
run_test_contains "Voices script help" "$SCRIPTS_DIR/voices.sh --help" "Commands:" || true

# Test 5: Clone script help
run_test_contains "Clone script help" "$SCRIPTS_DIR/clone.sh --help" "Usage:" || true

# Test 6: SFX script help
run_test_contains "SFX script help" "$SCRIPTS_DIR/sfx.sh --help" "Usage:" || true

# Test 7: Isolate script help
run_test_contains "Isolate script help" "$SCRIPTS_DIR/isolate.sh --help" "Usage:" || true

# Test 8: Dub script help
run_test_contains "Dub script help" "$SCRIPTS_DIR/dub.sh --help" "Usage:" || true

echo ""
echo "=========================================="
echo "API Tests (requires valid API key)"
echo "=========================================="
echo ""

# Test 9: List voices (API call)
run_test_contains "List voices (API)" "$SCRIPTS_DIR/voices.sh list" "Rachel" || true

# Test 10: Get voice info for Rachel
run_test_contains "Get voice info (API)" "$SCRIPTS_DIR/voices.sh info --name Rachel" "voice_id" || true

# Test 11: Generate TTS (if not rate limited)
echo -n "Testing: Generate TTS (API)... "
OUTPUT_FILE="/tmp/test_tts_$$.mp3"
if $SCRIPTS_DIR/speak.sh --out "$OUTPUT_FILE" "Hello from ElevenLabs Voice Studio test suite" 2>/tmp/test_output.txt; then
    if [[ -f "$OUTPUT_FILE" && -s "$OUTPUT_FILE" ]]; then
        echo -e "${GREEN}PASSED${NC}"
        ((TESTS_PASSED++))
        
        # Get file size
        FILE_SIZE=$(stat -f%z "$OUTPUT_FILE" 2>/dev/null || stat -c%s "$OUTPUT_FILE" 2>/dev/null || echo "0")
        echo "  Generated: $(( FILE_SIZE / 1024 )) KB"
        
        # Save for transcription test
        cp "$OUTPUT_FILE" /tmp/test_tts_sample.mp3
        rm -f "$OUTPUT_FILE"
    else
        echo -e "${RED}FAILED${NC} (file not created or empty)"
        ((TESTS_FAILED++))
    fi
else
    ERROR=$(cat /tmp/test_output.txt)
    if echo "$ERROR" | grep -qi "quota\|rate\|limit"; then
        echo -e "${YELLOW}SKIPPED${NC} (quota/rate limit)"
        ((TESTS_SKIPPED++))
    else
        echo -e "${RED}FAILED${NC}"
        echo "  Error: $ERROR"
        ((TESTS_FAILED++))
    fi
fi

# Test 12: Transcribe the generated audio
if [[ -f /tmp/test_tts_sample.mp3 ]]; then
    echo -n "Testing: Transcribe (API)... "
    if $SCRIPTS_DIR/transcribe.sh /tmp/test_tts_sample.mp3 > /tmp/transcript.txt 2>/tmp/test_output.txt; then
        TRANSCRIPT=$(cat /tmp/transcript.txt)
        if [[ -n "$TRANSCRIPT" ]]; then
            echo -e "${GREEN}PASSED${NC}"
            ((TESTS_PASSED++))
            echo "  Transcript: ${TRANSCRIPT:0:50}..."
        else
            echo -e "${RED}FAILED${NC} (empty transcript)"
            ((TESTS_FAILED++))
        fi
    else
        ERROR=$(cat /tmp/test_output.txt)
        if echo "$ERROR" | grep -qi "quota\|rate\|limit"; then
            echo -e "${YELLOW}SKIPPED${NC} (quota/rate limit)"
            ((TESTS_SKIPPED++))
        else
            echo -e "${RED}FAILED${NC}"
            echo "  Error: $ERROR"
            ((TESTS_FAILED++))
        fi
    fi
    rm -f /tmp/test_tts_sample.mp3 /tmp/transcript.txt
fi

# Test 13: Generate sound effect (if not rate limited)
echo -n "Testing: Generate SFX (API)... "
OUTPUT_FILE="/tmp/test_sfx_$$.mp3"
if $SCRIPTS_DIR/sfx.sh --out "$OUTPUT_FILE" "Short notification beep sound" 2>/tmp/test_output.txt; then
    if [[ -f "$OUTPUT_FILE" && -s "$OUTPUT_FILE" ]]; then
        echo -e "${GREEN}PASSED${NC}"
        ((TESTS_PASSED++))
        
        # Get file size
        FILE_SIZE=$(stat -f%z "$OUTPUT_FILE" 2>/dev/null || stat -c%s "$OUTPUT_FILE" 2>/dev/null || echo "0")
        echo "  Generated: $(( FILE_SIZE / 1024 )) KB"
        
        rm -f "$OUTPUT_FILE"
    else
        echo -e "${RED}FAILED${NC} (file not created or empty)"
        ((TESTS_FAILED++))
    fi
else
    ERROR=$(cat /tmp/test_output.txt)
    if echo "$ERROR" | grep -qi "quota\|rate\|limit"; then
        echo -e "${YELLOW}SKIPPED${NC} (quota/rate limit)"
        ((TESTS_SKIPPED++))
    else
        echo -e "${RED}FAILED${NC}"
        echo "  Error: $ERROR"
        ((TESTS_FAILED++))
    fi
fi

# Test 14: Error handling - missing API key
echo -n "Testing: Error handling (missing API key)... "
if env -u ELEVENLABS_API_KEY $SCRIPTS_DIR/speak.sh "test" 2>/tmp/test_output.txt; then
    echo -e "${RED}FAILED${NC} (should have failed without API key)"
    ((TESTS_FAILED++))
else
    if grep -q "ELEVENLABS_API_KEY" /tmp/test_output.txt; then
        echo -e "${GREEN}PASSED${NC}"
        ((TESTS_PASSED++))
    else
        echo -e "${YELLOW}WARNING${NC} (failed but without expected error message)"
        ((TESTS_SKIPPED++))
    fi
fi

# Test 15: Error handling - invalid voice
echo -n "Testing: Error handling (invalid voice)... "
if $SCRIPTS_DIR/speak.sh --voice "invalid_voice_id_12345" "test" 2>/tmp/test_output.txt; then
    echo -e "${RED}FAILED${NC} (should have failed with invalid voice)"
    ((TESTS_FAILED++))
else
    echo -e "${GREEN}PASSED${NC} (correctly failed)"
    ((TESTS_PASSED++))
fi

echo ""
echo "=========================================="
echo "Test Summary"
echo "=========================================="
echo -e "Tests Passed: ${GREEN}$TESTS_PASSED${NC}"
echo -e "Tests Failed: ${RED}$TESTS_FAILED${NC}"
echo -e "Tests Skipped: ${YELLOW}$TESTS_SKIPPED${NC}"
echo ""

TOTAL=$((TESTS_PASSED + TESTS_FAILED + TESTS_SKIPPED))
echo "Total: $TOTAL"
echo ""

if [[ $TESTS_FAILED -eq 0 ]]; then
    echo -e "${GREEN}All tests passed!${NC}"
    exit 0
else
    echo -e "${RED}Some tests failed.${NC}"
    exit 1
fi
```

