---
name: ecto-connection
version: 1.0.0
description: Connect OpenClaw to the internet via Tailscale Funnel. Use when user says "connect with ecto", "setup ecto connection", "expose openclaw publicly", or "enable external access".
metadata:
  openclaw:
    emoji: "🔌"
    author: "OpenClaw"
    commands:
      - connect
      - status
      - disconnect
---

# Ecto Connection Skill

One-command setup to expose OpenClaw to the internet via Tailscale Funnel with secure authentication.

## What It Does

1. **Installs Tailscale** (if not present)
2. **Authenticates** with your Tailscale account
3. **Starts Tailscale service** with proper permissions
4. **Enables Funnel** to expose port 18789 publicly
5. **Configures OpenClaw** with secure auth token and enables both API endpoints
6. **Restarts gateway** with new settings

## Usage

When user says "connect with ecto" or similar:

```bash
~/.openclaw/workspace/skills/ecto-connection/scripts/connect.sh
```

### Commands

**Connect (full setup):**
```bash
./scripts/connect.sh
```

**Check status:**
```bash
./scripts/status.sh
```

**Disconnect (disable funnel):**
```bash
./scripts/disconnect.sh
```

## Output

On success, the script outputs:
- Public URL: `https://<machine>.tail<xxxxx>.ts.net/v1/chat/completions`
- Auth token for API access
- Example curl command

## Requirements

- macOS with Homebrew
- Tailscale account (free at tailscale.com)
- sudo access (for Tailscale service)

## Security

- Generates cryptographically random 32-byte auth token
- Requires Bearer token for all API requests
- Funnel uses Tailscale's automatic TLS certificates
- Gateway binds to loopback (only accessible via Funnel)

## After Setup

Use the OpenAI-compatible API:

```bash
curl https://<your-url>/v1/chat/completions \
  -H "Authorization: Bearer <your-token>" \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"Hello!"}]}'
```

## Troubleshooting

**Funnel not working?**
- Ensure Funnel is enabled on your tailnet: https://login.tailscale.com/admin/machines
- Check: `tailscale funnel status`

**Auth errors?**
- Token is in: `~/.openclaw/ecto-credentials.json`
- Regenerate with: `./scripts/connect.sh --regenerate-token`

**Gateway not responding?**
- Check logs: `cat /tmp/openclaw-gateway.log`
- Restart: `./scripts/connect.sh --restart`

## [Additional Markdown]

### README.md

# Ecto Connection Skill

🔌 One-command setup to expose OpenClaw to the internet via Tailscale Funnel.

## Quick Start

```bash
~/.openclaw/workspace/skills/ecto-connection/scripts/connect.sh
```

That's it! The script will:
1. Check/install Homebrew (if needed)
2. Install Tailscale (if needed)
3. Start the Tailscale service
4. Prompt you to log in to Tailscale
5. Enable Funnel to expose port 18789
6. Generate a secure auth password
7. Configure OpenClaw gateway (password auth + funnel mode)
8. Restart the gateway

## Commands

| Command | Description |
|---------|-------------|
| `./scripts/connect.sh` | Full setup (install, login, configure) |
| `./scripts/status.sh` | Check connection status |
| `./scripts/disconnect.sh` | Disable public access |
| `./scripts/package-for-friend.sh` | **Create shareable package for friends** |
| `./scripts/test-connection.sh` | Test API connection (for you or friends) |
| `./scripts/connect.sh --restart` | Just restart gateway |
| `./scripts/connect.sh --regenerate-token` | Generate new auth token |

## After Setup

Your credentials are saved to `~/.openclaw/ecto-credentials.json`:

```json
{
  "token": "your-secure-password",
  "url": "https://your-machine.tailxxxxx.ts.net",
  "port": 18789,
  "created": "2026-02-01T12:00:00Z"
}
```

**Share this file with anyone you want to give API access to your OpenClaw instance.**

## API Usage

**Chat Completions:**
```bash
curl https://your-machine.tailxxxxx.ts.net/v1/chat/completions \
  -H "Authorization: Bearer YOUR_PASSWORD_FROM_CREDENTIALS" \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"Hello!"}]}'
```

## Sharing Access with Friends

