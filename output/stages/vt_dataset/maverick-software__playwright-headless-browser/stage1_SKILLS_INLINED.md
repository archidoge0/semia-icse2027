---
name: playwright-browser
description: Set up headless browser automation in Clawdbot using Playwright Chromium. Use when configuring browser tools for WSL/Linux environments, installing browser dependencies, or enabling headless web automation. Handles Chromium installation, system library dependencies, and Clawdbot browser configuration.
---

# Playwright Browser Setup

Configure Clawdbot's browser tool to use Playwright-managed Chromium for headless automation in WSL/Linux environments.

## Quick Setup

Run the setup script to install everything:

```bash
./scripts/setup.sh
```

This will:
1. Install Playwright and Chromium
2. Install required system libraries (requires sudo)
3. Patch Clawdbot config to use the Playwright browser

## Manual Setup

### 1. Install Playwright Chromium

```bash
npx playwright install chromium
```

### 2. Install System Dependencies

Chromium requires NSS and ALSA libraries:

```bash
# Ubuntu/Debian
sudo apt-get install -y libnss3 libasound2t64

# If libasound2t64 doesn't exist (older Ubuntu):
sudo apt-get install -y libnss3 libasound2
```

### 3. Find Chromium Path

```bash
find ~/.cache/ms-playwright -name "chrome" -path "*/chrome-linux64/*" 2>/dev/null | head -1
```

### 4. Configure Clawdbot

Patch the gateway config:

```bash
clawdbot config patch '{"browser": {"executablePath": "<path-from-step-3>", "headless": true, "noSandbox": true}}'
```

Or use the provided script:

```bash
./scripts/configure-clawdbot.sh
```

## Verification

Test the browser works:

```bash
~/.cache/ms-playwright/chromium-*/chrome-linux64/chrome --headless --no-sandbox --disable-gpu --dump-dom https://example.com
```

## Notes

- `noSandbox: true` is required for WSL/container environments
- `headless: true` runs without a visible window (faster, no display needed)
- For visible browser, set `headless: false` and ensure WSLg or X11 is configured

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "maverick-software",
  "slug": "playwright-headless-browser",
  "displayName": "Playwright Headless Browser (Chromium)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771165997344,
    "commit": "https://github.com/openclaw/skills/commit/16c6b2976076757b868f384d00bfedf374e54d4e"
  },
  "history": []
}
```

### scripts/configure-clawdbot.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Configure Clawdbot to use Playwright Chromium
# Usage: ./configure-clawdbot.sh [chrome-path]

GREEN='\033[0;32m'
NC='\033[0m'

info() { echo -e "${GREEN}[INFO]${NC} $*"; }

# Find Chrome path
if [[ $# -ge 1 ]]; then
    CHROME_PATH="$1"
else
    CHROME_PATH=$(find ~/.cache/ms-playwright -name "chrome" -path "*/chrome-linux64/*" 2>/dev/null | head -1)
fi

if [[ -z "$CHROME_PATH" || ! -f "$CHROME_PATH" ]]; then
    echo "Error: Chromium executable not found"
    echo "Run: npx playwright install chromium"
    exit 1
fi

info "Using Chromium: $CHROME_PATH"

# Build the config patch
CONFIG_PATCH=$(cat <<EOF
{
  "browser": {
    "executablePath": "$CHROME_PATH",
    "headless": true,
    "noSandbox": true
  }
}
EOF
)

# Apply via clawdbot CLI if available
if command -v clawdbot &>/dev/null; then
    info "Patching Clawdbot config..."
    clawdbot config patch "$CONFIG_PATCH"
    info "Config updated. Gateway will restart."
else
    # Manual fallback - write to config file directly
    CONFIG_FILE="${HOME}/.clawdbot/clawdbot.json"
    if [[ -f "$CONFIG_FILE" ]]; then
        info "clawdbot CLI not found. Manual config patch needed."
        echo ""
        echo "Add this to your clawdbot.json:"
        echo "$CONFIG_PATCH"
    else
        echo "Error: clawdbot not installed or config not found"
        exit 1
    fi
fi

info "Done!"
```

