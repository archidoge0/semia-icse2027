---
name: gettr-transcribe
description: Download audio from a GETTR post or streaming page and transcribe it locally with MLX Whisper on Apple Silicon (with timestamps via VTT). Use when given a GETTR URL and asked to produce a transcript. Summarization is handled by the caller.
homepage: https://gettr.com
metadata:
  {
    "clawdbot":
      {
        "emoji": "📺",
        "requires": { "bins": ["mlx_whisper", "ffmpeg"] },
        "install":
          [
            {
              "id": "mlx-whisper",
              "kind": "pip",
              "package": "mlx-whisper",
              "bins": ["mlx_whisper"],
              "label": "Install mlx-whisper (pip)",
            },
            {
              "id": "ffmpeg",
              "kind": "brew",
              "formula": "ffmpeg",
              "bins": ["ffmpeg"],
              "label": "Install ffmpeg (brew)",
            },
          ],
      },
  }
---

# Gettr Transcribe (MLX Whisper)

## Quick start

```bash
# 1. Parse the slug from the URL (just read it — no script needed)
#    https://gettr.com/post/p1abc2def  → slug = p1abc2def
#    https://gettr.com/streaming/p3xyz → slug = p3xyz

# 2. Get the audio/video URL via browser automation (see Step 1 below)
#    For /streaming/ URLs: extract the .m4a audio URL
#    For /post/ URLs: extract the og:video .m3u8 URL

# 3. Run download + transcription pipeline
bash scripts/run_pipeline.sh "<AUDIO_OR_VIDEO_URL>" "<SLUG>"
```

To explicitly set the transcription language (recommended for non-English content):

```bash
bash scripts/run_pipeline.sh --language zh "<AUDIO_OR_VIDEO_URL>" "<SLUG>"
```

Common language codes: `zh` (Chinese), `en` (English), `ja` (Japanese), `ko` (Korean), `es` (Spanish), `fr` (French), `de` (German), `ru` (Russian).

This outputs:

- `./out/gettr-transcribe/<slug>/audio.wav`
- `./out/gettr-transcribe/<slug>/audio.vtt`

Summarization is handled separately by the caller (see your prompt for summarization instructions).

---

## Workflow (GETTR URL → transcript)

### Inputs to confirm

Ask for:

- GETTR post URL
- Language (optional): if the video is non-English and auto-detection fails, ask for the language code (e.g., `zh` for Chinese)

Notes:

- This skill does **not** handle authentication-gated GETTR posts.
- This skill does **not** translate; outputs stay in the video's original language.
- If transcription quality is poor or mixed with English, re-run with explicit `--language` flag.

### Prereqs (local)

- `mlx_whisper` installed and on PATH
- `ffmpeg` installed (recommended: `brew install ffmpeg`)

### Step 0 — Parse the slug and pick an output directory

Parse the slug directly from the GETTR URL — just read the last path segment, no script needed:

- `https://gettr.com/post/p1abc2def` → slug = `p1abc2def`
- `https://gettr.com/streaming/p3xyz789` → slug = `p3xyz789`

Output directory: `./out/gettr-transcribe/<slug>/`

Directory structure:

- `./out/gettr-transcribe/<slug>/audio.wav`
- `./out/gettr-transcribe/<slug>/audio.vtt`

### Step 1 — Get the audio/video URL via browser automation

Use browser automation to navigate to the GETTR URL and extract the media URL from the rendered DOM.

#### For `/streaming/` URLs (primary path)

Streaming pages provide a direct `.m4a` audio download. Extract it by deriving from the `og:video` meta tag:

1. Navigate to the GETTR streaming URL and wait for the page to fully load (JavaScript must execute)
2. Extract the audio URL via JavaScript:
   ```javascript
   const ogVideo = document.querySelector('meta[property="og:video"]')?.getAttribute("content");
   // Replace .m3u8 with /audio.m4a to get the direct audio download URL
   const audioUrl = ogVideo.replace(".m3u8", "/audio.m4a");
   ```
3. Use the `.m4a` URL for the pipeline in Step 2

The `.m4a` URL is a direct file download (no HLS), so it downloads faster and more reliably than the `.m3u8` stream.

#### For `/post/` URLs (fallback path)

Post pages do not have a "Download Audio" button. Extract the `og:video` URL from the rendered DOM:

1. Navigate to the GETTR post URL and wait for the page to fully load
2. Extract the video URL via JavaScript:
   ```javascript
   document.querySelector('meta[property="og:video"]')?.getAttribute("content");
   ```
3. Use the `.m3u8` URL directly for the pipeline in Step 2

If browser automation is not available or fails, see `references/troubleshooting.md` for how to guide the user to manually extract the URL from their browser.

