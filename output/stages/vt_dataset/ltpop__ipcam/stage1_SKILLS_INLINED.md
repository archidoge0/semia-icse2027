---
name: ipcam
title: "IP Camera - RTSP & ONVIF Control"
description: "ONVIF PTZ control + RTSP capture + camera discovery. Works with any ONVIF Profile S/T camera. Tested with TP-Link, Hikvision, Dahua, Reolink, Amcrest, Axis."
metadata:
  openclaw:
    emoji: "📹"
    version: "1.0.0"
    author: "tao"
    requires:
      bins: ["ffmpeg", "python3", "jq"]
      pip: ["onvif-zeep"]
    install:
      - id: "auto"
        kind: "script"
        label: "Run install.sh"
        instructions: "bash install.sh"
---

# IP Camera Skill

Control IP cameras via **RTSP** (snapshots, recording) and **ONVIF** (PTZ, presets, discovery).

Tested with TP-Link Tapo/Vigi. Works with Hikvision, Dahua, Reolink, Amcrest, Axis, and other ONVIF Profile S/T cameras.

## Setup

```bash
bash skills/ipcam/install.sh
```

Then either discover cameras automatically or configure manually:

```bash
# Auto-discover and add
ptz.py discover --add

# Or edit config
nano ~/.config/ipcam/config.json
```

### Config Format

```json
{
  "default": "front-door",
  "cameras": {
    "front-door": {
      "ip": "192.168.1.100",
      "username": "admin",
      "password": "secret",
      "rtsp_port": 554,
      "onvif_port": 2020,
      "rtsp_main_path": "stream1",
      "rtsp_sub_path": "stream2"
    }
  }
}
```

- `onvif_port`: 2020 (TP-Link), 80 (Hikvision/Dahua), 8000, 8080
- `rtsp_main_path` / `rtsp_sub_path`: auto-detect with `ptz.py stream-uri --save`
- Env overrides: `CAM_IP`, `CAM_USER`, `CAM_PASS`, `CAM_RTSP_PORT`, `CAM_ONVIF_PORT`

## Usage

### RTSP (`camera.sh`)

```bash
camera.sh snapshot                         # capture frame
camera.sh --cam cam2 snapshot /tmp/cam.jpg # specific camera
camera.sh record 15                        # record 15s clip
camera.sh stream-url sub                   # print sub-stream URL
camera.sh info                             # test connectivity
camera.sh list-cameras                     # list configured cameras
```

### PTZ (`ptz.py`)

```bash
ptz.py status                     # current position
ptz.py move left                  # pan left (speed 0.5, 0.5s)
ptz.py move zoomin 0.8 1.0        # zoom in, speed 0.8, 1s
ptz.py goto 0.5 -0.2 0.0          # absolute pan/tilt/zoom
ptz.py home                       # home position
ptz.py stop                       # stop movement
ptz.py preset list                # list presets
ptz.py preset goto 1              # go to preset 1
ptz.py preset set 2 "Door"        # save current pos as preset
```

### Discovery & Stream URI

```bash
ptz.py discover                   # scan network for ONVIF cameras
ptz.py discover --add             # scan and add to config
ptz.py stream-uri                 # query RTSP paths from ONVIF
ptz.py stream-uri --save          # save paths to config
```

Multi-camera: use `--cam <name>` with any command.

### Directions

`left`, `right`, `up`, `down`, `zoomin`, `zoomout`, `upleft`, `upright`, `downleft`, `downright`

## Troubleshooting

- **RTSP fails**: Check IP/port/firewall. Use `ptz.py stream-uri` to verify paths. Camera may limit concurrent RTSP connections (try closing other viewers).
- **ONVIF fails**: Verify ONVIF port and that ONVIF is enabled in camera web UI. Try common ports: 2020, 80, 8000, 8080.
- **No cameras found**: Ensure same subnet, ONVIF enabled, UDP multicast not blocked.
- **PTZ not working**: Not all cameras support PTZ. Check ONVIF Profile S support.
- **Auth error**: Check username/password. Special characters are URL-encoded automatically.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## 1.0.0

- ONVIF PTZ: move, goto, stop, home, presets
- RTSP: snapshot, recording, stream URL via ffmpeg
- Camera discovery: WS-Discovery multicast probe (no extra dependencies)
- Stream URI query: `ptz.py stream-uri [--save]` to auto-detect RTSP paths
- Multi-camera support with JSON config and `--cam` selector
- Configurable RTSP stream paths per camera
- RTSP connection timeout (`RTSP_TIMEOUT` env, default 10s)
- Safe password URL-encoding (handles special characters)
- ONVIF error handling with port suggestions
- Tested with TP-Link Tapo/Vigi devices
- Dependencies: ffmpeg, onvif-zeep

### README.md

# ipcam

ONVIF PTZ control + RTSP capture + camera discovery for IP cameras.

Works with any ONVIF Profile S/T camera. Tested with TP-Link Tapo/Vigi.

## Quick Start

```bash
bash skills/ipcam/install.sh       # install deps
ptz.py discover --add              # find & add cameras
camera.sh snapshot                 # take a snapshot
ptz.py move left                   # PTZ control
ptz.py stream-uri --save           # auto-detect RTSP paths
```

See [SKILL.md](SKILL.md) for full documentation.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ltpop",
  "slug": "ipcam",
  "displayName": "Ipcam",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771089269113,
    "commit": "https://github.com/openclaw/skills/commit/92bf0c84168d9e588a52517c213ff67bd332a5b5"
  },
  "history": []
}
```

### install.sh

```shell
#!/usr/bin/env bash
# IP Camera Skill Installer
# Installs ffmpeg + Python venv with onvif-zeep, creates config template.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CONFIG_DIR="$HOME/.config/ipcam"
CONFIG_FILE="$CONFIG_DIR/config.json"

