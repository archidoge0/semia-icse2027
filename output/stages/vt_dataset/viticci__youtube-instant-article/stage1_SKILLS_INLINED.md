---
name: youtube-instant-article
description: Transform YouTube videos into Telegraph Instant View articles with visual slides and timestamped summaries. Use this skill whenever a user shares a YouTube URL (youtube.com or youtu.be) and asks to summarize, explain, or process the video. This is the DEFAULT skill for all YouTube video requests - do NOT use the generic summarize tool for YouTube.
argument-hint: <youtube-url>
allowed-tools: Bash(summarize:*), Bash(curl:*), Bash(jq:*)
---

# YouTube Instant Article

Transform YouTube videos into Telegraph Instant View articles with visual slides and timestamped summaries.

## When to Use

**ALWAYS use this skill when:**
- User shares a YouTube URL (any youtube.com or youtu.be link)
- "Summarize this video"
- "What's this video about?"
- "Turn this into an article"
- "Give me the gist of this video"

**Only use generic `summarize` for:**
- Non-YouTube URLs (articles, websites, PDFs)
- Explicit "just give me the transcript" requests

## Quick Start

```bash
source /Users/viticci/clawd/.env && {baseDir}/scripts/generate.sh "$ARGUMENTS"
```

## Options

| Flag | Default | Description |
|------|---------|-------------|
| `--slides-max N` | 6 | Maximum slides to extract |
| `--debug` | off | Keep temp files for debugging |

## Environment Variables

Required environment variables are loaded from `/Users/viticci/clawd/.env`:
- `TELEGRAPH_TOKEN` - Telegraph API access token
- `OPENAI_API_KEY` - For GPT-5.2 summarization

## Output

Telegraph Instant View article with:
- 📺 Video link at top
- 🖼️ Slides interleaved with timestamped sections
- ⏱️ Key moments with timestamps
- 💬 Notable quotes as blockquotes
- ✨ Proper title from YouTube

## Architecture

```
YouTube URL
    │
    ├─► summarize --extract (get video title)
    │
    ├─► summarize --slides (extract key frames)
    │
    ├─► summarize --timestamps (GPT-5.2 summary)
    │
    ├─► catbox.moe (upload images)
    │
    └─► Telegraph API (create article)
```

## Key Features

### Image Hosting: catbox.moe
- No API key required
- No expiration
- Reliable CDN
- Direct URL embedding

### LLM: OpenAI GPT-5.2
- Fast (~4-5 seconds)
- High quality summaries
- Automatic timestamp extraction

### Layout: Interleaved Images
- Images distributed across timestamp sections
- Not grouped at top
- Each major section gets a relevant slide

## ⚠️ Important Notes

### Instant View Timing
Telegram needs **1-2 minutes** to generate Instant View for new pages. If the ⚡ button doesn't appear immediately, wait and try again.

### Script Requirements
- Uses **zsh** (not bash) for associative array support
- Requires: `summarize`, `jq`, `curl`
- Optional: `ffmpeg` (for local video processing)

### Always Use the Script
**NEVER manually create Telegraph content.** Always use `generate.sh`:
- Ensures proper h4 headers (required for Instant View)
- Distributes images correctly
- Extracts video title automatically

## Dependencies

- `summarize` v0.10.0+ (`brew install steipete/tap/summarize`)
- `jq` (`brew install jq`)
- `curl` (pre-installed on macOS)
- OpenAI API key with GPT-5.2 access

## Processing Time

| Video Length | Approx. Time |
|--------------|--------------|
| < 15 min | 20-30s |
| 15-30 min | 30-45s |
| 30+ min | 45-60s+ |

## Troubleshooting

### "Failed to get summary"
- Check `OPENAI_API_KEY` is set
- Verify API key has GPT-5.2 access
- Try with `--debug` flag

### No Instant View button
- Wait 1-2 minutes for Telegram to process
- Verify article has content (not empty)
- Check images loaded (visit Telegraph URL directly)

### Images not showing
- catbox.moe might be temporarily down
- Check upload succeeded in debug output
- Verify URLs are HTTPS

## [Additional Markdown]

### README.md

# YouTube Instant Article