### Step 2 — Run the pipeline (download + transcribe)

Feed the extracted URL and slug into the pipeline:

```bash
bash scripts/run_pipeline.sh "<AUDIO_OR_VIDEO_URL>" "<SLUG>"
```

To explicitly set the language (recommended when auto-detection fails):

```bash
bash scripts/run_pipeline.sh --language zh "<AUDIO_OR_VIDEO_URL>" "<SLUG>"
```

The pipeline does two things:

1. Downloads audio as 16kHz mono WAV via ffmpeg (handles both `.m4a` and `.m3u8` inputs)
2. Transcribes with MLX Whisper, outputting VTT with timestamps

#### If the pipeline fails with HTTP 412 (stale signed URL)

This error occurs with `/streaming/` URLs when the signed URL has expired. Re-run browser automation to get a fresh URL, then retry the pipeline.

If browser automation is not available or fails, see `references/troubleshooting.md` for how to guide the user to manually extract the fresh URL from their browser.

Notes:

- By default, language is auto-detected. For non-English content where detection fails, use `--language`.
- If too slow or memory-heavy, try smaller models: `mlx-community/whisper-medium` or `mlx-community/whisper-small`.
- If quality is poor, try the full model: `mlx-community/whisper-large-v3` (slower but more accurate).
- If `--word-timestamps` causes issues, the pipeline retries automatically without it.

## Bundled scripts

- `scripts/run_pipeline.sh`: download + transcription pipeline (takes an audio/video URL and slug)
- `scripts/download_audio.sh`: download/extract audio from HLS (.m3u8) or direct (.m4a) URL to 16kHz mono WAV

### Error handling

- **No audio track**: The download script validates output and reports if the source has no audio.
- **HTTP 412 errors**: Occurs with `/streaming/` URLs when the signed URL has expired. Re-run browser automation to get a fresh URL (see Step 1); if that fails, see `references/troubleshooting.md`.

## Troubleshooting

See `references/troubleshooting.md` for detailed solutions to common issues including:

- HTTP 412 errors (stale signed URLs)
- Download errors
- Transcription quality issues

## [Additional Markdown]

### README.md

# Gettr Transcript

Download audio from a GETTR post or streaming page and transcribe it locally with MLX Whisper on Apple Silicon.

## What it does

- Extracts audio/video URL from GETTR pages via browser automation
- Downloads audio as 16kHz mono WAV (handles both direct `.m4a` and HLS `.m3u8`)
- Transcribes locally with MLX Whisper (no API keys required)
- Outputs VTT with timestamps for precise outline generation

## Quick start

```bash
# 1. Use browser automation to get the audio/video URL:
#    - /streaming/ URLs: derive .m4a from og:video (replace .m3u8 → /audio.m4a)
#    - /post/ URLs: extract og:video .m3u8 URL from rendered DOM
#    See SKILL.md Step 1 for details

# 2. Run download + transcription (slug is the last path segment of the URL)
bash scripts/run_pipeline.sh "<AUDIO_OR_VIDEO_URL>" "<SLUG>"
```

Outputs to `./out/gettr-transcribe/<slug>/`:

- `audio.wav` – extracted audio
- `audio.vtt` – timestamped transcript

## Prerequisites

- `mlx_whisper` (`pip install mlx-whisper`)
- `ffmpeg` (`brew install ffmpeg`)

## Features

- Direct `.m4a` audio download for streaming URLs (faster, more reliable)
- Falls back to HLS `.m3u8` for post URLs
- Transcribes in original language (auto-detected)
- Prevents hallucination propagation with `--condition_on_previous_text False`

## Note

This build was republished to refresh ClawHub scan-state sync.

### references/api_reference.md

# URL Patterns & Reference

## GETTR URL types

### `/streaming/` URLs

Streaming pages host live or recorded streams. The audio is available as a direct `.m4a` download.

- **`og:video` meta tag**: Contains an HLS URL like `https://stream.video.gettr.com/{playback_id}/low.m3u8`
- **Direct audio URL**: Derived by replacing `.m3u8` with `/audio.m4a`:
  `https://stream.video.gettr.com/{playback_id}/audio.m4a`
- The `.m4a` URL is preferred — it's a direct file download (faster, more reliable than HLS)

### `/post/` URLs

Post pages host native video uploads. No direct audio download is available.

- **`og:video` meta tag**: Contains an HLS URL like `https://media.gettr.com/{path}/out.m3u8`
- Use the `.m3u8` URL directly with ffmpeg (the pipeline handles HLS extraction)
- No `.m4a` equivalent exists for post URLs

## Output directory

`./out/gettr-transcribe/<slug>/`

The slug is the last path segment of the GETTR URL (e.g., `/post/p1abc2def` → `p1abc2def`).

