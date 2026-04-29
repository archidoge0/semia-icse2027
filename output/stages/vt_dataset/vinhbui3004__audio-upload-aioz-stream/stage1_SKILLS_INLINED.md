---
name: aioz-stream-audio-upload
description: Quick upload audio to AIOZ Stream API. Create audio objects with default or custom encoding configurations, upload the file, complete the upload, then return the audio link to the user.
metadata:
  openclaw:
    emoji: "🎵"
    requires:
      bins: 
        - curl
        - jq
        - md5sum
---

# AIOZ Stream Audio Upload

Upload audio to AIOZ Stream API quickly with API key authentication. The full upload flow requires 3 API calls: Create → Upload Part → Complete.

## When to use this skill

- User wants to upload or create an audio on AIOZ Stream
- User mentions "upload audio", "create audio", "aioz stream audio"
- User wants to get an HLS streaming link for their audio

## Authentication

This skill uses API key authentication. The user must provide:

- `stream-public-key`: their AIOZ Stream public key
- `stream-secret-key`: their AIOZ Stream secret key

Ask the user for these keys if not provided. They will be sent as HTTP headers on ALL API calls.

## Usage Options

When the user wants to upload audio, ask them to choose:

### Option 1: Default Upload (Quick)

Creates an audio object with minimal config — just a title. Then uploads the file.

Example user prompt:
> "Upload audio file /path/to/audio.mp3 with title My Podcast"

### Option 2: Custom Upload (Advanced)

Creates an audio object with full encoding configuration including quality presets, bitrate, sample rate, tags, metadata, etc. Then uploads the file.

Example user prompt:
> "Upload audio with custom config: title My Podcast, highest quality HLS, 320kbps, 48000Hz, tags podcast,tech"

## Full Upload Flow (3 Steps)

### Step 1: Create Audio Object

**Default:**

```bash
curl -s -X POST 'https://api-w3stream.attoaioz.cyou/api/videos/create' \
  -H 'stream-public-key: PUBLIC_KEY' \
  -H 'stream-secret-key: SECRET_KEY' \
  -H 'Content-Type: application/json' \
  -d '{
    "title": "AUDIO_TITLE",
    "type": "audio"
  }'
```

**Custom (with encoding config):**

```bash
curl -s -X POST 'https://api-w3stream.attoaioz.cyou/api/videos/create' \
  -H 'stream-public-key: PUBLIC_KEY' \
  -H 'stream-secret-key: SECRET_KEY' \
  -H 'Content-Type: application/json' \
  -d '{
    "title": "AUDIO_TITLE",
    "type": "audio",
    "description": "DESCRIPTION",
    "is_public": true,
    "tags": ["tag1", "tag2"],
    "metadata": [
      {"key": "KEY", "value": "VALUE"}
    ],
    "qualities": [
      {
        "resolution": "highest",
        "type": "hls",
        "container_type": "mpegts",
        "audio_config": {
          "codec": "aac",
          "bitrate": 320000,
          "channels": "2",
          "sample_rate": 48000,
          "language": "en",
          "index": 0
        }
      },
      {
        "resolution": "standard",
        "type": "hls",
        "container_type": "mpegts",
        "audio_config": {
          "codec": "aac",
          "bitrate": 128000,
          "channels": "2",
          "sample_rate": 44100,
          "language": "en",
          "index": 0
        }
      }
    ]
  }'
```

Response: Extract `data.id` — this is the `AUDIO_ID` used in the next steps.

### Step 2: Upload File Part

Upload the actual audio file binary to the created audio object.

First, get the file size and compute the MD5 hash:

```bash
# Get file size (cross-platform compatible)
FILE_SIZE=$(stat -f%z /path/to/audio.mp3 2>/dev/null || stat -c%s /path/to/audio.mp3)
END_POS=$((FILE_SIZE - 1))

# Compute MD5 hash
HASH=$(md5sum /path/to/audio.mp3 | awk '{print $1}')
```

Then upload via multipart form-data with the Content-Range header:

```bash
curl -s -X POST "https://api-w3stream.attoaioz.cyou/api/videos/AUDIO_ID/part" \
  -H 'stream-public-key: PUBLIC_KEY' \
  -H 'stream-secret-key: SECRET_KEY' \
  -H "Content-Range: bytes 0-$END_POS/$FILE_SIZE" \
  -F "file=@/path/to/audio.mp3" \
  -F "index=0" \
  -F "hash=$HASH"
```

**Important:** The `Content-Range` header is required for the upload to succeed. Format: `bytes {start}-{end}/{total_size}` where:
- For single-part uploads: `start=0`, `end=file_size-1`, `total_size=file_size`
- For multi-part uploads: adjust start/end positions for each chunk

Form-data fields:
- `file`: the audio file binary (use `@/path/to/file`)
- `index`: 0 (for single-part upload, increment for multi-part)
- `hash`: MD5 hash of the file part

### Step 3: Complete Upload

After the file part is uploaded, call the complete endpoint to finalize:

```bash
curl -s -X GET "https://api-w3stream.attoaioz.cyou/api/videos/AUDIO_ID/complete" \
  -H 'accept: application/json' \
  -H 'stream-public-key: PUBLIC_KEY' \
  -H 'stream-secret-key: SECRET_KEY'
```

This triggers transcoding. The upload is now considered successful.

## After Upload — Get Audio Link

After completing the upload, fetch the audio detail to get the streaming URL:

```bash
curl -s 'https://api-w3stream.attoaioz.cyou/api/videos/AUDIO_ID' \
  -H 'stream-public-key: PUBLIC_KEY' \
  -H 'stream-secret-key: SECRET_KEY'
```

Parse the response to find the HLS URL from the `assets` or `hls` field and return it to the user.

**Important:** Audio outputs do NOT have an `mp4_url` field. Only HLS/DASH streaming links are available.

## Custom Upload Config Reference

### Quality Presets (`resolution` field):
- `standard` — Standard quality
- `good` — Good quality
- `highest` — Highest quality
- `lossless` — Lossless quality

### Streaming Formats (`type` field):
- `hls` — HTTP Live Streaming (container: `mpegts` or `mp4`)
- `dash` — Dynamic Adaptive Streaming (container: `fmp4`)

### Audio Config:
- `codec`: `aac` (only supported codec)
- `bitrate`: integer in bits/sec (e.g., 128000, 256000, 320000)
- `channels`: "2" (stereo)
- `sample_rate`: 8000, 11025, 16000, 22050, 32000, 44100, 48000, 88200, 96000
- `language`: BCP 47 code (e.g., `en`, `vi`)
- `index`: 0

### Recommended bitrates:
- Podcast/Voice: 64000 - 128000 bps
- Music standard: 128000 - 192000 bps
- Music high quality: 192000 - 256000 bps
- Music highest: 256000 - 320000 bps

### Recommended sample rates:
- Voice: 22050 or 32000
- Music: 44100 or 48000

## Response Handling

1. Parse the JSON response from the create call → extract `data.id`
2. Compute MD5 hash of the audio file
3. Upload the file part with the hash
4. Call complete endpoint
5. Fetch audio detail to get streaming URL
6. Return the audio link to the user
7. If the audio is still transcoding (status: transcoding), inform the user and suggest checking back later

## Error Handling

- **401**: Invalid API keys — ask user to verify their public and secret keys
- **400**: Bad request — check the request body format
- **500**: Server error — suggest retrying

## Example Interaction Flow

1. User: "Upload my audio to AIOZ Stream"
2. Ask for API keys (public + secret) if not known
3. Ask for the audio file path
4. Ask: "Default upload (quick) or custom config?"
   - If default: ask for title only
   - If custom: ask for title, quality preset, bitrate, sample rate, tags, etc.
5. **Step 1:** Create audio object → get `AUDIO_ID`
6. **Step 2:** Compute file hash, upload file part
7. **Step 3:** Call complete endpoint
8. Fetch audio detail → return streaming URL to user