![](https://cdn.macstories.net/friday-23-jan-2026-12-56-24-1769169413989.png)

Transform YouTube videos into beautiful Telegraph Instant View articles with embedded slides and timestamped summaries.

Best used with Clawdbot + Telegram for inline article opening.

## Features

- 🎬 **Automatic slide extraction** — Key frames from the video
- 📝 **AI-powered summaries** — GPT-5.2 generates concise, timestamped summaries
- 🖼️ **Interleaved layout** — Images paired with relevant timestamp sections
- ⚡ **Telegram Instant View** — One-tap readable articles in Telegram
- 🔗 **Reliable hosting** — Images on catbox.moe (no expiration)

## Example Output

```
📺 Watch video

[Image: Video thumbnail]

⏱️ 0:00 - Introduction and overview of the device
The reviewer introduces the new handheld gaming device...

[Image: Device closeup]

⏱️ 5:30 - Performance testing
Testing shows impressive results with modern games...

[Image: Gameplay footage]

⏱️ 12:00 - Final verdict
Overall recommendation and pricing discussion...
```

## Installation

### Prerequisites

```bash
# Install summarize CLI
brew install steipete/tap/summarize

# Install jq (JSON processor)
brew install jq
```

### Setup

1. **Get a Telegraph token:**
   ```bash
   ./scripts/setup.sh
   ```
   This creates a Telegraph account and outputs your access token.

2. **Set environment variables:**
   ```bash
   export TELEGRAPH_TOKEN="your_token_here"
   export OPENAI_API_KEY="your_openai_key"
   ```

3. **Configure summarize (optional):**
   ```bash
   mkdir -p ~/.summarize
   echo '{"model": "openai/gpt-5.2"}' > ~/.summarize/config.json
   ```

## Usage

### Basic

```bash
./scripts/generate.sh "https://www.youtube.com/watch?v=VIDEO_ID"
```

### With options

```bash
# Limit to 4 slides
./scripts/generate.sh "https://youtu.be/VIDEO_ID" --slides-max 4

# Debug mode (keeps temp files)
./scripts/generate.sh "https://youtu.be/VIDEO_ID" --debug
```

### Output

The script outputs the Telegraph article URL:
```
📹 Extracting slides...
📝 Getting summary...
📤 Uploading 4 slides...
🔨 Building article...
🌐 Publishing...

✅ Done!

https://telegra.ph/Article-Title-01-22
```

## How It Works

### Pipeline

1. **Extract video title** — Gets the actual YouTube title via summarize
2. **Extract slides** — Captures key frames at scene changes
3. **Generate summary** — GPT-5.2 creates timestamped summary
4. **Upload images** — Slides uploaded to catbox.moe
5. **Build article** — Constructs Telegraph-compatible JSON
6. **Publish** — Creates the Telegraph page via API

### Image Distribution

Images are distributed evenly across timestamp sections:
- 6 timestamps + 4 images → images at sections 1, 2, 4, 5
- Remaining timestamps get no image
- Any unused images added at the end

### Telegraph Format

The article uses this structure for Instant View compatibility:
- `<p>` — Video link, paragraphs
- `<h4>` — Timestamp headers (required for Instant View)
- `<figure><img>` — Embedded images
- `<blockquote>` — Notable quotes
- `<hr>` — Section dividers

## Configuration

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `TELEGRAPH_TOKEN` | Yes | Your Telegraph API access token |
| `OPENAI_API_KEY` | Yes | OpenAI API key for GPT-5.2 |
| `SLIDES_MAX` | No | Default max slides (default: 6) |

### Summarize Config

Create `~/.summarize/config.json`:
```json
{
  "model": "openai/gpt-5.2"
}
```

## Technical Details

### Why catbox.moe?

Previous versions used freeimage.host, which had issues:
- Images sometimes returned 404
- Inconsistent availability
- SSL certificate problems

catbox.moe provides:
- No API key required
- No expiration
- Reliable CDN
- Simple upload API

### Why GPT-5.2?

We tested multiple models:

| Model | Speed | Cost | Quality |
|-------|-------|------|---------|
| gpt-5.2 | 4.5s | $0.01 | ⭐ Best |
| gpt-4o-mini | 6s | $0.0007 | Good |
| gpt-4o | 4.7s | $0.012 | Good |
| gpt-5-nano | 42s | $0.002 | Slow |
| gemini-3-flash | timeout | — | ❌ |

GPT-5.2 offers the best balance of speed and quality.

### Why zsh?

The script uses zsh instead of bash because:
- macOS bash is v3.2 (no associative arrays)
- zsh is the default shell on modern macOS
- Better array handling for image distribution

### Instant View Requirements

Telegram's Instant View requires specific formatting:
- **h4 headers** — h3 doesn't trigger Instant View
- **Proper figure tags** — Images must be in `<figure><img></figure>`
- **Processing time** — Telegram needs 1-2 minutes to generate preview

## Troubleshooting

### Script fails immediately
```bash
# Check zsh is available
which zsh

# Make script executable
chmod +x scripts/generate.sh
```

### "Failed to get summary"
```bash
# Verify OpenAI key
echo $OPENAI_API_KEY

# Test summarize directly
summarize "https://youtu.be/VIDEO_ID" --length short --plain
```

### Images not appearing
```bash
# Test catbox upload
curl -s "https://catbox.moe/user/api.php" \
  -F "reqtype=fileupload" \
  -F "fileToUpload=@test.png"
```

### No Instant View button in Telegram
- Wait 1-2 minutes after sharing the link
- Visit the Telegraph URL directly to verify content
- Try sharing the link again

## License

MIT

## Credits

- [summarize](https://github.com/steipete/summarize) — CLI for video summarization
- [Telegraph API](https://telegra.ph/api) — Article hosting
- [catbox.moe](https://catbox.moe) — Image hosting


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "viticci",
  "slug": "youtube-instant-article",
  "displayName": "Youtube Instant Article",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769173161870,
    "commit": "https://github.com/clawdbot/skills/commit/d7f52f5d3ffd63e93288009519c01179073d5616"
  },
  "history": []
}
```

### instant-article.sh

```shell
#!/bin/bash
# Wrapper script - sources .env and runs generate.sh
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

# Source .env if it exists
[[ -f "$SCRIPT_DIR/.env" ]] && source "$SCRIPT_DIR/.env"
[[ -f "$HOME/clawd/.env" ]] && source "$HOME/clawd/.env"

exec "$SCRIPT_DIR/scripts/generate.sh" "$@"
```

### scripts/generate.sh

```shell
#!/bin/zsh
# YouTube Instant Article Generator
# Creates Telegraph Instant View articles with slides from YouTube videos

set -euo pipefail

# Check for required token
if [[ -z "${TELEGRAPH_TOKEN:-}" ]]; then
    echo "Error: TELEGRAPH_TOKEN environment variable is required." >&2
    exit 1
fi

# Configuration
SLIDES_MAX="${SLIDES_MAX:-6}"
SLIDES_DIR="/tmp/yt-instant-slides-$$"

# Parse arguments
URL=""
DEBUG=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --slides-max) SLIDES_MAX="$2"; shift 2 ;;
        --debug) DEBUG=true; shift ;;
        -h|--help)
            echo "Usage: $0 <youtube_url> [--slides-max N] [--debug]"
            exit 0
            ;;
        *) [[ -z "$URL" ]] && URL="$1"; shift ;;
    esac
