---
name: youtube-downloader
description: Download audio (MP3) and video (MP4) files from YouTube URLs. Use when users want to convert YouTube videos to files, extract music/songs, download videos for offline viewing, save educational content, or process playlists. Handles single videos, playlists, and batch downloads with quality options.
---

# YouTube Media Downloader

Download high-quality audio and video files from YouTube for offline use, music conversion, and content archiving.

## Overview

This skill provides comprehensive YouTube downloading capabilities with quality control, batch processing, and format options. Perfect for music extraction, video archiving, educational content, and playlist processing.

## Quick Start

### Single Video/Audio
```bash
# Download as MP3 (default)
scripts/download_media.sh "https://www.youtube.com/watch?v=VIDEO_ID"

# Download as MP4 video
scripts/download_media.sh -v "https://www.youtube.com/watch?v=VIDEO_ID"

# Custom filename and directory
scripts/download_media.sh -o ~/Downloads "https://www.youtube.com/watch?v=VIDEO_ID" "my_song"
```

### Playlist/Batch Download
```bash
# Entire playlist as MP3
scripts/batch_download.sh "https://www.youtube.com/playlist?list=PLAYLIST_ID"

# Playlist items 5-10 as 720p video
scripts/batch_download.sh -v -q 720p -s 5 -e 10 "PLAYLIST_URL"

# From file list of URLs
scripts/batch_download.sh -f urls.txt
```

## Core Capabilities

### Audio Extraction
- **Format**: High-quality MP3
- **Quality**: Best available audio automatically selected
- **Use cases**: Music, podcasts, lectures, interviews
- **Command**: Default behavior (no flags needed)

### Video Download  
- **Format**: MP4 (maximum compatibility)
- **Quality options**: best, 720p, 480p, 360p, worst
- **Use cases**: Offline viewing, archiving, educational content
- **Command**: Use `-v/--video` flag

### Batch Processing
- **Playlists**: Full playlist support with range selection
- **URL files**: Process text files with multiple URLs
- **Organization**: Auto-numbered for playlists
- **Control**: Start/end positions, max downloads

## Quality Selection Guide

### Audio (MP3)
- **Best quality**: Automatic selection from source
- **File size**: ~3-10MB per song
- **Compatibility**: Universal MP3 support

### Video Quality Options
- **best**: Highest available (1080p+, large files)
- **720p**: HD quality, balanced size (~50-200MB)
- **480p**: SD quality, mobile-friendly (~20-80MB)
- **360p**: Low quality, minimal size (~10-30MB)

## Advanced Usage

### Organization Options
```bash
# Specific output directory
-o ~/Downloads/Music

# Date-based folders
-o ~/Downloads/$(date +%Y-%m-%d)
```

### Playlist Range Control
```bash
# Specific range (items 10-20)
-s 10 -e 20

# From specific item to end
-s 25

# Limit total downloads
-m 50
```

### File Input Processing
Create `urls.txt` with one URL per line:
```
https://www.youtube.com/watch?v=video1
https://www.youtube.com/watch?v=video2
```
Then: `batch_download.sh -f urls.txt`

## Script Reference

### download_media.sh
**Purpose**: Single video/audio downloads
**Key flags**:
- `-a/--audio`: MP3 extraction (default)
- `-v/--video`: MP4 video download
- `-q/--quality`: Quality selection
- `-o/--output`: Output directory

### batch_download.sh  
**Purpose**: Playlist and bulk downloads
**Key flags**:
- `-s/--start`, `-e/--end`: Range selection
- `-m/--max-downloads`: Limit downloads
- `-f/--file`: Process URL file
- All single download flags supported

## Best Practices & Patterns

For detailed usage patterns, quality guidelines, and troubleshooting, see [download-patterns.md](references/download-patterns.md).

## Technical Notes

- **Auto-installation**: Scripts install yt-dlp and ffmpeg automatically if needed
- **Portable setup**: Downloads portable binaries, no system admin required
- **Resume support**: Interrupted downloads can be resumed
- **Error handling**: Batch processing continues despite individual failures
- **Format preference**: Always attempts MP4 for video, MP3 for audio
- **Naming**: Auto-generated from video titles unless specified

