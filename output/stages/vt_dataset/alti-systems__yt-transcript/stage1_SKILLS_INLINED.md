# YouTube Transcript Extraction

Extract high-quality transcripts from YouTube videos using multiple methods.

## Commands

```bash
# Extract transcript from YouTube URL or video ID
/root/clawd/yt-transcript https://youtu.be/VIDEO_ID
/root/clawd/yt-transcript VIDEO_ID
```

## Features

- **Dual fallback system**: Tries Supadata API first, falls back to yt-dlp
- **Auto-generated transcripts**: Works even if no manual captions exist
- **Clean output**: Returns plain text transcript ready for analysis
- **Fast**: API method completes in seconds

## Use Cases

- Summarize long videos without watching
- Extract key quotes and insights
- Content research and analysis
- Create written summaries for videos
- Extract educational content

## Technical Details

- **Primary**: Supadata API (fast, clean formatting)
- **Fallback**: yt-dlp CLI tool (comprehensive, handles edge cases)
- **Output**: Plain text transcript with timestamps removed
- **API key**: Stored in `.env` as `SUPADATA_API_KEY`

## Example Workflow

Rob sends YouTube link → Alto pulls transcript → summarizes key points → Rob decides if worth watching

Saves 10-30 minutes per video!

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "alti-systems",
  "slug": "yt-transcript",
  "displayName": "YouTube Transcript Extractor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770623629878,
    "commit": "https://github.com/openclaw/skills/commit/fa2382fad5bd40060b7c5c32ffdae22fc8d07cc0"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "youtube",
  "version": "1.0.0",
  "description": "",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [],
  "author": "",
  "license": "ISC",
  "dependencies": {
    "youtube-captions-scraper": "^2.0.3",
    "youtube-transcript": "^1.2.1",
    "youtubei.js": "^16.0.1"
  }
}
```

### scripts/transcript.js

```javascript
#!/usr/bin/env node
const { getSubtitles } = require('youtube-captions-scraper');

const url = process.argv[2];
const lang = process.argv[3] || 'en';

if (!url) {
  console.error('Usage: transcript.js <youtube-url-or-id> [language]');
  process.exit(1);
}

// Extract video ID from URL or use as-is
const videoId = url.includes('youtube.com') || url.includes('youtu.be')
  ? url.match(/(?:v=|youtu\.be\/)([a-zA-Z0-9_-]{11})/)?.[1]
  : url;

if (!videoId) {
  console.error('Could not extract video ID from URL');
  process.exit(1);
}

getSubtitles({ videoID: videoId, lang: lang })
  .then(captions => {
    if (!captions || captions.length === 0) {
      console.error('No captions available for this video');
      process.exit(1);
    }
    
    captions.forEach(item => {
      const startSec = parseFloat(item.start);
      const mins = Math.floor(startSec / 60);
      const secs = Math.floor(startSec % 60);
      const timestamp = `[${mins}:${secs.toString().padStart(2, '0')}]`;
      console.log(`${timestamp} ${item.text}`);
    });
  })
  .catch(err => {
    console.error('Error fetching transcript:', err.message);
    process.exit(1);
  });
```

### scripts/transcript.mjs

```
#!/usr/bin/env node
import { Innertube } from 'youtubei.js';

const url = process.argv[2];
if (!url) {
  console.error('Usage: transcript.mjs <youtube-url-or-id>');
  process.exit(1);
}

// Extract video ID from URL or use as-is
const videoId = url.includes('youtube.com') || url.includes('youtu.be')
  ? url.match(/(?:v=|youtu\.be\/)([a-zA-Z0-9_-]{11})/)?.[1]
  : url;

if (!videoId) {
  console.error('Could not extract video ID from URL');
  process.exit(1);
}

async function getTranscript() {
  try {
    const yt = await Innertube.create();
    const info = await yt.getInfo(videoId);
    
    // Get video title
    console.log('TITLE:', info.basic_info.title);
    console.log('AUTHOR:', info.basic_info.author);
    console.log('DURATION:', Math.floor(info.basic_info.duration / 60) + ':' + (info.basic_info.duration % 60).toString().padStart(2, '0'));
    console.log('---');
    
    // Get transcript
    const transcriptInfo = await info.getTranscript();
    if (!transcriptInfo?.transcript?.content?.body?.initial_segments) {
      console.error('No transcript available for this video');
      process.exit(1);
    }
    
    const segments = transcriptInfo.transcript.content.body.initial_segments;
    segments.forEach(seg => {
      if (seg.snippet?.text) {
        const startMs = parseInt(seg.start_ms) || 0;
        const mins = Math.floor(startMs / 60000);
        const secs = Math.floor((startMs % 60000) / 1000);
        const timestamp = `[${mins}:${secs.toString().padStart(2, '0')}]`;
        console.log(`${timestamp} ${seg.snippet.text}`);
      }
    });
  } catch (err) {
    console.error('Error:', err.message);
    process.exit(1);
  }
}

getTranscript();
```

### scripts/yt-transcript.sh

```shell
#!/bin/bash
# Fetch YouTube transcript using direct API call

VIDEO_URL="$1"
LANG="${2:-en}"

if [ -z "$VIDEO_URL" ]; then
  echo "Usage: yt-transcript.sh <youtube-url-or-id> [language]" >&2
  exit 1
fi

# Extract video ID
if [[ "$VIDEO_URL" =~ (v=|youtu\.be/)([a-zA-Z0-9_-]{11}) ]]; then
  VIDEO_ID="${BASH_REMATCH[2]}"
else
  VIDEO_ID="$VIDEO_URL"
fi

# Fetch video page and extract caption track URL
PAGE=$(curl -s "https://www.youtube.com/watch?v=$VIDEO_ID")

# Extract caption track URL from the page
CAPTION_URL=$(echo "$PAGE" | grep -oP '"captionTracks":\[{"baseUrl":"[^"]+' | head -1 | sed 's/.*baseUrl":"//;s/\\u0026/\&/g')

if [ -z "$CAPTION_URL" ]; then
  echo "No captions found for video: $VIDEO_ID" >&2
  exit 1
fi

# Fetch the transcript XML
TRANSCRIPT=$(curl -s "$CAPTION_URL")

# Parse XML and output with timestamps
echo "$TRANSCRIPT" | grep -oP '<text start="[^"]*" dur="[^"]*">[^<]*</text>' | while read -r line; do
  START=$(echo "$line" | grep -oP 'start="[^"]*"' | grep -oP '[0-9.]+')
  TEXT=$(echo "$line" | sed 's/<[^>]*>//g' | sed 's/&amp;/\&/g;s/&lt;/</g;s/&gt;/>/g;s/&#39;/'"'"'/g;s/&quot;/"/g')
  
  MINS=$(echo "$START" | awk '{printf "%d", $1/60}')
  SECS=$(echo "$START" | awk '{printf "%02d", int($1)%60}')
  
  echo "[$MINS:$SECS] $TEXT"
done
```

