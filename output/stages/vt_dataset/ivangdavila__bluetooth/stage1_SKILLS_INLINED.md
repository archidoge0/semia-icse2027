---
name: Bluetooth
description: Discover, connect, and control Bluetooth devices with automatic profile learning, cross-platform tools, and device management.
---

## Core Workflow

1. **Scan** — Discover nearby devices
2. **Identify** — Match against known profiles or learn new device
3. **Connect** — Establish link with appropriate protocol
4. **Execute** — Send commands, read data, manage state
5. **Learn** — Update device profile based on interaction success/failure

---

## Quick Reference

| Need | Load |
|------|------|
| CLI commands by platform | `tools.md` |
| Device profile management | `profiles.md` |
| Security rules and warnings | `security.md` |
| Patterns by use case | `use-cases.md` |

---

## Workspace

Store device profiles and interaction history:

```
~/bluetooth/
├── profiles/         # Known device configs (one file per device)
├── history.md        # Interaction log with success/failure
└── pending.md        # Devices discovered but not profiled
```

---

## Critical Rules

1. **Never auto-connect** to unknown devices — require explicit user confirmation
2. **Whitelist first** — only interact with pre-authorized devices
3. **Log everything** — every connection attempt, command, result
4. **Fail gracefully** — if device unreachable, retry with backoff, then report
5. **Profile learning** — when something works, save it; when it fails, note why

---

## Platform Detection

| OS | Primary Tool | Fallback |
|----|--------------|----------|
| Linux | `bluetoothctl` | `hcitool`, `gatttool` |
| macOS | `blueutil` | `system_profiler`, CoreBluetooth |
| Windows | WinRT/PowerShell | `pnputil` for enumeration |
| Cross-platform | Bleak (Python) | Noble (Node.js) |

---

## Device Interaction Pattern

```
1. Check ~/bluetooth/profiles/ for device
2. If known → load profile, use saved commands
3. If unknown → scan characteristics, discover capabilities
4. Execute requested action
5. Verify result (read state, check acknowledgment)
6. Update profile: what worked, what failed, timing
```

## [Additional Markdown]

### profiles.md

# Device Profile Management

## Profile Structure

Each device gets a file in `~/bluetooth/profiles/`:

```markdown
# Device: Living Room Speaker

## Identity
- **MAC:** AA:BB:CC:DD:EE:FF
- **Name:** JBL Flip 5
- **Type:** audio/speaker
- **First seen:** 2024-01-15
- **Last connected:** 2024-02-10

## Connection
- **Protocol:** A2DP (Classic Bluetooth)
- **Pairing:** PIN required (0000)
- **Auto-connect:** yes
- **RSSI typical:** -55 to -70 dBm

## Capabilities
- Play/pause via AVRCP
- Volume control (0-127)
- Battery level readable
- No microphone

## Commands That Work
- `blueutil --connect AA:BB:CC` → connects in ~2s
- AVRCP play: reliable
- AVRCP next/prev: reliable

## Known Issues
- Disconnects if idle >10 min
- Needs re-pair after firmware update
- Volume sync with macOS is laggy

## Notes
- User prefers this for kitchen music
- Connected to Mac mini primarily
```

---

## Creating New Profiles

When encountering unknown device:

1. **Discover basics**
   ```bash
   # Linux
   bluetoothctl info XX:XX:XX

   # macOS
   blueutil --info XX:XX:XX
   ```

2. **Identify device type**
   - Check advertised services (A2DP, HID, GATT)
   - Note manufacturer from OUI lookup
   - Ask user what the device is

3. **Test connection**
   - Attempt pair, note PIN requirements
   - Attempt connect, note time and stability
   - Try basic commands for device type

4. **Document findings**
   - Create profile file with observed behavior
   - Mark confidence level (new device = low confidence)

---

## Profile Learning (Sponge System)

### After Each Interaction

Update the profile with:
- Did command succeed? → add to "Commands That Work"
- Did command fail? → add to "Known Issues"
- New capability discovered? → add to "Capabilities"
- Timing observations? → update connection notes

### Confidence Scoring

```
new device:        ★☆☆☆☆
basic commands ok: ★★☆☆☆
stable connection: ★★★☆☆
full capabilities: ★★★★☆
battle-tested:     ★★★★★
```