done

[[ -z "$URL" ]] && { echo "Usage: $0 <youtube_url> [--slides-max N]"; exit 1; }

# Cleanup
cleanup() { [[ "$DEBUG" == "false" ]] && rm -rf "$SLIDES_DIR" 2>/dev/null || true; }
trap cleanup EXIT
mkdir -p "$SLIDES_DIR"

echo "📹 Extracting slides..." >&2

# Extract slides (background) and get summary
summarize "$URL" --slides --slides-max "$SLIDES_MAX" --slides-dir "$SLIDES_DIR" --extract-only --plain >/dev/null 2>&1 &
SLIDES_PID=$!

echo "📝 Getting summary..." >&2

# Get video title from extract debug output
VIDEO_TITLE=$(summarize "$URL" --extract-only --plain --debug 2>&1 | grep 'title=' | sed 's/.*title=//' | sed 's/ transcriptSource=.*//' | head -1)

SUMMARY=$(summarize "$URL" --length short --timestamps --plain --model openai/gpt-5.2 2>/dev/null) || {
    echo "Error: Failed to get summary" >&2
    exit 1
}

wait $SLIDES_PID 2>/dev/null || true

# Find slides (recursively) and sort
typeset -a SLIDE_FILES
SLIDE_FILES=()
while IFS= read -r f; do
    [[ -n "$f" ]] && SLIDE_FILES+=("$f")
