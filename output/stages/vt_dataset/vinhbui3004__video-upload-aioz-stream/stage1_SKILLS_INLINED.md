---
name: aioz-stream-video-upload
description: Quick upload video to AIOZ Stream API. Create video objects with default or custom encoding configurations, upload the file, complete the upload, then return the video link to the user.
metadata:
  openclaw:
    emoji: "🎬"
    requires:
      bins: 
        - curl
        - jq
        - md5sum
---

# AIOZ Stream Video Upload

Upload videos to AIOZ Stream API quickly with API key authentication. The full upload flow requires 3 API calls: Create → Upload Part → Complete.

## When to use this skill

- User wants to upload or create a video on AIOZ Stream
- User mentions "upload video", "create video", "aioz stream video"
- User wants to get an HLS/DASH streaming link for their video

## Authentication

This skill uses API key authentication. The user must provide:

- `stream-public-key`: their AIOZ Stream public key
- `stream-secret-key`: their AIOZ Stream secret key

Ask the user for these keys if not provided. They will be sent as HTTP headers on ALL API calls.

## Usage Options

When the user wants to upload video, ask them to choose:

### Option 1: Default Upload (Quick)

Creates a video object with minimal config — just a title. Then uploads the file.

Example user prompt:
> "Upload video file /path/to/video.mp4 with title My Video"

### Option 2: Custom Upload (Advanced)

Creates a video object with full encoding configuration including quality presets (240p, 360p, 480p, 720p, 1080p, 1440p, 2160p, 4320p), codecs (h264, h265), bitrates, container types, tags, metadata, etc. Then uploads the file.

Example user prompt:
> "Upload video with custom config: title My Tutorial, qualities 720p and 1080p, h264 codec, tags tutorial,education"

## Full Upload Flow (3 Steps)

### Step 1: Create Video Object

**Default:**

```bash
curl -s -X POST 'https://api-w3stream.attoaioz.cyou/api/videos/create' \
  -H 'stream-public-key: PUBLIC_KEY' \
  -H 'stream-secret-key: SECRET_KEY' \
  -H 'Content-Type: application/json' \
  -d '{
    "title": "VIDEO_TITLE"
  }'
```

**Custom (with encoding config):**

```bash
curl -s -X POST 'https://api-w3stream.attoaioz.cyou/api/videos/create' \
  -H 'stream-public-key: PUBLIC_KEY' \
  -H 'stream-secret-key: SECRET_KEY' \
  -H 'Content-Type: application/json' \
  -d '{
    "title": "VIDEO_TITLE",
    "description": "DESCRIPTION",
    "is_public": true,
    "tags": ["tag1", "tag2"],
    "metadata": [
      {"key": "KEY", "value": "VALUE"}
    ],
    "qualities": [
      {
        "resolution": "1080p",
        "type": "hls",
        "container_type": "mpegts",
        "video_config": {
          "codec": "h264",
          "bitrate": 5000000,
          "index": 0
        },
        "audio_config": {
          "codec": "aac",
          "bitrate": 192000,
          "channels": "2",
          "sample_rate": 48000,
          "language": "en",
          "index": 0
        }
      },
      {
        "resolution": "720p",
        "type": "hls",
        "container_type": "mpegts",
        "video_config": {
          "codec": "h264",
          "bitrate": 3000000,
          "index": 0
        },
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

Response: Extract `data.id` — this is the `VIDEO_ID` used in the next steps.

### Step 2: Upload File Part

Upload the actual video file binary to the created video object.

First, get the file size and compute the MD5 hash:

```bash
# Get file size (cross-platform compatible)
FILE_SIZE=$(stat -f%z /path/to/video.mp4 2>/dev/null || stat -c%s /path/to/video.mp4)
END_POS=$((FILE_SIZE - 1))