echo "=== ipcam skill installer ==="
echo ""

# ── ffmpeg ────────────────────────────────────────────────────────────────────
echo "Checking ffmpeg..."
if command -v ffmpeg &>/dev/null; then
  echo "  ✓ ffmpeg found"
else
  echo "  Installing ffmpeg..."
  if command -v brew &>/dev/null; then
    brew install ffmpeg
  elif command -v apt-get &>/dev/null; then
    sudo apt-get install -y ffmpeg
  else
    echo "  ✗ Please install ffmpeg manually." >&2; exit 1
  fi
  echo "  ✓ ffmpeg installed"
fi

# ── Python venv ──────────────────────────────────────────────────────────────
VENV_DIR="$SCRIPT_DIR/.venv"
echo ""
echo "Setting up Python venv..."
if [[ ! -d "$VENV_DIR" ]]; then
  python3 -m venv "$VENV_DIR"
  echo "  ✓ Created: $VENV_DIR"
else
  echo "  ✓ Exists: $VENV_DIR"
fi
"$VENV_DIR/bin/pip" install --quiet onvif-zeep
echo "  ✓ onvif-zeep installed"

# ── Config ───────────────────────────────────────────────────────────────────
echo ""
echo "Checking config..."
if [[ -f "$CONFIG_FILE" ]]; then
  echo "  ✓ Config exists: $CONFIG_FILE"
  if jq -e 'has("cameras")' "$CONFIG_FILE" >/dev/null 2>&1; then
    jq -r '.cameras | to_entries[] | "    \(.key): \(.value.ip):\(.value.rtsp_port // 554)"' "$CONFIG_FILE"
  fi
else
  mkdir -p "$CONFIG_DIR"
  cat > "$CONFIG_FILE" <<'EOF'
{
  "default": "cam1",
  "cameras": {
    "cam1": {
      "ip": "192.168.1.100",
      "username": "admin",
      "password": "YOUR_PASSWORD",
      "rtsp_port": 554,
      "onvif_port": 2020
    }
  }
}
EOF
  echo "  ✓ Config created: $CONFIG_FILE"
  echo "  ⚠  Edit config to set your camera IP and password."
fi

# ── Permissions ──────────────────────────────────────────────────────────────
chmod +x "$SCRIPT_DIR/scripts/camera.sh" "$SCRIPT_DIR/scripts/ptz.py" 2>/dev/null || true

echo ""
echo "=== Done ==="
echo ""
echo "Quick start:"
echo "  ptz.py discover --add        # scan & add cameras"
echo "  camera.sh snapshot           # take a snapshot"
echo "  ptz.py status                # PTZ position"
echo "  ptz.py stream-uri --save     # auto-detect RTSP paths"
```

### scripts/camera.sh

```shell
#!/usr/bin/env bash
# IP Camera RTSP CLI
# Usage: camera.sh [--cam <name>] <command> [args...]
#
# Commands:
#   info                        - Test connectivity and show camera info
#   snapshot [output.jpg]       - Capture a single frame from RTSP stream
#   record [seconds] [out.mp4]  - Record video clip
#   stream-url [main|sub]       - Print RTSP stream URL
#   list-cameras                - List all configured cameras
#
# Works with any ONVIF/RTSP IP camera. Tested with TP-Link Tapo/Vigi.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

CONFIG_FILE="${IPCAM_CONFIG:-$HOME/.config/ipcam/config.json}"

# ── Parse --cam option ───────────────────────────────────────────────────────
CAM_NAME=""
if [[ "${1:-}" == "--cam" ]]; then
  CAM_NAME="${2:-}"
  if [[ -z "$CAM_NAME" ]]; then
    echo "Error: --cam requires a camera name" >&2
    exit 1
  fi
  shift 2
fi

# ── Load config ──────────────────────────────────────────────────────────────
if [[ -f "$CONFIG_FILE" ]]; then
  HAS_CAMERAS=$(jq -r 'has("cameras")' "$CONFIG_FILE")

  if [[ "$HAS_CAMERAS" == "true" ]]; then
    if [[ -z "$CAM_NAME" ]]; then
      CAM_NAME=$(jq -r '.default // empty' "$CONFIG_FILE")
      if [[ -z "$CAM_NAME" ]]; then
        CAM_NAME=$(jq -r '.cameras | keys[0] // empty' "$CONFIG_FILE")
      fi
    fi

    CAM_EXISTS=$(jq -r --arg name "$CAM_NAME" '.cameras | has($name)' "$CONFIG_FILE")
    if [[ "$CAM_EXISTS" != "true" ]]; then
      echo "Error: Camera '$CAM_NAME' not found in config" >&2
      echo "Available: $(jq -r '.cameras | keys | join(", ")' "$CONFIG_FILE")" >&2
      exit 1
    fi

    CAM_IP="${CAM_IP:-$(jq -r --arg name "$CAM_NAME" '.cameras[$name].ip // empty' "$CONFIG_FILE")}"
    CAM_USER="${CAM_USER:-$(jq -r --arg name "$CAM_NAME" '.cameras[$name].username // empty' "$CONFIG_FILE")}"
    CAM_PASS="${CAM_PASS:-$(jq -r --arg name "$CAM_NAME" '.cameras[$name].password // empty' "$CONFIG_FILE")}"
    CAM_RTSP_PORT="${CAM_RTSP_PORT:-$(jq -r --arg name "$CAM_NAME" '.cameras[$name].rtsp_port // 554' "$CONFIG_FILE")}"
    RTSP_MAIN_PATH="${RTSP_MAIN_PATH:-$(jq -r --arg name "$CAM_NAME" '.cameras[$name].rtsp_main_path // "stream1"' "$CONFIG_FILE")}"
    RTSP_SUB_PATH="${RTSP_SUB_PATH:-$(jq -r --arg name "$CAM_NAME" '.cameras[$name].rtsp_sub_path // "stream2"' "$CONFIG_FILE")}"
  else
    CAM_NAME="default"
    CAM_IP="${CAM_IP:-$(jq -r '.ip // empty' "$CONFIG_FILE")}"
    CAM_USER="${CAM_USER:-$(jq -r '.username // empty' "$CONFIG_FILE")}"
    CAM_PASS="${CAM_PASS:-$(jq -r '.password // empty' "$CONFIG_FILE")}"
    CAM_RTSP_PORT="${CAM_RTSP_PORT:-$(jq -r '.rtsp_port // 554' "$CONFIG_FILE")}"
    RTSP_MAIN_PATH="${RTSP_MAIN_PATH:-$(jq -r '.rtsp_main_path // "stream1"' "$CONFIG_FILE")}"
    RTSP_SUB_PATH="${RTSP_SUB_PATH:-$(jq -r '.rtsp_sub_path // "stream2"' "$CONFIG_FILE")}"
  fi