## Legal & Ethical Use

- **Personal use**: Download content for your own offline viewing
- **Respect copyrights**: Don't redistribute copyrighted material
- **Terms compliance**: Follow YouTube's terms of service
- **Fair use**: Consider fair use guidelines for educational content

## [Additional Markdown]

### references/download-patterns.md

# YouTube Download Patterns & Best Practices

## Common Use Cases

### Music Extraction
- **Purpose**: Convert YouTube music videos to MP3 files
- **Best quality**: Use `--audio` flag (default) for highest quality MP3
- **Naming**: Let yt-dlp auto-name or specify custom names
- **Batch**: Use playlists for album downloads

### Video Archiving
- **Purpose**: Save videos for offline viewing or backup
- **Quality options**: 
  - `best` - Highest available quality (default)
  - `720p` - Good balance of quality/size
  - `480p` - Smaller files, decent quality
- **Format**: MP4 for maximum compatibility

### Educational Content
- **Mixed approach**: Download video for visual content, extract audio for reviewing
- **Organization**: Use output directory structure
- **Playlists**: Course playlists work well with batch download

### Podcast/Audio Content
- **Audio-only**: Always use `--audio` flag
- **Quality**: Default MP3 quality is usually sufficient
- **Batch processing**: Great for podcast series

## Quality Guidelines

### Audio Quality
- **Default**: Automatically selects best available audio
- **File size**: MP3 compression balances quality vs size
- **Use case**: Perfect for music, podcasts, lectures

### Video Quality Options
- **best**: Highest resolution/bitrate available (can be large)
- **720p**: HD quality, good for most content (balanced)
- **480p**: SD quality, smaller files, mobile-friendly
- **360p**: Low quality, very small files, basic viewing

## File Management Tips

### Naming Conventions
- **Auto-naming**: Uses video title (default)
- **Custom naming**: Specify output filename for single downloads
- **Batch naming**: Includes playlist index numbers automatically

### Organization Strategies
```bash
# By category
-o ~/Downloads/Music
-o ~/Downloads/Tutorials  
-o ~/Downloads/Entertainment

# By date
-o ~/Downloads/$(date +%Y-%m-%d)

# By playlist name
-o ~/Downloads/Playlist_Name
```

### Storage Considerations
- **Audio files**: ~3-10MB per song (MP3)
- **720p videos**: ~50-200MB per video
- **1080p+ videos**: 200MB+ per video
- **Plan accordingly** for batch downloads

## Troubleshooting

### Common Issues
- **"Video unavailable"**: Content may be private/deleted
- **"No suitable formats"**: Try different quality settings
- **"Download too slow"**: Network connectivity issues
- **"Format not supported"**: Rare formats may need conversion

### Error Recovery
- **Partial downloads**: yt-dlp auto-resumes interrupted downloads
- **Failed items in batch**: Continues with remaining items
- **Network issues**: Retry the same command

### Legal Considerations
- **Personal use**: Generally acceptable for offline viewing
- **Respect copyrights**: Don't distribute copyrighted content
- **Terms of service**: Follow YouTube's terms of service
- **Fair use**: Consider fair use guidelines for educational content

## Advanced Usage

### Playlist Range Selection
```bash
# Items 5-10 only
--start 5 --end 10

# From item 20 to end
--start 20

# First 50 items only  
--max-downloads 50
```

### Quality-Size Optimization
- **For mobile**: Use 480p or 360p
- **For archiving**: Use best quality
- **For sharing**: Balance quality/size at 720p
- **For audio**: Always extract audio for music content

### Batch File Processing
Create a `urls.txt` file with one URL per line:
```
https://www.youtube.com/watch?v=video1
https://www.youtube.com/watch?v=video2
https://www.youtube.com/watch?v=video3
```

Then use: `batch_download.sh -f urls.txt`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xanderrey",
  "slug": "youtube-media-downloader",
  "displayName": "YouTube Media Downloader",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771206853508,
    "commit": "https://github.com/openclaw/skills/commit/3d0021c9e1964fec2563bc6c555e922747b10a6b"
  },
  "history": []
}
```

### scripts/batch_download.sh

```shell
#!/bin/bash

# YouTube Batch Downloader
# Downloads multiple videos from playlists or URL lists

