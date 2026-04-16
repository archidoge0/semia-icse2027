---
name: jellyseerr
description: Request movies and TV shows through Jellyseerr. Use when the user wants to add media to their Plex/Jellyfin server, search for content availability, or manage media requests.
---

# Jellyseerr

Request movies and TV shows through your Jellyseerr server for automated downloading to Plex/Jellyfin.

## Setup

Configure your Jellyseerr server:

```bash
scripts/setup.sh
```

You'll need:
- Jellyseerr server URL
- API key (from Jellyseerr Settings > General)

## Usage

Request a movie:
```bash
scripts/request_movie.py "Movie Name"
```

Request a TV show:
```bash
scripts/request_tv.py "TV Show Name"
```

Search for content:
```bash
scripts/search.py "Content Name"
```

## Examples

Request a movie:
```bash
scripts/request_movie.py "The Matrix"
```

Request a TV show (entire series):
```bash
scripts/request_tv.py "Breaking Bad"
```

Request specific TV season:
```bash
scripts/request_tv.py "Breaking Bad" --season 1
```

## Automatic Availability Notifications

Get notified when your requested content becomes available.

### Webhooks (Recommended)

For instant notifications, set up webhook integration. See [references/WEBHOOK_SETUP.md](references/WEBHOOK_SETUP.md) for the complete guide.

Quick setup:
```bash
scripts/install_service.sh  # Run with sudo
```

Then configure Jellyseerr to send webhooks to `http://YOUR_IP:8384/`

### Polling (Alternative)

For environments where webhooks aren't available, use cron-based polling:

```bash
crontab -l > /tmp/cron_backup.txt
echo "* * * * * $(pwd)/scripts/auto_monitor.sh" >> /tmp/cron_backup.txt
crontab /tmp/cron_backup.txt
```

Check pending requests:
```bash
scripts/track_requests.py
```

## Configuration

Edit `~/.config/jellyseerr/config.json`:
```json
{
  "server_url": "https://jellyseerr.yourdomain.com",
  "api_key": "your-api-key",
  "auto_approve": true
}
```

## API Reference

See [references/api.md](references/api.md) for Jellyseerr API documentation.

## [Additional Markdown]

### references/WEBHOOK_SETUP.md

# Jellyseerr Webhook Setup Guide

This guide will help you set up instant notifications from Jellyseerr using webhooks instead of polling.

## Benefits

- **Instant notifications** - Get notified immediately when media becomes available
- **Lower API usage** - No need to poll every few minutes
- **More reliable** - Direct push notifications from Jellyseerr

## Step 1: Install the Webhook Server

Run the setup script to create a systemd service:

```bash
cd /home/clawd/clawd/skills/jellyseerr
./scripts/setup_webhook.sh 8384
```

This will:
- Create a systemd service running on port 8384
- Start the service automatically
- Configure it to restart on failure

## Step 2: Configure Jellyseerr

### Get Your Server IP

```bash
hostname -I | awk '{print $1}'
```

### Configure Webhook in Jellyseerr

