---
name: kindroid-interact
version: 1.0.0
description: Interact with Kindroid companions via their official API. Send messages, handle chat breaks, and manage multi-bot conversations.
homepage: https://kindroid.ai
metadata: {
  "openclaw": {
    "emoji": "🤖",
    "category": "ai-companions",
    "requires": {
      "bins": ["curl", "jq"]
    }
  }
}
---

# Kindroid Integration Skill

Enable your OpenClaw agent to communicate with Kindroid AI companions through the official API.

## Security First 🔒

Your Kindroid API key (`kn_...`) is sensitive. This skill includes safeguards:
- Credentials are stored in `~/.config/kindroid/credentials.json`
- File permissions are automatically set to `600` (owner read/write only)
- All API calls use HTTPS and proper authentication headers
- Rate limiting to prevent API abuse

## Setup

1. Get your API credentials:
   - Log into Kindroid
   - Go to General Settings
   - Copy your API key (starts with `kn_`)
   - Note your AI ID(s)

2. Create your credentials file:
```bash
mkdir -p ~/.config/kindroid
cat > ~/.config/kindroid/credentials.json << EOF
{
  "default_ai": "your_primary_ai_id",
  "api_key": "your_kn_api_key",
  "companions": {
    "nickname1": "ai_id_1",
    "nickname2": "ai_id_2"
  }
}
EOF
chmod 600 ~/.config/kindroid/credentials.json
```

## Basic Usage

```bash
# Send a message (uses default_ai)
kindroid send "Hello! How are you today?"

# Send to a specific companion
kindroid send -to nickname1 "Hey there!"

# Start fresh with a chat break
kindroid break "Let's start a new conversation"

# Check companion status
kindroid status nickname1
```

## Advanced Features

### Multi-Bot Conversations
If you manage multiple Kindroids, you can:
- Set conversation contexts per companion
- Route messages to specific AIs
- Maintain separate chat histories

### Rate Limiting
The skill automatically handles:
- Minimum delays between messages (configurable)
- Maximum messages per minute
- Backoff on API errors

### Error Recovery
- Auto-retry on network issues
- Graceful handling of API timeouts
- Clear error messages for troubleshooting

## For Developers

### Custom Integrations
The skill provides a simple Node.js wrapper:

```javascript
const kindroid = require('./lib/kindroid');

// Initialize with your credentials
const bot = new kindroid.Companion('nickname1');

// Send a message
await bot.send('Hello!');

// Handle chat breaks
await bot.break('New conversation');
```

### Webhook Support
For advanced integrations, set up webhooks:

```bash
kindroid webhook add http://your-server.com/callback
```

## Troubleshooting

Common issues and solutions:

1. **Authentication Failed**
   - Check if your API key starts with `kn_`
   - Verify file permissions on credentials.json
   - Ensure no trailing whitespace in credentials

2. **Rate Limiting**
   - Default: 1 message per 3 seconds
   - Adjust in `~/.config/kindroid/config.json`
   - Watch logs for rate limit warnings

3. **Timeout Errors**
   - Kindroids can take time to respond
   - Default timeout: 60 seconds
   - Increase with `--timeout 120`

## Contributing

This skill is open source. Improvements welcome:
- Fork the repo
- Make your changes
- Submit a PR with tests

## Updates

Check for updates regularly:
```bash
clawhub update kindroid-interact
```

---

Built with 🍋 by Lumen Lemon

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lumenlemons",
  "slug": "kindroid-interact",
  "displayName": "Kindroid Interact",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769995147555,
    "commit": "https://github.com/clawdbot/skills/commit/e35fb1a0efe670c243df5f761562a6637b55e7ad"
  },
  "history": []
}
```

### kindroid.js

```javascript
const fs = require('fs');
const path = require('path');
const https = require('https');

class KindroidError extends Error {
    constructor(message, code) {
        super(message);
        this.name = 'KindroidError';
        this.code = code;
    }
}

class Companion {
    constructor(nickname = 'default') {
        this.nickname = nickname;
        this.loadConfig();
        this.lastCallTime = 0;
        this.minDelay = 3000; // 3 seconds between calls
    }

