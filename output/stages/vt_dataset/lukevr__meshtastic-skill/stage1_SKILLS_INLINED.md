---
name: meshtastic
description: Send and receive messages via Meshtastic LoRa mesh network. Use for off-grid messaging, mesh network status, reading recent mesh messages, or sending texts via LoRa radio.
---

# Meshtastic Skill

Control a Meshtastic node via USB for off-grid LoRa mesh communication.

## Prerequisites

- Meshtastic-compatible hardware (RAK4631, T-Beam, Heltec, LilyGo, etc.)
- USB connection to host machine
- Python 3.9+ with `meshtastic` and `paho-mqtt` packages
- See `references/SETUP.md` for full installation guide

## Configuration

Edit `CONFIG.md` with your node details, MQTT settings, and alert destinations.

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    MQTT Bridge                               │
├─────────────────────────────────────────────────────────────┤
│  RECEIVE: mqtt.meshtastic.org (global JSON traffic)         │
│  PUBLISH: optional map broker (protobuf)                    │
│  SOCKET:  localhost:7331 (commands: send, status, toggle)   │
├─────────────────────────────────────────────────────────────┤
│  Files:                                                      │
│  • /tmp/mesh_messages.txt - received messages log           │
│  • /tmp/mesh_nodes.json   - cached node positions           │
└─────────────────────────────────────────────────────────────┘

┌─────────────┐     USB      ┌─────────────┐
│  LoRa Node  │◄────────────►│ Bridge.py   │
│  (Radio)    │              │  - Serial   │
└─────────────┘              │  - Socket   │
                             │  - MQTT     │
                             └──────┬──────┘
                                    │
           ┌────────────────────────┼────────────────────────┐
           │                        │                        │
           ▼                        ▼                        ▼
    localhost:7331           /tmp/mesh_*            MQTT Broker
    (send commands)          (message logs)         (mesh traffic)
```

## Quick Reference

### Send Messages

```bash
# Via socket (preferred - works while bridge running)
echo '{"cmd":"send","text":"Hello mesh!"}' | nc -w 2 127.0.0.1 7331

# Direct message to specific node
echo '{"cmd":"send","text":"Hey!","to":"!abcd1234"}' | nc -w 2 127.0.0.1 7331

# Check status
echo '{"cmd":"status"}' | nc -w 2 127.0.0.1 7331

# List RF nodes (seen via radio)
echo '{"cmd":"nodes"}' | nc -w 2 127.0.0.1 7331
```

### Map Visibility (if configured)

```bash
# Toggle map publishing on/off
echo '{"cmd":"map"}' | nc -w 2 127.0.0.1 7331

# Explicitly enable/disable
echo '{"cmd":"map","enable":true}' | nc -w 2 127.0.0.1 7331
echo '{"cmd":"map","enable":false}' | nc -w 2 127.0.0.1 7331

# Force immediate position report
echo '{"cmd":"map_now"}' | nc -w 2 127.0.0.1 7331
```

### Read Messages

```bash
# Recent messages (last 20)
tail -20 /tmp/mesh_messages.txt

# Filter common noise
tail -50 /tmp/mesh_messages.txt | grep -v -E "(Hello!|hey|mqtt-test)"
```

### Message Log Format

```
TIMESTAMP|CHANNEL|SENDER|DISTANCE|TEXT
2026-02-02T12:43:59|LongFast|!433bf114|1572km|Moin moin!
```

## Bridge Service

```bash
# Status
sudo systemctl status meshtastic-bridge

# Restart
sudo systemctl restart meshtastic-bridge

# View logs
sudo journalctl -u meshtastic-bridge -f

# Stop (needed for direct CLI access)
sudo systemctl stop meshtastic-bridge
```

## Monitoring & Alerts

### Option 1: Cron Job (Recommended)

```javascript
cron.add({
  name: "mesh-monitor",
  schedule: { kind: "every", everyMs: 300000 },  // 5 min
  sessionTarget: "isolated",
  payload: {
    kind: "agentTurn",
    message: "Check /tmp/mesh_messages.txt for new messages. Filter out noise (test messages, 'Hello!', 'hey'). Alert me of interesting ones with translations if non-English.",
    timeoutSeconds: 60,
    deliver: true,
    channel: "telegram"  // or your channel
  }
})
```

### Option 2: Digest Summary

```javascript
cron.add({
  name: "mesh-digest",
  schedule: { kind: "cron", expr: "0 8,14,20 * * *", tz: "Europe/Madrid" },
  sessionTarget: "isolated",
  payload: {
    kind: "agentTurn",
    message: "Read /tmp/mesh_messages.txt. Create a digest of interesting messages from the last 6 hours. Translate non-English, guess country from distance. Post summary.",
    timeoutSeconds: 120,
    deliver: true,
    channel: "telegram"
  }
})
```

### Option 3: Spawned Monitor Agent

```javascript
sessions_spawn({
  task: "Monitor /tmp/mesh_messages.txt every 30 seconds. Alert me for interesting messages (not noise). Run for 1 hour.",
  label: "mesh-monitor",
  runTimeoutSeconds: 3600
})
```

## Distance Reference

Approximate distances for country guessing (adjust for your location):

| Distance | Typical Regions |
|----------|-----------------|
| <500km | Neighboring countries/regions |
| 500-1000km | Medium range |
| 1000-1500km | Long range |
| 1500-2000km | Very long range (likely MQTT relay) |
| >2000km | MQTT-bridged traffic |

## Privacy Notes

- Map reports can use fuzzy positioning (~2km precision)
- Position publishing can be toggled off entirely
- Local RF messages are logged but not shared externally by default
- Never broadcast precise location in messages

## Supported Hardware

| Device | Notes |
|--------|-------|
| RAK4631 | Recommended, reliable USB |
| T-Beam | Popular, has GPS |
| Heltec V3 | Budget option |
| LilyGo T-Echo | E-paper display |

See `references/SETUP.md` for hardware-specific setup.

## Regional Frequencies

| Region | Frequency | Topic Root |
|--------|-----------|------------|
| Europe | 868 MHz | `msh/EU_868/2/json` |
| Americas | 915 MHz | `msh/US/2/json` |
| Australia/NZ | 915 MHz | `msh/ANZ/2/json` |

## Files

```
~/.openclaw/skills/meshtastic/
├── SKILL.md           # This file
├── CONFIG.md          # Your configuration
├── scripts/
│   └── mesh.py        # CLI wrapper
└── references/
    └── SETUP.md       # Installation guide
```

## Troubleshooting

**"Resource temporarily unavailable"**
- Only one process can use serial port at a time
- Stop bridge before direct CLI: `sudo systemctl stop meshtastic-bridge`

**No messages appearing**
- Check MQTT subscription topic matches your region
- Verify firewall allows outbound port 1883
- Check `journalctl -u meshtastic-bridge` for errors

**Can't send messages**
- Ensure bridge is running (socket server)
- Check serial port path in config
- Try: `echo '{"cmd":"status"}' | nc -w 2 127.0.0.1 7331`

**Considering BLE instead of USB?**
- Don't. USB is far more reliable on Linux.
- BLE on Linux (BlueZ/bleak) has notification bugs, pairing inconsistencies, and random disconnects.
- See `references/SETUP.md` for detailed findings.

## Further Reading

- [Meshtastic Docs](https://meshtastic.org/docs/)
- [MQTT Integration](https://meshtastic.org/docs/configuration/module/mqtt/)
- [Hardware Options](https://meshtastic.org/docs/hardware/)

## [Additional Markdown]

### CONFIG.md

# Meshtastic Skill Configuration

Edit these values for your setup. The skill reads this file for personalization.

## Node Identity

```yaml
node_name: "YourNode"
node_short: "YN"
node_id: "!abcd1234"
```

## Hardware

```yaml
serial_port: "/dev/ttyACM0"
hardware: "RAK4631"  # RAK4631, T-Beam, Heltec, LilyGo, etc.
region: "EU_868"     # EU_868, US_915, ANZ_915, etc.
modem: "LONG_FAST"   # LONG_FAST, MEDIUM_SLOW, SHORT_FAST, etc.
```

## MQTT Bridge

```yaml
# Receive global mesh traffic
mqtt_receive:
  broker: "mqtt.meshtastic.org"
  port: 1883
  user: "meshdev"
  pass: "large4cats"
  topic: "msh/EU_868/2/json/#"

# Publish to map (optional)
mqtt_publish:
  enabled: false
  broker: "mqtt.meshtastic.es"
  port: 1883
  user: ""
  pass: ""
  topic: "msh/EU_868/2/e/"
```

## Socket Server

```yaml
socket_host: "127.0.0.1"
socket_port: 7331
```

## Alert Destinations (optional)

```yaml
# Where to send alerts/digests
alerts:
  channel: "telegram"        # telegram, discord, signal, etc.
  target: ""                 # chat/channel ID
  thread_id: ""              # topic/thread ID (if applicable)
```

## Privacy

```yaml
# Position fuzzing for map reports
position_fuzz_km: 2

# Your approximate location (for distance calculations)
home_lat: 0.0
home_lon: 0.0
```

## File Paths

```yaml
message_log: "/tmp/mesh_messages.txt"
nodes_cache: "/tmp/mesh_nodes.json"
monitor_state: "/tmp/mesh_monitor_state.json"
```

---

After editing, restart the bridge service:
```bash
sudo systemctl restart meshtastic-bridge
```

### README.md

# meshtastic-skill

**Off-grid radio for sovereign AI.** LoRa mesh comms via Meshtastic — no internet required.

![Hardware Setup](assets/hardware-setup.jpg)

*Raspberry Pi 5 + RAK4631 Meshtastic node — the sovereign radio stack*

## Overview

Connect AI agents to [Meshtastic](https://meshtastic.org) LoRa mesh networks. Send messages, monitor traffic, and stay connected when the internet isn't an option.

- 📡 **Send/receive** via LoRa mesh
- 🌐 **Global traffic** via MQTT bridge
- 🗺️ **Map integration** with privacy fuzzing
- 🔔 **Alerts & digests** for interesting messages
- 🛠️ **Framework-agnostic** core, AI-native design

## Architecture

```
                         MQTT Broker
                    (mqtt.meshtastic.org)
                            |
                            | Global mesh traffic
                            v
+----------------------------------------------------------+
|                      Your Machine                        |
|                                                          |
|  +-----------+    +----------------+    +-------------+  |
|  | AI Agent  |<-->|  MQTT Bridge   |<-->|  LoRa Node  |  |
|  | (OpenClaw)|    |                |    | (USB/Serial)|  |
|  +-----------+    | - MQTT client  |    +-------------+  |
|       |           | - Socket :7331 |          |          |
|       |           | - Message log  |          |          |
|       v           +----------------+          v          |
|  localhost:7331         |              Radio Waves       |
|  (send commands)        v              (915/868 MHz)     |
|                  /tmp/mesh_*.txt                         |
+----------------------------------------------------------+
                                                |
                                                v
                                        +-------------+
                                        | Mesh Network|
                                        | (The World) |
                                        +-------------+
