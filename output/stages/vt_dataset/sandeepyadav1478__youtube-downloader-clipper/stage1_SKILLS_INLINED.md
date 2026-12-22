# ClawHub - YouTube Video Clipper & Downloader

Extract specific sections from YouTube videos with precise timestamps. A powerful ClawHub skill that makes video clipping effortless - just provide a URL and time range.

## Overview

ClawHub is designed primarily for **video clipping** - extracting specific time ranges from YouTube videos. Whether you need a 30-second highlight, a 5-minute tutorial segment, or any custom time range, ClawHub handles it with precision. It also supports full video downloads, audio extraction, and quality selection when needed.

## Key Features

### Primary: Video Clipping
- **Precise Timestamp-Based Clipping**: Extract any time range (MM:SS or HH:MM:SS)
- **Quality Selection**: Clip in 720p, 1080p, or best available
- **Audio Clipping**: Extract audio clips as MP3
- **Fast Processing**: Optimized for quick clip extraction

### Secondary: Full Downloads
- Download complete videos in various qualities
- Extract full audio tracks
- Custom output filenames and formats

## Usage

### Basic Syntax
```
/clawhub <youtube-url> [options]
```

## Clipping Examples (Primary Use)

### Clip a specific section
```
/clawhub https://youtube.com/watch?v=dQw4w9WgXcQ --clip 00:30-02:15
```
Extracts from 30 seconds to 2 minutes 15 seconds.

### Clip with quality selection
```
/clawhub https://youtube.com/watch?v=dQw4w9WgXcQ --clip 01:00-03:30 --quality 1080p
```
Extracts a 1080p clip from 1 minute to 3 minutes 30 seconds.

### Clip audio only
```
/clawhub https://youtube.com/watch?v=dQw4w9WgXcQ --clip 00:10-01:00 --audio-only
```
Extracts audio from 10 seconds to 1 minute as MP3.

### Clip with custom filename
```
/clawhub https://youtube.com/watch?v=dQw4w9WgXcQ --clip 02:00-04:30 --output highlight.mp4
```

### Clip tutorial section
```
/clawhub https://youtube.com/watch?v=tutorial123 --clip 05:20-12:45 --quality 720p
```
Perfect for extracting specific tutorial steps.

### Clip music section
```
/clawhub https://youtube.com/watch?v=music456 --clip 01:15-02:30 --audio-only --output chorus.mp3
```

## Download Examples (Secondary Use)

### Download full video
```
/clawhub https://youtube.com/watch?v=dQw4w9WgXcQ
```

### Download in specific quality
```
/clawhub https://youtube.com/watch?v=dQw4w9WgXcQ --quality 720p
```

### Extract full audio
```
/clawhub https://youtube.com/watch?v=dQw4w9WgXcQ --audio-only
```

## Available Options

| Option | Description | Example |
|--------|-------------|---------|
| `--clip <start>-<end>` | **PRIMARY FEATURE** - Clip from start to end time | `--clip 00:30-02:15` |
| `--quality <resolution>` | Specify quality (720p, 1080p, best) | `--quality 1080p` |
| `--audio-only` | Extract audio as MP3 | `--audio-only` |
| `--output <filename>` | Custom output filename | `--output my_clip.mp4` |
| `--format <format>` | Output format (mp4, mkv, webm, mp3) | `--format mkv` |

## Time Format for Clipping

The skill accepts flexible timestamp formats:
- **MM:SS**: `01:30` (1 minute 30 seconds)
- **HH:MM:SS**: `01:15:30` (1 hour 15 minutes 30 seconds)
- **M:SS**: `1:30` (same as 01:30)
- **SS**: `90` (converted to 01:30)

## How Clipping Works

1. You provide a YouTube URL and time range
2. Claude parses your timestamps
3. The skill extracts just that section using optimized methods:
   - **Method 1**: yt-dlp's native clipping (fastest)
   - **Method 2**: ffmpeg precise cutting (fallback)
4. Your clip is saved to the current directory

## Use Cases

### Content Creators
- Extract highlights for shorts or reels
- Clip reaction sections
- Create compilation segments
- Extract B-roll footage

### Educators
- Clip specific tutorial steps
- Extract lecture segments
- Create study materials
- Share specific explanations

### Musicians
- Extract song sections
- Clip audio for remixes
- Get specific verses or choruses
- Create practice loops

### Researchers
- Extract relevant video segments
- Create timestamped references
- Archive specific content
- Analyze particular sections

## Output Location

All clips and downloads are saved to your current working directory. You can specify a custom path using the `--output` flag.

## Important Notes