# Compute MD5 hash
HASH=$(md5sum /path/to/video.mp4 | awk '{print $1}')
```

Then upload via multipart form-data with the Content-Range header:

```bash
curl -s -X POST "https://api-w3stream.attoaioz.cyou/api/videos/VIDEO_ID/part" \
  -H 'stream-public-key: PUBLIC_KEY' \
  -H 'stream-secret-key: SECRET_KEY' \
  -H "Content-Range: bytes 0-$END_POS/$FILE_SIZE" \
  -F "file=@/path/to/video.mp4" \
  -F "index=0" \
  -F "hash=$HASH"
```

**Important:** The `Content-Range` header is required for the upload to succeed. Format: `bytes {start}-{end}/{total_size}` where:
- For single-part uploads: `start=0`, `end=file_size-1`, `total_size=file_size`
- For multi-part uploads (files > 50MB): adjust start/end positions for each chunk (chunk size: 50MB - 200MB)

Form-data fields:
- `file`: the video file binary (use `@/path/to/file`)
- `index`: 0 (for single-part upload, increment for multi-part)
- `hash`: MD5 hash of the file part

### Step 3: Complete Upload

After the file part is uploaded, call the complete endpoint to finalize:

```bash
curl -s -X GET "https://api-w3stream.attoaioz.cyou/api/videos/VIDEO_ID/complete" \
  -H 'accept: application/json' \
  -H 'stream-public-key: PUBLIC_KEY' \
  -H 'stream-secret-key: SECRET_KEY'
```

This triggers transcoding. The upload is now considered successful.

## After Upload — Get Video Link

After completing the upload, fetch the video detail to get the streaming URL:

```bash
curl -s 'https://api-w3stream.attoaioz.cyou/api/videos/VIDEO_ID' \
  -H 'stream-public-key: PUBLIC_KEY' \
  -H 'stream-secret-key: SECRET_KEY'
```

Parse the response to find the HLS/DASH URLs from the `assets` or `hls` field and return it to the user.

## Custom Upload Config Reference

### Supported Resolutions:
- `240p` — 426 × 240 (max bitrate: 700,000 bps)
- `360p` — 640 × 360 (max bitrate: 1,200,000 bps)
- `480p` — 854 × 480 (max bitrate: 2,000,000 bps)
- `720p` — 1280 × 720 HD (max bitrate: 4,000,000 bps)
- `1080p` — 1920 × 1080 Full HD (max bitrate: 6,000,000 bps)
- `1440p` — 2560 × 1440 2K/QHD (max bitrate: 12,000,000 bps)
- `2160p` — 3840 × 2160 4K/UHD (max bitrate: 30,000,000 bps)
- `4320p` — 7680 × 4320 8K/UHD-2 (max bitrate: 60,000,000 bps)

### Streaming Formats (`type` field):
- `hls` — HTTP Live Streaming (container: `mpegts` or `mp4`)
- `dash` — Dynamic Adaptive Streaming (container: `fmp4`)

### Container Types:
- For HLS: `mpegts` or `mp4`
- For DASH: `fmp4`

**Apple HLS Compatibility:**
- H.265/HEVC is only supported in HLS with `mp4` container (fMP4/CMAF segments)
- H.265 with `mpegts` is NOT supported on Apple platforms
- H.264 works with both `mpegts` and `mp4` containers

### Video Config:
- `codec`: `h264` (max 4K) or `h265` (max 8K)
- `bitrate`: integer in bits/sec (see resolution table for max values)
- `index`: 0 (default video track)

### Audio Config:
- `codec`: `aac` (only supported codec)
- `bitrate`: 128000 - 256000 bps recommended
- `channels`: `"2"` (stereo)
- `sample_rate`: 8000, 11025, 16000, 22050, 32000, 44100, 48000, 88200, 96000
- `language`: BCP 47 code (e.g., `en`, `vi`)
- `index`: 0 (default audio track)

### Recommended Audio Bitrates:
- Standard: 128,000 – 192,000 bps
- High Quality: 192,000 – 256,000 bps

### Recommended Sample Rates:
- Voice: 22050 or 32000
- Music/Video: 44100 or 48000

## Advanced Configurations

### Video-Only Output
Specify only `video_config` without `audio_config`:

```json
{
  "resolution": "720p",
  "type": "hls",
  "container_type": "mpegts",
  "video_config": {
    "codec": "h264",
    "bitrate": 3000000,
    "index": 0
  }
}
```

### Audio-Only Output
Specify only `audio_config` without `video_config`:

```json
{
  "resolution": "audio",
  "type": "hls",
  "container_type": "mpegts",
  "audio_config": {
    "codec": "aac",
    "bitrate": 192000,
    "channels": "2",
    "sample_rate": 48000,
    "language": "en",
    "index": 0
  }
}
```

## Response Handling

1. Parse the JSON response from the create call → extract `data.id`
2. Compute MD5 hash of the video file
3. Upload the file part with the hash
4. Call complete endpoint
5. Fetch video detail to get streaming URL
6. Return the video link to the user
7. If the video is still transcoding (status: transcoding), inform the user and suggest checking back later

## Error Handling

- **401**: Invalid API keys — ask user to verify their public and secret keys
- **400**: Bad request — check the request body format, ensure resolutions don't exceed source resolution
- **500**: Server error — suggest retrying

## Example Interaction Flow

1. User: "Upload my video to AIOZ Stream"
2. Ask for API keys (public + secret) if not known
3. Ask for the video file path
4. Ask: "Default upload (quick) or custom config?"
   - If default: ask for title only
   - If custom: ask for title, qualities (e.g., 720p, 1080p), codec preference, tags, etc.
5. **Step 1:** Create video object → get `VIDEO_ID`
6. **Step 2:** Compute file hash, upload file part
7. **Step 3:** Call complete endpoint
8. Fetch video detail → return streaming URL to user

## Additional Features

### Calculate Transcode Price
Before uploading, estimate the transcoding cost:

```bash
curl -s 'https://api-w3stream.attoaioz.cyou/api/videos/cost?duration=60&qualities=360p,1080p' \
  -H 'stream-public-key: PUBLIC_KEY' \
  -H 'stream-secret-key: SECRET_KEY'