```

### Data Flow

**Outbound (AI → Mesh):**
```
Agent calls mesh.py send "hello"
  → Socket command to bridge (:7331)
  → Bridge sends via Meshtastic serial
  → Node transmits over LoRa
  → Mesh receives worldwide
```

**Inbound (Mesh → AI):**
```
Mesh message broadcast
  → MQTT broker receives
  → Bridge subscribes & logs to /tmp/mesh_messages.txt
  → Agent reads via mesh.py messages
  → Process, filter, respond
```

### Components

| Component | Purpose | Location |
|-----------|---------|----------|
| `mesh.py` | CLI for agents | `scripts/mesh.py` |
| `mcp_server.py` | MCP server for Claude Desktop | `scripts/mcp_server.py` |
| `mqtt_bridge.py` | MQTT↔Socket↔Serial bridge | `scripts/mqtt_bridge.py` |
| `mesh_monitor.py` | Alert filtering | `scripts/mesh_monitor.py` |
| `mesh_digest.py` | Periodic summaries | `scripts/mesh_digest.py` |

### Design Principles

1. **Async by default** — LoRa is slow (seconds to minutes). Fire-and-forget sends, queue-based receives.

2. **Socket API** — Simple JSON over TCP. Language-agnostic. Any agent framework can integrate.

3. **File-based logs** — `/tmp/mesh_messages.txt` is the inbox. Easy to tail, grep, or parse.

4. **Privacy-first** — Position fuzzing, no precise coords in broadcasts, map publishing is opt-in.

5. **Offline-capable** — Works without internet if you have local mesh peers.

## Quick Start

```bash
# Check bridge status
./scripts/mesh.py status

# View recent messages
./scripts/mesh.py messages

# Send to mesh
./scripts/mesh.py send "Hello from the sovereign zone!"

# List known nodes
./scripts/mesh.py nodes
```

## Installation

See [references/SETUP.md](references/SETUP.md) for complete guide.

**Summary:**
1. Connect Meshtastic hardware (RAK4631, T-Beam, etc.) via USB
2. Create Python venv, install dependencies:
   ```bash
   pip install meshtastic paho-mqtt
   pip install mcp  # optional, for MCP integration
   ```
3. Configure and start `mqtt_bridge.py` as systemd service
4. Edit `CONFIG.md` with your settings
5. Test with `mesh.py status`

## Configuration

Edit `CONFIG.md`:
- Node identity (name, short name)
- Serial port (`/dev/ttyACM0`, etc.)
- MQTT broker settings
- Socket port (default: 7331)
- Privacy settings (position fuzzing level)

## Socket API

Send JSON commands to `localhost:7331`:

```bash
# Status
echo '{"cmd":"status"}' | nc -w2 localhost 7331

# Send message
echo '{"cmd":"send","text":"Hello mesh!"}' | nc -w2 localhost 7331

# Send to specific node
echo '{"cmd":"send","text":"Hi","to":"!abcd1234"}' | nc -w2 localhost 7331
```

Response format:
```json
{"ok": true, "sent": "Hello mesh!"}
{"ok": false, "error": "No connection"}
```

## Message Log Format

`/tmp/mesh_messages.txt`:
```
2026-02-03T12:34:56|LongFast|!abc123|1542km|Hello world!
2026-02-03T12:35:01|ShortFast|!def456|892km|Testing 123
```

Fields: `timestamp|channel|sender|distance|text`

## Supported Hardware

| Device | Connection | Notes |
|--------|------------|-------|
| RAK4631 | USB | Recommended, reliable |
| T-Beam | USB | Built-in GPS |
| Heltec V3 | USB | Budget-friendly |
| LilyGo T-Echo | USB | E-paper display |

> ⚠️ **BLE not recommended on Linux/Pi** — BlueZ has known issues with Meshtastic (notification bugs, random disconnects, device stops advertising). Use USB serial instead.

## AI Framework Integration

### OpenClaw
Use `SKILL.md` directly — it's written for OpenClaw agents.

### MCP (Model Context Protocol)
For Claude Desktop and other MCP-compatible clients:

```bash
# Install dependencies
pip install mcp meshtastic

# Test connections (bridge + device)
python scripts/mcp_server.py --test
```

Add to Claude Desktop config:
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Linux**: `~/.config/claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "meshtastic": {
      "command": "python",
      "args": ["/path/to/meshtastic-skill/scripts/mcp_server.py"]
    }
  }
}
```

See `references/claude_desktop_config.json` for example.

#### MCP Tools

**Messaging** (via bridge):
| Tool | Description |
|------|-------------|
| `mesh_send` | Send message to mesh (broadcast or DM) |
| `mesh_send_alert` | Send high-priority alert message |
| `mesh_messages` | Get recent messages with filtering |

**Network Info** (via bridge):
| Tool | Description |
|------|-------------|
| `mesh_status` | Check bridge connection status |
| `mesh_nodes` | List all discovered mesh nodes |

**Device Info** (direct connection):
| Tool | Description |
|------|-------------|
| `mesh_device_info` | Get local device details (battery, hardware, etc.) |
| `mesh_channels` | List configured channels |
| `mesh_node_info` | Get detailed info about a specific node |

**Location** (direct connection):
| Tool | Description |
|------|-------------|
| `mesh_send_position` | Broadcast GPS position (use fuzzy coords!) |

**Telemetry & Diagnostics** (direct connection):
| Tool | Description |
|------|-------------|
| `mesh_request_telemetry` | Request battery/metrics from nodes |
| `mesh_traceroute` | Trace route and signal quality to a node |

**Device Management** (direct connection):
| Tool | Description |
|------|-------------|
| `mesh_reboot` | Reboot the connected device |

The MCP server uses **hybrid architecture**: messaging goes through the socket bridge (for MQTT integration), while device operations connect directly to the Meshtastic hardware.

### Other Frameworks
The core is framework-agnostic:
- `mesh.py` — standard CLI tool
- Socket API — JSON over TCP, works from any language
- MCP server — for MCP-compatible agents
- Adapt `SKILL.md` patterns to your agent's instruction format

## Privacy & Security

- **Position fuzzing**: Configurable ~2km grid snapping
- **Map opt-in**: Disabled by default, toggle with `mesh.py map`
- **No PII in code**: All personal data in `CONFIG.md` (gitignored)
- **Local logs**: Message history stays on your machine

## Commands Reference

| Command | Description |
|---------|-------------|
| `mesh.py status` | Bridge & node status |
| `mesh.py messages [-l N]` | Last N messages (default 20) |
| `mesh.py send "text"` | Broadcast to default channel |
| `mesh.py send "text" -c 1` | Send to channel 1 |
| `mesh.py send "text" -t !id` | Direct message |
| `mesh.py nodes` | List discovered nodes |
| `mesh.py map [--on/--off]` | Toggle map visibility |
| `mesh.py setup` | Interactive setup wizard |

## File Structure

```
meshtastic-skill/
├── README.md                 # This file
├── SKILL.md                  # AI agent instructions (OpenClaw)
├── CONFIG.md                 # User configuration template
├── scripts/
│   ├── mesh.py               # CLI tool
│   ├── mcp_server.py         # MCP server for Claude Desktop etc.
│   ├── mqtt_bridge.py        # MQTT↔Socket bridge
│   ├── mesh_monitor.py       # Alert filtering
│   └── mesh_digest.py        # Digest generator
└── references/
    ├── SETUP.md              # Installation guide
    ├── meshtastic-bridge.service  # systemd template
    └── claude_desktop_config.json # MCP config example
```

## License

MIT

## Links

- [Meshtastic Docs](https://meshtastic.org/docs/)
- [OpenClaw](https://github.com/openclaw/openclaw)
- [ClawdHub](https://clawdhub.com)

### references/SETUP.md

# Meshtastic Setup Guide

Complete installation and configuration guide for the Meshtastic skill.

## Hardware Requirements

### Recommended Devices

| Device | Pros | Cons |
|--------|------|------|
| **RAK4631** | Reliable, modular, good range | Requires WisBlock base |
| **T-Beam** | Built-in GPS, battery holder | Larger form factor |
| **Heltec V3** | Budget-friendly, OLED display | Smaller antenna connector |
| **LilyGo T-Echo** | E-paper, low power | Limited buttons |

### What You Need

- Meshtastic device (any supported hardware)
- USB cable (data-capable, not charge-only!)
- Antenna matched to your region (868MHz EU / 915MHz US)
- Host machine (Raspberry Pi, Linux PC, etc.)

## Step 1: Install Dependencies

```bash
# Create project directory
mkdir -p ~/projects/meshtastic-skill
cd ~/projects/meshtastic-skill

# Create Python virtual environment
python3 -m venv venv
source venv/bin/activate

# Install required packages
pip install meshtastic paho-mqtt

# For development/debugging
pip install bleak  # BLE support (optional)
```

## Step 2: Connect Device

### USB Connection (Recommended)

```bash
# Check if device detected
lsusb | grep -iE "(rak|esp32|silicon|cp210|ch340)"

# Find serial port
ls /dev/ttyACM* /dev/ttyUSB* 2>/dev/null

# Common ports:
# - /dev/ttyACM0 (RAK, native USB)
# - /dev/ttyUSB0 (CP2102/CH340 adapters)

# Test connection
meshtastic --port /dev/ttyACM0 --info
```

### Troubleshooting USB

**Device not detected:**
- Try different USB cable (must be data cable)
- Try different USB port
- Check `dmesg | tail -20` for errors
- Ensure user is in `dialout` group: `sudo usermod -a -G dialout $USER`

**Permission denied:**
```bash
sudo chmod 666 /dev/ttyACM0
# Or add udev rule for permanent fix
```

## Step 3: Configure Node

### Basic Settings

```bash
# Set your node identity
meshtastic --set-owner "YourNodeName"
meshtastic --set-owner-short "YN"

# Set device role
meshtastic --set device.role CLIENT      # Mobile/personal
# meshtastic --set device.role ROUTER    # Fixed relay node

# Set region (required!)
meshtastic --set lora.region EU_868      # Europe
# meshtastic --set lora.region US        # Americas
# meshtastic --set lora.region ANZ       # Australia/NZ
```

### For Always-On Nodes

```bash
# Keep Bluetooth alive (if needed)
meshtastic --set power.wait_bluetooth_secs 86400