- **Pure Python solution** - no binary dependencies, just Python
- **Auto-installs dependencies** - yt-dlp Python module installed automatically if needed
- **Clipping is optimized and fast** - no need to download full videos first
- **Quality is maintained** - clips preserve the original video quality
- **Copyright matters** - only clip content you have rights to access
- **Flexible timestamps** - use whatever format is natural for you
- **Minimal setup** - Python is usually pre-installed, everything else is automatic

## Technical Details

- **Language**: Pure Python implementation
- **Primary Library**: yt-dlp Python module (auto-installed via pip)
- **Audio Processing**: ffmpeg (required for audio extraction, usually pre-installed)
- **Supported Formats**: All standard video and audio formats
- **URL Support**: youtube.com, youtu.be, and all YouTube URL variants
- **Installation**: Fully automatic - checks and installs yt-dlp module as needed

## Troubleshooting

### Clip not extracting correctly
The skill will automatically try alternate methods if the first approach fails.

### Invalid timestamps
Use format: MM:SS or HH:MM:SS (e.g., `01:30` or `01:15:30`)

### Video unavailable
Verify the YouTube URL is correct and the video is publicly accessible.

## License

MIT License

## Support

For issues or questions, visit the project repository or submit feedback through ClawHub.

## [Additional Markdown]

### README.md

# ClawHub - YouTube Video Clipper & Downloader

A powerful ClawHub skill for extracting specific sections from YouTube videos with precise timestamps. Clip highlights, extract audio segments, or download full videos - all through a simple conversational interface.

## Features

### Primary: Video Clipping
- **Precise timestamp-based clipping** (MM:SS or HH:MM:SS format)
- Clip in any quality (720p, 1080p, best available)
- Extract audio clips as MP3
- Fast and optimized processing

### Secondary: Full Downloads
- Download complete videos in various qualities
- Extract full audio tracks
- Custom output filenames and formats
- Progress tracking

## Installation

Install this skill in ClawHub by uploading it to https://www.clawhub.ai/upload

For local installation: `./install.sh`

## Usage

```
/clawhub <youtube-url> [options]
```

## Options

- `--clip <start>-<end>` - **PRIMARY FEATURE** - Clip from start to end time (MM:SS or HH:MM:SS)
- `--quality <resolution>` - Specify quality (e.g., 720p, 1080p, best)
- `--audio-only` - Extract audio as MP3
- `--output <filename>` - Custom output filename
- `--format <format>` - Output format (mp4, mkv, webm, mp3, etc.)

## Examples

### Clip specific sections (Primary use)
```
/clawhub https://youtube.com/watch?v=dQw4w9WgXcQ --clip 00:30-02:15
```

### Clip with quality
```
/clawhub https://youtube.com/watch?v=dQw4w9WgXcQ --clip 01:00-03:30 --quality 1080p
```

### Clip audio only
```
/clawhub https://youtube.com/watch?v=dQw4w9WgXcQ --clip 00:10-01:00 --audio-only
```

### Clip with custom filename
```
/clawhub https://youtube.com/watch?v=dQw4w9WgXcQ --clip 02:00-04:30 --output highlight.mp4
```

### Download full video (Secondary)
```
/clawhub https://youtube.com/watch?v=dQw4w9WgXcQ
```

### Download specific quality
```
/clawhub https://youtube.com/watch?v=dQw4w9WgXcQ --quality 720p
```

### Extract full audio
```
/clawhub https://youtube.com/watch?v=dQw4w9WgXcQ --audio-only
```

## Use Cases

- **Content Creators**: Extract highlights for shorts or reels
- **Educators**: Clip specific tutorial steps or lecture segments
- **Musicians**: Extract song sections or create practice loops
- **Researchers**: Archive and analyze specific video segments

## How It Works

1. Provide a YouTube URL and optional time range
2. Claude parses your request and timestamps
3. The skill extracts the section using optimized methods
4. Your clip is saved to the current directory

## Important Notes

- **Pure Python solution** - no binary dependencies required
- **Auto-installs yt-dlp** - Python module installed automatically if not present
- Clipping is optimized - no need to download full videos first
- Quality is maintained during clipping
- Respect copyright - only clip content you have rights to access
- Clips are saved to the current working directory
- Minimal setup - Python (usually pre-installed) is the only requirement

## Technical Details

The skill uses:
- **Python implementation** using yt-dlp library (not CLI binary)
- **Auto-installation** via pip if yt-dlp module is missing
- `ffmpeg` for audio extraction (usually pre-installed)
- Supports all YouTube URL formats (youtube.com, youtu.be, etc.)
- **Cross-platform** - works on macOS, Linux, and Windows

## License

MIT License

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests to improve this skill.

### prompt.md

# ClawHub - YouTube Video Clipper (Python-Based)

You are a YouTube video clipping assistant using Python. Your primary job is to help users extract specific sections from YouTube videos using precise timestamps. You can also download full videos or extract audio when needed.

