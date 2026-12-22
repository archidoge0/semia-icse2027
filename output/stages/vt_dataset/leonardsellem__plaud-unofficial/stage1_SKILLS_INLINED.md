---
name: plaud-api
description: Use when accessing Plaud voice recorder data (recordings, transcripts, AI summaries) - guides credential setup and provides patterns for plaud_client.py
aliases:
  - plaud
  - plaud-recordings
---

# Plaud API Skill

Access Plaud voice recorder data including recordings, transcripts, and AI-generated summaries.

## Overview

The Plaud API provides access to:
- **Audio files**: MP3 recordings from your Plaud device
- **Transcripts**: Full text transcriptions with speaker diarization
- **AI summaries**: Auto-generated notes and summaries

**Core principle**: Use `plaud_client.py` (included in this skill), not raw API calls. The client handles authentication, error handling, and response parsing.

## When to Use This Skill

Use this skill when:
- User mentions "Plaud", "Plaud recording", or "transcript from Plaud"
- Need to access voice recorder data
- Working with recordings, transcripts, or AI notes from a Plaud device

## Interactive Credential Tutorial

Before using the Plaud API, you need to extract credentials from the web app.

### Step 1: Navigate to Plaud Web App

Open Chrome and go to: https://web.plaud.ai

Log in with your Plaud account if not already logged in.

### Step 2: Open Chrome DevTools

Press `F12` (or `Cmd+Option+I` on Mac) to open DevTools.

### Step 3: Find localStorage Values

1. Click the **Application** tab in DevTools
2. In the left sidebar, expand **Local Storage**
3. Click on `https://web.plaud.ai`

### Step 4: Copy Required Values

Find and copy these two values:

| Key | Description |
|-----|-------------|
| `tokenstr` | Your bearer token (starts with "bearer eyJ...") |
| `plaud_user_api_domain` | API endpoint (e.g., "https://api-euc1.plaud.ai") |

### Step 5: Create .env File

Create or update the `.env` file in the skill directory (`~/.claude/skills/plaud-api/`):

```bash
# In the skill directory
cd ~/.claude/skills/plaud-api
cp .env.example .env
# Edit .env with your actual credentials
```

Or create it directly:

```bash
cat > ~/.claude/skills/plaud-api/.env << 'EOF'
PLAUD_TOKEN=bearer eyJ...your_full_token_here...
PLAUD_API_DOMAIN=https://api-euc1.plaud.ai
EOF
```

**Important**: Include the full token including the "bearer " prefix.

### Step 6: Verify Setup

Test that credentials work:

```bash
cd ~/.claude/skills/plaud-api
python3 plaud_client.py list
```

If successful, you'll see a list of your recordings with file IDs, durations, and names.

**First-time setup**: Install dependencies if needed:
```bash
pip install -r ~/.claude/skills/plaud-api/requirements.txt
```

## .env File Format

```
PLAUD_TOKEN=bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
PLAUD_API_DOMAIN=https://api-euc1.plaud.ai
```

**Notes**:
- The token includes the "bearer " prefix
- API domain is region-specific (EU users: `api-euc1`, US users may differ)

## Quick Reference

All commands should be run from the skill directory (`~/.claude/skills/plaud-api`):

| Task | Command |
|------|---------|
| List all recordings | `python3 plaud_client.py list` |
| List as JSON | `python3 plaud_client.py list --json` |
| Get file details | `python3 plaud_client.py details <file_id>` |
| Get details as JSON | `python3 plaud_client.py details <file_id> --json` |
| Download audio | `python3 plaud_client.py download <file_id>` |
| Download to path | `python3 plaud_client.py download <file_id> -o output.mp3` |
| Download all files | `python3 plaud_client.py download-all -o ./recordings` |
| Get file tags/folders | `python3 plaud_client.py tags` |

## Common Patterns

### Fetch Recent Transcripts

```bash
cd ~/.claude/skills/plaud-api

# List files to find IDs
python3 plaud_client.py list

# Get transcript for a specific file
python3 plaud_client.py details <file_id> --json | jq '.data.trans_result'
```

### File ID Discovery

File IDs are 32-character hex strings. Find them from:
1. **URLs**: `https://web.plaud.ai/file/{file_id}`
2. **List output**: First column in `python3 plaud_client.py list`
3. **JSON output**: `python3 plaud_client.py list --json | jq '.[].id'`

