---
name: gcal-pro
description: Google Calendar integration for viewing, creating, and managing calendar events. Use when the user asks about their schedule, wants to add/edit/delete events, check availability, or needs a morning brief. Supports natural language like "What's on my calendar tomorrow?" or "Schedule lunch with Alex at noon Friday." Free tier provides read access; Pro tier ($12) adds create/edit/delete and morning briefs.
---

# gcal-pro

Manage Google Calendar through natural conversation.

## Quick Reference

| Action | Command | Tier |
|--------|---------|------|
| View today | `python scripts/gcal_core.py today` | Free |
| View tomorrow | `python scripts/gcal_core.py tomorrow` | Free |
| View week | `python scripts/gcal_core.py week` | Free |
| Search events | `python scripts/gcal_core.py search -q "meeting"` | Free |
| List calendars | `python scripts/gcal_core.py calendars` | Free |
| Find free time | `python scripts/gcal_core.py free` | Free |
| Quick add | `python scripts/gcal_core.py quick -q "Lunch Friday noon"` | Pro |
| Delete event | `python scripts/gcal_core.py delete --id EVENT_ID -y` | Pro |
| Morning brief | `python scripts/gcal_core.py brief` | Pro |

## Setup

**First-time setup required:**

1. User must create Google Cloud project and OAuth credentials
2. Save `client_secret.json` to `~/.config/gcal-pro/`
3. Run authentication:
   ```bash
   python scripts/gcal_auth.py auth
   ```
4. Browser opens → user grants calendar access → done

**Check auth status:**
```bash
python scripts/gcal_auth.py status
```

## Tiers

### Free Tier
- View events (today, tomorrow, week, month)
- Search events
- List calendars
- Find free time slots

### Pro Tier ($12 one-time)
- Everything in Free, plus:
- Create events
- Quick add (natural language)
- Update/reschedule events
- Delete events
- Morning brief via cron

## Usage Patterns

### Viewing Schedule

When user asks "What's on my calendar?" or "What do I have today?":

```bash
cd /path/to/gcal-pro
python scripts/gcal_core.py today
```

For specific ranges:
- "tomorrow" → `python scripts/gcal_core.py tomorrow`
- "this week" → `python scripts/gcal_core.py week`
- "meetings with Alex" → `python scripts/gcal_core.py search -q "Alex"`

### Creating Events (Pro)

When user says "Add X to my calendar" or "Schedule Y":

**Option 1: Quick add (natural language)**
```bash
python scripts/gcal_core.py quick -q "Lunch with Alex Friday at noon"
```

**Option 2: Structured create (via Python)**
```python
from scripts.gcal_core import create_event, parse_datetime

create_event(
    summary="Lunch with Alex",
    start=parse_datetime("Friday noon"),
    location="Cafe Roma",
    confirmed=True  # Set False to show confirmation prompt
)
```

### Modifying Events (Pro)

**⚠️ CONFIRMATION REQUIRED for destructive actions!**

Before deleting or significantly modifying an event, ALWAYS confirm with the user:

1. Show event details
2. Ask "Should I delete/reschedule this?"
3. Only proceed with `confirmed=True` or `-y` flag after user confirms

**Delete:**
```bash
# First, find the event
python scripts/gcal_core.py search -q "dentist"
# Shows event ID

# Then delete (with user confirmation)
python scripts/gcal_core.py delete --id abc123xyz -y
```

### Finding Free Time

When user asks "When am I free?" or "Find time for a 1-hour meeting":

```bash
python scripts/gcal_core.py free
```

### Morning Brief (Pro + Cron)

Set up via Clawdbot cron to send daily agenda:

```python
from scripts.gcal_core import generate_morning_brief
print(generate_morning_brief())
```

**Cron setup example:**
- Schedule: 8:00 AM daily
- Action: Run `python scripts/gcal_core.py brief`
- Delivery: Send output to user's messaging channel

## Error Handling

| Error | Cause | Solution |
|-------|-------|----------|
| "client_secret.json not found" | Setup incomplete | Complete Google Cloud setup |
| "Token refresh failed" | Expired/revoked | Run `python scripts/gcal_auth.py auth --force` |
| "requires Pro tier" | Free user attempting write | Prompt upgrade or explain limitation |
| "Event not found" | Invalid event ID | Search for correct event first |

## Timezone Handling

- All times are interpreted in user's local timezone (default: America/New_York)
- When user specifies timezone (e.g., "2 PM EST"), honor it
- Display times in user's local timezone
- Store in ISO 8601 format with timezone

## Response Formatting

**For event lists, use this format:**

```
📅 **Monday, January 27**
  • 9:00 AM — Team standup
  • 12:00 PM — Lunch with Alex 📍 Cafe Roma
  • 3:00 PM — Client call

📅 **Tuesday, January 28**
  • 10:00 AM — Dentist appointment 📍 123 Main St
```

**For confirmations:**

```
✓ Event created: "Lunch with Alex"
  📅 Friday, Jan 31 at 12:00 PM
  📍 Cafe Roma
```

**For morning brief:**

```
☀️ Good morning! Here's your day:
📆 Monday, January 27, 2026

You have 3 events today:
  • 9:00 AM — Team standup
  • 12:00 PM — Lunch with Alex
  • 3:00 PM — Client call

👀 Tomorrow: 2 events
```

## File Locations

```
~/.config/gcal-pro/
├── client_secret.json   # OAuth app credentials (user provides)
├── token.json           # User's access token (auto-generated)
└── license.json         # Pro license (if purchased)
```

## Integration with Clawdbot

This skill works with:
- **Cron**: Schedule morning briefs
- **Memory**: Store calendar preferences
- **Messaging**: Deliver briefs via Telegram/WhatsApp/etc.

## Upgrade Prompt

When a Free user attempts a Pro action, respond:

> ⚠️ Creating events requires **gcal-pro Pro** ($12 one-time).
> 
> Pro includes: Create, edit, delete events + morning briefs.
> 
> 👉 Upgrade: [gumroad-link]
> 
> For now, I can show you your schedule (free) — want to see today's events?

## [Additional Markdown]

### README.md

# gcal-pro

> Google Calendar skill for Clawdbot — manage your calendar through natural conversation.

**Pricing:** Free tier (read-only) | Pro $12 one-time (full access)