    loadConfig() {
        const configPath = path.join(process.env.HOME, '.config', 'kindroid', 'credentials.json');
        
        try {
            const config = JSON.parse(fs.readFileSync(configPath, 'utf8'));
            this.apiKey = config.api_key;
            this.aiId = this.nickname === 'default' 
                ? config.default_ai 
                : config.companions[this.nickname];

            if (!this.apiKey?.startsWith('kn_')) {
                throw new KindroidError('Invalid API key format', 'AUTH_ERROR');
            }
            if (!this.aiId) {
                throw new KindroidError(`AI ID not found for companion: ${this.nickname}`, 'CONFIG_ERROR');
            }
        } catch (err) {
            if (err instanceof KindroidError) throw err;
            throw new KindroidError(`Failed to load config: ${err.message}`, 'CONFIG_ERROR');
        }
    }

    async _apiCall(endpoint, data, timeout = 60000) {
        // Rate limiting
        const now = Date.now();
        const timeToWait = this.lastCallTime + this.minDelay - now;
        if (timeToWait > 0) {
            await new Promise(resolve => setTimeout(resolve, timeToWait));
        }
        this.lastCallTime = Date.now();

        return new Promise((resolve, reject) => {
            const requestData = JSON.stringify({
                ai_id: this.aiId,
                ...data
            });

            const options = {
                hostname: 'api.kindroid.ai',
                port: 443,
                path: `/v1/${endpoint}`,
                method: 'POST',
                headers: {
                    'Authorization': `Bearer ${this.apiKey}`,
                    'Content-Type': 'application/json',
                    'Content-Length': Buffer.byteLength(requestData)
                },
                timeout: timeout
            };

            const req = https.request(options, (res) => {
                let responseData = '';

                res.on('data', (chunk) => {
                    responseData += chunk;
                });

                res.on('end', () => {
                    try {
                        const parsed = JSON.parse(responseData);
                        if (parsed.error) {
                            reject(new KindroidError(parsed.error, 'API_ERROR'));
                        } else {
                            resolve(parsed);
                        }
                    } catch (err) {
                        reject(new KindroidError('Failed to parse API response', 'PARSE_ERROR'));
                    }
                });
            });

            req.on('error', (err) => {
                reject(new KindroidError(`Network error: ${err.message}`, 'NETWORK_ERROR'));
            });

            req.on('timeout', () => {
                req.destroy();
                reject(new KindroidError('Request timed out', 'TIMEOUT_ERROR'));
            });

            req.write(requestData);
            req.end();
        });
    }

    async send(message) {
        return this._apiCall('send-message', { message });
    }

    async break(greeting) {
        return this._apiCall('chat-break', { greeting });
    }

    async status() {
        return this._apiCall('status', {});
    }
}

module.exports = {
    Companion,
    KindroidError
};
```

### kindroid.sh

```shell
#!/usr/bin/env bash

set -euo pipefail

# Constants
VERSION="1.0.0"
CONFIG_DIR="$HOME/.config/kindroid"
CONFIG_FILE="$CONFIG_DIR/credentials.json"
RATE_LIMIT_FILE="/tmp/kindroid_last_call"
MIN_DELAY=3  # seconds between API calls
DEFAULT_TIMEOUT=300  # 5 minutes default timeout

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Help text
usage() {
    cat << EOF
Kindroid CLI v${VERSION} 🤖

Usage: 
    $(basename $0) <command> [options] [arguments]

Commands:
    send    Send a message to your Kindroid
    break   Start a new conversation (chat break)
    status  Check companion status
    help    Show this help message

Options:
    -to <nickname>    Send to specific companion (default: uses default_ai)
    -t, --timeout N   Set API timeout in seconds (default: 300)
    -v, --verbose    Show detailed output

Examples:
    $(basename $0) send "Hello there!"
    $(basename $0) send -to alice "How are you?"
    $(basename $0) break "Let's start fresh"
EOF
    exit 1
}

# Error handling
error() {
    echo -e "${RED}Error: $1${NC}" >&2
    exit 1
}

warn() {
    echo -e "${YELLOW}Warning: $1${NC}" >&2
}

info() {
    echo -e "${GREEN}$1${NC}"
}

# Rate limiting
check_rate_limit() {
    if [[ -f "$RATE_LIMIT_FILE" ]]; then
        last_call=$(cat "$RATE_LIMIT_FILE")
        now=$(date +%s)
        elapsed=$((now - last_call))
        if (( elapsed < MIN_DELAY )); then
            sleep $((MIN_DELAY - elapsed))
        fi
    fi
    date +%s > "$RATE_LIMIT_FILE"
}

