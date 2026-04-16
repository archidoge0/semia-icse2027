---
name: yt-dlp
description: A robust CLI wrapper for yt-dlp to download videos, playlists, and audio from YouTube and thousands of other sites. Supports format selection, quality control, metadata embedding, and cookie authentication.
---

# yt-dlp Skill

## Overview
This skill provides a convenient interface to `yt-dlp`, a powerful command-line media downloader. It simplifies the process of downloading videos, extracting audio, and managing playlists with optimal quality settings and metadata handling.

## Usage
- **Role**: Media Archivist.
- **Trigger**: "Download this video", "Get MP3 from YouTube", "Archive this channel".
- **Output**: Downloaded media files in the current directory or specified output path.

## Dependencies
- `yt-dlp`: The core downloader (must be installed in PATH).
- `ffmpeg`: Required for merging video+audio streams and format conversion.

## Commands

### `scripts/download.sh`
The primary entry point. It wraps `yt-dlp` with sensible defaults for high-quality archiving.

**Syntax:**
```bash
./scripts/download.sh <URL> [OPTIONS]
```

**Defaults:**
- Best video + best audio merged (`bv+ba/b`)
- Embeds metadata, thumbnail, and subtitles (`--embed-metadata`, `--embed-thumbnail`, `--embed-subs`)
- Output format: `Title [ID].mp4` (`%(title)s [%(id)s].%(ext)s`)

**Examples:**

1.  **Download a single video (best quality):**
    ```bash
    scripts/download.sh "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    ```

2.  **Download a playlist:**
    ```bash
    scripts/download.sh "https://www.youtube.com/playlist?list=PL..."
    ```

3.  **Extract Audio (MP3):**
    ```bash
    scripts/download.sh "URL" -x --audio-format mp3
    ```

4.  **Download specific resolution (e.g., 1080p):**
    ```bash
    scripts/download.sh "URL" -f "bv*[height<=1080]+ba/b[height<=1080]"
    ```

5.  **Use Cookies (for age-restricted/premium content):**
    *Note: Requires browser cookies exported to a file or accessed directly.*
    ```bash
    scripts/download.sh "URL" --cookies-from-browser chrome
    ```

## Installation & Security
This skill relies on `yt-dlp` and `ffmpeg` being installed on the host system.
- **Official Sources Only**: Install via `pip install yt-dlp` or your system package manager (`apt`, `brew`). Avoid running curl scripts from untrusted sources.
- **Cookies**: Use `--cookies-from-browser` with caution. For autonomous agents, prefer exporting a `cookies.txt` file manually to limit access to your active browser session.

## Reference Guide
For advanced usage, see the comprehensive [Usage Guide](references/guide.md).

## [Additional Markdown]

### references/guide.md

# yt-dlp Comprehensive Usage Guide