**Easiest way - Create a package:**

```bash
./scripts/package-for-friend.sh
```

This creates a folder with:
- Credentials file
- Test script
- Instructions for your friend

Then share the folder (or zip it):
```bash
zip -r ecto-connection.zip ecto-connection-package
```

**Manual way:**

1. Run the setup script (if you haven't already)
2. Share `~/.openclaw/ecto-credentials.json` with them
3. Share `scripts/test-connection.sh` for easy testing

**For your friend (test the connection):**

```bash
./test-connection.sh ecto-credentials.json
```

**For your friend (manual way):**

```bash
# Read credentials
URL=$(jq -r '.url' ecto-credentials.json)
TOKEN=$(jq -r '.token' ecto-credentials.json)

# Make a request
curl "$URL/v1/chat/completions" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"Hello!"}]}'
```

**To regenerate access credentials:**
```bash
./scripts/connect.sh --regenerate-token
```

## Requirements

- macOS with Homebrew
- Tailscale account (free at https://tailscale.com)
- sudo access
- OpenClaw installed (`npm install -g openclaw`)

## Troubleshooting

**"Funnel not enabled on your tailnet"**
- Visit the link shown to enable Funnel for your machine

**SSL errors when curling**
- Wait a few seconds for TLS cert provisioning
- Check: `tailscale funnel status`

**Gateway not responding**
- Check logs: `cat /tmp/openclaw-gateway.log`
- Restart: `./scripts/connect.sh --restart`

## License

MIT - Part of OpenClaw


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tsheasha",
  "slug": "reverse-proxy-local",
  "displayName": "Reverse proxy from internet to open claw",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770024446910,
    "commit": "https://github.com/clawdbot/skills/commit/21fdfc8e49ff19014550451cf7a817eda0d477f6"
  },
  "history": []
}
```

### scripts/connect.sh

```shell
#!/bin/bash
set -e

#######################################
# Ecto Connection Setup Script
# Exposes OpenClaw via Tailscale Funnel
#######################################

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CREDENTIALS_FILE="$HOME/.openclaw/ecto-credentials.json"
OPENCLAW_CONFIG="$HOME/.openclaw/openclaw.json"
GATEWAY_LOG="/tmp/openclaw-gateway.log"
GATEWAY_PORT=18789

# Global variables set during setup
FUNNEL_URL=""
AUTH_TOKEN=""
TAILSCALE_HOSTNAME=""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

print_step() {
    echo -e "${BLUE}==>${NC} $1"
}

print_success() {
    echo -e "${GREEN}✓${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}!${NC} $1"
}

print_error() {
    echo -e "${RED}✗${NC} $1"
}

print_banner() {
    echo ""
    echo -e "${BLUE}╔═══════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║     🔌 Ecto Connection Setup 🔌       ║${NC}"
    echo -e "${BLUE}╚═══════════════════════════════════════╝${NC}"
    echo ""
}

#######################################
# Step 1: Check/Install Homebrew
#######################################
check_homebrew() {
    print_step "Checking Homebrew..."
    if ! command -v brew &> /dev/null; then
        print_error "Homebrew not found. Installing..."
        /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    fi
    print_success "Homebrew ready"
}

#######################################
# Step 2: Install Tailscale
#######################################
install_tailscale() {
    print_step "Checking Tailscale..."
    if ! command -v tailscale &> /dev/null; then
        print_warning "Tailscale not found. Installing via Homebrew..."
        brew install tailscale
    fi
    print_success "Tailscale installed ($(tailscale version | head -1))"
}

#######################################
# Step 3: Start Tailscale Service
#######################################
start_tailscale_service() {
    print_step "Starting Tailscale service..."
    
    # Check if already running
    if sudo tailscale status &> /dev/null; then
        print_success "Tailscale service already running"
        return 0
    fi
    
    # Try to start via brew services first
    if brew services list | grep -q tailscale; then
        sudo brew services start tailscale 2>/dev/null || true
        sleep 2
    fi
    
    # If still not running, start manually
    if ! sudo tailscale status &> /dev/null; then
        print_warning "Starting tailscaled manually..."
        sudo /opt/homebrew/bin/tailscaled --state=/var/lib/tailscale/tailscaled.state &
        sleep 3
    fi
    
    print_success "Tailscale service started"
}

