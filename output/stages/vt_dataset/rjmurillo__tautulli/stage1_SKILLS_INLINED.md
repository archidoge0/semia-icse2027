---
name: tautulli
description: Monitor Plex activity and stats via Tautulli API. Check who's watching, view history, get library stats, and see server info.
metadata:
  openclaw:
    emoji: 📊
    requires:
      bins:
        - curl
        - jq
      env:
        - TAUTULLI_URL
        - TAUTULLI_API_KEY
---

# Tautulli

Monitor Plex Media Server activity via Tautulli API.

## Setup

Set environment variables:
- `TAUTULLI_URL` – Tautulli instance URL (e.g., `http://192.168.1.100:8181`)
- `TAUTULLI_API_KEY` – Settings → Web Interface → API Key

## Commands

### Current Activity

```bash
bash {baseDir}/scripts/activity.sh
```

Shows active streams with user, title, progress, quality, and player.

### Watch History

```bash
bash {baseDir}/scripts/history.sh [limit]
```

Default: last 10 items. Pass a number for more.

### Library Stats

```bash
bash {baseDir}/scripts/libraries.sh
```

Lists library sections with item counts.

### Recently Added

```bash
bash {baseDir}/scripts/recent.sh [limit]
```

Shows recently added media. Default: 10 items.

### User Stats

```bash
bash {baseDir}/scripts/users.sh
```

Lists users with total watch time and last seen date.

### Server Info

```bash
bash {baseDir}/scripts/server.sh
```

Shows Plex server name, version, platform, and connection status.

## API Reference

All Tautulli API calls use:

```
$TAUTULLI_URL/api/v2?apikey=$TAUTULLI_API_KEY&cmd=<command>
```

Common commands: `get_activity`, `get_history`, `get_libraries`, `get_recently_added`, `get_users`, `get_server_info`.

## [Additional Markdown]

### README.md

# Tautulli Skill for OpenClaw

Monitor your Plex Media Server via [Tautulli](https://tautulli.com/) API.

## Features

- **Current activity** – See who's watching and what
- **Watch history** – Review recent plays
- **Library stats** – Item counts per library
- **Recently added** – New media in Plex
- **User stats** – Watch time by user
- **Server info** – Plex server status

## Installation

```bash
clawhub install tautulli
```

Or clone directly:

```bash
git clone https://github.com/rjmurillo/openclaw-skill-tautulli.git ~/.openclaw/workspace/skills/tautulli
```

## Configuration

Set environment variables in your OpenClaw config (`~/.openclaw/openclaw.json`):

```json
{
  "env": {
    "vars": {
      "TAUTULLI_URL": "http://192.168.1.100:8181",
      "TAUTULLI_API_KEY": "your-api-key-here"
    }
  }
}
```

Get your API key from Tautulli: **Settings → Web Interface → API Key**

## Usage Examples

Ask your OpenClaw agent:

- "Who's watching Plex?"
- "Show me Plex history"
- "What was recently added to Plex?"
- "Show library stats"

## Requirements

- [Tautulli](https://tautulli.com/) instance
- `curl` and `jq` installed
- OpenClaw configured with environment variables

## License

MIT


## [Inlined Source Files]

### LICENSE.txt

```text
MIT License

Copyright (c) 2026 Richard Murillo

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### _meta.json

```json
{
  "owner": "rjmurillo",
  "slug": "tautulli",
  "displayName": "Tautullu",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769971794389,
    "commit": "https://github.com/clawdbot/skills/commit/292fccd3d486d75121e2b23c974dbbc006f7df8c"
  },
  "history": []
}
```

### scripts/activity.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

response=$(curl -s "$TAUTULLI_URL/api/v2?apikey=$TAUTULLI_API_KEY&cmd=get_activity")

stream_count=$(echo "$response" | jq -r '.response.data.stream_count // 0')

if [[ "$stream_count" == "0" ]]; then
  echo "No active streams"
  exit 0
fi

echo "Active Streams: $stream_count"
echo "---"

echo "$response" | jq -r '.response.data.sessions[] | "User: \(.friendly_name // .user)
Title: \(.full_title // .title)
Progress: \(.progress_percent)%
Quality: \(.quality_profile) (\(.stream_video_decision // "direct"))
Player: \(.player)
---"'
```

### scripts/history.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

limit="${1:-10}"

response=$(curl -s "$TAUTULLI_URL/api/v2?apikey=$TAUTULLI_API_KEY&cmd=get_history&length=$limit")

echo "$response" | jq -r '.response.data.data[] | "\(.friendly_name // .user) watched \(.full_title // .title) (\(.started | tonumber | strftime("%Y-%m-%d %H:%M")))"'
```

### scripts/libraries.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

response=$(curl -s "$TAUTULLI_URL/api/v2?apikey=$TAUTULLI_API_KEY&cmd=get_libraries")

echo "$response" | jq -r '.response.data[] | "\(.section_name): \(.count) items (\(.section_type))"'
```

### scripts/recent.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

limit="${1:-10}"

response=$(curl -s "$TAUTULLI_URL/api/v2?apikey=$TAUTULLI_API_KEY&cmd=get_recently_added&count=$limit")

echo "$response" | jq -r '.response.data.recently_added[] | "\(.title) (\(.year // "N/A")) - \(.library_name) - added \(.added_at | tonumber | strftime("%Y-%m-%d"))"'
```

### scripts/server.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

response=$(curl -s "$TAUTULLI_URL/api/v2?apikey=$TAUTULLI_API_KEY&cmd=get_server_info")

echo "$response" | jq -r '.response.data | "Server: \(.pms_name)
Version: \(.pms_version)
Platform: \(.pms_platform)
URL: \(.pms_url)
Connected: \(.pms_is_remote // "local")"'
```

### scripts/users.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

response=$(curl -s "$TAUTULLI_URL/api/v2?apikey=$TAUTULLI_API_KEY&cmd=get_users")

echo "$response" | jq -r '.response.data[] | select(.user_id != 0) | "\(.friendly_name // .username): \(.duration // 0 | tonumber / 3600 | floor)h watched, last seen \(.last_seen // 0 | if . == 0 then "never" else (tonumber | strftime("%Y-%m-%d")) end)"'
```