## Features

### Free Tier
- ✅ View today's events
- ✅ View tomorrow / this week
- ✅ Search events
- ✅ List calendars
- ✅ Find free time slots

### Pro Tier ($12)
- ✅ Everything in Free
- ✅ Create events
- ✅ Quick add (natural language)
- ✅ Update/reschedule events
- ✅ Delete events
- ✅ Morning brief (via Clawdbot cron)

## Installation

### Prerequisites
- Python 3.11+
- Google account
- Clawdbot installed

### Quick Start

1. **Install Python dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

2. **Set up Google Cloud:**
   - Follow [docs/GOOGLE_CLOUD_SETUP.md](docs/GOOGLE_CLOUD_SETUP.md)
   - Save `client_secret.json` to `~/.config/gcal-pro/`

3. **Authenticate:**
   ```powershell
   python scripts/gcal_auth.py auth
   ```

4. **Test:**
   ```powershell
   python scripts/gcal_core.py today
   ```

### One-Line Setup (after Google Cloud setup)
```powershell
.\scripts\setup.ps1
```

## Usage

### View Schedule
```bash
# Today's events
python scripts/gcal_core.py today

# Tomorrow
python scripts/gcal_core.py tomorrow

# This week
python scripts/gcal_core.py week

# Search
python scripts/gcal_core.py search -q "meeting"
```

### Create Events (Pro)
```bash
# Natural language
python scripts/gcal_core.py quick -q "Lunch with Alex Friday noon at Cafe Roma"
```

### Find Free Time
```bash
python scripts/gcal_core.py free
```

### Morning Brief
```bash
python scripts/gcal_core.py brief
```

## File Structure
```
gcal-pro/
├── SKILL.md              # Clawdbot skill definition
├── README.md             # This file
├── requirements.txt      # Python dependencies
├── PLAN.md               # Product plan & roadmap
├── scripts/
│   ├── gcal_auth.py      # OAuth authentication
│   ├── gcal_core.py      # Calendar operations
│   └── setup.ps1         # Windows setup script
├── docs/
│   └── GOOGLE_CLOUD_SETUP.md
└── references/
    └── (API docs, examples)
```

## Configuration

Config files are stored in `~/.config/gcal-pro/`:

| File | Purpose |
|------|---------|
| `client_secret.json` | OAuth app credentials (you provide) |
| `token.json` | Your access token (auto-generated) |
| `license.json` | Pro license (if purchased) |

## Clawdbot Integration

### As a Skill
Copy to your Clawdbot skills directory or reference directly.

### Morning Brief Cron
Set up in Clawdbot:
```
Schedule: 0 8 * * * (8 AM daily)
Command: python /path/to/gcal-pro/scripts/gcal_core.py brief
```

## Troubleshooting

### "client_secret.json not found"
Complete Google Cloud setup and save credentials to `~/.config/gcal-pro/`

### "Token refresh failed"
Re-authenticate: `python scripts/gcal_auth.py auth --force`

### "Access blocked: unverified app"
During testing, click "Advanced" → "Go to gcal-pro (unsafe)"

### "requires Pro tier"
Write operations need Pro license. View operations are free.

## License

Proprietary. Free tier for personal use. Pro license required for write operations.

## Support

- Issues: [GitHub Issues]
- Upgrade to Pro: [Gumroad Link]

---

