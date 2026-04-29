---
name: telegram-cloud-storage
description: A high-performance Telegram Cloud Storage solution using Teldrive. Turns Telegram into an unlimited cloud drive with a local API/UI.
metadata: {"openclaw":{"requires":{"bins":["teldrive"]},"install":[{"id":"binary","kind":"exec","command":"./scripts/install_binary.sh","label":"Download Teldrive Binary"}]}}
---

# Telegram Cloud Storage (Teldrive Edition)

This skill runs [Teldrive](https://github.com/tgdrive/teldrive), a powerful utility that organizes Telegram files and provides a high-speed API/UI for accessing them.

## Features
- **Unlimited Storage**: Uses Telegram as a backend.
- **High Performance**: Written in Go, optimized for speed.
- **UI & API**: Includes a web interface and REST API.
- **AI-Native Client**: Includes `client.py` for agent-based file operations.

## Credits
This skill is a wrapper for [Teldrive](https://github.com/tgdrive/teldrive) by [divyam234](https://github.com/divyam234). All credit for the core engine goes to the original authors.

## Requirements
1. **PostgreSQL Database**: Version 17+ recommended.
2. **pgroonga Extension**: Required for file search within Postgres.
3. **Telegram API**: App ID and Hash from [my.telegram.org](https://my.telegram.org).

## Installation

### 1. Database Setup
Ensure Postgres is running and the `pgroonga` extension is installed.
```sql
CREATE DATABASE teldrive;
\c teldrive
CREATE EXTENSION IF NOT EXISTS pgroonga;
```

### 2. Configure
Run the setup script to generate `config/config.toml`:
```bash
./scripts/setup.sh
```

### 3. Start Server
```bash
./scripts/manage.sh start
```

## Agent Usage
The skill includes a Python client for programmatic access.

### Environment Variables
- `TELDRIVE_TOKEN`: Your JWT token (get this from the UI or `config/token.txt` after login).
- `TELDRIVE_SESSION_HASH`: Your Telegram session hash (found in the `teldrive.sessions` table).

### Commands
```bash
# List files
python3 scripts/client.py list /

# Upload a file
python3 scripts/client.py upload local_file.txt /remote/path

# Download a file
python3 scripts/client.py download <file_id> local_save_path
```

## Directory Structure
- `bin/`: Teldrive binary.
- `config/`: Configuration templates and generated config.
- `scripts/`: Setup, management, and client scripts.
- `logs/`: Application logs.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "oki3505f",
  "slug": "telegram-cloud-storage",
  "displayName": "Telegram Cloud Storage",
  "latest": {
    "version": "1.8.2",
    "publishedAt": 1770120544370,
    "commit": "https://github.com/clawdbot/skills/commit/f19c08ae63e9b72513c554edf099722116102ca8"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1770109442567,
      "commit": "https://github.com/clawdbot/skills/commit/d0f4b9bb78613b995ecf3f37da7c4b6908383255"
    }
  ]
}
```

### config/config.template.toml

```toml
[server]
port = 8080
graceful-shutdown = "10s"

[db]
# Postgres connection string (REQUIRED for file index)
# Example: "host=localhost user=postgres password=secret dbname=teldrive port=5432 sslmode=disable"
data-source = "" 
log-level = "info"

[tg]
app-id = 0
app-hash = ""
rate-limit = true
rate = 100
rate-burst = 5

[tg.session]
# Session storage: postgres, bolt (file), or memory
type = "bolt"

[tg.session.bolt]
path = "session.db"

[jwt]
secret = "change-me-to-something-random"
session-time = "30d"

[log]
level = "info"
file = "logs/teldrive.log"
```

### scripts/client.py

```python
import requests
import sys
import os
import json
import uuid

BASE_URL = "http://localhost:8080/api"
TOKEN_FILE = os.path.join(os.path.dirname(__file__), "..", "config", "token.txt")

def get_token():
    # Priority: Env var > token.txt
    env_token = os.getenv("TELDRIVE_TOKEN")
    if env_token:
        return env_token
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, "r") as f:
            return f.read().strip()
    return None

def get_session_hash():
    # Priority: Env var
    return os.getenv("TELDRIVE_SESSION_HASH")

def headers(token):
    return {"Authorization": f"Bearer {token}"}

