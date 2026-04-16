---
name: discord-digest
description: Generate formatted digests from Discord servers using a user token. Reads messages from selected channels/threads and creates concise summaries with links. Use when generating Discord server digests, monitoring Discord channels, or creating Discord activity reports. Supports multi-server configuration, interactive channel selection, token validation with expiry notifications, and configurable time periods.
---

# Discord Digest

Generate formatted digests from Discord servers. Reads channels via user token (no bot required).

## Setup

### 1. Set Discord User Token

Get token from browser: Discord (web) → F12 → Network → any API request → Headers → `Authorization` value.

```bash
python3 scripts/config_manager.py set-token "YOUR_TOKEN"
```

### 2. Scan & Select Servers

List all servers the user belongs to:

```bash
python3 scripts/discord_api.py "TOKEN" guilds
```

### 3. Scan & Select Channels

List channels for a specific server:

```bash
python3 scripts/discord_api.py "TOKEN" channels SERVER_ID
```

### 4. Add Server to Config

```bash
python3 scripts/config_manager.py add-server '{"id":"SERVER_ID","name":"Server Name","channels":[{"id":"CH_ID","name":"channel-name","type":"text"}]}'
```

## Usage

### Generate Digest

```bash
python3 scripts/run_digest.py [--hours 24] [--server SERVER_ID]
```

### Validate Token

```bash
python3 scripts/discord_api.py "TOKEN" validate
```

### Token Expiry Handling

Before each digest run, the token is validated via `GET /users/@me`. If it returns 401:

1. Notify user: "⚠️ Discord token expired, send new token"
2. Wait for new token
3. Update config: `python3 scripts/config_manager.py set-token "NEW_TOKEN"`
4. Retry digest

## Output Format

```
**#SERVER_NAME DD.MM.YY**

[→post](message_url) | 📝 channel-name
**Post Title**
Details: Brief 1-sentence summary of the post content
Links: [source 1](url) | [source 2](url)
```

## Config File

Located at `~/.openclaw/workspace/config/discord-digest.json`:

```json
{
  "discord_token": "...",
  "servers": [
    {
      "id": "829331298878750771",
      "name": "DOUBLETOP SQUAD",
      "channels": [
        {"id": "1238663837515911198", "name": "drops-alerts", "type": "text"}
      ]
    }
  ],
  "digest_period_hours": 24
}
```

## Scripts

| Script | Purpose |
|--------|---------|
| `discord_api.py` | Discord HTTP API client (user token auth) |
| `digest_formatter.py` | Format messages into digest |
| `config_manager.py` | Manage token, servers, channels config |
| `run_digest.py` | Main entry: validate → read → format |

## Rate Limits

Discord API rate limits: ~1 req/sec with automatic retry on 429. The scripts include built-in rate limit handling with exponential backoff.

## Important Notes

- **User tokens** may violate Discord ToS — use at your own risk for personal use only
- Token can expire; the skill includes validation and notification flow
- No external dependencies — uses only Python 3 stdlib (`urllib`, `json`)

## [Additional Markdown]

### README.md

# 🎮 Discord Digest — OpenClaw Skill

Generate formatted digests from Discord servers. Reads messages from selected channels/threads via user token and creates concise summaries with direct links.

**No external dependencies** — uses only Python 3 stdlib.