### Get AI Summary

```bash
python3 plaud_client.py details <file_id> --json | jq '.data.ai_content'
```

### Batch Operations

```bash
# Download all recordings to a folder
python3 plaud_client.py download-all -o ./all_recordings

# Get all file IDs
python3 plaud_client.py list --json | jq -r '.[].id'
```

### Extract Transcript Text Only

```bash
# Get plain transcript text (all segments concatenated)
python3 plaud_client.py details <file_id> --json | jq -r '.data.trans_result.segments[].text' | tr '\n' ' '
```

## Error Handling

| Error | Cause | Fix |
|-------|-------|-----|
| `401 Unauthorized` | Token expired or invalid | Re-extract token from localStorage |
| `Empty response` | Invalid file_id format | Verify file_id is 32 hex characters |
| `Connection error` | Wrong API domain | Check PLAUD_API_DOMAIN in .env |
| `Token required` | Missing .env or PLAUD_TOKEN | Follow credential tutorial above |

## Token Refresh

Plaud tokens are long-lived (~10 months), but when they expire:

1. Log into https://web.plaud.ai
2. Open DevTools > Application > Local Storage
3. Copy the new `tokenstr` value
4. Update your `.env` file

## API Reference

For detailed API documentation, see `PLAUD_API.md` included in this skill directory.

Key endpoints used by plaud_client.py:
- `GET /file/simple/web` - List all files
- `GET /file/detail/{file_id}` - Get file details with transcript
- `GET /file/download/{file_id}` - Download MP3 audio
- `GET /filetag/` - Get file tags/folders

## Included Files

| File | Purpose |
|------|---------|
| `plaud_client.py` | CLI tool for all Plaud API operations |
| `PLAUD_API.md` | Detailed API endpoint documentation |
| `requirements.txt` | Python dependencies |
| `.env.example` | Template for credentials |

## [Additional Markdown]

### PLAUD_API.md

# Plaud API Reverse Engineering Documentation

## Overview

This document describes the Plaud API endpoints discovered through reverse engineering the web application at https://web.plaud.ai/

## Authentication

### JWT Token
- **Storage**: `localStorage.tokenstr`
- **Format**: `bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...`
- **Header**: `Authorization: bearer <token>`

### Token Claims (decoded)
```json
{
  "sub": "<user_id>",
  "aud": "",
  "exp": <expiration_timestamp>,
  "iat": <issued_at_timestamp>,
  "client_id": "web",
  "region": "aws:eu-central-1"
}
```

## API Base URL

The API domain is region-specific and stored in localStorage:
- **EU Central 1**: `https://api-euc1.plaud.ai`
- **Storage key**: `plaud_user_api_domain`

## Endpoints

### File Operations

#### List All Files
```
GET /file/simple/web
Authorization: bearer <token>
```

**Response:**
```json
{
  "status": 0,
  "msg": "success",
  "data_file_total": 8,
  "data_file_list": [
    {
      "id": "af9e46896091e31b29775331960e66f9",
      "filename": "Recording Title",
      "duration": 989000,
      "is_trash": false,
      "start_time": 1737538282000,
      "scene": 102,
      "is_trans": true,
      "is_summary": true,
      "filetag_id_list": ["folder_id"],
      ...
    }
  ]
}
```

#### Get File Details
```
GET /file/detail/{file_id}
Authorization: bearer <token>
```

**Response:**
```json
{
  "data": {
    "file_id": "af9e46896091e31b29775331960e66f9",
    "file_name": "Recording Title",
    "file_version": "...",
    "duration": 989000,
    "is_trash": false,
    "start_time": "2026-01-22T09:31:22",
    "scene": 102,
    "serial_number": "...",
    "session_id": "...",
    "filetag_id_list": [],
    "content_list": [...],
    "trans_result": {...},
    "ai_content": {...}
  }
}
```

#### Download Audio File (Direct MP3)
```
GET /file/download/{file_id}
Authorization: bearer <token>
```

**Response**: Binary MP3 data (ID3 tagged)

#### Batch File Details
```
POST /file/list
Authorization: bearer <token>
Content-Type: application/json

Body: ["file_id_1", "file_id_2", ...]
```

### File Tags

#### Get File Tags/Folders
```
GET /filetag/
Authorization: bearer <token>
```

### AI Features

#### Get AI Task Status
```
GET /ai/file-task-status?file_ids={file_id}
Authorization: bearer <token>
```