1. Open Jellyseerr web interface
2. Go to **Settings** → **Notifications** → **Webhook**
3. Click **Enable** toggle
4. Set **Webhook URL** to: `http://YOUR_IP:8384/`
   (Replace YOUR_IP with your server's IP address)

### Set JSON Payload Template

In the **JSON Payload** field, use this base64-encoded template:

```
eyJub3RpZmljYXRpb25fdHlwZSI6Int7bm90aWZpY2F0aW9uX3R5cGV9fSIsInN1YmplY3QiOiJ7e3N1YmplY3R9fSIsIm1lc3NhZ2UiOiJ7e21lc3NhZ2V9fSIsIm1lZGlhX3R5cGUiOiJ7e21lZGlhX3R5cGV9fSIsIm1lZGlhX3RtZGJpZCI6Int7bWVkaWFfdG1kYmlkfX0ifQ==
```

This decodes to:
```json
{
  "notification_type": "{{notification_type}}",
  "subject": "{{subject}}",
  "message": "{{message}}",
  "media_type": "{{media_type}}",
  "media_tmdbid": "{{media_tmdbid}}"
}
```

### Enable Notification Types

Under **Notification Types**, enable:
- ✅ **Media Available**

You can optionally enable other types if you want notifications for:
- Media Requested
- Media Approved
- Media Failed
- etc.

### Test and Save

1. Click **Test** button to send a test notification
2. Check the webhook server logs: `sudo journalctl -u jellyseerr-webhook -f`
3. If successful, click **Save Changes**

## Step 3: Configure Telegram Chat ID (Optional)

If not already configured, add your Telegram chat ID to the config:

```bash
config_file="$HOME/.config/jellyseerr/config.json"
jq '. + {"telegram_chat_id": "YOUR_CHAT_ID"}' "$config_file" > "$config_file.tmp" && mv "$config_file.tmp" "$config_file"
```

Or set it as an environment variable:
```bash
export TELEGRAM_CHAT_ID="YOUR_CHAT_ID"
```

## Verification

### Check Service Status

```bash
sudo systemctl status jellyseerr-webhook
```

### View Live Logs

```bash
sudo journalctl -u jellyseerr-webhook -f
```

### Test a Request

1. Request a movie in Jellyseerr
2. Watch the webhook logs
3. When it becomes available, you should see:
   - Webhook received in logs
   - Notification queued
   - Message sent to Telegram (on next heartbeat or immediately if you trigger it)

## Troubleshooting

### Service won't start

Check logs:
```bash
sudo journalctl -u jellyseerr-webhook -n 50
```

### Webhook not receiving requests

1. Verify firewall allows port 8384:
   ```bash
   sudo ufw allow 8384/tcp
   ```

2. Test locally:
   ```bash
   curl -X POST http://localhost:8384/ \
     -H "Content-Type: application/json" \
     -d '{"notification_type":"TEST","subject":"Test Movie"}'
   ```

### Notifications not being sent

Check if notifications are queued:
```bash
cat ~/.cache/jellyseerr/pending_notifications.json
```

If they exist but aren't being sent, trigger a manual send or wait for the next heartbeat.

## Maintenance

### Restart Service

```bash
sudo systemctl restart jellyseerr-webhook
```

### Stop Service

```bash
sudo systemctl stop jellyseerr-webhook
```

### Uninstall Service

```bash
sudo systemctl stop jellyseerr-webhook
sudo systemctl disable jellyseerr-webhook
sudo rm /etc/systemd/system/jellyseerr-webhook.service
sudo systemctl daemon-reload
```

## Migration from Polling

If you were using the old polling method:

1. Remove cron job (if any):
   ```bash
   crontab -l | grep -v jellyseerr | crontab -
   ```

2. Clear HEARTBEAT.md (it's now just comments)

3. Set up webhook as described above

The new system is more efficient and provides instant notifications!

### references/api.md

# Jellyseerr API Reference

## Base URL

```
https://your-jellyseerr-server.com/api/v1
```

## Authentication

Use API key in header:
```
X-Api-Key: your-api-key
```

## Key Endpoints

### Search

```
GET /search?query={query}
```

Returns movies and TV shows matching the query.

**Response:**
```json
{
  "results": [
    {
      "id": 12345,
      "mediaType": "movie" | "tv",
      "title": "Movie Title",
      "name": "TV Show Name",
      "releaseDate": "2020-01-01",
      "firstAirDate": "2020-01-01",
      "overview": "Description",
      "mediaInfo": {
        "status": 0-5
      }
    }
  ]
}
```

### Request Media

```
POST /request
Content-Type: application/json
```

**Movie Request:**
```json
{
  "mediaId": 12345,
  "mediaType": "movie"
}
```

**TV Request (all seasons):**
```json
{
  "mediaId": 12345,
  "mediaType": "tv",
  "seasons": "all"
}
```

**TV Request (specific seasons):**
```json
{
  "mediaId": 12345,
  "mediaType": "tv",
  "seasons": [1, 2, 3]
}
```

### Media Status Codes

- 0: NOT_REQUESTED
- 1: PENDING
- 2: PROCESSING
- 3: PARTIALLY_AVAILABLE
- 4: AVAILABLE
- 5: AVAILABLE (alternative)

### Get Status

```
GET /status
```

Returns server status and version info.

## Rate Limits

Standard rate limits apply. Be respectful with API usage.

## Documentation

Full API docs: https://github.com/Fallenbagel/jellyseerr


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ericrosenberg",
  "slug": "jellyseerr",
  "displayName": "Jellyseerr",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769385410166,
    "commit": "https://github.com/clawdbot/skills/commit/6e34bf28e6f1a0f1e242cf426beb2d4a224e788b"
  },
  "history": []
}
```

### scripts/auto_monitor.sh

```shell
#!/bin/bash
# Automatically monitor Jellyseerr requests and notify when available

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_FILE="$HOME/.cache/jellyseerr/monitor.log"

mkdir -p "$(dirname "$LOG_FILE")"

echo "[$(date)] Checking Jellyseerr availability..." >> "$LOG_FILE"

