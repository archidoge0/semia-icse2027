---
name: video-analyzer
description: Download, transcribe, and analyze videos from YouTube, X/Twitter, and TikTok with local Whisper processing. Perfect for extracting TL;DRs, timestamps, and actionable insights.
homepage: https://github.com/minilozio/video-analyzer-skill
metadata:
  {
    "openclaw":
      {
        "emoji": "🎥",
        "requires": { "bins": ["uv", "yt-dlp", "ffmpeg", "whisper-cli"] },
        "install":
          [
            {
              "id": "uv-brew",
              "kind": "brew",
              "formula": "uv",
              "bins": ["uv"],
              "label": "Install uv (brew)",
            },
            {
              "id": "yt-dlp-brew",
              "kind": "brew",
              "formula": "yt-dlp",
              "bins": ["yt-dlp"],
              "label": "Install yt-dlp (brew)",
            },
            {
              "id": "ffmpeg-brew",
              "kind": "brew",
              "formula": "ffmpeg",
              "bins": ["ffmpeg"],
              "label": "Install ffmpeg (brew)",
            },
            {
              "id": "whisper-cpp-brew",
              "kind": "brew",
              "formula": "ggerganov/ggerganov/whisper-cpp",
              "bins": ["whisper-cli"],
              "label": "Install whisper-cpp (brew)",
            },
          ],
      },
  }
---

# Video Analyzer 🎥

A tool to download, transcribe, and analyze videos from any platform using a smart two-tier system (yt-dlp for fast subtitles, local whisper-cpp for robust fallback).

## How to Use

When the user asks you to summarize, transcribe, or download a video/audio from a URL, use the bundled python script:

```bash
uv run {baseDir}/scripts/analyze_video.py --action <ACTION> --url "<URL>" [--quality <normal|max>] [--lang <en|it|etc>]
```

### Supported Actions:
- `transcript`: Extracts the text with timestamps. **Use this when the user asks for a summary or transcript.**
- `download-video`: Downloads the video as MP4 to the Desktop.
- `download-audio`: Downloads the audio as M4A/MP3 to the Desktop.

### Analyzing a Video (IMPORTANT)

If the user asks for a **summary, analysis, or key moments**:
1. Run the script with `--action transcript`.
2. The script will output the path to a `.txt` file containing the timestamped transcript.
3. Read that file.
4. Output your response **EXACTLY** in this Markdown format:

```markdown
## 📝 TL;DR
[A punchy 3-sentence summary of the video's core message]

## ⏱️ Key Moments
- [MM:SS] [Brief description of what is discussed]
- [MM:SS] [Brief description of what is discussed]
- [MM:SS] [Brief description of what is discussed]
*(Extract 3 to 7 key moments depending on video length)*

## 💡 Actionable Insights
1. [Practical takeaway 1]
2. [Practical takeaway 2]
3. [Practical takeaway 3]

---
```

### Local Whisper Quality
If the script needs to fall back to Whisper (e.g., for X/Twitter videos), it uses `normal` by default:
- `normal`: Fast (~1 min for 30 min video) — **Default**
- `max`: Best quality (~5 min for 30 min video) — use `--quality max` when accuracy is critical

### Multilingual Support
All Whisper models are **multilingual by default**. The skill can transcribe videos in any language (Italian, Spanish, Japanese, etc.).

**IMPORTANT:** Always respond to the user in THEIR language, not the video's language. If the user speaks Italian but sends an English video, give them the summary in Italian. 

### Finding specific moments
The transcript includes **precise timestamps** like `[05:53] text...`. If the user asks "When do they talk about X?", grep the transcript and return the exact timestamp from the file.

## [Additional Markdown]

### README.md

<p align="center">
  <img src="assets/banner.svg" alt="Video Analyzer" width="600" />
</p>

<p align="center">
  <a href="https://clawhub.ai/skills/video-analyzer"><img src="https://img.shields.io/badge/ClawHub-Install-orange?style=flat-square&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHRleHQgeT0iMTgiIGZvbnQtc2l6ZT0iMTYiPvCfpp48L3RleHQ+PC9zdmc+" alt="ClawHub" /></a>
  <a href="https://github.com/minilozio/video-analyzer-skill/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue?style=flat-square" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/version-1.0.0-brightgreen?style=flat-square" alt="v1.0.0" />
  <img src="https://img.shields.io/badge/OpenClaw-compatible-red?style=flat-square" alt="OpenClaw" />
