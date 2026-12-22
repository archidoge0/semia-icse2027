---
name: dropbox-lite
description: Upload, download, and manage files in Dropbox with automatic OAuth token refresh.
homepage: https://www.dropbox.com/developers
---

# Dropbox

Upload, download, list, and search files in Dropbox. Supports automatic token refresh.

## Required Credentials

| Variable | Required | Description |
|----------|----------|-------------|
| `DROPBOX_APP_KEY` | ✅ Yes | Your Dropbox app key |
| `DROPBOX_APP_SECRET` | ✅ Yes | Your Dropbox app secret |
| `DROPBOX_REFRESH_TOKEN` | ✅ Yes | OAuth refresh token (long-lived) |
| `DROPBOX_ACCESS_TOKEN` | Optional | Short-lived access token (auto-refreshed) |

Store in `~/.config/atlas/dropbox.env`:
```bash
DROPBOX_APP_KEY=your_app_key
DROPBOX_APP_SECRET=your_app_secret
DROPBOX_REFRESH_TOKEN=xxx...
DROPBOX_ACCESS_TOKEN=sl.u.xxx...
```

## Initial Setup (One-Time)

### 1. Create a Dropbox App

1. Go to https://www.dropbox.com/developers/apps
2. Click "Create app"
3. Choose "Scoped access"
4. Choose "Full Dropbox" (or "App folder" for limited access)
5. Name your app
6. Note the **App key** and **App secret**

### 2. Set Permissions

In the app settings under "Permissions", enable:
- `files.metadata.read`
- `files.metadata.write`
- `files.content.read`
- `files.content.write`
- `account_info.read`

Click "Submit" to save.

### 3. Run OAuth Flow

Generate the authorization URL:

```python
import urllib.parse

APP_KEY = "your_app_key"

params = {
    "client_id": APP_KEY,
    "response_type": "code",
    "token_access_type": "offline"  # This gets you a refresh token!
}

auth_url = "https://www.dropbox.com/oauth2/authorize?" + urllib.parse.urlencode(params)
print(auth_url)
```

Give the URL to the user. They will:
1. Open it in a browser
2. Authorize the app
3. Receive an **authorization code**

### 4. Exchange Code for Tokens

```bash
curl -X POST "https://api.dropboxapi.com/oauth2/token" \
  -d "code=AUTHORIZATION_CODE" \
  -d "grant_type=authorization_code" \
  -d "client_id=APP_KEY" \
  -d "client_secret=APP_SECRET"
```

Response includes:
- `access_token` — Short-lived (~4 hours)
- `refresh_token` — Long-lived (never expires unless revoked)

## Usage

```bash
# Account info
dropbox.py account

# List folder
dropbox.py ls "/path/to/folder"

# Search files
dropbox.py search "query"

# Download file
dropbox.py download "/path/to/file.pdf"

# Upload file
dropbox.py upload local_file.pdf "/Dropbox/path/remote_file.pdf"
```

## Token Refresh

The script automatically handles token refresh:

1. On 401 Unauthorized, it uses the refresh token to get a new access token
2. Updates `dropbox.env` with the new access token
3. Retries the original request

## Token Lifecycle

| Token | Lifetime | Storage |
|-------|----------|---------|
| Access Token | ~4 hours | Updated automatically |
| Refresh Token | Never expires* | Keep secure, don't share |

*Refresh tokens only expire if explicitly revoked or app access is removed.

## Troubleshooting

**401 Unauthorized on refresh:**
- App may have been disconnected — re-run OAuth flow from step 3

**403 Forbidden:**
- Check app permissions in Dropbox console

**Path errors:**
- Dropbox paths start with `/` and are case-insensitive
- Use forward slashes even on Windows

## API Reference

- OAuth Guide: https://developers.dropbox.com/oauth-guide
- API Explorer: https://dropbox.github.io/dropbox-api-v2-explorer/

## [Additional Markdown]

### README.md

# Dropbox Skill for Clawdbot 📦

A lightweight, cross-platform Dropbox integration for Clawdbot.

## Why This Skill?

There's already a Dropbox skill on ClawdHub, but it requires macOS (Swift + Keychain). **This one works everywhere.**

