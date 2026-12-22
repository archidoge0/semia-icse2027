---
name: video-download-faas
description: Download videos in MP4 format using yt-dlp with FaaS (Firecracker/Container) isolation. Start downloads, check status, and kill processes. Videos are automatically converted to MP4 format.
---

# Video Download FaaS

Download videos asynchronously using yt-dlp in isolated background processes. **All downloads are saved as MP4 files.**

## Overview

This skill manages video downloads as background tasks that:
- Start immediately and return control to the user
- Continue running even if the session disconnects
- Can be monitored for progress
- Can be terminated when needed

## When to Use

Use this skill when:
- Downloading large videos that take time
- Processing multiple videos concurrently
- Running downloads on remote/headless systems
- Need to continue working while downloading

## Quick Start

### Start a Download

```bash
scripts/download.sh "https://youtube.com/watch?v=..."
```

Returns immediately with:
- Session ID
- Process ID (PID)
- Log file location

### Check Status

```bash
# List all active downloads
scripts/check-status.sh

# Check specific download
scripts/check-status.sh video_dl_1234567890_12345
```

### Kill Download

```bash
# Graceful stop
scripts/kill-download.sh video_dl_1234567890_12345

# Force kill
scripts/kill-download.sh video_dl_1234567890_12345 --force
```

## Commands

### download.sh

Start a video download in background with **MP4 output format**.

**Usage:**
```bash
download.sh <URL> [output_directory]
```

**Parameters:**
- `URL` - Video URL to download (required)
- `output_directory` - Where to save video (optional, default: ~/Downloads)

**Output Format:**
- Downloads are automatically converted to **MP4** format
- Uses best available MP4 video + M4A audio, merged into MP4
- If source isn't MP4, it will be re-encoded to MP4

**Returns:**
- Session ID for tracking
- PID for process management
- Paths to log and session files

**Example:**
```bash
scripts/download.sh "https://www.youtube.com/watch?v=dQw4w9WgXcQ" /tmp/videos
```

### check-status.sh

Check download progress and status.

**Usage:**
```bash
# List all sessions
check-status.sh

# Check specific session
check-status.sh <session_id>
```

**Returns:**
- Process status (running/completed)
- Download progress (if running)
- Downloaded files (if completed)
- Error information (if failed)

### kill-download.sh

Terminate a running download.

**Usage:**
```bash
kill-download.sh <session_id> [--force]
```

**Parameters:**
- `session_id` - The session ID from download.sh
- `--force` - Use SIGKILL instead of SIGTERM

## Session Management

Session files are stored in `/tmp/` with format:
- `video_dl_{timestamp}_{pid}.session` - Session metadata
- `video_dl_{timestamp}_{pid}.pid` - Process ID
- `video_dl_{timestamp}_{pid}.log` - Download log

Sessions are automatically cleaned up when:
- Download completes successfully
- Process is killed via kill-download.sh

## FaaS Integration

For containerized/Firecracker execution:

```bash
# Run download in isolated container
./run-in-container.sh scripts/download.sh "URL"

# Check from host
scripts/check-status.sh
```

## Troubleshooting

**Download not starting:**
- Check yt-dlp is installed: `yt-dlp --version`
- Verify URL is accessible: `curl -I "URL"`

**Process not found:**
- Session may have completed and auto-cleaned
- Check ~/Downloads for finished files

**Permission denied:**
- Ensure scripts are executable: `chmod +x scripts/*.sh`

## Requirements

- yt-dlp installed and in PATH
- Bash 4.0+
- Write access to /tmp and output directory

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lasurvivor",
  "slug": "video-download-faas",
  "displayName": "Video Download FaaS",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771479052710,
    "commit": "https://github.com/openclaw/skills/commit/5d5c71fb5a0d21413167933a726ef4fded338d10"
  },
  "history": []
}
```

### scripts/check-status.sh

```shell
#!/bin/bash
# video-download-faas/scripts/check-status.sh
# Check status of background video download

SESSION_ID="$1"

if [ -z "$SESSION_ID" ]; then
    # List all active sessions
    echo "Active download sessions:"
    echo "========================"
    for session_file in /tmp/video_dl_*.session; do
        if [ -f "$session_file" ]; then
            SESSION_NAME=$(basename "$session_file" .session)
            if [ -f "/tmp/${SESSION_NAME}.pid" ]; then
                PID=$(cat "/tmp/${SESSION_NAME}.pid")
                if kill -0 "$PID" 2>/dev/null; then
                    echo "✅ $SESSION_NAME (PID: $PID) - Running"
                else
                    echo "✅ $SESSION_NAME - Completed"
                fi
            fi
        fi
    done
    echo ""
    echo "Usage: check-status.sh <session_id>"
    exit 0
fi

SESSION_FILE="/tmp/${SESSION_ID}.session"
PID_FILE="/tmp/${SESSION_ID}.pid"
LOG_FILE="/tmp/${SESSION_ID}.log"

if [ ! -f "$SESSION_FILE" ]; then
    echo "Error: Session not found: $SESSION_ID"
    exit 1
fi

# Parse session info (simple grep/sed approach)
URL=$(grep '"url"' "$SESSION_FILE" | sed 's/.*"url": "\([^"]*\)".*/\1/')
OUTPUT_DIR=$(grep '"output_dir"' "$SESSION_FILE" | sed 's/.*"output_dir": "\([^"]*\)".*/\1/')
STARTED_AT=$(grep '"started_at"' "$SESSION_FILE" | sed 's/.*"started_at": "\([^"]*\)".*/\1/')

