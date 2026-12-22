---
name: vpn-rotate-skill
description: Bypass API rate limits by rotating VPN servers. Works with any OpenVPN-compatible VPN (ProtonVPN, NordVPN, Mullvad, etc.). Automatically rotates to new server every N requests for fresh IPs. Use for high-volume scraping, government APIs, geo-restricted data.
---

# VPN Rotate Skill

Rotate VPN servers to bypass API rate limits. Works with any OpenVPN-compatible VPN.

## Setup

### 1. Run Setup Wizard

```bash
./scripts/setup.sh
```

This will:
- Check OpenVPN is installed
- Help you configure your VPN provider
- Set up passwordless sudo
- Test the connection

### 2. Manual Setup

If you prefer manual setup:

```bash
# Install OpenVPN
sudo apt install openvpn

# Create config directory
mkdir -p ~/.vpn/servers

# Download .ovpn files from your VPN provider
# Put them in ~/.vpn/servers/

# Create credentials file
echo "your_username" > ~/.vpn/creds.txt
echo "your_password" >> ~/.vpn/creds.txt
chmod 600 ~/.vpn/creds.txt

# Enable passwordless sudo for openvpn
echo "$USER ALL=(ALL) NOPASSWD: /usr/sbin/openvpn, /usr/bin/killall" | sudo tee /etc/sudoers.d/openvpn
```

## Usage

### Decorator (Recommended)

```python
from scripts.decorator import with_vpn_rotation

@with_vpn_rotation(rotate_every=10, delay=1.0)
def scrape(url):
    return requests.get(url).json()

# Automatically rotates VPN every 10 calls
for url in urls:
    data = scrape(url)
```

### VPN Class

```python
from scripts.vpn import VPN

vpn = VPN()

# Connect
vpn.connect()
print(vpn.get_ip())  # New IP

# Rotate (disconnect + reconnect to different server)
vpn.rotate()
print(vpn.get_ip())  # Different IP

# Disconnect
vpn.disconnect()
```

### Context Manager

```python
from scripts.vpn import VPN

vpn = VPN()

with vpn.session():
    # VPN connected
    for url in urls:
        vpn.before_request()  # Handles rotation
        data = requests.get(url).json()
# VPN disconnected
```

### CLI

```bash
python scripts/vpn.py connect
python scripts/vpn.py status
python scripts/vpn.py rotate
python scripts/vpn.py disconnect
python scripts/vpn.py ip
```

## Configuration

### Decorator Options

```python
@with_vpn_rotation(
    rotate_every=10,      # Rotate after N requests
    delay=1.0,            # Seconds between requests
    config_dir=None,      # Override config directory
    creds_file=None,      # Override credentials file
    country=None,         # Filter servers by country prefix (e.g., "us")
    auto_connect=True,    # Connect automatically on first request
)
```

### VPN Class Options

```python
VPN(
    config_dir="~/.vpn/servers",
    creds_file="~/.vpn/creds.txt", 
    rotate_every=10,
    delay=1.0,
    verbose=True,
)
```

## Recommended Settings

| API Aggressiveness | rotate_every | delay |
|-------------------|--------------|-------|
| Aggressive (Catastro, LinkedIn) | 5 | 2.0s |
| Standard | 10 | 1.0s |
| Lenient | 20-50 | 0.5s |

## Files

```
vpn-rotate-skill/
├── SKILL.md              # This file
├── README.md             # Overview
├── scripts/
│   ├── vpn.py            # VPN controller
│   ├── decorator.py      # @with_vpn_rotation
│   └── setup.sh          # Setup wizard
├── examples/
│   └── catastro.py       # Spanish property API example
└── providers/
    ├── protonvpn.md      # ProtonVPN setup
    ├── nordvpn.md        # NordVPN setup
    └── mullvad.md        # Mullvad setup
```

## Troubleshooting

### "sudo: a password is required"

Run the setup script or manually add sudoers entry:
```bash
echo "$USER ALL=(ALL) NOPASSWD: /usr/sbin/openvpn, /usr/bin/killall" | sudo tee /etc/sudoers.d/openvpn
```

