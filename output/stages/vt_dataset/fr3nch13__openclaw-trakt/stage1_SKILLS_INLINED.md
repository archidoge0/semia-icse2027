---
name: openclaw-trakt
description: Track and recommend TV shows and movies using Trakt.tv. Use when the user asks for show/movie recommendations, wants to track what they're watching, check their watchlist, or get personalized suggestions based on their viewing history. Requires Trakt.tv account with Pro subscription for full functionality.
---

# Trakt.tv Integration for OpenClaw

Integrate with Trakt.tv to track watch history and provide personalized show/movie recommendations.

**📚 Trakt API Documentation:** <https://trakt.docs.apiary.io/>

## First-Time Setup Required

**Before using this skill, run the interactive setup:**

### Automated Setup (Recommended)
```bash
python3 scripts/setup.py
```

This will guide you through:
1. Installing dependencies
2. Creating a Trakt application
3. Configuring credentials
4. Authenticating with PIN
5. Testing the integration

### Manual Setup
If automated setup doesn't work, follow the manual steps in the Setup section below.

### Interactive Setup for OpenClaw
When a user asks to "install Trakt" or "set up Trakt integration," OpenClaw should:
1. Read `INSTALL.md` for detailed interactive flow
2. Or run `python3 scripts/setup.py` and guide user through prompts

---

## Features

- Track watch history (automatically synced by Trakt from streaming services)
- Get personalized recommendations based on viewing habits
- Access user watchlists and collections
- Search for shows and movies
- View trending content

## Prerequisites

1. **Python dependencies:**
   ```bash
   # Install via pip (with --break-system-packages if needed)
   pip3 install requests
   
   # OR use a virtual environment (recommended)
   python3 -m venv ~/.openclaw-venv
   source ~/.openclaw-venv/bin/activate
   pip install requests
   ```
   
   Alternatively, install via Homebrew if available:
   ```bash
   brew install python-requests
   ```

2. **Trakt.tv account** with Pro subscription (required for automatic watch tracking)

3. **Trakt API application** - Create at <https://trakt.tv/oauth/applications>

4. **Configuration file:** `~/.openclaw/trakt_config.json` (see setup below)

## Setup

### 1. Create Trakt Application

1. Visit <https://trakt.tv/oauth/applications>
2. Click "New Application"
3. Fill in the form:
   - Name: "OpenClaw Assistant"
   - Description: "Personal AI assistant integration"
   - Redirect URI: `urn:ietf:wg:oauth:2.0:oob` (for PIN auth)
   - Permissions: Check all that apply
4. Save and note your Client ID and Client Secret

### 2. Create Configuration File

Create `~/.openclaw/trakt_config.json` with your credentials:

```json
{
  "client_id": "YOUR_CLIENT_ID_HERE",
  "client_secret": "YOUR_CLIENT_SECRET_HERE",
  "access_token": "",
  "refresh_token": ""
}
```

Replace `YOUR_CLIENT_ID_HERE` and `YOUR_CLIENT_SECRET_HERE` with your actual values from step 1.

**Note:** Leave `access_token` and `refresh_token` empty - they'll be filled automatically after authentication.

### 3. Authenticate

Run the authentication script:

```bash
python3 scripts/trakt_client.py auth
```

This will output a PIN URL. Visit it, authorize the app, and run:

```bash
python3 scripts/trakt_client.py auth <PIN>
```

Authentication tokens are saved to `~/.openclaw/trakt_config.json`

## Usage

### Get Recommendations

When a user asks for show/movie recommendations:

```bash
python3 scripts/trakt_client.py recommend
```

This returns personalized recommendations based on the user's watch history and ratings.

### Check Watch History

```bash
python3 scripts/trakt_client.py history
```

Returns the user's recent watch history.

### View Watchlist

```bash
python3 scripts/trakt_client.py watchlist
```

Shows content the user has saved to watch later.

### Search

```bash
python3 scripts/trakt_client.py search "Breaking Bad"
```

Search for specific shows or movies.

### Trending Content

```bash
python3 scripts/trakt_client.py trending
```

Get currently trending shows and movies.

## Recommendation Workflow

When a user asks "What should I watch?" or similar:

1. **Get personalized recommendations:**
   ```bash
   python3 scripts/trakt_client.py recommend
   ```

2. **Parse the results** and present them naturally:
   - Show title, year, rating
   - Brief description/genre
   - Why it's recommended (if available)

3. **Optionally check watchlist** to avoid suggesting shows they already plan to watch

4. **Consider recent history** to avoid re-suggesting recently watched content

## API Reference

See `references/api.md` for detailed Trakt API endpoint documentation.

## Common Use Cases

**"What should I watch tonight?"**
- Get recommendations, filter by mood/genre if specified
- Check trending if user wants something popular

**"Add [show] to my watchlist"**
- Search for the show
- Add to Trakt watchlist (requires additional endpoint implementation)

**"What have I been watching lately?"**
- Get watch history
- Summarize recent shows/movies

**"Is [show] trending?"**
- Get trending list
- Search for specific show

## Limitations

