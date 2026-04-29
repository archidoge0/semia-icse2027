---
name: vea
description: Video Editing Agent (VEA) for automated video processing, highlight generation, and editing. Use when asked to index videos, create highlight reels, generate narration, add subtitles, select background music, or perform any video editing task. Supports long-form video comprehension and AI-powered clip selection.
metadata: {"openclaw": {"requires": {"env": ["MEMORIES_API_KEY"], "bins": ["ffmpeg"]}, "primaryEnv": "MEMORIES_API_KEY", "homepage": "https://github.com/Memories-ai-labs/vea-open-source"}}
---

## Installation

VEA is open source! Get it from GitHub:

```bash
# Clone the repo
git clone https://github.com/Memories-ai-labs/vea-open-source.git
cd vea-open-source

# Install uv package manager
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies
uv sync
source .venv/bin/activate

# Copy config and add your API keys
cp config.example.json config.json
```

**📄 Paper**: https://arxiv.org/abs/2509.16811
**💻 Code**: https://github.com/Memories-ai-labs/vea-open-source

## Requirements

- **Python 3.11+**
- **FFmpeg** - Must be installed on system
- **uv** - Package manager (installed above)
- **API Keys** (in `config.json`):
  - `MEMORIES_API_KEY` (required) - Video indexing & comprehension - Get at https://memories.ai/app/service/key
  - `GOOGLE_API_KEY` (required) - Script generation - Google Cloud Console
  - `ELEVENLABS_API_KEY` (required) - TTS narration & subtitles
  - `SOUNDSTRIPE_KEY` (optional) - Background music selection

### Install FFmpeg

| OS | Command |
|----|---------|
| Ubuntu/Debian | `sudo apt install ffmpeg` |
| macOS | `brew install ffmpeg` |
| Windows | Download from ffmpeg.org |

## Start Server

```bash
gcloud auth application-default login  # Authenticate GCP
source .venv/bin/activate
python -m src.app
```

Server runs at `http://localhost:8000`

### Privacy Note
- Videos processed locally by VEA server
- Video frames sent to Memories.ai for AI comprehension
- ElevenLabs receives text for TTS narration
- All intermediate files stored locally in `data/outputs/`

# Video Editing Agent (VEA)

Local video editing service at `http://localhost:8000`. Runs from `~/vea`.

## ⚠️ User Interaction Flow (MUST FOLLOW)

**Before processing any video edit request, show config options and wait for confirmation:**

```
📹 VEA Video Edit Configuration

🎬 Source Video: [video path/name]
📝 Edit Request: [user's prompt]

Please confirm the following settings:
┌─────────────────┬────────┬─────────────────────────┐
│ Setting         │ Value  │ Description             │
├─────────────────┼────────┼─────────────────────────┤
│ 🔊 Original Audio        │ ❌ OFF │ Keep original video sound    │
│ 🎤 Narration             │ ✅ ON  │ AI-generated voiceover       │
│ 🎵 Background Music      │ ✅ ON  │ Auto-select from Soundstripe │
│ 📝 Subtitles             │ ✅ ON  │ Auto-generate and burn-in    │
│ 📐 Aspect Ratio          │ 16:9   │ 16:9 / 9:16 vertical / 1:1   │
│ 🎼 Snap to Beat          │ ❌ OFF │ Sync cuts to music beats     │
└─────────────────┴────────┴─────────────────────────┘

Reply "confirm" to start editing, or tell me which settings to adjust.
```

**Default Settings:**
- `original_audio`: false (mute original, use narration instead)
- `narration`: true (enable AI voiceover)
- `music`: true (enable background music)
- `subtitles`: true (enable subtitles)
- `aspect_ratio`: 1.78 (16:9 landscape)
- `snap_to_beat`: false (no beat sync)

**Aspect Ratio Options:**
- `16:9` (1.78) — Landscape, YouTube
- `9:16` (0.5625) — Vertical, TikTok/Reels
- `1:1` (1.0) — Square, Instagram

## Quick Start

```bash
# Start VEA server (use tmux for long tasks)
cd ~/vea && source .venv/bin/activate && python src/app.py
```

## Core Workflows

### 1. Index a Video (Required First Step)

Before any editing, index the video to enable AI comprehension:

```bash
curl -X POST "http://localhost:8000/video-edit/v1/index" \
  -H "Content-Type: application/json" \
  -d '{"blob_path": "data/videos/PROJECT_NAME/video.mp4"}'
```

Creates `~/vea/data/indexing/PROJECT_NAME/media_indexing.json`.

### 2. Generate Highlight Reel

```bash
curl -X POST "http://localhost:8000/video-edit/v1/flexible_respond" \
  -H "Content-Type: application/json" \
  -d '{
    "blob_path": "data/videos/PROJECT_NAME/video.mp4",
    "prompt": "Create a 1-minute highlight reel of the best moments",
    "video_response": true,
    "original_audio": false,
    "music": true,
    "narration": true,
    "aspect_ratio": 1.78,
    "subtitles": true
  }'
```

**Parameters:**
- `video_response: true` — Generate video output (vs text-only)
- `original_audio: false` — Mute original audio, use narration
- `music: true` — Add background music (requires Soundstripe API)
- `narration: true` — Generate AI voiceover (ElevenLabs)
- `subtitles: true` — Burn subtitles into video
- `aspect_ratio` — 1.78 (16:9), 1.0 (square), 0.5625 (9:16 vertical)

### 3. Manual Video Assembly

For more control, use the helper scripts:

```bash
# Add background music to existing video
python ~/vea/scripts/add_soundstripe_music.py

# Generate video with subtitles
python ~/vea/scripts/add_music_subtitles.py
```

## Directory Structure

```
~/vea/
├── data/
│   ├── videos/PROJECT_NAME/      # Source videos
│   ├── indexing/PROJECT_NAME/    # media_indexing.json
│   └── outputs/PROJECT_NAME/     # Final outputs
│       ├── PROJECT_NAME.mp4      # Final video
│       ├── clip_plan.json        # Clip timestamps + narration
│       ├── narrations/           # TTS audio files
│       ├── subtitles/            # SRT files
│       └── music/                # Background music
├── config.json                   # API keys configuration
└── src/app.py                    # FastAPI server
```

## API Keys (in config.json)

| Key | Service | Purpose | Required |
|-----|---------|---------|----------|
| `MEMORIES_API_KEY` | Memories.ai | Video indexing & comprehension | ✅ Yes |
| `GOOGLE_API_KEY` | Gemini | Script generation | ✅ Yes |
| `ELEVENLABS_API_KEY` | ElevenLabs | TTS narration, STT subtitles | ✅ Yes |
| `SOUNDSTRIPE_KEY` | Soundstripe | Background music selection | Optional |

## Common Issues

**"ViNet assets not found"** — Dynamic cropping disabled. Set `enable_dynamic_cropping: false` in config.json.

**Subprocess fails from API but works manually** — Run server in tmux to preserve environment.

**Music download 401/403** — Check Soundstripe API key validity.

**Clip timestamps wrong** — Ensure `original_audio: true` to enable timestamp refinement via transcription.

## Manual Music Addition

When Soundstripe fails, manually download and mix:

```bash
# Download from Soundstripe API
SOUNDSTRIPE_KEY=$(jq -r '.api_keys.SOUNDSTRIPE_KEY' ~/vea/config.json)
curl -s "https://api.soundstripe.com/v1/songs/TRACK_ID" \
  -H "Authorization: Token $SOUNDSTRIPE_KEY" | jq '.included[0].attributes.versions.mp3'

# Mix with ffmpeg (15-20% music volume)
ffmpeg -y -i video.mp4 -i music.mp3 \
  -filter_complex "[1:a]volume=0.18,afade=t=out:st=70:d=4[m];[0:a][m]amix=inputs=2:duration=first[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac output.mp4
```

## References

- [API Documentation](references/api.md) — Full endpoint specs
- [Config Schema](references/config.md) — Configuration options

## [Additional Markdown]

### references/api.md

# VEA API Reference

Base URL: `http://localhost:8000/video-edit/v1`

## Endpoints

### GET /movies
List available videos in the library.

**Response:**
```json
[
  {"name": "basketball", "path": "data/videos/basketball/game.mp4", "duration": 4537}
]
```

### POST /index
Index a video for AI comprehension. Required before any editing operations.

**Request:**
```json
{
  "blob_path": "data/videos/project/video.mp4"
}
```

**Response:**
```json
{
  "status": "success",
  "indexing_path": "data/indexing/project/media_indexing.json"
}
```