fi

: "${CAM_IP:?Set CAM_IP or configure $CONFIG_FILE}"
: "${CAM_USER:?Set CAM_USER or configure $CONFIG_FILE}"
: "${CAM_PASS:?Set CAM_PASS or configure $CONFIG_FILE}"
: "${CAM_RTSP_PORT:=554}"
: "${RTSP_MAIN_PATH:=stream1}"
: "${RTSP_SUB_PATH:=stream2}"

# Output directory
OUTPUT_DIR="${CAM_OUTPUT_DIR:-${SKILL_DIR}/.tmp/snapshots}"
mkdir -p "$OUTPUT_DIR"

# ── Helpers ──────────────────────────────────────────────────────────────────
timestamp() { date '+%Y-%m-%d-%H%M%S'; }

rtsp_url() {
  local stream="${1:-main}"
  local stream_path="$RTSP_MAIN_PATH"
  [[ "$stream" == "sub" ]] && stream_path="$RTSP_SUB_PATH"

  # Safe URL-encode password via stdin (handles quotes, =, &, etc.)
  local encoded_pass
  encoded_pass=$(python3 -c "import sys,urllib.parse; print(urllib.parse.quote(sys.stdin.read().strip(),safe=''))" <<< "$CAM_PASS")

  echo "rtsp://${CAM_USER}:${encoded_pass}@${CAM_IP}:${CAM_RTSP_PORT}/${stream_path}"
}

check_ffmpeg() {
  if ! command -v ffmpeg &>/dev/null; then
    echo "Error: ffmpeg not found. Run install.sh first." >&2
    exit 1
  fi
}

# RTSP socket I/O timeout in microseconds (ffmpeg -timeout)
RTSP_TIMEOUT_US=$(( ${RTSP_TIMEOUT:-10} * 1000000 ))

# ── Commands ─────────────────────────────────────────────────────────────────
cmd="${1:-help}"
shift || true

case "$cmd" in

  list-cameras|list)
    if [[ ! -f "$CONFIG_FILE" ]]; then
      echo "No config file found: $CONFIG_FILE" >&2; exit 1
    fi
    if jq -e 'has("cameras")' "$CONFIG_FILE" >/dev/null 2>&1; then
      DEFAULT_CAM=$(jq -r '.default // "none"' "$CONFIG_FILE")
      echo "Configured cameras (default: $DEFAULT_CAM):"
      jq -r '.cameras | to_entries[] | "  \(.key): \(.value.ip):\(.value.rtsp_port // 554)"' "$CONFIG_FILE"
    else
      echo "Single camera (legacy config):"
      echo "  default: $(jq -r '.ip' "$CONFIG_FILE"):$(jq -r '.rtsp_port // 554' "$CONFIG_FILE")"
    fi
    ;;

  info)
    check_ffmpeg
    echo "Camera [$CAM_NAME]: ${CAM_IP}:${CAM_RTSP_PORT}"
    echo "User:   ${CAM_USER}"
    echo "Stream: main=${RTSP_MAIN_PATH} sub=${RTSP_SUB_PATH}"
    echo ""
    echo "Testing RTSP connection..."
    url="$(rtsp_url main)"
    output=$(ffmpeg -rtsp_transport tcp -timeout "$RTSP_TIMEOUT_US" \
      -i "$url" -t 1 -f null - 2>&1) || true
    if echo "$output" | grep -q "Stream #0"; then
      echo "✓ RTSP reachable"
      echo "$output" | grep "Stream #0" | sed 's/^/  /'
    else
      echo "✗ Cannot reach RTSP main stream"
      echo "  URL: rtsp://${CAM_USER}:***@${CAM_IP}:${CAM_RTSP_PORT}/${RTSP_MAIN_PATH}"
      echo "  Tip: Try 'ptz.py stream-uri' to auto-detect paths."
      echo "  Tip: Camera may limit concurrent RTSP connections."
    fi
    ;;

  snapshot|snap)
    check_ffmpeg
    output="${1:-$OUTPUT_DIR/${CAM_NAME}-$(timestamp).jpg}"
    url="$(rtsp_url main)"
    echo "[$CAM_NAME] Capturing snapshot -> $output"
    if ffmpeg -y -rtsp_transport tcp -timeout "$RTSP_TIMEOUT_US" \
      -i "$url" -frames:v 1 -q:v 2 \
      "$output" 2>/dev/null && [[ -f "$output" ]]; then
      echo "✓ Saved: $output ($(du -h "$output" | cut -f1))"
    else
      echo "✗ Failed to capture snapshot" >&2
      echo "  Tip: Check RTSP connectivity with 'camera.sh info'" >&2
      exit 1
    fi
    ;;

  record|rec)
    check_ffmpeg
    duration="${1:-10}"
    shift || true
    output="${1:-$OUTPUT_DIR/${CAM_NAME}-rec-$(timestamp).mp4}"
    url="$(rtsp_url main)"
    echo "[$CAM_NAME] Recording ${duration}s -> $output"
    if ffmpeg -y -rtsp_transport tcp -timeout "$RTSP_TIMEOUT_US" \
      -i "$url" -t "$duration" -c copy \
      "$output" 2>/dev/null && [[ -f "$output" ]]; then
      echo "✓ Saved: $output ($(du -h "$output" | cut -f1))"
    else
      echo "✗ Failed to record" >&2
      echo "  Tip: Check RTSP connectivity with 'camera.sh info'" >&2
      exit 1
    fi
    ;;

  stream-url|url)
    rtsp_url "${1:-main}"
    ;;

  help|--help|-h)
    cat <<'HELP'