![OpenClaw](https://img.shields.io/badge/OpenClaw-Skill-blue)
![Python](https://img.shields.io/badge/Python-3.10+-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

- 🔐 **User Token Auth** — no bot needed, works on any server you're a member of
- 🏠 **Multi-Server Support** — configure multiple servers with per-server channel selection
- 📋 **Interactive Setup** — scan servers → pick channels → save config
- ✅ **Token Validation** — auto-check before each run, notify on expiry
- 📝 **Formatted Output** — clean digest with post links, titles, summaries, and source links
- ⏰ **Cron Ready** — designed for daily automated digests via OpenClaw cron
- 📦 **Zero Dependencies** — Python 3 stdlib only (`urllib`, `json`)

## 📦 Installation

### Via ClawHub (recommended)

```bash
clawhub install discord-digest
```

### Manual

```bash
git clone https://github.com/NikolayBohdanov/discord-digest.git
cp -r discord-digest ~/.openclaw/workspace/skills/
```

## 🚀 Quick Start

### 1. Get Your Discord User Token

1. Open Discord in browser → Press `F12`
2. Go to **Network** tab → click any request to `discord.com/api`
3. Find **Authorization** header → copy the value

### 2. Save Token

```bash
python3 scripts/config_manager.py set-token "YOUR_TOKEN_HERE"
```

### 3. Browse Your Servers

```bash
python3 scripts/discord_api.py "YOUR_TOKEN" guilds
```

### 4. Browse Channels

```bash
python3 scripts/discord_api.py "YOUR_TOKEN" channels SERVER_ID
```

### 5. Add Server to Config

```bash
python3 scripts/config_manager.py add-server '{
  "id": "SERVER_ID",
  "name": "My Server",
  "channels": [
    {"id": "CHANNEL_ID", "name": "general", "type": "text"},
    {"id": "CHANNEL_ID", "name": "announcements", "type": "text"}
  ]
}'
```

### 6. Generate Digest

```bash
python3 scripts/run_digest.py --hours 24
```

## 📄 Output Format

```
**#SERVER_NAME DD.MM.YY**

**[→post](message_url) | 📝 channel-name**
**Post Title Here**
**Details:** Brief 1-sentence summary of the post content...
**Links:** [source 1](url) | [source 2](url)
```

## ⏰ Cron Setup (OpenClaw)

Add to your OpenClaw cron for daily automated digests:

```json
{
  "name": "Discord Digest",
  "schedule": {"kind": "cron", "expr": "0 21 * * *", "tz": "Europe/Kiev"},
  "payload": {
    "kind": "agentTurn",
    "message": "Run: cd ~/.openclaw/workspace/skills/discord-digest && python3 scripts/run_digest.py --hours 24. Send the output to Telegram.",
    "timeoutSeconds": 120
  },
  "sessionTarget": "isolated"
}
```

## 📁 Project Structure

```
discord-digest/
├── SKILL.md                 # OpenClaw skill manifest
├── README.md                # This file
├── LICENSE                  # MIT License
├── .gitignore
└── scripts/
    ├── discord_api.py       # Discord HTTP API client (user token)
    ├── digest_formatter.py  # Message → formatted digest
    ├── config_manager.py    # Token & server config management
    ├── run_digest.py        # Main entry point
    └── setup.sh             # Setup verification
```

## 🔧 Scripts Reference

| Script | Purpose | Usage |
|--------|---------|-------|
| `discord_api.py` | Discord API client | `python3 discord_api.py TOKEN validate\|guilds\|channels\|messages` |
| `digest_formatter.py` | Format messages | `python3 digest_formatter.py input.json "Server" server_id` |
| `config_manager.py` | Manage config | `python3 config_manager.py get\|set-token\|add-server\|list-servers` |
| `run_digest.py` | Generate digest | `python3 run_digest.py [--hours 24] [--server ID]` |

## ⚙️ Configuration

Config is stored at `~/.openclaw/workspace/config/discord-digest.json`:

```json
{
  "discord_token": "YOUR_TOKEN",
  "servers": [
    {
      "id": "829331298878750771",
      "name": "My Server",
      "channels": [
        {"id": "123456789", "name": "general", "type": "text"}
      ]
    }
  ],
  "digest_period_hours": 24
}
```

Override config directory with `DISCORD_DIGEST_CONFIG_DIR` env variable.

## ⚠️ Important Notes

- **User tokens** may violate Discord ToS — use at your own risk for personal use only
- Discord user tokens can expire — the skill validates before each run
- Rate limits are handled automatically (1 req/sec with retry on 429)
- No messages are sent or modified — **read-only access**

## 🤝 Contributing

PRs welcome! Please ensure:
- No hardcoded tokens or personal data
- Python 3.10+ compatibility
- No external dependencies

## 📝 License

MIT — see [LICENSE](LICENSE)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nikolaybohdanov",
  "slug": "discord-digest",
  "displayName": "Discord Digest",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771446393806,
    "commit": "https://github.com/openclaw/skills/commit/b55821a37364845d1a1fed2fce95ffaeea36d150"
  },
  "history": []
}
```

### scripts/config_manager.py

```python
#!/usr/bin/env python3
"""Manage discord-digest configuration: token, servers, channels."""