### POST /flexible_respond
Generate video response or answer questions about indexed video.

**Request:**
```json
{
  "blob_path": "data/videos/project/video.mp4",
  "prompt": "Create a highlight reel",
  "video_response": true,
  "original_audio": true,
  "music": true,
  "narration": true,
  "aspect_ratio": 1.78,
  "subtitles": true,
  "snap_to_beat": false,
  "output_path": null
}
```

**Parameters:**

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `blob_path` | string | required | Path to video in data/videos/ |
| `prompt` | string | required | User instruction |
| `video_response` | bool | false | Generate video (true) or text (false) |
| `original_audio` | bool | true | Include original video audio |
| `music` | bool | true | Add background music |
| `narration` | bool | true | Generate AI voiceover |
| `aspect_ratio` | float | 0 | Target ratio (0=source, 1.78=16:9, 1.0=square) |
| `subtitles` | bool | true | Burn subtitles |
| `snap_to_beat` | bool | false | Align cuts to music beats |

**Response:**
```json
{
  "response": "Here's your highlight reel...",
  "response_type": "video",
  "evidence_paths": ["data/outputs/project/project.mp4"],
  "run_id": "abc123"
}
```

### POST /movie_to_shorts
Convert long-form video into multiple short clips.

**Request:**
```json
{
  "blob_path": "data/videos/project/video.mp4",
  "target_duration": 60,
  "num_shorts": 5,
  "aspect_ratio": 0.5625
}
```

### POST /quality_assessment
Assess quality of an indexed video.

**Request:**
```json
{
  "blob_path": "data/videos/project/video.mp4"
}
```

## Output Structure

After `/flexible_respond` with `video_response: true`:

```
data/outputs/PROJECT_NAME/
├── PROJECT_NAME.mp4        # Final rendered video
├── PROJECT_NAME.fcpxml     # Final Cut Pro project
├── clip_plan.json          # Clip definitions with narration
├── footage/                # Normalized source clips
├── narrations/             # TTS audio (1.mp3, 2.mp3, ...)
├── subtitles/              # subtitles.srt
└── music/                  # Background music files
```

## clip_plan.json Schema

```json
[
  {
    "id": 1,
    "file_name": "video.mp4",
    "start": "00:05:10,220",
    "end": "00:05:21,718",
    "narration": "This clip shows...",
    "priority": "clip_video",
    "cloud_storage_path": "data/videos/project/video.mp4"
  }
]
```

**Priority values:**
- `narration` — Trim to narration length, mute original
- `clip_audio` — Play with narration, then original audio
- `clip_video` — Use full clip with original audio

### references/config.md

# VEA Configuration

Config file: `~/vea/config.json`

## Full Schema

```json
{
  "api_keys": {
    "GOOGLE_API_KEY": "AIza...",
    "ELEVENLABS_API_KEY": "sk_...",
    "SOUNDSTRIPE_KEY": "...",
    "MEMORIES_API_KEY": "sk-...",
    "GOOGLE_CLOUD_PROJECT": "project-id",
    "GOOGLE_CLOUD_LOCATION": "us-central1"
  },
  "features": {
    "enable_dynamic_cropping": false,
    "enable_subtitles": true,
    "enable_fcpxml_export": true
  },
  "video_processing": {
    "default_fps": 24,
    "summary_fps": 1,
    "summary_crf": 40
  }
}
```

## API Keys

### GOOGLE_API_KEY
Gemini API key for video comprehension and script generation.
- Get from: https://aistudio.google.com/app/apikey
- Used by: GeminiGenaiManager

### ELEVENLABS_API_KEY
ElevenLabs API for TTS narration and STT subtitles.
- Get from: https://elevenlabs.io/api
- Used by: GenerateNarrationAudio, GenerateSubtitles

### SOUNDSTRIPE_KEY
Soundstripe API for background music selection.
- Get from: Soundstripe account dashboard
- Used by: MusicSelection

### MEMORIES_API_KEY
Memories.ai API for video upload/transcript.
- V1 key for uploads, V2 key for transcripts
- Used by: MemoriesAiManager

## Features

### enable_dynamic_cropping
- `true` — Use ViNet saliency model for smart cropping
- `false` — Use center crop (recommended if ViNet not installed)

**Note:** ViNet requires ~2GB download. Run `python -m lib.utils.vinet_setup` to install.