- Trakt Pro subscription required for automatic watch tracking from streaming services
- Recommendations improve over time as watch history grows
- API rate limits apply: 1000 requests per 5 minutes (authenticated)
- Full API documentation: <https://trakt.docs.apiary.io/>

## Troubleshooting

**"Authentication failed"**
- Verify CLIENT_ID and CLIENT_SECRET are set correctly in `~/.openclaw/trakt_config.json`
- Ensure PIN is copied accurately (case-sensitive)
- Check that your Trakt application has proper permissions

**"No recommendations returned"**
- User may not have enough watch history yet
- Try falling back to trending content
- Ensure user has rated some content on Trakt

**"API request failed"**
- Check authentication token hasn't expired
- Verify network connectivity
- Check Trakt API status: https://status.trakt.tv

## [Additional Markdown]

### INSTALL.md

# Interactive Installation Guide for OpenClaw

This guide is designed to be followed by OpenClaw to help users set up the Trakt integration interactively.

## Overview

OpenClaw should guide the user through each step, asking questions and creating files automatically.

## Step 1: Verify Prerequisites

**Check:** Python dependencies installed
```bash
python3 -c "import requests" 2>&1
```

**If fails:** Install requests
```bash
pip3 install requests --break-system-packages
```

## Step 2: Create Trakt Application

**Action:** Open browser to Trakt application creation page

**Tell user:**
"I'm going to help you set up Trakt integration. First, you need to create a Trakt application.

I'll open the Trakt applications page in your browser. Please:
1. Click 'New Application'
2. Fill in these fields:
   - **Name:** OpenClaw Assistant
   - **Description:** Personal AI assistant integration
   - **Redirect URI:** `urn:ietf:wg:oauth:2.0:oob`
3. Check the permissions you want (recommend all)
4. Click 'Save App'

Let me know when you're ready!"

**Browser command:**
```bash
open https://trakt.tv/oauth/applications
```

**Wait for user confirmation:** "Have you created the application? (Type 'yes' when done)"

## Step 3: Collect Credentials

**Ask user:**
"Great! Now I need two pieces of information from your new Trakt application:

1. What is your **Client ID**?"

**Wait for response, store as:** `CLIENT_ID`

**Ask user:**
"2. What is your **Client Secret**?"

**Wait for response, store as:** `CLIENT_SECRET`

## Step 4: Create Configuration File

**Action:** Create `~/.openclaw/trakt_config.json`

**Tell user:**
"Perfect! I'm creating your configuration file now..."

**Create file:**
```bash
mkdir -p ~/.openclaw
cat > ~/.openclaw/trakt_config.json << EOF
{
  "client_id": "${CLIENT_ID}",
  "client_secret": "${CLIENT_SECRET}",
  "access_token": "",
  "refresh_token": ""
}
EOF
```

**Confirm:**
"✓ Configuration file created at ~/.openclaw/trakt_config.json"

## Step 5: Authenticate with PIN

**Action:** Get PIN URL

**Tell user:**
"Now we need to authenticate with Trakt. I'm going to open a page where you can authorize OpenClaw.

Please:
1. Log in to Trakt if prompted
2. Click 'Authorize' or 'Yes'
3. Copy the PIN code that appears

Opening authorization page now..."

**Run command:**
```bash
python3 ~/.openclaw/skills/openclaw-trakt/scripts/trakt_client.py auth
```

**This outputs the PIN URL - extract it and open in browser:**
```bash
open <PIN_URL_FROM_OUTPUT>
```

**Ask user:**
"What is the PIN code you received?"

**Wait for response, store as:** `PIN`

## Step 6: Complete Authentication

**Run command:**
```bash
python3 ~/.openclaw/skills/openclaw-trakt/scripts/trakt_client.py auth ${PIN}
```

**If successful:**
"✓ Authentication successful! Your tokens have been saved."

**If failed:**
"✗ Authentication failed. Let me check your configuration..."
[Offer to retry or troubleshoot]

## Step 7: Test the Integration

**Tell user:**
"Let's test it out! I'll fetch some recommendations for you..."

**Run command:**
```bash
python3 ~/.openclaw/skills/openclaw-trakt/scripts/trakt_client.py recommend
```

**If successful (returns JSON with shows):**
"🎬 Success! The Trakt integration is working! 

Here are some shows you might like:
[Parse and display recommendations]

You can now ask me things like:
- 'What should I watch?'
- 'What have I been watching lately?'
- 'What's trending?'
- 'Search for Breaking Bad'

Setup complete! 🎉"

**If failed:**
"Hmm, something's not working. Let me help troubleshoot..."
[Check config file, check auth tokens, offer to retry]

## Troubleshooting Steps

### Authentication Failed
- Verify Client ID and Secret in config file
- Check if PIN was copied correctly (case-sensitive)
- Verify Trakt application has proper permissions
- Try regenerating Client Secret in Trakt

### No Recommendations
- User may need to rate some shows on Trakt first
- Encourage user to connect streaming services (Trakt Pro)
- Can fall back to trending content

### Module Not Found
- Reinstall requests: `pip3 install requests --break-system-packages`

## Quick Reference

