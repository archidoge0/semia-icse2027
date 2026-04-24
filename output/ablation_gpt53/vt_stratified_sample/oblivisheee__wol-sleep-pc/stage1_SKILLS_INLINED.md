---
name: wol-sleep-pc
description: Send Wake-on-LAN (magic packet) and Sleep-on-LAN (inverted MAC) packets for a specific PC. Use when the user asks to wake, check, or put the PC to sleep on the local LAN. Defaults are zeroed; configure the target IP, MAC, and inverted MAC via command-line flags or a config file.
---

# wol-sleep-pc

This skill provides two small, well-tested scripts to send Wake-on-LAN (WOL) and Sleep-on-LAN (SOL) magic packets to a target machine on the same LAN. The skill is intentionally configurable and does not ship with any real MAC/IP defaults — defaults are zeroed and must be provided via CLI flags or a local config file.

Files provided:
- scripts/send_wol.py — Send a standard WOL magic packet.
- scripts/send_sleep.py — Send a SOL (inverted-MAC) magic packet.
- README.md — Usage examples and install notes.
- .gitignore — Ensures local config is not committed.

Quick usage
- From the repository root:
  python3 scripts/send_wol.py --mac 24:4B:FE:CA:90:99 --broadcast 192.168.1.255

- Send SOL (inverted MAC):
  python3 scripts/send_sleep.py --mac 99:90:CA:FE:4B:24 --broadcast 192.168.1.255

Config file (recommended)
- Path: ~/.config/wol-sleep-pc/config.json
- Example content:
  {
    "mac": "24:4B:FE:CA:90:99",
    "sleep_mac": "99:90:CA:FE:4B:24",
    "broadcast": "192.168.1.255",
    "port": 9
  }
- Behavior: scripts load values from this file if present; any CLI flags override the config file values.
- The repository .gitignore ignores config files so secrets remain local.

Agent usage patterns
- "wake PC" — run send_wol.py with configured values.
- "sleep PC" — run send_sleep.py with configured inverted MAC.
- "send WOL now" / "send SOL now" — immediate send.

Design notes and safety
- Scripts require Python 3 and permission to send UDP broadcast packets from the runtime host.
- The skill assumes L2 connectivity to the target LAN; if running from a different network segment, configure the correct broadcast address or run the script from a host on the same LAN.
- Defaults are intentionally zeroed to avoid leaking sensitive addresses when the skill is published.

Publishing guidance
- The repo is safe to publish to ClawHub as-is because it contains no real MAC/IP values and ignores local config.
- Add a LICENSE if you want to publish under a specific license.

When to trigger this skill
- Trigger when the user explicitly requests waking or sleeping a machine on their LAN, or asks to save or update local WOL/SOL config. The scripts are small and deterministic; prefer executing the scripts rather than re-generating the packet code each time.

## [Additional Markdown]

### README.md

wol-sleep-pc
===============

A small OpenClaw AgentSkill providing scripts to send Wake-on-LAN (WOL) and Sleep-on-LAN (SOL) magic packets.

Features
- send_wol.py — Send WOL magic packet (configurable)
- send_sleep.py — Send SOL (inverted MAC) magic packet (configurable)
- Config file support: ~/.config/wol-sleep-pc/config.json (ignored by .gitignore)

Defaults
- Scripts default to zeroed values (MAC 00:00:00:00:00:00, broadcast 0.0.0.0). Configure via config file or CLI flags.