| Feature | This Skill | Other (Swift) |
|---------|------------|---------------|
| **Platform** | ✅ Linux, macOS, Windows | ❌ macOS only |
| **Setup** | ✅ Just Python + env vars | ❌ Git clone + compile |
| **Dependencies** | ✅ `requests` only | ❌ SwiftyDropbox SDK |
| **Server-friendly** | ✅ Headless/SSH ready | ❌ Requires Keychain |
| **Complexity** | ✅ Simple CLI script | ⚠️ MCP server |

### Perfect For:
- 🖥️ **Linux servers** — no GUI needed
- 🤖 **Automated workflows** — cron jobs, scripts
- ☁️ **Headless environments** — VPS, containers
- 🚀 **Quick setup** — running in minutes, not hours

## Installation

```bash
clawhub install dropbox-lite
```

Or manually:
```bash
pip install requests
```

## Setup

### 1. Create Dropbox App

1. Go to https://www.dropbox.com/developers/apps
2. Create app → Scoped access → Full Dropbox
3. Enable permissions: `files.metadata.read/write`, `files.content.read/write`

### 2. Get Tokens

Run the OAuth flow (one-time):

```bash
# Generate auth URL
python3 -c "
import urllib.parse
APP_KEY = 'your_app_key'
params = {'client_id': APP_KEY, 'response_type': 'code', 'token_access_type': 'offline'}
print('https://www.dropbox.com/oauth2/authorize?' + urllib.parse.urlencode(params))
"

# Exchange code for tokens
curl -X POST "https://api.dropboxapi.com/oauth2/token" \
  -d "code=AUTH_CODE" \
  -d "grant_type=authorization_code" \
  -d "client_id=APP_KEY" \
  -d "client_secret=APP_SECRET"
```

### 3. Configure

Create `~/.config/atlas/dropbox.env`:

```bash
DROPBOX_APP_KEY=your_app_key
DROPBOX_APP_SECRET=your_app_secret
DROPBOX_ACCESS_TOKEN=sl.xxx
DROPBOX_REFRESH_TOKEN=xxx
```

## Usage

```bash
# List files
dropbox.py ls "/path/to/folder"

# Search
dropbox.py search "query"

# Download
dropbox.py download "/remote/file.pdf"

# Upload
dropbox.py upload local.pdf "/remote/path/file.pdf"

# Account info
dropbox.py account
```

## Features

- **Auto token refresh** — handles expired tokens automatically
- **Simple output** — easy to parse in scripts
- **No compilation** — pure Python
- **Minimal dependencies** — just `requests`

## License

Apache 2.0

## See Also

- [Clawdbot](https://github.com/clawdbot/clawdbot)
- [ClawdHub](https://clawhub.ai)
- [Dropbox API Docs](https://www.dropbox.com/developers/documentation)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thekie",
  "slug": "dropbox-lite",
  "displayName": "Clawdbot Skill Dropbox",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771002200470,
    "commit": "https://github.com/openclaw/skills/commit/00c929b1e85e46e96b09bbab51ece22b7b909e74"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770116106349,
      "commit": "https://github.com/clawdbot/skills/commit/8fbab5895b11ceb3632f7f11d370660963444855"
    }
  ]
}
```

### package.json

```json
{
  "name": "@thekie/dropbox-lite",
  "version": "1.0.1",
  "description": "Upload, download, and manage files in Dropbox with automatic OAuth token refresh.",
  "keywords": [
    "dropbox",
    "cloud-storage",
    "file-management",
    "oauth"
  ],
  "author": "thekie",
  "license": "MIT",
  "homepage": "https://www.dropbox.com/developers",
  "clawhub": {
    "requiredEnv": [
      "DROPBOX_APP_KEY",
      "DROPBOX_APP_SECRET",
      "DROPBOX_REFRESH_TOKEN"
    ],
    "optionalEnv": [
      "DROPBOX_ACCESS_TOKEN"
    ],
    "credentials": {
      "primary": "dropbox",
      "description": "Dropbox API app credentials and OAuth refresh token"
    },
    "dependencies": {
      "python": ["requests"]
    }
  }
}
```

### scripts/dropbox.py

```python
#!/usr/bin/env python3
"""
Dropbox helper for Atlas/Clawdbot
- List folders/files
- Download files
- Upload files
- Search
- Automatic token refresh on 401
"""