</p>

---

A powerful OpenClaw skill to download, transcribe, and analyze videos from YouTube, X/Twitter, TikTok, and more. 

It uses a smart two-tier architecture to get you the results as fast as possible, while keeping everything **100% free and private** by running models locally on your machine.

## ⚡ How it Works (Two-Tier Architecture)

1. **Level 1 (Fast Track):** If the video is on YouTube and has captions (manual or auto-generated), the skill uses `yt-dlp` to extract the subtitle text instantly. **Time to transcript: ~3 seconds.**
2. **Level 2 (Deep Fallback):** If it's a video on X/Twitter, TikTok, or a YouTube video without captions, the skill downloads the audio track and transcribes it locally using `whisper-cpp`. **Time to transcript: ~20 seconds** (for a 20-minute video on an M-series Mac).

Zero API keys needed. Zero cloud costs. 

## 🛠️ Features

- **Download:** Save any video as MP4 or extract the audio as MP3/M4A.
- **Transcribe:** Get accurate transcripts with **precise timestamps** (`[MM:SS] text`).
- **Analyze:** The agent automatically processes the transcript to give you a structured summary:
  - 📝 **TL;DR**
  - ⏱️ **Key Moments** (with timestamps)
  - 💡 **Actionable Insights**
- **Search:** Ask your agent "At what minute does he talk about X?" and it will pinpoint the exact timestamp.

## Install

### ClawHub (recommended)
```bash
clawhub install video-analyzer
```

### OpenClaw (manual)
```bash
cd ~/.openclaw/workspace/skills
git clone https://github.com/minilozio/video-analyzer-skill.git video-analyzer
```

## Dependencies

This skill relies on standard open-source tools. OpenClaw will attempt to install them automatically via Homebrew:
- `yt-dlp` (Universal media downloader)
- `ffmpeg` (Audio processing)
- `whisper-cpp` (Local transcription engine)
- `uv` (Fast python package manager)

## 🎛️ Quality Presets for Local Transcription

If the skill falls back to local Whisper transcription, it uses the multilingual `base` model by default. Two quality options:

- **Normal:** `--quality normal` — Fast (~1 min for 30 min video) - *Default*
- **Max:** `--quality max` — Best quality (~5 min for 30 min video)

Both models are **multilingual**. Send a video in Italian, Japanese, or Spanish — it just works.

*Models are automatically downloaded to `/opt/homebrew/share/whisper-cpp/` on first use.*

## 🗣️ Example Prompts

- *"Give me a summary and the key moments of this YouTube video: [link]"*
- *"Extract the audio from this X post and save it to my desktop: [link]"*
- *"Transcribe this TikTok using max quality settings: [link]"*
- *"In what minute of this podcast do they mention Solana? [link]"*

## License

MIT

---
*Built with 🦎 by [minilozio](https://github.com/minilozio)*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "minilozio",
  "slug": "video-analyzer-skill",
  "displayName": "Video Analyzer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771840663453,
    "commit": "https://github.com/openclaw/skills/commit/ef91425383cbed8289aa8409349112a0916c4f2b"
  },
  "history": []
}
```

### scripts/analyze_video.py

```python
#!/usr/bin/env python3
"""Video Analyzer for OpenClaw — download, transcribe, and analyze videos."""

import argparse
import subprocess
import sys
import hashlib
import re
from pathlib import Path

# --- Configuration ---
MODELS_DIR = Path("/opt/homebrew/share/whisper-cpp")
WHISPER_MODELS = {
    "normal": "ggml-base.bin",       # 142MB - multilingual, fast (~1 min for 30 min video)
    "max": "ggml-large-v3-turbo.bin" # 3GB - multilingual, best quality (~5 min for 30 min video)
}
WHISPER_BASE_URL = "https://huggingface.co/ggerganov/whisper.cpp/resolve/main/"

REQUIRED_BINS = ["yt-dlp", "ffmpeg", "whisper-cli"]


def check_dependencies():
    """Verify all required binaries are installed."""
    missing = []
    for bin_name in REQUIRED_BINS:
        result = subprocess.run(
            ["which", bin_name], capture_output=True, text=True
        )
        if result.returncode != 0:
            missing.append(bin_name)
    if missing:
        print(f"Error: Missing required tools: {', '.join(missing)}", file=sys.stderr)
        print("Install with: brew install " + " ".join(
            "ggerganov/ggerganov/whisper-cpp" if b == "whisper-cli" else b
            for b in missing
        ), file=sys.stderr)
        sys.exit(1)