```

### Upload Thumbnail
After creating a video, upload a custom thumbnail:

```bash
curl -s -X POST "https://api-w3stream.attoaioz.cyou/api/videos/VIDEO_ID/thumbnail" \
  -H 'stream-public-key: PUBLIC_KEY' \
  -H 'stream-secret-key: SECRET_KEY' \
  -F 'file=@/path/to/thumbnail.jpg'
```

Supported formats: `.png`, `.jpg`

### Update Video Object
Modify video metadata after creation:

```bash
curl -s -X PATCH "https://api-w3stream.attoaioz.cyou/api/videos/VIDEO_ID" \
  -H 'stream-public-key: PUBLIC_KEY' \
  -H 'stream-secret-key: SECRET_KEY' \
  -H 'Content-Type: application/json' \
  -d '{
    "title": "Updated Title",
    "description": "Updated description",
    "tags": ["new", "tags"],
    "is_public": true
  }'
```

### List All Videos
Retrieve all videos with filtering:

```bash
curl -s -X POST 'https://api-w3stream.attoaioz.cyou/api/videos' \
  -H 'stream-public-key: PUBLIC_KEY' \
  -H 'stream-secret-key: SECRET_KEY' \
  -H 'Content-Type: application/json' \
  -d '{
    "limit": 10,
    "offset": 0,
    "sort_by": "created_at",
    "order_by": "desc",
    "status": "done"
  }'
```

### Delete Video
Remove a video:

```bash
curl -s -X DELETE "https://api-w3stream.attoaioz.cyou/api/videos/VIDEO_ID" \
  -H 'stream-public-key: PUBLIC_KEY' \
  -H 'stream-secret-key: SECRET_KEY'