### Profile Aging

If device not seen in 90 days:
- Mark as "possibly stale"
- Don't auto-delete (user might travel with device)
- On next connection, re-verify profile

---

## Device Type Templates

### Audio (Speaker/Headphones)
```
Capabilities: play, pause, next, prev, volume, battery
Protocol: A2DP + AVRCP
Test: play audio, verify sound, check volume control
```

### Smart Home (Lights/Locks)
```
Capabilities: depends on GATT services
Protocol: BLE with custom characteristics
Test: toggle state, verify change, note timing
```

### Fitness (Wearables)
```
Capabilities: heart rate, steps, battery, sync
Protocol: BLE GATT
Test: read live values, compare to device display
```

### Input (Keyboards/Mice)
```
Capabilities: HID reports
Protocol: HID over GATT or Classic
Test: press keys, verify input registered
```

---

## Searching Profiles

```bash
# Find all audio devices
grep -l "Type: audio" ~/bluetooth/profiles/*.md

# Find devices with connection issues
grep -l "Known Issues" ~/bluetooth/profiles/*.md

# Find recently used
ls -lt ~/bluetooth/profiles/ | head -10
```

### security.md

# Bluetooth Security Rules

## Mandatory Rules

### 1. Device Whitelisting
- **Only interact with pre-authorized devices**
- First connection requires explicit user confirmation
- Store approved devices in `~/bluetooth/profiles/`
- Unknown devices go to `~/bluetooth/pending.md` for review

### 2. Connection Logging
- Log every connection attempt with timestamp
- Log every command sent and result received
- Log disconnections (graceful and unexpected)
- Retain logs for troubleshooting and audit

### 3. Pairing Confirmation
- **Never auto-accept pairing requests**
- Display pairing code to user for verification
- Require explicit "yes" before completing pair
- Document PIN/passkey in profile (if static)

### 4. Timeout Enforcement
- Connection attempts: 15 second timeout
- Command execution: 5 second timeout
- Idle connections: disconnect after 5 minutes
- Scanning: stop after 30 seconds unless user extends

---

## NEVER Do These

| Action | Why Dangerous |
|--------|---------------|
| Auto-connect to new devices | Could be attacker's device with spoofed name |
| Continuous scanning | Reveals your presence, drains battery, attracts attacks |
| Store pairing keys in plain text | Keys allow reconnection without consent |
| Send credentials over BLE | BLE encryption is weak, often absent |
| Trust device name | Names are trivially spoofed |
| Ignore weak signal devices | Except: -80dBm+ is suspicious (distant attacker) |
| Expose MAC addresses externally | MAC = persistent identifier = privacy leak |

---

## Known Vulnerabilities

### BLE Just Works Pairing
- Zero authentication in many devices
- MITM trivial during pairing
- **Mitigation:** Verify device physically when pairing

### MAC Address Tracking
- Fixed MACs enable location tracking
- Some devices rotate MACs (iPhones)
- **Mitigation:** Never log MACs to external services

### Replay Attacks
- Captured commands can be replayed
- Devices without timestamps are vulnerable
- **Mitigation:** Use sequence numbers if supported

### BlueBorne-style Attacks
- Stack vulnerabilities in OS Bluetooth implementation
- **Mitigation:** Keep OS updated, disable Bluetooth when not needed

---

## Security Checklist Before New Device

- [ ] Is this device from a known manufacturer?
- [ ] Did user physically verify the device is nearby?
- [ ] Is there a pairing code to confirm?
- [ ] Is the signal strength reasonable (not suspiciously strong)?
- [ ] Does the device name match expected?

---

## Incident Response

### Unexpected Device Appears
1. Add to `~/bluetooth/pending.md` with timestamp
2. Alert user: "Unknown device 'XX' discovered nearby"
3. Do NOT connect or respond to pairing
4. Log RSSI for potential location analysis

### Command Failure Pattern
1. Log failure details
2. After 3 consecutive failures: alert user
3. Check if device still in range
4. Consider: device compromised? firmware issue?

### Suspected Spoofing
1. Note: same name, different MAC = red flag
2. Alert user immediately
3. Do NOT connect
4. Log all details for analysis