import json
import os
import sys

CONFIG_DIR = os.environ.get("DISCORD_DIGEST_CONFIG_DIR", os.path.expanduser("~/.openclaw/workspace/config"))
CONFIG_FILE = os.path.join(CONFIG_DIR, "discord-digest.json")


def load_config() -> dict:
    """Load existing config or return empty template."""
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'r') as f:
            return json.load(f)
    return {"discord_token": "", "servers": [], "digest_period_hours": 24}


def save_config(config: dict):
    """Save config to file."""
    os.makedirs(CONFIG_DIR, exist_ok=True)
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
    print(f"✅ Config saved to {CONFIG_FILE}")


def set_token(token: str):
    """Set Discord user token."""
    config = load_config()
    config["discord_token"] = token
    save_config(config)


def get_token() -> str:
    """Get Discord user token from config."""
    config = load_config()
    return config.get("discord_token", "")


def add_server(server_id: str, server_name: str, channels: list):
    """Add or update a server in config."""
    config = load_config()
    # Remove existing entry for this server
    config["servers"] = [s for s in config["servers"] if s["id"] != server_id]
    config["servers"].append({
        "id": server_id,
        "name": server_name,
        "channels": channels
    })
    save_config(config)


def remove_server(server_id: str):
    """Remove a server from config."""
    config = load_config()
    config["servers"] = [s for s in config["servers"] if s["id"] != server_id]
    save_config(config)


def list_servers() -> list:
    """List configured servers."""
    config = load_config()
    return config.get("servers", [])


def get_config() -> dict:
    """Get full config."""
    return load_config()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: config_manager.py <action> [args...]")
        print("Actions: get, set-token <token>, add-server <json>, remove-server <id>, list-servers")
        sys.exit(1)

    action = sys.argv[1]

    if action == "get":
        config = get_config()
        # Mask token for display
        if config.get("discord_token"):
            config["discord_token"] = config["discord_token"][:20] + "..."
        print(json.dumps(config, indent=2, ensure_ascii=False))
    elif action == "set-token" and len(sys.argv) > 2:
        set_token(sys.argv[2])
    elif action == "add-server" and len(sys.argv) > 2:
        data = json.loads(sys.argv[2])
        add_server(data["id"], data["name"], data.get("channels", []))
    elif action == "remove-server" and len(sys.argv) > 2:
        remove_server(sys.argv[2])
    elif action == "list-servers":
        servers = list_servers()
        for s in servers:
            ch_count = len(s.get("channels", []))
            print(f"  {s['name']} (ID: {s['id']}) — {ch_count} channels")
    else:
        print("Unknown action")
        sys.exit(1)
```

### scripts/digest_formatter.py

```python
#!/usr/bin/env python3
"""Format Discord messages into digest format."""

import json
import re
import sys
from datetime import datetime, timezone, timedelta


def extract_links(content: str) -> list:
    """Extract all URLs from message content."""
    url_pattern = r'https?://[^\s<>\[\]()\"\']+(?:\([^\s()]*\))*[^\s<>\[\]()\"\'.,;:!?]'
    return re.findall(url_pattern, content)