# Make sure scripts are executable
chmod +x "$SCRIPT_DIR"/*.py

# Run monitoring
OUTPUT=$("$SCRIPT_DIR/monitor_availability.py" 2>&1)
EXIT_CODE=$?

if [ $EXIT_CODE -ne 0 ]; then
    echo "[$(date)] Error: $OUTPUT" >> "$LOG_FILE"
    exit 1
fi

echo "$OUTPUT" >> "$LOG_FILE"

# Check for newly available items
AVAILABLE_COUNT=$(echo "$OUTPUT" | grep "^NOTIFY:" | wc -l)

if [ "$AVAILABLE_COUNT" -gt 0 ]; then
    echo "[$(date)] $AVAILABLE_COUNT item(s) became available!" >> "$LOG_FILE"
    
    # Extract notifications and send messages
    echo "$OUTPUT" | grep "^NOTIFY:" | while read -r line; do
        MESSAGE="${line#NOTIFY: }"
        echo "[$(date)] Sending notification: $MESSAGE" >> "$LOG_FILE"
        
        # TODO: Send via Clawdbot message tool
        # For now, just log it
    done
fi

echo "[$(date)] Monitoring check complete" >> "$LOG_FILE"
```

### scripts/install_service.sh

```shell
#!/bin/bash
# Install Jellyseerr webhook as a systemd service
# Run this with: sudo bash install_service.sh

set -e

SERVICE_NAME="jellyseerr-webhook"
SCRIPT_DIR="/home/clawd/clawd/skills/jellyseerr/scripts"
PORT="8384"
USER="clawd"

echo "Creating systemd service file..."

cat > /etc/systemd/system/${SERVICE_NAME}.service << EOF
[Unit]
Description=Jellyseerr Webhook Receiver
After=network.target

[Service]
Type=simple
User=${USER}
WorkingDirectory=${SCRIPT_DIR}
ExecStart=/usr/bin/python3 ${SCRIPT_DIR}/webhook_server.py ${PORT}
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

echo "Reloading systemd daemon..."
systemctl daemon-reload

echo "Enabling service to start on boot..."
systemctl enable ${SERVICE_NAME}

echo "Starting service..."
systemctl start ${SERVICE_NAME}

echo ""
echo "✓ Service installed and started!"
echo ""
echo "Useful commands:"
echo "  Status:  sudo systemctl status ${SERVICE_NAME}"
echo "  Logs:    sudo journalctl -u ${SERVICE_NAME} -f"
echo "  Restart: sudo systemctl restart ${SERVICE_NAME}"
echo "  Stop:    sudo systemctl stop ${SERVICE_NAME}"
echo ""
echo "Webhook URL: http://$(hostname -I | awk '{print $1}'):${PORT}/"
```

### scripts/monitor_availability.py

```python
#!/usr/bin/env python3
"""
Monitor pending Jellyseerr requests and notify when available.
"""
import json
import sys
from pathlib import Path
import requests
from track_requests import get_pending, update_status, remove_request

CONFIG_PATH = Path.home() / ".config" / "jellyseerr" / "config.json"

def load_config():
    if not CONFIG_PATH.exists():
        print("Error: Configuration not found.", file=sys.stderr)
        sys.exit(1)
    
    with open(CONFIG_PATH) as f:
        return json.load(f)

def check_media_status(config, media_id, media_type):
    """Check the status of a media item."""
    url = f"{config['server_url']}/api/v1/{media_type}/{media_id}"
    headers = {'X-Api-Key': config['api_key']}
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        # Get status from mediaInfo
        media_info = data.get('mediaInfo')
        if media_info:
            status = media_info.get('status', 0)
            status_text = {
                0: "NOT_REQUESTED",
                1: "PENDING",
                2: "PROCESSING",
                3: "PARTIALLY_AVAILABLE",
                4: "AVAILABLE",
                5: "AVAILABLE"
            }.get(status, "UNKNOWN")
            return status_text, status >= 4
        
        return "UNKNOWN", False
    
    except Exception as e:
        print(f"Error checking {media_type} {media_id}: {e}", file=sys.stderr)
        return "ERROR", False

def send_notification(title, media_type, channel='telegram', chat_id=None):
    """Send notification that content is available."""
    import json
    from pathlib import Path
    
    media_icon = "🎬" if media_type == "movie" else "📺"
    message = f"{media_icon} **{title} is now available!**\n\nYour requested {'movie' if media_type == 'movie' else 'TV show'} is ready to watch on Plex/Jellyfin. Enjoy! 🥚"
    
    # Print for logging
    print(f"NOTIFY: {message}")
    
    # Write to notification queue file for Clawdbot to pick up
    notify_file = Path.home() / ".cache" / "jellyseerr" / "pending_notifications.json"
    notify_file.parent.mkdir(parents=True, exist_ok=True)
    
    notifications = []
    if notify_file.exists():
        with open(notify_file) as f:
            notifications = json.load(f)
    
    notifications.append({
        'title': title,
        'media_type': media_type,
        'message': message,
        'channel': channel,
        'chat_id': chat_id,
        'timestamp': __import__('datetime').datetime.now().isoformat()
    })
    
    with open(notify_file, 'w') as f:
        json.dump(notifications, f, indent=2)
    
    print(f"Notification queued to: {notify_file}")

def should_check_now(requested_at):
    """Determine if we should check this item based on age."""
    from datetime import datetime, timedelta
    
    requested_time = datetime.fromisoformat(requested_at)
    age = datetime.now() - requested_time
    
    # Within first hour: always check (called every minute)
    if age < timedelta(hours=1):
        return True
    
    # After 1 hour: only check on the hour
    # This function is called every minute, so check if current minute is 0
    return datetime.now().minute == 0

def main():
    config = load_config()
    pending = get_pending()
    
    if not pending:
        print("No pending requests to check")
        return
    
    # Filter to only items that should be checked now
    items_to_check = []
    for item in pending:
        if item.get('status') == 'AVAILABLE':
            continue  # Skip already available items
        
        if should_check_now(item['requested_at']):
            items_to_check.append(item)
    
    if not items_to_check:
        print("No items need checking at this time")
        return
    
    print(f"Checking {len(items_to_check)} pending request(s)...")
    
    newly_available = []
    
    for item in items_to_check:
        media_id = item['media_id']
        media_type = item['media_type']
        title = item['title']
        current_status = item.get('status', 'PENDING')
        
        print(f"  Checking: {title} ({media_type})")
        
        new_status, is_available = check_media_status(config, media_id, media_type)
        
        if new_status != current_status:
            print(f"    Status changed: {current_status} -> {new_status}")
            update_status(media_id, media_type, new_status)
        
        if is_available and current_status != "AVAILABLE":
            print(f"    ✓ Now available!")
            newly_available.append(item)
    
    # Send notifications for newly available content
    for item in newly_available:
        send_notification(
            item['title'], 
            item['media_type'],
            item.get('channel', 'telegram'),
            item.get('chat_id')
        )
        # Keep in tracking but mark as notified
        update_status(item['media_id'], item['media_type'], "AVAILABLE")
    
    if newly_available:
        print(f"\n{len(newly_available)} item(s) became available!")
    else:
        print("\nNo new content available yet")

if __name__ == '__main__':
    main()
```

### scripts/request_movie.py

```python
#!/usr/bin/env python3
"""
Request a movie through Jellyseerr.
"""
import json
import sys
from pathlib import Path
import requests
from track_requests import add_request

CONFIG_PATH = Path.home() / ".config" / "jellyseerr" / "config.json"

def load_config():
    if not CONFIG_PATH.exists():
        print("Error: Configuration not found. Run scripts/setup.sh first.", file=sys.stderr)
        sys.exit(1)
    
    with open(CONFIG_PATH) as f:
        return json.load(f)

def search_movie(config, query):
    """Search for a movie."""
    import urllib.parse
    # Jellyseerr requires %20 encoding for spaces, not +
    encoded_query = urllib.parse.quote(query, safe='')
    url = f"{config['server_url']}/api/v1/search?query={encoded_query}"
    headers = {'X-Api-Key': config['api_key']}
    
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    
    results = response.json().get('results', [])
    
    # Filter for movies only
    movies = [r for r in results if r.get('mediaType') == 'movie']
    return movies

def request_movie(config, tmdb_id):
    """Submit a movie request."""
    url = f"{config['server_url']}/api/v1/request"
    headers = {
        'X-Api-Key': config['api_key'],
        'Content-Type': 'application/json'
    }
    
    data = {
        'mediaId': tmdb_id,
        'mediaType': 'movie'
    }
    
    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()
    
    return response.json()

def main():
    import argparse
    parser = argparse.ArgumentParser(description='Request a movie')
    parser.add_argument('title', nargs='+', help='Movie title')
    parser.add_argument('--auto', action='store_true', help='Auto-select first result')
    args = parser.parse_args()
    
    title = ' '.join(args.title)
    config = load_config()
    
    print(f"Searching for movie: {title}")
    movies = search_movie(config, title)
    
    if not movies:
        print("No movies found")
        sys.exit(1)
    
    # Show results
    print(f"\nFound {len(movies)} movie(s):\n")
    for i, movie in enumerate(movies[:5], 1):
        year = movie.get('releaseDate', '')[:4] if movie.get('releaseDate') else ''
        status = movie.get('mediaInfo', {}).get('status', 0) if movie.get('mediaInfo') else 0
        
        status_text = {
            1: "PENDING",
            2: "PROCESSING",
            3: "PARTIALLY_AVAILABLE",
            4: "AVAILABLE",
            5: "AVAILABLE"
        }.get(status, "NOT_REQUESTED")
        
        print(f"{i}. {movie['title']} ({year})")
        print(f"   Status: {status_text}")
        if status >= 4:
            print(f"   ⚠️  Already available!")
        print()
    
    # Select movie
    if args.auto:
        selection = 1
    else:
        try:
            selection = int(input("Select movie number (or 0 to cancel): "))
            if selection == 0:
                print("Cancelled")
                sys.exit(0)
        except (ValueError, EOFError):
            print("Cancelled")
            sys.exit(0)
    
    if selection < 1 or selection > len(movies):
        print("Invalid selection")
        sys.exit(1)
    
    selected = movies[selection - 1]
    
    # Check if already available
    status = selected.get('mediaInfo', {}).get('status', 0) if selected.get('mediaInfo') else 0
    if status >= 4:
        print(f"\n⚠️  {selected['title']} is already available!")
        sys.exit(0)
    
    # Submit request
    print(f"\nRequesting: {selected['title']} ({selected.get('releaseDate', '')[:4]})")
    
    try:
        result = request_movie(config, selected['id'])
        print(f"✓ Request submitted successfully!")
        print(f"  Request ID: {result.get('id')}")
        if config.get('auto_approve'):
            print(f"  Status: Auto-approved for download")
        
        # Add to tracking for availability notifications
        add_request(selected['id'], 'movie', selected['title'])
        print(f"  📬 You'll be notified when it's available!")
        
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 409:
            print(f"⚠️  This movie has already been requested")
        else:
            raise

if __name__ == '__main__':
    main()
```

### scripts/request_tv.py

```python
#!/usr/bin/env python3
"""
Request a TV show through Jellyseerr.
"""
import json
import sys
from pathlib import Path
import requests
from track_requests import add_request

CONFIG_PATH = Path.home() / ".config" / "jellyseerr" / "config.json"

def load_config():
    if not CONFIG_PATH.exists():
        print("Error: Configuration not found. Run scripts/setup.sh first.", file=sys.stderr)
        sys.exit(1)
    
    with open(CONFIG_PATH) as f:
        return json.load(f)

def search_tv(config, query):
    """Search for a TV show."""
    import urllib.parse
    # Jellyseerr requires %20 encoding for spaces, not +
    encoded_query = urllib.parse.quote(query, safe='')
    url = f"{config['server_url']}/api/v1/search?query={encoded_query}"
    headers = {'X-Api-Key': config['api_key']}
    
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    
    results = response.json().get('results', [])
    
    # Filter for TV shows only
    shows = [r for r in results if r.get('mediaType') == 'tv']
    return shows

def request_tv(config, tmdb_id, seasons=None):
    """Submit a TV show request."""
    url = f"{config['server_url']}/api/v1/request"
    headers = {
        'X-Api-Key': config['api_key'],
        'Content-Type': 'application/json'
    }
    
    data = {
        'mediaId': tmdb_id,
        'mediaType': 'tv',
        'seasons': seasons or 'all'
    }
    
    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()
    
    return response.json()

def main():
    import argparse
    parser = argparse.ArgumentParser(description='Request a TV show')
    parser.add_argument('title', nargs='+', help='TV show title')
    parser.add_argument('--season', type=int, help='Specific season number')
    parser.add_argument('--auto', action='store_true', help='Auto-select first result')
    args = parser.parse_args()
    
    title = ' '.join(args.title)
    config = load_config()
    
    print(f"Searching for TV show: {title}")
    shows = search_tv(config, title)
    
    if not shows:
        print("No TV shows found")
        sys.exit(1)
    
    # Show results
    print(f"\nFound {len(shows)} TV show(s):\n")
    for i, show in enumerate(shows[:5], 1):
        name = show.get('name')
        year = show.get('firstAirDate', '')[:4] if show.get('firstAirDate') else ''
        status = show.get('mediaInfo', {}).get('status', 0) if show.get('mediaInfo') else 0
        
        status_text = {
            1: "PENDING",
            2: "PROCESSING",
            3: "PARTIALLY_AVAILABLE",
            4: "AVAILABLE",
            5: "AVAILABLE"
        }.get(status, "NOT_REQUESTED")
        
        print(f"{i}. {name} ({year})")
        print(f"   Status: {status_text}")
        print()
    
    # Select show
    if args.auto:
        selection = 1
    else:
        try:
            selection = int(input("Select show number (or 0 to cancel): "))
            if selection == 0:
                print("Cancelled")
                sys.exit(0)
        except (ValueError, EOFError):
            print("Cancelled")
            sys.exit(0)
    
    if selection < 1 or selection > len(shows):
        print("Invalid selection")
        sys.exit(1)
    
    selected = shows[selection - 1]
    
    # Determine seasons to request
    seasons_to_request = None
    if args.season:
        seasons_to_request = [args.season]
        print(f"\nRequesting: {selected['name']} - Season {args.season}")
    else:
        print(f"\nRequesting: {selected['name']} (All seasons)")
    
    # Submit request
    try:
        result = request_tv(config, selected['id'], seasons_to_request)
        print(f"✓ Request submitted successfully!")
        print(f"  Request ID: {result.get('id')}")
        if config.get('auto_approve'):
            print(f"  Status: Auto-approved for download")
        
        # Add to tracking for availability notifications
        season_text = f" Season {args.season}" if args.season else ""
        add_request(selected['id'], 'tv', f"{selected['name']}{season_text}")
        print(f"  📬 You'll be notified when it's available!")
        
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 409:
            print(f"⚠️  This show (or season) has already been requested")
        else:
            raise

if __name__ == '__main__':
    main()
```

### scripts/search.py

```python
#!/usr/bin/env python3
"""
Search for movies and TV shows in Jellyseerr.
"""
import json
import sys
from pathlib import Path
import requests

CONFIG_PATH = Path.home() / ".config" / "jellyseerr" / "config.json"

def load_config():
    if not CONFIG_PATH.exists():
        print("Error: Configuration not found. Run scripts/setup.sh first.", file=sys.stderr)
        sys.exit(1)
    
    with open(CONFIG_PATH) as f:
        return json.load(f)

def search_content(config, query):
    """Search for movies and TV shows."""
    import urllib.parse
    # Jellyseerr requires %20 encoding for spaces, not +
    encoded_query = urllib.parse.quote(query, safe='')
    url = f"{config['server_url']}/api/v1/search?query={encoded_query}"
    headers = {'X-Api-Key': config['api_key']}
    
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    
    return response.json()

def format_result(item):
    """Format search result for display."""
    media_type = item.get('mediaType')
    title = item.get('title') or item.get('name')
    year = item.get('releaseDate', '')[:4] if item.get('releaseDate') else item.get('firstAirDate', '')[:4] if item.get('firstAirDate') else ''
    overview = item.get('overview', 'No description available')
    
    # Status info
    status = item.get('mediaInfo', {}).get('status', 0) if item.get('mediaInfo') else 0
    status_text = {
        1: "PENDING",
        2: "PROCESSING", 
        3: "PARTIALLY_AVAILABLE",
        4: "AVAILABLE",
        5: "AVAILABLE"
    }.get(status, "NOT_REQUESTED")
    
    return {
        'id': item.get('id'),
        'type': media_type,
        'title': title,
        'year': year,
        'overview': overview[:100] + '...' if len(overview) > 100 else overview,
        'status': status_text,
        'tmdb_id': item.get('id')
    }

def main():
    if len(sys.argv) < 2:
        print("Usage: search.py <query>", file=sys.stderr)
        sys.exit(1)
    
    query = ' '.join(sys.argv[1:])
    config = load_config()
    
    print(f"Searching for: {query}\n")
    
    results = search_content(config, query)
    items = results.get('results', [])
    
    if not items:
        print("No results found")
        sys.exit(0)
    
    for i, item in enumerate(items[:10], 1):
        result = format_result(item)
        media_icon = "🎬" if result['type'] == 'movie' else "📺"
        
        print(f"{i}. {media_icon} {result['title']} ({result['year']})")
        print(f"   Status: {result['status']}")
        print(f"   {result['overview']}")
        print(f"   TMDB ID: {result['tmdb_id']}")
        print()

if __name__ == '__main__':
    main()
```

### scripts/send_notifications.py

```python
#!/usr/bin/env python3
"""
Process pending notifications and send them via configured method.
This script is meant to be called from Clawdbot context with message tool access.
"""
import json
from pathlib import Path
import sys

NOTIFY_FILE = Path.home() / ".cache" / "jellyseerr" / "pending_notifications.json"

def get_pending_notifications():
    """Get all pending notifications."""
    if not NOTIFY_FILE.exists():
        return []
    
    with open(NOTIFY_FILE) as f:
        return json.load(f)

def clear_notifications():
    """Clear all pending notifications."""
    if NOTIFY_FILE.exists():
        NOTIFY_FILE.unlink()

def main():
    notifications = get_pending_notifications()
    
    if not notifications:
        print("No pending notifications")
        return
    
    print(f"Found {len(notifications)} pending notification(s)")
    
    # Output notifications in a format that can be picked up
    for notif in notifications:
        print(f"SEND_MESSAGE:{notif['message']}")
    
    # Clear after outputting
    clear_notifications()

if __name__ == '__main__':
    main()
```

### scripts/setup.sh

```shell
#!/bin/bash
# Setup Jellyseerr credentials

CONFIG_DIR="$HOME/.config/jellyseerr"
CONFIG_FILE="$CONFIG_DIR/config.json"

mkdir -p "$CONFIG_DIR"

echo "=== Jellyseerr Setup ==="
echo ""

read -p "Enter your Jellyseerr server URL (e.g., https://jellyseerr.domain.com): " SERVER_URL
read -p "Enter your API key: " API_KEY

# Test connection
echo ""
echo "Testing connection..."
STATUS=$(curl -s -o /dev/null -w "%{http_code}" -H "X-Api-Key: $API_KEY" "$SERVER_URL/api/v1/status" 2>/dev/null)

if [ "$STATUS" = "200" ]; then
    echo "✓ Connection successful!"
else
    echo "✗ Connection failed (HTTP $STATUS)"
    echo "Please check your URL and API key"
    exit 1
fi

# Save configuration
cat > "$CONFIG_FILE" << EOF
{
  "server_url": "$SERVER_URL",
  "api_key": "$API_KEY",
  "auto_approve": true
}
EOF

chmod 600 "$CONFIG_FILE"

echo ""
echo "✓ Configuration saved to $CONFIG_FILE"
echo ""
echo "You can now use:"
echo "  ./scripts/search.py \"Movie or TV Show\""
echo "  ./scripts/request_movie.py \"Movie Name\""
echo "  ./scripts/request_tv.py \"TV Show Name\""
```

### scripts/setup_webhook.sh

```shell
#!/bin/bash
# Setup webhook server as a systemd service

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SERVICE_NAME="jellyseerr-webhook"
PORT="${1:-8384}"

# Create systemd service file
sudo tee /etc/systemd/system/${SERVICE_NAME}.service > /dev/null << EOF
[Unit]
Description=Jellyseerr Webhook Receiver
After=network.target

[Service]
Type=simple
User=$USER
WorkingDirectory=$SCRIPT_DIR
ExecStart=/usr/bin/python3 $SCRIPT_DIR/webhook_server.py $PORT
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# Reload systemd and enable service
sudo systemctl daemon-reload
sudo systemctl enable ${SERVICE_NAME}
sudo systemctl start ${SERVICE_NAME}

echo "✓ Webhook server installed and started on port $PORT"
echo ""
echo "Next steps:"
echo "1. Get your server's IP address: hostname -I"
echo "2. In Jellyseerr, go to Settings → Notifications → Webhook"
echo "3. Enable the Webhook agent"
echo "4. Set Webhook URL to: http://YOUR_IP:$PORT/"
echo "5. In JSON Payload, paste the following (base64 encoded):"
echo ""
echo 'eyJub3RpZmljYXRpb25fdHlwZSI6Int7bm90aWZpY2F0aW9uX3R5cGV9fSIsInN1YmplY3QiOiJ7e3N1YmplY3R9fSIsIm1lc3NhZ2UiOiJ7e21lc3NhZ2V9fSIsIm1lZGlhX3R5cGUiOiJ7e21lZGlhX3R5cGV9fSIsIm1lZGlhX3RtZGJpZCI6Int7bWVkaWFfdG1kYmlkfX0ifQ=='
echo ""
echo "6. Enable notification type: Media Available"
echo "7. Test the webhook and Save Changes"
echo ""
echo "Check status: sudo systemctl status ${SERVICE_NAME}"
echo "View logs: sudo journalctl -u ${SERVICE_NAME} -f"
```

### scripts/track_requests.py

```python
#!/usr/bin/env python3
"""
Track and manage pending Jellyseerr requests.
"""
import json
from pathlib import Path
from datetime import datetime

CACHE_DIR = Path.home() / ".cache" / "jellyseerr"
PENDING_FILE = CACHE_DIR / "pending_requests.json"

def ensure_cache_dir():
    """Create cache directory if it doesn't exist."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

def load_pending():
    """Load pending requests from cache."""
    ensure_cache_dir()
    if not PENDING_FILE.exists():
        return []
    
    with open(PENDING_FILE) as f:
        return json.load(f)

def save_pending(pending):
    """Save pending requests to cache."""
    ensure_cache_dir()
    with open(PENDING_FILE, 'w') as f:
        json.dump(pending, f, indent=2)

def add_request(media_id, media_type, title, requested_at=None, channel=None, chat_id=None):
    """Add a new pending request."""
    import os
    
    pending = load_pending()
    
    # Check if already tracking
    for item in pending:
        if item['media_id'] == media_id and item['media_type'] == media_type:
            return  # Already tracking
    
    # Try to get channel info from environment if not provided
    if not channel:
        channel = os.environ.get('CLAWDBOT_CHANNEL', 'telegram')
    if not chat_id:
        chat_id = os.environ.get('CLAWDBOT_CHAT_ID', os.environ.get('TELEGRAM_CHAT_ID'))
    
    new_request = {
        'media_id': media_id,
        'media_type': media_type,
        'title': title,
        'requested_at': requested_at or datetime.now().isoformat(),
        'status': 'PENDING',
        'channel': channel,
        'chat_id': chat_id
    }
    
    pending.append(new_request)
    save_pending(pending)
    print(f"Now tracking: {title}")

def update_status(media_id, media_type, new_status):
    """Update status of a tracked request."""
    pending = load_pending()
    
    for item in pending:
        if item['media_id'] == media_id and item['media_type'] == media_type:
            old_status = item['status']
            item['status'] = new_status
            item['last_checked'] = datetime.now().isoformat()
            save_pending(pending)
            return old_status, new_status
    
    return None, None

def remove_request(media_id, media_type):
    """Remove a completed/available request from tracking."""
    pending = load_pending()
    pending = [p for p in pending if not (p['media_id'] == media_id and p['media_type'] == media_type)]
    save_pending(pending)

def get_pending():
    """Get all pending requests."""
    return load_pending()

if __name__ == '__main__':
    # Test functions
    pending = get_pending()
    print(f"Currently tracking {len(pending)} request(s):")
    for item in pending:
        print(f"  - {item['title']} ({item['media_type']}) - {item['status']}")
```

### scripts/webhook_server.py

```python
#!/usr/bin/env python3
"""
Simple webhook receiver for Jellyseerr notifications.
Receives POST requests and queues notifications for pickup.
"""

import json
import logging
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from datetime import datetime

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)

# Paths
CONFIG_FILE = Path.home() / '.config' / 'jellyseerr' / 'config.json'
CACHE_DIR = Path.home() / '.cache' / 'jellyseerr'
NOTIFY_FILE = CACHE_DIR / 'pending_notifications.json'

def get_chat_id():
    """Get Telegram chat ID from config."""
    if CONFIG_FILE.exists():
        try:
            with open(CONFIG_FILE) as f:
                config = json.load(f)
                return config.get('telegram_chat_id') or os.environ.get('TELEGRAM_CHAT_ID')
        except Exception as e:
            logger.error(f"Failed to read config: {e}")
    
    return os.environ.get('TELEGRAM_CHAT_ID')

def queue_notification(media_type, title, message):
    """Queue a notification for delivery."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    
    # Load existing notifications
    notifications = []
    if NOTIFY_FILE.exists():
        try:
            with open(NOTIFY_FILE) as f:
                notifications = json.load(f)
        except Exception as e:
            logger.error(f"Failed to read notifications: {e}")
    
    # Add new notification
    notifications.append({
        'title': title,
        'media_type': media_type,
        'message': message,
        'channel': 'telegram',
        'chat_id': get_chat_id(),
        'timestamp': datetime.utcnow().isoformat()
    })
    
    # Save
    with open(NOTIFY_FILE, 'w') as f:
        json.dump(notifications, f, indent=2)
    
    logger.info(f"✓ Queued notification: {title}")
    return True

class WebhookHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        """Handle POST request from Jellyseerr."""
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)
        
        try:
            data = json.loads(body)
            logger.info(f"Received webhook: {json.dumps(data, indent=2)}")
            
            notification_type = data.get('notification_type', '')
            
            # Only handle MEDIA_AVAILABLE notifications
            if notification_type == 'MEDIA_AVAILABLE':
                media_type = data.get('media_type', 'unknown')
                subject = data.get('subject', 'Unknown Media')
                
                message = f"🎬 **{subject} is now available!**\n\nYour requested {media_type} is ready to watch on Plex/Jellyfin. Enjoy! 🥚"
                
                success = queue_notification(media_type, subject, message)
                
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({'status': 'ok', 'queued': success}).encode())
            else:
                logger.info(f"Ignoring notification type: {notification_type}")
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({'status': 'ok', 'ignored': True}).encode())
        
        except Exception as e:
            logger.error(f"Error processing webhook: {e}", exc_info=True)
            self.send_response(500)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'error': str(e)}).encode())
    
    def log_message(self, format, *args):
        """Override to use our logger."""
        logger.info(f"{self.address_string()} - {format % args}")

def run_server(port=8384):
    """Run the webhook server."""
    server = HTTPServer(('0.0.0.0', port), WebhookHandler)
    logger.info(f"Webhook server listening on port {port}")
    logger.info(f"Configure Jellyseerr to send webhooks to: http://YOUR_IP:{port}/")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        logger.info("Shutting down webhook server")
        server.shutdown()

if __name__ == '__main__':
    import sys
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8384
    run_server(port)
```