---

## Privacy Considerations

- Bluetooth reveals device presence to anyone scanning
- Your devices' MACs can be used to track you
- Device names often contain personal info (e.g., "John's AirPods")
- **Recommendation:** Use generic device names
- **Recommendation:** Disable Bluetooth when not actively using

### tools.md

# Bluetooth Tools Reference

## Linux

### bluetoothctl (Primary)
```bash
# Start interactive mode
bluetoothctl

# Inside bluetoothctl:
power on                    # Enable adapter
scan on                     # Start discovery
devices                     # List discovered
pair XX:XX:XX:XX:XX:XX      # Pair device
connect XX:XX:XX:XX:XX:XX   # Connect
info XX:XX:XX:XX:XX:XX      # Device details
disconnect                  # Disconnect current
```

### gatttool (BLE GATT operations)
```bash
# Connect and interactive
gatttool -b XX:XX:XX:XX:XX:XX -I

# Read characteristic
char-read-hnd 0x0025

# Write characteristic
char-write-cmd 0x0025 0100
```

### btmon (Packet capture)
```bash
# Capture HCI traffic (requires root)
sudo btmon

# Save to file
sudo btmon -w capture.btsnoop
```

---

## macOS

### blueutil
```bash
# Install
brew install blueutil

# Commands
blueutil --power 1              # Enable Bluetooth
blueutil --discoverable 1       # Make discoverable
blueutil --inquiry 5            # Scan for 5 seconds
blueutil --pair XX:XX:XX        # Pair device
blueutil --connect XX:XX:XX     # Connect
blueutil --disconnect XX:XX:XX  # Disconnect
blueutil --info XX:XX:XX        # Device info
blueutil --paired               # List paired devices
```

### system_profiler
```bash
# List Bluetooth info
system_profiler SPBluetoothDataType

# JSON output
system_profiler SPBluetoothDataType -json
```

---

## Windows

### PowerShell
```powershell
# List Bluetooth devices
Get-PnpDevice -Class Bluetooth

# Device properties
Get-PnpDeviceProperty -InstanceId "BTHENUM\..."

# Enable/Disable adapter
# (Requires third-party tools or WinRT)
```

### WinRT (via Python/C#)
```python
# Use Bleak library for cross-platform BLE on Windows
```

---

## Cross-Platform Libraries

### Bleak (Python) — Recommended
```bash
pip install bleak
```

```python
import asyncio
from bleak import BleakScanner, BleakClient

# Scan
async def scan():
    devices = await BleakScanner.discover()
    for d in devices:
        print(f"{d.name}: {d.address}")

# Connect and read
async def read_device(address):
    async with BleakClient(address) as client:
        services = client.services
        for s in services:
            print(f"Service: {s.uuid}")
            for c in s.characteristics:
                print(f"  Char: {c.uuid}")
                if "read" in c.properties:
                    value = await client.read_gatt_char(c.uuid)
                    print(f"    Value: {value}")
```

### Noble (Node.js)
```javascript
const noble = require('@abandonware/noble');

noble.on('stateChange', (state) => {
    if (state === 'poweredOn') noble.startScanning();
});

noble.on('discover', (peripheral) => {
    console.log(peripheral.advertisement.localName, peripheral.address);
});
```

---

## Tool Selection Guide

| Task | Linux | macOS | Windows | Cross-Platform |
|------|-------|-------|---------|----------------|
| Quick scan | bluetoothctl | blueutil | - | Bleak |
| Pair device | bluetoothctl | blueutil | Settings GUI | - |
| BLE GATT | gatttool/bluetoothctl | - | - | Bleak |
| Packet capture | btmon | PacketLogger | Wireshark | - |
| Scripting | bluetoothctl | blueutil | - | Bleak/Noble |

### use-cases.md

# Bluetooth Use Cases

## Audio Devices

### Switching Between Devices
User: "Switch to my headphones"
```
1. Check ~/bluetooth/profiles/ for device with type: audio/headphones
2. If current audio device connected → disconnect gracefully
3. Connect to headphones using saved connection method
4. Verify audio routing changed (play test sound if uncertain)
5. Confirm to user: "Switched to Sony WH-1000XM5"
```

