---
name: glasses-to-social
description: Turn smart glasses photos into social media posts. Monitors a Google Drive folder for new images from Meta Ray-Ban glasses (or any smart glasses), analyzes them with vision AI, drafts tweets/posts in the user's voice, and publishes on approval. Use when setting up a glasses-to-social pipeline, processing smart glasses photos for social media, or creating hands-free content workflows.
---

# Glasses-to-Social

Transform photos from smart glasses into social media posts with AI-generated captions.

## Overview

This skill creates a pipeline from smart glasses (Meta Ray-Ban, etc.) to social media:

1. User snaps photo with glasses
2. Photo syncs to Google Drive folder
3. Agent detects new photo, analyzes with vision
4. Agent drafts post matching user's voice/style
5. User approves, agent publishes

## Setup

### 1. Configure Google Drive Folder

Create a shared Google Drive folder for glasses photos:

```bash
# User creates folder "Glasses-to-Social" in Google Drive
# Share with "Anyone with link can view"
# Copy the folder URL
```

### 2. Set Up Config

Create config file at `glasses-to-social/config.json`:

```json
{
  "googleDriveFolderUrl": "https://drive.google.com/drive/folders/YOUR_FOLDER_ID",
  "folderId": "YOUR_FOLDER_ID",
  "downloadPath": "./glasses-to-social/downloads",
  "processedFile": "./glasses-to-social/data/processed.json",
  "defaultHashtags": ["#MedicalAI", "#HealthTech"],
  "autoPost": false
}
```

### 3. Configure Glasses Auto-Sync

For Meta Ray-Ban glasses:
1. Open Meta View app on phone
2. Settings > Gallery > Enable "Import Automatically"
3. iOS: Enable Google Photos backup (syncs Camera Roll)
4. Create iOS Shortcut to copy new Meta photos to Google Drive folder

## Usage

### Manual Check

Ask the agent to check for new photos:

```
Check my glasses folder for new photos
```

### Automated Monitoring

Set up a cron job to check periodically:

```json
{
  "name": "Glasses-to-Social: Check photos",
  "schedule": {"kind": "cron", "expr": "*/15 * * * *", "tz": "UTC"},
  "payload": {
    "message": "Check the Glasses-to-Social folder for new photos. If found, analyze and draft a tweet."
  }
}
```

### Processing Flow

When a new photo is detected:

1. Download from Google Drive using `gdown`:
   ```bash
   gdown --folder "FOLDER_URL" -O ./downloads/ --remaining-ok
   ```

2. Compare against processed list in `data/processed.json`

3. For new photos, analyze with vision:
   - Describe the scene/subject
   - Identify relevant context for social post
   - Note any text, people, or notable elements

4. Draft post matching user's voice:
   - Keep it concise and authentic
   - Add relevant hashtags
   - First-person perspective works well for glasses content

5. Send draft to user for approval:
   - Include image preview
   - Show proposed caption
   - Wait for "POST" confirmation or edits

6. On approval, publish to configured platform (X/Twitter, etc.)

7. Mark photo as processed in `data/processed.json`

## Scripts

### check-new-photos.sh

Checks Google Drive folder for new images:

```bash
scripts/check-new-photos.sh
```

Output format when new photo found:
```
NEW_PHOTO_PATH:/path/to/downloaded/photo.jpg
```

## File Tracking

Track processed photos in `data/processed.json`:

```json
{
  "processed": ["photo1.jpg", "photo2.jpg"],
  "pending": []
}
```

## Tips

- First-person POV content performs well ("Look what I just saw...")
- Keep captions authentic, not overly polished
- Works great for conferences, interesting sightings, daily moments
- Consider time-of-day context when drafting

## Requirements

- `gdown` Python package for Google Drive access
- Vision-capable model for image analysis
- Twitter/X credentials for posting (optional)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "junebugg1214",
  "slug": "glasses-to-social",
  "displayName": "Glasses to Social",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769836645790,
    "commit": "https://github.com/clawdbot/skills/commit/963c1022f7460dd6ec8f84b29618fcaff830868e"
  },
  "history": []
}
```

### scripts/check-new-photos.sh

```shell
#!/bin/bash
# Glasses-to-Social: Check for new photos in Google Drive folder
# Usage: ./check-new-photos.sh [config.json]

set -e

export PATH="$HOME/.local/bin:$PATH"

# Load config
CONFIG_FILE="${1:-./glasses-to-social/config.json}"
if [ ! -f "$CONFIG_FILE" ]; then
    echo "Error: Config file not found: $CONFIG_FILE"
    exit 1
fi

FOLDER_URL=$(jq -r '.googleDriveFolderUrl' "$CONFIG_FILE")
DOWNLOAD_DIR=$(jq -r '.downloadPath' "$CONFIG_FILE")
PROCESSED_FILE=$(jq -r '.processedFile' "$CONFIG_FILE")

# Ensure directories exist
mkdir -p "$DOWNLOAD_DIR"
mkdir -p "$(dirname "$PROCESSED_FILE")"

# Initialize processed file if missing
if [ ! -f "$PROCESSED_FILE" ]; then
    echo '{"processed": [], "pending": []}' > "$PROCESSED_FILE"
fi

# Create temp dir for new downloads
TEMP_DIR=$(mktemp -d)
trap "rm -rf $TEMP_DIR" EXIT

# Download folder contents to temp
echo "Checking for new photos in: $FOLDER_URL"
gdown --folder "$FOLDER_URL" -O "$TEMP_DIR" --remaining-ok 2>&1 || true

# Find image files
NEW_FILES=$(find "$TEMP_DIR" -type f \( -iname "*.jpg" -o -iname "*.jpeg" -o -iname "*.png" -o -iname "*.heic" -o -iname "*.webp" \) 2>/dev/null || true)

if [ -z "$NEW_FILES" ]; then
    echo "No photos found in folder"
    exit 0
fi

# Get list of already processed files
PROCESSED=$(jq -r '.processed[]' "$PROCESSED_FILE" 2>/dev/null || echo "")

FOUND_NEW=0

# Check each file
for FILE in $NEW_FILES; do
    FILENAME=$(basename "$FILE")
    
    # Skip if already processed
    if echo "$PROCESSED" | grep -qF "$FILENAME"; then
        continue
    fi
    
    echo "NEW PHOTO FOUND: $FILENAME"
    
    # Copy to downloads folder
    cp "$FILE" "$DOWNLOAD_DIR/"
    
    # Output the path for processing
    echo "NEW_PHOTO_PATH:$DOWNLOAD_DIR/$FILENAME"
    FOUND_NEW=1
done

if [ "$FOUND_NEW" -eq 0 ]; then
    echo "No new photos (all already processed)"
fi
```

### scripts/mark-processed.sh

```shell
#!/bin/bash
# Mark a photo as processed
# Usage: ./mark-processed.sh <filename> [config.json]

set -e

FILENAME="$1"
CONFIG_FILE="${2:-./glasses-to-social/config.json}"

if [ -z "$FILENAME" ]; then
    echo "Usage: $0 <filename> [config.json]"
    exit 1
fi

PROCESSED_FILE=$(jq -r '.processedFile' "$CONFIG_FILE")

# Add to processed list
jq --arg f "$FILENAME" '.processed += [$f]' "$PROCESSED_FILE" > "${PROCESSED_FILE}.tmp"
mv "${PROCESSED_FILE}.tmp" "$PROCESSED_FILE"

echo "Marked as processed: $FILENAME"
```