def run_cmd(cmd, check=True):
    """Run a shell command and return stdout."""
    try:
        result = subprocess.run(cmd, shell=True, check=check, capture_output=True, text=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        if check:
            print(f"Error running: {cmd}", file=sys.stderr)
            print(e.stderr, file=sys.stderr)
            sys.exit(1)
        return ""


def quote_url(url):
    """Shell-safe quote for URLs."""
    # Replace single quotes to prevent shell injection
    return url.replace("'", "'\\''")


def download_model_if_needed(model_filename):
    """Download whisper model to Homebrew share dir if missing."""
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    model_path = MODELS_DIR / model_filename

    if not model_path.exists():
        print(f"Downloading Whisper model '{model_filename}' (this only happens once)...", file=sys.stderr)
        url = WHISPER_BASE_URL + model_filename
        run_cmd(f'curl -L "{url}" -o "{model_path}"')
    return str(model_path)


def parse_vtt_to_timestamped(vtt_path, txt_path):
    """Convert VTT subtitle file to [MM:SS] timestamped text."""
    with open(vtt_path, 'r', encoding='utf-8') as f:
        content = f.read()

    lines = []
    last_text = ""

    for block in content.split('\n\n'):
        block = block.strip()
        if not block or block.startswith('WEBVTT'):
            continue

        block_lines = block.split('\n')
        timestamp_line = None
        text_lines = []

        for line in block_lines:
            if '-->' in line:
                timestamp_line = line
            elif timestamp_line is not None:
                # Text line after timestamp
                cleaned = re.sub(r'<[^>]+>', '', line).strip()
                if cleaned and not cleaned.isdigit():
                    text_lines.append(cleaned)

        if timestamp_line and text_lines:
            text = ' '.join(text_lines)
            # Deduplicate (YouTube auto-subs repeat a lot)
            if text == last_text:
                continue
            last_text = text

            # Extract start time HH:MM:SS
            match = re.match(r'(\d{2}):(\d{2}):(\d{2})', timestamp_line)
            if match:
                hours, mins, secs = match.groups()
                timestamp = f"[{mins}:{secs}]" if hours == "00" else f"[{hours}:{mins}:{secs}]"
                lines.append(f"{timestamp} {text}")

    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))


def parse_srt_to_timestamped(srt_path, txt_path):
    """Convert SRT subtitle file to [MM:SS] timestamped text."""
    with open(srt_path, 'r', encoding='utf-8') as f:
        content = f.read()

    blocks = content.strip().split('\n\n')
    lines = []

    for block in blocks:
        block_lines = block.strip().split('\n')
        if len(block_lines) < 3:
            continue

        # Line 0: sequence number, Line 1: timestamp, Line 2+: text
        timestamp_line = block_lines[1]
        text = ' '.join(block_lines[2:]).strip()

        match = re.match(r'(\d{2}):(\d{2}):(\d{2})', timestamp_line)
        if match and text:
            hours, mins, secs = match.groups()
            timestamp = f"[{mins}:{secs}]" if hours == "00" else f"[{hours}:{mins}:{secs}]"
            lines.append(f"{timestamp} {text}")

    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))