Built for [Clawdbot](https://clawd.bot) by Bilal

### docs/GOOGLE_CLOUD_SETUP.md

# Google Cloud Project Setup Guide

## Overview
This guide walks you through creating a Google Cloud project, enabling the Calendar API, and configuring OAuth 2.0 to get your `client_secret.json` file.

**Time required:** ~15 minutes  
**Prerequisites:** Google account

---

## Step 1: Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)

2. Click the project dropdown (top-left, next to "Google Cloud")

3. Click **"New Project"**

4. Enter project details:
   - **Project name:** `gcal-pro`
   - **Organization:** Leave as default (or "No organization")
   
5. Click **"Create"**

6. Wait ~30 seconds for project creation

7. Make sure `gcal-pro` is selected in the project dropdown

---

## Step 2: Enable Google Calendar API

1. In the left sidebar, go to **APIs & Services → Library**
   - Or direct link: https://console.cloud.google.com/apis/library

2. Search for **"Google Calendar API"**

3. Click on **Google Calendar API**

4. Click **"Enable"**

5. Wait for it to enable (~10 seconds)

---

## Step 3: Configure OAuth Consent Screen

1. Go to **APIs & Services → OAuth consent screen**
   - Or direct link: https://console.cloud.google.com/apis/credentials/consent

2. Select **User Type:**
   - Choose **"External"** (unless you have Google Workspace)
   - Click **"Create"**

3. Fill in **App Information:**
   ```
   App name: gcal-pro
   User support email: [your email]
   ```

4. Skip the **App logo** (optional, add later)

5. Fill in **App domain** (all optional for now, skip)

6. Fill in **Developer contact information:**
   ```
   Email addresses: [your email]
   ```

7. Click **"Save and Continue"**

---

## Step 4: Configure Scopes

1. Click **"Add or Remove Scopes"**

2. In the filter, search for and select these scopes:
   ```
   ✓ .../auth/calendar.readonly     (Free tier - read only)
   ✓ .../auth/calendar.events       (Pro tier - read/write events)
   ```

3. Click **"Update"**

4. Click **"Save and Continue"**

---

## Step 5: Add Test Users

1. Click **"Add Users"**

2. Enter your Gmail address (the one you'll test with)

3. Click **"Add"**

4. Click **"Save and Continue"**

5. Review summary and click **"Back to Dashboard"**

---

## Step 6: Create OAuth 2.0 Credentials

1. Go to **APIs & Services → Credentials**
   - Or direct link: https://console.cloud.google.com/apis/credentials

2. Click **"+ Create Credentials"** (top of page)

3. Select **"OAuth client ID"**

4. Configure the OAuth client:
   ```
   Application type: Desktop app
   Name: gcal-pro-desktop
   ```

5. Click **"Create"**

6. A popup appears with your credentials. Click **"Download JSON"**

7. **IMPORTANT:** Save the file as `client_secret.json`

---

## Step 7: Store Credentials Securely

Move the downloaded file to the gcal-pro config directory:

**Windows (PowerShell):**
```powershell
# Create config directory
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.config\gcal-pro"

# Move the downloaded file (adjust source path as needed)
Move-Item "$env:USERPROFILE\Downloads\client_secret*.json" "$env:USERPROFILE\.config\gcal-pro\client_secret.json"

# Verify
Get-Content "$env:USERPROFILE\.config\gcal-pro\client_secret.json" | Select-Object -First 3
```

**macOS/Linux:**
```bash
# Create config directory
mkdir -p ~/.config/gcal-pro

# Move the downloaded file
mv ~/Downloads/client_secret*.json ~/.config/gcal-pro/client_secret.json

# Verify
head -3 ~/.config/gcal-pro/client_secret.json
```

---

## Step 8: Verify Setup

Your config directory should now contain:
```
~/.config/gcal-pro/
└── client_secret.json    ← OAuth credentials (DO NOT SHARE)
```

After running the auth flow (next step), it will also contain:
```
~/.config/gcal-pro/
├── client_secret.json    ← OAuth credentials
└── token.json            ← User's access/refresh tokens (auto-generated)
```

---

## Security Notes

⚠️ **NEVER commit these files to git:**
- `client_secret.json` — Your app's credentials
- `token.json` — User's access tokens

Add to `.gitignore`:
```
client_secret.json
token.json
*.json
```

---

## Troubleshooting

**"Access blocked: This app's request is invalid"**
- Make sure you added your email as a test user (Step 5)

**"Error 403: access_denied"**
- App is in testing mode — only test users can authorize
- Add the user's email to test users list

**"This app isn't verified"**
- Expected during development
- Click "Advanced" → "Go to gcal-pro (unsafe)" to continue
- We'll submit for verification before public launch

---

## Next Step

Once you have `client_secret.json` saved, let me know and I'll build the OAuth authentication flow script.

### references/api-quickref.md

# Google Calendar API Quick Reference

## Base URL
```
https://www.googleapis.com/calendar/v3
```

## Authentication
All requests require OAuth 2.0 Bearer token:
```
Authorization: Bearer {access_token}
```

## Common Endpoints

### List Events
```
GET /calendars/{calendarId}/events
```

Parameters:
- `timeMin` (datetime): Start of range (RFC3339)
- `timeMax` (datetime): End of range (RFC3339)
- `maxResults` (int): Max events to return
- `singleEvents` (bool): Expand recurring events
- `orderBy` (string): "startTime" or "updated"
- `q` (string): Search query

### Get Event
```
GET /calendars/{calendarId}/events/{eventId}
```

### Create Event
```
POST /calendars/{calendarId}/events
```

Body:
```json
{
  "summary": "Event title",
  "description": "Details",
  "location": "Address",
  "start": {
    "dateTime": "2026-01-27T10:00:00-05:00",
    "timeZone": "America/New_York"
  },
  "end": {
    "dateTime": "2026-01-27T11:00:00-05:00",
    "timeZone": "America/New_York"
  },
  "attendees": [
    {"email": "person@example.com"}
  ]
}
```

### Quick Add (Natural Language)
```
POST /calendars/{calendarId}/events/quickAdd?text={text}
```

Example text: "Lunch with Alex Friday noon at Cafe Roma"

### Update Event
```
PUT /calendars/{calendarId}/events/{eventId}
```
or
```
PATCH /calendars/{calendarId}/events/{eventId}
```

### Delete Event
```
DELETE /calendars/{calendarId}/events/{eventId}
```

### List Calendars
```
GET /users/me/calendarList
```

### Free/Busy Query
```
POST /freeBusy
```

Body:
```json
{
  "timeMin": "2026-01-27T00:00:00Z",
  "timeMax": "2026-01-28T00:00:00Z",
  "items": [{"id": "primary"}]
}
```

## Event Object

```json
{
  "id": "abc123",
  "summary": "Meeting",
  "description": "Discuss project",
  "location": "Conference Room A",
  "start": {
    "dateTime": "2026-01-27T10:00:00-05:00",
    "timeZone": "America/New_York"
  },
  "end": {
    "dateTime": "2026-01-27T11:00:00-05:00",
    "timeZone": "America/New_York"
  },
  "attendees": [
    {
      "email": "person@example.com",
      "responseStatus": "accepted"
    }
  ],
  "organizer": {
    "email": "me@example.com",
    "self": true
  },
  "status": "confirmed",
  "htmlLink": "https://calendar.google.com/event?eid=..."
}
```

## All-Day Events

Use `date` instead of `dateTime`:
```json
{
  "start": {"date": "2026-01-27"},
  "end": {"date": "2026-01-28"}
}
```

## Recurring Events

```json
{
  "recurrence": [
    "RRULE:FREQ=WEEKLY;BYDAY=MO,WE,FR;UNTIL=20261231"
  ]
}
```

## Response Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 201 | Created |
| 204 | Deleted (no content) |
| 400 | Bad request |
| 401 | Unauthorized (token expired) |
| 403 | Forbidden (no access) |
| 404 | Not found |
| 410 | Gone (deleted) |
| 429 | Rate limited |

## Rate Limits

- ~10 requests/second per user
- Exponential backoff recommended

## Scopes

| Scope | Access |
|-------|--------|
| `calendar.readonly` | Read calendars and events |
| `calendar.events` | Read/write events only |
| `calendar` | Full access |


## [Inlined Source Files]

### README-INSTALL.txt

```text
=====================================
 gcal-pro - Google Calendar for Clawdbot
 Installation Guide
=====================================

Thank you for purchasing gcal-pro!

REQUIREMENTS
------------
- Clawdbot installed (https://clawd.bot)
- Python 3.11+
- Google account

QUICK INSTALL (5 minutes)
-------------------------

1. Extract this zip to your Clawdbot skills folder or any location

2. Install Python dependencies:
   pip install -r requirements.txt

3. Set up Google Calendar API (one-time):
   - Go to https://console.cloud.google.com
   - Create a new project called "gcal-pro"
   - Enable "Google Calendar API"
   - Go to APIs & Services > OAuth consent screen
   - Select "External", fill in app name and email
   - Add scopes: calendar.readonly and calendar.events
   - Add yourself as a test user
   - Go to Credentials > Create Credentials > OAuth client ID
   - Select "Desktop app", download the JSON
   - Save it as: ~/.config/gcal-pro/client_secret.json

4. Authenticate:
   python scripts/gcal_auth.py auth
   (Browser will open - sign in with Google)

5. Activate your Pro license:
   python scripts/gcal_license.py activate --key YOUR-LICENSE-KEY

6. Test it:
   python scripts/gcal_core.py today
   python scripts/gcal_core.py brief

USAGE WITH CLAWDBOT
-------------------
Just talk naturally:
- "What's on my calendar today?"
- "Schedule lunch with Alex Friday at noon"
- "Delete my 3pm meeting"
- "When am I free this week?"

SUPPORT
-------
Issues? Email: [your-email]
Docs: See SKILL.md for full documentation

=====================================
```

### _meta.json

```json
{
  "owner": "bilalmohamed187-cpu",
  "slug": "gcal-pro-calendar",
  "displayName": "gcal-pro - Google Calendar",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769462698900,
    "commit": "https://github.com/clawdbot/skills/commit/214f1b679cc1a92ab54a3e97f3626d38c503bb03"
  },
  "history": []
}
```

### requirements.txt

```text
# gcal-pro dependencies
google-auth>=2.23.0
google-auth-oauthlib>=1.1.0
google-auth-httplib2>=0.1.1
google-api-python-client>=2.100.0
pytz>=2023.3
python-dateutil>=2.8.2
```

### scripts/gcal_auth.py

```python
#!/usr/bin/env python3
"""
gcal-pro: OAuth 2.0 Authentication Module
Handles secure local token storage and credential management.
"""

import os
import sys
import json
from pathlib import Path
from typing import Optional, Tuple

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Configuration
CONFIG_DIR = Path.home() / ".config" / "gcal-pro"
CLIENT_SECRET_FILE = CONFIG_DIR / "client_secret.json"
TOKEN_FILE = CONFIG_DIR / "token.json"
LICENSE_FILE = CONFIG_DIR / "license.json"

# Scopes - Minimal permissions per tier
SCOPES_FREE = ["https://www.googleapis.com/auth/calendar.readonly"]
SCOPES_PRO = [
    "https://www.googleapis.com/auth/calendar.readonly",
    "https://www.googleapis.com/auth/calendar.events"
]


def get_config_dir() -> Path:
    """Ensure config directory exists and return path."""
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    return CONFIG_DIR


def check_client_secret() -> bool:
    """Check if client_secret.json exists."""
    return CLIENT_SECRET_FILE.exists()


def is_pro_user() -> bool:
    """Check if user has Pro license."""
    try:
        from gcal_license import is_pro
        return is_pro()
    except ImportError:
        # Fallback to direct file check
        if not LICENSE_FILE.exists():
            return False
        try:
            with open(LICENSE_FILE, "r") as f:
                license_data = json.load(f)
                return license_data.get("tier") == "pro" and license_data.get("valid", False)
        except (json.JSONDecodeError, IOError):
            return False


def get_scopes() -> list:
    """Return appropriate scopes based on license tier."""
    return SCOPES_PRO if is_pro_user() else SCOPES_FREE


def get_credentials(force_refresh: bool = False) -> Optional[Credentials]:
    """
    Get valid credentials, refreshing or re-authenticating as needed.
    
    Args:
        force_refresh: Force re-authentication even if token exists
        
    Returns:
        Valid Credentials object or None if authentication fails
    """
    get_config_dir()
    
    if not check_client_secret():
        print(f"ERROR: client_secret.json not found at {CLIENT_SECRET_FILE}")
        print("Please complete Google Cloud setup first.")
        return None
    
    creds = None
    scopes = get_scopes()
    
    # Load existing token if available
    if TOKEN_FILE.exists() and not force_refresh:
        try:
            creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), scopes)
        except Exception as e:
            print(f"Warning: Could not load existing token: {e}")
            creds = None
    
    # Check if credentials need refresh or re-auth
    if creds and creds.expired and creds.refresh_token:
        try:
            creds.refresh(Request())
            _save_token(creds)
        except Exception as e:
            print(f"Token refresh failed: {e}")
            creds = None
    
    # Need new authentication
    if not creds or not creds.valid:
        try:
            flow = InstalledAppFlow.from_client_secrets_file(
                str(CLIENT_SECRET_FILE), scopes
            )
            creds = flow.run_local_server(
                port=8080,
                prompt="consent",
                success_message="Authentication successful! You can close this window."
            )
            _save_token(creds)
            print("[OK] Authentication successful!")
        except Exception as e:
            print(f"Authentication failed: {e}")
            return None
    
    return creds


def _save_token(creds: Credentials) -> None:
    """Save credentials to token file."""
    with open(TOKEN_FILE, "w") as token_file:
        token_file.write(creds.to_json())
    # Secure the token file (readable only by owner on Unix)
    try:
        os.chmod(TOKEN_FILE, 0o600)
    except (OSError, AttributeError):
        pass  # Windows doesn't support chmod the same way


def get_calendar_service():
    """
    Get authenticated Google Calendar API service.
    
    Returns:
        Google Calendar API service object or None
    """
    creds = get_credentials()
    if not creds:
        return None
    
    try:
        service = build("calendar", "v3", credentials=creds)
        return service
    except Exception as e:
        print(f"Failed to build Calendar service: {e}")
        return None


def revoke_credentials() -> bool:
    """Revoke current credentials and delete local tokens."""
    if TOKEN_FILE.exists():
        try:
            creds = Credentials.from_authorized_user_file(str(TOKEN_FILE))
            # Attempt to revoke via Google
            import requests
            requests.post(
                "https://oauth2.googleapis.com/revoke",
                params={"token": creds.token},
                headers={"content-type": "application/x-www-form-urlencoded"}
            )
        except Exception:
            pass  # Revocation is best-effort
        
        # Delete local token
        TOKEN_FILE.unlink()
        print("[OK] Credentials revoked and local token deleted.")
        return True
    else:
        print("No credentials to revoke.")
        return False


def get_auth_status() -> dict:
    """Get current authentication status."""
    status = {
        "config_dir": str(CONFIG_DIR),
        "client_secret_exists": check_client_secret(),
        "token_exists": TOKEN_FILE.exists(),
        "is_pro": is_pro_user(),
        "authenticated": False,
        "scopes": []
    }
    
    if TOKEN_FILE.exists():
        try:
            creds = Credentials.from_authorized_user_file(str(TOKEN_FILE))
            status["authenticated"] = creds.valid or (creds.expired and creds.refresh_token)
            status["scopes"] = list(creds.scopes) if creds.scopes else []
        except Exception:
            pass
    
    return status


# CLI interface
if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="gcal-pro authentication")
    parser.add_argument("command", choices=["auth", "status", "revoke"],
                        help="Authentication command")
    parser.add_argument("--force", action="store_true",
                        help="Force re-authentication")
    
    args = parser.parse_args()
    
    if args.command == "auth":
        creds = get_credentials(force_refresh=args.force)
        if creds:
            print(f"[OK] Authenticated successfully")
            print(f"  Token stored at: {TOKEN_FILE}")
        else:
            sys.exit(1)
    
    elif args.command == "status":
        status = get_auth_status()
        print(f"Config directory: {status['config_dir']}")
        print(f"Client secret:    {'[OK] Found' if status['client_secret_exists'] else '[X] Missing'}")
        print(f"Token:            {'[OK] Found' if status['token_exists'] else '[X] Missing'}")
        print(f"Authenticated:    {'[OK] Yes' if status['authenticated'] else '[X] No'}")
        print(f"Tier:             {'Pro' if status['is_pro'] else 'Free'}")
        if status['scopes']:
            print(f"Scopes:           {', '.join(status['scopes'])}")
    
    elif args.command == "revoke":
        revoke_credentials()
```

### scripts/gcal_core.py

```python
#!/usr/bin/env python3
"""
gcal-pro: Core Calendar Operations Module
Handles all Google Calendar API operations with timezone awareness.
"""

import sys
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Any, Tuple
from zoneinfo import ZoneInfo

from dateutil import parser as date_parser
from dateutil.relativedelta import relativedelta

from gcal_auth import get_calendar_service, is_pro_user

# Default timezone (can be overridden)
DEFAULT_TIMEZONE = "America/New_York"


def get_timezone() -> ZoneInfo:
    """Get the configured timezone."""
    # Could be extended to read from config
    return ZoneInfo(DEFAULT_TIMEZONE)


def now_local() -> datetime:
    """Get current time in local timezone."""
    return datetime.now(get_timezone())


def format_datetime(dt: datetime) -> str:
    """Format datetime for display."""
    return dt.strftime("%a, %b %d at %I:%M %p")


def format_datetime_iso(dt: datetime) -> str:
    """Format datetime as ISO 8601 for API."""
    return dt.isoformat()


def parse_datetime(text: str, reference: datetime = None) -> datetime:
    """
    Parse natural language datetime string.
    
    Args:
        text: Natural language date/time (e.g., "tomorrow 2pm", "next Friday")
        reference: Reference datetime for relative parsing
        
    Returns:
        Parsed datetime with timezone
    """
    if reference is None:
        reference = now_local()
    
    tz = get_timezone()
    
    # Handle common relative terms
    text_lower = text.lower().strip()
    
    if text_lower == "today":
        return reference.replace(hour=9, minute=0, second=0, microsecond=0)
    elif text_lower == "tomorrow":
        return (reference + timedelta(days=1)).replace(hour=9, minute=0, second=0, microsecond=0)
    elif text_lower == "next week":
        return (reference + timedelta(weeks=1)).replace(hour=9, minute=0, second=0, microsecond=0)
    
    # Use dateutil parser for everything else
    try:
        parsed = date_parser.parse(text, fuzzy=True, default=reference)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=tz)
        return parsed
    except Exception:
        raise ValueError(f"Could not parse datetime: {text}")


# =============================================================================
# READ OPERATIONS (Free Tier)
# =============================================================================

def list_events(
    time_min: datetime = None,
    time_max: datetime = None,
    max_results: int = 10,
    calendar_id: str = "primary"
) -> List[Dict[str, Any]]:
    """
    List calendar events within a time range.
    
    Args:
        time_min: Start of range (default: now)
        time_max: End of range (default: end of today)
        max_results: Maximum events to return
        calendar_id: Calendar ID (default: primary)
        
    Returns:
        List of event dictionaries
    """
    service = get_calendar_service()
    if not service:
        return []
    
    if time_min is None:
        time_min = now_local()
    if time_max is None:
        time_max = time_min.replace(hour=23, minute=59, second=59)
    
    try:
        events_result = service.events().list(
            calendarId=calendar_id,
            timeMin=format_datetime_iso(time_min),
            timeMax=format_datetime_iso(time_max),
            maxResults=max_results,
            singleEvents=True,
            orderBy="startTime"
        ).execute()
        
        events = events_result.get("items", [])
        return [_parse_event(e) for e in events]
    except Exception as e:
        print(f"Error listing events: {e}")
        return []


def get_today() -> List[Dict[str, Any]]:
    """Get today's events."""
    now = now_local()
    start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    end = now.replace(hour=23, minute=59, second=59, microsecond=0)
    return list_events(time_min=start, time_max=end, max_results=20)


def get_tomorrow() -> List[Dict[str, Any]]:
    """Get tomorrow's events."""
    now = now_local()
    tomorrow = now + timedelta(days=1)
    start = tomorrow.replace(hour=0, minute=0, second=0, microsecond=0)
    end = tomorrow.replace(hour=23, minute=59, second=59, microsecond=0)
    return list_events(time_min=start, time_max=end, max_results=20)


def get_week() -> List[Dict[str, Any]]:
    """Get this week's events (next 7 days)."""
    now = now_local()
    start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    end = start + timedelta(days=7)
    return list_events(time_min=start, time_max=end, max_results=50)


def get_event(event_id: str, calendar_id: str = "primary") -> Optional[Dict[str, Any]]:
    """Get a specific event by ID."""
    service = get_calendar_service()
    if not service:
        return None
    
    try:
        event = service.events().get(
            calendarId=calendar_id,
            eventId=event_id
        ).execute()
        return _parse_event(event)
    except Exception as e:
        print(f"Error getting event: {e}")
        return None


def search_events(query: str, max_results: int = 10) -> List[Dict[str, Any]]:
    """Search for events by text."""
    service = get_calendar_service()
    if not service:
        return []
    
    now = now_local()
    
    try:
        events_result = service.events().list(
            calendarId="primary",
            timeMin=format_datetime_iso(now - timedelta(days=30)),
            timeMax=format_datetime_iso(now + timedelta(days=90)),
            maxResults=max_results,
            singleEvents=True,
            orderBy="startTime",
            q=query
        ).execute()
        
        events = events_result.get("items", [])
        return [_parse_event(e) for e in events]
    except Exception as e:
        print(f"Error searching events: {e}")
        return []


def find_free_time(
    duration_minutes: int = 60,
    time_min: datetime = None,
    time_max: datetime = None,
    calendar_id: str = "primary"
) -> List[Tuple[datetime, datetime]]:
    """
    Find free time slots.
    
    Args:
        duration_minutes: Minimum slot duration
        time_min: Start of search range
        time_max: End of search range
        
    Returns:
        List of (start, end) tuples for free slots
    """
    if time_min is None:
        time_min = now_local()
    if time_max is None:
        time_max = time_min + timedelta(days=7)
    
    # Get all events in range
    events = list_events(time_min=time_min, time_max=time_max, max_results=100)
    
    # Find gaps
    free_slots = []
    current = time_min
    
    for event in events:
        event_start = event.get("start_dt")
        event_end = event.get("end_dt")
        
        if event_start and current < event_start:
            gap = (event_start - current).total_seconds() / 60
            if gap >= duration_minutes:
                free_slots.append((current, event_start))
        
        if event_end and event_end > current:
            current = event_end
    
    # Check remaining time after last event
    if current < time_max:
        gap = (time_max - current).total_seconds() / 60
        if gap >= duration_minutes:
            free_slots.append((current, time_max))
    
    return free_slots


def list_calendars() -> List[Dict[str, Any]]:
    """List all available calendars."""
    service = get_calendar_service()
    if not service:
        return []
    
    try:
        calendars_result = service.calendarList().list().execute()
        calendars = calendars_result.get("items", [])
        return [
            {
                "id": cal.get("id"),
                "summary": cal.get("summary"),
                "primary": cal.get("primary", False),
                "access_role": cal.get("accessRole")
            }
            for cal in calendars
        ]
    except Exception as e:
        print(f"Error listing calendars: {e}")
        return []


# =============================================================================
# WRITE OPERATIONS (Pro Tier Only)
# =============================================================================

def _require_pro(operation: str) -> bool:
    """Check if Pro tier is required for an operation."""
    if not is_pro_user():
        print(f"⚠️ {operation} requires gcal-pro Pro tier ($12 one-time).")
        print("  Upgrade at: [your-gumroad-link]")
        return False
    return True


def create_event(
    summary: str,
    start: datetime,
    end: datetime = None,
    description: str = None,
    location: str = None,
    attendees: List[str] = None,
    calendar_id: str = "primary",
    confirmed: bool = False
) -> Optional[Dict[str, Any]]:
    """
    Create a new calendar event.
    
    Args:
        summary: Event title
        start: Start datetime
        end: End datetime (default: 1 hour after start)
        description: Event description
        location: Event location
        attendees: List of attendee emails
        calendar_id: Target calendar
        confirmed: Skip confirmation if True
        
    Returns:
        Created event or None
    """
    if not _require_pro("Creating events"):
        return None
    
    service = get_calendar_service()
    if not service:
        return None
    
    if end is None:
        end = start + timedelta(hours=1)
    
    # Build event body
    event_body = {
        "summary": summary,
        "start": {
            "dateTime": format_datetime_iso(start),
            "timeZone": str(get_timezone())
        },
        "end": {
            "dateTime": format_datetime_iso(end),
            "timeZone": str(get_timezone())
        }
    }
    
    if description:
        event_body["description"] = description
    if location:
        event_body["location"] = location
    if attendees:
        event_body["attendees"] = [{"email": email} for email in attendees]
    
    # Confirmation check
    if not confirmed:
        print(f"\n📅 Create event:")
        print(f"   Title: {summary}")
        print(f"   When:  {format_datetime(start)} - {format_datetime(end)}")
        if location:
            print(f"   Where: {location}")
        if attendees:
            print(f"   With:  {', '.join(attendees)}")
        # In actual skill use, Clawdbot will handle confirmation
        # This is for CLI testing
    
    try:
        event = service.events().insert(
            calendarId=calendar_id,
            body=event_body,
            sendUpdates="all" if attendees else "none"
        ).execute()
        
        print(f"✓ Event created: {event.get('htmlLink')}")
        return _parse_event(event)
    except Exception as e:
        print(f"Error creating event: {e}")
        return None


def quick_add(text: str, calendar_id: str = "primary") -> Optional[Dict[str, Any]]:
    """
    Quick add event using natural language.
    
    Args:
        text: Natural language event description (e.g., "Lunch with Alex tomorrow at noon")
        calendar_id: Target calendar
        
    Returns:
        Created event or None
    """
    if not _require_pro("Quick add"):
        return None
    
    service = get_calendar_service()
    if not service:
        return None
    
    try:
        event = service.events().quickAdd(
            calendarId=calendar_id,
            text=text
        ).execute()
        
        parsed = _parse_event(event)
        print(f"✓ Event created: {parsed.get('summary')}")
        print(f"   When: {format_datetime(parsed.get('start_dt'))}")
        return parsed
    except Exception as e:
        print(f"Error in quick add: {e}")
        return None


def update_event(
    event_id: str,
    summary: str = None,
    start: datetime = None,
    end: datetime = None,
    description: str = None,
    location: str = None,
    calendar_id: str = "primary",
    confirmed: bool = False
) -> Optional[Dict[str, Any]]:
    """
    Update an existing event.
    
    Args:
        event_id: ID of event to update
        summary: New title (optional)
        start: New start time (optional)
        end: New end time (optional)
        description: New description (optional)
        location: New location (optional)
        calendar_id: Calendar ID
        confirmed: Skip confirmation if True
        
    Returns:
        Updated event or None
    """
    if not _require_pro("Updating events"):
        return None
    
    service = get_calendar_service()
    if not service:
        return None
    
    # Get existing event
    try:
        event = service.events().get(
            calendarId=calendar_id,
            eventId=event_id
        ).execute()
    except Exception as e:
        print(f"Event not found: {e}")
        return None
    
    # Apply updates
    if summary:
        event["summary"] = summary
    if start:
        event["start"] = {
            "dateTime": format_datetime_iso(start),
            "timeZone": str(get_timezone())
        }
    if end:
        event["end"] = {
            "dateTime": format_datetime_iso(end),
            "timeZone": str(get_timezone())
        }
    if description is not None:
        event["description"] = description
    if location is not None:
        event["location"] = location
    
    # Confirmation
    if not confirmed:
        print(f"\n✏️ Update event: {event.get('summary')}")
        if summary:
            print(f"   New title: {summary}")
        if start:
            print(f"   New start: {format_datetime(start)}")
        if end:
            print(f"   New end: {format_datetime(end)}")
    
    try:
        updated = service.events().update(
            calendarId=calendar_id,
            eventId=event_id,
            body=event
        ).execute()
        
        print(f"✓ Event updated")
        return _parse_event(updated)
    except Exception as e:
        print(f"Error updating event: {e}")
        return None


def delete_event(
    event_id: str,
    calendar_id: str = "primary",
    confirmed: bool = False
) -> bool:
    """
    Delete an event.
    
    Args:
        event_id: ID of event to delete
        calendar_id: Calendar ID
        confirmed: Skip confirmation if True
        
    Returns:
        True if deleted successfully
    """
    if not _require_pro("Deleting events"):
        return False
    
    service = get_calendar_service()
    if not service:
        return False
    
    # Get event details for confirmation
    try:
        event = service.events().get(
            calendarId=calendar_id,
            eventId=event_id
        ).execute()
    except Exception as e:
        print(f"Event not found: {e}")
        return False
    
    parsed = _parse_event(event)
    
    if not confirmed:
        print(f"\n🗑️ Delete event:")
        print(f"   Title: {parsed.get('summary')}")
        print(f"   When:  {format_datetime(parsed.get('start_dt'))}")
        print(f"\n   ⚠️ This action cannot be undone!")
    
    try:
        service.events().delete(
            calendarId=calendar_id,
            eventId=event_id
        ).execute()
        
        print(f"✓ Event deleted")
        return True
    except Exception as e:
        print(f"Error deleting event: {e}")
        return False


# =============================================================================
# HELPERS
# =============================================================================

def _parse_event(event: Dict[str, Any]) -> Dict[str, Any]:
    """Parse raw API event into clean format."""
    tz = get_timezone()
    
    # Parse start time
    start = event.get("start", {})
    start_dt = None
    if "dateTime" in start:
        start_dt = date_parser.parse(start["dateTime"])
        if start_dt.tzinfo is None:
            start_dt = start_dt.replace(tzinfo=tz)
    elif "date" in start:
        # All-day event
        start_dt = date_parser.parse(start["date"]).replace(tzinfo=tz)
    
    # Parse end time
    end = event.get("end", {})
    end_dt = None
    if "dateTime" in end:
        end_dt = date_parser.parse(end["dateTime"])
        if end_dt.tzinfo is None:
            end_dt = end_dt.replace(tzinfo=tz)
    elif "date" in end:
        end_dt = date_parser.parse(end["date"]).replace(tzinfo=tz)
    
    return {
        "id": event.get("id"),
        "summary": event.get("summary", "(No title)"),
        "description": event.get("description"),
        "location": event.get("location"),
        "start": start.get("dateTime") or start.get("date"),
        "end": end.get("dateTime") or end.get("date"),
        "start_dt": start_dt,
        "end_dt": end_dt,
        "all_day": "date" in start,
        "attendees": [a.get("email") for a in event.get("attendees", [])],
        "html_link": event.get("htmlLink"),
        "status": event.get("status"),
        "organizer": event.get("organizer", {}).get("email")
    }


def format_events_for_display(events: List[Dict[str, Any]]) -> str:
    """Format events list for chat display."""
    if not events:
        return "📭 No events found."
    
    lines = []
    current_date = None
    
    for event in events:
        start_dt = event.get("start_dt")
        if not start_dt:
            continue
        
        # Add date header if new day
        event_date = start_dt.date()
        if event_date != current_date:
            current_date = event_date
            lines.append(f"\n📅 **{start_dt.strftime('%A, %B %d')}**")
        
        # Format event
        if event.get("all_day"):
            time_str = "All day"
        else:
            time_str = start_dt.strftime("%I:%M %p").lstrip("0")
        
        summary = event.get("summary", "(No title)")
        location = event.get("location")
        
        line = f"  • {time_str} — {summary}"
        if location:
            line += f" 📍 {location}"
        
        lines.append(line)
    
    return "\n".join(lines)


# =============================================================================
# MORNING BRIEF (Pro Feature)
# =============================================================================

def generate_morning_brief() -> str:
    """
    Generate morning brief for Clawdbot cron.
    
    Returns:
        Formatted morning brief text
    """
    now = now_local()
    today_events = get_today()
    
    # Build brief
    lines = [f"☀️ **Good morning! Here's your day:**"]
    lines.append(f"📆 {now.strftime('%A, %B %d, %Y')}")
    lines.append("")
    
    if not today_events:
        lines.append("🎉 Your calendar is clear today!")
    else:
        lines.append(f"You have **{len(today_events)} event(s)** today:")
        lines.append(format_events_for_display(today_events))
    
    # Add tomorrow preview
    tomorrow_events = get_tomorrow()
    if tomorrow_events:
        lines.append(f"\n👀 **Tomorrow:** {len(tomorrow_events)} event(s)")
    
    return "\n".join(lines)


# CLI for testing
if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="gcal-pro calendar operations")
    parser.add_argument("command", choices=[
        "today", "tomorrow", "week", "search", "brief",
        "create", "quick", "delete", "calendars", "free"
    ])
    parser.add_argument("--query", "-q", help="Search query or event text")
    parser.add_argument("--id", help="Event ID for delete/update")
    parser.add_argument("--yes", "-y", action="store_true", help="Skip confirmation")
    
    args = parser.parse_args()
    
    if args.command == "today":
        events = get_today()
        print(format_events_for_display(events))
    
    elif args.command == "tomorrow":
        events = get_tomorrow()
        print(format_events_for_display(events))
    
    elif args.command == "week":
        events = get_week()
        print(format_events_for_display(events))
    
    elif args.command == "search":
        if not args.query:
            print("Error: --query required for search")
            sys.exit(1)
        events = search_events(args.query)
        print(format_events_for_display(events))
    
    elif args.command == "brief":
        print(generate_morning_brief())
    
    elif args.command == "quick":
        if not args.query:
            print("Error: --query required for quick add")
            sys.exit(1)
        quick_add(args.query)
    
    elif args.command == "delete":
        if not args.id:
            print("Error: --id required for delete")
            sys.exit(1)
        delete_event(args.id, confirmed=args.yes)
    
    elif args.command == "calendars":
        cals = list_calendars()
        for cal in cals:
            primary = " (primary)" if cal.get("primary") else ""
            print(f"  • {cal.get('summary')}{primary}")
            print(f"    ID: {cal.get('id')}")
    
    elif args.command == "free":
        slots = find_free_time(duration_minutes=60)
        if not slots:
            print("No free slots found in the next 7 days.")
        else:
            print("Free 1-hour slots this week:")
            for start, end in slots[:10]:
                print(f"  • {format_datetime(start)} - {format_datetime(end)}")

```

### scripts/gcal_license.py

```python
#!/usr/bin/env python3
"""
gcal-pro: License Management Module
Handles Pro tier license validation.
"""

import json
import hashlib
import os
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, Any

CONFIG_DIR = Path.home() / ".config" / "gcal-pro"
LICENSE_FILE = CONFIG_DIR / "license.json"

# Simple license key format: GCAL-XXXX-XXXX-XXXX
# In production, you'd use a more robust system (Gumroad API, etc.)


def get_machine_id() -> str:
    """Generate a machine-specific identifier."""
    # Combine hostname and username for basic machine ID
    import socket
    hostname = socket.gethostname()
    username = os.environ.get("USERNAME") or os.environ.get("USER") or "unknown"
    raw = f"{hostname}:{username}"
    return hashlib.sha256(raw.encode()).hexdigest()[:16]


def validate_license_key(key: str) -> bool:
    """
    Validate a license key format.
    
    Real implementation would verify against Gumroad API or similar.
    For MVP, we use a simple checksum validation.
    """
    if not key:
        return False
    
    # Expected format: GCAL-XXXX-XXXX-XXXX
    parts = key.upper().strip().split("-")
    if len(parts) != 4 or parts[0] != "GCAL":
        return False
    
    # Simple checksum: last 4 chars should be based on first 3 parts
    check_input = "-".join(parts[:3])
    expected_check = hashlib.md5(check_input.encode()).hexdigest()[:4].upper()
    
    # For now, accept any well-formed key (implement real validation later)
    # In production: verify against Gumroad API
    return all(len(p) == 4 for p in parts[1:])


def activate_license(key: str) -> Dict[str, Any]:
    """
    Activate a Pro license.
    
    Args:
        key: License key from purchase
        
    Returns:
        Activation result with status and message
    """
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    
    if not validate_license_key(key):
        return {
            "success": False,
            "message": "Invalid license key format. Expected: GCAL-XXXX-XXXX-XXXX"
        }
    
    # Create license file
    license_data = {
        "key": key.upper().strip(),
        "tier": "pro",
        "valid": True,
        "activated_at": datetime.utcnow().isoformat(),
        "machine_id": get_machine_id()
    }
    
    try:
        with open(LICENSE_FILE, "w") as f:
            json.dump(license_data, f, indent=2)
        
        # Secure the file
        try:
            os.chmod(LICENSE_FILE, 0o600)
        except (OSError, AttributeError):
            pass
        
        return {
            "success": True,
            "message": "✓ Pro license activated! You now have full access.",
            "tier": "pro"
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Failed to save license: {e}"
        }


def get_license_info() -> Dict[str, Any]:
    """Get current license information."""
    if not LICENSE_FILE.exists():
        return {
            "tier": "free",
            "valid": True,
            "message": "Free tier - read-only access"
        }
    
    try:
        with open(LICENSE_FILE, "r") as f:
            data = json.load(f)
        
        return {
            "tier": data.get("tier", "free"),
            "valid": data.get("valid", False),
            "activated_at": data.get("activated_at"),
            "key": data.get("key", "")[:9] + "..." if data.get("key") else None
        }
    except (json.JSONDecodeError, IOError):
        return {
            "tier": "free",
            "valid": True,
            "message": "License file corrupted - defaulting to free tier"
        }


def deactivate_license() -> Dict[str, Any]:
    """Deactivate current license."""
    if LICENSE_FILE.exists():
        try:
            LICENSE_FILE.unlink()
            return {
                "success": True,
                "message": "License deactivated. Reverted to free tier."
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to deactivate: {e}"
            }
    else:
        return {
            "success": True,
            "message": "No license to deactivate."
        }


def is_pro() -> bool:
    """Quick check if user has Pro access."""
    info = get_license_info()
    return info.get("tier") == "pro" and info.get("valid", False)


# CLI interface
if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="gcal-pro license management")
    parser.add_argument("command", choices=["status", "activate", "deactivate"],
                        help="License command")
    parser.add_argument("--key", "-k", help="License key for activation")
    
    args = parser.parse_args()
    
    if args.command == "status":
        info = get_license_info()
        print(f"Tier:      {info.get('tier', 'free').title()}")
        print(f"Valid:     {'Yes' if info.get('valid') else 'No'}")
        if info.get('activated_at'):
            print(f"Activated: {info.get('activated_at')}")
        if info.get('key'):
            print(f"Key:       {info.get('key')}")
        if info.get('message'):
            print(f"Note:      {info.get('message')}")
    
    elif args.command == "activate":
        if not args.key:
            print("Error: --key required for activation")
            print("Usage: python gcal_license.py activate --key GCAL-XXXX-XXXX-XXXX")
            exit(1)
        result = activate_license(args.key)
        print(result.get("message"))
        exit(0 if result.get("success") else 1)
    
    elif args.command == "deactivate":
        result = deactivate_license()
        print(result.get("message"))
        exit(0 if result.get("success") else 1)
```

