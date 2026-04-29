---
name: video-analyzer
description: Analyze video content by extracting frames at regular intervals. Use when you need to understand what's in a video file, review video content, analyze scenes, or describe video without being able to play it directly. Supports MP4, MOV, AVI, MKV, and other common video formats.
---

# Video Analyzer

Analyze video files by extracting frames at 1-second intervals using ffmpeg, then examining the frames to understand the video content.

## Prerequisites

Requires `ffmpeg` installed on the system. Install if missing:

```bash
# Ubuntu/Debian
sudo apt-get install -y ffmpeg

# macOS
brew install ffmpeg
```

## Usage

### Extract frames from video

```bash
scripts/extract_frames.sh <video_path> [output_dir] [fps]
```

**Arguments:**
- `video_path` (required): Path to the video file
- `output_dir` (optional): Directory for extracted frames. Default: creates `frames_<video_name>` in current directory
- `fps` (optional): Frames per second to extract. Default: 1 (one frame per second)

**Example:**
```bash
scripts/extract_frames.sh /path/to/video.mp4
scripts/extract_frames.sh /path/to/video.mp4 ./my_frames
scripts/extract_frames.sh /path/to/video.mp4 ./my_frames 2  # 2 frames per second
```

**Output:**
- Creates numbered frame images: `frame_001.jpg`, `frame_002.jpg`, etc.
- Prints video metadata (duration, resolution, frame count)

## Workflow

1. Run `extract_frames.sh` on the video file
2. Read key frames using the `read` tool to view images
3. For comprehensive analysis, sample frames at regular intervals (e.g., every 5th frame)
4. Describe what you see in each frame to build understanding of the video

## Tips

- For short videos (<1 min): Review all frames
- For medium videos (1-5 min): Sample every 3-5 frames
- For long videos (>5 min): Sample every 10+ frames, focus on scene changes
- Look for: scene transitions, text/titles, UI elements, actions, characters

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kartinw",
  "slug": "video-watcher",
  "displayName": "Video-Watch",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770704789349,
    "commit": "https://github.com/openclaw/skills/commit/3dbcb7127d53f9fd517a8853a96b419fbc2ff931"
  },
  "history": []
}
```

### scripts/extract_frames.sh

```shell
#!/bin/bash
# Extract frames from video at specified intervals
# Usage: extract_frames.sh <video_path> [output_dir] [fps]

set -e

VIDEO_PATH="$1"
OUTPUT_DIR="${2:-}"
FPS="${3:-1}"

if [ -z "$VIDEO_PATH" ]; then
    echo "Usage: extract_frames.sh <video_path> [output_dir] [fps]"
    echo ""
    echo "Arguments:"
    echo "  video_path  Path to the video file (required)"
    echo "  output_dir  Directory for extracted frames (optional)"
    echo "  fps         Frames per second to extract (default: 1)"
    exit 1
fi

if [ ! -f "$VIDEO_PATH" ]; then
    echo "Error: Video file not found: $VIDEO_PATH"
    exit 1
fi

# Check if ffmpeg is installed
if ! command -v ffmpeg &> /dev/null; then
    echo "Error: ffmpeg is not installed"
    echo "Install with: sudo apt-get install -y ffmpeg"
    exit 1
fi

# Get video filename without extension
VIDEO_NAME=$(basename "$VIDEO_PATH" | sed 's/\.[^.]*$//')

# Set output directory
if [ -z "$OUTPUT_DIR" ]; then
    OUTPUT_DIR="./frames_${VIDEO_NAME}"
fi

# Create output directory
mkdir -p "$OUTPUT_DIR"

# Get video info
echo "=== Video Information ==="
DURATION=$(ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$VIDEO_PATH" 2>/dev/null || echo "unknown")
RESOLUTION=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=s=x:p=0 "$VIDEO_PATH" 2>/dev/null || echo "unknown")
echo "File: $VIDEO_PATH"
echo "Duration: ${DURATION}s"
echo "Resolution: $RESOLUTION"
echo "FPS to extract: $FPS"
echo ""

# Extract frames
echo "=== Extracting Frames ==="
ffmpeg -i "$VIDEO_PATH" -vf "fps=$FPS" "$OUTPUT_DIR/frame_%03d.jpg" -y -loglevel warning

# Count extracted frames
FRAME_COUNT=$(ls -1 "$OUTPUT_DIR"/frame_*.jpg 2>/dev/null | wc -l)

echo ""
echo "=== Complete ==="
echo "Extracted $FRAME_COUNT frames to: $OUTPUT_DIR"
echo ""
echo "Frames:"
ls -la "$OUTPUT_DIR"/frame_*.jpg | head -20
if [ "$FRAME_COUNT" -gt 20 ]; then
    echo "... and $((FRAME_COUNT - 20)) more"
fi
```