# Check if process is running
if [ -f "$PID_FILE" ]; then
    PID=$(cat "$PID_FILE")
    if kill -0 "$PID" 2>/dev/null; then
        STATUS="🟢 RUNNING"
        
        # Show progress from log
        if [ -f "$LOG_FILE" ]; then
            echo "$STATUS"
            echo "============"
            echo "Session: $SESSION_ID"
            echo "PID: $PID"
            echo "URL: $URL"
            echo "Output: $OUTPUT_DIR"
            echo "Started: $STARTED_AT"
            echo ""
            echo "Recent progress:"
            tail -5 "$LOG_FILE" | grep -E "(download|progress|ETA)" || tail -3 "$LOG_FILE"
        fi
    else
        STATUS="✅ COMPLETED"
        echo "$STATUS"
        echo "============"
        echo "Session: $SESSION_ID"
        echo "URL: $URL"
        echo "Output: $OUTPUT_DIR"
        echo "Started: $STARTED_AT"
        echo ""
        
        # Show downloaded files
        echo "Downloaded files:"
        ls -lh "$OUTPUT_DIR"/*.{mp4,mkv,webm,mp3} 2>/dev/null | tail -5 || echo "No video files found in $OUTPUT_DIR"
        
        # Cleanup
        rm -f "$SESSION_FILE" "$PID_FILE" "$LOG_FILE"
    fi
else
    echo "⚠️  Session info incomplete"
fi
```

### scripts/download.sh

```shell
#!/bin/bash
# video-download-faas/scripts/download.sh
# Start video download in background and return immediately

set -e

URL="$1"
OUTPUT_DIR="${2:-$HOME/Downloads}"
SESSION_NAME="video_dl_$(date +%s)_$$"

if [ -z "$URL" ]; then
    echo "Error: URL required"
    echo "Usage: download.sh <URL> [output_directory]"
    exit 1
fi

# Create output directory if not exists
mkdir -p "$OUTPUT_DIR"

# Generate unique session file
SESSION_FILE="/tmp/${SESSION_NAME}.session"
PID_FILE="/tmp/${SESSION_NAME}.pid"
LOG_FILE="/tmp/${SESSION_NAME}.log"

# Start download in background with nohup
# Force MP4 output format
nohup yt-dlp \
    --no-warnings \
    --progress \
    --format "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best" \
    --merge-output-format mp4 \
    --recode-video mp4 \
    -o "${OUTPUT_DIR}/%(title)s.%(ext)s" \
    "$URL" > "$LOG_FILE" 2>&1 &

# Save PID
PID=$!
echo $PID > "$PID_FILE"

# Save session info
cat > "$SESSION_FILE" <<EOF
{
  "session_id": "$SESSION_NAME",
  "pid": $PID,
  "url": "$URL",
  "output_dir": "$OUTPUT_DIR",
  "log_file": "$LOG_FILE",
  "pid_file": "$PID_FILE",
  "status": "running",
  "started_at": "$(date -u +"%Y-%m-%dT%H:%M:%SZ")"
}
EOF

# Return immediately with session info
echo "✅ Download started in background"
echo ""
echo "Session ID: $SESSION_NAME"
echo "PID: $PID"
echo "Log: $LOG_FILE"
echo ""
echo "To check status: check-status.sh $SESSION_NAME"
echo "To kill: kill-download.sh $SESSION_NAME"
```

### scripts/kill-download.sh

```shell
#!/bin/bash
# video-download-faas/scripts/kill-download.sh
# Kill background video download process

SESSION_ID="$1"
FORCE="${2:-false}"

if [ -z "$SESSION_ID" ]; then
    echo "Error: Session ID required"
    echo "Usage: kill-download.sh <session_id> [--force]"
    echo ""
    echo "Active sessions:"
    for pid_file in /tmp/video_dl_*.pid; do
        if [ -f "$pid_file" ]; then
            SESSION_NAME=$(basename "$pid_file" .pid)
            PID=$(cat "$pid_file")
            if kill -0 "$PID" 2>/dev/null; then
                echo "  - $SESSION_NAME (PID: $PID)"
            fi
        fi
    done
    exit 1
fi

SESSION_FILE="/tmp/${SESSION_ID}.session"
PID_FILE="/tmp/${SESSION_ID}.pid"
LOG_FILE="/tmp/${SESSION_ID}.log"

if [ ! -f "$PID_FILE" ]; then
    echo "Error: Process not found for session: $SESSION_ID"
    exit 1
fi

PID=$(cat "$PID_FILE")

# Check if process exists
if ! kill -0 "$PID" 2>/dev/null; then
    echo "Process already terminated (PID: $PID)"
    rm -f "$SESSION_FILE" "$PID_FILE" "$LOG_FILE"
    exit 0
fi

echo "Stopping download process..."
echo "Session: $SESSION_ID"
echo "PID: $PID"

if [ "$FORCE" = "--force" ]; then
    # Force kill
    kill -9 "$PID" 2>/dev/null
    echo "✅ Force killed process $PID"
else
    # Graceful kill
    kill "$PID" 2>/dev/null
    sleep 2
    
    # Check if still running
    if kill -0 "$PID" 2>/dev/null; then
        echo "Process still running, forcing kill..."
        kill -9 "$PID" 2>/dev/null
    fi
    echo "✅ Process stopped"
fi

# Cleanup
rm -f "$SESSION_FILE" "$PID_FILE" "$LOG_FILE"

echo ""
echo "Session cleaned up"
```