# Disable sleep modes
meshtastic --set power.ls_secs 0   # Light sleep off
meshtastic --set power.sds_secs 0  # Deep sleep off
```

### Set Position (if no GPS)

```bash
# Set fixed location (use approximate coords for privacy!)
meshtastic --setlat 48.85 --setlon 2.35  # Example: Paris area
```

## Step 4: Set Up MQTT Bridge

### Create Bridge Script

Save as `~/projects/meshtastic-skill/mqtt_bridge.py`:

```python
#!/usr/bin/env python3
"""
Meshtastic MQTT Bridge
- Receives global mesh traffic via MQTT
- Provides socket interface for sending
- Logs messages to file
"""

import json
import time
import socket
import threading
import paho.mqtt.client as mqtt
from datetime import datetime
from pathlib import Path

# === CONFIGURATION ===
SERIAL_PORT = "/dev/ttyACM0"
SOCKET_HOST = "127.0.0.1"
SOCKET_PORT = 7331

MQTT_BROKER = "mqtt.meshtastic.org"
MQTT_PORT = 1883
MQTT_USER = "meshdev"
MQTT_PASS = "large4cats"
MQTT_TOPIC = "msh/EU_868/2/json/#"  # Change for your region

MESSAGE_LOG = Path("/tmp/mesh_messages.txt")
NODES_CACHE = Path("/tmp/mesh_nodes.json")
MAX_LOG_LINES = 1000

# === GLOBALS ===
nodes_cache = {}
meshtastic_interface = None

def setup_meshtastic():
    """Initialize Meshtastic serial connection."""
    global meshtastic_interface
    try:
        import meshtastic.serial_interface
        meshtastic_interface = meshtastic.serial_interface.SerialInterface(SERIAL_PORT)
        print(f"Connected to Meshtastic on {SERIAL_PORT}")
        return True
    except Exception as e:
        print(f"Meshtastic connection failed: {e}")
        return False

def on_mqtt_message(client, userdata, msg):
    """Handle incoming MQTT messages."""
    try:
        payload = json.loads(msg.payload.decode())
        
        # Extract message info
        sender = payload.get("sender", "unknown")
        text = payload.get("payload", {}).get("text", "")
        channel = payload.get("channel", 0)
        
        if not text:
            return
            
        # Calculate distance if position available
        distance = "?"
        if sender in nodes_cache:
            # Add distance calculation here based on your location
            pass
        
        # Log message
        timestamp = datetime.now().isoformat(timespec='seconds')
        log_line = f"{timestamp}|{channel}|{sender}|{distance}|{text}\n"
        
        with open(MESSAGE_LOG, "a") as f:
            f.write(log_line)
        
        # Trim log if too long
        trim_log()
        
        print(f"[MQTT] {sender}: {text[:50]}...")
        
    except Exception as e:
        print(f"MQTT parse error: {e}")

def trim_log():
    """Keep log file under MAX_LOG_LINES."""
    try:
        lines = MESSAGE_LOG.read_text().splitlines()
        if len(lines) > MAX_LOG_LINES:
            MESSAGE_LOG.write_text("\n".join(lines[-MAX_LOG_LINES:]) + "\n")
    except:
        pass

def handle_socket_command(data):
    """Process socket commands."""
    try:
        cmd = json.loads(data)
        action = cmd.get("cmd", "")
        
        if action == "send":
            text = cmd.get("text", "")
            to = cmd.get("to")
            if meshtastic_interface and text:
                meshtastic_interface.sendText(text, destinationId=to)
                return {"ok": True, "sent": text}
            return {"ok": False, "error": "No connection or empty text"}
            
        elif action == "status":
            return {
                "ok": True,
                "mqtt": "connected",
                "serial": SERIAL_PORT,
                "messages": sum(1 for _ in open(MESSAGE_LOG)) if MESSAGE_LOG.exists() else 0
            }
            
        elif action == "nodes":
            if meshtastic_interface:
                nodes = meshtastic_interface.nodes
                return {"ok": True, "nodes": list(nodes.keys())}
            return {"ok": False, "error": "No connection"}
            
        else:
            return {"ok": False, "error": f"Unknown command: {action}"}
            
    except Exception as e:
        return {"ok": False, "error": str(e)}

def socket_server():
    """Run socket server for commands."""
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((SOCKET_HOST, SOCKET_PORT))
    server.listen(5)
    print(f"Socket server on {SOCKET_HOST}:{SOCKET_PORT}")
    
    while True:
        conn, addr = server.accept()
        try:
            data = conn.recv(4096).decode().strip()
            if data:
                result = handle_socket_command(data)
                conn.send(json.dumps(result).encode())
        except Exception as e:
            conn.send(json.dumps({"ok": False, "error": str(e)}).encode())
        finally:
            conn.close()

def main():
    # Initialize message log
    MESSAGE_LOG.touch()
    
    # Connect to Meshtastic
    setup_meshtastic()
    
    # Start socket server thread
    threading.Thread(target=socket_server, daemon=True).start()
    
    # Connect to MQTT
    mqtt_client = mqtt.Client()
    mqtt_client.username_pw_set(MQTT_USER, MQTT_PASS)
    mqtt_client.on_message = on_mqtt_message
    
    print(f"Connecting to MQTT {MQTT_BROKER}...")
    mqtt_client.connect(MQTT_BROKER, MQTT_PORT)
    mqtt_client.subscribe(MQTT_TOPIC)
    print(f"Subscribed to {MQTT_TOPIC}")
    
    # Run forever
    mqtt_client.loop_forever()

if __name__ == "__main__":
    main()
```

### Create Systemd Service

Save as `/etc/systemd/system/meshtastic-bridge.service`:

```ini
[Unit]
Description=Meshtastic MQTT Bridge
After=network.target

[Service]
Type=simple
User=YOUR_USER
WorkingDirectory=/home/YOUR_USER/projects/meshtastic-skill
ExecStart=/home/YOUR_USER/projects/meshtastic-skill/venv/bin/python mqtt_bridge.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

### Enable Service

```bash
# Edit service file with your username
sudo nano /etc/systemd/system/meshtastic-bridge.service

# Enable and start
sudo systemctl daemon-reload
sudo systemctl enable meshtastic-bridge
sudo systemctl start meshtastic-bridge

# Check status
sudo systemctl status meshtastic-bridge
```

## Step 5: Configure Skill

Edit `~/.openclaw/skills/meshtastic/CONFIG.md` with your settings:

- Node name and ID
- Serial port
- MQTT broker (if different)
- Alert destinations

## Step 6: Test

```bash
# Check bridge status
echo '{"cmd":"status"}' | nc -w 2 127.0.0.1 7331

# Send test message
echo '{"cmd":"send","text":"Test from OpenClaw!"}' | nc -w 2 127.0.0.1 7331

# View messages
tail -f /tmp/mesh_messages.txt
```

## Optional: Map Publishing

To appear on community maps (meshtastic.org, regional maps):

### Option A: Bridge-based (recommended)

Add to your bridge script:
- Secondary MQTT connection to map broker
- Protobuf encoding for position packets
- Position fuzzing for privacy

### Option B: Node-based

```bash
# Enable MQTT on the node itself
meshtastic --set mqtt.enabled true
meshtastic --set mqtt.address mqtt.meshtastic.org
meshtastic --set mqtt.username meshdev
meshtastic --set mqtt.password large4cats
meshtastic --set mqtt.json_enabled true
```

## Connection Methods: USB vs BLE

### USB (Recommended) ✅

**Always use USB when possible.** It's:
- Instantly reliable with no pairing hassle
- Persistent across reboots
- Works with all Meshtastic CLI/Python features
- No Bluetooth stack bugs to fight

Tested: RAK4631 on Raspberry Pi 5 — rock solid on `/dev/ttyACM0`.

### BLE (Not Recommended) ⚠️

**Avoid BLE on Linux for automation.** After extensive testing (Feb 2026):

| Issue | Details |
|-------|---------|
| **Pairing inconsistency** | Device pairs but won't connect; disappears from scan |
| **BlueZ notification bugs** | `bleak` can see services but notifications fail |
| **Advertising stops** | Node stops BLE advertising unexpectedly |
| **No reliable reconnect** | Scripts can't auto-recover from disconnects |
| **DBus instability** | EOFError, unmarshaller failures on Pi |

Even with `bluetooth.mode 2` (no PIN) and `wait_bluetooth_secs 86400`:
- Device scans successfully (shows `YourNode_1234`)
- Connects briefly, discovers Meshtastic service + characteristics
- Fails on notification setup or disconnects during operation
- Cannot establish persistent data channel

**Bottom line:** USB "just works" — BLE is a debugging rabbit hole. If you must go wireless, consider:
- ESP32 with WiFi (web interface)
- MQTT relay from another node
- Remote serial (ser2net / socat)

## Useful Commands Reference

```bash
# Device info
meshtastic --info
meshtastic --nodes

# Configuration
meshtastic --set-owner "Name"
meshtastic --set device.role CLIENT
meshtastic --set lora.region EU_868

# Channels
meshtastic --ch-index 0 --info
meshtastic --ch-set name "MyChannel" --ch-index 1

# Send message (CLI, requires stopping bridge)
meshtastic --sendtext "Hello!"
meshtastic --sendtext "DM" --dest '!abcd1234'

# Export/import config
meshtastic --export-config > backup.yaml
meshtastic --configure backup.yaml
```

## Resources