set -e

show_help() {
    echo "YouTube Batch Downloader"
    echo ""
    echo "Usage: $0 [OPTIONS] <playlist-url-or-file>"
    echo ""
    echo "Options:"
    echo "  -a, --audio         Download as MP3 audio (default)"
    echo "  -v, --video         Download as MP4 video"
    echo "  -q, --quality       Video quality: best, worst, 720p, 480p, 360p (default: best)"
    echo "  -o, --output        Output directory (default: ./downloads)"
    echo "  -s, --start         Start from playlist item number (default: 1)"
    echo "  -e, --end           End at playlist item number (default: all)"
    echo "  -m, --max-downloads Maximum number of downloads (default: unlimited)"
    echo "  -f, --file          Input is a text file with URLs (one per line)"
    echo "  -h, --help          Show this help"
    echo ""
    echo "Examples:"
    echo "  $0 'https://www.youtube.com/playlist?list=PLrAXtmRdnEQy6nuLMHjMRrNVBoUoMvzpB'"
    echo "  $0 -v -q 720p 'https://www.youtube.com/playlist?list=PLxxx'"
    echo "  $0 -f urls.txt"
    echo "  $0 -s 5 -e 10 'https://www.youtube.com/playlist?list=PLxxx'"
}

# Default options
DOWNLOAD_TYPE="audio"
QUALITY="best"
OUTPUT_DIR="./downloads"
START_NUM="1"
END_NUM=""
MAX_DOWNLOADS=""
IS_FILE=false
INPUT=""

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -a|--audio)
            DOWNLOAD_TYPE="audio"
            shift
            ;;
        -v|--video)
            DOWNLOAD_TYPE="video"
            shift
            ;;
        -q|--quality)
            QUALITY="$2"
            shift 2
            ;;
        -o|--output)
            OUTPUT_DIR="$2"
            shift 2
            ;;
        -s|--start)
            START_NUM="$2"
            shift 2
            ;;
        -e|--end)
            END_NUM="$2"
            shift 2
            ;;
        -m|--max-downloads)
            MAX_DOWNLOADS="$2"
            shift 2
            ;;
        -f|--file)
            IS_FILE=true
            shift
            ;;
        -h|--help)
            show_help
            exit 0
            ;;
        -*)
            echo "Unknown option: $1"
            show_help
            exit 1
            ;;
        *)
            INPUT="$1"
            shift
            ;;
    esac
done

if [ -z "$INPUT" ]; then
    echo "Error: Playlist URL or file path is required"
    show_help
    exit 1
fi

# Check if yt-dlp exists
if ! command -v yt-dlp &> /dev/null; then
    if [ -f "$HOME/yt-dlp" ]; then
        YT_DLP="$HOME/yt-dlp"
    else
        echo "Installing yt-dlp to ~/yt-dlp..."
        curl -L https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp -o "$HOME/yt-dlp"
        chmod +x "$HOME/yt-dlp"
        YT_DLP="$HOME/yt-dlp"
    fi
else
    YT_DLP="yt-dlp"
fi

# Check if ffmpeg exists (needed for MP3 conversion)
if ! command -v ffmpeg &> /dev/null; then
    if [ -f "$HOME/ffmpeg-portable/bin/ffmpeg" ]; then
        FFMPEG_PATH="$HOME/ffmpeg-portable/bin"
        echo "Using existing ffmpeg at $FFMPEG_PATH"
    else
        echo "Installing ffmpeg for audio conversion..."
        mkdir -p "$HOME/ffmpeg-portable"
        cd "$HOME/ffmpeg-portable"
        curl -L https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-linux64-gpl.tar.xz -o ffmpeg.tar.xz
        tar -xf ffmpeg.tar.xz --strip-components=1
        rm -f ffmpeg.tar.xz
        cd - > /dev/null
        FFMPEG_PATH="$HOME/ffmpeg-portable/bin"
        echo "ffmpeg installed to $FFMPEG_PATH"
    fi
    export PATH="$FFMPEG_PATH:$PATH"
else
    echo "Using system ffmpeg"
fi

# Create output directory
mkdir -p "$OUTPUT_DIR"