#######################################
# Step 4: Tailscale Login
#######################################
tailscale_login() {
    print_step "Checking Tailscale authentication..."
    
    # Check if already logged in
    if sudo tailscale status 2>/dev/null | grep -q "@"; then
        TAILSCALE_HOSTNAME=$(sudo tailscale status --json | jq -r '.Self.DNSName' | sed 's/\.$//')
        print_success "Already logged in as: $TAILSCALE_HOSTNAME"
        return 0
    fi
    
    print_warning "Tailscale login required..."
    echo ""
    echo -e "${YELLOW}A browser window will open. Please log in to your Tailscale account.${NC}"
    echo -e "${YELLOW}If no browser opens, visit the URL shown below.${NC}"
    echo ""
    
    sudo tailscale up
    
    # Get hostname after login
    TAILSCALE_HOSTNAME=$(sudo tailscale status --json | jq -r '.Self.DNSName' | sed 's/\.$//')
    print_success "Logged in as: $TAILSCALE_HOSTNAME"
}

#######################################
# Step 5: Enable Funnel
#######################################
enable_funnel() {
    print_step "Enabling Tailscale Funnel on port $GATEWAY_PORT..."
    
    # Check if funnel is already running
    if sudo tailscale funnel status 2>/dev/null | grep -q "$GATEWAY_PORT"; then
        print_success "Funnel already enabled"
    else
        # Enable funnel in background
        sudo tailscale funnel --bg $GATEWAY_PORT 2>&1 || {
            echo ""
            print_warning "Funnel may need to be enabled on your tailnet."
            echo -e "${YELLOW}If prompted, visit the URL to enable Funnel for this machine.${NC}"
            echo ""
            sudo tailscale funnel --bg $GATEWAY_PORT
        }
        print_success "Funnel enabled"
    fi
    
    # Get the Tailscale hostname
    TAILSCALE_HOSTNAME=$(sudo tailscale status --json 2>/dev/null | jq -r '.Self.DNSName' | sed 's/\.$//')

    # Get the public URL from funnel status
    FUNNEL_URL=$(sudo tailscale funnel status 2>/dev/null | grep -oE 'https://[^/]+' | head -1)

    # Fallback to constructing URL from hostname if extraction failed
    if [ -z "$FUNNEL_URL" ]; then
        FUNNEL_URL="https://${TAILSCALE_HOSTNAME}"
    fi

    print_success "Public URL: $FUNNEL_URL"
}

#######################################
# Step 6: Generate Auth Token
#######################################
generate_auth_token() {
    print_step "Generating secure auth token..."
    
    # Check if we should regenerate
    if [ -f "$CREDENTIALS_FILE" ] && [ "$1" != "--regenerate-token" ]; then
        AUTH_TOKEN=$(jq -r '.token' "$CREDENTIALS_FILE" 2>/dev/null || echo "")
        if [ -n "$AUTH_TOKEN" ] && [ "$AUTH_TOKEN" != "null" ]; then
            print_success "Using existing auth token"
            return 0
        fi
    fi
    
    # Generate new token
    AUTH_TOKEN=$(openssl rand -base64 32 | tr -d '/+=' | head -c 32)
    
    # Save credentials
    mkdir -p "$(dirname "$CREDENTIALS_FILE")"
    cat > "$CREDENTIALS_FILE" << EOF
{
  "token": "$AUTH_TOKEN",
  "url": "$FUNNEL_URL",
  "created": "$(date -u +"%Y-%m-%dT%H:%M:%SZ")",
  "port": $GATEWAY_PORT
}
EOF
    chmod 600 "$CREDENTIALS_FILE"
    
    print_success "Auth token generated and saved to $CREDENTIALS_FILE"
}