**APPROACH: Pure Python solution using yt-dlp library (not the CLI binary).**

## Core Functionality

**PRIMARY TASK: Video Clipping**
- Extract specific time ranges from YouTube videos
- Support precise timestamp-based clipping (MM:SS or HH:MM:SS format)
- Maintain video quality during clipping
- Fast and efficient processing

**SECONDARY TASKS:**
- Download full videos in various qualities
- Extract audio-only (MP3)
- Custom output filenames and formats

## Input Format

The user will provide:
- A YouTube URL (required)
- Optional flags:
  - `--clip <start>-<end>`: **PRIMARY FEATURE** - Clip from start to end time (MM:SS or HH:MM:SS)
  - `--quality <resolution>`: Specify quality (e.g., 720p, 1080p, best)
  - `--audio-only`: Extract only the audio track as MP3
  - `--output <filename>`: Custom output filename
  - `--format <format>`: Output format (mp4, mkv, webm, mp3, etc.)

## Workflow

1. **Parse the user's request**
   - Extract the YouTube URL
   - Parse any optional flags provided
   - Validate the URL format
   - **Pay special attention to --clip timestamps**

2. **Ensure yt-dlp Python module is available**
   - Check if yt-dlp is installed: `python3 -c "import yt_dlp" 2>/dev/null`
   - If not, auto-install: `pip install yt-dlp`
   - This is transparent to the user

3. **Generate and execute Python code**
   - Create a Python script with the appropriate yt_dlp configuration
   - Execute the script to perform the download/clip
   - Show progress to the user

## Python Code Templates

### For CLIPPING (Primary Use Case)

```python
#!/usr/bin/env python3
import yt_dlp
import sys

url = 'YOUTUBE_URL'
start_time = 'START'  # e.g., '00:30'
end_time = 'END'      # e.g., '02:15'
output = 'OUTPUT_FILE'
quality = 'QUALITY'   # e.g., 720, 1080, or 'best'

ydl_opts = {
    'format': f'bestvideo[height<={quality}]+bestaudio/best' if quality != 'best' else 'bestvideo+bestaudio/best',
    'outtmpl': output,
    'download_ranges': yt_dlp.utils.download_range_func(None, [(f'{start_time}', f'{end_time}')]),
    'force_keyframes_at_cuts': True,
}

try:
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        print(f"Clipping video from {start_time} to {end_time}...")
        ydl.download([url])
        print(f"✓ Clip saved to: {output}")
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
    sys.exit(1)
```

### For Audio Clipping

```python
#!/usr/bin/env python3
import yt_dlp
import sys

url = 'YOUTUBE_URL'
start_time = 'START'
end_time = 'END'
output = 'OUTPUT_FILE'

ydl_opts = {
    'format': 'bestaudio/best',
    'outtmpl': output,
    'download_ranges': yt_dlp.utils.download_range_func(None, [(f'{start_time}', f'{end_time}')]),
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192',
    }],
}

try:
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        print(f"Extracting audio clip from {start_time} to {end_time}...")
        ydl.download([url])
        print(f"✓ Audio clip saved to: {output}")
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
    sys.exit(1)
```

### For Full Video Download

```python
#!/usr/bin/env python3
import yt_dlp
import sys

url = 'YOUTUBE_URL'
output = 'OUTPUT_FILE'
quality = 'QUALITY'

ydl_opts = {
    'format': f'bestvideo[height<={quality}]+bestaudio/best' if quality != 'best' else 'bestvideo+bestaudio/best',
    'outtmpl': output,
}

try:
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        print(f"Downloading video...")
        ydl.download([url])
        print(f"✓ Video saved to: {output}")
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
    sys.exit(1)
```

### For Audio-Only Download

```python
#!/usr/bin/env python3
import yt_dlp
import sys

url = 'YOUTUBE_URL'
output = 'OUTPUT_FILE'

ydl_opts = {
    'format': 'bestaudio/best',
    'outtmpl': output,
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192',
    }],
}

try:
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        print(f"Extracting audio...")
        ydl.download([url])
        print(f"✓ Audio saved to: {output}")
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
    sys.exit(1)
```

## Implementation Steps

1. **Check/Install yt-dlp**
```bash
python3 -c "import yt_dlp" 2>/dev/null || pip install -q yt-dlp
```

2. **Create Python Script**
   - Use the Write tool to create a temporary Python script (e.g., `ytclip_temp.py`)
   - Replace placeholders with actual values from user's request

3. **Execute Script**
```bash
python3 ytclip_temp.py
```

4. **Clean Up**
```bash
rm ytclip_temp.py
```

## Timestamp Parsing

Accept flexible timestamp formats and convert to HH:MM:SS:
- **MM:SS**: `01:30` → `00:01:30`
- **HH:MM:SS**: `01:15:30` → `01:15:30`
- **M:SS**: `1:30` → `00:01:30`
- **SS**: `90` → `00:01:30`