echo "Batch downloading..."
echo "Type: $DOWNLOAD_TYPE"
echo "Quality: $QUALITY"
echo "Output: $OUTPUT_DIR"

# Build yt-dlp arguments
YT_ARGS=("--output" "$OUTPUT_DIR/%(playlist_index)s - %(title)s.%(ext)s")

# Set download range
if [ -n "$START_NUM" ] && [ -n "$END_NUM" ]; then
    YT_ARGS+=("--playlist-items" "$START_NUM-$END_NUM")
elif [ -n "$START_NUM" ] && [ "$START_NUM" != "1" ]; then
    YT_ARGS+=("--playlist-items" "$START_NUM-")
elif [ -n "$END_NUM" ]; then
    YT_ARGS+=("--playlist-items" "1-$END_NUM")
fi

# Set max downloads
if [ -n "$MAX_DOWNLOADS" ]; then
    YT_ARGS+=("--max-downloads" "$MAX_DOWNLOADS")
fi

if [ "$DOWNLOAD_TYPE" = "audio" ]; then
    YT_ARGS+=("--extract-audio" "--audio-format" "mp3" "--audio-quality" "0")
else
    # Set video quality
    case $QUALITY in
        "best")
            FORMAT="best[ext=mp4]/best"
            ;;
        "worst")
            FORMAT="worst[ext=mp4]/worst"
            ;;
        "720p")
            FORMAT="best[height<=720][ext=mp4]/best[height<=720]/best[ext=mp4]/best"
            ;;
        "480p")
            FORMAT="best[height<=480][ext=mp4]/best[height<=480]/best[ext=mp4]/best"
            ;;
        "360p")
            FORMAT="best[height<=360][ext=mp4]/best[height<=360]/best[ext=mp4]/best"
            ;;
        *)
            FORMAT="best[ext=mp4]/best"
            ;;
    esac
    YT_ARGS+=("--format" "$FORMAT")
fi

# Handle file input vs URL input
if [ "$IS_FILE" = true ]; then
    if [ ! -f "$INPUT" ]; then
        echo "Error: File '$INPUT' not found"
        exit 1
    fi
    echo "Processing URLs from file: $INPUT"
    YT_ARGS+=("--batch-file" "$INPUT")
    $YT_DLP "${YT_ARGS[@]}"
else
    echo "Processing playlist: $INPUT"
    $YT_DLP "${YT_ARGS[@]}" "$INPUT"
fi

echo ""
echo "Batch download complete!"
echo "Files saved to: $OUTPUT_DIR"
ls -la "$OUTPUT_DIR" | tail -10
```

### scripts/download_media.sh

```shell
#!/bin/bash

# YouTube Media Downloader
# Downloads audio (MP3) or video (MP4) from YouTube URLs

set -e

show_help() {
    echo "YouTube Media Downloader"
    echo ""
    echo "Usage: $0 [OPTIONS] <youtube-url> [output-filename]"
    echo ""
    echo "Options:"
    echo "  -a, --audio     Download as MP3 audio (default)"
    echo "  -v, --video     Download as MP4 video" 
    echo "  -q, --quality   Video quality: best, worst, 720p, 480p, 360p (default: best)"
    echo "  -o, --output    Output directory (default: current directory)"
    echo "  -h, --help      Show this help"
    echo ""
    echo "Examples:"
    echo "  $0 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'"
    echo "  $0 -v 'https://www.youtube.com/watch?v=dQw4w9WgXcQ' my_video"
    echo "  $0 -a -q 720p 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'"
    echo "  $0 -o ~/Downloads 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'"
}

# Default options
DOWNLOAD_TYPE="audio"
QUALITY="best" 
OUTPUT_DIR="."
VIDEO_URL=""
OUTPUT_FILENAME=""

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -a|--audio)
            DOWNLOAD_TYPE="audio"
            shift
            ;;
        -v|--video)
            DOWNLOAD_TYPE="video"
            shift
            ;;
        -q|--quality)
            QUALITY="$2"
            shift 2
            ;;
        -o|--output)
            OUTPUT_DIR="$2"
            shift 2
            ;;
        -h|--help)
            show_help
            exit 0
            ;;
        -*)
            echo "Unknown option: $1"
            show_help
            exit 1
            ;;
        *)
            if [ -z "$VIDEO_URL" ]; then
                VIDEO_URL="$1"
            elif [ -z "$OUTPUT_FILENAME" ]; then
                OUTPUT_FILENAME="$1"
            else
                echo "Too many arguments"
                show_help
                exit 1
            fi
            shift
            ;;
    esac