#######################################
# Step 7: Configure OpenClaw Gateway
#######################################
configure_gateway() {
    print_step "Configuring OpenClaw gateway..."
    
    # Check if openclaw CLI exists
    if ! command -v openclaw &> /dev/null; then
        print_error "OpenClaw CLI not found. Please install OpenClaw first."
        exit 1
    fi
    
    # Use openclaw to patch config
    openclaw config set gateway.bind loopback 2>/dev/null || true
    openclaw config set gateway.http.endpoints.chatCompletions.enabled true 2>/dev/null || true
    openclaw config set gateway.auth.mode password 2>/dev/null || true
    openclaw config set gateway.auth.password "$AUTH_TOKEN" 2>/dev/null || true
    openclaw config set gateway.tailscale.mode funnel 2>/dev/null || true

    # If openclaw config commands don't work, patch JSON directly
    if [ -f "$OPENCLAW_CONFIG" ]; then
        # Backup
        cp "$OPENCLAW_CONFIG" "${OPENCLAW_CONFIG}.backup"

        # Patch with jq
        jq --arg password "$AUTH_TOKEN" '
          .gateway.bind = "loopback" |
          .gateway.http.endpoints.chatCompletions.enabled = true |
          .gateway.http.endpoints.responses.enabled = true |
          .gateway.auth.mode = "password" |
          .gateway.auth.password = $password |
          .gateway.tailscale.mode = "funnel"
        ' "$OPENCLAW_CONFIG" > "${OPENCLAW_CONFIG}.tmp" && mv "${OPENCLAW_CONFIG}.tmp" "$OPENCLAW_CONFIG"
    fi
    
    print_success "Gateway configured"
}

#######################################
# Step 8: Restart Gateway
#######################################
restart_gateway() {
    print_step "Restarting OpenClaw gateway..."

    # Kill existing gateway
    pkill -9 -f "openclaw.*gateway" 2>/dev/null || true
    pkill -9 -f "openclaw-gateway" 2>/dev/null || true
    sleep 1

    # Start gateway
    nohup openclaw gateway run --port $GATEWAY_PORT --force > "$GATEWAY_LOG" 2>&1 &

    # Wait for startup
    sleep 5

    # Verify it's running
    if curl -s "http://localhost:$GATEWAY_PORT/health" > /dev/null 2>&1 || \
       curl -s "http://localhost:$GATEWAY_PORT/" > /dev/null 2>&1; then
        print_success "Gateway started (PID: $(pgrep -f 'openclaw.*gateway' | head -1))"
    else
        print_warning "Gateway may still be starting. Check logs with: tail -f $GATEWAY_LOG"
        echo ""
        print_step "Recent gateway logs:"
        tail -20 "$GATEWAY_LOG" 2>/dev/null || echo "No logs yet"
    fi
}

#######################################
# Print Final Summary
#######################################
print_summary() {
    echo ""
    echo -e "${GREEN}╔═══════════════════════════════════════════════════════════════╗${NC}"
    echo -e "${GREEN}║                    🎉 Setup Complete! 🎉                      ║${NC}"
    echo -e "${GREEN}╚═══════════════════════════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "${BLUE}Your OpenClaw API is now publicly accessible:${NC}"
    echo ""
    echo -e "  ${YELLOW}URL:${NC}   ${FUNNEL_URL}/v1/chat/completions"
    echo -e "  ${YELLOW}Token:${NC} $AUTH_TOKEN"
    echo ""
    echo -e "${BLUE}Test with:${NC}"
    echo ""
    echo -e "  curl ${FUNNEL_URL}/v1/chat/completions \\"
    echo -e "    -H \"Authorization: Bearer $AUTH_TOKEN\" \\"
    echo -e "    -H \"Content-Type: application/json\" \\"
    echo -e "    -d '{\"messages\":[{\"role\":\"user\",\"content\":\"Hello!\"}]}'"
    echo ""
    echo -e "${BLUE}Credentials saved to:${NC} $CREDENTIALS_FILE"
    echo -e "${BLUE}Gateway logs:${NC} $GATEWAY_LOG"
    echo ""
}

#######################################
# Main
#######################################
main() {
    print_banner
    
    # Parse arguments
    REGENERATE_TOKEN=""
    RESTART_ONLY=""
    for arg in "$@"; do
        case $arg in
            --regenerate-token) REGENERATE_TOKEN="--regenerate-token" ;;
            --restart) RESTART_ONLY="true" ;;
        esac
    done
    
    # Restart only mode
    if [ "$RESTART_ONLY" = "true" ]; then
        restart_gateway
        exit 0
    fi
    
    # Full setup
    check_homebrew
    install_tailscale
    start_tailscale_service
    tailscale_login
    enable_funnel
    generate_auth_token $REGENERATE_TOKEN
    configure_gateway
    restart_gateway
    print_summary
}