IP Camera RTSP CLI

Usage: camera.sh [--cam <name>] <command> [args...]

Commands:
  info                         Test RTSP connectivity
  snapshot [output.jpg]        Capture a single frame
  record [seconds] [out.mp4]   Record video clip (default: 10s)
  stream-url [main|sub]        Print RTSP stream URL
  list-cameras                 List configured cameras

Options:
  --cam <name>    Select camera (default: from config)

Config: ~/.config/ipcam/config.json
Env:    CAM_IP, CAM_USER, CAM_PASS, CAM_RTSP_PORT, RTSP_TIMEOUT (seconds)

Examples:
  camera.sh snapshot
  camera.sh --cam cam2 snapshot /tmp/cam.jpg
  camera.sh record 30
  camera.sh stream-url sub
HELP
    ;;

  *)
    echo "Unknown command: $cmd (try 'camera.sh help')" >&2
    exit 1
    ;;
esac
```

### scripts/ptz.py

```python
#!/usr/bin/env python3
"""IP Camera ONVIF PTZ Control & Discovery.

Usage: ptz.py [--cam <name>] <command> [args...]

Run 'ptz.py --help' for full command list.
Auto-activates the skill venv if present.
"""

import sys
import os
import json
import argparse
from pathlib import Path

# ── Auto-activate venv if not already active ─────────────────────────────────
SKILL_DIR = Path(__file__).resolve().parent.parent
VENV_DIR = SKILL_DIR / ".venv"
VENV_PYTHON = VENV_DIR / "bin" / "python"

if VENV_PYTHON.exists() and not sys.prefix.startswith(str(VENV_DIR)):
    os.execv(str(VENV_PYTHON), [str(VENV_PYTHON)] + sys.argv)

# ── Config Loading ───────────────────────────────────────────────────────────

DEFAULT_CONFIG = Path.home() / ".config" / "ipcam" / "config.json"

COMMON_ONVIF_PORTS = [2020, 80, 8000, 8080, 8899]


def load_config(cam_name=None):
    """Load camera config from file or environment variables."""
    config_path = Path(os.environ.get("IPCAM_CONFIG", str(DEFAULT_CONFIG)))
    config = {}
    if config_path.exists():
        with open(config_path) as f:
            config = json.load(f)

    # Multi-camera format: { "default": "cam1", "cameras": { ... } }
    if "cameras" in config:
        if not cam_name:
            cam_name = config.get("default", "")
            if not cam_name:
                cam_name = next(iter(config["cameras"]), "")
        if cam_name not in config["cameras"]:
            available = ", ".join(config["cameras"].keys())
            print(
                f"Error: Camera '{cam_name}' not found. Available: {available}",
                file=sys.stderr,
            )
            sys.exit(1)
        cam_cfg = config["cameras"][cam_name]
    else:
        # Legacy flat format (backward compatible)
        cam_name = cam_name or "default"
        cam_cfg = config

    return {
        "name": cam_name,
        "ip": os.environ.get("CAM_IP", cam_cfg.get("ip", "")),
        "username": os.environ.get("CAM_USER", cam_cfg.get("username", "admin")),
        "password": os.environ.get("CAM_PASS", cam_cfg.get("password", "")),
        "onvif_port": int(
            os.environ.get("CAM_ONVIF_PORT", cam_cfg.get("onvif_port", 2020))
        ),
    }


def list_cameras():
    """List all configured cameras."""
    config_path = Path(os.environ.get("IPCAM_CONFIG", str(DEFAULT_CONFIG)))
    if not config_path.exists():
        print(f"No config file found: {config_path}", file=sys.stderr)
        sys.exit(1)
    with open(config_path) as f:
        config = json.load(f)
    if "cameras" in config:
        default = config.get("default", "none")
        print(f"Configured cameras (default: {default}):")
        for name, cam in config["cameras"].items():
            marker = " *" if name == default else ""
            print(
                f"  {name}: {cam.get('ip', '?')}:{cam.get('onvif_port', 2020)}{marker}"
            )
    else:
        print("Single camera (legacy config):")
        print(
            f"  default: {config.get('ip', '?')}:{config.get('onvif_port', 2020)}"
        )


# ── ONVIF Camera Connection ─────────────────────────────────────────────────