**Config file location:** `~/.openclaw/trakt_config.json`
**Script location:** `~/.openclaw/skills/openclaw-trakt/scripts/trakt_client.py`
**Commands:**
- Auth: `python3 scripts/trakt_client.py auth [PIN]`
- Recommend: `python3 scripts/trakt_client.py recommend`
- History: `python3 scripts/trakt_client.py history`
- Trending: `python3 scripts/trakt_client.py trending`
- Search: `python3 scripts/trakt_client.py search "query"`

### README.md

# openclaw-trakt

🎬 Trakt.tv integration skill for OpenClaw - Track and recommend TV shows and movies

## Overview

This OpenClaw skill integrates with [Trakt.tv](https://trakt.tv) to provide:

- 📺 **Personalized recommendations** based on your watch history
- 📊 **Watch history tracking** (synced automatically with Trakt Pro)
- 📝 **Watchlist management** 
- 🔍 **Search** for shows and movies
- 📈 **Trending content** discovery

## Features

- ✅ Simple PIN-based authentication
- ✅ Native Trakt recommendation API
- ✅ Access to watch history, watchlist, and trending content
- ✅ Full search functionality
- ✅ Automatic token storage and refresh
- ✅ CLI interface for testing

## Installation

### Automated Setup (Easiest!)

Run the interactive setup wizard:

```bash
cd ~/.openclaw/skills/openclaw-trakt
python3 scripts/setup.py
```

This will guide you through the entire setup process automatically:
- Install dependencies
- Help you create a Trakt application
- Configure credentials
- Authenticate with PIN
- Test the integration

### Manual Setup

If you prefer to configure manually, follow these steps:

### 1. Install Dependencies

```bash
pip3 install requests --break-system-packages

# OR use a virtual environment (recommended)
python3 -m venv ~/.openclaw-venv
source ~/.openclaw-venv/bin/activate
pip install requests
```

### 2. Create Trakt Application

1. Go to <https://trakt.tv/oauth/applications>
2. Click "New Application"
3. Fill in:
   - **Name:** OpenClaw Assistant
   - **Redirect URI:** `urn:ietf:wg:oauth:2.0:oob`
4. Save and copy your **Client ID** and **Client Secret**

### 3. Create Configuration File

Create `~/.openclaw/trakt_config.json`:

```json
{
  "client_id": "YOUR_CLIENT_ID_HERE",
  "client_secret": "YOUR_CLIENT_SECRET_HERE",
  "access_token": "",
  "refresh_token": ""
}
```

Replace the placeholder values with your actual Client ID and Secret. Leave `access_token` and `refresh_token` empty.

### 4. Authenticate

```bash
# Get PIN URL
python3 scripts/trakt_client.py auth

# Visit the URL, authorize, copy PIN, then:
python3 scripts/trakt_client.py auth <YOUR_PIN>
```

Authentication tokens are saved to `~/.openclaw/trakt_config.json`

## Usage

### Get Recommendations
```bash
python3 scripts/trakt_client.py recommend
```

### Watch History
```bash
python3 scripts/trakt_client.py history
```

### Watchlist
```bash
python3 scripts/trakt_client.py watchlist
```

### Search
```bash
python3 scripts/trakt_client.py search "Breaking Bad"
```

### Trending
```bash
python3 scripts/trakt_client.py trending
```

## How OpenClaw Uses It

When you ask your OpenClaw assistant:

- **"What should I watch?"** → Runs `recommend` command
- **"What have I been watching?"** → Runs `history` command
- **"What's trending?"** → Runs `trending` command
- **"Search for Breaking Bad"** → Runs `search` command

The skill automatically triggers when Trakt-related queries are detected.

## Skill Structure

```
openclaw-trakt/
├── SKILL.md              # OpenClaw skill documentation
├── scripts/
│   └── trakt_client.py   # Full Trakt API client
├── references/
│   └── api.md            # Trakt API reference
└── requirements.txt      # Python dependencies
```

## Requirements

- Python 3.7+
- `requests` library
- Trakt.tv account (Pro subscription recommended for auto-tracking)
- Trakt API application credentials

## API Reference

See [references/api.md](references/api.md) for detailed Trakt API endpoint documentation.

## Troubleshooting

### "Module 'requests' not found"
```bash
pip3 install requests --break-system-packages
```

### "Authentication failed"
- Double-check your credentials in `~/.openclaw/trakt_config.json`
- Ensure PIN is copied exactly (case-sensitive)
- Verify your Trakt application has proper permissions

### "No recommendations"
- You need watch history on Trakt first
- Trakt Pro subscription required for auto-tracking
- Try rating some shows on Trakt to improve recommendations

## Technical Details

- **Auth Method:** PIN-based OAuth
- **API Version:** Trakt API v2
- **Storage:** `~/.openclaw/trakt_config.json`
- **Rate Limits:** 1000 requests per 5 minutes (authenticated)

## Links

- 🌐 [Trakt.tv](https://trakt.tv)
- 📚 [API Documentation](https://trakt.docs.apiary.io)
- 🔑 [Create App](https://trakt.tv/oauth/applications)
- 🦞 [OpenClaw](https://openclaw.ai)

## License

MIT

---

Built for OpenClaw | February 2026

### references/api.md

# Trakt API Reference

Base URL: `https://api.trakt.tv`

All requests require:
- Header: `trakt-api-key: <client_id>`
- Header: `trakt-api-version: 2`
- Header: `Authorization: Bearer <access_token>` (for authenticated endpoints)

## Authentication

### Device Authorization (PIN Auth)

**Step 1: Generate Device Code**
```http
POST /oauth/device/code
Content-Type: application/json

{
  "client_id": "<client_id>"
}
```

Response:
```json
{
  "device_code": "...",
  "user_code": "...",
  "verification_url": "https://trakt.tv/activate",
  "expires_in": 600,
  "interval": 5
}
```

**Step 2: Poll for Token**
```http
POST /oauth/device/token
Content-Type: application/json

{
  "code": "<device_code>",
  "client_id": "<client_id>",
  "client_secret": "<client_secret>"
}
```

Response:
```json
{
  "access_token": "...",
  "token_type": "bearer",
  "expires_in": 7776000,
  "refresh_token": "...",
  "scope": "public",
  "created_at": 1234567890
}
```

### PIN Auth (Simplified)

Navigate user to: `https://trakt.tv/pin/<client_id>`

They get a PIN, then:
```http
POST /oauth/device/token
Content-Type: application/json

{
  "code": "<pin>",
  "client_id": "<client_id>",
  "client_secret": "<client_secret>"
}
```

## Watch History

### Get Watched History
```http
GET /sync/history/{type}/{id}
Authorization: Bearer <access_token>
```

Parameters:
- `type`: `shows`, `movies`, `seasons`, `episodes`
- `id` (optional): Specific item ID
- Query params:
  - `page`: Page number (default: 1)
  - `limit`: Items per page (default: 10, max: 100)
  - `start_at`: ISO 8601 date (filter by date)
  - `end_at`: ISO 8601 date

Example Response:
```json
[
  {
    "id": 123456,
    "watched_at": "2026-02-04T00:00:00.000Z",
    "action": "watch",
    "type": "episode",
    "episode": {
      "season": 1,
      "number": 1,
      "title": "Pilot",
      "ids": {
        "trakt": 123,
        "tvdb": 456,
        "imdb": "tt1234567",
        "tmdb": 789
      }
    },
    "show": {
      "title": "Breaking Bad",
      "year": 2008,
      "ids": {...}
    }
  }
]
```

## Recommendations

### Get Personalized Recommendations
```http
GET /recommendations/{type}
Authorization: Bearer <access_token>
```

Parameters:
- `type`: `shows` or `movies`
- Query params:
  - `ignore_collected`: true/false (default: false)
  - `ignore_watchlisted`: true/false (default: false)
  - `limit`: Number of results (default: 10)

Example Response:
```json
[
  {
    "title": "Better Call Saul",
    "year": 2015,
    "ids": {
      "trakt": 12345,
      "slug": "better-call-saul",
      "tvdb": 273181,
      "imdb": "tt3032476",
      "tmdb": 60059
    },
    "overview": "Six years before Saul Goodman meets Walter White...",
    "rating": 8.7,
    "votes": 12345,
    "genres": ["drama", "crime"]
  }
]
```

## Watchlist

### Get Watchlist
```http
GET /sync/watchlist/{type}/{sort}
Authorization: Bearer <access_token>
```

Parameters:
- `type`: `shows`, `movies`, `seasons`, `episodes`
- `sort` (optional): `rank`, `added`, `title`, `released`, `runtime`, `popularity`, `percentage`, `votes`, `random`

## Search

### Search for Shows/Movies
```http
GET /search/{type}
```

Parameters:
- `type`: Comma-separated: `movie`, `show`, `episode`, `person`, `list`
- Query params:
  - `query`: Search query (required)
  - `years`: Comma-separated year range (e.g., `2010-2020`)
  - `genres`: Comma-separated genres
  - `languages`: Comma-separated language codes
  - `limit`: Results per page (default: 10)

Example:
```http
GET /search/show?query=breaking+bad&limit=5
```

Response:
```json
[
  {
    "type": "show",
    "score": 100.0,
    "show": {
      "title": "Breaking Bad",
      "year": 2008,
      "ids": {...}
    }
  }
]
```

## Trending

### Get Trending Content
```http
GET /{type}/trending
```

Parameters:
- `type`: `shows` or `movies`
- Query params:
  - `page`: Page number
  - `limit`: Results per page (default: 10, max: 100)

Response:
```json
[
  {
    "watchers": 543,
    "show": {
      "title": "The Last of Us",
      "year": 2023,
      "ids": {...}
    }
  }
]
```

## Popular & Most Watched

### Get Popular
```http
GET /{type}/popular
```

### Get Most Watched
```http
GET /{type}/watched/{period}
```

Parameters:
- `period`: `weekly`, `monthly`, `yearly`, `all`

## User Lists

### Get User Lists
```http
GET /users/{username}/lists
Authorization: Bearer <access_token>
```

### Get List Items
```http
GET /users/{username}/lists/{list_id}/items/{type}
```

Parameters:
- `type`: `movies`, `shows`, `seasons`, `episodes`, `people`

## Rate Limits

- **Authenticated requests**: 1000 requests per 5 minutes per user
- **Unauthenticated**: 1000 requests per 5 minutes per IP

Headers returned:
- `X-Ratelimit-Limit`: Request limit
- `X-Ratelimit-Remaining`: Requests remaining
- `X-Ratelimit-Reset`: Unix timestamp when limit resets

## Error Responses

Common status codes:
- `400`: Bad Request - Invalid parameters
- `401`: Unauthorized - Invalid or expired token
- `403`: Forbidden - Valid token but not allowed
- `404`: Not Found
- `409`: Conflict - Resource already exists
- `412`: Precondition Failed - Use application/json content type
- `420`: Account Limit Exceeded
- `422`: Unprocessable Entity - Validation errors
- `429`: Rate Limit Exceeded
- `500`: Server Error - Trakt having issues
- `502`: Bad Gateway - Trakt down or maintenance
- `503`: Service Unavailable - Overloaded or maintenance
- `504`: Gateway Timeout

## Useful Endpoints for OpenClaw

**Most Important:**
- `/sync/history/shows` - Watch history
- `/recommendations/shows` - Personalized recommendations
- `/sync/watchlist/shows` - User's watchlist
- `/shows/trending` - Trending shows
- `/search/show` - Search

**Future Enhancements:**
- `/sync/collection` - Add to collection
- `/sync/ratings` - Get/add ratings
- `/shows/{id}/related` - Related shows
- `/shows/{id}/next_episode` - Next episode info


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "fr3nch13",
  "slug": "openclaw-trakt",
  "displayName": "Trakt.tv Integration",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770273046974,
    "commit": "https://github.com/clawdbot/skills/commit/a913f31aac0d55243cf9ca30a63ec164a9907951"
  },
  "history": []
}
```

### requirements.txt

```text
requests>=2.31.0
```

### scripts/setup.py

```python
#!/usr/bin/env python3
"""
Interactive setup wizard for openclaw-trakt skill
Can be run by OpenClaw or by users directly
"""

import os
import sys
import json
import subprocess
from pathlib import Path

# Colors for terminal output
GREEN = '\033[92m'
YELLOW = '\033[93m'
RED = '\033[91m'
BLUE = '\033[94m'
RESET = '\033[0m'

CONFIG_FILE = Path.home() / ".openclaw" / "trakt_config.json"
SCRIPT_DIR = Path(__file__).parent
CLIENT_SCRIPT = SCRIPT_DIR / "trakt_client.py"


def print_step(step_num, title):
    """Print a step header"""
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{BLUE}Step {step_num}: {title}{RESET}")
    print(f"{BLUE}{'='*60}{RESET}\n")


def print_success(message):
    """Print success message"""
    print(f"{GREEN}✓ {message}{RESET}")


def print_error(message):
    """Print error message"""
    print(f"{RED}✗ {message}{RESET}")


def print_info(message):
    """Print info message"""
    print(f"{YELLOW}ℹ {message}{RESET}")


def check_dependencies():
    """Check if required dependencies are installed"""
    print_step(1, "Checking Dependencies")
    
    try:
        import requests
        print_success("Python 'requests' library is installed")
        return True
    except ImportError:
        print_error("Python 'requests' library not found")
        print_info("Installing requests...")
        
        try:
            subprocess.run([
                sys.executable, "-m", "pip", "install", 
                "requests", "--break-system-packages"
            ], check=True, capture_output=True)
            print_success("Installed 'requests' successfully")
            return True
        except subprocess.CalledProcessError:
            print_error("Failed to install 'requests'")
            print_info("Please install manually: pip3 install requests --break-system-packages")
            return False


def create_trakt_app():
    """Guide user to create Trakt application"""
    print_step(2, "Create Trakt Application")
    
    print("I'll open the Trakt applications page in your browser.")
    print("\nPlease:")
    print("  1. Click 'New Application'")
    print("  2. Fill in these fields:")
    print(f"     - {YELLOW}Name:{RESET} OpenClaw Assistant")
    print(f"     - {YELLOW}Description:{RESET} Personal AI assistant integration")
    print(f"     - {YELLOW}Redirect URI:{RESET} urn:ietf:wg:oauth:2.0:oob")
    print("  3. Check the permissions you want (recommend all)")
    print("  4. Click 'Save App'\n")
    
    # Open browser
    url = "https://trakt.tv/oauth/applications"
    try:
        if sys.platform == 'darwin':
            subprocess.run(['open', url], check=False)
        elif sys.platform == 'linux':
            subprocess.run(['xdg-open', url], check=False)
        elif sys.platform == 'win32':
            subprocess.run(['start', url], shell=True, check=False)
        print_success(f"Opened {url}")
    except Exception as e:
        print_info(f"Please visit: {url}")
    
    input(f"\n{YELLOW}Press Enter when you've created the application...{RESET}")


def collect_credentials():
    """Collect Client ID and Secret from user"""
    print_step(3, "Collect Credentials")
    
    print("Now I need your Trakt application credentials.\n")
    
    client_id = input(f"{YELLOW}Client ID:{RESET} ").strip()
    if not client_id:
        print_error("Client ID cannot be empty")
        return None, None
    
    client_secret = input(f"{YELLOW}Client Secret:{RESET} ").strip()
    if not client_secret:
        print_error("Client Secret cannot be empty")
        return None, None
    
    return client_id, client_secret


def create_config_file(client_id, client_secret):
    """Create configuration file"""
    print_step(4, "Create Configuration File")
    
    config = {
        "client_id": client_id,
        "client_secret": client_secret,
        "access_token": "",
        "refresh_token": ""
    }
    
    try:
        CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(CONFIG_FILE, 'w') as f:
            json.dump(config, f, indent=2)
        print_success(f"Configuration saved to {CONFIG_FILE}")
        return True
    except Exception as e:
        print_error(f"Failed to create config file: {e}")
        return False


def authenticate():
    """Run authentication flow"""
    print_step(5, "Authenticate with Trakt")
    
    print("Getting PIN URL...")
    
    # Run auth command to get PIN URL
    try:
        result = subprocess.run(
            [sys.executable, str(CLIENT_SCRIPT), "auth"],
            capture_output=True,
            text=True
        )
        
        # Extract PIN URL from output
        pin_url = None
        for line in result.stdout.split('\n'):
            if 'https://trakt.tv/pin/' in line:
                pin_url = line.strip()
                break
        
        if not pin_url:
            print_error("Could not get PIN URL")
            return False
        
        print(f"\n{YELLOW}PIN URL:{RESET} {pin_url}\n")
        
        # Open browser to PIN URL
        try:
            if sys.platform == 'darwin':
                subprocess.run(['open', pin_url], check=False)
            elif sys.platform == 'linux':
                subprocess.run(['xdg-open', pin_url], check=False)
            elif sys.platform == 'win32':
                subprocess.run(['start', pin_url], shell=True, check=False)
            print_success(f"Opened {pin_url}")
        except:
            print_info(f"Please visit: {pin_url}")
        
        print("\nPlease:")
        print("  1. Log in to Trakt if prompted")
        print("  2. Click 'Authorize' or 'Yes'")
        print("  3. Copy the PIN code\n")
        
        pin = input(f"{YELLOW}Enter PIN:{RESET} ").strip()
        
        if not pin:
            print_error("PIN cannot be empty")
            return False
        
        # Run auth with PIN
        print("\nAuthenticating...")
        result = subprocess.run(
            [sys.executable, str(CLIENT_SCRIPT), "auth", pin],
            capture_output=True,
            text=True
        )
        
        if "successful" in result.stdout.lower():
            print_success("Authentication successful!")
            return True
        else:
            print_error("Authentication failed")
            print(result.stdout)
            print(result.stderr)
            return False
            
    except Exception as e:
        print_error(f"Authentication error: {e}")
        return False


def test_integration():
    """Test the integration"""
    print_step(6, "Test Integration")
    
    print("Fetching recommendations to test the setup...\n")
    
    try:
        result = subprocess.run(
            [sys.executable, str(CLIENT_SCRIPT), "recommend"],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode == 0:
            try:
                data = json.loads(result.stdout)
                if data and len(data) > 0:
                    print_success("Integration is working!")
                    print(f"\n{YELLOW}Sample recommendations:{RESET}")
                    for i, item in enumerate(data[:3], 1):
                        title = item.get('title', 'Unknown')
                        year = item.get('year', '')
                        print(f"  {i}. {title} ({year})")
                    return True
                else:
                    print_info("No recommendations yet (this is normal for new accounts)")
                    print_info("Try rating some shows on Trakt to get personalized recommendations")
                    return True
            except json.JSONDecodeError:
                print_error("Could not parse recommendations")
                return False
        else:
            print_error("Test failed")
            print(result.stderr)
            return False
            
    except subprocess.TimeoutExpired:
        print_error("Test timed out")
        return False
    except Exception as e:
        print_error(f"Test error: {e}")
        return False


def main():
    """Main setup flow"""
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{BLUE}  OpenClaw Trakt Integration - Setup Wizard{RESET}")
    print(f"{BLUE}{'='*60}{RESET}\n")
    
    # Step 1: Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Step 2: Create Trakt app
    create_trakt_app()
    
    # Step 3: Collect credentials
    client_id, client_secret = collect_credentials()
    if not client_id or not client_secret:
        sys.exit(1)
    
    # Step 4: Create config file
    if not create_config_file(client_id, client_secret):
        sys.exit(1)
    
    # Step 5: Authenticate
    if not authenticate():
        print_error("\nSetup failed at authentication step")
        print_info("You can retry by running this script again")
        sys.exit(1)
    
    # Step 6: Test
    if not test_integration():
        print_info("\nSetup completed but test failed")
        print_info("You may need to rate some shows on Trakt first")
    
    # Success!
    print(f"\n{GREEN}{'='*60}{RESET}")
    print(f"{GREEN}  🎬 Setup Complete! 🎉{RESET}")
    print(f"{GREEN}{'='*60}{RESET}\n")
    
    print("You can now ask your OpenClaw assistant:")
    print("  • 'What should I watch?'")
    print("  • 'What have I been watching lately?'")
    print("  • 'What's trending?'")
    print("  • 'Search for Breaking Bad'\n")
    
    print(f"{YELLOW}Tip:{RESET} Rate shows on Trakt.tv to improve recommendations!")
    print(f"{YELLOW}Pro:{RESET} Connect streaming services for automatic watch tracking\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{YELLOW}Setup cancelled by user{RESET}")
        sys.exit(1)
    except Exception as e:
        print_error(f"Unexpected error: {e}")
        sys.exit(1)
```

### scripts/trakt_client.py

```python
#!/usr/bin/env python3
"""
Trakt API client for OpenClaw
Handles authentication and API requests to Trakt.tv
"""

import os
import json
import requests
from pathlib import Path
from typing import Optional, Dict, List, Any

# Configuration
TRAKT_API_BASE = "https://api.trakt.tv"
CONFIG_FILE = Path.home() / ".openclaw" / "trakt_config.json"


class TraktClient:
    """Trakt.tv API client with PIN authentication"""
    
    def __init__(self):
        self.client_id = None
        self.client_secret = None
        self.access_token = None
        self.refresh_token = None
        
        # Load config from file (required)
        self.load_auth()
    
    def load_auth(self) -> bool:
        """Load configuration from config file"""
        if not CONFIG_FILE.exists():
            print(f"Config file not found: {CONFIG_FILE}")
            print("Please create it with your Trakt credentials:")
            print(json.dumps({
                "client_id": "YOUR_CLIENT_ID",
                "client_secret": "YOUR_CLIENT_SECRET",
                "access_token": "",
                "refresh_token": ""
            }, indent=2))
            return False
        
        try:
            with open(CONFIG_FILE, 'r') as f:
                config = json.load(f)
                self.client_id = config.get('client_id')
                self.client_secret = config.get('client_secret')
                self.access_token = config.get('access_token')
                self.refresh_token = config.get('refresh_token')
            
            if not self.client_id or not self.client_secret:
                print("Error: client_id and client_secret must be set in config file")
                return False
            
            return True
        except Exception as e:
            print(f"Error loading config: {e}")
            return False
    
    def save_auth(self):
        """Save authentication to config file"""
        CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(CONFIG_FILE, 'w') as f:
            json.dump({
                'client_id': self.client_id,
                'client_secret': self.client_secret,
                'access_token': self.access_token,
                'refresh_token': self.refresh_token
            }, f, indent=2)
    
    def get_device_code(self) -> Optional[Dict]:
        """Generate device code for authentication"""
        if not self.client_id:
            raise ValueError("CLIENT_ID not set")
        
        url = f"{TRAKT_API_BASE}/oauth/device/code"
        payload = {"client_id": self.client_id}
        
        response = requests.post(url, json=payload, headers=self._get_headers())
        
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Failed to get device code: {response.status_code} - {response.text}")
            return None
    
    def get_pin_url(self) -> str:
        """Get the PIN authentication URL"""
        if not self.client_id:
            raise ValueError("CLIENT_ID not set")
        return f"https://trakt.tv/pin/{self.client_id}"
    
    def authenticate_with_device_code(self, device_code: str) -> bool:
        """Authenticate using device code"""
        if not self.client_id or not self.client_secret:
            raise ValueError("CLIENT_ID and CLIENT_SECRET must be set")
        
        url = f"{TRAKT_API_BASE}/oauth/device/token"
        payload = {
            "code": device_code,
            "client_id": self.client_id,
            "client_secret": self.client_secret
        }
        
        response = requests.post(url, json=payload, headers=self._get_headers())
        
        if response.status_code == 200:
            data = response.json()
            self.access_token = data['access_token']
            self.refresh_token = data['refresh_token']
            self.save_auth()
            return True
        else:
            print(f"Auth failed: {response.status_code} - {response.text}")
            return False
    
    def authenticate_with_pin(self, pin: str) -> bool:
        """Authenticate using PIN (legacy method, use authenticate_with_device_code)"""
        return self.authenticate_with_device_code(pin)
    
    def _get_headers(self, include_auth: bool = False) -> Dict[str, str]:
        """Get request headers"""
        headers = {
            "Content-Type": "application/json",
            "trakt-api-version": "2",
            "trakt-api-key": self.client_id
        }
        if include_auth and self.access_token:
            headers["Authorization"] = f"Bearer {self.access_token}"
        return headers
    
    def _request(self, method: str, endpoint: str, **kwargs) -> Optional[Dict]:
        """Make an authenticated API request"""
        url = f"{TRAKT_API_BASE}{endpoint}"
        headers = self._get_headers(include_auth=True)
        
        response = requests.request(method, url, headers=headers, **kwargs)
        
        if response.status_code == 200 or response.status_code == 201:
            return response.json() if response.text else {}
        elif response.status_code == 204:
            return {}
        else:
            print(f"Request failed: {response.status_code} - {response.text}")
            return None
    
    def get_watch_history(self, media_type: str = "shows", limit: int = 10) -> List[Dict]:
        """Get user's watch history
        
        Args:
            media_type: 'shows', 'movies', or 'episodes'
            limit: Number of items to return
        """
        endpoint = f"/sync/history/{media_type}"
        params = {"limit": limit}
        result = self._request("GET", endpoint, params=params)
        return result if result else []
    
    def get_watchlist(self, media_type: str = "shows") -> List[Dict]:
        """Get user's watchlist
        
        Args:
            media_type: 'shows' or 'movies'
        """
        endpoint = f"/sync/watchlist/{media_type}"
        result = self._request("GET", endpoint)
        return result if result else []
    
    def get_recommendations(self, media_type: str = "shows", limit: int = 10) -> List[Dict]:
        """Get personalized recommendations
        
        Args:
            media_type: 'shows' or 'movies'
            limit: Number of recommendations
        """
        endpoint = f"/recommendations/{media_type}"
        params = {"limit": limit}
        result = self._request("GET", endpoint, params=params)
        return result if result else []
    
    def get_trending(self, media_type: str = "shows", limit: int = 10) -> List[Dict]:
        """Get trending content
        
        Args:
            media_type: 'shows' or 'movies'
            limit: Number of items
        """
        endpoint = f"/{media_type}/trending"
        params = {"limit": limit}
        result = self._request("GET", endpoint, params=params)
        return result if result else []
    
    def search(self, query: str, media_type: str = "show,movie") -> List[Dict]:
        """Search for shows and movies
        
        Args:
            query: Search query
            media_type: Comma-separated list: 'show', 'movie', 'person', etc.
        """
        endpoint = "/search/" + media_type
        params = {"query": query}
        result = self._request("GET", endpoint, params=params)
        return result if result else []
    
    def add_to_history(self, items: Dict) -> bool:
        """Add items to watch history
        
        Args:
            items: Dict with 'movies' or 'shows' or 'episodes' arrays
                   Format: {"shows": [{"ids": {"trakt": 123}}], "watched_at": "2026-02-04T00:00:00.000Z"}
        
        Returns:
            True if successful
        """
        endpoint = "/sync/history"
        result = self._request("POST", endpoint, json=items)
        return result is not None
    
    def mark_show_watched(self, trakt_id: int) -> bool:
        """Mark an entire show as watched
        
        Args:
            trakt_id: Trakt ID of the show
        """
        payload = {
            "shows": [
                {"ids": {"trakt": trakt_id}}
            ]
        }
        return self.add_to_history(payload)
    
    def mark_episode_watched(self, show_trakt_id: int, season: int, episode: int) -> bool:
        """Mark a specific episode as watched
        
        Args:
            show_trakt_id: Trakt ID of the show
            season: Season number
            episode: Episode number
        """
        payload = {
            "shows": [
                {
                    "ids": {"trakt": show_trakt_id},
                    "seasons": [
                        {
                            "number": season,
                            "episodes": [{"number": episode}]
                        }
                    ]
                }
            ]
        }
        return self.add_to_history(payload)


def main():
    """CLI for testing the Trakt client"""
    import sys
    
    client = TraktClient()
    
    if len(sys.argv) < 2:
        print("Usage:")
        print("  trakt_client.py auth <device_code>      # Authenticate")
        print("  trakt_client.py history                 # Get watch history")
        print("  trakt_client.py watchlist               # Get watchlist")
        print("  trakt_client.py recommend               # Get recommendations")
        print("  trakt_client.py trending                # Get trending")
        print("  trakt_client.py search <query>          # Search")
        print("  trakt_client.py mark-watched <trakt_id> # Mark show as watched")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "auth":
        if len(sys.argv) < 3:
            # Generate device code
            device_data = client.get_device_code()
            if device_data:
                print(f"Go to: https://trakt.tv/activate")
                print(f"Enter this code: {device_data['user_code']}")
                print(f"\nDevice code: {device_data['device_code']}")
                print("Then run: trakt_client.py auth <DEVICE_CODE>")
            else:
                print("✗ Failed to generate device code")
        else:
            code = sys.argv[2]
            if client.authenticate_with_device_code(code):
                print("✓ Authentication successful!")
            else:
                print("✗ Authentication failed")
    
    elif command == "history":
        history = client.get_watch_history(limit=5)
        print(json.dumps(history, indent=2))
    
    elif command == "watchlist":
        watchlist = client.get_watchlist()
        print(json.dumps(watchlist, indent=2))
    
    elif command == "recommend":
        recs = client.get_recommendations(limit=5)
        print(json.dumps(recs, indent=2))
    
    elif command == "trending":
        trending = client.get_trending(limit=5)
        print(json.dumps(trending, indent=2))
    
    elif command == "search":
        if len(sys.argv) < 3:
            print("Usage: trakt_client.py search <query>")
            sys.exit(1)
        query = " ".join(sys.argv[2:])
        results = client.search(query)
        print(json.dumps(results, indent=2))
    
    elif command == "mark-watched":
        if len(sys.argv) < 3:
            print("Usage: trakt_client.py mark-watched <trakt_id>")
            sys.exit(1)
        trakt_id = int(sys.argv[2])
        if client.mark_show_watched(trakt_id):
            print("✓ Marked as watched!")
        else:
            print("✗ Failed to mark as watched")
    
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