def clean_content(content: str) -> str:
    """Clean Discord markdown and mentions."""
    # Remove user mentions <@123456>
    content = re.sub(r'<@!?\d+>', '', content)
    # Remove role mentions <@&123456>
    content = re.sub(r'<@&\d+>', '', content)
    # Remove channel mentions <#123456>
    content = re.sub(r'<#\d+>', '', content)
    # Remove custom emojis <:name:123456>
    content = re.sub(r'<a?:\w+:\d+>', '', content)
    # Remove Discord markdown headers ###, ##, #
    content = re.sub(r'^#{1,3}\s*', '', content, flags=re.MULTILINE)
    # Remove bold/italic markers for clean text
    content = re.sub(r'__([^_]+)__', r'\1', content)
    # Clean extra whitespace
    content = re.sub(r'\s+', ' ', content).strip()
    return content


def make_message_url(guild_id: str, channel_id: str, message_id: str) -> str:
    """Create Discord message URL."""
    return f"https://discord.com/channels/{guild_id}/{channel_id}/{message_id}"


def summarize_content(content: str, max_len: int = 200) -> str:
    """Create a brief summary of the message content."""
    cleaned = clean_content(content)
    # Clean markdown links: [text](url) → text
    cleaned = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', cleaned)
    # Remove standalone URLs
    cleaned = re.sub(r'https?://\S+', '', cleaned)
    # Clean broken parens and extra spaces
    cleaned = re.sub(r'\(\s*\)', '', cleaned)
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    if len(cleaned) <= max_len:
        return cleaned
    return cleaned[:max_len].rsplit(' ', 1)[0] + "..."


def extract_title(content: str) -> str:
    """Extract or generate a title from message content."""
    # First try to get Discord header (### Title)
    header_match = re.search(r'^#{1,3}\s*(.+?)$', content, re.MULTILINE)
    if header_match:
        title = header_match.group(1).strip()
        # Remove markdown links from title, keep text
        title = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', title)
        return title[:80]

    cleaned = clean_content(content)
    # Remove URLs
    cleaned = re.sub(r'https?://\S+', '', cleaned).strip()
    # Take first line or first sentence
    first_line = cleaned.split('\n')[0].strip()
    # If first line has bold markers, use that as title
    bold_match = re.search(r'\*\*(.*?)\*\*', first_line)
    if bold_match:
        return bold_match.group(1)[:80]
    # Otherwise use first ~60 chars
    if len(first_line) > 80:
        return first_line[:77].rsplit(' ', 1)[0] + "..."
    return first_line if first_line else "No title"