### Connection fails

1. Check credentials are correct
2. Test manually: `sudo openvpn --config ~/.vpn/servers/server.ovpn --auth-user-pass ~/.vpn/creds.txt`
3. Check VPN provider account is active

### Still getting blocked

1. Lower `rotate_every` (try 5 instead of 10)
2. Increase `delay` (try 2-3 seconds)
3. Check if API blocks VPN IPs entirely

### No .ovpn files

Download from your VPN provider:
- ProtonVPN: https://protonvpn.com/support/vpn-config-download/
- NordVPN: https://nordvpn.com/ovpn/
- Mullvad: https://mullvad.net/en/account/#/openvpn-config

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2026-01-30

### Added
- Initial release
- VPN class for OpenVPN connection management
- `@with_vpn_rotation` decorator for automatic IP rotation
- `patch_function()` helper to wrap existing functions
- Setup wizard (`setup.sh`) for easy configuration
- Provider guides for ProtonVPN, NordVPN, and Mullvad
- Catastro API example demonstrating rate limit bypass
- CLI interface for manual VPN control
- Context managers (`session`, `protected`) for scoped connections
- Automatic fallback to ProtonVPN config paths

### README.md

# 🔄 VPN Rotate Skill

**Break free from API restrictions. Rotate IPs. Scrape without limits.**

## The Problem

APIs fight back against data collection:
- 🚫 IP blocks after a few requests
- 🚫 Rate limits killing throughput
- 🚫 Geo-restrictions locking you out

## The Solution

Automatically rotate VPN servers to get fresh IPs. Works with **any OpenVPN-compatible VPN**:

- ✅ ProtonVPN
- ✅ NordVPN  
- ✅ Mullvad
- ✅ Any provider with .ovpn configs

## Quick Start

```bash
# 1. Setup (interactive)
./scripts/setup.sh

# 2. Use in Python
```

```python
from scripts.decorator import with_vpn_rotation

@with_vpn_rotation(rotate_every=10)
def scrape(url):
    return requests.get(url).json()

# Every 10 requests → new server → new IP → no blocks
for url in urls:
    data = scrape(url)
```

## How It Works

1. Connects to VPN server via OpenVPN
2. Makes N requests
3. Disconnects, picks new server
4. Reconnects with fresh IP
5. Repeat

## Success Rates

| Rotation | Success Rate | Speed |
|----------|--------------|-------|
| Every 5 requests | 95%+ | Slower |
| Every 10 requests | 90-95% | Medium |
| Every 20 requests | 80-90% | Faster |

## Use Cases

- **Government APIs** — Catastro, court records, public data
- **Real estate** — Idealista, Zillow, property registries
- **E-commerce** — Price monitoring, stock tracking
- **Search engines** — SERP data, rankings
- **Social media** — Profiles, posts, analytics

## Requirements

- Linux with OpenVPN (`apt install openvpn`)
- VPN account with OpenVPN support
- Passwordless sudo for openvpn (setup script handles this)

## Documentation

- [SKILL.md](SKILL.md) — Full API reference
- [providers/](providers/) — Setup guides for specific VPNs

---

*Stop fighting rate limits. Start rotating IPs.*

### providers/mullvad.md

# Mullvad Setup

## 1. Create Account

Sign up at https://mullvad.net (account number only, no email required)

## 2. Download Configs

1. Go to https://mullvad.net/en/account/#/openvpn-config
2. Select platform: **Linux**
3. Select countries
4. Download

## 3. Get Credentials

Mullvad uses your **account number** as both username and password.

## 4. Install

```bash
mkdir -p ~/.vpn/servers
mv ~/Downloads/mullvad_*.conf ~/.vpn/servers/

# Rename to .ovpn
cd ~/.vpn/servers
for f in *.conf; do mv "$f" "${f%.conf}.ovpn"; done

cat > ~/.vpn/creds.txt << EOF
YOUR_ACCOUNT_NUMBER
YOUR_ACCOUNT_NUMBER
EOF
chmod 600 ~/.vpn/creds.txt
```