### Multi-Device Management
User: "List my audio devices"
```
1. Read all profiles with type: audio/*
2. For each, check connection status
3. Present: name, type, status, battery if available
```

### Audio Quality Settings
User: "Enable high quality mode"
```
1. Check if device supports aptX/LDAC/AAC
2. Adjust codec priority in system settings
3. May require reconnection to apply
4. Verify with: "Codec now: aptX HD"
```

---

## Smart Home

### Scene Execution
User: "Goodnight mode"
```
1. Lookup devices tagged "bedroom" or "goodnight-scene"
2. For each:
   - Lights → off or dim to 5%
   - Locks → verify locked
   - Thermostat → night temp
3. Execute in parallel where possible
4. Report failures: "Bedroom lamp didn't respond, retrying..."
```

### Device Discovery
User: "Find new devices"
```
1. Confirm: "Scanning for 30 seconds. Make sure devices are in pairing mode."
2. Scan with appropriate tool
3. Filter out already-profiled devices
4. Present new devices: "Found 2 new: 'LED Strip' and 'SmartPlug'"
5. Offer to profile each
```

### Troubleshooting
User: "The kitchen light isn't responding"
```
1. Load profile for kitchen light
2. Check if in range (recent RSSI readings)
3. Attempt reconnection
4. If fails: suggest power cycle, re-pair
5. Update profile with issue and resolution
```

---

## Fitness Wearables

### Data Extraction
User: "Get my workout from the watch"
```
1. Connect to fitness device
2. Read workout data from relevant GATT characteristics
3. Parse into standard format (FIT/TCX preferred)
4. Save to designated location
5. Offer to sync to Strava/Garmin Connect
```

### Live Metrics
User: "Show my heart rate"
```
1. Connect to HR sensor
2. Subscribe to heart rate characteristic
3. Stream readings: "Current: 72 bpm"
4. Maintain connection until user says stop
5. Log session for history
```

### Multi-Device Sync
User: "Sync everything"
```
1. List all fitness devices in profiles
2. Connect to each sequentially
3. Extract new data from each
4. Consolidate into unified health log
5. Push to configured apps (Health, Strava, etc.)
```

---

## Development/Maker

### Device Analysis
User: "What can this device do?"
```
1. Connect to device
2. Enumerate all GATT services
3. For each service:
   - Identify by UUID (check standard UUIDs first)
   - List characteristics with properties (read/write/notify)
4. Present structured view:
   "Service: Heart Rate (0x180D)
    - Measurement (notify): reads HR data
    - Body Sensor Location (read): where sensor is worn"
```

### Protocol Reverse Engineering
User: "Capture traffic from this device"
```
1. Start btmon/PacketLogger
2. Perform device interactions
3. Capture HCI/GATT traffic
4. Help decode: "Looks like characteristic 0x2A19 is battery level"
5. Save capture for analysis
```

### Creating Device Profile
User: "Figure out how to control this LED strip"
```
1. Connect and enumerate services
2. Find likely control characteristic (writeable, in custom service)
3. Experiment with values: 0x00, 0x01, 0xFF
4. Correlate observed behavior
5. Document in profile: "Write 0x01 to char X turns on"
```

---

## Common Patterns

### Connection Template
```
1. Load profile (or discover if new)
2. Check device in range
3. Connect with timeout
4. Verify connection (read a known characteristic)
5. Execute requested operation
6. Verify result
7. Update profile with outcome
8. Disconnect gracefully (or maintain per profile settings)
```

### Error Recovery
```
1. First failure: retry immediately
2. Second failure: wait 2 seconds, retry
3. Third failure: alert user, offer diagnostics
4. Log all attempts for pattern analysis
```

### Batch Operations
```
When multiple devices need commands:
1. Sort by priority (user-facing first)
2. Execute in parallel where independent
3. Collect results
4. Report summary: "3/4 devices responded, retrying kitchen light..."
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "bluetooth",
  "displayName": "Bluetooth",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770939599011,
    "commit": "https://github.com/openclaw/skills/commit/4f4fce70ea66318985859f9e3076895c1485276b"
  },
  "history": []
}
```