def format_digest(guild_name: str, guild_id: str, channels_data: list, date: str = None) -> str:
    """
    Format messages into digest.

    channels_data: list of {
        "channel_name": str,
        "channel_id": str,
        "messages": list of Discord message objects
    }
    """
    if not date:
        date = datetime.now(timezone(timedelta(hours=2))).strftime("%d.%m.%y")

    # Header
    lines = [f"**#{guild_name} {date}**\n"]

    msg_count = 0
    for ch_data in channels_data:
        channel_name = ch_data["channel_name"]
        channel_id = ch_data["channel_id"]
        messages = ch_data.get("messages", [])

        if not messages:
            continue

        # Sort by timestamp (oldest first)
        messages.sort(key=lambda m: m.get("id", "0"))

        for msg in messages:
            content = msg.get("content", "")
            embeds = msg.get("embeds", [])
            attachments = msg.get("attachments", [])

            # Skip empty messages (unless they have embeds)
            if not content and not embeds:
                continue

            # Skip very short messages (likely reactions/replies)
            if len(content) < 20 and not embeds:
                continue

            msg_id = msg["id"]
            msg_url = make_message_url(guild_id, channel_id, msg_id)

            # Extract title and summary
            title = extract_title(content)

            # Build summary from content + embeds
            summary_parts = []
            if content:
                summary_parts.append(summarize_content(content))
            for embed in embeds:
                if embed.get("description"):
                    summary_parts.append(summarize_content(embed["description"], 150))
                elif embed.get("title"):
                    summary_parts.append(embed["title"])

            summary = " ".join(summary_parts)[:300] if summary_parts else "No description"

            # Collect all links
            links = extract_links(content)
            for embed in embeds:
                if embed.get("url"):
                    links.append(embed["url"])
            for att in attachments:
                if att.get("url"):
                    links.append(att["url"])

            # Remove duplicates while preserving order
            seen = set()
            unique_links = []
            for l in links:
                if l not in seen:
                    seen.add(l)
                    unique_links.append(l)

            # Format entry matching Nikolay's format exactly
            icon = "📸" if attachments else "📝"

            # Summary: skip the title line, take the meat of the message
            # Remove the first header line to avoid repeating the title
            content_no_header = re.sub(r'^#{1,3}\s*.+?\n', '', content, count=1).strip()
            short_summary = summarize_content(content_no_header if content_no_header else content, 180)
            # Remove markdown artifacts from summary
            short_summary = re.sub(r'\*\*([^*]+)\*\*', r'\1', short_summary)
            short_summary = re.sub(r'#{1,3}\s*', '', short_summary)
            # Clean markdown links: [text](url) → text
            short_summary = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', short_summary)
            # Clean broken link refs
            short_summary = re.sub(r'\(\s*\)', '', short_summary).strip()

            entry = f"**[→post]({msg_url}) | {icon} {channel_name}**\n"
            entry += f"**{title}**\n"
            entry += f"**Details:** {short_summary}\n"

            if unique_links:
                link_parts = []
                for i, link in enumerate(unique_links[:5]):  # max 5 links
                    link_parts.append(f"[source {i+1}]({link})")
                entry += f"**Links:** {' | '.join(link_parts)}\n"

            lines.append(entry)
            msg_count += 1

    if msg_count == 0:
        lines.append("_No new messages for the specified period._")

    return "\n".join(lines)


def format_digest_from_file(input_file: str, guild_name: str, guild_id: str) -> str:
    """Format digest from a JSON file with channel data."""
    with open(input_file, 'r') as f:
        channels_data = json.load(f)
    return format_digest(guild_name, guild_id, channels_data)


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: digest_formatter.py <input.json> <guild_name> <guild_id>")
        print("Input JSON: [{channel_name, channel_id, messages: [...]}]")
        sys.exit(1)

    result = format_digest_from_file(sys.argv[1], sys.argv[2], sys.argv[3])
    print(result)
```

### scripts/discord_api.py

```python
#!/usr/bin/env python3
"""Discord API client using user token (HTTP requests only)."""

import json
import sys
import time
import urllib.request
import urllib.error
from typing import Optional

API_BASE = "https://discord.com/api/v10"
RATE_LIMIT_DELAY = 1.0  # seconds between requests to avoid rate limits


def _headers(token: str) -> dict:
    return {
        "Authorization": token,
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
    }


def _request(token: str, endpoint: str, max_retries: int = 3) -> Optional[dict]:
    """Make authenticated request to Discord API with rate limit handling."""
    url = f"{API_BASE}{endpoint}"
    headers = _headers(token)
    req = urllib.request.Request(url, headers=headers)

    for attempt in range(max_retries):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode())
                time.sleep(RATE_LIMIT_DELAY)
                return data
        except urllib.error.HTTPError as e:
            if e.code == 429:  # Rate limited
                retry_after = json.loads(e.read().decode()).get("retry_after", 5)
                print(f"Rate limited, waiting {retry_after}s...", file=sys.stderr)
                time.sleep(retry_after + 0.5)
                continue
            elif e.code == 401:
                return {"error": "unauthorized", "code": 401}
            elif e.code == 403:
                return {"error": "forbidden", "code": 403}
            else:
                print(f"HTTP {e.code}: {e.read().decode()[:200]}", file=sys.stderr)
                return None
        except Exception as e:
            print(f"Request error: {e}", file=sys.stderr)
            if attempt < max_retries - 1:
                time.sleep(2)
                continue
            return None
    return None