def connect_camera(cfg):
    """Connect to camera via ONVIF and return (camera, ptz_service, media_service, profile)."""
    try:
        from onvif import ONVIFCamera
    except ImportError:
        print("Error: python-onvif-zeep not installed.", file=sys.stderr)
        print("Run: pip3 install onvif-zeep", file=sys.stderr)
        sys.exit(1)

    if not cfg["ip"]:
        print("Error: Camera IP not configured.", file=sys.stderr)
        print(f"Set CAM_IP or configure {DEFAULT_CONFIG}", file=sys.stderr)
        sys.exit(1)

    ip = cfg["ip"]
    port = cfg["onvif_port"]
    print(f"Connecting to {ip}:{port}...", file=sys.stderr)

    try:
        cam = ONVIFCamera(ip, port, cfg["username"], cfg["password"])
    except Exception as e:
        print(f"✗ ONVIF connection failed: {e}", file=sys.stderr)
        other_ports = [p for p in COMMON_ONVIF_PORTS if p != port]
        print(
            f"  Tried port {port}. Common ONVIF ports: {', '.join(map(str, other_ports))}",
            file=sys.stderr,
        )
        print(
            "  Tip: Check that ONVIF is enabled in your camera's web interface.",
            file=sys.stderr,
        )
        sys.exit(1)

    try:
        media_service = cam.create_media_service()
        ptz_service = cam.create_ptz_service()
    except Exception as e:
        print(f"✗ Failed to create ONVIF services: {e}", file=sys.stderr)
        print(
            "  The camera may not support PTZ or the credentials may be wrong.",
            file=sys.stderr,
        )
        sys.exit(1)

    try:
        profiles = media_service.GetProfiles()
    except Exception as e:
        print(f"✗ Failed to get media profiles: {e}", file=sys.stderr)
        sys.exit(1)

    if not profiles:
        print("Error: No media profiles found on camera.", file=sys.stderr)
        sys.exit(1)
    profile = profiles[0]

    return cam, ptz_service, media_service, profile


# ── ONVIF WS-Discovery (raw socket) ─────────────────────────────────────────

WS_DISCOVERY_MULTICAST = ("239.255.255.250", 3702)
WS_DISCOVERY_PROBE_TEMPLATE = (
    '<?xml version="1.0" encoding="utf-8"?>'
    '<soap:Envelope xmlns:soap="http://www.w3.org/2003/05/soap-envelope"'
    ' xmlns:wsa="http://schemas.xmlsoap.org/ws/2004/08/addressing"'
    ' xmlns:wsd="http://schemas.xmlsoap.org/ws/2005/04/discovery"'
    ' xmlns:dn="http://www.onvif.org/ver10/network/wsdl">'
    "<soap:Header>"
    "<wsa:Action>http://schemas.xmlsoap.org/ws/2005/04/discovery/Probe</wsa:Action>"
    "<wsa:MessageID>urn:uuid:{msg_id}</wsa:MessageID>"
    "<wsa:To>urn:schemas-xmlsoap-org:ws:2005:04:discovery</wsa:To>"
    "</soap:Header>"
    "<soap:Body>"
    "<wsd:Probe>"
    "<wsd:Types>dn:NetworkVideoTransmitter</wsd:Types>"
    "</wsd:Probe>"
    "</soap:Body>"
    "</soap:Envelope>"
)


def _ws_discovery_probe(timeout=3, probes=3):
    """Send WS-Discovery Probes via raw UDP multicast; return list of (addr, xml_bytes).

    Sends multiple probes on the same socket to catch slow responders.
    Each probe uses a fresh MessageID. Responses are deduplicated by source IP.
    """
    import socket
    import time
    import uuid

    seen_ips = set()
    all_responses = []

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, 2)
    sock.settimeout(1.0)  # short recv timeout for polling

    try:
        for i in range(probes):
            msg_id = str(uuid.uuid4())
            probe = WS_DISCOVERY_PROBE_TEMPLATE.format(msg_id=msg_id)
            sock.sendto(probe.encode("utf-8"), WS_DISCOVERY_MULTICAST)

            # Collect responses until timeout
            deadline = time.time() + timeout
            while time.time() < deadline:
                try:
                    data, addr = sock.recvfrom(65535)
                    if addr[0] not in seen_ips:
                        seen_ips.add(addr[0])
                        all_responses.append((addr, data))
                except socket.timeout:
                    continue
    finally:
        sock.close()

    return all_responses


def _parse_discovery_response(xml_bytes):
    """Parse a WS-Discovery ProbeMatch response into camera info dict."""
    from xml.etree import ElementTree as ET
    from urllib.parse import urlparse, unquote

    text = xml_bytes.decode("utf-8", errors="replace")
    root = ET.fromstring(text)

    # Namespace-agnostic search for XAddrs and Scopes
    xaddrs_el = root.find(
        ".//{http://schemas.xmlsoap.org/ws/2005/04/discovery}XAddrs"
    )
    scopes_el = root.find(
        ".//{http://schemas.xmlsoap.org/ws/2005/04/discovery}Scopes"
    )

    xaddrs = (
        xaddrs_el.text.strip().split() if xaddrs_el is not None and xaddrs_el.text else []
    )
    scopes = (
        scopes_el.text.strip().split() if scopes_el is not None and scopes_el.text else []
    )

    # Extract name and hardware model from scopes
    name = ""
    hardware = ""
    for s in scopes:
        if "/name/" in s:
            name = unquote(s.rsplit("/name/", 1)[-1])
        elif "/hardware/" in s:
            hardware = unquote(s.rsplit("/hardware/", 1)[-1])

    # Extract ONVIF endpoint from first XAddr
    onvif_ip = ""
    onvif_port = 80
    if xaddrs:
        parsed = urlparse(xaddrs[0])
        onvif_ip = parsed.hostname or ""
        onvif_port = parsed.port or 80

    return {
        "ip": onvif_ip,
        "port": onvif_port,
        "manufacturer": name,
        "model": hardware,
        "xaddrs": " ".join(xaddrs),
    }


