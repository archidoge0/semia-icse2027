---
name: gemini-reader
description: Understand local non-text files (PDF, video, audio) using Gemini API. Use when the user asks to read, summarize, or analyze a PDF document, video file (mp4/mov/webm), or audio file (mp3/wav/m4a/ogg), including audio transcription. NOT for images — the main model already has vision capabilities, prefer using it directly for image understanding.
metadata:
  {
    "openclaw":
      {
        "emoji": "📄",
        "requires": { "env": ["GEMINI_API_KEY"], "pip": ["google-genai"] },
      },
  }
---

# Gemini Reader

Analyze local PDF, video, and audio files via Gemini API (Python SDK `google-genai`).

## Prerequisites

- `google-genai` Python package installed (`pip install google-genai`)
- `GEMINI_API_KEY` environment variable set
- Supported: PDF, video (mp4/webm/mov/avi/mkv), audio (mp3/wav/m4a/ogg)

## Usage

```bash
python3 scripts/gemini_read.py <file> "<prompt>" [--model MODEL] [--output PATH]
```

### Examples

```bash
# Summarize a PDF
python3 scripts/gemini_read.py paper.pdf "用中文总结这篇论文的主要内容"

# Analyze a video
python3 scripts/gemini_read.py lecture.mp4 "列出这个视频的关键要点"

# Transcribe audio
python3 scripts/gemini_read.py recording.m4a "转录这段音频的内容"

# Save output to file
python3 scripts/gemini_read.py report.pdf "提取所有数据表格" --output tables.txt
```

### Model selection

| Alias | Full name | Best for |
|-------|-----------|----------|
| `3-flash` (default) | gemini-3-flash-preview | Fast, cheap, everyday use |
| `2.5-flash` | gemini-2.5-flash | Stable, good balance |
| `2.5-pro` | gemini-2.5-pro | Deep analysis, long docs |
| `3-pro` | gemini-3-pro-preview | Advanced reasoning |
| `3.1-pro` | gemini-3.1-pro-preview | Latest pro capabilities |

Use alias with `-m`: `gemini_read.py file.pdf "prompt" -m 2.5-pro`

## Notes

- All files go through File Upload API (upload → generate → cleanup), unified flow regardless of size
- For files on remote nodes (e.g. Mac), transfer to VM first using Tailscale or scp
- The script auto-detects MIME type from file extension
- API calls are direct — no sandbox restrictions, no CLI overhead
- Requires `GEMINI_API_KEY` env var or `google-genai` configured auth

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shigo-45",
  "slug": "gemini-reader",
  "displayName": "Gemini Reader",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771957293648,
    "commit": "https://github.com/openclaw/skills/commit/91bc0f650743c7ba2cec0cb4e1558d63a90687f1"
  },
  "history": []
}
```

### scripts/gemini_read.py

```python
#!/usr/bin/env python3
"""Read PDF, video, and audio files using Gemini API.

Usage:
    gemini_read.py <file> <prompt> [--model MODEL] [--output PATH]

Examples:
    gemini_read.py paper.pdf "用中文总结这篇论文"
    gemini_read.py lecture.mp4 "列出这个视频的关键要点" -m 3-pro
    gemini_read.py recording.m4a "转录这段音频" --output transcript.txt
"""
import argparse, os, sys, mimetypes, time

MIME_MAP = {
    ".pdf": "application/pdf",
    ".mp4": "video/mp4", ".webm": "video/webm",
    ".mov": "video/quicktime", ".avi": "video/x-msvideo",
    ".mkv": "video/x-matroska",
    ".mp3": "audio/mpeg", ".wav": "audio/wav",
    ".m4a": "audio/mp4", ".ogg": "audio/ogg",
}

# Short aliases → full model names
MODEL_ALIASES = {
    "3-flash":   "gemini-3-flash-preview",
    "3-pro":     "gemini-3-pro-preview",
    "3.1-pro":   "gemini-3.1-pro-preview",
    "2.5-flash": "gemini-2.5-flash",
    "2.5-pro":   "gemini-2.5-pro",
}

def resolve_model(name: str) -> str:
    return MODEL_ALIASES.get(name, name)

def detect_mime(path: str) -> str:
    ext = os.path.splitext(path)[1].lower()
    if ext in MIME_MAP:
        return MIME_MAP[ext]
    guess, _ = mimetypes.guess_type(path)
    return guess or "application/octet-stream"

def main():
    aliases = ", ".join(f"{k}" for k in MODEL_ALIASES)
    parser = argparse.ArgumentParser(description="Read files with Gemini API")
    parser.add_argument("file", help="Path to file (PDF, image, video, audio)")
    parser.add_argument("prompt", help="Question or instruction about the file")
    parser.add_argument("--model", "-m", default="3-flash",
                        help=f"Model alias or full name (default: 3-flash). Aliases: {aliases}")
    parser.add_argument("--output", "-o", default=None, help="Save output to file")
    args = parser.parse_args()

    src = os.path.abspath(args.file)
    if not os.path.exists(src):
        print(f"Error: file not found: {src}", file=sys.stderr)
        sys.exit(1)

    mime = detect_mime(src)
    size_mb = os.path.getsize(src) / (1024 * 1024)
    model = resolve_model(args.model)
    print(f"File: {os.path.basename(src)} ({size_mb:.1f} MB, {mime})", file=sys.stderr)
    print(f"Model: {model}", file=sys.stderr)

    # Strip quotes from API key if present (common in .env files)
    key = os.environ.get("GEMINI_API_KEY", "")
    if key.startswith('"') and key.endswith('"'):
        os.environ["GEMINI_API_KEY"] = key.strip('"')

    from google import genai

    client = genai.Client()

    # Upload file
    print("Uploading...", file=sys.stderr, end=" ", flush=True)
    uploaded = client.files.upload(file=src, config={"mime_type": mime})
    print(f"done ({uploaded.name})", file=sys.stderr)

    # For video/audio, wait for processing
    if mime.startswith(("video/", "audio/")):
        print("Processing media...", file=sys.stderr, end=" ", flush=True)
        while uploaded.state.name == "PROCESSING":
            time.sleep(2)
            uploaded = client.files.get(name=uploaded.name)
        if uploaded.state.name == "FAILED":
            print(f"\nError: file processing failed", file=sys.stderr)
            sys.exit(1)
        print("done", file=sys.stderr)

    # Generate content
    print("Generating...", file=sys.stderr, flush=True)
    response = client.models.generate_content(
        model=model,
        contents=[uploaded, args.prompt],
    )

    output = response.text.strip() if response.text else "(no response)"

    if args.output:
        with open(args.output, "w") as f:
            f.write(output)
        print(f"Saved to {args.output}", file=sys.stderr)
    else:
        print(output)

    # Cleanup
    try:
        client.files.delete(name=uploaded.name)
    except Exception:
        pass

if __name__ == "__main__":
    main()
```

