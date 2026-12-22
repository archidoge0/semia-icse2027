---
name: video-understanding
description: >
  Analyze videos with Google Gemini multimodal AI. Download from any URL (Loom, YouTube, TikTok,
  Vimeo, Twitter/X, Instagram, 1000+ sites) and get transcripts, descriptions, and answers to
  questions. Use when asked to watch, analyze, summarize, or transcribe a video, or answer
  questions about video content. Triggers on video URLs or requests involving video understanding.
compatibility: "Requires yt-dlp, ffmpeg, and GEMINI_API_KEY environment variable. Python 3.10+ with uv."
metadata:
  openclaw:
    emoji: "🎬"
    requires:
      bins: ["yt-dlp", "ffmpeg"]
      env: ["GEMINI_API_KEY"]
    primaryEnv: "GEMINI_API_KEY"
    install:
      - id: "yt-dlp-brew"
        kind: "brew"
        formula: "yt-dlp"
        bins: ["yt-dlp"]
        label: "Install yt-dlp (brew)"
      - id: "ffmpeg-brew"
        kind: "brew"
        formula: "ffmpeg"
        bins: ["ffmpeg"]
        label: "Install ffmpeg (brew)"
---

# Video Understanding (Gemini)

Analyze videos using Google Gemini's multimodal video understanding. Supports 1000+ video sources via yt-dlp.

## Requirements

- `yt-dlp` — `brew install yt-dlp` / `pip install yt-dlp`
- `ffmpeg` — `brew install ffmpeg` (for merging video+audio streams)
- `GEMINI_API_KEY` environment variable

## Default Output

Returns structured JSON:
- **transcript** — Verbatim transcript with `[MM:SS]` timestamps
- **description** — Visual description (people, setting, UI, text on screen, flow)
- **summary** — 2-3 sentence summary
- **duration_seconds** — Estimated duration
- **speakers** — Identified speakers

## Usage

### Analyze a video (structured JSON output)

```bash
uv run {baseDir}/scripts/analyze_video.py "<video-url>"
```

### Ask a question (adds "answer" field)

```bash
uv run {baseDir}/scripts/analyze_video.py "<video-url>" -q "What product is shown?"
```

### Override prompt entirely

```bash
uv run {baseDir}/scripts/analyze_video.py "<video-url>" -p "Custom prompt" --raw
```

### Download only (no analysis)

```bash
uv run {baseDir}/scripts/analyze_video.py "<video-url>" --download-only -o video.mp4
```

## Options

| Flag | Description | Default |
|------|-------------|---------|
| `-q` / `--question` | Question to answer (added to default fields) | none |
| `-p` / `--prompt` | Override entire prompt (ignores -q) | structured JSON |
| `-m` / `--model` | Gemini model | gemini-2.5-flash |
| `-o` / `--output` | Save output to file | stdout |
| `--keep` | Keep downloaded video file | false |
| `--download-only` | Download only, skip analysis | false |
| `--max-size` | Max file size in MB | 500 |
| `--raw` | Raw text output instead of JSON | false |

## How It Works

1. **YouTube URLs** → Passed directly to Gemini (no download needed)
2. **All other URLs** → Downloaded via yt-dlp → uploaded to Gemini File API → poll until processed
3. Gemini analyzes video with structured prompt → returns JSON
4. Temp files and Gemini uploads cleaned up automatically

## Supported Sources

Any URL supported by [yt-dlp](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md): Loom, YouTube, TikTok, Vimeo, Twitter/X, Instagram, Dailymotion, Twitch, and 1000+ more.

## Tips