```

## [Additional Markdown]

### README.md

# W3Stream Video Upload Skill

This skill enables quick video uploads to W3Stream API with custom encoding configurations.

## Features

- ✅ Default upload (quick, title only)
- ✅ Custom upload (full encoding control)
- ✅ Multi-part upload for large files
- ✅ Multiple quality presets (240p - 8K)
- ✅ H.264 and H.265 codec support
- ✅ HLS and DASH streaming formats
- ✅ Thumbnail upload
- ✅ Transcode cost calculation

## Scripts

### Core Upload Scripts
- `create_video_default.sh` - Create video object with minimal config
- `create_video_custom.sh` - Create video with custom quality settings
- `upload_video_file.sh` - Upload video file (supports multi-part)
- `get_video_detail.sh` - Retrieve video details and streaming URLs

### Additional Utilities
- `calculate_cost.sh` - Estimate transcoding costs
- `upload_thumbnail.sh` - Upload custom thumbnail

## Quick Start

```bash
# 1. Create video object (default)
./scripts/create_video_default.sh <public_key> <secret_key> "My Video Title"
# Returns: {"data": {"id": "VIDEO_ID", ...}}

# 2. Upload video file
./scripts/upload_video_file.sh <public_key> <secret_key> <VIDEO_ID> /path/to/video.mp4

# 3. Get video details (streaming URL)
./scripts/get_video_detail.sh <public_key> <secret_key> <VIDEO_ID>
```

## API Endpoint

Base URL: `https://api-w3stream.attoaioz.cyou`

## Authentication

Requires two headers on all API calls:
- `stream-public-key`: Your W3Stream public key
- `stream-secret-key`: Your W3Stream secret key

## Supported Resolutions

| Resolution | Dimensions | Max Bitrate |
|------------|------------|-------------|
| 240p | 426 × 240 | 700 Kbps |
| 360p | 640 × 360 | 1.2 Mbps |
| 480p | 854 × 480 | 2 Mbps |
| 720p | 1280 × 720 | 4 Mbps |
| 1080p | 1920 × 1080 | 6 Mbps |
| 1440p | 2560 × 1440 | 12 Mbps |
| 2160p | 3840 × 2160 | 30 Mbps |
| 4320p | 7680 × 4320 | 60 Mbps |

## Dependencies

- `curl` - HTTP client
- `jq` - JSON processor (optional, for parsing)
- `md5sum` - MD5 hash computation

## See Also

- Main documentation: `SKILL.md`
- Related skill: `audio-upload-aioz-stream`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vinhbui3004",
  "slug": "video-upload-aioz-stream",
  "displayName": "Upload video to AIOZ Stream",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770626722904,
    "commit": "https://github.com/openclaw/skills/commit/c74d1fa3bcccd1f04132f3f00ede8fd92e7cd84e"
  },
  "history": []
}
```

### scripts/calculate_cost.sh

```shell
#!/bin/bash
# Calculate transcode price for video

PUBLIC_KEY="$1"
SECRET_KEY="$2"
DURATION="$3"
QUALITIES="$4"

if [ -z "$PUBLIC_KEY" ] || [ -z "$SECRET_KEY" ] || [ -z "$DURATION" ] || [ -z "$QUALITIES" ]; then
  echo "Usage: $0 <public_key> <secret_key> <duration_seconds> <qualities>"
  echo "Example: $0 pk_xxx sk_xxx 60 '360p,720p,1080p'"
  exit 1
fi

# URL encode the qualities parameter
ENCODED_QUALITIES=$(echo "$QUALITIES" | sed 's/,/%2C/g')

curl -s "https://api-w3stream.attoaioz.cyou/api/videos/cost?duration=$DURATION&qualities=$ENCODED_QUALITIES" \
  -H 'accept: application/json' \
  -H 'stream-public-key: '"$PUBLIC_KEY" \
  -H 'stream-secret-key: '"$SECRET_KEY"
```

### scripts/create_video_custom.sh

```shell
#!/bin/bash
# Create video object with custom encoding configuration

PUBLIC_KEY="$1"
SECRET_KEY="$2"
TITLE="$3"