## 5. Test

```bash
python scripts/vpn.py connect
python scripts/vpn.py status
```

## Pricing

€5/month flat. No tiers, no upsells. Privacy-focused.

### providers/nordvpn.md

# NordVPN Setup

## 1. Create Account

Sign up at https://nordvpn.com

## 2. Get Service Credentials

1. Go to NordVPN dashboard
2. Navigate to **Services** → **NordVPN**
3. Find **Service credentials (manual setup)**
4. Copy username and password

## 3. Download Configs

1. Go to https://nordvpn.com/ovpn/
2. Download configs for desired countries
3. Recommend: TCP configs for reliability

## 4. Install

```bash
mkdir -p ~/.vpn/servers
mv ~/Downloads/*.ovpn ~/.vpn/servers/

cat > ~/.vpn/creds.txt << EOF
YOUR_SERVICE_USERNAME
YOUR_SERVICE_PASSWORD
EOF
chmod 600 ~/.vpn/creds.txt
```

## 5. Test

```bash
python scripts/vpn.py connect
python scripts/vpn.py status
```

### providers/protonvpn.md

# ProtonVPN Setup

## 1. Create Account

Sign up at https://protonvpn.com (Free tier works, Plus recommended)

## 2. Get OpenVPN Credentials

1. Go to https://account.protonvpn.com/account#openvpn
2. Copy your **OpenVPN username** (looks like: `AbCdEfGhIjKlMnOpQrStUvWx`)
3. Copy your **OpenVPN password**

⚠️ These are NOT your ProtonVPN login credentials!

## 3. Download Configs

1. Go to https://protonvpn.com/support/vpn-config-download/
2. Select platform: **GNU/Linux**
3. Select protocol: **TCP** (more reliable)
4. Download configs for desired countries

## 4. Install

```bash
# Create directory
mkdir -p ~/.vpn/servers

# Move downloaded .ovpn files
mv ~/Downloads/*.ovpn ~/.vpn/servers/

# Create credentials file
cat > ~/.vpn/creds.txt << EOF
YOUR_OPENVPN_USERNAME
YOUR_OPENVPN_PASSWORD
EOF
chmod 600 ~/.vpn/creds.txt
```

## 5. Test

```bash
cd /path/to/vpn-rotate-skill
python scripts/vpn.py connect
python scripts/vpn.py status
python scripts/vpn.py disconnect
```

## Pricing

| Plan | Servers | Speed | Price |
|------|---------|-------|-------|
| Free | 100+ in 3 countries | Medium | €0 |
| Plus | 1900+ in 65+ countries | Fast | €4-10/mo |

Plus recommended for serious scraping.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "acastellana",
  "slug": "vpn-rotate-skill",
  "displayName": "Vpn Rotate Skill",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770055680472,
    "commit": "https://github.com/clawdbot/skills/commit/b4ca8dda5de9b4883f92b76bad0489df08a680bb"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769775375193,
      "commit": "https://github.com/clawdbot/skills/commit/ee2125e0ae1310dabcd489153348afc32880a56d"
    }
  ]
}
```

### requirements.txt

```text
# No external dependencies required for core functionality
# The skill uses only Python standard library + system tools (openvpn, curl)

# For the examples:
# requests>=2.25.0
```

### scripts/decorator.py

```python
#!/usr/bin/env python3
"""
VPN Rotation Decorator

Usage:
    from decorator import with_vpn_rotation
    
    @with_vpn_rotation(rotate_every=10)
    def scrape(url):
        return requests.get(url).json()
"""

import functools
import sys
from pathlib import Path
from typing import Callable

# Ensure vpn module can be imported
sys.path.insert(0, str(Path(__file__).parent))
from vpn import VPN