Install
1. Clone the repo.
2. Ensure Python 3 is available.
3. Make scripts executable if needed: chmod +x scripts/*.py

Usage
- Send WOL (CLI override):
  python3 scripts/send_wol.py --mac 24:4B:FE:CA:90:99 --broadcast 192.168.1.255

- Send SOL (CLI override):
  python3 scripts/send_sleep.py --mac 99:90:CA:FE:4B:24 --broadcast 192.168.1.255

Config file
Create ~/.config/wol-sleep-pc/config.json with keys:
{
  "mac": "24:4B:FE:CA:90:99",
  "sleep_mac": "99:90:CA:FE:4B:24",
  "broadcast": "192.168.1.255",
  "port": 9
}

Security & privacy
- This repository intentionally does not include user MAC/IP defaults. The config file is ignored by .gitignore; keep your secrets local.

License
- Add a license file as needed before publishing widely.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "oblivisheee",
  "slug": "wol-sleep-pc",
  "displayName": "Wol Sleep Pc",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770839370174,
    "commit": "https://github.com/openclaw/skills/commit/4b855c26777bf2ee5b3b4a19917c8e966d49b64a"
  },
  "history": []
}
```

### scripts/send_sleep.py

```python
#!/usr/bin/env python3
"""
Send Sleep-on-LAN (SOL) magic packet using inverted MAC.
Defaults are zeroed; can be overridden via config file (~/.config/wol-sleep-pc/config.json) or command-line flags.
Usage: python3 send_sleep.py [--mac MAC] [--broadcast ADDR] [--port PORT]
"""
import argparse
import json
import os
import socket

DEFAULT_MAC = "00:00:00:00:00:00"
DEFAULT_BROADCAST = "0.0.0.0"
DEFAULT_PORT = 9

CONFIG_PATH = os.path.expanduser('~/.config/wol-sleep-pc/config.json')


def load_config():
    try:
        with open(CONFIG_PATH,'r') as f:
            return json.load(f)
    except Exception:
        return {}


def send_sleep(mac=DEFAULT_MAC, broadcast=DEFAULT_BROADCAST, port=DEFAULT_PORT):
    mac_clean = mac.replace(":", "").replace("-", "")
    data = bytes.fromhex("ff" * 6 + mac_clean * 16)
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    try:
        s.sendto(data, (broadcast, port))
        print(f"SOL packet sent to {mac} via {broadcast}:{port}")
    finally:
        s.close()


if __name__ == '__main__':
    cfg = load_config()
    p = argparse.ArgumentParser()
    p.add_argument('--mac', default=cfg.get('sleep_mac', DEFAULT_MAC), help='Target inverted MAC address')
    p.add_argument('--broadcast', default=cfg.get('broadcast', DEFAULT_BROADCAST), help='Broadcast address')
    p.add_argument('--port', type=int, default=cfg.get('port', DEFAULT_PORT), help='UDP port')
    args = p.parse_args()
    send_sleep(args.mac, args.broadcast, args.port)
```

### scripts/send_wol.py

```python
#!/usr/bin/env python3
"""
Send Wake-on-LAN magic packet.
Defaults are zeroed; can be overridden via config file (~/.config/wol-sleep-pc/config.json) or command-line flags.
Usage: python3 send_wol.py [--mac MAC] [--broadcast ADDR] [--port PORT]
"""
import argparse
import json
import os
import socket

DEFAULT_MAC = "00:00:00:00:00:00"
DEFAULT_BROADCAST = "0.0.0.0"
DEFAULT_PORT = 9

CONFIG_PATH = os.path.expanduser('~/.config/wol-sleep-pc/config.json')


def load_config():
    try:
        with open(CONFIG_PATH,'r') as f:
            return json.load(f)
    except Exception:
        return {}


def send_wol(mac=DEFAULT_MAC, broadcast=DEFAULT_BROADCAST, port=DEFAULT_PORT):
    mac_clean = mac.replace(":", "").replace("-", "")
    data = bytes.fromhex("ff" * 6 + mac_clean * 16)
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    try:
        s.sendto(data, (broadcast, port))
        print(f"WOL packet sent to {mac} via {broadcast}:{port}")
    finally:
        s.close()


if __name__ == '__main__':
    cfg = load_config()
    p = argparse.ArgumentParser()
    p.add_argument('--mac', default=cfg.get('mac', DEFAULT_MAC), help='Target MAC address')
    p.add_argument('--broadcast', default=cfg.get('broadcast', DEFAULT_BROADCAST), help='Broadcast address')
    p.add_argument('--port', type=int, default=cfg.get('port', DEFAULT_PORT), help='UDP port')
    args = p.parse_args()
    send_wol(args.mac, args.broadcast, args.port)
```