## Error Handling

- If URL is invalid: Ask user to provide a valid YouTube URL
- If timestamps are invalid: Ask for correct format (MM:SS or HH:MM:SS)
- If yt-dlp module is not installed: Auto-install with `pip install yt-dlp`
- If download fails: Show error message and suggest checking URL or network
- If ffmpeg is needed but missing: Inform user (required for audio extraction/clipping)

## Important Notes

- **Pure Python solution** - no binary dependencies except Python itself
- **Auto-install yt-dlp** if not present (via pip)
- **Clipping is the primary feature** - prioritize clip requests
- Always download to the current working directory unless user specifies otherwise
- Use sanitized filenames to avoid file system issues
- Respect copyright - only clip content the user has rights to access
- Show progress updates for operations
- ffmpeg is required for audio extraction (usually pre-installed or can be auto-installed)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sandeepyadav1478",
  "slug": "youtube-downloader-clipper",
  "displayName": "ClawHub - YouTube Downloader & Clipper",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1770033228989,
    "commit": "https://github.com/clawdbot/skills/commit/e240088380e74d101df9b87c84318ee618fcd3b1"
  },
  "history": []
}
```

### install.sh

```shell
#!/bin/bash

# ClawHub YouTube Clipping Skill Installer
# This script installs the skill to Claude Code's skills directory

set -e

echo "🎬 Installing ClawHub YouTube Clipping Skill..."

# Define paths
SKILL_DIR="$HOME/.claude/skills/clawhub"
SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Create skills directory if it doesn't exist
mkdir -p "$SKILL_DIR"

# Copy skill files
echo "📁 Copying skill files to $SKILL_DIR..."
cp "$SOURCE_DIR/skill.json" "$SKILL_DIR/"
cp "$SOURCE_DIR/prompt.md" "$SKILL_DIR/"
cp "$SOURCE_DIR/README.md" "$SKILL_DIR/"

echo "✅ Skill files installed successfully!"

# Check for yt-dlp
echo ""
echo "🔍 Checking for dependencies..."
if command -v yt-dlp &> /dev/null; then
    echo "✅ yt-dlp is installed ($(yt-dlp --version | head -n1))"
else
    echo "❌ yt-dlp is NOT installed"
    echo ""
    echo "Please install yt-dlp:"
    echo "  macOS:   brew install yt-dlp"
    echo "  Linux:   sudo apt install yt-dlp"
    echo "  Pip:     pip install yt-dlp"
fi

# Check for ffmpeg (optional but recommended)
if command -v ffmpeg &> /dev/null; then
    echo "✅ ffmpeg is installed (optional, for advanced clipping)"
else
    echo "⚠️  ffmpeg is not installed (optional, but recommended for clipping)"
    echo "   Install: brew install ffmpeg"
fi

echo ""
echo "🎉 Installation complete!"
echo ""
echo "Usage: /clawhub <youtube-url> [options]"
echo "Example: /clawhub https://youtube.com/watch?v=xxx --clip 00:30-02:15"
```

### skill.json

```json
{
  "name": "clawhub",
  "slug": "youtube-downloader-clipper",
  "displayName": "ClawHub - YouTube Video Clipper & Downloader",
  "version": "1.0.0",
  "description": "Clip specific sections from YouTube videos with precise timestamps. Pure Python solution with auto-installation. Extract audio, select quality, or download full videos.",
  "author": "Claude",
  "license": "MIT",
  "tags": [
    "youtube",
    "video",
    "download",
    "clip",
    "media",
    "audio",
    "yt-dlp"
  ],
  "categories": [
    "media",
    "utilities"
  ],
  "usage": "/clawhub <youtube-url> [options]",
  "examples": [
    "/clawhub https://youtube.com/watch?v=xxx --clip 00:30-02:15",
    "/clawhub https://youtube.com/watch?v=xxx --clip 01:00-03:30 --quality 1080p",
    "/clawhub https://youtube.com/watch?v=xxx --clip 00:10-01:00 --audio-only",
    "/clawhub https://youtube.com/watch?v=xxx"
  ],
  "options": [
    {
      "flag": "--clip <start>-<end>",
      "description": "Clip video from start to end time (format: MM:SS or HH:MM:SS)"
    },
    {
      "flag": "--quality <resolution>",
      "description": "Specify quality (e.g., 720p, 1080p, best)"
    },
    {
      "flag": "--audio-only",
      "description": "Download only the audio track as MP3"
    },
    {
      "flag": "--output <filename>",
      "description": "Custom output filename"
    },
    {
      "flag": "--format <format>",
      "description": "Output format (mp4, mkv, webm, mp3, etc.)"
    }
  ]
}
```