import urllib.request
import urllib.parse
import urllib.error
import json
import os
import sys
import argparse
from pathlib import Path

CONFIG_PATH = Path.home() / ".config/atlas/dropbox.env"

# Global config cache
_config = None


def load_config():
    """Load all credentials from the .env file."""
    global _config
    if _config is not None:
        return _config
    
    config = {}
    with open(CONFIG_PATH) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                config[key.strip()] = value.strip()
    
    _config = config
    return config


def save_config(config):
    """Save config back to .env file."""
    global _config
    lines = []
    for key, value in config.items():
        lines.append(f"{key}={value}")
    
    with open(CONFIG_PATH, 'w') as f:
        f.write("\n".join(lines) + "\n")
    
    _config = config


def refresh_access_token():
    """Refresh the access token using the refresh token."""
    config = load_config()
    
    refresh_token = config.get("DROPBOX_REFRESH_TOKEN")
    app_key = config.get("DROPBOX_APP_KEY")
    app_secret = config.get("DROPBOX_APP_SECRET")
    
    if not all([refresh_token, app_key, app_secret]):
        raise ValueError("Missing DROPBOX_REFRESH_TOKEN, DROPBOX_APP_KEY, or DROPBOX_APP_SECRET in config")
    
    # Build the token refresh request
    url = "https://api.dropboxapi.com/oauth2/token"
    data = urllib.parse.urlencode({
        "grant_type": "refresh_token",
        "refresh_token": refresh_token,
        "client_id": app_key,
        "client_secret": app_secret
    }).encode()
    
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    
    try:
        with urllib.request.urlopen(req) as resp:
            result = json.loads(resp.read())
            new_access_token = result.get("access_token")
            
            if not new_access_token:
                raise ValueError("No access_token in refresh response")
            
            # Update config with new access token
            config["DROPBOX_ACCESS_TOKEN"] = new_access_token
            save_config(config)
            
            print("🔄 Access token refreshed", file=sys.stderr)
            return new_access_token
    except urllib.error.HTTPError as e:
        error_body = e.read().decode() if e.fp else ""
        raise RuntimeError(f"Token refresh failed: {e.code} - {error_body}")


def get_access_token():
    """Get current access token from config."""
    config = load_config()
    return config.get("DROPBOX_ACCESS_TOKEN")


def api_call(endpoint, data=None, content_type="application/json", retry_on_401=True):
    """Make a Dropbox API call with automatic token refresh."""
    token = get_access_token()
    url = f"https://api.dropboxapi.com/2/{endpoint}"
    
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": content_type
    }
    
    req = urllib.request.Request(
        url,
        headers=headers,
        data=json.dumps(data).encode() if data else None
    )
    
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        if e.code == 401 and retry_on_401:
            # Token expired, refresh and retry
            global _config
            _config = None  # Clear cache
            refresh_access_token()
            return api_call(endpoint, data, content_type, retry_on_401=False)
        raise


def content_api_call(endpoint, api_arg, dest_path=None, retry_on_401=True):
    """Make a Dropbox content API call (download) with automatic token refresh."""
    token = get_access_token()
    url = f"https://content.dropboxapi.com/2/{endpoint}"
    
    headers = {
        "Authorization": f"Bearer {token}",
        "Dropbox-API-Arg": json.dumps(api_arg)
    }
    
    req = urllib.request.Request(url, headers=headers, data=b"")
    
    try:
        with urllib.request.urlopen(req) as resp:
            if dest_path:
                with open(dest_path, 'wb') as f:
                    f.write(resp.read())
                return {"saved": dest_path}
            return resp.read()
    except urllib.error.HTTPError as e:
        if e.code == 401 and retry_on_401:
            global _config
            _config = None
            refresh_access_token()
            return content_api_call(endpoint, api_arg, dest_path, retry_on_401=False)
        raise