## [Additional Markdown]

### references/api_reference.md

# W3Stream Audio API Reference

## Authentication

All requests require HTTP headers:
- `stream-public-key`: Your W3Stream public API key
- `stream-secret-key`: Your W3Stream secret API key

## Quality Presets

Available quality presets for the `resolution` field:

- `standard` — Standard quality
- `good` — Good quality
- `highest` — Highest quality
- `lossless` — Lossless quality

## Streaming Formats

Available formats for the `type` field:

- `hls` — HTTP Live Streaming (container: `mpegts` or `mp4`)
- `dash` — Dynamic Adaptive Streaming (container: `fmp4`)

## Audio Configuration

### Codec
- `aac` — Only supported audio codec

### Bitrate Recommendations

| Use Case | Bitrate (bps) |
|----------|---------------|
| Podcast/Voice | 64000 - 128000 |
| Music (standard) | 128000 - 192000 |
| Music (high quality) | 192000 - 256000 |
| Music (highest) | 256000 - 320000 |

### Sample Rate Options

Supported sample rates (Hz):
- `8000`, `11025`, `16000`, `22050`, `32000`, `44100`, `48000`, `88200`, `96000`

**Recommendations:**
- Voice: `22050` or `32000`
- Music: `44100` or `48000`

### Other Audio Config Fields

- `channels`: `"2"` (stereo)
- `language`: BCP 47 language code (e.g., `en`, `vi`, `fr`)
- `index`: `0` (audio track index)

## Example Configurations

### Standard Quality (Voice/Podcast)

```json
{
  "resolution": "standard",
  "type": "hls",
  "container_type": "mpegts",
  "audio_config": {
    "codec": "aac",
    "bitrate": 128000,
    "channels": "2",
    "sample_rate": 44100,
    "language": "en",
    "index": 0
  }
}
```

### Highest Quality (Music)

```json
{
  "resolution": "highest",
  "type": "hls",
  "container_type": "mpegts",
  "audio_config": {
    "codec": "aac",
    "bitrate": 320000,
    "channels": "2",
    "sample_rate": 48000,
    "language": "en",
    "index": 0
  }
}
```

### Lossless Quality

```json
{
  "resolution": "lossless",
  "type": "hls",
  "container_type": "mpegts",
  "audio_config": {
    "codec": "aac",
    "bitrate": 320000,
    "channels": "2",
    "sample_rate": 96000,
    "language": "en",
    "index": 0
  }
}
```

## API Response Fields

### Create Audio Response

```json
{
  "data": {
    "id": "audio_id_here",
    "title": "Audio Title",
    "type": "audio",
    "status": "transcoding",
    ...
  }
}
```

**Key fields:**
- `data.id` — Audio ID (needed to fetch details)
- `data.status` — Processing status (`transcoding`, `ready`, etc.)

### Get Audio Detail Response

```json
{
  "data": {
    "id": "audio_id",
    "hls": "https://cdn.example.com/audio.m3u8",
    "assets": {
      "hls": "https://cdn.example.com/audio.m3u8"
    },
    "status": "ready"
  }
}
```

**Key fields:**
- `data.hls` — HLS streaming URL (primary)
- `data.assets.hls` — Alternative HLS URL field
- `data.status` — Current status

**Note:** Audio objects do NOT have an `mp4_url` field. Only HLS/DASH streaming links are available.

## Error Codes

- `401` — Invalid API keys (public or secret key incorrect)
- `400` — Bad request (malformed JSON or invalid parameters)
- `404` — Audio not found
- `500` — Server error (retry recommended)


## [Inlined Source Files]

### .clawhub/origin.json

```json
{
  "version": 1,
  "registry": "https://clawhub.ai",
  "slug": "audio-upload-aioz-stream",
  "installedVersion": "1.0.0",
  "installedAt": 1770607527594
}
```

### _meta.json