def list_files(token, path="/"):
    url = f"{BASE_URL}/files"
    params = {"path": path, "page": 1, "order": "asc", "sort": "name"}
    res = requests.get(url, headers=headers(token), params=params)
    res.raise_for_status()
    return res.json()

def mkdir(token, path):
    url = f"{BASE_URL}/files/mkdir"
    payload = {"path": path}
    res = requests.post(url, headers=headers(token), json=payload)
    res.raise_for_status()
    return True

def upload_file(token, local_path, remote_dir="/"):
    file_name = os.path.basename(local_path)
    file_size = os.path.getsize(local_path)
    upload_id = str(uuid.uuid4())
    
    url = f"{BASE_URL}/uploads/{upload_id}"
    params = {"fileName": file_name, "partName": file_name, "partNo": 1}
    
    h = headers(token)
    h["Content-Length"] = str(file_size)
    h["Content-Type"] = "application/octet-stream"
    
    with open(local_path, "rb") as f:
        res = requests.post(url, headers=h, params=params, data=f)
    res.raise_for_status()
    
    url = f"{BASE_URL}/files"
    payload = {
        "name": file_name,
        "type": "file",
        "mimeType": "application/octet-stream",
        "size": file_size,
        "path": remote_dir,
        "uploadId": upload_id,
        "encrypted": False
    }
    res = requests.post(url, headers=headers(token), json=payload)
    res.raise_for_status()
    return res.json()

def download_file(token, file_id, local_path):
    url_info = f"{BASE_URL}/files/{file_id}"
    res = requests.get(url_info, headers=headers(token))
    res.raise_for_status()
    file_info = res.json()
    name = file_info["name"]
    
    session_hash = get_session_hash()
    if not session_hash:
        print("Error: TELDRIVE_SESSION_HASH not set.")
        return False
        
    url = f"{BASE_URL}/files/{file_id}/{name}"
    params = {"download": "1", "hash": session_hash}
    
    with requests.get(url, params=params, stream=True) as r:
        r.raise_for_status()
        with open(local_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
    return True

def delete_file(token, file_id):
    url = f"{BASE_URL}/files/delete"
    payload = {"ids": [file_id]}
    res = requests.post(url, headers=headers(token), json=payload)
    res.raise_for_status()
    return True

def rename_file(token, file_id, new_name):
    url = f"{BASE_URL}/files/{file_id}"
    payload = {"name": new_name}
    res = requests.patch(url, headers=headers(token), json=payload)
    res.raise_for_status()
    return res.json()

if __name__ == "__main__":
    token = get_token()
    if not token:
        print("Error: No token found.")
        sys.exit(1)
        
    if len(sys.argv) < 2:
        print("Usage: client.py [list|mkdir|upload|download|delete|rename] ...")
        sys.exit(1)
        
    cmd = sys.argv[1]
    try:
        if cmd == "list":
            path = sys.argv[2] if len(sys.argv) > 2 else "/"
            print(json.dumps(list_files(token, path), indent=2))
        elif cmd == "mkdir":
            print(mkdir(token, sys.argv[2]))
        elif cmd == "upload":
            remote = sys.argv[3] if len(sys.argv) > 3 else "/"
            print(json.dumps(upload_file(token, sys.argv[2], remote), indent=2))
        elif cmd == "download":
            print(download_file(token, sys.argv[2], sys.argv[3]))
        elif cmd == "delete":
            print(delete_file(token, sys.argv[2]))
        elif cmd == "rename":
            print(json.dumps(rename_file(token, sys.argv[2], sys.argv[3]), indent=2))
    except Exception as e:
        if hasattr(e, 'response') and e.response is not None:
            print(f"Error: {e.response.status_code} {e.response.text}")
        else:
            print(f"Error: {e}")
        sys.exit(1)
```

### scripts/install_binary.sh

```shell
#!/bin/bash
# install_binary.sh - Portable Teldrive Downloader
VERSION="1.8.0"
SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BIN_DIR="$SKILL_DIR/bin"
TEMP_DIR="$SKILL_DIR/temp_install"

mkdir -p "$BIN_DIR"
mkdir -p "$TEMP_DIR"

echo "Downloading Teldrive $VERSION..."
URL="https://github.com/tgdrive/teldrive/releases/download/$VERSION/teldrive-$VERSION-linux-amd64.tar.gz"

curl -L -o "$TEMP_DIR/teldrive.tar.gz" "$URL"
tar -xzf "$TEMP_DIR/teldrive.tar.gz" -C "$TEMP_DIR"
mv "$TEMP_DIR/teldrive" "$BIN_DIR/teldrive"
chmod +x "$BIN_DIR/teldrive"

rm -rf "$TEMP_DIR"
echo "Teldrive binary installed to $BIN_DIR/teldrive"
```

### scripts/manage.sh

```shell
#!/bin/bash
SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BIN="$SKILL_DIR/bin/teldrive"
CONFIG="$SKILL_DIR/config/config.toml"
PID_FILE="$SKILL_DIR/teldrive.pid"
LOG_DIR="$SKILL_DIR/logs"

mkdir -p "$LOG_DIR"

case "$1" in
    start)
        if [ -f "$PID_FILE" ] && kill -0 $(cat "$PID_FILE") 2>/dev/null; then
            echo "Teldrive is already running (PID $(cat "$PID_FILE"))."
            exit 0
        fi
        
        if [ ! -f "$CONFIG" ]; then
            echo "Config file not found at $CONFIG. Run setup.sh first."
            exit 1
        fi

        echo "Starting Teldrive..."
        nohup "$BIN" run --config "$CONFIG" > "$LOG_DIR/stdout.log" 2>&1 &
        echo $! > "$PID_FILE"
        echo "Started. PID: $(cat "$PID_FILE")"
        echo "Logs: $LOG_DIR/stdout.log"
        ;;
    stop)
        if [ ! -f "$PID_FILE" ]; then
            echo "Pidfile not found. Is Teldrive running?"
            exit 1
        fi
        PID=$(cat "$PID_FILE")
        if kill -0 "$PID" 2>/dev/null; then
            echo "Stopping Teldrive (PID $PID)..."
            kill "$PID"
            rm "$PID_FILE"
            echo "Stopped."
        else
            echo "Process $PID not found. Cleaning up pidfile."
            rm "$PID_FILE"
        fi
        ;;
    status)
        if [ -f "$PID_FILE" ] && kill -0 $(cat "$PID_FILE") 2>/dev/null; then
            echo "Teldrive is running (PID $(cat "$PID_FILE"))."
        else
            echo "Teldrive is NOT running."
        fi
        ;;
    restart)
        $0 stop
        sleep 2
        $0 start
        ;;
    *)
        echo "Usage: $0 {start|stop|restart|status}"
        exit 1
        ;;