- Use `-q` for targeted questions on top of the full analysis
- YouTube is fastest (no download step)
- Large videos (10min+) work fine — Gemini File API supports up to 2GB (free) / 20GB (paid)
- The script auto-installs Python dependencies via `uv`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bill492",
  "slug": "video-understanding",
  "displayName": "Video Understanding",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771017037812,
    "commit": "https://github.com/openclaw/skills/commit/817db95701e7b2d8733c24eadedcf8308f1fe6fa"
  },
  "history": []
}
```

### scripts/analyze_video.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["google-genai>=1.0.0"]
# ///
"""Download a video and analyze it with Google Gemini."""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time

from google import genai
from google.genai import types

YOUTUBE_PATTERNS = [
    r"(?:https?://)?(?:www\.)?youtube\.com/watch\?v=",
    r"(?:https?://)?youtu\.be/",
    r"(?:https?://)?(?:www\.)?youtube\.com/shorts/",
]

DEFAULT_PROMPT = """Analyze this video and return a JSON object with the following fields:

1. "transcript": Full verbatim transcript of all spoken words, with timestamps in [MM:SS] format at natural paragraph breaks.
2. "description": Detailed description of the video including: what is shown visually, who appears on screen (describe them if unnamed), the setting/environment, any text/UI/graphics shown on screen, and the overall flow from start to finish.
3. "summary": A concise 2-3 sentence summary of what the video is about.
4. "duration_seconds": Estimated duration in seconds.
5. "speakers": List of speakers identified (by name if mentioned, otherwise descriptive labels like "male presenter").

Return ONLY valid JSON, no markdown fences."""

QUESTION_ADDENDUM = """

Additionally, answer the following question about the video:

6. "answer": {question}

Return ONLY valid JSON, no markdown fences."""


def is_youtube_url(url: str) -> bool:
    return any(re.search(p, url) for p in YOUTUBE_PATTERNS)


def download_video(url: str, output_path: str, max_size_mb: int = 500) -> str:
    """Download video using yt-dlp. Returns the actual output file path."""
    cmd = [
        "yt-dlp",
        "-f", "bestvideo+bestaudio/best",
        "--merge-output-format", "mp4",
        "--remux-video", "mp4",
        "--no-playlist",
        "--max-filesize", f"{max_size_mb}M",
        "-o", output_path,
        url,
    ]
    print(f"Downloading: {url}", file=sys.stderr)
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"yt-dlp stderr: {result.stderr}", file=sys.stderr)
        raise RuntimeError(f"yt-dlp failed (exit {result.returncode}): {result.stderr[:500]}")

    if not os.path.exists(output_path):
        base_dir = os.path.dirname(output_path)
        base_name = os.path.basename(output_path).replace(".%(ext)s", "")
        for f in os.listdir(base_dir):
            if f.startswith(base_name) and f.endswith(".mp4"):
                return os.path.join(base_dir, f)
        for f in os.listdir(base_dir):
            if f.endswith(".mp4"):
                return os.path.join(base_dir, f)
        raise RuntimeError(f"Downloaded file not found in {base_dir}")

    size_mb = os.path.getsize(output_path) / (1024 * 1024)
    print(f"Downloaded: {size_mb:.1f} MB", file=sys.stderr)
    return output_path


def upload_to_gemini(client: genai.Client, file_path: str) -> types.File:
    """Upload file to Gemini and wait for processing."""
    print("Uploading to Gemini...", file=sys.stderr)
    uploaded = client.files.upload(file=file_path)
    print(f"Uploaded: {uploaded.name} (state: {uploaded.state})", file=sys.stderr)

    while uploaded.state == "PROCESSING":
        time.sleep(3)
        uploaded = client.files.get(name=uploaded.name)
        print(f"  Processing... (state: {uploaded.state})", file=sys.stderr)

    if uploaded.state == "FAILED":
        raise RuntimeError(f"Gemini processing failed for {uploaded.name}")

    print(f"Ready: {uploaded.name}", file=sys.stderr)
    return uploaded


def build_prompt(question: str | None = None) -> str:
    """Build the analysis prompt, optionally with a custom question."""
    prompt = DEFAULT_PROMPT
    if question:
        prompt += QUESTION_ADDENDUM.format(question=question)
    return prompt


def analyze_with_file(
    client: genai.Client,
    gemini_file: types.File,
    prompt: str,
    model: str,
) -> str:
    """Analyze using an uploaded Gemini file."""
    print(f"Analyzing with {model}...", file=sys.stderr)
    response = client.models.generate_content(
        model=model,
        contents=[
            types.Content(
                parts=[
                    types.Part.from_uri(
                        file_uri=gemini_file.uri,
                        mime_type=gemini_file.mime_type,
                    ),
                    types.Part.from_text(text=prompt),
                ]
            )
        ],
    )
    return response.text


def analyze_youtube(
    client: genai.Client,
    url: str,
    prompt: str,
    model: str,
) -> str:
    """Analyze a YouTube video directly by URL (no download needed)."""
    print(f"Analyzing YouTube URL directly with {model}...", file=sys.stderr)
    response = client.models.generate_content(
        model=model,
        contents=[
            types.Content(
                parts=[
                    types.Part.from_uri(file_uri=url, mime_type="video/mp4"),
                    types.Part.from_text(text=prompt),
                ]
            )
        ],
    )
    return response.text


def format_output(raw_text: str) -> str:
    """Try to parse as JSON and pretty-print; fall back to raw text."""
    # Strip markdown fences if present
    cleaned = raw_text.strip()
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*\n?", "", cleaned)
        cleaned = re.sub(r"\n?```\s*$", "", cleaned)

    try:
        data = json.loads(cleaned)
        return json.dumps(data, indent=2, ensure_ascii=False)
    except json.JSONDecodeError:
        return raw_text