## Output files

- `audio.wav` – 16kHz mono audio (optimized for Whisper)
- `audio.vtt` – timestamped transcript (VTT format)

### references/troubleshooting.md

# Troubleshooting (GETTR → ffmpeg → MLX Whisper)

## Prerequisites not found

### ffmpeg not found

Install on macOS:

```bash
brew install ffmpeg
```

### mlx_whisper not found

Install with pip:

```bash
pip install mlx-whisper
```

## Download errors

### "Failed to extract audio" / "Output file is empty"

The source URL may not contain an audio track, or the stream format is unsupported. Try:

- Verifying the URL plays in a browser or VLC.
- If it's an HLS stream, ensure ffmpeg was built with HLS support.

### ffmpeg download fails on HLS (.m3u8)

If the playlist uses redirects, test manually:

```bash
ffmpeg -hide_banner -loglevel warning -i "<m3u8>" -t 00:00:30 -vn -ac 1 -ar 16000 /tmp/test.wav
```

### HTTP 412 Precondition Failed

This error occurs with `/streaming/` URLs when the signed URL has expired. Re-run browser automation to get a fresh URL (see SKILL.md Step 1).

If browser automation is not available, guide the user to manually extract the fresh URL:

1. Open the GETTR page in their browser and wait for it to fully load
2. Open DevTools (F12) → Elements tab → search for `og:video`
3. Copy the `content` attribute value from the `og:video` meta tag
4. For `/streaming/` URLs: replace `.m3u8` with `/audio.m4a` to get the direct audio URL
5. Provide that URL to retry the pipeline

### "Download Audio" button not found

The native "Download Audio" button is only available on `/streaming/` pages. For `/post/` URLs, this is expected — use the `og:video` meta tag approach instead (see SKILL.md Step 1).

## Private/gated GETTR posts (auth)

This skill does **not** handle GETTR authentication.

If the page requires login or the post is private/gated:

- Ask the user for a direct `.m4a`, `.m3u8`, or MP4 URL, or
- Use a browser/manual approach to retrieve the media URL.

## Transcription issues

### Hallucinations / repeated phrases

Use `--condition_on_previous_text False` (included in the pipeline by default) to prevent errors from propagating.

### Poor transcription quality

- Try a larger model: `mlx-community/whisper-large-v3`
- Check audio clarity (background noise, multiple speakers)
- Ensure the audio is in a supported language

### word-timestamps not supported

Some MLX Whisper versions may not support `--word-timestamps`. The pipeline script automatically falls back if this flag fails.

### HuggingFace 401 / Repository Not Found

If you see `401 Client Error` or `Repository Not Found`:

- The model may require HuggingFace authentication: `huggingface-cli login`
- Check the model name is correct (e.g., `mlx-community/whisper-large-v3-turbo`)
- Some models may have been renamed or removed


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kevin37li",
  "slug": "gettr-transcribe",
  "displayName": "Gettr Transcribe",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771795452826,
    "commit": "https://github.com/openclaw/skills/commit/6d96b4b210927563f7a62787dfe79a166ea01c7f"
  },
  "history": []
}
```

### scripts/download_audio.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 2 ]]; then
  echo "Usage: download_audio.sh <m3u8_or_mp4_url> <out.wav>" >&2
  exit 2
fi

IN_URL="$1"
OUT_FILE="$2"

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "ffmpeg not found. Install with: brew install ffmpeg" >&2
  exit 127
fi

mkdir -p "$(dirname "$OUT_FILE")"

# Extract audio directly: 16kHz mono WAV (optimal for Whisper)
# -vn: no video
# -ac 1: mono
# -ar 16000: 16kHz sample rate
# -acodec pcm_s16le: 16-bit PCM (standard WAV)
# -hide_banner -loglevel warning: cleaner output
if ! ffmpeg -hide_banner -loglevel warning -y -i "$IN_URL" \
  -vn \
  -ac 1 \
  -ar 16000 \
  -acodec pcm_s16le \
  "$OUT_FILE" 2>&1; then
  echo "[error] Failed to extract audio from: $IN_URL" >&2
  echo "[hint] The URL may not contain audio, or the stream may be unavailable." >&2
  exit 1
fi

# Validate output file exists and has content
if [[ ! -s "$OUT_FILE" ]]; then
  echo "[error] Output file is empty: $OUT_FILE" >&2
  echo "[hint] The source may not contain audio tracks." >&2
  exit 1
fi

echo "$OUT_FILE"
```