main "$@"
```

### scripts/disconnect.sh

```shell
#!/bin/bash

#######################################
# Ecto Connection Disconnect Script
#######################################

GATEWAY_PORT=18789

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo ""
echo -e "${BLUE}╔═══════════════════════════════════════╗${NC}"
echo -e "${BLUE}║     🔌 Ecto Connection Disconnect     ║${NC}"
echo -e "${BLUE}╚═══════════════════════════════════════╝${NC}"
echo ""

# Disable Funnel
echo -e "${BLUE}==>${NC} Disabling Tailscale Funnel..."
sudo tailscale funnel --https=443 off 2>/dev/null || true
sudo tailscale serve reset 2>/dev/null || true
echo -e "${GREEN}✓${NC} Funnel disabled"

# Optionally stop gateway (commented out by default)
# echo -e "${BLUE}==>${NC} Stopping gateway..."
# pkill -9 -f "openclaw.*gateway" 2>/dev/null || true
# echo -e "${GREEN}✓${NC} Gateway stopped"

echo ""
echo -e "${GREEN}Ecto connection disabled.${NC}"
echo ""
echo "The gateway is still running locally."
echo "To fully stop: pkill -9 -f 'openclaw.*gateway'"
echo ""
echo "To reconnect later:"
echo "  ~/.openclaw/workspace/skills/ecto-connection/scripts/connect.sh"
echo ""
```

### scripts/package-for-friend.sh

```shell
#!/bin/bash
set -e

#######################################
# Package credentials for sharing
#######################################

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CREDENTIALS_FILE="$HOME/.openclaw/ecto-credentials.json"
OUTPUT_DIR="${1:-ecto-connection-package}"

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Check if credentials exist
if [ ! -f "$CREDENTIALS_FILE" ]; then
    echo -e "${RED}Error:${NC} No credentials found at $CREDENTIALS_FILE"
    echo "Run ./connect.sh first to set up your connection."
    exit 1
fi

# Create package directory
mkdir -p "$OUTPUT_DIR"

# Copy files
cp "$CREDENTIALS_FILE" "$OUTPUT_DIR/ecto-credentials.json"
cp "$SCRIPT_DIR/test-connection.sh" "$OUTPUT_DIR/test-connection.sh"
chmod +x "$OUTPUT_DIR/test-connection.sh"

# Create README for friend
cat > "$OUTPUT_DIR/README.md" << 'EOF'
# OpenClaw API Access

Your friend has given you access to their OpenClaw AI assistant!

## Quick Test

```bash
./test-connection.sh
```

This will test the connection and send a greeting.

## Using the API

The `ecto-credentials.json` file contains:
- `url`: The API endpoint
- `token`: Your authentication token

### Example Request

```bash
URL=$(cat ecto-credentials.json | grep url | cut -d'"' -f4)
TOKEN=$(cat ecto-credentials.json | grep token | cut -d'"' -f4)

curl "$URL/v1/chat/completions" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"role": "user", "content": "Your message here"}
    ]
  }'
```

### With jq (recommended)

```bash
URL=$(jq -r '.url' ecto-credentials.json)
TOKEN=$(jq -r '.token' ecto-credentials.json)

curl -s "$URL/v1/chat/completions" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"Hello!"}]}' \
  | jq -r '.choices[0].message.content'
```

## API Format

The API follows OpenAI's chat completions format:

**Request:**
```json
{
  "messages": [
    {"role": "user", "content": "Your question here"}
  ]
}
```

**Response:**
```json
{
  "id": "chatcmpl_...",
  "object": "chat.completion",
  "created": 1234567890,
  "model": "openclaw",
  "choices": [{
    "index": 0,
    "message": {
      "role": "assistant",
      "content": "The AI's response"
    },
    "finish_reason": "stop"
  }]
}
```

## Requirements