done < <(find "$SLIDES_DIR" -type f \( -name "*.png" -o -name "*.jpg" \) 2>/dev/null | sort | head -"$SLIDES_MAX")

SLIDE_COUNT=${#SLIDE_FILES[@]}
echo "📤 Uploading $SLIDE_COUNT slides..." >&2

# Upload slides to catbox.moe
typeset -a IMG_URLS
IMG_URLS=()
for slide in "${SLIDE_FILES[@]}"; do
    url=$(curl -s "https://catbox.moe/user/api.php" -F "reqtype=fileupload" -F "fileToUpload=@$slide" 2>/dev/null)
    [[ "$url" == https://* ]] && IMG_URLS+=("$url")
done

echo "🔨 Building article..." >&2

# Helper: check if line is a timestamp line
is_timestamp_line() {
    echo "$1" | grep -qE '^\[?[0-9]+:[0-9]+|^[-*•] *\[?[0-9]+:[0-9]+'
}

# Use video title, fallback to "Video Summary"
TITLE="${VIDEO_TITLE:-Video Summary}"
# Truncate if too long
TITLE="${TITLE:0:200}"

# Build Telegraph content
CONTENT='[]'

# Video link
CONTENT=$(echo "$CONTENT" | jq --arg url "$URL" '. + [
    {"tag": "p", "children": ["📺 ", {"tag": "a", "attrs": {"href": $url}, "children": ["Watch video"]}]}
]')

# Count timestamp sections to distribute images evenly
typeset -a TS_LINES
TS_LINES=()
while IFS= read -r line; do
    if is_timestamp_line "$line"; then
        TS_LINES+=("$line")
    fi
done <<< "$SUMMARY"

TS_COUNT=${#TS_LINES[@]}
IMG_COUNT=${#IMG_URLS[@]}

# Calculate which timestamps get images (distribute evenly)
typeset -a IMG_AT_TS
IMG_AT_TS=()
if [[ $IMG_COUNT -gt 0 && $TS_COUNT -gt 0 ]]; then
    step=$((TS_COUNT / IMG_COUNT))
    [[ $step -lt 1 ]] && step=1
    img_idx=0
    for ((i=0; i<TS_COUNT && img_idx<IMG_COUNT; i+=step)); do
        IMG_AT_TS+=($i)
        img_idx=$((img_idx + 1))
    done
fi

# Process summary
ts_idx=0
img_assigned=0
while IFS= read -r line; do
    [[ -z "$line" ]] && continue
    
    # Timestamp line
    if is_timestamp_line "$line"; then
        # Check if this timestamp should have an image
        for idx in "${IMG_AT_TS[@]}"; do
            if [[ $idx -eq $ts_idx && $img_assigned -lt $IMG_COUNT ]]; then
                CONTENT=$(echo "$CONTENT" | jq --arg src "${IMG_URLS[$((img_assigned+1))]}" '. + [
                    {"tag": "figure", "children": [{"tag": "img", "attrs": {"src": $src}}]}
                ]')
                img_assigned=$((img_assigned + 1))
                break
            fi
        done
        
        # Clean up the timestamp line and add as h4
        clean_line=$(echo "$line" | sed 's/^[-•*] *//' | sed 's/^\[//' | sed 's/\] / - /')
        CONTENT=$(echo "$CONTENT" | jq --arg h "⏱️ $clean_line" '. + [{"tag": "h4", "children": [$h]}]')
        ts_idx=$((ts_idx + 1))
        
    # Headers
    elif [[ "$line" == "##"* ]]; then
        h=$(echo "$line" | sed 's/^#* *//')
        CONTENT=$(echo "$CONTENT" | jq --arg h "$h" '. + [{"tag": "h4", "children": [$h]}]')
        
    # Blockquotes
    elif [[ "$line" == \*\"* || "$line" == \*\'* ]]; then
        q=$(echo "$line" | sed 's/^\*"//' | sed 's/"\*$//' | sed "s/^\*'//" | sed "s/'\*$//")
        CONTENT=$(echo "$CONTENT" | jq --arg q "$q" '. + [{"tag": "blockquote", "children": [$q]}]')
        
    # Regular paragraphs (skip if it's the title)
    elif [[ "$line" != "$TITLE" ]]; then
        CONTENT=$(echo "$CONTENT" | jq --arg p "$line" '. + [{"tag": "p", "children": [$p]}]')
    fi
done <<< "$SUMMARY"

# Add any remaining images at the end
while [[ $img_assigned -lt $IMG_COUNT ]]; do
    CONTENT=$(echo "$CONTENT" | jq --arg src "${IMG_URLS[$((img_assigned+1))]}" '. + [
        {"tag": "figure", "children": [{"tag": "img", "attrs": {"src": $src}}]}
    ]')
    img_assigned=$((img_assigned + 1))
done

# Footer
CONTENT=$(echo "$CONTENT" | jq '. + [{"tag": "hr"}, {"tag": "p", "children": [{"tag": "em", "children": ["Generated with youtube-instant-article"]}]}]')

echo "🌐 Publishing..." >&2

RESPONSE=$(curl -s -X POST "https://api.telegra.ph/createPage" \
    -H "Content-Type: application/json" \
    -d "$(jq -n \
        --arg t "$TELEGRAPH_TOKEN" \
        --arg title "$TITLE" \
        --argjson c "$CONTENT" \
        '{access_token:$t, title:$title, author_name:"Navi ✨", content:$c}')")

if echo "$RESPONSE" | jq -e '.ok' >/dev/null 2>&1; then
    PAGE_URL=$(echo "$RESPONSE" | jq -r '.result.url')
    echo "" >&2
    echo "✅ Done!" >&2
    echo ""
    echo "$PAGE_URL"
else
    echo "Error: $(echo "$RESPONSE" | jq -r '.error // "Unknown error"')" >&2
    exit 1
fi
```

### scripts/setup.sh

```shell
#!/bin/bash
# Setup script for youtube-instant-article
# Creates a Telegraph account and outputs the token

set -euo pipefail

echo "🔧 YouTube Instant Article Setup"
echo "================================"
echo ""

# Check dependencies
echo "Checking dependencies..."

missing=()
command -v summarize &>/dev/null || missing+=("summarize (brew install steipete/tap/summarize)")
command -v jq &>/dev/null || missing+=("jq (brew install jq)")
command -v curl &>/dev/null || missing+=("curl")
command -v ffmpeg &>/dev/null || missing+=("ffmpeg (brew install ffmpeg)")

if [[ ${#missing[@]} -gt 0 ]]; then
    echo "❌ Missing dependencies:"
    for dep in "${missing[@]}"; do
        echo "   - $dep"
    done
    echo ""
    echo "Install them and run this script again."
    exit 1
fi

echo "✅ All dependencies installed"
echo ""

# Get user info for Telegraph account
read -p "Enter your name (for article author): " AUTHOR_NAME
[[ -z "$AUTHOR_NAME" ]] && AUTHOR_NAME="Anonymous"

read -p "Enter a short account name (e.g., 'mybot'): " SHORT_NAME
[[ -z "$SHORT_NAME" ]] && SHORT_NAME="instant-article"

echo ""
echo "Creating Telegraph account..."

# Create Telegraph account
RESPONSE=$(curl -s "https://api.telegra.ph/createAccount" \
    -d "short_name=$SHORT_NAME" \
    -d "author_name=$AUTHOR_NAME")

if echo "$RESPONSE" | jq -e '.ok' >/dev/null 2>&1; then
    TOKEN=$(echo "$RESPONSE" | jq -r '.result.access_token')
    AUTH_URL=$(echo "$RESPONSE" | jq -r '.result.auth_url')
    
    echo ""
    echo "✅ Telegraph account created!"
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "YOUR TELEGRAPH TOKEN (save this!):"
    echo ""
    echo "  $TOKEN"
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
    echo "Add this to your shell profile (~/.zshrc or ~/.bashrc):"
    echo ""
    echo "  export TELEGRAPH_TOKEN=\"$TOKEN\""
    echo ""
    echo "Or create a .env file in your project:"
    echo ""
    echo "  echo 'TELEGRAPH_TOKEN=$TOKEN' >> .env"
    echo ""
    echo "To manage your articles, visit:"
    echo "  $AUTH_URL"
    echo ""
else
    echo "❌ Failed to create account:"
    echo "$RESPONSE" | jq -r '.error // "Unknown error"'
    exit 1
fi
```