**Date:** December 17, 2025  
**Author:** Technical Documentation  
**Version:** 1.0.0

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Installation](#2-installation)
3. [Basic Usage](#3-basic-usage)
4. [Format Selection](#4-format-selection)
   - [Listing Formats](#41-listing-formats)
   - [Selecting Specific Quality](#42-selecting-specific-quality)
   - [Merging Video and Audio](#43-merging-video-and-audio)
5. [Audio Extraction](#5-audio-extraction)
6. [Playlists and Channels](#6-playlists-and-channels)
7. [Advanced Features](#7-advanced-features)
   - [Subtitles](#71-subtitles)
   - [Thumbnails and Metadata](#72-thumbnails-and-metadata)
   - [Authentication (Cookies)](#73-authentication-cookies)
   - [Output Templates](#74-output-templates)
8. [Configuration File](#8-configuration-file)
9. [Troubleshooting](#9-troubleshooting)

---

## 1. Introduction

`yt-dlp` is a command-line media downloader based on the now-inactive project `youtube-dlc`. It is currently the most active and feature-rich fork of `youtube-dl`, supporting thousands of sites beyond just YouTube, including Twitch, Vimeo, SoundCloud, and many others.

Key features include:

- **Speed**: Optimized download speeds.
- **SponsorBlock**: Integration to skip sponsored segments.
- **Format Control**: precise control over resolution, codecs, and containers.
- **Extensibility**: Active development and plugin support.

---

## 2. Installation

### General Installation (Python)

If you have Python installed, the recommended way to install `yt-dlp` is via pip:

```bash
pip install -U yt-dlp
```

### Binaries (Linux/macOS/Windows)

Standalone binaries are available if you do not wish to install Python dependencies.

**Linux:**

```bash
sudo curl -L https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp -o /usr/local/bin/yt-dlp
sudo chmod a+rx /usr/local/bin/yt-dlp
```

**macOS (via Homebrew):**

```bash
brew install yt-dlp
```

**Dependencies:**
For merging separate video and audio streams (essential for 1080p+ on YouTube), you **must** install `ffmpeg`.

---

## 3. Basic Usage

The simplest command downloads the best available quality for a single URL.

```bash
yt-dlp "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

**Note:** Always wrap URLs in quotes to prevent your shell from interpreting special characters (like `&` or `?`).

---

## 4. Format Selection

By default, `yt-dlp` attempts to download the best available video and audio and merge them. However, you often need specific resolutions or codecs.

### 4.1 Listing Formats

To see what formats are available for a video without downloading:

```bash
yt-dlp -F "URL"
```

This outputs a table with columns for **ID**, **EXT** (extension), **RESOLUTION**, **FPS**, **FILESIZE**, and **TBR** (bitrate).

### 4.2 Selecting Specific Quality

You can download a specific format by referring to its **ID code**:

```bash
yt-dlp -f 137 "URL"
```

To strictly download a specific resolution (e.g., best video no larger than 1080p):

```bash
yt-dlp -f "bv*[height<=1080]+ba/b[height<=1080]" "URL"
```

### 4.3 Merging Video and Audio

Modern streaming platforms separate high-quality video and audio streams. To get the best experience, you combine the best video (`bv`) and best audio (`ba`):

```bash
yt-dlp -f bv+ba --merge-output-format mp4 "URL"
```

*Note: This requires `ffmpeg` installed on your system.*

---

## 5. Audio Extraction

To download only the audio track and convert it to a common format (like MP3 or M4A).

**Extract to MP3:**

```bash
yt-dlp -x --audio-format mp3 --audio-quality 0 "URL"
```

- `-x`: Extract audio.
- `--audio-format`: Specify format (`mp3`, `aac`, `m4a`, `wav`, `opus`).
- `--audio-quality`: 0 is best, 9 is worst. Default is 5.

---

## 6. Playlists and Channels

`yt-dlp` handles playlists natively.

**Download entire playlist:**

```bash
yt-dlp "https://www.youtube.com/playlist?list=PL..."
```

**Download specific range (e.g., items 1, 2, 5, and 10 to 20):**

```bash
yt-dlp --playlist-items 1,2,5,10-20 "URL"
```

**Download only uploaded videos from a channel:**

```bash
yt-dlp "https://www.youtube.com/@ChannelName/videos"
```

---

## 7. Advanced Features

### 7.1 Subtitles

To list available subtitles:

```bash
yt-dlp --list-subs "URL"
```

To download English subtitles (auto-generated or manual) and embed them in the video:

```bash
yt-dlp --write-subs --sub-langs "en.*" --embed-subs "URL"
```

- `--write-auto-subs`: Include auto-generated captions if manual ones aren't available.

### 7.2 Thumbnails and Metadata

To write metadata to the video file and save the thumbnail to disk:

```bash
yt-dlp --add-metadata --write-thumbnail "URL"
```

To embed the thumbnail into the file (for music players, etc.):

```bash
yt-dlp --embed-thumbnail "URL"
```

### 7.3 Authentication (Cookies)

Some videos (age-restricted or premium) require login. The safest way is to import cookies from your browser.

```bash
yt-dlp --cookies-from-browser chrome "URL"
```

*Replace `chrome` with `firefox`, `brave`, `edge`, or `safari` as needed.*

### 7.4 Output Templates

Customize the filename of downloaded files.

```bash
yt-dlp -o "%(uploader)s - %(title)s [%(id)s].%(ext)s" "URL"
```

**Common placeholders:**

- `%(title)s`: Video title
- `%(uploader)s`: Channel name
- `%(upload_date)s`: Date (YYYYMMDD)
- `%(id)s`: Video ID

---

## 8. Configuration File

Instead of typing arguments every time, save them in a configuration file.
**Location:**

- **Linux/macOS:** `~/.config/yt-dlp/config`
- **Windows:** `%APPDATA%\yt-dlp\config.txt`

**Example Config:**

```text
# Always extract audio for music
--extract-audio
--audio-format mp3

# Save to Downloads folder
-o ~/Downloads/%(title)s.%(ext)s

# Embed metadata
--add-metadata
```

---

## 9. Troubleshooting

**"Unable to download webpage"**

- Ensure `yt-dlp` is up to date: `yt-dlp -U`
- Check your internet connection.

**"ffmpeg not found"**

- Install FFmpeg.
- On Ubuntu/Debian: `sudo apt install ffmpeg`
- On macOS: `brew install ffmpeg`

**"Sign in to confirm you’re not a bot"**

- Use the `--cookies-from-browser` option mentioned in section 7.3.

### references/usage.md

# yt-dlp Comprehensive Usage Guide

**Date:** December 17, 2025
**Author:** Technical Documentation
**Version:** 1.0.0

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Installation](#2-installation)
3. [Basic Usage](#3-basic-usage)
4. [Format Selection](#4-format-selection)
   - [Listing Formats](#41-listing-formats)
   - [Selecting Specific Quality](#42-selecting-specific-quality)
   - [Merging Video and Audio](#43-merging-video-and-audio)
5. [Audio Extraction](#5-audio-extraction)
6. [Playlists and Channels](#6-playlists-and-channels)
7. [Advanced Features](#7-advanced-features)
   - [Subtitles](#71-subtitles)
   - [Thumbnails and Metadata](#72-thumbnails-and-metadata)
   - [Authentication (Cookies)](#73-authentication-cookies)
   - [Output Templates](#74-output-templates)
8. [Configuration File](#8-configuration-file)
9. [Troubleshooting](#9-troubleshooting)

---

## 1. Introduction

`yt-dlp` is a command-line media downloader based on the now-inactive project `youtube-dlc`. It is currently the most active and feature-rich fork of `youtube-dl`, supporting thousands of sites beyond just YouTube, including Twitch, Vimeo, SoundCloud, and many others.

Key features include:
- **Speed**: Optimized download speeds.
- **SponsorBlock**: Integration to skip sponsored segments.
- **Format Control**: precise control over resolution, codecs, and containers.
- **Extensibility**: Active development and plugin support.

---

## 2. Installation

### General Installation (Python)

If you have Python installed, the recommended way to install `yt-dlp` is via pip:

```bash
pip install -U yt-dlp
```

### Binaries (Linux/macOS/Windows)

Standalone binaries are available if you do not wish to install Python dependencies.

**Linux:**
```bash
sudo curl -L https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp -o /usr/local/bin/yt-dlp
sudo chmod a+rx /usr/local/bin/yt-dlp
```

**macOS (via Homebrew):**
```bash
brew install yt-dlp
```

**Dependencies:**
For merging separate video and audio streams (essential for 1080p+ on YouTube), you **must** install `ffmpeg`.

---

## 3. Basic Usage

The simplest command downloads the best available quality for a single URL.

```bash
yt-dlp "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

**Note:** Always wrap URLs in quotes to prevent your shell from interpreting special characters (like `&` or `?`).

---

## 4. Format Selection

By default, `yt-dlp` attempts to download the best available video and audio and merge them. However, you often need specific resolutions or codecs.

### 4.1 Listing Formats

To see what formats are available for a video without downloading:

```bash
yt-dlp -F "URL"
```

This outputs a table with columns for **ID**, **EXT** (extension), **RESOLUTION**, **FPS**, **FILESIZE**, and **TBR** (bitrate).

### 4.2 Selecting Specific Quality

You can download a specific format by referring to its **ID code**:

```bash
yt-dlp -f 137 "URL"
```

To strictly download a specific resolution (e.g., best video no larger than 1080p):

```bash
yt-dlp -f "bv*[height<=1080]+ba/b[height<=1080]" "URL"
```

### 4.3 Merging Video and Audio

Modern streaming platforms separate high-quality video and audio streams. To get the best experience, you combine the best video (`bv`) and best audio (`ba`):

```bash
yt-dlp -f bv+ba --merge-output-format mp4 "URL"
```

*Note: This requires `ffmpeg` installed on your system.*

---

## 5. Audio Extraction

To download only the audio track and convert it to a common format (like MP3 or M4A).

**Extract to MP3:**
```bash
yt-dlp -x --audio-format mp3 --audio-quality 0 "URL"
```

- `-x`: Extract audio.
- `--audio-format`: Specify format (`mp3`, `aac`, `m4a`, `wav`, `opus`).
- `--audio-quality`: 0 is best, 9 is worst. Default is 5.

---

## 6. Playlists and Channels

`yt-dlp` handles playlists natively.

**Download entire playlist:**
```bash
yt-dlp "https://www.youtube.com/playlist?list=PL..."
```

**Download specific range (e.g., items 1, 2, 5, and 10 to 20):**
```bash
yt-dlp --playlist-items 1,2,5,10-20 "URL"
```

**Download only uploaded videos from a channel:**
```bash
yt-dlp "https://www.youtube.com/@ChannelName/videos"
```

---

## 7. Advanced Features

### 7.1 Subtitles

To list available subtitles:
```bash
yt-dlp --list-subs "URL"
```

To download English subtitles (auto-generated or manual) and embed them in the video:
```bash
yt-dlp --write-subs --sub-langs "en.*" --embed-subs "URL"
```
- `--write-auto-subs`: Include auto-generated captions if manual ones aren't available.

### 7.2 Thumbnails and Metadata

To write metadata to the video file and save the thumbnail to disk:
```bash
yt-dlp --add-metadata --write-thumbnail "URL"
```

To embed the thumbnail into the file (for music players, etc.):
```bash
yt-dlp --embed-thumbnail "URL"
```

### 7.3 Authentication (Cookies)

Some videos (age-restricted or premium) require login. The safest way is to import cookies from your browser.

```bash
yt-dlp --cookies-from-browser chrome "URL"
```
*Replace `chrome` with `firefox`, `brave`, `edge`, or `safari` as needed.*

### 7.4 Output Templates

Customize the filename of downloaded files.

```bash
yt-dlp -o "%(uploader)s - %(title)s [%(id)s].%(ext)s" "URL"
```

**Common placeholders:**
- `%(title)s`: Video title
- `%(uploader)s`: Channel name
- `%(upload_date)s`: Date (YYYYMMDD)
- `%(id)s`: Video ID

---

## 8. Configuration File

Instead of typing arguments every time, save them in a configuration file.

**Location:**
- **Linux/macOS:** `~/.config/yt-dlp/config`
- **Windows:** `%APPDATA%\yt-dlp\config.txt`

**Example Config:**
```text
# Always extract audio for music
--extract-audio
--audio-format mp3

# Save to Downloads folder
-o ~/Downloads/%(title)s.%(ext)s

# Embed metadata
--add-metadata
```

---

## 9. Troubleshooting

**"Unable to download webpage"**
- Ensure `yt-dlp` is up to date: `yt-dlp -U`
- Check your internet connection.

**"ffmpeg not found"**
- Install FFmpeg.
- On Ubuntu/Debian: `sudo apt install ffmpeg`
- On macOS: `brew install ffmpeg`

**"Sign in to confirm you’re not a bot"**
- Use the `--cookies-from-browser` option mentioned in section 7.3.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "1999azzar",
  "slug": "yt-dlp",
  "displayName": "Yt Dlp",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770940395975,
    "commit": "https://github.com/openclaw/skills/commit/7980ba9a3f63117ba0f828d4a4dbebfbe912ae2e"
  },
  "history": []
}
```

### scripts/download.sh

```shell
#!/usr/bin/env bash
set -e

# yt-dlp wrapper script
# Usage: ./download <url> [options]

# Path to local venv binary
BASE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_ROOT="$(dirname "$BASE_DIR")"
YT_DLP="$SKILL_ROOT/.venv/bin/yt-dlp"

# Check if yt-dlp is installed locally, if not, try system or fail
if [ ! -f "$YT_DLP" ]; then
    if command -v yt-dlp &> /dev/null; then
        YT_DLP="yt-dlp"
    else
        echo "Error: yt-dlp is not installed. Run 'scripts/setup' first."
        exit 1
    fi
fi

# Default options (can be overridden by arguments, but applied first)
# - Best video + best audio merged (if not overridden by -f)
# - Embed metadata, thumbnail, subs
# - Output template: Title [ID].ext
# Note: We append user args ($@) at the end so they can override defaults if needed
# OR we simply pass common flags if the user didn't specify format.

# Simple logic: If user provides NO arguments, show help.
if [ -z "$1" ]; then
    "$YT_DLP" --help
    exit 0
fi

# Run yt-dlp with standard "archival" defaults unless specific flags are likely present
# For flexibility, we just prepend some useful defaults for metadata.
# We DO NOT enforce format here because the user might want -F or specific audio.

# Defaults for metadata embedding
DEFAULTS="--embed-metadata --embed-thumbnail --embed-subs --sub-langs all --merge-output-format mp4"

# If the user supplied format flags, don't force merge format blindly if it conflicts (though yt-dlp handles it well)
# We just run it. The user has full CLI power.
"$YT_DLP" $DEFAULTS "$@"
```

