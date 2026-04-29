---
name: video-dl
description: Download videos from YouTube, Reddit, Twitter/X, TikTok, Instagram, and 1000+ other sites using yt-dlp. Use when user provides a video link and wants to download it.
---

# Video Downloader

Download videos from almost any website using yt-dlp.

## Supported Sites

YouTube, Reddit, Twitter/X, TikTok, Instagram, Vimeo, Facebook, Twitch, and 1000+ others. Full list: https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md

## Usage

### Quick Download (best quality)

```bash
{baseDir}/scripts/download.sh "URL"
```

Downloads to `~/Downloads/videos/` with best quality.

### With Options

```bash
{baseDir}/scripts/download.sh "URL" [OPTIONS]
```

**Common options:**
- `--audio-only` - Extract audio only (mp3)
- `--720p` - Limit to 720p max
- `--1080p` - Limit to 1080p max  
- `--output DIR` - Custom output directory
- `--filename NAME` - Custom filename (without extension)

### Examples

```bash
# Download YouTube video (best quality)
{baseDir}/scripts/download.sh "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# Download Reddit video
{baseDir}/scripts/download.sh "https://www.reddit.com/r/videos/comments/abc123/cool_video/"

# Extract audio only
{baseDir}/scripts/download.sh "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --audio-only

# Download to specific folder
{baseDir}/scripts/download.sh "URL" --output ~/Videos/projects

# Custom filename
{baseDir}/scripts/download.sh "URL" --filename "my-video"
```

## Output

- Default location: `~/Downloads/videos/`
- Filename format: `{title}-{id}.{ext}`
- Returns full path to downloaded file on success

## Notes

- Reddit videos require merging video+audio (handled automatically)
- Age-restricted YouTube videos may require cookies (not currently configured)
- Very long videos may take time; script shows progress
- If download fails, check if the site is supported or if the video is private/deleted

## Sending to Telegram

Large videos need compression for Telegram's 16MB limit. For long videos:

1. Download the video normally
2. Run compression in background:
   ```bash
   nohup {baseDir}/scripts/compress-and-send.sh "/path/to/video.mp4" "CHAT_ID" > /tmp/compress.log 2>&1 &
   ```
3. Check back after estimated time (duration ÷ 4)
4. Send the resulting `-telegram.mp4` file

This avoids spamming the chat with progress updates.

## Direct yt-dlp Access

For advanced usage, yt-dlp is available at `~/.local/bin/yt-dlp` (updated) or `/usr/bin/yt-dlp`. See `yt-dlp --help` for all options.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dimitryvin",
  "slug": "video-dl",
  "displayName": "Video Dl",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770780273766,
    "commit": "https://github.com/openclaw/skills/commit/a80be9900fa472c173df95a2a1a6f7141aa7c3f2"
  },
  "history": []
}
```

### scripts/compress-and-send.sh

```shell
#!/bin/bash
# Compress video for Telegram and notify when done
# Usage: compress-and-send.sh <input_file> <chat_id>

INPUT="$1"
CHAT_ID="$2"
MAX_SIZE_MB=15  # Leave margin under 16MB limit

if [ -z "$INPUT" ] || [ -z "$CHAT_ID" ]; then
    echo "Usage: compress-and-send.sh <input_file> <chat_id>"
    exit 1
fi

# Get duration for time estimate
DURATION=$(ffprobe -v quiet -show_entries format=duration -of csv=p=0 "$INPUT" 2>/dev/null | cut -d. -f1)
ESTIMATE=$((DURATION / 4))  # ~4x realtime with ultrafast

OUTPUT="${INPUT%.*}-telegram.mp4"

echo "Compressing: $INPUT"
echo "Estimated time: ~${ESTIMATE}s"

# Compress with aggressive settings for Telegram
ffmpeg -i "$INPUT" \
    -c:v libx264 -preset ultrafast -crf 38 \
    -vf "scale=480:-2" \
    -c:a aac -b:a 32k \
    -y "$OUTPUT" 2>/dev/null

if [ $? -eq 0 ]; then
    SIZE=$(stat -f%z "$OUTPUT" 2>/dev/null || stat -c%s "$OUTPUT" 2>/dev/null)
    SIZE_MB=$((SIZE / 1024 / 1024))
    
    if [ $SIZE_MB -le $MAX_SIZE_MB ]; then
        echo "SUCCESS:$OUTPUT"
    else
        echo "ERROR:File still too large (${SIZE_MB}MB)"
    fi
else
    echo "ERROR:Compression failed"
fi
```

### scripts/download.sh

```shell
#!/bin/bash
# Video downloader using yt-dlp
# Usage: download.sh "URL" [OPTIONS]

set -e

URL="$1"
shift || true

if [ -z "$URL" ]; then
    echo "Error: No URL provided"
    echo "Usage: download.sh URL [--audio-only] [--720p] [--1080p] [--output DIR] [--filename NAME]"
    exit 1
fi

# Defaults
OUTPUT_DIR="$HOME/Downloads/videos"
FORMAT="bestvideo[ext=mp4]+bestaudio[ext=m4a]/bestvideo+bestaudio/best"
AUDIO_ONLY=false
CUSTOM_FILENAME=""

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --audio-only)
            AUDIO_ONLY=true
            shift
            ;;
        --720p)
            FORMAT="bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/bestvideo[height<=720]+bestaudio/best[height<=720]"
            shift
            ;;
        --1080p)
            FORMAT="bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/bestvideo[height<=1080]+bestaudio/best[height<=1080]"
            shift
            ;;
        --output)
            OUTPUT_DIR="$2"
            shift 2
            ;;
        --filename)
            CUSTOM_FILENAME="$2"
            shift 2
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

# Create output directory
mkdir -p "$OUTPUT_DIR"

# Build output template
if [ -n "$CUSTOM_FILENAME" ]; then
    OUTPUT_TEMPLATE="$OUTPUT_DIR/$CUSTOM_FILENAME.%(ext)s"
else
    OUTPUT_TEMPLATE="$OUTPUT_DIR/%(title).100s-%(id)s.%(ext)s"
fi

# Use user-installed yt-dlp if available (more up to date)
YTDLP="yt-dlp"
if [ -x "$HOME/.local/bin/yt-dlp" ]; then
    YTDLP="$HOME/.local/bin/yt-dlp"
fi

# Build command
CMD=($YTDLP --no-playlist --merge-output-format mp4)

if [ "$AUDIO_ONLY" = true ]; then
    CMD+=(--extract-audio --audio-format mp3 --audio-quality 0)
else
    CMD+=(--format "$FORMAT")
fi

CMD+=(--output "$OUTPUT_TEMPLATE")
CMD+=("$URL")

# Run download
echo "Downloading: $URL"
echo "Output: $OUTPUT_DIR"
echo ""

"${CMD[@]}" 2>&1

# Find the downloaded file (most recent in output dir)
DOWNLOADED=$(ls -t "$OUTPUT_DIR" 2>/dev/null | head -1)
if [ -n "$DOWNLOADED" ]; then
    FULL_PATH="$OUTPUT_DIR/$DOWNLOADED"
    echo ""
    echo "✓ Downloaded: $FULL_PATH"
    echo "MEDIA:$FULL_PATH"
fi
```