def cmd_discover(add_mode=False, cam_name=None, cam_user=None, cam_pass=None):
    """Discover ONVIF cameras on the local network using WS-Discovery."""
    print("Scanning for ONVIF cameras (this may take a few seconds)...")

    responses = _ws_discovery_probe(timeout=3, probes=3)

    cameras = []
    for addr, xml_bytes in responses:
        try:
            info = _parse_discovery_response(xml_bytes)
            if info["ip"]:
                cameras.append(info)
        except Exception as e:
            print(f"  Warning: Failed to parse response from {addr[0]}: {e}", file=sys.stderr)

    if not cameras:
        print("No ONVIF cameras found on the network.")
        print("  Tip: Ensure cameras are on the same subnet and ONVIF is enabled.")
        return

    print(f"\nDiscovered {len(cameras)} ONVIF camera(s):\n")
    for i, cam in enumerate(cameras, 1):
        label = cam["manufacturer"] or "Unknown"
        if cam["model"]:
            label += f" {cam['model']}"
        print(f"  [{i}] {cam['ip']}:{cam['port']}  ({label})")

    if not add_mode:
        print(
            "\nTo add a camera to config, run: ptz.py discover --add"
        )
        return

    # ── Add mode: write discovered cameras to config ─────────────────────
    config_path = Path(os.environ.get("IPCAM_CONFIG", str(DEFAULT_CONFIG)))
    config = {"cameras": {}}
    if config_path.exists():
        with open(config_path) as f:
            config = json.load(f)
        if "cameras" not in config:
            # Migrate legacy flat config
            config = {"cameras": {}, "default": ""}

    for i, cam in enumerate(cameras, 1):
        label = cam["manufacturer"] or "Unknown"
        if cam["model"]:
            label += f" {cam['model']}"
        print(f"\n--- Camera [{i}] {cam['ip']}:{cam['port']} ({label}) ---")

        # Check if IP already in config
        existing = [
            n
            for n, c in config.get("cameras", {}).items()
            if c.get("ip") == cam["ip"]
        ]
        if existing:
            print(f"  Already in config as: {', '.join(existing)}. Skipping.")
            continue

        if cam_name and len(cameras) == 1:
            name = cam_name
        else:
            # Generate suggestion
            suggestion = (
                cam["model"].lower().replace(" ", "-")
                if cam["model"]
                else f"cam{i}"
            )
            if sys.stdin.isatty() and not cam_name:
                name = input(f"  Camera name [{suggestion}]: ").strip() or suggestion
            else:
                name = cam_name or suggestion

        if cam_user is not None:
            username = cam_user
        elif sys.stdin.isatty():
            username = input("  Username [admin]: ").strip() or "admin"
        else:
            username = "admin"

        if cam_pass is not None:
            password = cam_pass
        elif sys.stdin.isatty():
            import getpass

            password = getpass.getpass("  Password: ")
        else:
            password = ""
            print("  Warning: No password provided (use --pass to set).")

        config["cameras"][name] = {
            "ip": cam["ip"],
            "username": username,
            "password": password,
            "rtsp_port": 554,
            "onvif_port": cam["port"],
        }
        print(f"  ✓ Added '{name}' ({cam['ip']}:{cam['port']})")

        # Set as default if first camera
        if not config.get("default"):
            config["default"] = name
            print(f"  ✓ Set as default camera")

    # Write config
    config_path.parent.mkdir(parents=True, exist_ok=True)
    with open(config_path, "w") as f:
        json.dump(config, f, indent=2)
    print(f"\n✓ Config saved: {config_path}")


# ── PTZ Commands ─────────────────────────────────────────────────────────────

DIRECTION_MAP = {
    "left": {"pan": -1, "tilt": 0, "zoom": 0},
    "right": {"pan": 1, "tilt": 0, "zoom": 0},
    "up": {"pan": 0, "tilt": 1, "zoom": 0},
    "down": {"pan": 0, "tilt": -1, "zoom": 0},
    "zoomin": {"pan": 0, "tilt": 0, "zoom": 1},
    "zoomout": {"pan": 0, "tilt": 0, "zoom": -1},
    "upleft": {"pan": -1, "tilt": 1, "zoom": 0},
    "upright": {"pan": 1, "tilt": 1, "zoom": 0},
    "downleft": {"pan": -1, "tilt": -1, "zoom": 0},
    "downright": {"pan": 1, "tilt": -1, "zoom": 0},
}


def cmd_status(ptz_service, profile):
    """Show current PTZ position."""
    status = ptz_service.GetStatus({"ProfileToken": profile.token})
    pos = status.Position
    print("PTZ Status:")
    if pos and pos.PanTilt:
        print(f"  Pan:  {pos.PanTilt.x:.4f}")
        print(f"  Tilt: {pos.PanTilt.y:.4f}")
    if pos and pos.Zoom:
        print(f"  Zoom: {pos.Zoom.x:.4f}")
    if status.MoveStatus:
        ms = status.MoveStatus
        pan_tilt_status = getattr(ms, "PanTilt", None)
        zoom_status = getattr(ms, "Zoom", None)
        if pan_tilt_status:
            print(f"  PanTilt Moving: {pan_tilt_status}")
        if zoom_status:
            print(f"  Zoom Moving: {zoom_status}")


def cmd_move(ptz_service, profile, direction, speed=0.5, duration=0.5):
    """Continuous move in a direction, then stop after duration."""
    import time

    d = DIRECTION_MAP.get(direction.lower())
    if not d:
        print(f"Error: Unknown direction '{direction}'", file=sys.stderr)
        print(f"Valid: {', '.join(DIRECTION_MAP.keys())}", file=sys.stderr)
        sys.exit(1)

    request = ptz_service.create_type("ContinuousMove")
    request.ProfileToken = profile.token
    request.Velocity = {
        "PanTilt": {"x": d["pan"] * speed, "y": d["tilt"] * speed},
        "Zoom": {"x": d["zoom"] * speed},
    }

    print(f"Moving {direction} (speed={speed}, duration={duration}s)...")
    ptz_service.ContinuousMove(request)
    time.sleep(duration)
    ptz_service.Stop({"ProfileToken": profile.token})
    print("✓ Move complete")