### scripts/run_pipeline.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# GETTR Transcribe Pipeline
# Usage: run_pipeline.sh [--language <code>] <url> <slug> [output_base_dir]
#
# Runs download + transcription for a GETTR audio/video:
#   1. Download audio (16kHz mono WAV)
#   2. Transcribe with MLX Whisper (VTT output)
#
# The audio/video URL should be obtained via browser automation BEFORE
# calling this script (see SKILL.md Step 1). Accepts any ffmpeg-compatible
# input: direct .m4a files, HLS .m3u8 streams, or MP4 URLs.
#
# Output: <output_base_dir>/gettr-transcribe/<slug>/
#   - audio.wav
#   - audio.vtt
#
# The summary step is left to the LLM.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Parse optional --language flag
LANGUAGE=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    --language|-l)
      if [[ -n "${2:-}" ]]; then
        LANGUAGE="$2"
        shift 2
      else
        echo "[error] --language requires a language code (e.g., zh, en, ja)" >&2
        exit 2
      fi
      ;;
    -*)
      echo "[error] Unknown option: $1" >&2
      exit 2
      ;;
    *)
      break
      ;;
  esac
done

if [[ $# -lt 2 ]]; then
  echo "Usage: run_pipeline.sh [--language <code>] <url> <slug> [output_base_dir]" >&2
  echo "" >&2
  echo "Arguments:" >&2
  echo "  url              The audio/video URL (from browser automation)" >&2
  echo "  slug             The post slug (e.g., p1abc2def)" >&2
  echo "" >&2
  echo "Options:" >&2
  echo "  --language, -l   Language code for transcription (e.g., zh, en, ja, ko)" >&2
  echo "                   If not specified, language is auto-detected." >&2
  echo "  output_base_dir  Base directory for output (default: ./out)" >&2
  echo "" >&2
  echo "Common language codes:" >&2
  echo "  zh = Chinese, en = English, ja = Japanese, ko = Korean" >&2
  echo "  es = Spanish, fr = French, de = German, ru = Russian" >&2
  exit 2
fi

VIDEO_URL="$1"
SLUG="$2"
OUTPUT_BASE="${3:-./out}"

# Check prerequisites
for cmd in ffmpeg mlx_whisper; do
  if ! command -v "$cmd" >/dev/null 2>&1; then
    echo "[error] Required command not found: $cmd" >&2
    if [[ "$cmd" == "ffmpeg" ]]; then
      echo "[hint] Install with: brew install ffmpeg" >&2
    elif [[ "$cmd" == "mlx_whisper" ]]; then
      echo "[hint] Install with: pip install mlx-whisper" >&2
    fi
    exit 127
  fi
done

echo "[info] Video URL: $VIDEO_URL" >&2
echo "[info] Slug: $SLUG" >&2

# Set up output directory
OUT_DIR="$OUTPUT_BASE/gettr-transcribe/$SLUG"
mkdir -p "$OUT_DIR"

AUDIO_FILE="$OUT_DIR/audio.wav"
VTT_FILE="$OUT_DIR/audio.vtt"

echo "" >&2
echo "=== Step 1: Downloading audio ===" >&2

"$SCRIPT_DIR/download_audio.sh" "$VIDEO_URL" "$AUDIO_FILE" >&2 || {
  echo "[error] Failed to download audio" >&2
  exit 1
}

echo "[info] Audio saved: $AUDIO_FILE" >&2

echo "" >&2
echo "=== Step 2: Transcribing with MLX Whisper ===" >&2

# MLX Whisper transcription with optimized flags:
# -f vtt: VTT format for timestamps
# --condition-on-previous-text False: prevents hallucination propagation
# --word-timestamps True: more precise timing (if supported)
# --language: explicit language if provided (otherwise auto-detected)

# Build language flag if specified
LANG_FLAG=""
if [[ -n "$LANGUAGE" ]]; then
  LANG_FLAG="--language $LANGUAGE"
  echo "[info] Using explicit language: $LANGUAGE" >&2
else
  echo "[info] Language will be auto-detected" >&2
fi

mlx_whisper "$AUDIO_FILE" \
  -f vtt \
  -o "$OUT_DIR" \
  --model mlx-community/whisper-large-v3-turbo \
  --condition-on-previous-text False \
  --word-timestamps True \
  $LANG_FLAG \
  2>&1 || {
    echo "[warn] Retrying without extra flags..." >&2
    mlx_whisper "$AUDIO_FILE" \
      -f vtt \
      -o "$OUT_DIR" \
      --model mlx-community/whisper-large-v3-turbo \
      $LANG_FLAG
  }

echo "[info] Transcript saved: $VTT_FILE" >&2

echo "" >&2
echo "=== Pipeline complete ===" >&2
echo "[info] Output directory: $OUT_DIR" >&2
echo "" >&2

# Output the paths for programmatic use (stdout)
echo "$OUT_DIR"
echo "$AUDIO_FILE"
echo "$VTT_FILE"
```