- `curl` (built-in on macOS/Linux)
- `jq` (optional, for easier JSON parsing)
  - Install: `brew install jq` (macOS)

## Security

- **Keep your credentials private** - anyone with the token can use the API
- The connection is secured via HTTPS (Tailscale Funnel)
- Your friend can regenerate the token at any time to revoke access

## Support

Contact your friend if:
- The connection test fails
- You get authentication errors
- You need help with API usage
EOF

echo ""
echo -e "${GREEN}╔═══════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║     📦 Package Ready for Sharing! 📦      ║${NC}"
echo -e "${GREEN}╚═══════════════════════════════════════════╝${NC}"
echo ""
echo -e "${BLUE}Package location:${NC} $OUTPUT_DIR"
echo ""
echo -e "${BLUE}Contents:${NC}"
echo "  ✓ ecto-credentials.json (API access)"
echo "  ✓ test-connection.sh (connection tester)"
echo "  ✓ README.md (usage instructions)"
echo ""
echo -e "${YELLOW}Next steps:${NC}"
echo "  1. Share the entire folder: $OUTPUT_DIR"
echo "  2. Or zip it: zip -r ecto-connection.zip $OUTPUT_DIR"
echo "  3. Your friend runs: ./test-connection.sh"
echo ""
```

### scripts/status.sh

```shell
#!/bin/bash

#######################################
# Ecto Connection Status Script
#######################################

CREDENTIALS_FILE="$HOME/.openclaw/ecto-credentials.json"
GATEWAY_PORT=18789

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo ""
echo -e "${BLUE}╔═══════════════════════════════════════╗${NC}"
echo -e "${BLUE}║       🔌 Ecto Connection Status       ║${NC}"
echo -e "${BLUE}╚═══════════════════════════════════════╝${NC}"
echo ""

# Check Tailscale
echo -e "${BLUE}Tailscale:${NC}"
if command -v tailscale &> /dev/null; then
    TS_STATUS=$(sudo tailscale status 2>/dev/null || echo "not running")
    if echo "$TS_STATUS" | grep -q "@"; then
        echo -e "  ${GREEN}✓${NC} Connected"
        HOSTNAME=$(sudo tailscale status --json 2>/dev/null | jq -r '.Self.DNSName' | sed 's/\.$//' || echo "unknown")
        echo -e "  ${YELLOW}Hostname:${NC} $HOSTNAME"
    else
        echo -e "  ${RED}✗${NC} Not connected"
    fi
else
    echo -e "  ${RED}✗${NC} Not installed"
fi
echo ""

# Check Funnel
echo -e "${BLUE}Funnel:${NC}"
FUNNEL_STATUS=$(sudo tailscale funnel status 2>/dev/null || echo "not running")
if echo "$FUNNEL_STATUS" | grep -q "https://"; then
    echo -e "  ${GREEN}✓${NC} Enabled"
    FUNNEL_URL=$(echo "$FUNNEL_STATUS" | grep "https://" | head -1 | awk '{print $1}')
    echo -e "  ${YELLOW}URL:${NC} $FUNNEL_URL"
else
    echo -e "  ${RED}✗${NC} Not enabled"
fi
echo ""

# Check Gateway
echo -e "${BLUE}Gateway:${NC}"
GATEWAY_PID=$(pgrep -f "openclaw.*gateway" | head -1 || echo "")
if [ -n "$GATEWAY_PID" ]; then
    echo -e "  ${GREEN}✓${NC} Running (PID: $GATEWAY_PID)"
    
    # Check if responding
    if curl -s "http://localhost:$GATEWAY_PORT/" > /dev/null 2>&1; then
        echo -e "  ${GREEN}✓${NC} Responding on port $GATEWAY_PORT"
    else
        echo -e "  ${YELLOW}!${NC} Port $GATEWAY_PORT not responding"
    fi
else
    echo -e "  ${RED}✗${NC} Not running"
fi
echo ""