def cmd_goto(ptz_service, profile, pan, tilt, zoom=0.5):
    """Absolute move to pan/tilt/zoom coordinates."""
    request = ptz_service.create_type("AbsoluteMove")
    request.ProfileToken = profile.token
    request.Position = {
        "PanTilt": {"x": pan, "y": tilt},
        "Zoom": {"x": zoom},
    }
    request.Speed = {
        "PanTilt": {"x": 1.0, "y": 1.0},
        "Zoom": {"x": 1.0},
    }

    print(f"Moving to pan={pan}, tilt={tilt}, zoom={zoom}...")
    ptz_service.AbsoluteMove(request)
    print("✓ Move initiated")


def cmd_stop(ptz_service, profile):
    """Stop all PTZ movement."""
    ptz_service.Stop({"ProfileToken": profile.token})
    print("✓ PTZ stopped")


def cmd_home(ptz_service, profile):
    """Go to home position."""
    try:
        ptz_service.GotoHomePosition({"ProfileToken": profile.token})
        print("✓ Moving to home position")
    except Exception:
        print("Home position not set, moving to center (0, 0)...")
        cmd_goto(ptz_service, profile, 0.0, 0.0, 0.5)


def cmd_preset_list(ptz_service, profile):
    """List all saved presets."""
    presets = ptz_service.GetPresets({"ProfileToken": profile.token})
    if not presets:
        print("No presets found.")
        return
    print(f"Presets ({len(presets)}):")
    for p in presets:
        name = getattr(p, "Name", "unnamed")
        token = p.token
        pos_info = ""
        if hasattr(p, "PTZPosition") and p.PTZPosition:
            pp = p.PTZPosition
            if pp.PanTilt:
                pos_info = f" pan={pp.PanTilt.x:.2f} tilt={pp.PanTilt.y:.2f}"
            if pp.Zoom:
                pos_info += f" zoom={pp.Zoom.x:.2f}"
        print(f"  [{token}] {name}{pos_info}")


def cmd_preset_goto(ptz_service, profile, token):
    """Go to a preset position."""
    request = {
        "ProfileToken": profile.token,
        "PresetToken": str(token),
    }
    ptz_service.GotoPreset(request)
    print(f"✓ Moving to preset {token}")


def cmd_preset_set(ptz_service, profile, token, name=None):
    """Save current position as a preset."""
    request = {
        "ProfileToken": profile.token,
        "PresetToken": str(token),
    }
    if name:
        request["PresetName"] = name
    result = ptz_service.SetPreset(request)
    print(f"✓ Preset saved: token={result}")


def cmd_preset_remove(ptz_service, profile, token):
    """Remove a preset."""
    request = {
        "ProfileToken": profile.token,
        "PresetToken": str(token),
    }
    ptz_service.RemovePreset(request)
    print(f"✓ Preset {token} removed")


# ── Stream URI ───────────────────────────────────────────────────────────────


def cmd_stream_uri(media_service, cfg, save=False):
    """Query ONVIF for actual RTSP stream URIs and optionally save paths to config."""
    from urllib.parse import urlparse

    profiles = media_service.GetProfiles()
    if not profiles:
        print("No media profiles found.", file=sys.stderr)
        sys.exit(1)

    print(f"RTSP streams for [{cfg['name']}] ({cfg['ip']}):\n")

    uris = []
    for p in profiles:
        try:
            result = media_service.GetStreamUri(
                {
                    "StreamSetup": {
                        "Stream": "RTP-Unicast",
                        "Transport": {"Protocol": "RTSP"},
                    },
                    "ProfileToken": p.token,
                }
            )
            uri = result.Uri
            parsed = urlparse(uri)
            path = parsed.path.lstrip("/")

            # Try to get resolution from video encoder config
            resolution = ""
            vec = getattr(p, "VideoEncoderConfiguration", None)
            if vec and hasattr(vec, "Resolution") and vec.Resolution:
                resolution = f" ({vec.Resolution.Width}x{vec.Resolution.Height})"

            uris.append(
                {
                    "profile_name": p.Name,
                    "token": p.token,
                    "uri": uri,
                    "path": path,
                    "resolution": resolution,
                }
            )
            print(f"  {p.Name} (token={p.token}){resolution}")
            print(f"    URI:  {uri}")
            print(f"    Path: {path}")
            print()
        except Exception as e:
            print(f"  {p.Name}: Error - {e}", file=sys.stderr)

    if not uris:
        return

    # Save paths to config if requested
    if save and len(uris) >= 1:
        config_path = Path(os.environ.get("IPCAM_CONFIG", str(DEFAULT_CONFIG)))
        if not config_path.exists():
            print(f"Config file not found: {config_path}", file=sys.stderr)
            return

        with open(config_path) as f:
            config = json.load(f)

        cam_name = cfg["name"]
        if "cameras" in config and cam_name in config["cameras"]:
            cam_cfg = config["cameras"][cam_name]
            # First profile = main, second = sub (common convention)
            cam_cfg["rtsp_main_path"] = uris[0]["path"]
            if len(uris) >= 2:
                cam_cfg["rtsp_sub_path"] = uris[1]["path"]

            with open(config_path, "w") as f:
                json.dump(config, f, indent=2)

            print(f"✓ Saved to config [{cam_name}]:")
            print(f"    rtsp_main_path = {uris[0]['path']}")
            if len(uris) >= 2:
                print(f"    rtsp_sub_path  = {uris[1]['path']}")
        else:
            print(
                f"Camera '{cam_name}' not in multi-camera config, skipping save.",
                file=sys.stderr,
            )
    elif not save:
        print("Tip: Use --save to write paths to config:")
        print(f"  ptz.py --cam {cfg['name']} stream-uri --save")