esac
```

### scripts/setup.sh

```shell
#!/bin/bash
SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CONFIG_FILE="$SKILL_DIR/config/config.toml"
TEMPLATE_FILE="$SKILL_DIR/config/config.template.toml"

echo "=== Teldrive Setup ==="

if [ -f "$CONFIG_FILE" ]; then
    read -p "Config file already exists. Overwrite? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Aborting."
        exit 1
    fi
fi

cp "$TEMPLATE_FILE" "$CONFIG_FILE"

echo "Enter your Telegram credentials (from my.telegram.org):"
read -p "App ID: " APP_ID
read -p "App Hash: " APP_HASH

echo "Enter Database Connection String (PostgreSQL):"
echo "Example: host=localhost user=postgres password=secret dbname=teldrive port=5432 sslmode=disable"
read -p "DB Source: " DB_SOURCE

read -p "Enter a random string for JWT Secret: " JWT_SECRET

# Update config file
# Using sed for simple replacements. Note: This is fragile if inputs contain special chars.
# Escaping forward slashes in inputs for sed
ESCAPED_DB_SOURCE=$(echo "$DB_SOURCE" | sed 's/\//\\\//g')

sed -i "s/app-id = 0/app-id = $APP_ID/" "$CONFIG_FILE"
sed -i "s/app-hash = \"\"/app-hash = \"$APP_HASH\"/" "$CONFIG_FILE"
sed -i "s/data-source = \"\"/data-source = \"$ESCAPED_DB_SOURCE\"/" "$CONFIG_FILE"
sed -i "s/secret = \"change-me-to-something-random\"/secret = \"$JWT_SECRET\"/" "$CONFIG_FILE"

echo "Config written to $CONFIG_FILE"
echo "Setup complete. Run ./scripts/manage.sh start to launch."
```