### enable_subtitles
- `true` — Generate and burn subtitles using ElevenLabs STT
- `false` — Skip subtitle generation

### enable_fcpxml_export
- `true` — Export Final Cut Pro XML project file
- `false` — Skip FCPXML export

## Video Processing

### default_fps
Target frame rate for normalized footage. Default: 24.

### summary_fps
Frame rate for video summaries (indexing). Default: 1.

### summary_crf
Quality setting for summaries (higher = smaller/worse). Default: 40.

## Environment Variables

Config values are loaded into environment variables at startup:

```python
os.environ["GOOGLE_API_KEY"] = config["api_keys"]["GOOGLE_API_KEY"]
os.environ["ELEVENLABS_API_KEY"] = config["api_keys"]["ELEVENLABS_API_KEY"]
# etc.
```

## Gemini Configuration

For Vertex AI vs Gemini API:

```python
# In GeminiGenaiManager, auto-detects based on GOOGLE_API_KEY presence:
# - If GOOGLE_API_KEY set: uses Gemini API (vertexai=False)
# - Otherwise: uses Vertex AI (requires GOOGLE_CLOUD_PROJECT)
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shawnshenopeninterx",
  "slug": "vea",
  "displayName": "Video Editing Agent (VEA)",
  "latest": {
    "version": "1.1.2",
    "publishedAt": 1771874262743,
    "commit": "https://github.com/openclaw/skills/commit/cf10037f05401cbff70984a462a14a6b7ea65a03"
  },
  "history": []
}
```

### scripts/add_music.sh

```shell
#!/bin/bash
# Add background music to a video using Soundstripe
# Usage: ./add_music.sh <input_video> <output_video> [track_id]

set -e

INPUT_VIDEO="${1:?Usage: $0 <input_video> <output_video> [track_id]}"
OUTPUT_VIDEO="${2:?Usage: $0 <input_video> <output_video> [track_id]}"
TRACK_ID="${3:-18022}"  # Default: "Get Hype" (high energy hip-hop)

VEA_DIR="${VEA_DIR:-$HOME/vea}"
CONFIG="$VEA_DIR/config.json"

# Get API key
SOUNDSTRIPE_KEY=$(jq -r '.api_keys.SOUNDSTRIPE_KEY' "$CONFIG")
if [ -z "$SOUNDSTRIPE_KEY" ] || [ "$SOUNDSTRIPE_KEY" = "null" ]; then
    echo "Error: SOUNDSTRIPE_KEY not found in $CONFIG"
    exit 1
fi

# Get track download URL
echo "Fetching track $TRACK_ID from Soundstripe..."
TRACK_INFO=$(curl -s "https://api.soundstripe.com/v1/songs/$TRACK_ID" \
    -H "accept: application/json" \
    -H "Authorization: Token $SOUNDSTRIPE_KEY")

MUSIC_URL=$(echo "$TRACK_INFO" | jq -r '.included[0].attributes.versions.mp3')
TRACK_TITLE=$(echo "$TRACK_INFO" | jq -r '.data.attributes.title')

if [ -z "$MUSIC_URL" ] || [ "$MUSIC_URL" = "null" ]; then
    echo "Error: Could not get download URL for track $TRACK_ID"
    exit 1
fi

echo "Downloading: $TRACK_TITLE"

# Download music to temp file
MUSIC_FILE=$(mktemp --suffix=.mp3)
curl -sL "$MUSIC_URL" -o "$MUSIC_FILE"

# Get video duration for fade timing
DURATION=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$INPUT_VIDEO")
FADE_START=$(echo "$DURATION - 4" | bc)

echo "Mixing music with video (volume=18%, fade out at ${FADE_START}s)..."

# Mix audio
ffmpeg -y \
    -i "$INPUT_VIDEO" \
    -i "$MUSIC_FILE" \
    -filter_complex "[1:a]volume=0.18,afade=t=out:st=$FADE_START:d=4[music];[0:a][music]amix=inputs=2:duration=first:dropout_transition=2[aout]" \
    -map 0:v \
    -map "[aout]" \
    -c:v copy \
    -c:a aac -b:a 192k \
    -shortest \
    "$OUTPUT_VIDEO"

# Cleanup
rm -f "$MUSIC_FILE"

echo "Done: $OUTPUT_VIDEO"
echo "Music: $TRACK_TITLE (Soundstripe ID: $TRACK_ID)"
```