# ── Main ─────────────────────────────────────────────────────────────────────


def main():
    parser = argparse.ArgumentParser(
        description="IP Camera ONVIF PTZ Control & Discovery",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  ptz.py status
  ptz.py --cam cam2 status
  ptz.py move left
  ptz.py move up 0.8
  ptz.py goto 0.5 -0.3 0.2
  ptz.py home
  ptz.py stop
  ptz.py preset list
  ptz.py preset goto 1
  ptz.py preset set 1 "door"
  ptz.py preset remove 1
  ptz.py stream-uri
  ptz.py --cam cam2 stream-uri --save
  ptz.py list-cameras
  ptz.py discover
  ptz.py discover --add
  ptz.py discover --add --name garage --user admin --pass secret

Works with ONVIF Profile S/T cameras. Tested with TP-Link Tapo/Vigi.
        """,
    )

    parser.add_argument(
        "--cam", default=None, help="Camera name from config (default: from config)"
    )
    parser.add_argument("command", help="Command to execute")
    parser.add_argument("args", nargs="*", help="Command arguments")

    # Discovery-specific options (parsed manually to avoid argparse conflicts)
    # --add, --name, --user, --pass are handled in discover command

    if len(sys.argv) < 2:
        parser.print_help()
        sys.exit(0)

    # Pre-parse commands that need special arg handling (bypass argparse)
    if "discover" in sys.argv:
        _handle_discover()
        return
    if "stream-uri" in sys.argv or "streamuri" in sys.argv:
        _handle_stream_uri()
        return

    args = parser.parse_args()

    # Handle list-cameras without connecting
    if args.command.lower() in ("list-cameras", "list"):
        list_cameras()
        return

    cfg = load_config(args.cam)
    cam, ptz_service, media_service, profile = connect_camera(cfg)

    cmd = args.command.lower()
    cmd_args = args.args

    if cmd == "status":
        cmd_status(ptz_service, profile)

    elif cmd == "move":
        if not cmd_args:
            print(
                "Usage: ptz.py move <direction> [speed] [duration]", file=sys.stderr
            )
            print(f"Directions: {', '.join(DIRECTION_MAP.keys())}", file=sys.stderr)
            sys.exit(1)
        direction = cmd_args[0]
        speed = float(cmd_args[1]) if len(cmd_args) > 1 else 0.5
        duration = float(cmd_args[2]) if len(cmd_args) > 2 else 0.5
        cmd_move(ptz_service, profile, direction, speed, duration)

    elif cmd == "goto":
        if len(cmd_args) < 2:
            print("Usage: ptz.py goto <pan> <tilt> [zoom]", file=sys.stderr)
            sys.exit(1)
        pan = float(cmd_args[0])
        tilt = float(cmd_args[1])
        zoom = float(cmd_args[2]) if len(cmd_args) > 2 else 0.5
        cmd_goto(ptz_service, profile, pan, tilt, zoom)

    elif cmd == "stop":
        cmd_stop(ptz_service, profile)

    elif cmd == "home":
        cmd_home(ptz_service, profile)

    elif cmd == "preset":
        if not cmd_args:
            print(
                "Usage: ptz.py preset <list|goto|set|remove> [args]", file=sys.stderr
            )
            sys.exit(1)
        sub = cmd_args[0].lower()
        if sub == "list":
            cmd_preset_list(ptz_service, profile)
        elif sub == "goto":
            if len(cmd_args) < 2:
                print("Usage: ptz.py preset goto <token>", file=sys.stderr)
                sys.exit(1)
            cmd_preset_goto(ptz_service, profile, cmd_args[1])
        elif sub == "set":
            if len(cmd_args) < 2:
                print("Usage: ptz.py preset set <token> [name]", file=sys.stderr)
                sys.exit(1)
            name = cmd_args[2] if len(cmd_args) > 2 else None
            cmd_preset_set(ptz_service, profile, cmd_args[1], name)
        elif sub == "remove":
            if len(cmd_args) < 2:
                print("Usage: ptz.py preset remove <token>", file=sys.stderr)
                sys.exit(1)
            cmd_preset_remove(ptz_service, profile, cmd_args[1])
        else:
            print(f"Unknown preset subcommand: {sub}", file=sys.stderr)
            sys.exit(1)

    else:
        print(f"Unknown command: {cmd}", file=sys.stderr)
        parser.print_help()
        sys.exit(1)


def _handle_stream_uri():
    """Parse stream-uri arguments and query ONVIF for RTSP URIs."""
    save = "--save" in sys.argv
    cam_name = None
    for i, arg in enumerate(sys.argv):
        if arg == "--cam" and i + 1 < len(sys.argv):
            cam_name = sys.argv[i + 1]
    cfg = load_config(cam_name)
    _, _, media_service, _ = connect_camera(cfg)
    cmd_stream_uri(media_service, cfg, save=save)


def _handle_discover():
    """Parse discover-specific arguments and run discovery."""
    add_mode = "--add" in sys.argv
    cam_name = None
    cam_user = None
    cam_pass = None

    args = sys.argv[:]
    for i, arg in enumerate(args):
        if arg == "--name" and i + 1 < len(args):
            cam_name = args[i + 1]
        elif arg == "--user" and i + 1 < len(args):
            cam_user = args[i + 1]
        elif arg == "--pass" and i + 1 < len(args):
            cam_pass = args[i + 1]

    cmd_discover(
        add_mode=add_mode,
        cam_name=cam_name,
        cam_user=cam_user,
        cam_pass=cam_pass,
    )


if __name__ == "__main__":
    main()
```