```json
{
  "owner": "vinhbui3004",
  "slug": "audio-upload-aioz-stream",
  "displayName": "Upload audio to AIOZ Stream",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770626756136,
    "commit": "https://github.com/openclaw/skills/commit/c149425467d9c793318979d12403516186f29272"
  },
  "history": []
}
```

### scripts/create_audio_custom.sh

```shell
#!/bin/bash
# Create audio with custom configuration
# Usage: ./create_audio_custom.sh PUBLIC_KEY SECRET_KEY CONFIG_JSON_FILE

PUBLIC_KEY="$1"
SECRET_KEY="$2"
CONFIG_FILE="$3"

if [ -z "$PUBLIC_KEY" ] || [ -z "$SECRET_KEY" ] || [ -z "$CONFIG_FILE" ]; then
    echo "Usage: $0 PUBLIC_KEY SECRET_KEY CONFIG_JSON_FILE"
    exit 1
fi

if [ ! -f "$CONFIG_FILE" ]; then
    echo "Error: Config file $CONFIG_FILE not found"
    exit 1
fi

curl -s -X POST 'https://api-w3stream.attoaioz.cyou/api/videos/create' \
  -H "stream-public-key: $PUBLIC_KEY" \
  -H "stream-secret-key: $SECRET_KEY" \
  -H 'Content-Type: application/json' \
  -d @"$CONFIG_FILE"
```

### scripts/create_audio_default.sh

```shell
#!/bin/bash
# Create audio with default configuration
# Usage: ./create_audio_default.sh "PUBLIC_KEY" "SECRET_KEY" "Audio Title"

PUBLIC_KEY="$1"
SECRET_KEY="$2"
TITLE="$3"

if [ -z "$PUBLIC_KEY" ] || [ -z "$SECRET_KEY" ] || [ -z "$TITLE" ]; then
    echo "Usage: $0 PUBLIC_KEY SECRET_KEY TITLE"
    exit 1
fi

curl -s -X POST 'https://api-w3stream.attoaioz.cyou/api/videos/create' \
  -H "stream-public-key: $PUBLIC_KEY" \
  -H "stream-secret-key: $SECRET_KEY" \
  -H 'Content-Type: application/json' \
  -d "{
    \"title\": \"$TITLE\",
    \"type\": \"audio\"
  }"
```

### scripts/get_audio_detail.sh

```shell
#!/bin/bash
# Get audio details and streaming URL
# Usage: ./get_audio_detail.sh PUBLIC_KEY SECRET_KEY AUDIO_ID

PUBLIC_KEY="$1"
SECRET_KEY="$2"
AUDIO_ID="$3"

if [ -z "$PUBLIC_KEY" ] || [ -z "$SECRET_KEY" ] || [ -z "$AUDIO_ID" ]; then
    echo "Usage: $0 PUBLIC_KEY SECRET_KEY AUDIO_ID"
    exit 1
fi

curl -s "https://api-w3stream.attoaioz.cyou/api/videos/$AUDIO_ID" \
  -H "stream-public-key: $PUBLIC_KEY" \
  -H "stream-secret-key: $SECRET_KEY"
```

### scripts/upload_audio_file.sh