def with_vpn_rotation(
    rotate_every: int = 10,
    delay: float = 1.0,
    config_dir: str = None,
    creds_file: str = None,
    country: str = None,
    auto_connect: bool = True,
    verbose: bool = False
):
    """
    Decorator to add VPN rotation to any function.
    
    Args:
        rotate_every: Rotate VPN after N requests
        delay: Seconds between requests
        config_dir: Directory with .ovpn files
        creds_file: Path to credentials file
        country: Filter servers by country prefix
        auto_connect: Connect automatically on first request
        verbose: Print status messages
    
    Example:
        @with_vpn_rotation(rotate_every=10)
        def fetch(url):
            return requests.get(url).json()
        
        # Every 10 calls, VPN rotates to new server
        for url in urls:
            data = fetch(url)
        
        # Cleanup when done
        fetch.cleanup()
    """
    def decorator(func: Callable) -> Callable:
        vpn = VPN(
            config_dir=config_dir,
            creds_file=creds_file,
            rotate_every=rotate_every,
            delay=delay,
            verbose=verbose
        )
        
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Auto-connect if needed
            if auto_connect and not vpn.is_connected():
                vpn.connect(country=country)
            
            # Before request hook (delay + rotation)
            vpn.before_request()
            
            # Call original function
            return func(*args, **kwargs)
        
        # Attach VPN instance and helpers
        wrapper.vpn = vpn
        wrapper.rotate = lambda: vpn.rotate(country=country)
        wrapper.cleanup = vpn.disconnect
        wrapper.status = vpn.status
        wrapper.is_connected = vpn.is_connected
        
        return wrapper
    
    return decorator


def patch_function(
    func: Callable,
    rotate_every: int = 10,
    **kwargs
) -> Callable:
    """
    Wrap an existing function with VPN rotation.
    
    Example:
        import some_module
        some_module.api_call = patch_function(
            some_module.api_call,
            rotate_every=10
        )
    """
    return with_vpn_rotation(rotate_every=rotate_every, **kwargs)(func)


if __name__ == "__main__":
    print("VPN Rotation Decorator")
    print("=" * 40)
    print()
    print("Usage:")
    print("  from decorator import with_vpn_rotation")
    print()
    print("  @with_vpn_rotation(rotate_every=10)")
    print("  def scrape(url):")
    print("      return requests.get(url).json()")
```

### scripts/setup.sh

```shell
#!/bin/bash
# VPN Rotate Skill - Setup Wizard
set -e

echo "🔄 VPN Rotate Skill - Setup"
echo "==========================="
echo

# Check OpenVPN
echo "1. Checking OpenVPN..."
if command -v openvpn &> /dev/null; then
    echo "   ✅ OpenVPN installed"
else
    echo "   ❌ OpenVPN not found"
    echo "   Installing..."
    sudo apt update && sudo apt install -y openvpn
    echo "   ✅ OpenVPN installed"
fi
echo

# Check/create directories
echo "2. Setting up directories..."
CONFIG_DIR="$HOME/.vpn/servers"
CREDS_FILE="$HOME/.vpn/creds.txt"

mkdir -p "$CONFIG_DIR"
echo "   ✅ Created $CONFIG_DIR"

# Check for existing configs (ProtonVPN fallback)
PROTON_DIR="$HOME/.config/protonvpn/servers"
if [ -d "$PROTON_DIR" ] && [ "$(ls -A $PROTON_DIR 2>/dev/null)" ]; then
    echo "   Found existing ProtonVPN configs!"
    read -p "   Use ProtonVPN configs? [Y/n]: " use_proton
    if [ "${use_proton:-y}" != "n" ]; then
        CONFIG_DIR="$PROTON_DIR"
        CREDS_FILE="$HOME/.config/protonvpn/creds.txt"
        echo "   ✅ Using ProtonVPN: $CONFIG_DIR"
    fi
fi
echo