def handle_transcript(url, quality, lang):
    """Two-tier transcript extraction."""
    safe_url = quote_url(url)
    url_hash = hashlib.md5(url.encode()).hexdigest()[:8]
    tmp_dir = Path(f"/tmp/video_analyzer_{url_hash}")
    tmp_dir.mkdir(parents=True, exist_ok=True)

    print(f"Analyzing: {url}", file=sys.stderr)

    # ---------------------------------------------------------
    # LEVEL 1: Fast Track (yt-dlp native subtitles)
    # ---------------------------------------------------------
    print("Level 1: Attempting to extract native subtitles...", file=sys.stderr)
    subs_out = tmp_dir / "subs"
    cmd_subs = f"yt-dlp --write-auto-subs --write-subs --sub-langs '{lang}' --skip-download -o '{subs_out}' '{safe_url}'"
    run_cmd(cmd_subs, check=False)

    vtt_files = list(tmp_dir.glob("*.vtt"))
    if vtt_files:
        print("Native subtitles found! Processing...", file=sys.stderr)
        txt_file = tmp_dir / "transcript.txt"
        parse_vtt_to_timestamped(vtt_files[0], txt_file)
        print(f"SUCCESS: Transcript saved to:\n{txt_file}")
        return

    # ---------------------------------------------------------
    # LEVEL 2: Deep Fallback (Whisper local)
    # ---------------------------------------------------------
    print("Level 1 failed (no subs found or unsupported platform).", file=sys.stderr)
    print("Level 2: Falling back to local Whisper transcription...", file=sys.stderr)

    audio_raw = tmp_dir / "audio"
    audio_wav = tmp_dir / "audio.wav"

    # 1. Download audio (let yt-dlp pick the best format)
    print("Downloading audio track...", file=sys.stderr)
    run_cmd(f"yt-dlp -f 'bestaudio[ext=m4a]/bestaudio/best' -o '{audio_raw}.%(ext)s' '{safe_url}'")

    # Find whatever file yt-dlp actually downloaded
    audio_files = [f for f in tmp_dir.glob("audio.*") if f.suffix != '.wav']
    if not audio_files:
        print("Error: Failed to download audio.", file=sys.stderr)
        sys.exit(1)
    audio_downloaded = audio_files[0]

    # 2. Convert to WAV 16kHz mono (required by whisper-cpp)
    print("Converting to 16kHz WAV...", file=sys.stderr)
    run_cmd(f"ffmpeg -i '{audio_downloaded}' -ar 16000 -ac 1 -c:a pcm_s16le '{audio_wav}' -y")

    # 3. Check/Download Model
    model_filename = WHISPER_MODELS.get(quality, WHISPER_MODELS["normal"])
    model_path = download_model_if_needed(model_filename)

    # 4. Transcribe → SRT for precise timestamps
    print(f"Transcribing using {model_filename}... (this may take a moment)", file=sys.stderr)
    srt_out = tmp_dir / "transcript"
    lang_flag = f"-l {lang}" if lang != 'en' else ""

    run_cmd(f"whisper-cli -m '{model_path}' -f '{audio_wav}' {lang_flag} --output-srt --output-file '{srt_out}'")

    srt_file = tmp_dir / "transcript.srt"
    final_txt = tmp_dir / "transcript.txt"

    if srt_file.exists():
        parse_srt_to_timestamped(srt_file, final_txt)
        print(f"SUCCESS: Transcript saved to:\n{final_txt}")
    else:
        print("Error: Transcription failed.", file=sys.stderr)
        sys.exit(1)


def handle_download(url, action):
    """Download video or audio to Desktop."""
    safe_url = quote_url(url)
    desktop = Path.home() / "Desktop"

    if action == "download-video":
        print("Downloading best video quality to Desktop...", file=sys.stderr)
        cmd = f"yt-dlp -f 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best' -o '{desktop}/%(title)s.%(ext)s' '{safe_url}'"
    else:
        print("Downloading best audio quality to Desktop...", file=sys.stderr)
        cmd = f"yt-dlp -f 'bestaudio[ext=m4a]/bestaudio/best' -o '{desktop}/%(title)s.%(ext)s' '{safe_url}'"

    out = run_cmd(cmd)

    # Extract destination path from yt-dlp output
    dest = ""
    for line in out.split('\n'):
        if "Destination:" in line:
            dest = line.split("Destination:")[1].strip()
        elif "has already been downloaded" in line:
            dest = line.split("[download]")[1].split("has already")[0].strip()

    print(f"SUCCESS: Downloaded to:\n{dest}")


if __name__ == "__main__":
    check_dependencies()

    parser = argparse.ArgumentParser(description="Video Analyzer for OpenClaw")
    parser.add_argument("--url", required=True, help="Video URL")
    parser.add_argument("--action", required=True, choices=["transcript", "download-video", "download-audio"])
    parser.add_argument("--quality", choices=["normal", "max"], default="normal",
                        help="Whisper model: normal (fast) or max (best quality)")
    parser.add_argument("--lang", default="en", help="Language code (e.g., 'en', 'it')")

    args = parser.parse_args()

    if args.action == "transcript":
        handle_transcript(args.url, args.quality, args.lang)
    else:
        handle_download(args.url, args.action)
```