### scripts/start_server.sh

```shell
#!/bin/bash
# Start VEA server in tmux session
# Usage: ./start_server.sh [port]

PORT="${1:-8000}"
VEA_DIR="${VEA_DIR:-$HOME/vea}"
SESSION="vea-server"
SOCKET="/tmp/openclaw-tmux-sockets/openclaw.sock"

# Create socket directory if needed
mkdir -p "$(dirname "$SOCKET")"

# Check if session already exists
if tmux -S "$SOCKET" has-session -t "$SESSION" 2>/dev/null; then
    echo "VEA server already running in tmux session '$SESSION'"
    echo "To view: tmux -S $SOCKET attach -t $SESSION"
    echo "To kill: tmux -S $SOCKET kill-session -t $SESSION"
    exit 0
fi

# Start new session
echo "Starting VEA server on port $PORT..."
tmux -S "$SOCKET" new-session -d -s "$SESSION" \
    "cd $VEA_DIR && source .venv/bin/activate && python src/app.py --port $PORT; read"

sleep 2

# Verify it started
if curl -s "http://localhost:$PORT/" > /dev/null 2>&1; then
    echo "VEA server started successfully on http://localhost:$PORT"
    echo "View logs: tmux -S $SOCKET attach -t $SESSION"
else
    echo "Server starting... (may take a few seconds)"
    echo "Check: curl http://localhost:$PORT/"
fi
```

### scripts/vea_helper.sh

```shell
#!/bin/bash
# VEA Helper Script

VEA_DIR="$HOME/vea"
VEA_URL="http://localhost:8000"

case "$1" in
  status)
    curl -s "$VEA_URL/" | jq . 2>/dev/null || echo "VEA not running"
    ;;
  
  start)
    if curl -s "$VEA_URL/" > /dev/null 2>&1; then
      echo "VEA already running"
    else
      echo "Starting VEA..."
      cd "$VEA_DIR" && nohup ./.venv/bin/python -m src.app > /tmp/vea.log 2>&1 &
      sleep 5
      curl -s "$VEA_URL/" | jq . 2>/dev/null && echo "VEA started!" || echo "Failed to start, check /tmp/vea.log"
    fi
    ;;
  
  stop)
    pkill -f "src.app" && echo "VEA stopped" || echo "VEA was not running"
    ;;
  
  logs)
    tail -${2:-50} /tmp/vea.log
    ;;
  
  projects)
    echo "=== Videos (source) ==="
    ls -la "$VEA_DIR/data/videos/" 2>/dev/null || echo "No videos"
    echo ""
    echo "=== Indexed ==="
    ls -la "$VEA_DIR/data/indexing/" 2>/dev/null || echo "No indexed projects"
    echo ""
    echo "=== Outputs ==="
    ls -la "$VEA_DIR/data/outputs/" 2>/dev/null || echo "No outputs"
    ;;
  
  index)
    if [ -z "$2" ]; then
      echo "Usage: vea_helper.sh index <project_name>"
      exit 1
    fi
    curl -X POST "$VEA_URL/video-edit/v1/index" \
      -H "Content-Type: application/json" \
      -d "{\"blob_path\": \"data/videos/$2/\", \"start_fresh\": true}" | jq .
    ;;
  
  edit)
    if [ -z "$2" ] || [ -z "$3" ]; then
      echo "Usage: vea_helper.sh edit <project_name> \"<prompt>\""
      exit 1
    fi
    curl -X POST "$VEA_URL/video-edit/v1/flexible_respond" \
      -H "Content-Type: application/json" \
      -d "{
        \"blob_path\": \"data/videos/$2/\",
        \"prompt\": \"$3\",
        \"video_response\": true,
        \"music\": true,
        \"narration\": false,
        \"aspect_ratio\": 0.5625,
        \"subtitles\": true
      }" | jq .
    ;;
  
  *)
    echo "VEA Helper Commands:"
    echo "  status   - Check if VEA is running"
    echo "  start    - Start VEA server"
    echo "  stop     - Stop VEA server"
    echo "  logs [n] - Show last n lines of logs (default 50)"
    echo "  projects - List all projects"
    echo "  index <name>        - Index a video project"
    echo "  edit <name> \"prompt\" - Generate edited video"
    ;;
esac
```