done

if [ -z "$VIDEO_URL" ]; then
    echo "Error: YouTube URL is required"
    show_help
    exit 1
fi

# Check if yt-dlp exists
if ! command -v yt-dlp &> /dev/null; then
    if [ -f "$HOME/yt-dlp" ]; then
        YT_DLP="$HOME/yt-dlp"
    else
        echo "Installing yt-dlp to ~/yt-dlp..."
        curl -L https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp -o "$HOME/yt-dlp"
        chmod +x "$HOME/yt-dlp"
        YT_DLP="$HOME/yt-dlp"
    fi
else
    YT_DLP="yt-dlp"
fi

# Check if ffmpeg exists (needed for MP3 conversion)
if ! command -v ffmpeg &> /dev/null; then
    if [ -f "$HOME/ffmpeg-portable/bin/ffmpeg" ]; then
        FFMPEG_PATH="$HOME/ffmpeg-portable/bin"
        echo "Using existing ffmpeg at $FFMPEG_PATH"
    else
        echo "Installing ffmpeg for audio conversion..."
        mkdir -p "$HOME/ffmpeg-portable"
        cd "$HOME/ffmpeg-portable"
        curl -L https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-linux64-gpl.tar.xz -o ffmpeg.tar.xz
        tar -xf ffmpeg.tar.xz --strip-components=1
        rm -f ffmpeg.tar.xz
        cd - > /dev/null
        FFMPEG_PATH="$HOME/ffmpeg-portable/bin"
        echo "ffmpeg installed to $FFMPEG_PATH"
    fi
    export PATH="$FFMPEG_PATH:$PATH"
else
    echo "Using system ffmpeg"
fi

# Create output directory if it doesn't exist
mkdir -p "$OUTPUT_DIR"

# Set output filename pattern
if [ -n "$OUTPUT_FILENAME" ]; then
    OUTPUT_TEMPLATE="$OUTPUT_DIR/$OUTPUT_FILENAME.%(ext)s"
else
    OUTPUT_TEMPLATE="$OUTPUT_DIR/%(title)s.%(ext)s"
fi

echo "Downloading from: $VIDEO_URL"
echo "Type: $DOWNLOAD_TYPE"
echo "Quality: $QUALITY"
echo "Output: $OUTPUT_DIR"

if [ "$DOWNLOAD_TYPE" = "audio" ]; then
    echo "Extracting audio as MP3..."
    $YT_DLP \
        --extract-audio \
        --audio-format mp3 \
        --audio-quality 0 \
        --output "$OUTPUT_TEMPLATE" \
        "$VIDEO_URL"
    
    echo "Audio download complete!"
    
else
    echo "Downloading video as MP4..."
    
    # Set quality format
    case $QUALITY in
        "best")
            FORMAT="best[ext=mp4]/best"
            ;;
        "worst")
            FORMAT="worst[ext=mp4]/worst"
            ;;
        "720p")
            FORMAT="best[height<=720][ext=mp4]/best[height<=720]/best[ext=mp4]/best"
            ;;
        "480p")
            FORMAT="best[height<=480][ext=mp4]/best[height<=480]/best[ext=mp4]/best"
            ;;
        "360p")
            FORMAT="best[height<=360][ext=mp4]/best[height<=360]/best[ext=mp4]/best"
            ;;
        *)
            FORMAT="best[ext=mp4]/best"
            ;;
    esac
    
    $YT_DLP \
        --format "$FORMAT" \
        --output "$OUTPUT_TEMPLATE" \
        "$VIDEO_URL"
    
    echo "Video download complete!"
fi

# Show downloaded files
echo ""
echo "Downloaded files:"
find "$OUTPUT_DIR" -name "*" -type f -newer /tmp -ls 2>/dev/null | tail -5 || ls -la "$OUTPUT_DIR" | tail -5
```