```shell
#!/bin/bash
# Upload audio file to W3Stream (create + upload in one step)
# Usage: ./upload_audio_file.sh PUBLIC_KEY SECRET_KEY FILE_PATH TITLE

PUBLIC_KEY="$1"
SECRET_KEY="$2"
FILE_PATH="$3"
TITLE="$4"

if [ -z "$PUBLIC_KEY" ] || [ -z "$SECRET_KEY" ] || [ -z "$FILE_PATH" ] || [ -z "$TITLE" ]; then
    echo "Usage: $0 PUBLIC_KEY SECRET_KEY FILE_PATH TITLE"
    exit 1
fi

if [ ! -f "$FILE_PATH" ]; then
    echo "Error: File not found: $FILE_PATH"
    exit 1
fi

# Step 1: Create audio object
echo "Creating audio object..."
CREATE_RESPONSE=$(curl -s -X POST 'https://api-w3stream.attoaioz.cyou/api/videos/create' \
  -H "stream-public-key: $PUBLIC_KEY" \
  -H "stream-secret-key: $SECRET_KEY" \
  -H 'Content-Type: application/json' \
  -d "{
    \"title\": \"$TITLE\",
    \"type\": \"audio\"
  }")

# Extract audio ID
AUDIO_ID=$(echo "$CREATE_RESPONSE" | jq -r '.data.id')

if [ "$AUDIO_ID" == "null" ] || [ -z "$AUDIO_ID" ]; then
    echo "Error creating audio object:"
    echo "$CREATE_RESPONSE"
    exit 1
fi

echo "Audio object created with ID: $AUDIO_ID"

# Step 2: Calculate file size and MD5 hash
echo "Calculating file size and hash..."
FILE_SIZE=$(stat -f%z "$FILE_PATH" 2>/dev/null || stat -c%s "$FILE_PATH")
END_POS=$((FILE_SIZE - 1))
HASH=$(md5sum "$FILE_PATH" | awk '{print $1}')

echo "File size: $FILE_SIZE bytes"
echo "MD5 hash: $HASH"

# Step 3: Upload the file using multipart form-data with Content-Range header
echo "Uploading file..."
UPLOAD_RESPONSE=$(curl -s -X POST "https://api-w3stream.attoaioz.cyou/api/videos/$AUDIO_ID/part" \
  -H "stream-public-key: $PUBLIC_KEY" \
  -H "stream-secret-key: $SECRET_KEY" \
  -H "Content-Range: bytes 0-$END_POS/$FILE_SIZE" \
  -F "file=@$FILE_PATH" \
  -F "index=0" \
  -F "hash=$HASH")

echo "Upload response:"
echo "$UPLOAD_RESPONSE" | jq '.'

# Step 4: Complete the upload to trigger transcoding
echo ""
echo "Completing upload..."
COMPLETE_RESPONSE=$(curl -s -X GET "https://api-w3stream.attoaioz.cyou/api/videos/$AUDIO_ID/complete" \
  -H 'accept: application/json' \
  -H "stream-public-key: $PUBLIC_KEY" \
  -H "stream-secret-key: $SECRET_KEY")

echo "Complete response:"
echo "$COMPLETE_RESPONSE" | jq '.'

# Step 5: Get final audio details
echo ""
echo "Fetching audio details..."
sleep 2
DETAIL_RESPONSE=$(curl -s "https://api-w3stream.attoaioz.cyou/api/videos/$AUDIO_ID" \
  -H "stream-public-key: $PUBLIC_KEY" \
  -H "stream-secret-key: $SECRET_KEY")

echo ""
echo "=== Final Audio Details ==="
echo "$DETAIL_RESPONSE" | jq '.'

# Extract and display URLs
HLS_URL=$(echo "$DETAIL_RESPONSE" | jq -r '.data.assets.hls_url // .data.assets.hls // empty')
HLS_PLAYER_URL=$(echo "$DETAIL_RESPONSE" | jq -r '.data.assets.hls_player_url // empty')
STATUS=$(echo "$DETAIL_RESPONSE" | jq -r '.data.status // empty')

echo ""
echo "=== Upload Status ==="
echo "Status: $STATUS"

if [ -n "$HLS_PLAYER_URL" ]; then
    echo ""
    echo "=== 🎵 Audio Player URL (Click to Play) ==="
    echo "$HLS_PLAYER_URL"
fi

if [ -n "$HLS_URL" ]; then
    echo ""
    echo "=== HLS Manifest URL (for developers) ==="
    echo "$HLS_URL"
fi

if [ "$STATUS" == "transcoding" ]; then
    echo ""
    echo "Note: Audio is still transcoding. Check back later for the streaming URL."
elif [ -z "$HLS_PLAYER_URL" ] && [ -z "$HLS_URL" ]; then
    echo ""
    echo "Note: No streaming URLs available yet. The audio may still be processing."
fi

```