def main():
    parser = argparse.ArgumentParser(description="Download and analyze video with Gemini")
    parser.add_argument("url", help="Video URL (Loom, YouTube, etc.)")
    parser.add_argument("--question", "-q", help="Additional question to answer about the video")
    parser.add_argument("--prompt", "-p", help="Override the entire prompt (ignores --question)")
    parser.add_argument("--model", "-m", default="gemini-2.5-flash")
    parser.add_argument("--output", "-o", help="Save analysis to file (or mp4 with --download-only)")
    parser.add_argument("--keep", action="store_true", help="Keep downloaded video file")
    parser.add_argument("--download-only", action="store_true", help="Only download, skip analysis")
    parser.add_argument("--max-size", type=int, default=500, help="Max video size in MB")
    parser.add_argument("--raw", action="store_true", help="Output raw text instead of JSON")
    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key and not args.download_only:
        print("Error: GEMINI_API_KEY not set", file=sys.stderr)
        sys.exit(1)

    # Build prompt
    if args.prompt:
        prompt = args.prompt
    else:
        prompt = build_prompt(args.question)

    client = genai.Client(api_key=api_key) if api_key else None

    # YouTube shortcut: pass URL directly to Gemini
    if is_youtube_url(args.url) and not args.download_only:
        print("Detected YouTube URL — passing directly to Gemini (no download)", file=sys.stderr)
        result = analyze_youtube(client, args.url, prompt, args.model)
        output = result if args.raw else format_output(result)
        if args.output:
            with open(args.output, "w") as f:
                f.write(output)
            print(f"Analysis saved to: {args.output}", file=sys.stderr)
        else:
            print(output)
        return

    # Download for non-YouTube
    if args.download_only and args.output:
        video_path = args.output
    else:
        tmp_dir = tempfile.mkdtemp()
        video_path = os.path.join(tmp_dir, "video.%(ext)s")

    try:
        video_path = download_video(args.url, video_path, args.max_size)

        if args.download_only:
            print(f"Video saved to: {video_path}")
            return

        gemini_file = upload_to_gemini(client, video_path)

        try:
            result = analyze_with_file(client, gemini_file, prompt, args.model)
            output = result if args.raw else format_output(result)

            if args.output:
                with open(args.output, "w") as f:
                    f.write(output)
                print(f"Analysis saved to: {args.output}", file=sys.stderr)
            else:
                print(output)
        finally:
            try:
                client.files.delete(name=gemini_file.name)
                print(f"Cleaned up Gemini file: {gemini_file.name}", file=sys.stderr)
            except Exception as e:
                print(f"Warning: couldn't delete Gemini file: {e}", file=sys.stderr)
    finally:
        if not args.keep and not args.download_only and os.path.exists(video_path):
            os.unlink(video_path)
            print("Cleaned up local video file", file=sys.stderr)


if __name__ == "__main__":
    main()
```