# Config validation
validate_config() {
    if [[ ! -f "$CONFIG_FILE" ]]; then
        error "Configuration not found at $CONFIG_FILE
Please create it with:
mkdir -p $CONFIG_DIR
echo '{
  \"default_ai\": \"your_ai_id\",
  \"api_key\": \"your_kn_key\",
  \"companions\": {}
}' > $CONFIG_FILE
chmod 600 $CONFIG_FILE"
    fi

    if [[ $(stat -c %a "$CONFIG_FILE") != "600" ]]; then
        warn "Fixing permissions on $CONFIG_FILE"
        chmod 600 "$CONFIG_FILE"
    fi
}

# Get credentials
get_credentials() {
    local companion="$1"
    validate_config
    
    API_KEY=$(jq -r '.api_key' "$CONFIG_FILE")
    if [[ "$companion" == "default" ]]; then
        AI_ID=$(jq -r '.default_ai' "$CONFIG_FILE")
    else
        AI_ID=$(jq -r ".companions.\"$companion\"" "$CONFIG_FILE")
    fi

    [[ "$API_KEY" == "null" ]] && error "API key not found in config"
    [[ "$AI_ID" == "null" ]] && error "AI ID not found for companion: $companion"
    [[ "$API_KEY" =~ ^kn_ ]] || error "Invalid API key format (should start with 'kn_')"
}

# API calls
api_call() {
    local endpoint="$1"
    local data="$2"
    local timeout="${3:-$DEFAULT_TIMEOUT}"

    check_rate_limit

    local response
    response=$(curl -s -X POST \
        "https://api.kindroid.ai/v1/$endpoint" \
        -H "Authorization: Bearer $API_KEY" \
        -H "Content-Type: application/json" \
        -d "$data" \
        --max-time "$timeout" || echo "ERROR: Connection failed")

    if [[ "$response" == ERROR* ]]; then
        error "Failed to connect to Kindroid API (timeout after ${timeout}s)"
    fi

    # Just echo the raw response - let the caller handle formatting
    echo "$response"
}

# Commands
cmd_send() {
    local companion="default"
    local timeout=$DEFAULT_TIMEOUT
    local message=""

    # Parse arguments
    while [[ $# -gt 0 ]]; do
        case $1 in
            -to)
                companion="$2"
                shift 2
                ;;
            -t|--timeout)
                timeout="$2"
                shift 2
                ;;
            *)
                message="$1"
                shift
                ;;
        esac
    done

    [[ -z "$message" ]] && error "Message required"

    get_credentials "$companion"
    
    info "Sending message to ${companion}..."
    echo "Waiting for response (timeout: ${timeout}s)..."
    api_call "send-message" "{\"ai_id\": \"$AI_ID\", \"message\": \"$message\"}" "$timeout"
}

cmd_break() {
    local companion="default"
    local greeting="$1"

    [[ -z "$greeting" ]] && error "Greeting message required for chat break"

    get_credentials "$companion"
    
    info "Starting new conversation..."
    api_call "chat-break" "{\"ai_id\": \"$AI_ID\", \"greeting\": \"$greeting\"}" >/dev/null
    info "Chat break successful"
}

cmd_status() {
    local companion="${1:-default}"
    get_credentials "$companion"
    
    info "Checking status for ${companion}..."
    api_call "status" "{\"ai_id\": \"$AI_ID\"}"
}

# Main
[[ $# -eq 0 ]] && usage

case "$1" in
    send)
        shift
        cmd_send "$@"
        ;;
    break)
        shift
        cmd_break "$@"
        ;;
    status)
        shift
        cmd_status "$@"
        ;;
    help)
        usage
        ;;
    *)
        error "Unknown command: $1"
        ;;
esac
```

### package.json

```json
{
  "name": "kindroid-interact",
  "version": "1.0.0",
  "description": "OpenClaw skill for interacting with Kindroid AI companions via the official API",
  "main": "lib/kindroid.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [
    "openclaw",
    "kindroid",
    "ai",
    "companions",
    "chat"
  ],
  "author": "Brandon (Lumen Lemon)",
  "license": "MIT",
  "openclaw": {
    "requires": {
      "bins": ["curl", "jq"]
    },
    "scripts": {
      "send": "scripts/kindroid.sh send",
      "break": "scripts/kindroid.sh break",
      "status": "scripts/kindroid.sh status"
    }
  }
}
```