def validate_token(token: str) -> dict:
    """Validate token and return user info or error."""
    result = _request(token, "/users/@me")
    if result and "error" not in result:
        return {"valid": True, "username": result.get("username"), "id": result.get("id"),
                "global_name": result.get("global_name")}
    return {"valid": False, "error": result.get("error", "unknown") if result else "no_response"}


def get_guilds(token: str) -> list:
    """Get all guilds (servers) the user is in."""
    result = _request(token, "/users/@me/guilds?limit=200")
    if result and isinstance(result, list):
        return [{"id": g["id"], "name": g["name"], "icon": g.get("icon")} for g in result]
    return []


def get_channels(token: str, guild_id: str) -> list:
    """Get all channels in a guild, organized by category."""
    result = _request(token, f"/guilds/{guild_id}/channels")
    if not result or not isinstance(result, list):
        return []

    # Separate categories and channels
    categories = {c["id"]: c["name"] for c in result if c["type"] == 4}
    channels = []

    for ch in result:
        if ch["type"] in (0, 5, 15):  # text, announcement, forum
            cat_name = categories.get(ch.get("parent_id", ""), "No Category")
            channels.append({
                "id": ch["id"],
                "name": ch["name"],
                "type": {0: "text", 5: "announcement", 15: "forum"}.get(ch["type"], "other"),
                "category": cat_name,
                "position": ch.get("position", 0)
            })

    channels.sort(key=lambda x: (x["category"], x["position"]))
    return channels


def get_threads(token: str, channel_id: str) -> list:
    """Get active threads in a channel."""
    result = _request(token, f"/channels/{channel_id}/threads/archived/public?limit=50")
    threads = []
    if result and "threads" in result:
        for t in result["threads"]:
            threads.append({
                "id": t["id"],
                "name": t["name"],
                "parent_id": t.get("parent_id"),
                "message_count": t.get("message_count", 0)
            })

    # Also get active threads from guild
    result2 = _request(token, f"/channels/{channel_id}/threads/active")
    # Note: active threads endpoint is on guild, not channel
    # We'll handle this in the scanner

    return threads


def get_guild_active_threads(token: str, guild_id: str) -> list:
    """Get all active threads in a guild."""
    result = _request(token, f"/guilds/{guild_id}/threads/active")
    if result and "threads" in result:
        return [{"id": t["id"], "name": t["name"], "parent_id": t.get("parent_id"),
                 "message_count": t.get("message_count", 0)} for t in result["threads"]]
    return []


def get_messages(token: str, channel_id: str, limit: int = 100, after: str = None) -> list:
    """Get messages from a channel/thread."""
    endpoint = f"/channels/{channel_id}/messages?limit={min(limit, 100)}"
    if after:
        endpoint += f"&after={after}"

    result = _request(token, endpoint)
    if result and isinstance(result, list):
        return result
    return []


def get_messages_since(token: str, channel_id: str, hours: int = 24) -> list:
    """Get all messages from last N hours."""
    cutoff = time.time() - (hours * 3600)
    # Discord snowflake: (timestamp_ms - DISCORD_EPOCH) << 22
    DISCORD_EPOCH = 1420070400000
    cutoff_snowflake = str(int(cutoff * 1000 - DISCORD_EPOCH) << 22)

    all_messages = []
    after = cutoff_snowflake

    while True:
        msgs = get_messages(token, channel_id, limit=100, after=after)
        if not msgs:
            break
        all_messages.extend(msgs)
        if len(msgs) < 100:
            break
        # Messages come newest first when using 'after', get the latest id
        after = msgs[0]["id"]
        time.sleep(0.5)

    return all_messages


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: discord_api.py <token> <action> [args...]")
        print("Actions: validate, guilds, channels <guild_id>, messages <channel_id> [hours]")
        sys.exit(1)

    token = sys.argv[1]
    action = sys.argv[2]

    if action == "validate":
        print(json.dumps(validate_token(token), indent=2))
    elif action == "guilds":
        print(json.dumps(get_guilds(token), indent=2))
    elif action == "channels" and len(sys.argv) > 3:
        print(json.dumps(get_channels(token, sys.argv[3]), indent=2))
    elif action == "threads" and len(sys.argv) > 3:
        print(json.dumps(get_guild_active_threads(token, sys.argv[3]), indent=2))
    elif action == "messages" and len(sys.argv) > 3:
        hours = int(sys.argv[4]) if len(sys.argv) > 4 else 24
        msgs = get_messages_since(token, sys.argv[3], hours)
        print(json.dumps(msgs, indent=2, ensure_ascii=False))
    else:
        print("Unknown action or missing args")
        sys.exit(1)