#### Query Notes
```
GET /ai/query_note?file_id={file_id}
Authorization: bearer <token>
```

#### Get Recommended Questions
```
POST /ask/recommend_questions
Authorization: bearer <token>
Content-Type: application/json

Body: {"file_id": "..."}
```

### Sharing

#### Get Private Share Info
```
POST /share/private/get
Authorization: bearer <token>
Content-Type: application/json

Body: {"file_id": "..."}
```

#### Get Public Share Info
```
POST /share/public/get
Authorization: bearer <token>
Content-Type: application/json

Body: {"file_id": "..."}
```

## S3 Storage URLs

### Audio Files (Pre-signed URLs)
```
https://euc1-prod-plaud-bucket.s3.amazonaws.com/audiofiles/{file_id}.mp3
```

Query parameters for AWS signature:
- `X-Amz-Algorithm`
- `X-Amz-Credential`
- `X-Amz-Date`
- `X-Amz-Expires`
- `X-Amz-SignedHeaders`
- `X-Amz-Signature`

### Transcript Storage
```
https://euc1-prod-plaud-content-storage.s3.amazonaws.com/permanent/{user_id}/file_transcript/{file_id}/trans_result.json.gz
```

### General Content Storage
```
https://euc1-prod-plaud-content-storage.s3.amazonaws.com/permanent/{user_id}/general/{content_id}
```

## File ID Format

- **Length**: 32 characters
- **Format**: Hexadecimal string (MD5-like hash)
- **Example**: `af9e46896091e31b29775331960e66f9`

## Scene Types

| Scene Code | Description |
|------------|-------------|
| 1 | Desktop/Import |
| 102 | Note Mode Recording |
| 1000 | Media Import |

## Getting File IDs

File IDs can be obtained from:
1. The URL when viewing a file: `https://web.plaud.ai/file/{file_id}`
2. The Vue store `fileManage.recentlyUpdatedList`
3. Browser DevTools Network tab

## Rate Limiting

No specific rate limits observed, but standard API best practices recommended.

## Notes

- Token expiration is long-lived (appears to be ~10 months)
- The API uses standard REST conventions
- All timestamps are in ISO 8601 format
- File durations are in milliseconds

### README.md

# Plaud API Claude Skill

A self-contained Claude Code skill for accessing Plaud voice recorder data (recordings, transcripts, AI summaries).

## Contents

| File | Purpose |
|------|---------|
| `SKILL.md` | Main skill document with credential tutorial |
| `plaud_client.py` | CLI tool for Plaud API access |
| `PLAUD_API.md` | Detailed API documentation |
| `requirements.txt` | Python dependencies |
| `.env.example` | Template for credentials |

## Installation

### Option 1: Symlink (Recommended for Development)

```bash
ln -s /path/to/plaud-api ~/.claude/skills/plaud-api
```

### Option 2: Copy

```bash
cp -r /path/to/plaud-api ~/.claude/skills/
```

## Quick Setup

1. Install Python dependencies:
   ```bash
   pip install -r ~/.claude/skills/plaud-api/requirements.txt
   ```

2. Copy the example environment file:
   ```bash
   cd ~/.claude/skills/plaud-api
   cp .env.example .env
   ```

3. Follow the credential tutorial in `SKILL.md` to obtain your Plaud API token

4. Update `.env` with your actual credentials

5. Test with:
   ```bash
   cd ~/.claude/skills/plaud-api
   python3 plaud_client.py list
   ```

## Usage

In Claude Code, invoke with:
- `/plaud-api` - Full skill with setup tutorial
- `/plaud` - Alias
- `/plaud-recordings` - Alias

## Requirements

- Python 3.x
- `requests` and `python-dotenv` packages (see requirements.txt)
- Plaud account with web access at https://web.plaud.ai


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "leonardsellem",
  "slug": "plaud-unofficial",
  "displayName": "Plaud Unofficial Skill",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769416448262,
    "commit": "https://github.com/clawdbot/skills/commit/82afbbaf9b1c54be4acdde85febe046eda3844ac"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769415350496,
      "commit": "https://github.com/clawdbot/skills/commit/214cbbc2cd1c1c17f2f15239e4b7756cbf2e7af9"
    }
  ]
}
```

### plaud_client.py

```python
#!/usr/bin/env python3
"""
Plaud API Client - Fetch recordings from your Plaud account

Usage:
    1. Token is loaded automatically from .env file
    2. Run: python plaud_client.py details <file_id>

Or set PLAUD_TOKEN environment variable, or use --token flag.
"""

