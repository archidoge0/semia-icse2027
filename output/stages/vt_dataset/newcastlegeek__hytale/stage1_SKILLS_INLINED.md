# Hytale Server Skill

Manage a local Hytale dedicated server using the official downloader and screen.

## Requirements
- Java 21+ (Installed)
- Screen (Installed)
- Hytale Downloader (User must provide)
- Credentials (User must provide `hytale-downloader-credentials.json` in `~/hytale_server`)

## Setup

1. **Download the Hytale Downloader:**
   - Get the zip from: `https://downloader.hytale.com/hytale-downloader.zip`
   - Unzip it and place `hytale-downloader-linux-amd64` in `~/hytale_server/`.
   - Make it executable: `chmod +x ~/hytale_server/hytale-downloader-linux-amd64`

2. **Add Credentials:**
   - Place your `hytale-downloader-credentials.json` in `~/hytale_server/`.

## Commands

### `hytale start`
Starts the server in a detached screen session.
- **Run:** `/home/clawd/.npm-global/lib/node_modules/clawdbot/skills/hytale/hytale.sh start`

### `hytale stop`
Gracefully stops the server.
- **Run:** `/home/clawd/.npm-global/lib/node_modules/clawdbot/skills/hytale/hytale.sh stop`

### `hytale update`
Downloads or updates the server files using the Hytale Downloader.
- **Run:** `/home/clawd/.npm-global/lib/node_modules/clawdbot/skills/hytale/hytale.sh update`

### `hytale status`
Checks if the server process is running.
- **Run:** `/home/clawd/.npm-global/lib/node_modules/clawdbot/skills/hytale/hytale.sh status`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "newcastlegeek",
  "slug": "hytale",
  "displayName": "Hytale Server",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769545340260,
    "commit": "https://github.com/clawdbot/skills/commit/1af95a581709da5e50c7d958c949680e676399a9"
  },
  "history": []
}
```

### hytale.sh

```shell
#!/bin/bash
SKILL_DIR="$(dirname "$(realpath "$0")")"
SERVER_DIR="$HOME/hytale_server"
DOWNLOADER="$SERVER_DIR/hytale-downloader"
SCREEN_NAME="hytale"
JAR_NAME="hytale-server.jar"
DOWNLOAD_URL="https://downloader.hytale.com/hytale-downloader.zip"

mkdir -p "$SERVER_DIR"

case "$1" in
  start)
    if screen -list | grep -q "$SCREEN_NAME"; then
      echo "Server is already running."
    else
      echo "Starting Hytale server..."
      cd "$SERVER_DIR"
      if [ ! -f "$JAR_NAME" ]; then
        echo "Error: $JAR_NAME not found in $SERVER_DIR."
        echo "Please run 'hytale update' to download server files."
        exit 1
      fi
      # Default 4GB RAM, can be adjusted
      screen -dmS "$SCREEN_NAME" java -Xmx4G -jar "$JAR_NAME"
      echo "Server started in screen session '$SCREEN_NAME'."
    fi
    ;;
  stop)
    if screen -list | grep -q "$SCREEN_NAME"; then
      echo "Stopping server..."
      screen -S "$SCREEN_NAME" -X stuff "stop^M"
      echo "Stop command sent."
    else
      echo "Server is not running."
    fi
    ;;
  update)
    echo "Checking for Hytale Downloader..."
    
    # Check if downloader exists in server dir; if not, check for the linux binary specifically if user unzipped it
    if [ ! -f "$DOWNLOADER" ]; then
        # Try to find the linux binary if the generic name isn't there
        if [ -f "$SERVER_DIR/hytale-downloader-linux-amd64" ]; then
            DOWNLOADER="$SERVER_DIR/hytale-downloader-linux-amd64"
        else
            echo "Error: Hytale Downloader not found in $SERVER_DIR."
            echo "Please download it from: $DOWNLOAD_URL"
            echo "Unzip it and place the binary (hytale-downloader-linux-amd64) in $SERVER_DIR"
            echo "Make sure to mark it executable: chmod +x $SERVER_DIR/hytale-downloader-linux-amd64"
            exit 1
        fi
    fi

    echo "Running Hytale Downloader..."
    cd "$SERVER_DIR"
    
    # Use explicit credentials file if present
    CRED_ARG=""
    if [ -f "hytale-downloader-credentials.json" ]; then
        CRED_ARG="-credentials-path hytale-downloader-credentials.json"
    fi

    chmod +x "$DOWNLOADER"
    "$DOWNLOADER" -download-path "$SERVER_DIR" $CRED_ARG
    ;;
  status)
    if screen -list | grep -q "$SCREEN_NAME"; then
      PID=$(screen -list | grep "$SCREEN_NAME" | cut -d. -f1 | awk '{print $1}')
      echo "Server is ONLINE (PID: $PID)."
    else
      echo "Server is OFFLINE."
    fi
    ;;
  console)
    echo "To attach manually: screen -r $SCREEN_NAME"
    ;;
  *)
    echo "Usage: $0 {start|stop|update|status}"
    exit 1
    ;;
esac
```