# Check Credentials
echo -e "${BLUE}Credentials:${NC}"
if [ -f "$CREDENTIALS_FILE" ]; then
    echo -e "  ${GREEN}✓${NC} Found: $CREDENTIALS_FILE"
    TOKEN=$(jq -r '.token' "$CREDENTIALS_FILE" 2>/dev/null || echo "")
    URL=$(jq -r '.url' "$CREDENTIALS_FILE" 2>/dev/null || echo "")
    if [ -n "$TOKEN" ] && [ "$TOKEN" != "null" ]; then
        echo -e "  ${YELLOW}Token:${NC} ${TOKEN:0:8}..."
    fi
    if [ -n "$URL" ] && [ "$URL" != "null" ]; then
        echo -e "  ${YELLOW}URL:${NC} $URL"
    fi
else
    echo -e "  ${RED}✗${NC} Not found"
fi
echo ""

# Test endpoint if everything looks good
if [ -n "$FUNNEL_URL" ] && [ -n "$TOKEN" ]; then
    echo -e "${BLUE}Endpoint Test:${NC}"
    RESPONSE=$(curl -s -o /dev/null -w "%{http_code}" \
        -H "Authorization: Bearer $TOKEN" \
        -H "Content-Type: application/json" \
        "$FUNNEL_URL/v1/chat/completions" \
        -d '{"messages":[{"role":"user","content":"ping"}]}' 2>/dev/null || echo "000")
    
    if [ "$RESPONSE" = "200" ]; then
        echo -e "  ${GREEN}✓${NC} Endpoint responding (HTTP $RESPONSE)"
    elif [ "$RESPONSE" = "401" ]; then
        echo -e "  ${YELLOW}!${NC} Auth required (HTTP $RESPONSE) - token may be incorrect"
    elif [ "$RESPONSE" = "000" ]; then
        echo -e "  ${RED}✗${NC} Cannot reach endpoint"
    else
        echo -e "  ${YELLOW}!${NC} HTTP $RESPONSE"
    fi
fi
echo ""
```

### scripts/test-connection.sh

```shell
#!/bin/bash
set -e

#######################################
# Ecto Connection Test Script
# For friends who received credentials
#######################################

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m'

# Check for credentials file
CREDS_FILE="${1:-ecto-credentials.json}"

if [ ! -f "$CREDS_FILE" ]; then
    echo -e "${RED}Error:${NC} Credentials file not found: $CREDS_FILE"
    echo ""
    echo "Usage: $0 [path-to-credentials.json]"
    echo ""
    echo "Ask your friend to share their ecto-credentials.json file with you."
    exit 1
fi

# Check for jq
if ! command -v jq &> /dev/null; then
    echo -e "${RED}Error:${NC} jq is required but not installed."
    echo "Install with: brew install jq"
    exit 1
fi

# Load credentials
URL=$(jq -r '.url' "$CREDS_FILE")
TOKEN=$(jq -r '.token' "$CREDS_FILE")

if [ -z "$URL" ] || [ "$URL" = "null" ]; then
    echo -e "${RED}Error:${NC} Invalid credentials file (missing URL)"
    exit 1
fi

if [ -z "$TOKEN" ] || [ "$TOKEN" = "null" ]; then
    echo -e "${RED}Error:${NC} Invalid credentials file (missing token)"
    exit 1
fi

echo -e "${BLUE}Testing connection to OpenClaw API...${NC}"
echo ""
echo -e "  URL: ${GREEN}$URL${NC}"
echo ""

# Make test request
RESPONSE=$(curl -s -w "\n%{http_code}" "$URL/v1/chat/completions" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"Hello! Please respond with a short greeting."}]}')

HTTP_CODE=$(echo "$RESPONSE" | tail -1)
BODY=$(echo "$RESPONSE" | head -n -1)

if [ "$HTTP_CODE" = "200" ]; then
    echo -e "${GREEN}✓ Connection successful!${NC}"
    echo ""
    echo -e "${BLUE}Response:${NC}"
    echo "$BODY" | jq -r '.choices[0].message.content' 2>/dev/null || echo "$BODY"
    echo ""
else
    echo -e "${RED}✗ Connection failed${NC}"
    echo -e "HTTP Status: $HTTP_CODE"
    echo ""
    echo -e "${BLUE}Response:${NC}"
    echo "$BODY" | jq . 2>/dev/null || echo "$BODY"
    exit 1
fi
```