if [ -z "$PUBLIC_KEY" ] || [ -z "$SECRET_KEY" ] || [ -z "$TITLE" ]; then
  echo "Usage: $0 <public_key> <secret_key> <title>"
  exit 1
fi

# Example: 720p and 1080p with h264 codec
curl -s -X POST 'https://api-w3stream.attoaioz.cyou/api/videos/create' \
  -H 'stream-public-key: '"$PUBLIC_KEY" \
  -H 'stream-secret-key: '"$SECRET_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "title": "'"$TITLE"'",
    "is_public": true,
    "qualities": [
      {
        "resolution": "1080p",
        "type": "hls",
        "container_type": "mpegts",
        "video_config": {
          "codec": "h264",
          "bitrate": 5000000,
          "index": 0
        },
        "audio_config": {
          "codec": "aac",
          "bitrate": 192000,
          "channels": "2",
          "sample_rate": 48000,
          "language": "en",
          "index": 0
        }
      },
      {
        "resolution": "720p",
        "type": "hls",
        "container_type": "mpegts",
        "video_config": {
          "codec": "h264",
          "bitrate": 3000000,
          "index": 0
        },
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

### scripts/create_video_default.sh

```shell
#!/bin/bash
# Create video object with default configuration (title only)

PUBLIC_KEY="$1"
SECRET_KEY="$2"
TITLE="$3"

if [ -z "$PUBLIC_KEY" ] || [ -z "$SECRET_KEY" ] || [ -z "$TITLE" ]; then
  echo "Usage: $0 <public_key> <secret_key> <title>"
  exit 1
fi

curl -s -X POST 'https://api-w3stream.attoaioz.cyou/api/videos/create' \
  -H 'stream-public-key: '"$PUBLIC_KEY" \
  -H 'stream-secret-key: '"$SECRET_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "title": "'"$TITLE"'"
  }'
```

### scripts/get_video_detail.sh

```shell
#!/bin/bash
# Get video details from W3Stream API

PUBLIC_KEY="$1"
SECRET_KEY="$2"
VIDEO_ID="$3"

if [ -z "$PUBLIC_KEY" ] || [ -z "$SECRET_KEY" ] || [ -z "$VIDEO_ID" ]; then
  echo "Usage: $0 <public_key> <secret_key> <video_id>"
  exit 1
fi

curl -s "https://api-w3stream.attoaioz.cyou/api/videos/$VIDEO_ID" \
  -H 'accept: application/json' \
  -H 'stream-public-key: '"$PUBLIC_KEY" \
  -H 'stream-secret-key: '"$SECRET_KEY"
```

### scripts/upload_thumbnail.sh

```shell
#!/bin/bash
# Upload thumbnail for video

PUBLIC_KEY="$1"
SECRET_KEY="$2"
VIDEO_ID="$3"
THUMBNAIL_PATH="$4"

if [ -z "$PUBLIC_KEY" ] || [ -z "$SECRET_KEY" ] || [ -z "$VIDEO_ID" ] || [ -z "$THUMBNAIL_PATH" ]; then
  echo "Usage: $0 <public_key> <secret_key> <video_id> <thumbnail_path>"
  echo "Supported formats: .png, .jpg"
  exit 1
fi

if [ ! -f "$THUMBNAIL_PATH" ]; then
  echo "Error: Thumbnail file not found: $THUMBNAIL_PATH"
  exit 1
fi

curl -s -X POST "https://api-w3stream.attoaioz.cyou/api/videos/$VIDEO_ID/thumbnail" \
  -H 'accept: application/json' \
  -H 'stream-public-key: '"$PUBLIC_KEY" \
  -H 'stream-secret-key: '"$SECRET_KEY" \
  -F "file=@$THUMBNAIL_PATH"
```

### scripts/upload_video_file.sh

```shell
#!/bin/bash
# Upload video file to W3Stream
# Handles MD5 hashing, Content-Range headers, and multipart upload

PUBLIC_KEY="$1"
SECRET_KEY="$2"
VIDEO_ID="$3"
FILE_PATH="$4"

if [ -z "$PUBLIC_KEY" ] || [ -z "$SECRET_KEY" ] || [ -z "$VIDEO_ID" ] || [ -z "$FILE_PATH" ]; then
  echo "Usage: $0 <public_key> <secret_key> <video_id> <file_path>"
  exit 1
fi

if [ ! -f "$FILE_PATH" ]; then
  echo "Error: File not found: $FILE_PATH"
  exit 1
fi

echo "Uploading video file: $FILE_PATH"

# Get file size (cross-platform compatible)
FILE_SIZE=$(stat -f%z "$FILE_PATH" 2>/dev/null || stat -c%s "$FILE_PATH")
END_POS=$((FILE_SIZE - 1))

echo "File size: $FILE_SIZE bytes"

# Compute MD5 hash
echo "Computing MD5 hash..."
HASH=$(md5sum "$FILE_PATH" | awk '{print $1}')
echo "MD5 hash: $HASH"

# Determine chunk size for large files
CHUNK_SIZE=$((100 * 1024 * 1024))  # 100MB chunks

if [ "$FILE_SIZE" -le "$CHUNK_SIZE" ]; then
  # Single-part upload
  echo "Uploading in single part..."
  
  curl -s -X POST "https://api-w3stream.attoaioz.cyou/api/videos/$VIDEO_ID/part" \
    -H 'stream-public-key: '"$PUBLIC_KEY" \
    -H 'stream-secret-key: '"$SECRET_KEY" \
    -H "Content-Range: bytes 0-$END_POS/$FILE_SIZE" \
    -F "file=@$FILE_PATH" \
    -F "index=0" \
    -F "hash=$HASH"
  
  echo ""
  echo "Upload completed!"
else
  # Multi-part upload
  echo "File is large. Using multi-part upload..."
  
  PART_INDEX=0
  START_POS=0
  
  while [ "$START_POS" -lt "$FILE_SIZE" ]; do
    # Calculate end position for this chunk
    END_POS=$((START_POS + CHUNK_SIZE - 1))
    if [ "$END_POS" -ge "$FILE_SIZE" ]; then
      END_POS=$((FILE_SIZE - 1))
    fi
    
    CHUNK_SIZE_ACTUAL=$((END_POS - START_POS + 1))
    
    echo "Uploading part $PART_INDEX: bytes $START_POS-$END_POS/$FILE_SIZE ($CHUNK_SIZE_ACTUAL bytes)"
    
    # Extract chunk and compute its MD5
    dd if="$FILE_PATH" bs=1 skip="$START_POS" count="$CHUNK_SIZE_ACTUAL" 2>/dev/null | \
      tee >(md5sum | awk '{print $1}' > /tmp/chunk_hash_$$) | \
      curl -s -X POST "https://api-w3stream.attoaioz.cyou/api/videos/$VIDEO_ID/part" \
        -H 'stream-public-key: '"$PUBLIC_KEY" \
        -H 'stream-secret-key: '"$SECRET_KEY" \
        -H "Content-Range: bytes $START_POS-$END_POS/$FILE_SIZE" \
        -F "file=@-;filename=$(basename "$FILE_PATH")" \
        -F "index=$PART_INDEX" \
        -F "hash=$(cat /tmp/chunk_hash_$$)"
    
    echo ""
    
    # Cleanup temp file
    rm -f /tmp/chunk_hash_$$
    
    # Move to next chunk
    START_POS=$((END_POS + 1))
    PART_INDEX=$((PART_INDEX + 1))
  done
  
  echo "Multi-part upload completed!"
fi

# Complete the upload
echo "Finalizing upload..."
curl -s -X GET "https://api-w3stream.attoaioz.cyou/api/videos/$VIDEO_ID/complete" \
  -H 'accept: application/json' \
  -H 'stream-public-key: '"$PUBLIC_KEY" \
  -H 'stream-secret-key: '"$SECRET_KEY"

echo ""
echo "Upload finalized successfully!"
```