def content_upload(local_path, dropbox_path, mode="add", retry_on_401=True):
    """Upload a file to Dropbox with automatic token refresh."""
    token = get_access_token()
    url = "https://content.dropboxapi.com/2/files/upload"
    
    with open(local_path, 'rb') as f:
        file_data = f.read()
    
    headers = {
        "Authorization": f"Bearer {token}",
        "Dropbox-API-Arg": json.dumps({
            "path": dropbox_path,
            "mode": mode,
            "autorename": True,
            "mute": False
        }),
        "Content-Type": "application/octet-stream"
    }
    
    req = urllib.request.Request(url, headers=headers, data=file_data)
    
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        if e.code == 401 and retry_on_401:
            global _config
            _config = None
            refresh_access_token()
            return content_upload(local_path, dropbox_path, mode, retry_on_401=False)
        raise


def list_folder(path=""):
    """List contents of a folder."""
    data = api_call("files/list_folder", {"path": path, "limit": 100})
    entries = data.get("entries", [])
    
    while data.get("has_more"):
        data = api_call("files/list_folder/continue", {"cursor": data["cursor"]})
        entries.extend(data.get("entries", []))
    
    return entries


def search(query, path=""):
    """Search for files/folders."""
    data = api_call("files/search_v2", {
        "query": query,
        "options": {"path": path, "max_results": 50}
    })
    return data.get("matches", [])


def download(dropbox_path, local_path=None):
    """Download a file."""
    if not local_path:
        local_path = os.path.basename(dropbox_path)
    return content_api_call("files/download", {"path": dropbox_path}, local_path)


def upload(local_path, dropbox_path):
    """Upload a file."""
    return content_upload(local_path, dropbox_path)


def create_folder(path):
    """Create a folder."""
    return api_call("files/create_folder_v2", {"path": path, "autorename": False})


def get_account(retry_on_401=True):
    """Get current account info with automatic token refresh."""
    token = get_access_token()
    req = urllib.request.Request(
        "https://api.dropboxapi.com/2/users/get_current_account",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        },
        data=b"null"
    )
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        if e.code == 401 and retry_on_401:
            global _config
            _config = None
            refresh_access_token()
            return get_account(retry_on_401=False)
        raise


def main():
    parser = argparse.ArgumentParser(description="Dropbox CLI for Atlas")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # list
    ls_parser = subparsers.add_parser("ls", help="List folder contents")
    ls_parser.add_argument("path", nargs="?", default="", help="Folder path")
    
    # search
    search_parser = subparsers.add_parser("search", help="Search files")
    search_parser.add_argument("query", help="Search query")
    search_parser.add_argument("--path", default="", help="Limit to path")
    
    # download
    dl_parser = subparsers.add_parser("download", help="Download file")
    dl_parser.add_argument("path", help="Dropbox path")
    dl_parser.add_argument("--output", "-o", help="Local output path")
    
    # upload
    ul_parser = subparsers.add_parser("upload", help="Upload file")
    ul_parser.add_argument("local", help="Local file path")
    ul_parser.add_argument("remote", help="Dropbox destination path")
    
    # account
    subparsers.add_parser("account", help="Show account info")
    
    # mkdir
    mkdir_parser = subparsers.add_parser("mkdir", help="Create folder")
    mkdir_parser.add_argument("path", help="Folder path to create")
    
    args = parser.parse_args()
    
    if args.command == "ls":
        entries = list_folder(args.path)
        for e in entries:
            icon = "📁" if e['.tag'] == 'folder' else "📄"
            size = f" ({e.get('size', 0)} bytes)" if e['.tag'] == 'file' else ""
            print(f"{icon} {e['name']}{size}")
    
    elif args.command == "search":
        matches = search(args.query, args.path)
        for m in matches:
            meta = m.get('metadata', {}).get('metadata', {})
            icon = "📁" if meta.get('.tag') == 'folder' else "📄"
            print(f"{icon} {meta.get('path_display', 'unknown')}")
    
    elif args.command == "download":
        result = download(args.path, args.output)
        print(f"✅ Downloaded to: {result.get('saved', args.output or os.path.basename(args.path))}")
    
    elif args.command == "upload":
        result = upload(args.local, args.remote)
        print(f"✅ Uploaded to: {result.get('path_display', args.remote)}")
    
    elif args.command == "account":
        info = get_account()
        print(f"Account: {info['name']['display_name']}")
        print(f"Email: {info['email']}")
    
    elif args.command == "mkdir":
        result = create_folder(args.path)
        print(f"✅ Created: {result['metadata']['path_display']}")


if __name__ == "__main__":
    main()
```