```

### scripts/run_digest.py

```python
#!/usr/bin/env python3
"""
Main entry point: generate Discord digest for all configured servers.
Usage: run_digest.py [hours] [--server SERVER_ID]
"""

import json
import os
import sys
import time

# Add scripts dir to path
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

from discord_api import validate_token, get_messages_since
from digest_formatter import format_digest
from config_manager import load_config


def run(hours: int = 24, server_filter: str = None) -> dict:
    """
    Run digest generation.
    Returns: {"ok": bool, "digests": [{"server": str, "text": str}], "error": str}
    """
    config = load_config()
    token = config.get("discord_token", "")

    if not token:
        return {"ok": False, "error": "no_token", "message": "Discord token not configured. Use config_manager.py set-token <token>"}

    # Validate token
    validation = validate_token(token)
    if not validation["valid"]:
        return {"ok": False, "error": "invalid_token", "message": f"Discord token is invalid or expired: {validation.get('error')}"}

    servers = config.get("servers", [])
    if not servers:
        return {"ok": False, "error": "no_servers", "message": "No servers configured. Use the setup flow to add servers."}

    if server_filter:
        servers = [s for s in servers if s["id"] == server_filter]
        if not servers:
            return {"ok": False, "error": "server_not_found", "message": f"Server {server_filter} not in config"}

    digests = []

    for server in servers:
        server_name = server["name"]
        server_id = server["id"]
        channels = server.get("channels", [])

        if not channels:
            continue

        channels_data = []
        for ch in channels:
            ch_id = ch["id"]
            ch_name = ch["name"]

            try:
                messages = get_messages_since(token, ch_id, hours)
                if messages:
                    channels_data.append({
                        "channel_name": ch_name,
                        "channel_id": ch_id,
                        "messages": messages
                    })
            except Exception as e:
                print(f"Error reading {ch_name}: {e}", file=sys.stderr)
                continue

        if channels_data:
            digest_text = format_digest(server_name, server_id, channels_data)
            digests.append({
                "server": server_name,
                "server_id": server_id,
                "text": digest_text,
                "channels_read": len(channels_data),
                "total_messages": sum(len(cd["messages"]) for cd in channels_data)
            })

    return {"ok": True, "digests": digests, "username": validation.get("username")}


if __name__ == "__main__":
    hours = 24
    server_filter = None

    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == "--server" and i + 1 < len(args):
            server_filter = args[i + 1]
            i += 2
        elif args[i] == "--hours" and i + 1 < len(args):
            hours = int(args[i + 1])
            i += 2
        else:
            try:
                hours = int(args[i])
            except ValueError:
                pass
            i += 1

    result = run(hours, server_filter)

    if not result["ok"]:
        print(f"❌ Error: {result['message']}", file=sys.stderr)
        sys.exit(1)

    for d in result["digests"]:
        print(d["text"])
        print(f"\n📊 {d['server']}: {d['total_messages']} messages from {d['channels_read']} channels")
        print("---")
```

### scripts/setup.sh

```shell
#!/bin/bash
# Discord Digest Skill — Setup
# No external dependencies required! Uses only Python stdlib (urllib, json).
echo "✅ Discord Digest Skill — no additional dependencies needed."
echo "   Uses Python 3 stdlib only (urllib.request, json)."
echo ""
echo "Verify Python 3 is available:"
python3 --version 2>/dev/null || echo "❌ Python 3 not found! Install it first."
```