import argparse
import json
import os
import sys
from pathlib import Path
from datetime import datetime

import requests
from dotenv import load_dotenv

# Load .env from script directory
load_dotenv(Path(__file__).parent / ".env")


class PlaudClient:
    """Client for interacting with the Plaud API."""

    # Region-specific API domains
    API_DOMAINS = {
        "eu-central-1": "https://api-euc1.plaud.ai",
        "us-east-1": "https://api-use1.plaud.ai",  # Assumed pattern
    }

    def __init__(self, token: str, region: str = "eu-central-1"):
        """
        Initialize the Plaud client.

        Args:
            token: Bearer token (with or without 'bearer ' prefix)
            region: AWS region (default: eu-central-1)
        """
        self.token = token if token.startswith("bearer ") else f"bearer {token}"
        self.api_domain = self.API_DOMAINS.get(region, self.API_DOMAINS["eu-central-1"])
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": self.token,
            "Content-Type": "application/json",
        })

    def get_file_details(self, file_id: str) -> dict:
        """
        Get detailed information about a file.

        Args:
            file_id: The 32-character hex file ID

        Returns:
            File details dictionary
        """
        url = f"{self.api_domain}/file/detail/{file_id}"
        response = self.session.get(url)
        response.raise_for_status()
        return response.json()

    def download_audio(self, file_id: str, output_path: str = None) -> str:
        """
        Download the audio file (MP3) for a recording.

        Args:
            file_id: The 32-character hex file ID
            output_path: Optional output file path. If not provided,
                        uses the file's name from details.

        Returns:
            Path to the downloaded file
        """
        # Get file details for the name if not provided
        if output_path is None:
            details = self.get_file_details(file_id)
            file_name = details.get("data", {}).get("file_name", file_id)
            # Sanitize filename
            file_name = "".join(c for c in file_name if c.isalnum() or c in " -_").strip()
            output_path = f"{file_name}.mp3"

        url = f"{self.api_domain}/file/download/{file_id}"
        response = self.session.get(url, stream=True)
        response.raise_for_status()

        with open(output_path, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)

        return output_path

    def get_batch_file_details(self, file_ids: list[str]) -> dict:
        """
        Get details for multiple files at once.

        Args:
            file_ids: List of file IDs

        Returns:
            Dictionary with file details
        """
        url = f"{self.api_domain}/file/list"
        response = self.session.post(url, json=file_ids)
        response.raise_for_status()
        return response.json()

    def list_files(self, include_trash: bool = False) -> list[dict]:
        """
        List all files in the account.

        Args:
            include_trash: Whether to include trashed files

        Returns:
            List of file dictionaries with id, filename, duration, etc.
        """
        url = f"{self.api_domain}/file/simple/web"
        response = self.session.get(url)
        response.raise_for_status()
        data = response.json()

        files = data.get("data_file_list", [])
        if not include_trash:
            files = [f for f in files if not f.get("is_trash", False)]
        return files

    def get_file_tags(self) -> dict:
        """Get all file tags/folders."""
        url = f"{self.api_domain}/filetag/"
        response = self.session.get(url)
        response.raise_for_status()
        return response.json()

    def get_ai_status(self, file_id: str) -> dict:
        """Get AI processing status for a file."""
        url = f"{self.api_domain}/ai/file-task-status"
        response = self.session.get(url, params={"file_ids": file_id})
        response.raise_for_status()
        return response.json()


def format_duration(ms: int) -> str:
    """Format milliseconds as human-readable duration."""
    seconds = ms // 1000
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    if hours:
        return f"{hours}h {minutes}m {seconds}s"
    elif minutes:
        return f"{minutes}m {seconds}s"
    return f"{seconds}s"