### scripts/install-deps.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Install system dependencies for Playwright Chromium
# Run with: sudo ./install-deps.sh

echo "Installing Chromium system dependencies..."

if command -v apt-get &>/dev/null; then
    apt-get update
    apt-get install -y libnss3
    # Ubuntu 24.04+ uses libasound2t64, older uses libasound2
    apt-get install -y libasound2t64 2>/dev/null || apt-get install -y libasound2
    
elif command -v dnf &>/dev/null; then
    dnf install -y nss alsa-lib
    
elif command -v pacman &>/dev/null; then
    pacman -S --noconfirm nss alsa-lib
    
elif command -v apk &>/dev/null; then
    apk add --no-cache nss alsa-lib
    
else
    echo "Unknown package manager. Install these packages manually:"
    echo "  - libnss3 (or nss)"
    echo "  - libasound2 (or alsa-lib)"
    exit 1
fi

echo "✅ Dependencies installed"
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

echo "🎭 Playwright Browser Setup for Clawdbot"
echo "========================================="

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

info() { echo -e "${GREEN}[INFO]${NC} $*"; }
warn() { echo -e "${YELLOW}[WARN]${NC} $*"; }
error() { echo -e "${RED}[ERROR]${NC} $*"; exit 1; }

# Step 1: Install Playwright Chromium
info "Installing Playwright Chromium..."
if command -v npx &>/dev/null; then
    npx playwright install chromium
else
    error "npx not found. Install Node.js first."
fi

# Step 2: Find the Chromium executable
CHROME_PATH=$(find ~/.cache/ms-playwright -name "chrome" -path "*/chrome-linux64/*" 2>/dev/null | head -1)
if [[ -z "$CHROME_PATH" ]]; then
    error "Chromium not found after installation"
fi
info "Found Chromium at: $CHROME_PATH"

# Step 3: Check for missing libraries
info "Checking system dependencies..."
MISSING_LIBS=$(ldd "$CHROME_PATH" 2>&1 | grep "not found" || true)
if [[ -n "$MISSING_LIBS" ]]; then
    warn "Missing libraries detected:"
    echo "$MISSING_LIBS"
    echo ""
    info "Installing dependencies (requires sudo)..."
    
    # Detect package manager and install
    if command -v apt-get &>/dev/null; then
        # Try libasound2t64 first (newer Ubuntu), fall back to libasound2
        sudo apt-get update
        sudo apt-get install -y libnss3 || true
        sudo apt-get install -y libasound2t64 2>/dev/null || sudo apt-get install -y libasound2 || true
    elif command -v dnf &>/dev/null; then
        sudo dnf install -y nss alsa-lib
    elif command -v pacman &>/dev/null; then
        sudo pacman -S --noconfirm nss alsa-lib
    else
        warn "Unknown package manager. Install manually: libnss3, libasound2"
    fi
    
    # Verify again
    MISSING_LIBS=$(ldd "$CHROME_PATH" 2>&1 | grep "not found" || true)
    if [[ -n "$MISSING_LIBS" ]]; then
        warn "Some libraries still missing:"
        echo "$MISSING_LIBS"
    fi
else
    info "All system dependencies satisfied"
fi

# Step 4: Test Chromium
info "Testing Chromium..."
if "$CHROME_PATH" --headless --no-sandbox --disable-gpu --dump-dom https://example.com 2>&1 | grep -q "Example Domain"; then
    info "Chromium works!"
else
    error "Chromium test failed"
fi

# Step 5: Configure Clawdbot
info "Configuring Clawdbot..."
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
"$SCRIPT_DIR/configure-clawdbot.sh" "$CHROME_PATH"

echo ""
echo -e "${GREEN}✅ Setup complete!${NC}"
echo ""
echo "Browser tool is now configured. Test with:"
echo '  browser action=start profile=clawd'
```