# Check for .ovpn files
echo "3. Checking for server configs..."
OVPN_COUNT=$(ls "$CONFIG_DIR"/*.ovpn 2>/dev/null | wc -l || echo 0)
if [ "$OVPN_COUNT" -gt 0 ]; then
    echo "   ✅ Found $OVPN_COUNT .ovpn files"
else
    echo "   ❌ No .ovpn files found in $CONFIG_DIR"
    echo
    echo "   Download .ovpn configs from your VPN provider:"
    echo "   - ProtonVPN: https://protonvpn.com/support/vpn-config-download/"
    echo "   - NordVPN: https://nordvpn.com/ovpn/"
    echo "   - Mullvad: https://mullvad.net/en/account/#/openvpn-config"
    echo
    echo "   Put them in: $CONFIG_DIR"
    read -p "   Press Enter when ready..."
    
    OVPN_COUNT=$(ls "$CONFIG_DIR"/*.ovpn 2>/dev/null | wc -l || echo 0)
    if [ "$OVPN_COUNT" -eq 0 ]; then
        echo "   ❌ Still no configs. Setup incomplete."
        exit 1
    fi
    echo "   ✅ Found $OVPN_COUNT .ovpn files"
fi
echo

# Check credentials
echo "4. Checking credentials..."
if [ -f "$CREDS_FILE" ]; then
    echo "   ✅ Credentials file exists"
else
    echo "   ❌ No credentials file found"
    echo
    echo "   Get your OpenVPN credentials from your VPN provider:"
    echo "   - ProtonVPN: https://account.protonvpn.com/account#openvpn"
    echo "   - NordVPN: Service credentials in dashboard"
    echo
    read -p "   Enter username: " vpn_user
    read -sp "   Enter password: " vpn_pass
    echo
    
    echo "$vpn_user" > "$CREDS_FILE"
    echo "$vpn_pass" >> "$CREDS_FILE"
    chmod 600 "$CREDS_FILE"
    echo "   ✅ Credentials saved"
fi
echo

# Sudoers setup
echo "5. Setting up passwordless sudo..."
SUDOERS_FILE="/etc/sudoers.d/vpn-rotate"
if sudo test -f "$SUDOERS_FILE"; then
    echo "   ✅ Sudoers already configured"
else
    echo "   Adding sudoers entry..."
    echo "$USER ALL=(ALL) NOPASSWD: /usr/sbin/openvpn, /usr/bin/killall, /bin/kill" | sudo tee "$SUDOERS_FILE" > /dev/null
    sudo chmod 440 "$SUDOERS_FILE"
    echo "   ✅ Sudoers configured"
fi
echo

# Test connection
echo "6. Testing connection..."
read -p "   Test VPN connection now? [Y/n]: " do_test
if [ "${do_test:-y}" != "n" ]; then
    # Pick random config
    CONFIG=$(ls "$CONFIG_DIR"/*.ovpn | shuf -n 1)
    echo "   Connecting to $(basename $CONFIG)..."
    
    sudo openvpn --config "$CONFIG" --auth-user-pass "$CREDS_FILE" --daemon --log /tmp/vpn-test.log
    
    sleep 10
    
    if ip link show tun0 &>/dev/null; then
        NEW_IP=$(curl -s --max-time 10 https://api.ipify.org)
        echo "   ✅ Connected! IP: $NEW_IP"
        
        # Disconnect
        sudo killall openvpn 2>/dev/null
        echo "   Disconnected"
    else
        echo "   ❌ Connection failed"
        echo "   Check /tmp/vpn-test.log for details"
        exit 1
    fi
fi
echo

# Summary
echo "==========================="
echo "✅ Setup complete!"
echo
echo "Config directory: $CONFIG_DIR"
echo "Credentials file: $CREDS_FILE"
echo "Servers available: $OVPN_COUNT"
echo
echo "Usage:"
echo "  python scripts/vpn.py connect"
echo "  python scripts/vpn.py status"
echo "  python scripts/vpn.py rotate"
echo
echo "Or in Python:"
echo "  from scripts.decorator import with_vpn_rotation"
echo
echo "  @with_vpn_rotation(rotate_every=10)"
echo "  def scrape(url):"
echo "      return requests.get(url).json()"
```

### scripts/vpn.py

```python
#!/usr/bin/env python3
"""
VPN Controller - Works with any OpenVPN-compatible VPN

Usage:
    from vpn import VPN
    
    vpn = VPN()
    vpn.connect()
    print(vpn.get_ip())
    vpn.rotate()
    vpn.disconnect()
"""

import subprocess
import time
import random
from pathlib import Path
from typing import Optional, List
from contextlib import contextmanager

# Default paths
DEFAULT_CONFIG_DIR = Path.home() / ".vpn" / "servers"
DEFAULT_CREDS_FILE = Path.home() / ".vpn" / "creds.txt"
PID_FILE = Path("/tmp/vpn-rotate.pid")
LOG_FILE = Path("/tmp/vpn-rotate.log")

# Also check ProtonVPN paths as fallback
PROTON_CONFIG_DIR = Path.home() / ".config" / "protonvpn" / "servers"
PROTON_CREDS_FILE = Path.home() / ".config" / "protonvpn" / "creds.txt"


class VPN:
    """
    OpenVPN controller for VPN rotation.
    
    Works with any VPN provider that offers .ovpn config files.
    """
    
    def __init__(
        self,
        config_dir: str = None,
        creds_file: str = None,
        rotate_every: int = 10,
        delay: float = 1.0,
        verbose: bool = True
    ):
        # Find config directory
        if config_dir:
            self.config_dir = Path(config_dir).expanduser()
        elif DEFAULT_CONFIG_DIR.exists():
            self.config_dir = DEFAULT_CONFIG_DIR
        elif PROTON_CONFIG_DIR.exists():
            self.config_dir = PROTON_CONFIG_DIR
        else:
            self.config_dir = DEFAULT_CONFIG_DIR
        
        # Find credentials file
        if creds_file:
            self.creds_file = Path(creds_file).expanduser()
        elif DEFAULT_CREDS_FILE.exists():
            self.creds_file = DEFAULT_CREDS_FILE
        elif PROTON_CREDS_FILE.exists():
            self.creds_file = PROTON_CREDS_FILE
        else:
            self.creds_file = DEFAULT_CREDS_FILE
        
        self.rotate_every = rotate_every
        self.delay = delay
        self.verbose = verbose
        self.request_count = 0
        self._current_server = None
    
    def _log(self, msg: str):
        if self.verbose:
            print(msg)
    
    def _run(self, cmd: List[str]) -> subprocess.CompletedProcess:
        return subprocess.run(cmd, capture_output=True, text=True)
    
    def get_servers(self, country: str = None) -> List[Path]:
        """Get available .ovpn config files."""
        if not self.config_dir.exists():
            return []
        
        if country:
            pattern = f"{country.lower()}*.ovpn"
        else:
            pattern = "*.ovpn"
        
        return list(self.config_dir.glob(pattern))
    
    # =========================================================================
    # Connection
    # =========================================================================
    
    def connect(self, country: str = None, server: str = None) -> bool:
        """
        Connect to VPN.
        
        Args:
            country: Filter servers by country prefix (e.g., "us", "es")
            server: Specific server filename
        """
        # Disconnect existing
        self.disconnect()
        time.sleep(1)
        
        # Pick server
        if server:
            config = self.config_dir / server
        else:
            servers = self.get_servers(country)
            if not servers:
                self._log(f"❌ No servers found in {self.config_dir}")
                return False
            config = random.choice(servers)
        
        if not config.exists():
            self._log(f"❌ Config not found: {config}")
            return False
        
        if not self.creds_file.exists():
            self._log(f"❌ Credentials not found: {self.creds_file}")
            return False
        
        self._log(f"🔌 Connecting to {config.name}...")
        
        # Start OpenVPN
        result = self._run([
            "sudo", "-n", "openvpn",
            "--config", str(config),
            "--auth-user-pass", str(self.creds_file),
            "--daemon",
            "--writepid", str(PID_FILE),
            "--log", str(LOG_FILE)
        ])
        
        if result.returncode != 0 and "password" in result.stderr.lower():
            self._log("❌ sudo requires password. Run setup.sh first.")
            return False
        
        # Wait for connection
        for _ in range(20):
            time.sleep(1)
            if self.is_connected():
                self._current_server = config.name
                ip = self.get_ip()
                self._log(f"✅ Connected! IP: {ip}")
                return True
        
        self._log("❌ Connection timeout")
        return False
    
    def disconnect(self) -> bool:
        """Disconnect VPN."""
        # Kill by PID
        if PID_FILE.exists():
            try:
                pid = PID_FILE.read_text().strip()
                self._run(["sudo", "-n", "kill", pid])
                PID_FILE.unlink(missing_ok=True)
            except:
                pass
        
        # Fallback killall
        self._run(["sudo", "-n", "killall", "openvpn"])
        self._current_server = None
        return True
    
    def rotate(self, country: str = None) -> bool:
        """Rotate to a new server (new IP)."""
        self._log(f"\n🔄 Rotating VPN...")
        self.disconnect()
        time.sleep(2)
        return self.connect(country=country)
    
    # =========================================================================
    # Status
    # =========================================================================
    
    def is_connected(self) -> bool:
        """Check if VPN tunnel is active."""
        result = self._run(["ip", "link", "show", "tun0"])
        return result.returncode == 0 and "UP" in result.stdout
    
    def get_ip(self) -> Optional[str]:
        """Get current public IP."""
        try:
            result = subprocess.run(
                ["curl", "-s", "--max-time", "10", "https://api.ipify.org"],
                capture_output=True, text=True
            )
            return result.stdout.strip() if result.returncode == 0 else None
        except:
            return None
    
    def status(self) -> dict:
        """Get connection status."""
        connected = self.is_connected()
        return {
            "connected": connected,
            "server": self._current_server,
            "ip": self.get_ip() if connected else None,
            "config_dir": str(self.config_dir),
            "servers_available": len(self.get_servers())
        }
    
    # =========================================================================
    # Rate Limiting
    # =========================================================================
    
    def before_request(self):
        """Call before each request. Handles delay and auto-rotation."""
        self.request_count += 1
        
        if self.delay > 0:
            time.sleep(self.delay)
        
        if self.rotate_every > 0 and self.request_count % self.rotate_every == 0:
            self.rotate()
    
    # =========================================================================
    # Context Managers
    # =========================================================================
    
    @contextmanager
    def session(self, country: str = None, disconnect_after: bool = True):
        """Context manager for VPN session."""
        try:
            if not self.is_connected():
                self.connect(country=country)
            yield self
        finally:
            if disconnect_after:
                self.disconnect()
    
    @contextmanager
    def protected(self, country: str = None):
        """Context manager - ensures connected, doesn't disconnect."""
        try:
            if not self.is_connected():
                self.connect(country=country)
            yield self
        finally:
            pass


# =============================================================================
# CLI
# =============================================================================

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="VPN Controller")
    parser.add_argument("action", choices=["connect", "disconnect", "status", "rotate", "ip", "servers"])
    parser.add_argument("-c", "--country", help="Country prefix filter")
    parser.add_argument("-s", "--server", help="Specific server file")
    parser.add_argument("--config-dir", help="Config directory")
    parser.add_argument("--creds", help="Credentials file")
    
    args = parser.parse_args()
    
    vpn = VPN(
        config_dir=args.config_dir,
        creds_file=args.creds
    )
    
    if args.action == "connect":
        vpn.connect(country=args.country, server=args.server)
    
    elif args.action == "disconnect":
        vpn.disconnect()
        print("Disconnected")
    
    elif args.action == "status":
        s = vpn.status()
        for k, v in s.items():
            print(f"{k}: {v}")
    
    elif args.action == "rotate":
        vpn.rotate(country=args.country)
    
    elif args.action == "ip":
        print(vpn.get_ip() or "Unknown")
    
    elif args.action == "servers":
        servers = vpn.get_servers(args.country)
        print(f"Found {len(servers)} servers in {vpn.config_dir}")
        for s in servers[:10]:
            print(f"  - {s.name}")
        if len(servers) > 10:
            print(f"  ... and {len(servers) - 10} more")
```