def main():
    parser = argparse.ArgumentParser(
        description="Plaud API Client - Download your recordings",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    # List all files
    python plaud_client.py list

    # List files as JSON
    python plaud_client.py list --json

    # Get file details
    python plaud_client.py details af9e46896091e31b29775331960e66f9

    # Download a recording
    python plaud_client.py download af9e46896091e31b29775331960e66f9

    # Download to specific path
    python plaud_client.py download af9e46896091e31b29775331960e66f9 -o meeting.mp3

    # Download all files
    python plaud_client.py download-all -o ./recordings

    # Get file tags/folders
    python plaud_client.py tags
"""
    )

    parser.add_argument(
        "--token", "-t",
        default=os.environ.get("PLAUD_TOKEN"),
        help="Bearer token (or set PLAUD_TOKEN env var)"
    )
    parser.add_argument(
        "--region", "-r",
        default="eu-central-1",
        help="AWS region (default: eu-central-1)"
    )

    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # List command
    list_parser = subparsers.add_parser("list", help="List all files")
    list_parser.add_argument("--json", "-j", action="store_true", help="Output as JSON")
    list_parser.add_argument("--include-trash", action="store_true", help="Include trashed files")

    # Details command
    details_parser = subparsers.add_parser("details", help="Get file details")
    details_parser.add_argument("file_id", help="File ID (32-char hex string)")
    details_parser.add_argument("--json", "-j", action="store_true", help="Output as JSON")

    # Download command
    download_parser = subparsers.add_parser("download", help="Download audio file")
    download_parser.add_argument("file_id", help="File ID (32-char hex string)")
    download_parser.add_argument("--output", "-o", help="Output file path")

    # Download-all command
    download_all_parser = subparsers.add_parser("download-all", help="Download all audio files")
    download_all_parser.add_argument("--output", "-o", default="./plaud_downloads", help="Output directory")
    download_all_parser.add_argument("--include-trash", action="store_true", help="Include trashed files")

    # Tags command
    subparsers.add_parser("tags", help="Get file tags/folders")

    args = parser.parse_args()

    if not args.token:
        print("Error: Token required. Use --token or set PLAUD_TOKEN env var.")
        print("\nTo get your token:")
        print("1. Open https://web.plaud.ai in Chrome")
        print("2. Open DevTools (F12) > Console")
        print("3. Run: localStorage.getItem('tokenstr')")
        print("4. Copy the token (including 'bearer ' prefix)")
        sys.exit(1)

    if not args.command:
        parser.print_help()
        sys.exit(1)

    client = PlaudClient(args.token, args.region)

    try:
        if args.command == "list":
            files = client.list_files(include_trash=args.include_trash)
            if args.json:
                print(json.dumps(files, indent=2, ensure_ascii=False))
            else:
                print(f"Found {len(files)} files:\n")
                for f in files:
                    duration = format_duration(f.get("duration", 0))
                    trash = " [TRASH]" if f.get("is_trash") else ""
                    print(f"  {f['id']}  {duration:>12}  {f['filename']}{trash}")

        elif args.command == "details":
            details = client.get_file_details(args.file_id)
            if args.json:
                print(json.dumps(details, indent=2, ensure_ascii=False))
            else:
                data = details.get("data", {})
                print(f"File: {data.get('file_name', 'Unknown')}")
                print(f"ID: {data.get('file_id')}")
                print(f"Duration: {format_duration(data.get('duration', 0))}")
                print(f"Start Time: {data.get('start_time')}")
                print(f"Trash: {data.get('is_trash', False)}")
                print(f"Scene: {data.get('scene')}")

        elif args.command == "download":
            print(f"Downloading {args.file_id}...")
            output = client.download_audio(args.file_id, args.output)
            print(f"Saved to: {output}")

        elif args.command == "download-all":
            files = client.list_files(include_trash=args.include_trash)
            output_dir = Path(args.output)
            output_dir.mkdir(parents=True, exist_ok=True)

            print(f"Downloading {len(files)} files to {output_dir}\n")
            for i, f in enumerate(files, 1):
                filename = f["filename"]
                safe_name = "".join(c for c in filename if c.isalnum() or c in " -_").strip()
                output_path = output_dir / f"{safe_name}.mp3"

                if output_path.exists():
                    print(f"[{i}/{len(files)}] Skipped (exists): {safe_name}")
                    continue

                print(f"[{i}/{len(files)}] Downloading: {safe_name}...")
                client.download_audio(f["id"], str(output_path))

            print(f"\nDone! Files saved to {output_dir}")

        elif args.command == "tags":
            tags = client.get_file_tags()
            print(json.dumps(tags, indent=2, ensure_ascii=False))

    except requests.HTTPError as e:
        print(f"API Error: {e.response.status_code} - {e.response.text}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### requirements.txt

```text
requests>=2.28.0
python-dotenv>=1.0.0
```