- [Meshtastic Documentation](https://meshtastic.org/docs/)
- [Hardware Guide](https://meshtastic.org/docs/hardware/)
- [MQTT Configuration](https://meshtastic.org/docs/configuration/module/mqtt/)
- [Python CLI](https://meshtastic.org/docs/software/python/cli/)
- [Community Maps](https://meshtastic.org/docs/software/community-software/)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lukevr",
  "slug": "meshtastic-skill",
  "displayName": "Off-grid radio for sovereign AI. LoRa mesh comms via Meshtastic — no internet required.",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770130804399,
    "commit": "https://github.com/clawdbot/skills/commit/143d714be71ad0b935d723657ec05b82e4afa3df"
  },
  "history": []
}
```

### references/claude_desktop_config.json

```json
{
  "mcpServers": {
    "meshtastic": {
      "command": "python",
      "args": ["/path/to/meshtastic-skill/scripts/mcp_server.py"],
      "env": {}
    }
  }
}
```

### scripts/mcp_server.py

```python
#!/usr/bin/env python3
"""
Meshtastic MCP Server

MCP (Model Context Protocol) interface for Meshtastic mesh networks.
Provides both bridge-based messaging and direct device control.

Usage:
  python mcp_server.py                    # stdio mode (for MCP clients)
  python mcp_server.py --test             # test connections

Architecture:
  - Messaging: MCP → socket:7331 → mqtt_bridge.py → Meshtastic
  - Device ops: MCP → direct serial/TCP → Meshtastic device
"""

import asyncio
import json
import socket
import logging
import sys
import os
from pathlib import Path
from datetime import datetime
from typing import Any, Optional

# MCP imports
try:
    from mcp.server import Server
    from mcp.types import Tool, TextContent
    from mcp.server.stdio import stdio_server
    MCP_AVAILABLE = True
except ImportError:
    MCP_AVAILABLE = False

# Meshtastic imports (for direct device access)
try:
    import meshtastic
    import meshtastic.serial_interface
    import meshtastic.tcp_interface
    MESHTASTIC_AVAILABLE = True
except ImportError:
    MESHTASTIC_AVAILABLE = False

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("meshtastic-mcp")

# Configuration
SOCKET_HOST = os.environ.get("MESH_SOCKET_HOST", "127.0.0.1")
SOCKET_PORT = int(os.environ.get("MESH_SOCKET_PORT", "7331"))
SOCKET_TIMEOUT = 5
MESSAGE_LOG = Path(os.environ.get("MESH_MESSAGE_LOG", "/tmp/mesh_messages.txt"))
SERIAL_PORT = os.environ.get("MESH_SERIAL_PORT", "/dev/ttyACM0")

# Global device interface (lazy initialized)
_device_interface = None


def get_device_interface():
    """Get or create direct Meshtastic device interface."""
    global _device_interface
    if _device_interface is None and MESHTASTIC_AVAILABLE:
        try:
            _device_interface = meshtastic.serial_interface.SerialInterface(SERIAL_PORT)
            logger.info(f"Connected to Meshtastic device on {SERIAL_PORT}")
        except Exception as e:
            logger.warning(f"Could not connect to device: {e}")
    return _device_interface


def close_device_interface():
    """Close device interface if open."""
    global _device_interface
    if _device_interface:
        try:
            _device_interface.close()
        except:
            pass
        _device_interface = None


# ═══════════════════════════════════════════════════════════════
# SOCKET API (for bridge-based messaging)
# ═══════════════════════════════════════════════════════════════

def socket_command(cmd: dict, timeout: float = SOCKET_TIMEOUT) -> dict:
    """Send command to mqtt_bridge via socket."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            sock.connect((SOCKET_HOST, SOCKET_PORT))
            sock.send(json.dumps(cmd).encode())
            response = sock.recv(8192).decode()
            return json.loads(response)
    except socket.timeout:
        return {"ok": False, "error": "Socket timeout - is mqtt_bridge.py running?"}
    except ConnectionRefusedError:
        return {"ok": False, "error": f"Connection refused on {SOCKET_HOST}:{SOCKET_PORT}"}
    except Exception as e:
        return {"ok": False, "error": str(e)}


def read_messages(limit: int = 20, since_minutes: Optional[int] = None) -> list[dict]:
    """Read messages from log file."""
    messages = []
    if not MESSAGE_LOG.exists():
        return messages
    
    try:
        lines = MESSAGE_LOG.read_text().strip().split('\n')
        lines = [l for l in lines if l.strip()]
        
        for line in reversed(lines[-500:]):
            try:
                parts = line.split('|', 4)
                if len(parts) >= 5:
                    timestamp, channel, sender, distance, text = parts
                    
                    if since_minutes:
                        msg_time = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
                        age = (datetime.now() - msg_time.replace(tzinfo=None)).total_seconds() / 60
                        if age > since_minutes:
                            continue
                    
                    messages.append({
                        "timestamp": timestamp,
                        "channel": channel,
                        "sender": sender,
                        "distance": distance,
                        "text": text
                    })
                    
                    if len(messages) >= limit:
                        break
            except:
                continue
    except Exception as e:
        logger.error(f"Error reading messages: {e}")
    
    return list(reversed(messages))


def filter_noise(messages: list[dict]) -> list[dict]:
    """Filter out test/noise messages."""
    noise = ["hello!", "hello, world!", "hey!", "hey2", "mqtt-test", "test", "ping", "pong"]
    return [m for m in messages if m.get("text", "").lower().strip() not in noise]


# ═══════════════════════════════════════════════════════════════
# MCP SERVER
# ═══════════════════════════════════════════════════════════════

async def run_mcp_server():
    """Run the MCP server."""
    if not MCP_AVAILABLE:
        print("MCP library required. Install with: pip install mcp", file=sys.stderr)
        sys.exit(1)
    
    server = Server("meshtastic")
    
    @server.list_tools()
    async def list_tools() -> list[Tool]:
        """List available Meshtastic tools."""
        tools = [
            # === MESSAGING (via bridge) ===
            Tool(
                name="mesh_send",
                description="Send a text message to the mesh network",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "text": {"type": "string", "description": "Message text (max ~230 chars)"},
                        "to": {"type": "string", "description": "Destination node ID (e.g., !abcd1234) for DM, omit for broadcast"},
                        "channel": {"type": "integer", "description": "Channel index 0-7 (default: primary)"}
                    },
                    "required": ["text"]
                }
            ),
            Tool(
                name="mesh_messages",
                description="Get recent messages from the mesh network",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "limit": {"type": "integer", "description": "Max messages (default 20)", "default": 20},
                        "since_minutes": {"type": "integer", "description": "Only messages from last N minutes"},
                        "filter_noise": {"type": "boolean", "description": "Filter test messages (default true)", "default": True}
                    }
                }
            ),
            Tool(
                name="mesh_send_alert",
                description="Send a high-priority alert message to the mesh",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "text": {"type": "string", "description": "Alert message text"},
                        "to": {"type": "string", "description": "Destination node ID (optional)"}
                    },
                    "required": ["text"]
                }
            ),
            
            # === NETWORK INFO (via bridge) ===
            Tool(
                name="mesh_status",
                description="Check bridge and device connection status",
                inputSchema={"type": "object", "properties": {}}
            ),
            Tool(
                name="mesh_nodes",
                description="List all known nodes in the mesh network",
                inputSchema={"type": "object", "properties": {}}
            ),
            
            # === DEVICE INFO (direct) ===
            Tool(
                name="mesh_device_info",
                description="Get detailed info about the connected Meshtastic device",
                inputSchema={"type": "object", "properties": {}}
            ),
            Tool(
                name="mesh_channels",
                description="List configured channels on the device",
                inputSchema={"type": "object", "properties": {}}
            ),
            Tool(
                name="mesh_node_info",
                description="Get detailed info about a specific mesh node",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "node_id": {"type": "string", "description": "Node ID (e.g., !abcd1234)"}
                    },
                    "required": ["node_id"]
                }
            ),
            
            # === LOCATION (direct) ===
            Tool(
                name="mesh_send_position",
                description="Broadcast GPS position to the mesh (use approximate coords for privacy!)",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "latitude": {"type": "number", "description": "Latitude in degrees"},
                        "longitude": {"type": "number", "description": "Longitude in degrees"},
                        "altitude": {"type": "integer", "description": "Altitude in meters (optional)"}
                    },
                    "required": ["latitude", "longitude"]
                }
            ),
            
            # === TELEMETRY (direct) ===
            Tool(
                name="mesh_request_telemetry",
                description="Request telemetry data from a node (battery, voltage, metrics)",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "node_id": {"type": "string", "description": "Target node ID (optional, broadcast if omitted)"}
                    }
                }
            ),
            
            # === TRACEROUTE (direct) ===
            Tool(
                name="mesh_traceroute",
                description="Send traceroute to discover path and signal quality to a node",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "node_id": {"type": "string", "description": "Target node ID"}
                    },
                    "required": ["node_id"]
                }
            ),
            
            # === DEVICE MANAGEMENT (direct) ===
            Tool(
                name="mesh_reboot",
                description="Reboot the connected Meshtastic device",
                inputSchema={"type": "object", "properties": {}}
            ),
        ]
        return tools
    
    @server.call_tool()
    async def call_tool(name: str, arguments: Any) -> list[TextContent]:
        """Handle tool calls."""
        try:
            # === MESSAGING (via bridge) ===
            if name == "mesh_send":
                text = arguments.get("text", "")
                if not text:
                    return [TextContent(type="text", text="Error: text is required")]
                
                cmd = {"cmd": "send", "text": text}
                if arguments.get("to"):
                    cmd["to"] = arguments["to"]
                if arguments.get("channel") is not None:
                    cmd["channel"] = arguments["channel"]
                
                result = socket_command(cmd)
                if result.get("ok"):
                    return [TextContent(type="text", text=f"✅ Sent to {arguments.get('to', 'broadcast')}: {text}")]
                return [TextContent(type="text", text=f"❌ Send failed: {result.get('error')}")]
            
            elif name == "mesh_send_alert":
                text = f"🚨 ALERT: {arguments.get('text', '')}"
                cmd = {"cmd": "send", "text": text, "priority": "high"}
                if arguments.get("to"):
                    cmd["to"] = arguments["to"]
                
                result = socket_command(cmd)
                if result.get("ok"):
                    return [TextContent(type="text", text=f"✅ Alert sent: {text}")]
                return [TextContent(type="text", text=f"❌ Alert failed: {result.get('error')}")]
            
            elif name == "mesh_messages":
                limit = arguments.get("limit", 20)
                since = arguments.get("since_minutes")
                do_filter = arguments.get("filter_noise", True)
                
                messages = read_messages(limit=limit * 2, since_minutes=since)
                if do_filter:
                    messages = filter_noise(messages)
                messages = messages[-limit:]
                
                if not messages:
                    return [TextContent(type="text", text="No messages found")]
                
                lines = [f"[{m['timestamp']}] {m['sender']} ({m['distance']}): {m['text']}" for m in messages]
                return [TextContent(type="text", text=f"📨 Recent messages ({len(messages)}):\n\n" + "\n".join(lines))]
            
            # === NETWORK INFO (via bridge) ===
            elif name == "mesh_status":
                result = socket_command({"cmd": "status"})
                if result.get("ok"):
                    return [TextContent(type="text", 
                        text=f"✅ Bridge connected\nSerial: {result.get('serial', 'unknown')}\nMessages: {result.get('messages', 0)}")]
                return [TextContent(type="text", text=f"❌ Bridge error: {result.get('error')}")]
            
            elif name == "mesh_nodes":
                result = socket_command({"cmd": "nodes"})
                if result.get("ok"):
                    nodes = result.get("nodes", [])
                    if not nodes:
                        return [TextContent(type="text", text="No nodes discovered yet")]
                    return [TextContent(type="text", text=f"📡 Mesh nodes ({len(nodes)}):\n" + "\n".join(f"  • {n}" for n in nodes))]
                return [TextContent(type="text", text=f"❌ Error: {result.get('error')}")]
            
            # === DEVICE INFO (direct) ===
            elif name == "mesh_device_info":
                if not MESHTASTIC_AVAILABLE:
                    return [TextContent(type="text", text="❌ meshtastic library not installed")]
                
                iface = get_device_interface()
                if not iface:
                    return [TextContent(type="text", text="❌ Could not connect to device")]
                
                try:
                    info = iface.getMyNodeInfo()
                    user = info.get('user', {})
                    pos = info.get('position', {})
                    device = info.get('deviceMetrics', {})
                    
                    text = f"""📻 Device Info:
  ID: {user.get('id', 'unknown')}
  Name: {user.get('longName', 'unknown')} ({user.get('shortName', '??')})
  Hardware: {user.get('hwModel', 'unknown')}
  Battery: {device.get('batteryLevel', '?')}%
  Voltage: {device.get('voltage', '?')}V
  Position: {pos.get('latitude', '?')}, {pos.get('longitude', '?')}"""
                    return [TextContent(type="text", text=text)]
                except Exception as e:
                    return [TextContent(type="text", text=f"❌ Error: {e}")]
            
            elif name == "mesh_channels":
                if not MESHTASTIC_AVAILABLE:
                    return [TextContent(type="text", text="❌ meshtastic library not installed")]
                
                iface = get_device_interface()
                if not iface:
                    return [TextContent(type="text", text="❌ Could not connect to device")]
                
                try:
                    channels = []
                    for i, ch in enumerate(iface.localNode.channels):
                        if ch.settings.name or i == 0:
                            role = str(ch.role).split('.')[-1]
                            name = ch.settings.name or "(primary)"
                            channels.append(f"  {i}: {name} [{role}]")
                    
                    return [TextContent(type="text", text=f"📻 Channels:\n" + "\n".join(channels))]
                except Exception as e:
                    return [TextContent(type="text", text=f"❌ Error: {e}")]
            
            elif name == "mesh_node_info":
                if not MESHTASTIC_AVAILABLE:
                    return [TextContent(type="text", text="❌ meshtastic library not installed")]
                
                iface = get_device_interface()
                if not iface:
                    return [TextContent(type="text", text="❌ Could not connect to device")]
                
                node_id = arguments.get("node_id", "")
                if node_id in iface.nodes:
                    node = iface.nodes[node_id]
                    user = node.get('user', {})
                    pos = node.get('position', {})
                    snr = node.get('snr', '?')
                    last = node.get('lastHeard', 0)
                    
                    text = f"""📡 Node {node_id}:
  Name: {user.get('longName', 'unknown')} ({user.get('shortName', '??')})
  Hardware: {user.get('hwModel', 'unknown')}
  SNR: {snr} dB
  Position: {pos.get('latitude', '?')}, {pos.get('longitude', '?')}
  Last heard: {datetime.fromtimestamp(last).isoformat() if last else 'never'}"""
                    return [TextContent(type="text", text=text)]
                return [TextContent(type="text", text=f"❌ Node {node_id} not found")]
            
            # === LOCATION (direct) ===
            elif name == "mesh_send_position":
                if not MESHTASTIC_AVAILABLE:
                    return [TextContent(type="text", text="❌ meshtastic library not installed")]
                
                iface = get_device_interface()
                if not iface:
                    return [TextContent(type="text", text="❌ Could not connect to device")]
                
                lat = arguments.get("latitude")
                lon = arguments.get("longitude")
                alt = arguments.get("altitude", 0)
                
                try:
                    iface.sendPosition(latitude=lat, longitude=lon, altitude=alt)
                    return [TextContent(type="text", text=f"✅ Position sent: {lat:.4f}, {lon:.4f}, {alt}m")]
                except Exception as e:
                    return [TextContent(type="text", text=f"❌ Error: {e}")]
            
            # === TELEMETRY (direct) ===
            elif name == "mesh_request_telemetry":
                if not MESHTASTIC_AVAILABLE:
                    return [TextContent(type="text", text="❌ meshtastic library not installed")]
                
                iface = get_device_interface()
                if not iface:
                    return [TextContent(type="text", text="❌ Could not connect to device")]
                
                try:
                    node_id = arguments.get("node_id")
                    # Request telemetry - results come async via pubsub
                    iface.sendTelemetry(destinationId=node_id)
                    return [TextContent(type="text", text=f"✅ Telemetry requested from {node_id or 'all nodes'}")]
                except Exception as e:
                    return [TextContent(type="text", text=f"❌ Error: {e}")]
            
            # === TRACEROUTE (direct) ===
            elif name == "mesh_traceroute":
                if not MESHTASTIC_AVAILABLE:
                    return [TextContent(type="text", text="❌ meshtastic library not installed")]
                
                iface = get_device_interface()
                if not iface:
                    return [TextContent(type="text", text="❌ Could not connect to device")]
                
                node_id = arguments.get("node_id")
                if not node_id:
                    return [TextContent(type="text", text="❌ node_id required")]
                
                try:
                    iface.sendTraceRoute(dest=node_id, hopLimit=8)
                    return [TextContent(type="text", text=f"✅ Traceroute sent to {node_id} (results arrive async)")]
                except Exception as e:
                    return [TextContent(type="text", text=f"❌ Error: {e}")]
            
            # === DEVICE MANAGEMENT (direct) ===
            elif name == "mesh_reboot":
                if not MESHTASTIC_AVAILABLE:
                    return [TextContent(type="text", text="❌ meshtastic library not installed")]
                
                iface = get_device_interface()
                if not iface:
                    return [TextContent(type="text", text="❌ Could not connect to device")]
                
                try:
                    iface.localNode.reboot()
                    close_device_interface()
                    return [TextContent(type="text", text="✅ Device rebooting...")]
                except Exception as e:
                    return [TextContent(type="text", text=f"❌ Error: {e}")]
            
            else:
                return [TextContent(type="text", text=f"Unknown tool: {name}")]
        
        except Exception as e:
            logger.error(f"Tool error: {e}")
            return [TextContent(type="text", text=f"Error: {str(e)}")]
    
    logger.info("Starting Meshtastic MCP server...")
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())


# ═══════════════════════════════════════════════════════════════
# CLI
# ═══════════════════════════════════════════════════════════════

def test_connections():
    """Test socket and device connections."""
    print("=" * 50)
    print("Meshtastic MCP Server - Connection Test")
    print("=" * 50)
    
    # Test socket bridge
    print(f"\n1. Socket Bridge ({SOCKET_HOST}:{SOCKET_PORT}):")
    result = socket_command({"cmd": "status"})
    if result.get("ok"):
        print(f"   ✅ Connected")
        print(f"   Serial: {result.get('serial', 'unknown')}")
        print(f"   Messages: {result.get('messages', 0)}")
    else:
        print(f"   ❌ {result.get('error')}")
    
    # Test message log
    print(f"\n2. Message Log ({MESSAGE_LOG}):")
    if MESSAGE_LOG.exists():
        messages = read_messages(limit=5)
        print(f"   ✅ Found, {len(messages)} recent messages")
    else:
        print(f"   ⚠️ Not found (bridge may not have written yet)")
    
    # Test direct device
    print(f"\n3. Direct Device ({SERIAL_PORT}):")
    if not MESHTASTIC_AVAILABLE:
        print("   ⚠️ meshtastic library not installed (pip install meshtastic)")
    else:
        iface = get_device_interface()
        if iface:
            try:
                info = iface.getMyNodeInfo()
                user = info.get('user', {})
                print(f"   ✅ Connected")
                print(f"   Node: {user.get('longName', 'unknown')} ({user.get('id', '?')})")
            except Exception as e:
                print(f"   ❌ {e}")
        else:
            print(f"   ❌ Could not connect")
    
    print("\n" + "=" * 50)


if __name__ == "__main__":
    if "--test" in sys.argv:
        test_connections()
    elif not MCP_AVAILABLE:
        print("MCP library not installed. Install: pip install mcp")
        print("Test connections with: python mcp_server.py --test")
        sys.exit(1)
    else:
        asyncio.run(run_mcp_server())
```

### scripts/mesh.py

```python
#!/usr/bin/env python3
"""
Meshtastic CLI for OpenClaw
Provides send, info, nodes, and messages commands
"""

import sys
import argparse
import json
import socket
from datetime import datetime

# Configuration - edit these or use CONFIG.md
SERIAL_PORT = "/dev/ttyACM0"
MESSAGES_FILE = "/tmp/mesh_messages.txt"
SOCKET_HOST = "127.0.0.1"
SOCKET_PORT = 7331

def socket_cmd(req):
    """Send command to bridge via socket"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(10)
    sock.connect((SOCKET_HOST, SOCKET_PORT))
    sock.sendall(json.dumps(req).encode() + b'\n')
    response = sock.recv(4096).decode().strip()
    sock.close()
    return json.loads(response)

def cmd_send(args):
    """Send a text message via bridge socket"""
    req = {
        'cmd': 'send',
        'text': args.message,
        'channel': args.channel,
    }
    if args.to:
        req['to'] = args.to
    
    try:
        resp = socket_cmd(req)
        if resp.get('ok'):
            print(f"✓ Sent: {args.message}")
        else:
            print(f"✗ {resp.get('error', 'Unknown error')}", file=sys.stderr)
            sys.exit(1)
    except ConnectionRefusedError:
        print(f"Error: Bridge not running (port {SOCKET_PORT})", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

def cmd_status(args):
    """Show bridge status"""
    try:
        resp = socket_cmd({'cmd': 'status'})
        if resp.get('ok'):
            print("Bridge Status:")
            print(f"  Map enabled: {'✅' if resp.get('map_enabled') else '❌'}")
            print(f"  Global MQTT: {'✅' if resp.get('global_mqtt') else '❌'}")
            print(f"  Map MQTT: {'✅' if resp.get('map_mqtt') else '❌'}")
            print(f"  Mesh connected: {'✅' if resp.get('mesh') else '❌'}")
            print(f"  Cached nodes: {resp.get('cached_nodes', 0)}")
        else:
            print(f"Error: {resp.get('error', 'Unknown')}", file=sys.stderr)
            sys.exit(1)
    except ConnectionRefusedError:
        print(f"Error: Bridge not running (port {SOCKET_PORT})", file=sys.stderr)
        sys.exit(1)

def cmd_nodes(args):
    """List nodes in mesh via bridge socket"""
    try:
        resp = socket_cmd({'cmd': 'nodes'})
        if resp.get('ok'):
            nodes = resp.get('nodes', [])
            if not nodes:
                print("No nodes discovered yet")
                return
            
            print(f"Found {len(nodes)} node(s):\n")
            for n in nodes:
                last_heard = n.get('lastHeard', 0)
                if last_heard:
                    ago = int((datetime.now().timestamp() - last_heard) / 60)
                    heard_str = f"{ago}m ago" if ago < 60 else f"{ago//60}h ago"
                else:
                    heard_str = "never"
                
                pos_str = ""
                if n.get('lat'):
                    pos_str = f"({n['lat']:.4f}, {n['lon']:.4f})"
                
                print(f"  {n['id']} - {n.get('name', '?')} ({n.get('short', '??')}) - heard {heard_str} {pos_str}")
        else:
            print(f"Error: {resp.get('error', 'Unknown')}", file=sys.stderr)
            sys.exit(1)
    except ConnectionRefusedError:
        print(f"Error: Bridge not running (port {SOCKET_PORT})", file=sys.stderr)
        sys.exit(1)

def cmd_messages(args):
    """Read recent messages from MQTT bridge log"""
    try:
        with open(MESSAGES_FILE, 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print("No messages file found (bridge may not be running)")
        return
    
    lines = lines[-args.limit:]
    
    if not lines:
        print("No messages yet")
        return
    
    print(f"Last {len(lines)} message(s):\n")
    for line in lines:
        parts = line.strip().split('|')
        if len(parts) >= 5:
            ts, channel, sender, dist, text = parts[0], parts[1], parts[2], parts[3], '|'.join(parts[4:])
            try:
                dt = datetime.fromisoformat(ts.split('.')[0])
                ts_str = dt.strftime("%H:%M")
            except:
                ts_str = ts[:5]
            print(f"  [{ts_str}] [{channel}] {sender} ({dist}): {text}")
        else:
            print(f"  {line.strip()}")

def cmd_map(args):
    """Toggle map visibility"""
    try:
        req = {'cmd': 'map'}
        if args.on:
            req['enable'] = True
        elif args.off:
            req['enable'] = False
        
        resp = socket_cmd(req)
        if resp.get('ok'):
            status = "enabled" if resp.get('map_enabled') else "disabled"
            print(f"✓ Map publishing {status}")
        else:
            print(f"✗ {resp.get('error', 'Unknown')}", file=sys.stderr)
            sys.exit(1)
    except ConnectionRefusedError:
        print(f"Error: Bridge not running (port {SOCKET_PORT})", file=sys.stderr)
        sys.exit(1)

def cmd_setup(args):
    """Interactive setup wizard"""
    import subprocess
    import os
    
    print("=" * 50)
    print("🛰️  Meshtastic Setup Wizard")
    print("=" * 50)
    print()
    
    # Step 1: Check USB device
    print("Step 1: Checking for USB device...")
    result = subprocess.run(['lsusb'], capture_output=True, text=True)
    usb_found = any(x in result.stdout for x in ['RAK', 'Meshtastic', 'Adafruit', 'ESP32', 'CP210', 'CH340'])
    if usb_found:
        print("  ✅ Meshtastic-compatible device detected")
        for line in result.stdout.split('\n'):
            if any(x in line for x in ['RAK', 'Meshtastic', 'Adafruit', 'ESP32', 'CP210', 'CH340']):
                print(f"     {line.strip()}")
    else:
        print("  ⚠️  No Meshtastic USB device found")
        print("     Connect your device and try again")
        if not args.force:
            return
    print()
    
    # Step 2: Check serial port
    print("Step 2: Checking serial port...")
    ports = []
    for p in ['/dev/ttyACM0', '/dev/ttyACM1', '/dev/ttyUSB0', '/dev/ttyUSB1']:
        if os.path.exists(p):
            ports.append(p)
    
    if ports:
        print(f"  ✅ Found serial port(s): {', '.join(ports)}")
        serial_port = ports[0]
    else:
        print("  ❌ No serial port found")
        if not args.force:
            return
        serial_port = SERIAL_PORT
    print()
    
    # Step 3: Check bridge socket
    print("Step 3: Testing bridge socket...")
    try:
        resp = socket_cmd({'cmd': 'status'})
        if resp.get('ok'):
            print(f"  ✅ Bridge responding on port {SOCKET_PORT}")
            print(f"     Mesh connected: {'✅' if resp.get('mesh') else '❌'}")
            print(f"     Cached nodes: {resp.get('cached_nodes', 0)}")
    except:
        print(f"  ⚠️  Bridge not responding on port {SOCKET_PORT}")
        print("     Start with: sudo systemctl start meshtastic-bridge")
    print()
    
    # Step 4: Check bridge service
    print("Step 4: Checking systemd service...")
    result = subprocess.run(
        ['systemctl', 'is-active', 'meshtastic-bridge.service'],
        capture_output=True, text=True
    )
    if result.stdout.strip() == 'active':
        print("  ✅ Bridge service running")
    else:
        print("  ⚠️  Bridge service not running")
        print("     Enable: sudo systemctl enable --now meshtastic-bridge")
    print()
    
    # Step 5: Check message log
    print("Step 5: Checking message log...")
    if os.path.exists(MESSAGES_FILE):
        with open(MESSAGES_FILE, 'r') as f:
            lines = f.readlines()
        print(f"  ✅ Message log exists ({len(lines)} messages)")
    else:
        print("  ⚠️  No message log yet")
    print()
    
    # Summary
    print("=" * 50)
    print("📋 Setup Summary")
    print("=" * 50)
    print(f"  Serial port: {serial_port}")
    print(f"  Bridge socket: {SOCKET_HOST}:{SOCKET_PORT}")
    print(f"  Message log: {MESSAGES_FILE}")
    print()
    print("Commands:")
    print("  mesh.py status    - Bridge status")
    print("  mesh.py nodes     - List mesh nodes")
    print("  mesh.py messages  - Recent messages")
    print("  mesh.py send 'Hi' - Send to mesh")
    print("  mesh.py map       - Toggle map visibility")

def main():
    parser = argparse.ArgumentParser(description="Meshtastic CLI for OpenClaw")
    subparsers = parser.add_subparsers(dest='command', required=True)
    
    # send
    p_send = subparsers.add_parser('send', help='Send a message')
    p_send.add_argument('message', help='Message text')
    p_send.add_argument('--channel', '-c', type=int, default=0, help='Channel index (0-7)')
    p_send.add_argument('--to', '-t', help='Destination node ID for DM')
    
    # status
    subparsers.add_parser('status', help='Show bridge status')
    
    # nodes
    subparsers.add_parser('nodes', help='List mesh nodes')
    
    # messages
    p_msgs = subparsers.add_parser('messages', help='Read recent messages')
    p_msgs.add_argument('--limit', '-l', type=int, default=20, help='Number of messages')
    
    # map
    p_map = subparsers.add_parser('map', help='Toggle map visibility')
    p_map.add_argument('--on', action='store_true', help='Enable map')
    p_map.add_argument('--off', action='store_true', help='Disable map')
    
    # setup
    p_setup = subparsers.add_parser('setup', help='Interactive setup wizard')
    p_setup.add_argument('--force', '-f', action='store_true', help='Continue even if checks fail')
    
    args = parser.parse_args()
    
    commands = {
        'send': cmd_send,
        'status': cmd_status,
        'nodes': cmd_nodes,
        'messages': cmd_messages,
        'map': cmd_map,
        'setup': cmd_setup,
    }
    
    try:
        commands[args.command](args)
    except KeyboardInterrupt:
        print("\nAborted")
        sys.exit(130)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### scripts/mesh_digest.py

```python
#!/usr/bin/env python3
"""
Mesh Digest - Collects best messages for periodic digest posts
"""

import json
import re
import hashlib
from datetime import datetime, timedelta
from pathlib import Path

MESSAGES_FILE = "/tmp/mesh_messages.txt"
DIGEST_STATE = "/tmp/mesh_digest_state.json"

# Noise patterns to ignore
NOISE_PATTERNS = [
    r"^Hello!?$",
    r"^hey!?$",
    r"^hey2?$",
    r"^mqtt-test",
    r"^Hello, world!?$",
    r"^test$",
    r"^ping$",
    r"^pong$",
]

def load_state():
    try:
        with open(DIGEST_STATE, 'r') as f:
            return json.load(f)
    except:
        return {"last_digest": 0, "seen_hashes": []}

def save_state(state):
    state["seen_hashes"] = state["seen_hashes"][-500:]
    with open(DIGEST_STATE, 'w') as f:
        json.dump(state, f)

def is_noise(text):
    text_clean = text.strip()
    for pattern in NOISE_PATTERNS:
        if re.match(pattern, text_clean, re.IGNORECASE):
            return True
    return len(text_clean) < 3

def msg_hash(sender, text):
    return hashlib.md5(f"{sender}:{text[:50]}".encode()).hexdigest()[:12]

def parse_messages(since_hours=6):
    """Parse messages from the last N hours"""
    messages = []
    cutoff = datetime.utcnow() - timedelta(hours=since_hours)
    
    try:
        with open(MESSAGES_FILE, 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split('|', 4)
                if len(parts) < 5:
                    continue
                
                ts_str, channel, sender, distance, text = parts
                # Clean binary garbage
                text = ''.join(c for c in text if c.isprintable() or c in '\n\t')
                
                try:
                    ts = datetime.fromisoformat(ts_str.replace('Z', '+00:00').replace('+00:00', ''))
                    if ts < cutoff:
                        continue
                except:
                    continue
                
                if is_noise(text):
                    continue
                    
                messages.append({
                    "timestamp": ts_str,
                    "channel": channel,
                    "sender": sender,
                    "distance": distance,
                    "text": text.strip()
                })
    except FileNotFoundError:
        pass
    
    return messages

def dedupe_messages(messages):
    """Remove duplicate messages (same text from multiple relays)"""
    seen = {}
    unique = []
    
    for msg in messages:
        # Normalize text for comparison
        text_norm = msg["text"].lower().strip()[:50]
        
        if text_norm in seen:
            # Keep the one with known distance
            if msg["distance"] != "?" and seen[text_norm]["distance"] == "?":
                seen[text_norm] = msg
        else:
            seen[text_norm] = msg
            unique.append(msg)
    
    return list(seen.values())

def score_message(msg):
    """Score message interestingness (higher = more interesting)"""
    score = 0
    text = msg["text"].lower()
    
    # Longer messages more interesting
    score += min(len(msg["text"]) / 20, 5)
    
    # Conversations (questions, responses) more interesting
    if "?" in msg["text"]:
        score += 2
    if any(w in text for w in ["thanks", "cheers", "gracias", "danke", "merci"]):
        score += 2
    
    # Technical/interesting topics
    if any(w in text for w in ["solar", "antenna", "node", "router", "distance", "range"]):
        score += 3
    
    # Non-English bonus (cultural diversity)
    if any(ord(c) > 127 for c in msg["text"]):
        score += 1
    
    # Known distance bonus
    if msg["distance"] != "?":
        score += 1
        try:
            dist = int(msg["distance"].replace("km", "").replace("m", ""))
            if dist > 1000:
                score += 2  # Long distance bonus
        except:
            pass
    
    return score

def get_digest(hours=6, max_messages=15):
    """Get digest of best messages from last N hours"""
    state = load_state()
    seen_hashes = set(state.get("seen_hashes", []))
    
    messages = parse_messages(hours)
    messages = dedupe_messages(messages)
    
    # Filter already-digested
    new_messages = []
    new_hashes = []
    for msg in messages:
        h = msg_hash(msg["sender"], msg["text"])
        if h not in seen_hashes:
            new_messages.append(msg)
            new_hashes.append(h)
    
    # Score and sort
    for msg in new_messages:
        msg["score"] = score_message(msg)
    
    new_messages.sort(key=lambda m: m["score"], reverse=True)
    top_messages = new_messages[:max_messages]
    
    # Update state
    state["last_digest"] = datetime.utcnow().timestamp()
    state["seen_hashes"] = list(seen_hashes) + new_hashes
    save_state(state)
    
    return {
        "messages": top_messages,
        "total_processed": len(messages),
        "unique_new": len(new_messages),
        "included": len(top_messages)
    }

def format_digest(digest):
    """Format digest for display"""
    if not digest["messages"]:
        return None
    
    lines = [f"📡 **Mesh Digest** ({digest['included']} highlights from {digest['total_processed']} msgs)\n"]
    
    for msg in digest["messages"]:
        dist = msg["distance"] if msg["distance"] != "?" else "?"
        lines.append(f"• [{msg['channel']}] {msg['sender']} ({dist}): {msg['text'][:100]}")
    
    return "\n".join(lines)

def main():
    digest = get_digest(hours=6, max_messages=15)
    print(json.dumps(digest, indent=2, default=str))
    return digest

if __name__ == "__main__":
    main()
```

### scripts/mesh_monitor.py

```python
#!/usr/bin/env python3
"""
Mesh Monitor - Standalone script for checking mesh messages
Can be run by agent or cron job
"""

import json
import re
import hashlib
from datetime import datetime
from pathlib import Path

MESSAGES_FILE = "/tmp/mesh_messages.txt"
STATE_FILE = "/tmp/mesh_monitor_state.json"
LOG_FILE = "/tmp/mesh_monitor_log.txt"

# Noise patterns to ignore
NOISE_PATTERNS = [
    r"^Hello!?$",
    r"^hey!?$",
    r"^hey2?$",
    r"^mqtt-test",
    r"^Hello, world!?$",
    r"^test$",
    r"^ping$",
    r"^pong$",
]

# Priority keywords (alert immediately)
PRIORITY_KEYWORDS = ["help", "emergency", "sos", "urgent", "mayday", "lost", "injured"]

# Interesting keywords (worth reporting)
INTERESTING_KEYWORDS = ["local", "help", "emergency"]  # Customize your keywords

def load_state():
    """Load monitor state"""
    try:
        with open(STATE_FILE, 'r') as f:
            return json.load(f)
    except:
        return {"last_check": 0, "seen_hashes": []}

def save_state(state):
    """Save monitor state"""
    # Keep only last 1000 hashes
    state["seen_hashes"] = state["seen_hashes"][-1000:]
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f)

def is_noise(text):
    """Check if message is noise"""
    text_clean = text.strip()
    for pattern in NOISE_PATTERNS:
        if re.match(pattern, text_clean, re.IGNORECASE):
            return True
    return len(text_clean) < 3

def get_priority(text):
    """Get message priority: 'high', 'medium', 'low'"""
    text_lower = text.lower()
    for kw in PRIORITY_KEYWORDS:
        if kw in text_lower:
            return "high"
    for kw in INTERESTING_KEYWORDS:
        if kw in text_lower:
            return "medium"
    return "low"

def msg_hash(msg):
    """Hash a message for deduplication"""
    return hashlib.md5(f"{msg['sender']}:{msg['text']}".encode()).hexdigest()[:12]

def parse_messages(since_timestamp=0):
    """Parse messages file and return new messages"""
    messages = []
    try:
        with open(MESSAGES_FILE, 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split('|', 4)
                if len(parts) < 5:
                    continue
                
                ts_str, channel, sender, distance, text = parts
                try:
                    ts = datetime.fromisoformat(ts_str.replace('Z', '+00:00'))
                    ts_epoch = ts.timestamp()
                except:
                    continue
                
                if ts_epoch > since_timestamp:
                    messages.append({
                        "timestamp": ts_str,
                        "ts_epoch": ts_epoch,
                        "channel": channel,
                        "sender": sender,
                        "distance": distance,
                        "text": text
                    })
    except FileNotFoundError:
        pass
    
    return messages

def check_messages():
    """
    Check for new interesting messages.
    Returns dict with alerts to send.
    """
    state = load_state()
    last_check = state.get("last_check", 0)
    seen_hashes = set(state.get("seen_hashes", []))
    
    messages = parse_messages(last_check)
    
    alerts = {
        "high": [],    # Emergency - send immediately
        "medium": [],  # Interesting - batch together
        "low": []      # Normal - only if very few
    }
    
    new_hashes = []
    
    for msg in messages:
        # Skip noise
        if is_noise(msg["text"]):
            continue
        
        # Skip duplicates
        h = msg_hash(msg)
        if h in seen_hashes:
            continue
        
        new_hashes.append(h)
        priority = get_priority(msg["text"])
        alerts[priority].append(msg)
    
    # Update state
    state["last_check"] = max([m["ts_epoch"] for m in messages]) if messages else last_check
    state["seen_hashes"] = list(seen_hashes) + new_hashes
    save_state(state)
    
    return alerts

def format_alert(msg, emoji="📡"):
    """Format a message for alerting"""
    dist = msg["distance"] if msg["distance"] != "?" else "unknown"
    return f"{emoji} [{msg['channel']}] {msg['sender']} ({dist}): {msg['text']}"

def main():
    """Main check - prints alerts in JSON format for agent to process"""
    alerts = check_messages()
    
    # Include all non-noise messages (not just high/medium priority)
    all_interesting = alerts["high"] + alerts["medium"] + alerts["low"]
    
    output = {
        "high_priority": [format_alert(m, "🚨") for m in alerts["high"]],
        "interesting": [format_alert(m, "📡") for m in alerts["medium"]],
        "normal": [format_alert(m, "💬") for m in alerts["low"][:10]],  # Max 10 normal
        "all_messages": [format_alert(m) for m in all_interesting[:15]],  # Combined list
        "counts": {
            "high": len(alerts["high"]),
            "medium": len(alerts["medium"]),
            "low": len(alerts["low"]),
            "total": len(all_interesting)
        }
    }
    
    # Log what we found
    if any([alerts["high"], alerts["medium"]]):
        with open(LOG_FILE, 'a') as f:
            f.write(f"\n--- {datetime.utcnow().isoformat()} ---\n")
            for msg in alerts["high"] + alerts["medium"]:
                f.write(f"{format_alert(msg)}\n")
    
    print(json.dumps(output, indent=2))
    return output

if __name__ == "__main__":
    main()
```

### scripts/mqtt_bridge.py

```python
#!/usr/bin/env python3
"""
Meshtastic MQTT Bridge v2
- Receives global traffic from mqtt.meshtastic.org (JSON)
- Publishes map reports to mqtt.meshtastic.es (protobuf)
- Map visibility toggle via socket command
- Socket API on port 7331
"""

import meshtastic
import meshtastic.serial_interface
from pubsub import pub
import paho.mqtt.client as mqtt
import json
import time
import logging
import math
import socket
import threading
from datetime import datetime

# ═══════════════════════════════════════════════════════════════
# CONFIGURATION
# ═══════════════════════════════════════════════════════════════

SERIAL_PORT = "/dev/ttyACM0"
SEND_PORT = 7331

# Global MQTT (receive traffic)
MQTT_GLOBAL_BROKER = "mqtt.meshtastic.org"
MQTT_GLOBAL_PORT = 1883
MQTT_GLOBAL_USER = "meshdev"
MQTT_GLOBAL_PASS = "large4cats"
MQTT_GLOBAL_ROOT = "msh/EU_868/2/json"

# Spanish Map MQTT (publish position)
MQTT_MAP_BROKER = "mqtt.meshtastic.es"
MQTT_MAP_PORT = 1883
MQTT_MAP_USER = "meshdev"
MQTT_MAP_PASS = "large4cats"

# My location (set your coordinates)
MY_LAT = 0.0  # Set your latitude
MY_LON = 0.0  # Set your longitude

# State
MAP_ENABLED = True  # Toggle via socket command

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
log = logging.getLogger("bridge")

mesh_interface = None
mqtt_global = None  # For receiving global traffic
mqtt_map = None     # For publishing to Spanish map
node_positions = {}

# ═══════════════════════════════════════════════════════════════
# UTILITIES
# ═══════════════════════════════════════════════════════════════

def haversine_distance(lat1, lon1, lat2, lon2):
    """Calculate distance between two points in km"""
    R = 6371
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    dlat, dlon = lat2 - lat1, lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    return R * 2 * math.asin(math.sqrt(a))

def get_distance_str(node_id):
    """Get distance string for a node"""
    if node_id in node_positions:
        pos = node_positions[node_id]
        dist = haversine_distance(MY_LAT, MY_LON, pos['lat'], pos['lon'])
        if dist < 1:
            return f"{dist*1000:.0f}m"
        elif dist < 100:
            return f"{dist:.1f}km"
        return f"{dist:.0f}km"
    return "?"

# ═══════════════════════════════════════════════════════════════
# MESH HANDLERS
# ═══════════════════════════════════════════════════════════════

def on_mesh_receive(packet, interface):
    """Handle incoming mesh messages"""
    try:
        decoded = packet.get('decoded', {})
        text = decoded.get('text', '')
        sender = packet.get('fromId', 'unknown')
        
        if text:
            log.info(f"📻 RF [{sender}]: {text}")
            # Log to messages file
            with open('/tmp/mesh_messages.txt', 'a') as f:
                f.write(f"{datetime.utcnow().isoformat()}|RF|{sender}|local|{text}\n")
    except Exception as e:
        log.error(f"Mesh receive error: {e}")

# ═══════════════════════════════════════════════════════════════
# GLOBAL MQTT (receive traffic)
# ═══════════════════════════════════════════════════════════════

def on_global_connect(client, userdata, flags, rc, props=None):
    if rc == 0:
        log.info(f"✓ Global MQTT connected ({MQTT_GLOBAL_BROKER})")
        client.subscribe([(f"{MQTT_GLOBAL_ROOT}/#", 0)])
        log.info(f"✓ Subscribed to {MQTT_GLOBAL_ROOT}/#")
    else:
        log.error(f"Global MQTT failed: {rc}")

def on_global_message(client, userdata, msg):
    """Handle incoming global MQTT messages"""
    global node_positions
    try:
        topic = msg.topic
        payload = msg.payload.decode('utf-8', errors='ignore')
        
        # Skip our own messages
        if "!YOUR_NODE_ID" in topic:
            return
        
        try:
            data = json.loads(payload)
        except:
            return
        
        sender = data.get('sender', data.get('from', 'unknown'))
        if isinstance(sender, int):
            sender = f"!{sender:08x}"
        
        # Track positions
        payload_data = data.get('payload', {})
        if isinstance(payload_data, dict):
            lat_i = payload_data.get('latitude_i')
            lon_i = payload_data.get('longitude_i')
            if lat_i and lon_i:
                lat, lon = lat_i / 1e7, lon_i / 1e7
                if -90 <= lat <= 90 and -180 <= lon <= 180:
                    node_positions[sender] = {
                        'lat': lat, 'lon': lon,
                        'last_seen': time.time()
                    }
        
        # Extract text messages
        text = None
        if isinstance(payload_data, dict) and 'text' in payload_data:
            text = payload_data.get('text')
        elif data.get('type') == 'sendtext':
            text = data.get('payload')
            if isinstance(text, dict):
                text = text.get('text')
        
        # Log text messages
        if text and isinstance(text, str) and len(text) > 1:
            channel = topic.split('/')[-2] if '/' in topic else 'unknown'
            dist = get_distance_str(sender)
            log.info(f"💬 [{channel}] {sender} ({dist}): {text}")
            
            with open('/tmp/mesh_messages.txt', 'a') as f:
                f.write(f"{datetime.utcnow().isoformat()}|{channel}|{sender}|{dist}|{text}\n")
            
            # Save node cache periodically
            if len(node_positions) % 10 == 0:
                try:
                    with open('/tmp/mesh_nodes.json', 'w') as f:
                        json.dump(node_positions, f)
                except:
                    pass
                    
    except Exception as e:
        log.error(f"Global MQTT error: {e}")

# ═══════════════════════════════════════════════════════════════
# MAP MQTT (publish to Spanish map)
# ═══════════════════════════════════════════════════════════════

def on_map_connect(client, userdata, flags, rc, props=None):
    if rc == 0:
        log.info(f"✓ Map MQTT connected ({MQTT_MAP_BROKER})")
    else:
        log.error(f"Map MQTT failed: {rc}")

def publish_map_report():
    """Publish position to Spanish map (protobuf format)"""
    global mesh_interface, mqtt_map, MAP_ENABLED
    
    if not MAP_ENABLED:
        log.info("📍 Map report skipped (disabled)")
        return
    
    if not mesh_interface or not mqtt_map:
        log.warning("Map report skipped: no connection")
        return
    
    try:
        from meshtastic.protobuf import mqtt_pb2, mesh_pb2, portnums_pb2
        
        my_node = mesh_interface.getMyNodeInfo()
        if not my_node:
            return
        
        pos = my_node.get('position', {})
        lat, lon = pos.get('latitude'), pos.get('longitude')
        
        if not lat or not lon:
            log.info("Map report skipped: no GPS fix")
            return
        
        my_info = mesh_interface.myInfo
        metadata = mesh_interface.metadata
        user = my_node.get('user', {})
        node_num = my_info.my_node_num
        
        # Fuzzy position (~2km)
        lat_fuzzy = round(lat * 50) / 50
        lon_fuzzy = round(lon * 50) / 50
        
        # Create MapReport protobuf
        map_report = mqtt_pb2.MapReport()
        map_report.long_name = user.get('longName', 'Unknown')
        map_report.short_name = user.get('shortName', '??')
        map_report.latitude_i = int(lat_fuzzy * 1e7)
        map_report.longitude_i = int(lon_fuzzy * 1e7)
        map_report.altitude = int(pos.get('altitude', 0))
        map_report.hw_model = mesh_pb2.HardwareModel.RAK4631
        map_report.firmware_version = metadata.firmware_version if metadata else "unknown"
        map_report.num_online_local_nodes = 1
        
        # Create ServiceEnvelope
        envelope = mqtt_pb2.ServiceEnvelope()
        envelope.packet.id = int(time.time()) & 0xFFFFFFFF
        setattr(envelope.packet, 'from', node_num)
        envelope.packet.to = 0xFFFFFFFF
        envelope.packet.decoded.portnum = portnums_pb2.PortNum.MAP_REPORT_APP
        envelope.packet.decoded.payload = map_report.SerializeToString()
        envelope.channel_id = "LongFast"
        envelope.gateway_id = f"!{node_num:08x}"
        
        mqtt_map.publish("msh/EU_868/2/map/", envelope.SerializeToString(), retain=False)
        log.info(f"📍 Map report: {lat_fuzzy:.2f}, {lon_fuzzy:.2f}")
        
    except Exception as e:
        log.error(f"Map report error: {e}")
        import traceback
        traceback.print_exc()

# ═══════════════════════════════════════════════════════════════
# SOCKET API (port 7331)
# ═══════════════════════════════════════════════════════════════

def handle_socket_client(conn, addr):
    """Handle socket commands"""
    global MAP_ENABLED
    try:
        data = conn.recv(4096).decode().strip()
        if not data:
            return
        
        cmd = json.loads(data)
        action = cmd.get('cmd', '')
        response = {"ok": False, "error": "unknown command"}
        
        if action == 'send':
            # Send message via mesh
            text = cmd.get('text', '')
            if text and mesh_interface:
                mesh_interface.sendText(text)
                log.info(f"📤 Sent: {text}")
                response = {"ok": True, "sent": text}
            else:
                response = {"ok": False, "error": "no text or no mesh"}
        
        elif action == 'nodes':
            # List known nodes
            nodes = []
            if mesh_interface:
                for node in mesh_interface.nodes.values():
                    user = node.get('user', {})
                    nodes.append({
                        'id': user.get('id', '?'),
                        'name': user.get('longName', 'Unknown'),
                        'short': user.get('shortName', '??'),
                        'lastHeard': node.get('lastHeard', 0)
                    })
            response = {"ok": True, "nodes": nodes}
        
        elif action == 'status':
            # Get status
            response = {
                "ok": True,
                "map_enabled": MAP_ENABLED,
                "global_mqtt": mqtt_global.is_connected() if mqtt_global else False,
                "map_mqtt": mqtt_map.is_connected() if mqtt_map else False,
                "mesh": mesh_interface is not None,
                "cached_nodes": len(node_positions)
            }
        
        elif action == 'map':
            # Toggle or set map visibility
            enable = cmd.get('enable')
            if enable is None:
                MAP_ENABLED = not MAP_ENABLED
            else:
                MAP_ENABLED = bool(enable)
            log.info(f"📍 Map reporting: {'ON' if MAP_ENABLED else 'OFF'}")
            response = {"ok": True, "map_enabled": MAP_ENABLED}
        
        elif action == 'map_now':
            # Force immediate map report
            publish_map_report()
            response = {"ok": True, "map_enabled": MAP_ENABLED}
        
        conn.send(json.dumps(response).encode())
        
    except Exception as e:
        log.error(f"Socket error: {e}")
        try:
            conn.send(json.dumps({"ok": False, "error": str(e)}).encode())
        except:
            pass
    finally:
        conn.close()

def socket_server():
    """Run socket API server"""
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(('127.0.0.1', SEND_PORT))
    server.listen(5)
    log.info(f"✓ Socket API on port {SEND_PORT}")
    
    while True:
        try:
            conn, addr = server.accept()
            threading.Thread(target=handle_socket_client, args=(conn, addr), daemon=True).start()
        except Exception as e:
            log.error(f"Socket server error: {e}")

def map_reporter():
    """Periodic map reports"""
    time.sleep(60)
    log.info("Map reporter: first report...")
    publish_map_report()
    while True:
        time.sleep(300)  # Every 5 min
        publish_map_report()

# ═══════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════

def main():
    global mesh_interface, mqtt_global, mqtt_map, node_positions
    
    log.info("=" * 50)
    log.info("Meshtastic MQTT Bridge v2")
    log.info(f"  Global: {MQTT_GLOBAL_BROKER} (receive)")
    log.info(f"  Map:    {MQTT_MAP_BROKER} (publish)")
    log.info("=" * 50)
    
    # Load cached positions
    try:
        with open('/tmp/mesh_nodes.json', 'r') as f:
            node_positions = json.load(f)
        log.info(f"Loaded {len(node_positions)} cached positions")
    except:
        pass
    
    # Connect to mesh
    log.info(f"Connecting to mesh: {SERIAL_PORT}")
    mesh_interface = meshtastic.serial_interface.SerialInterface(devPath=SERIAL_PORT)
    pub.subscribe(on_mesh_receive, "meshtastic.receive")
    log.info("✓ Mesh connected")
    
    # Start socket API
    threading.Thread(target=socket_server, daemon=True).start()
    
    # Connect to global MQTT (receive)
    mqtt_global = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    mqtt_global.username_pw_set(MQTT_GLOBAL_USER, MQTT_GLOBAL_PASS)
    mqtt_global.on_connect = on_global_connect
    mqtt_global.on_message = on_global_message
    mqtt_global.connect(MQTT_GLOBAL_BROKER, MQTT_GLOBAL_PORT, 60)
    mqtt_global.loop_start()
    
    # Connect to map MQTT (publish)
    mqtt_map = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    mqtt_map.username_pw_set(MQTT_MAP_USER, MQTT_MAP_PASS)
    mqtt_map.on_connect = on_map_connect
    mqtt_map.connect(MQTT_MAP_BROKER, MQTT_MAP_PORT, 60)
    mqtt_map.loop_start()
    
    # Start map reporter
    threading.Thread(target=map_reporter, daemon=True).start()
    log.info("✓ Map reporter enabled (every 5 min)")
    
    log.info("")
    log.info("🌉 Bridge v2 running!")
    log.info("")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        log.info("Shutting down...")
    finally:
        if mqtt_global:
            mqtt_global.loop_stop()
            mqtt_global.disconnect()
        if mqtt_map:
            mqtt_map.loop_stop()
            mqtt_map.disconnect()
        if mesh_interface:
            mesh_interface.close()

if __name__ == "__main__":
    main()
```

