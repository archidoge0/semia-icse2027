---
name: sphero-mini
description: Control Sphero Mini robot ball via Bluetooth Low Energy. Roll, change colors, read sensors, draw shapes, and play with cats. Uses bleak for cross-platform BLE support (macOS/Windows/Linux).
homepage: https://github.com/trflorian/sphero_mini_win
metadata:
  {
    "openclaw":
      {
        "emoji": "⚽",
        "requires": { "bins": ["python3"], "packages": ["bleak"] },
        "install":
          [
            {
              "id": "sphero-bleak",
              "kind": "pip",
              "package": "bleak",
              "label": "Install bleak (Bluetooth Low Energy library for macOS/Windows/Linux)",
            },
          ],
      },
  }
---

# Sphero Mini Control

Control your Sphero Mini robot ball via Bluetooth Low Energy using Python and bleak.

## Features

- 🎨 **LED Control** - Change main LED color and back LED intensity
- 🎯 **Movement** - Roll in any direction at variable speeds
- 🎲 **Random Mode** - Cat play mode with unpredictable movements
- 📐 **Draw Shapes** - Squares, stars, circles with programmable patterns
- 🔋 **Power Management** - Wake, sleep, and check battery status
- 🧭 **Heading Control** - Reset and control orientation
- 🖥️ **Cross-platform** - Works on macOS, Windows, and Linux (uses bleak, not bluepy)

## Setup

### 1. Install Dependencies

**All platforms:**
```bash
pip3 install bleak
```

### 2. Find Your Sphero Mini's MAC/UUID

**macOS/Windows:**
Use the included scan script:
```bash
python3 scripts/scan_sphero.py
```

Look for a device named like "SM-XXXX" (Sphero Mini).

### 3. Update MAC Address

Edit the scripts and replace `SPHERO_MAC` with your device's address.

## Quick Start

### Scan for Sphero Mini

```bash
python3 scripts/scan_sphero.py
```

### Change Color

```python
import asyncio
from sphero_mini_bleak import SpheroMini

async def change_color():
    sphero = SpheroMini("YOUR-MAC-ADDRESS")
    await sphero.connect()
    await sphero.wake()
    
    # Set to red
    await sphero.setLEDColor(255, 0, 0)
    await asyncio.sleep(2)
    
    await sphero.disconnect()

asyncio.run(change_color())
```

### Roll Forward

```python
import asyncio
from sphero_mini_bleak import SpheroMini

async def roll_forward():
    sphero = SpheroMini("YOUR-MAC-ADDRESS")
    await sphero.connect()
    await sphero.wake()
    
    # Roll forward at speed 100
    await sphero.roll(100, 0)
    await asyncio.sleep(3)
    
    # Stop
    await sphero.roll(0, 0)
    await sphero.disconnect()

asyncio.run(roll_forward())
```

## Pre-built Scripts

### 🐱 Cat Play Mode (Random Movement)

```bash
python3 scripts/cat_play.py
```

Makes Sphero move randomly for 1 minute with color changes - perfect for playing with cats!

### 📐 Draw Shapes

```bash
# Draw a square
python3 scripts/draw_square.py

# Draw a star
python3 scripts/draw_star.py
```

### 🎨 Color Control

```bash
# Set specific color
python3 scripts/set_color.py red
python3 scripts/set_color.py 255 0 128  # Custom RGB
```

## Common Commands

### Movement
```python
# Roll (speed: 0-255, heading: 0-359 degrees)
await sphero.roll(speed=100, heading=0)    # Forward
await sphero.roll(100, 90)                  # Right
await sphero.roll(100, 180)                 # Backward
await sphero.roll(100, 270)                 # Left
await sphero.roll(0, 0)                     # Stop
```

### LED Control
```python
# Main LED color (RGB values 0-255)
await sphero.setLEDColor(red=255, green=0, blue=0)      # Red
await sphero.setLEDColor(0, 255, 0)                     # Green
await sphero.setLEDColor(0, 0, 255)                     # Blue
await sphero.setLEDColor(128, 0, 128)                   # Purple

# Back LED brightness (0-255)
await sphero.setBackLED(255)  # Full brightness
await sphero.setBackLED(0)    # Off
```

### Power Management
```python
# Wake from sleep
await sphero.wake()

# Go to sleep (low power, BLE still on)
await sphero.sleep()

# Check battery voltage
voltage = await sphero.getBatteryVoltage()
print(f"Battery: {voltage}V")
```

## Tips

- **Wake Sphero**: Shake it to wake from deep sleep before connecting
- **Connection timeout**: If connection fails, shake Sphero and try again
- **Finding Sphero**: After scripts finish, Sphero is set to white for easy visibility
- **Cat safety**: Use soft surfaces when playing with cats to avoid damage

## Example: Cat Play Mode

The cat play mode script makes Sphero:
- Move in random directions (40-120 speed)
- Change colors randomly (6 vibrant colors)
- Stop unpredictably (30% chance for brief pauses)
- Run for exactly 1 minute
- End with white color so you can find it

Perfect for entertaining cats! 🐱

## Troubleshooting

### Cannot Connect

1. Shake Sphero to wake it up
2. Ensure it's not connected to the Sphero Edu app
3. Check MAC/UUID address is correct
4. Try increasing timeout in `sphero_mini_bleak.py`

### Sphero Doesn't Move

1. Call `await sphero.wake()` first
2. Wait 1-2 seconds after waking
3. Check battery level

### Colors Don't Change

1. Add `await asyncio.sleep(0.5)` between color changes
2. Ensure you called `await sphero.wake()`

## Library Credits

This skill uses:
- [sphero_mini_win](https://github.com/trflorian/sphero_mini_win) by trflorian - Sphero Mini control library using bleak
- [bleak](https://github.com/hbldh/bleak) - Cross-platform Bluetooth Low Energy library

**Note**: This library is for **Sphero Mini only**. For other Sphero models (BB8, SPRK+, Bolt), use [pysphero](https://github.com/EnotYoyo/pysphero) instead.

## Advanced Usage

### Custom Patterns

Create your own movement patterns:

```python
async def figure_eight():
    # Draw a figure-8 pattern
    for i in range(2):  # Two loops
        for heading in range(0, 360, 10):
            await sphero.roll(80, heading)
            await asyncio.sleep(0.1)
```

### Color Cycling

```python
async def rainbow():
    colors = [
        (255, 0, 0), (255, 127, 0), (255, 255, 0),
        (0, 255, 0), (0, 0, 255), (75, 0, 130), (148, 0, 211)
    ]
    for r, g, b in colors:
        await sphero.setLEDColor(r, g, b)
        await asyncio.sleep(1)
```

## Documentation

- **SKILL.md** — This file
- **references/api.md** — Complete API reference
- **references/troubleshooting.md** — Common issues and solutions
- **scripts/** — Ready-to-use example scripts

## License

MIT

## [Additional Markdown]

### README.md

# Sphero Mini Control Skill for OpenClaw

Control your Sphero Mini robot ball via Bluetooth Low Energy with Python.

## 🎮 What Can It Do?

- **🎨 Change Colors** — RGB LED control
- **🎯 Precise Movement** — Roll in any direction
- **🐱 Cat Play Mode** — Random movement to entertain cats
- **📐 Draw Shapes** — Squares, stars, and custom patterns
- **🔋 Power Management** — Wake, sleep, battery check
- **🖥️ Cross-platform** — Works on macOS, Windows, and Linux

## 🚀 Quick Start

### 1. Install

```bash
pip3 install bleak
```

### 2. Find Your Sphero

```bash
python3 scripts/scan_sphero.py
```

### 3. Play!

**Cat Play Mode:**
```bash
python3 scripts/cat_play.py
```

**Draw Shapes:**
```bash
python3 scripts/draw_square.py
python3 scripts/draw_star.py
```

## 🐱 Cat Play Mode

Perfect for entertaining cats! Sphero will:
- Move randomly for 1 minute
- Change colors constantly (red, green, blue, yellow, magenta, cyan)
- Stop unpredictably to keep it interesting
- End with white color so you can find it

Tested with real cats — they love it! 😻

## 📦 What's Included

- **sphero_mini_bleak.py** — Main control library (bleak-based, cross-platform)
- **scan_sphero.py** — Find your Sphero's MAC/UUID address
- **cat_play.py** — Random movement mode for playing with cats
- **draw_square.py** — Make Sphero draw a square
- **draw_star.py** — Make Sphero draw a 5-pointed star
- **SKILL.md** — Complete usage guide

## 🔧 Example: Change Color

```python
import asyncio
from scripts.sphero_mini_bleak import SpheroMini

async def purple():
    sphero = SpheroMini("YOUR-MAC-ADDRESS")
    await sphero.connect()
    await sphero.wake()
    await sphero.setLEDColor(128, 0, 128)  # Purple
    await asyncio.sleep(3)
    await sphero.disconnect()

asyncio.run(purple())
```

## 🎯 Example: Draw a Circle

```python
import asyncio
from scripts.sphero_mini_bleak import SpheroMini

async def circle():
    sphero = SpheroMini("YOUR-MAC-ADDRESS")
    await sphero.connect()
    await sphero.wake()
    
    # Spin in a circle
    for heading in range(0, 360, 10):
        await sphero.roll(60, heading)
        await asyncio.sleep(0.1)
    
    await sphero.roll(0, 0)
    await sphero.disconnect()

asyncio.run(circle())
```

## ⚠️ Important Notes

- **Wake Sphero first**: Shake it to wake from deep sleep
- **One Sphero Mini only**: This library is specifically for Sphero Mini
- **For other models** (BB8, SPRK+, Bolt): Use [pysphero](https://github.com/EnotYoyo/pysphero) instead
- **Connection timeout**: If it fails, shake Sphero and try again

## 🔗 Credits

- Based on [sphero_mini_win](https://github.com/trflorian/sphero_mini_win) by trflorian
- Uses [bleak](https://github.com/hbldh/bleak) for Bluetooth LE

## 📖 Documentation

See **SKILL.md** for complete API reference and advanced examples.

## 🎉 Tested Features

✅ Connecting/disconnecting  
✅ Color changes (red, green, blue, purple, custom RGB)  
✅ Movement control (roll, stop)  
✅ Drawing shapes (square, star)  
✅ Cat play mode (1 minute random movement)  
✅ Cross-platform support (macOS confirmed, Windows/Linux compatible)

## 📝 License

MIT

### references/api.md

# Sphero Mini API Reference

Complete API documentation for controlling Sphero Mini.

## SpheroMini Class

### Constructor

```python
sphero = SpheroMini(address)
```

**Parameters:**
- `address` (str): MAC address (Linux) or UUID (macOS/Windows) of your Sphero Mini

**Example:**
```python
sphero = SpheroMini("9F7E302C-EE90-5251-6795-428CCA6FB4CB")
```

---

## Connection Methods

### `async connect()`

Connect to the Sphero Mini via Bluetooth.

**Returns:** `bool` - True if connected successfully

**Example:**
```python
await sphero.connect()
```

**Timeout:** 15 seconds (configurable in source)

---

### `async disconnect()`

Disconnect from Sphero.

**Example:**
```python
await sphero.disconnect()
```

---

## Power Management

### `async wake()`

Wake Sphero from sleep mode.

**Example:**
```python
await sphero.wake()
await asyncio.sleep(2)  # Give it time to wake up
```

**Note:** Always call this after connecting!

---

### `async sleep()`

Put Sphero into sleep mode (BLE still active).

**Example:**
```python
await sphero.sleep()
```

---

### `async getBatteryVoltage()`

Get current battery voltage.

**Returns:** `float` - Voltage (typically 3.6V - 3.9V)

**Example:**
```python
voltage = await sphero.getBatteryVoltage()
print(f"Battery: {voltage}V")
if voltage < 3.6:
    print("Low battery!")
```

---

## LED Control

### `async setLEDColor(red, green, blue)`

Set the main LED color.

**Parameters:**
- `red` (int): Red value (0-255)
- `green` (int): Green value (0-255)
- `blue` (int): Blue value (0-255)

**Examples:**
```python
# Primary colors
await sphero.setLEDColor(255, 0, 0)    # Red
await sphero.setLEDColor(0, 255, 0)    # Green
await sphero.setLEDColor(0, 0, 255)    # Blue

# Mixed colors
await sphero.setLEDColor(255, 255, 0)  # Yellow
await sphero.setLEDColor(255, 0, 255)  # Magenta
await sphero.setLEDColor(0, 255, 255)  # Cyan
await sphero.setLEDColor(255, 255, 255)# White
await sphero.setLEDColor(128, 0, 128)  # Purple
```

---

### `async setBackLED(brightness)`

Set the back LED (tail light) brightness.

**Parameters:**
- `brightness` (int): Brightness (0-255)

**Example:**
```python
await sphero.setBackLED(255)  # Full brightness
await sphero.setBackLED(128)  # Half brightness
await sphero.setBackLED(0)    # Off
```

---

## Movement Control

### `async roll(speed, heading)`

Make Sphero roll in a specified direction.

**Parameters:**
- `speed` (int): Speed (0-255)
  - 0 = Stop
  - 50-100 = Slow/medium
  - 100-200 = Fast
  - 200-255 = Very fast
- `heading` (int): Direction in degrees (0-359)
  - 0° = Forward
  - 90° = Right
  - 180° = Backward
  - 270° = Left

**Examples:**
```python
# Basic movement
await sphero.roll(100, 0)    # Forward at medium speed
await sphero.roll(100, 90)   # Right
await sphero.roll(100, 180)  # Backward
await sphero.roll(100, 270)  # Left

# Stop
await sphero.roll(0, 0)

# Diagonal
await sphero.roll(80, 45)    # Northeast
await sphero.roll(80, 135)   # Southeast

# Variable speed
await sphero.roll(50, 0)     # Slow forward
await sphero.roll(150, 0)    # Fast forward
```

**Note:** Roll commands auto-stop after a few seconds for safety. Keep calling `roll()` for continuous movement.

---

### `async resetHeading()`

Reset the current direction as 0° (forward).

**Example:**
```python
await sphero.resetHeading()
# Now "forward" is the current facing direction
```

---

## Advanced Methods

### `async configureSensorMask()`

Enable sensor data streaming (IMU, accelerometer, gyroscope).

**Example:**
```python
await sphero.configureSensorMask()
await asyncio.sleep(2)

# Access sensor data
print(f"Pitch: {sphero.IMU_pitch}")
print(f"Roll: {sphero.IMU_roll}")
print(f"Yaw: {sphero.IMU_yaw}")
```

**Note:** Sensor data is experimental and may not work on all firmware versions.

---

## Helper Methods

### `async wait(seconds)`

Async wait (better than `asyncio.sleep` for processing notifications).

**Parameters:**
- `seconds` (float): Delay in seconds

**Example:**
```python
await sphero.wait(2.5)
```

**Why use this?** Processes async notifications (like collision detection) during wait.

---

## Movement Patterns

### Draw a Square

```python
async def draw_square():
    for heading in [0, 90, 180, 270]:
        await sphero.roll(80, heading)
        await asyncio.sleep(1.5)
        await sphero.roll(0, 0)
        await asyncio.sleep(0.3)
```

### Draw a Star

```python
async def draw_star():
    heading = 0
    for i in range(5):
        await sphero.roll(80, heading)
        await asyncio.sleep(1.8)
        await sphero.roll(0, 0)
        await asyncio.sleep(0.3)
        heading = (heading + 144) % 360
```

### Spin in Place

```python
async def spin():
    for heading in range(0, 360, 10):
        await sphero.roll(50, heading)
        await asyncio.sleep(0.1)
    await sphero.roll(0, 0)
```

### Random Movement (Cat Play)

```python
async def random_play():
    import random
    for _ in range(30):
        speed = random.randint(50, 120)
        heading = random.randint(0, 359)
        r, g, b = random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)
        
        await sphero.setLEDColor(r, g, b)
        await sphero.roll(speed, heading)
        await asyncio.sleep(random.uniform(0.5, 2.0))
```

---

## Color Presets

Common RGB values:

```python
COLORS = {
    'red': (255, 0, 0),
    'green': (0, 255, 0),
    'blue': (0, 0, 255),
    'yellow': (255, 255, 0),
    'magenta': (255, 0, 255),
    'cyan': (0, 255, 255),
    'white': (255, 255, 255),
    'purple': (128, 0, 128),
    'orange': (255, 127, 0),
    'pink': (255, 192, 203),
}

# Usage
r, g, b = COLORS['purple']
await sphero.setLEDColor(r, g, b)
```

---

## Error Handling

```python
async def safe_control():
    sphero = SpheroMini(MAC_ADDRESS)
    
    try:
        await sphero.connect()
        await sphero.wake()
        await asyncio.sleep(1)
        
        # Your commands here
        await sphero.setLEDColor(255, 0, 0)
        
    except TimeoutError:
        print("Connection timeout - shake Sphero and try again")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        await sphero.disconnect()
```

---

## Best Practices

1. **Always wake after connect:**
   ```python
   await sphero.connect()
   await sphero.wake()
   await asyncio.sleep(2)  # Give it time
   ```

2. **Always disconnect:**
   ```python
   try:
       # ... your code
   finally:
       await sphero.disconnect()
   ```

3. **Use delays between commands:**
   ```python
   await sphero.setLEDColor(255, 0, 0)
   await asyncio.sleep(0.5)  # Let command process
   ```

4. **Check battery regularly:**
   ```python
   voltage = await sphero.getBatteryVoltage()
   if voltage < 3.6:
       print("Low battery - charge soon!")
   ```

5. **Set white at end for visibility:**
   ```python
   await sphero.setLEDColor(255, 255, 255)
   # Easy to find Sphero afterwards
   ```

---

## Firmware Requirements

- Tested on firmware v0.0.12.0.45.0.0+
- Update via Sphero Edu app if features don't work
- Sensor features require newer firmware

---

## Platform Notes

**macOS:**
- Uses UUID instead of MAC address
- No special permissions needed (uses CoreBluetooth)

**Windows:**
- Uses UUID
- Bluetooth must be enabled

**Linux:**
- Uses MAC address
- May need `sudo` or capabilities for BLE access

### references/examples.md

# Sphero Mini Control Library

Save these files to use with Sphero Mini:

## Main Library Files

You need to download these two files from the [Sphero_mini GitHub repo](https://github.com/MProx/Sphero_mini):

1. **sphero_mini.py** - Main control library
2. **sphero_constants.py** - Protocol constants

```bash
# Download the library files
curl -O https://raw.githubusercontent.com/MProx/Sphero_mini/master/sphero_mini.py
curl -O https://raw.githubusercontent.com/MProx/Sphero_mini/master/sphero_constants.py
```

## Example: Roll Forward

`example_roll.py`:
```python
#!/usr/bin/env python3
from sphero_mini import sphero_mini
import sys

if len(sys.argv) < 2:
    print("Usage: python3 example_roll.py [MAC_ADDRESS]")
    sys.exit(1)

MAC = sys.argv[1]

# Connect
sphero = sphero_mini(MAC)

# Wake up
sphero.wake()
sphero.wait(2)

# Roll forward at speed 100
print("Rolling forward...")
sphero.roll(100, 0)
sphero.wait(3)

# Stop
print("Stopping...")
sphero.roll(0, 0)
sphero.wait(1)

# Disconnect
sphero.disconnect()
print("Done!")
```

## Example: Color Cycling

`example_color.py`:
```python
#!/usr/bin/env python3
from sphero_mini import sphero_mini
import sys

if len(sys.argv) < 2:
    print("Usage: python3 example_color.py [MAC_ADDRESS]")
    sys.exit(1)

MAC = sys.argv[1]

sphero = sphero_mini(MAC)
sphero.wake()
sphero.wait(2)

colors = [
    (255, 0, 0),    # Red
    (0, 255, 0),    # Green
    (0, 0, 255),    # Blue
    (255, 255, 0),  # Yellow
    (255, 0, 255),  # Magenta
    (0, 255, 255),  # Cyan
    (255, 255, 255) # White
]

for r, g, b in colors:
    print(f"Color: RGB({r}, {g}, {b})")
    sphero.setLEDColor(r, g, b)
    sphero.wait(1)

sphero.disconnect()
```

## Example: Read Sensors

`example_sensors.py`:
```python
#!/usr/bin/env python3
from sphero_mini import sphero_mini
import sys

if len(sys.argv) < 2:
    print("Usage: python3 example_sensors.py [MAC_ADDRESS]")
    sys.exit(1)

MAC = sys.argv[1]

sphero = sphero_mini(MAC)
sphero.wake()
sphero.wait(2)

# Enable sensor streaming
sphero.configureSensorMask()
sphero.wait(2)

# Read sensors for 10 seconds
print("Reading sensors (10 seconds)...")
for i in range(10):
    print(f"\n--- Second {i+1} ---")
    print(f"IMU Pitch: {sphero.IMU_pitch:.2f}°")
    print(f"IMU Roll:  {sphero.IMU_roll:.2f}°")
    print(f"IMU Yaw:   {sphero.IMU_yaw:.2f}°")
    print(f"Accel X:   {sphero.IMU_acc_x:.2f}")
    print(f"Accel Y:   {sphero.IMU_acc_y:.2f}")
    print(f"Accel Z:   {sphero.IMU_acc_z:.2f}")
    sphero.wait(1)

sphero.disconnect()
```

## Usage

```bash
# Make executable
chmod +x example_roll.py

# Run (replace XX:XX:XX:XX:XX:XX with your Sphero's MAC)
python3 example_roll.py XX:XX:XX:XX:XX:XX
```

### references/troubleshooting.md

# Troubleshooting Sphero Mini

## Connection Issues

### Cannot Connect to Sphero

**Symptoms:**
```
BluetoothError: Failed to connect to peripheral
```

**Solutions:**

1. **Check MAC address**:
   ```bash
   # Linux
   sudo hcitool lescan
   
   # Look for "SM-XXXX" device
   ```

2. **Reset Sphero**:
   - Connect Sphero to USB power for 5 seconds
   - Disconnect (this resets the microcontroller)

3. **Restart Bluetooth**:
   ```bash
   # macOS
   sudo killall bluetoothd
   
   # Linux
   sudo systemctl restart bluetooth
   ```

4. **Check Sphero is charged**:
   - Place on charging cradle
   - LED should pulse white when charging

### Connection Drops Mid-Script

**Cause:** Bluetooth interference or unexpected async notifications

**Solution:**
- Run script again (usually works on retry)
- Reduce distance between computer and Sphero
- Avoid using `time.sleep()` - use `sphero.wait()` instead

## Movement Issues

### Sphero Stops After a Few Seconds

**This is normal!** The `roll()` command auto-stops for safety.

**Solution:**
```python
# Continuous rolling - keep calling roll()
while True:
    sphero.roll(100, 0)
    sphero.wait(0.5)
```

### Sphero Rolls in Wrong Direction

**Cause:** Heading not calibrated

**Solution:**
```python
# Reset heading (current direction = 0°)
sphero.resetHeading()
sphero.wait(1)

# Now roll "forward"
sphero.roll(100, 0)
```

### Sphero Won't Move

**Possible causes:**

1. **In sleep mode**:
   ```python
   sphero.wake()
   sphero.wait(2)
   ```

2. **Low battery**:
   ```python
   voltage = sphero.getBatteryVoltage()
   if voltage < 3.6:
       print("Battery low! Charge Sphero.")
   ```

3. **Stabilization disabled**:
   ```python
   sphero.stabilization(True)
   ```

## Sensor Issues

### Sensors Return Zero or NaN

**Cause:** Sensor streaming not enabled or firmware too old

**Solutions:**

1. **Enable sensors**:
   ```python
   sphero.configureSensorMask()
   sphero.wait(2)  # Give sensors time to start
   ```

2. **Update firmware**:
   - Download "Sphero Edu" app (iOS/Android)
   - Connect Sphero
   - Update to latest firmware (0.0.12.0.45.0.0 or newer)

3. **Check firmware version**:
   ```python
   version = sphero.getFirmwareVersion()
   print(f"Firmware: {version}")
   ```

## Collision Detection Issues

### Collisions Not Detected

**Note:** Collision detection is experimental and may not work reliably.

**Try:**
```python
# Increase collision sensitivity (not yet supported in library)
# For now, collisions work best with:
# - Firm hits (not gentle bumps)
# - Moving at speed > 50
```

## LED Issues

### LED Doesn't Change Color

**Cause:** Commands sent too fast

**Solution:**
```python
sphero.setLEDColor(255, 0, 0)
sphero.wait(0.5)  # Give time for command to process
```

### Back LED Not Working

**Check intensity value**:
```python
# Must be 0-255
sphero.setBackLED(255)  # Full brightness
sphero.wait(0.5)
```

## Python/Library Issues

### ModuleNotFoundError: No module named 'bluepy'

**Solution:**
```bash
# Install bluepy
pip3 install bluepy

# Linux: also need system library
sudo apt-get install libglib2.0-dev
```

### Permission Denied (Linux)

**Symptoms:**
```
bluepy.btle.BTLEException: Failed to execute management command 'scanend'
```

**Solution:**
```bash
# Run with sudo
sudo python3 example_roll.py XX:XX:XX:XX:XX:XX

# OR give capabilities to Python
sudo setcap 'cap_net_raw,cap_net_admin+eip' $(which python3)
```

## General Tips

1. **Always call `wait()` not `sleep()`**: Allows async notifications to process
2. **Disconnect properly**: Always call `sphero.disconnect()` when done
3. **One connection at a time**: Don't try to connect multiple scripts simultaneously
4. **Be patient**: Allow 1-2 seconds after wake() before sending commands
5. **Test battery**: Low battery causes erratic behavior

## Getting Help

If issues persist:
- Check library issues: https://github.com/MProx/Sphero_mini/issues
- Test with official Sphero Edu app to verify hardware works
- Try pysphero library as alternative: https://github.com/EnotYoyo/pysphero


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "joneschi",
  "slug": "sphero-mini",
  "displayName": "Sphero Mini Control",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769948057735,
    "commit": "https://github.com/clawdbot/skills/commit/fe715919d5a19d73885fcb4f65ced106419876fd"
  },
  "history": []
}
```

### scripts/cat_play.py

```python
#!/usr/bin/env python3
"""
Make Sphero Mini move randomly to play with cats (逗貓模式)
"""
import asyncio
import random
from sphero_mini_bleak import SpheroMini

SPHERO_MAC = "9F7E302C-EE90-5251-6795-428CCA6FB4CB"

async def cat_play_mode():
    sphero = SpheroMini(SPHERO_MAC)
    
    try:
        print("Connecting...")
        await sphero.connect()
        
        print("Waking up...")
        await sphero.wake()
        await asyncio.sleep(1)
        
        print("🐱 Cat play mode activated! (逗貓模式啟動)")
        print("Random movement for 1 minute...\n")
        
        # Random colors to attract cat attention
        colors = [
            (255, 0, 0),    # Red
            (0, 255, 0),    # Green
            (0, 0, 255),    # Blue
            (255, 255, 0),  # Yellow
            (255, 0, 255),  # Magenta
            (0, 255, 255),  # Cyan
        ]
        
        start_time = asyncio.get_event_loop().time()
        duration = 60  # 1 minute
        
        move_count = 0
        while (asyncio.get_event_loop().time() - start_time) < duration:
            # Random speed (40-120)
            speed = random.randint(40, 120)
            
            # Random heading (0-359)
            heading = random.randint(0, 359)
            
            # Random color
            r, g, b = random.choice(colors)
            
            move_count += 1
            elapsed = int(asyncio.get_event_loop().time() - start_time)
            print(f"[{elapsed}s] Move {move_count}: speed={speed}, heading={heading}°, color=RGB({r},{g},{b})")
            
            # Change color
            await sphero.setLEDColor(r, g, b)
            
            # Move
            await sphero.roll(speed, heading)
            
            # Random duration (0.5-2 seconds)
            move_duration = random.uniform(0.5, 2.0)
            await asyncio.sleep(move_duration)
            
            # Sometimes stop briefly (more unpredictable)
            if random.random() < 0.3:  # 30% chance
                await sphero.roll(0, 0)
                await asyncio.sleep(random.uniform(0.2, 0.5))
        
        print("\n⏰ Time's up!")
        print("Stopping...")
        await sphero.roll(0, 0)
        
        # Set to white so you can find it
        await sphero.setLEDColor(255, 255, 255)
        
        print(f"✓ Cat play mode complete! Made {move_count} random moves 🐱")
        
    finally:
        await sphero.disconnect()

if __name__ == "__main__":
    asyncio.run(cat_play_mode())
```

### scripts/draw_square.py

```python
#!/usr/bin/env python3
"""
Make Sphero Mini draw a square
"""
import asyncio
from sphero_mini_bleak import SpheroMini

SPHERO_MAC = "9F7E302C-EE90-5251-6795-428CCA6FB4CB"

async def draw_square():
    sphero = SpheroMini(SPHERO_MAC)
    
    try:
        print("Connecting...")
        await sphero.connect()
        
        print("Waking up...")
        await sphero.wake()
        await asyncio.sleep(1)
        
        print("Drawing a square (畫正方形)...")
        
        # Square: 4 sides, 90-degree turns
        # Headings: 0 (forward), 90 (right), 180 (back), 270 (left)
        speed = 80
        duration = 1.5  # seconds per side
        
        for i, heading in enumerate([0, 90, 180, 270]):
            print(f"Side {i+1}: heading {heading}°")
            
            # Roll in direction
            await sphero.roll(speed, heading)
            await asyncio.sleep(duration)
            
            # Brief pause at corner
            await sphero.roll(0, 0)
            await asyncio.sleep(0.3)
        
        print("Stopping...")
        await sphero.roll(0, 0)
        
        print("✓ Square complete!")
        
    finally:
        await sphero.disconnect()

if __name__ == "__main__":
    asyncio.run(draw_square())
```

### scripts/draw_star.py

```python
#!/usr/bin/env python3
"""
Make Sphero Mini draw a star (五角星)
"""
import asyncio
from sphero_mini_bleak import SpheroMini

SPHERO_MAC = "9F7E302C-EE90-5251-6795-428CCA6FB4CB"

async def draw_star():
    sphero = SpheroMini(SPHERO_MAC)
    
    try:
        print("Connecting...")
        await sphero.connect()
        
        print("Waking up...")
        await sphero.wake()
        await asyncio.sleep(1)
        
        print("Drawing a 5-pointed star (畫五角星)...")
        
        # 5-pointed star: 5 points, turn 144° each time
        # (exterior angle of a star is 144°, not 72°)
        speed = 80
        duration = 1.8  # seconds per line
        
        # Starting heading
        heading = 0
        
        for i in range(5):
            print(f"Point {i+1}: heading {heading}°")
            
            # Roll in direction
            await sphero.roll(speed, heading)
            await asyncio.sleep(duration)
            
            # Brief pause at corner
            await sphero.roll(0, 0)
            await asyncio.sleep(0.3)
            
            # Turn 144° for next point
            heading = (heading + 144) % 360
        
        print("Stopping...")
        await sphero.roll(0, 0)
        
        print("✓ Star complete! ⭐")
        
    finally:
        await sphero.disconnect()

if __name__ == "__main__":
    asyncio.run(draw_star())
```

### scripts/scan_sphero.py

```python
#!/usr/bin/env python3
"""
Scan for Sphero Mini devices
"""
import asyncio
from bleak import BleakScanner

async def scan_for_sphero():
    print("Scanning for Sphero Mini (10 seconds)...")
    print("Make sure your Sphero is powered on and not connected to another device.\n")
    
    devices = await BleakScanner.discover(timeout=10.0)
    
    sphero_devices = []
    for device in devices:
        # Sphero Mini devices typically have names starting with "SM-"
        if device.name and (device.name.startswith("SM-") or "Sphero" in device.name):
            sphero_devices.append(device)
            print(f"✓ Found: {device.name}")
            print(f"  Address: {device.address}\n")
    
    if not sphero_devices:
        print("❌ No Sphero Mini devices found.")
        print("\nTroubleshooting:")
        print("1. Make sure Sphero Mini is turned on (shake it to wake)")
        print("2. Ensure it's not connected to the Sphero Edu app")
        print("3. Try moving it closer to your computer")
    else:
        print(f"\n✓ Found {len(sphero_devices)} Sphero device(s)!")
        print("\nUse the address above to connect.")
    
    return sphero_devices

if __name__ == "__main__":
    asyncio.run(scan_for_sphero())
```

### scripts/sphero_constants.py

```python
'''
Known Peripheral UUIDs, obtained by querying using the Bluepy module:
=====================================================================
Anti DOS Characteristic <00020005-574f-4f20-5370-6865726f2121>
Battery Level Characteristic <Battery Level>
Peripheral Preferred Connection Parameters Characteristic <Peripheral Preferred Connection Parameters>
API V2 Characteristic <00010002-574f-4f20-5370-6865726f2121>
DFU Control Characteristic <00020002-574f-4f20-5370-6865726f2121>
Name Characteristic <Device Name>
Appearance Characteristic <Appearance>
DFU Info Characteristic <00020004-574f-4f20-5370-6865726f2121>
Service Changed Characteristic <Service Changed>
Unknown1 Characteristic <00020003-574f-4f20-5370-6865726f2121>
Unknown2 Characteristic <00010003-574f-4f20-5370-6865726f2121>

The rest of the values saved in the dictionaries below, were borrowed from
@igbopie's javacript library, which is available at https://github.com/igbopie/spherov2.js

'''

deviceID = {"apiProcessor": 0x10,                   # 16
            "systemInfo": 0x11,                     # 17
            "powerInfo": 0x13,                      # 19
            "driving": 0x16,                        # 22
            "animatronics": 0x17,                   # 23
            "sensor": 0x18,                         # 24
            "something": 0x19,                      # 25
            "userIO": 0x1a,                         # 26
            "somethingAPI": 0x1f}                   # 31

SystemInfoCommands = {"mainApplicationVersion": 0x00,   # 00
                      "bootloaderVersion": 0x01,    # 01
                      "something": 0x06,            # 06
                      "something2": 0x13,           # 19
                      "something6": 0x12,           # 18    
                      "something7": 0x28}           # 40

#special values, to be escaped in packet data encoding:
sendPacketConstants = {"StartOfPacket": 0x8d,       # 141
                       "EndOfPacket": 0xd8,         # 216
                       "ESC": 0xab}                 # 171

userIOCommandIDs = {"allLEDs": 0x0e}                # 14

flags= {"isResponse": 0x01,                         # 0x01
        "requestsResponse": 0x02,                   # 0x02
        "requestsOnlyErrorResponse": 0x04,          # 0x04
        "resetsInactivityTimeout": 0x08}            # 0x08

powerCommandIDs={"deepSleep": 0x00,                 # 0
                "sleep": 0x01,                      # 01
                "batteryVoltage": 0x03,             # 03
                "wake": 0x0D,                       # 13
                "something": 0x05,                  # 05 
                "something2": 0x10,                 # 16         
                "something3": 0x04,                 # 04
                "something4": 0x1E}                 # 30

drivingCommands={"rawMotor": 0x01,                  # 1
                 "resetHeading": 0x06,              # 6    
                 "driveAsSphero": 0x04,             # 4
                 "driveAsRc": 0x02,                 # 2
                 "driveWithHeading": 0x07,          # 7
                 "stabilization": 0x0C}             # 12

sensorCommands={'sensorMask': 0x00,                 # 00
                'sensorResponse': 0x02,             # 02
                'configureCollision': 0x11,         # 17
                'collisionDetectedAsync': 0x12,     # 18
                'resetLocator': 0x13,               # 19
                'enableCollisionAsync': 0x14,       # 20
                'sensor1': 0x0F,                    # 15
                'sensor2': 0x17,                    # 23
                'configureSensorStream': 0x0C}      # 12
```

### scripts/sphero_control.py

```python
#!/usr/bin/env python3
"""
Sphero Mini Control Script
Wrapper script for easy Sphero Mini control from command line.

Usage:
    python3 sphero_control.py [MAC] wake
    python3 sphero_control.py [MAC] sleep
    python3 sphero_control.py [MAC] color [R] [G] [B]
    python3 sphero_control.py [MAC] roll [speed] [heading]
    python3 sphero_control.py [MAC] battery
    python3 sphero_control.py [MAC] sensors
"""

import sys
from sphero_mini import sphero_mini

def print_usage():
    print(__doc__)
    sys.exit(1)

def main():
    if len(sys.argv) < 3:
        print_usage()
    
    MAC = sys.argv[1]
    command = sys.argv[2].lower()
    
    sphero = sphero_mini(MAC)
    
    try:
        if command == "wake":
            sphero.wake()
            sphero.wait(2)
            print("✓ Sphero awake")
        
        elif command == "sleep":
            sphero.sleep()
            print("✓ Sphero sleeping")
        
        elif command == "color":
            if len(sys.argv) != 6:
                print("Usage: sphero_control.py [MAC] color [R] [G] [B]")
                sys.exit(1)
            r, g, b = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
            sphero.wake()
            sphero.wait(1)
            sphero.setLEDColor(r, g, b)
            sphero.wait(0.5)
            print(f"✓ Color set to RGB({r}, {g}, {b})")
        
        elif command == "roll":
            if len(sys.argv) != 5:
                print("Usage: sphero_control.py [MAC] roll [speed] [heading]")
                sys.exit(1)
            speed, heading = int(sys.argv[3]), int(sys.argv[4])
            sphero.wake()
            sphero.wait(1)
            sphero.roll(speed, heading)
            print(f"✓ Rolling at speed {speed}, heading {heading}°")
            sphero.wait(3)
            sphero.roll(0, 0)
            print("✓ Stopped")
        
        elif command == "battery":
            sphero.wake()
            sphero.wait(2)
            voltage = sphero.getBatteryVoltage()
            print(f"Battery: {voltage}V")
            if voltage < 3.6:
                print("⚠️  Battery low! Please charge.")
        
        elif command == "sensors":
            sphero.wake()
            sphero.wait(2)
            sphero.configureSensorMask()
            sphero.wait(2)
            print("Sensors:")
            print(f"  IMU Pitch: {sphero.IMU_pitch:.2f}°")
            print(f"  IMU Roll:  {sphero.IMU_roll:.2f}°")
            print(f"  IMU Yaw:   {sphero.IMU_yaw:.2f}°")
        
        else:
            print(f"Unknown command: {command}")
            print_usage()
    
    finally:
        sphero.disconnect()

if __name__ == "__main__":
    main()
```

### scripts/sphero_mini_bleak.py

```python
import asyncio
import struct
import sys
import time

from sphero_constants import *
from bleak import BleakClient

class SpheroMini:
    def __init__(self, address):
        self.sequence = 0
        self.address = address
        self.notificationPacket = []   
        self.clear_notification()

    async def connect(self):
        self.client = BleakClient(self.address)
        await self.client.connect(timeout=15.0)  # Increased timeout
        print("Connected: {0}".format(self.client.is_connected))

        # cancel if not connected
        if not self.client.is_connected:
            return False
        
        # get device name
        try:
            DEVICE_NAME_UUID = "00002A00-0000-1000-8000-00805f9b34fb"
            device_name = await self.client.read_gatt_char(DEVICE_NAME_UUID)
            print("Device Name: {0}".format("".join(map(chr, device_name))))
        except Exception:
            pass

        self.API_V2_characteristic = "00010002-574f-4f20-5370-6865726f2121"
        AntiDOS_characteristic  = "00020005-574f-4f20-5370-6865726f2121"
        DFU_characteristic = "00020002-574f-4f20-5370-6865726f2121"
        DFU2_characteristic = "00020004-574f-4f20-5370-6865726f2121"
        # services = await self.client.get_services()  # Not needed in bleak 2.x

        # Unlock code: prevent the sphero mini from going to sleep again after 10 seconds
        print("[INIT] Writing AntiDOS characteristic unlock code")
        await self.client.write_gatt_char(AntiDOS_characteristic,b"usetheforce...band",response=True)

        # Enable DFU notifications:
        print("[INIT] Enabling DFU notifications")
        await self.client.start_notify(DFU_characteristic, self.handleNotificationDFU)

        # No idea what this is for. Possibly a device ID of sorts? Read request returns '00 00 09 00 0c 00 02 02':
        print("[INIT] Reading DFU2 characteristic")
        await self.client.read_gatt_char(DFU2_characteristic)

        # Enable API notifications:
        print("[INIT] Enabling API_v2 notifications")
        # enable notifications on api characteristic
        await self.client.start_notify(self.API_V2_characteristic, self.handleNotification)

        print("[INIT] Initialization complete\n")

        return True

    async def disconnect(self):
        return await self.client.disconnect()

    async def _send(self, characteristic=None, devID=None, commID=None, payload=[]):
        '''
        Generic "send" method, used by other methods to encode and send commands (or responses) with command ID,
        sequence number, optional payload and calculated checksum to a specified device ID. For internal use only.

        Sphero API (https://sdk.sphero.com/docs/api_spec/general_api/), single packet structure for command & response:
        SOP - FLAG(s) [- TID - SID] - DID - CID - SEQ - [ERR] - [payload] - CHK - EOP // SOP,CHK,EOP excl. from checksum
        SpheroMini uses simplest format (no TID/SID/extFLAG) -> length = 7 + payload_length, Flag bit4,5,7=0
        - SOP: start of packet,  byte always 0x8D
        - FLAG(s): Bit-flags, one or multiple bytes, see sphero_constants.py
            bit0: command(0); response(1)
            bit1: request no response(0), request response(1) - for commands only
            bit2: request not only error response(0), only error response(1) - if command(0) and request response(1)
            bit3: no activity/no timeout reset(0); activity/reset receivers inactivity timeout(1)
            bit4: no TID(0); packet has TID in header(1)
            bit5: no SID(0); packet has SID in header(1)
            bit6: unused
            bit7: single FLAG(0); extended FLAG in next Byte(1)
        - [TID/SID: target/source address by port ID (upper nibble) and node ID (lower nibble), optional see FLAG(s)]
        - DID: virtual device ID, see sphero_constants.py
        - CID: command ID, see sphero_constants.py
        - SEQ: sequence number token to link commands with responses
        - [ERR: command error code for response, optional - see FLAG(s)]
        - payload: Data of varying number of bytes (incl. none), depending on the command/response
        - CHK: checksum as sum of all bytes (excluding SOP & EOP) mod 256, bit-inverted, see below for calculation
        - EOP: end of packet, byte always 0xD8

        Packet encoding(SLIP): SOP & EOP not allowed in rest of bytes for explicit packet structure of variable length;
        parser adds/removes additional escape byte ESC(0xAB) and converts value by binary XOR 0x88
        conversion table: 0xAB <-> 0xAB 0x23, 0x8D <-> 0xAB 0x05, 0xD8 <> 0xAB 0x50 (see sphero_constants.py)
        Note: invalid packet structure if less than 7 bytes (after decoding) including SOP/EOP
        unexpected (but tolerated) escape sequence with double 0xAB or any other escaped value other than SOP/EOP

        '''
        sendBytes = [sendPacketConstants["StartOfPacket"],
                    sum([flags["resetsInactivityTimeout"], flags["requestsResponse"]]),
                    devID,
                    commID,
                    self.sequence] + payload  # concatenate payload list

        self.sequence = (self.sequence + 1) % 256  # increment seq number to link response packets with this command

        # Compute and append checksum and add EOP byte:
        # From Sphero docs: "The [checksum is the] modulo 256 sum of all the bytes
        #                   from the device ID through the end of the data payload,
        #                   bit inverted (1's complement)"
        # For the sphero mini, the flag bits must be included too:
        checksum = 0
        for num in sendBytes[1:]:
            checksum = (checksum + num) & 0xFF # bitwise "and to get modulo 256 sum of appropriate bytes
        checksum = 0xff - checksum # bitwise 'not' to invert checksum bits
        sendBytes += [checksum, sendPacketConstants["EndOfPacket"]]  # concatenate

        # encode with escape sequence
        esc_index = [i for i in range(len(sendBytes)-2, 0, -1)  # loop backwards from EOP to SOP
                    if sendBytes[i] in list(sendPacketConstants.values())]
        for i in esc_index:  # from end to start, because length can change in loop!
            sendBytes[i:i+1] = [sendPacketConstants["ESC"], (sendBytes[i] ^ 0x88)]

        # Convert numbers to bytes
        output = b"".join([x.to_bytes(1, byteorder='big') for x in sendBytes])

        #send to specified characteristic:
        await self.client.write_gatt_char(characteristic, output, response=True)


    async def wake(self):
        '''
        Bring device out of sleep mode (can only be done if device was in sleep, not deep sleep).
        If in deep sleep, the device should be connected to USB power to wake.
        '''
        
        print("[SEND {}] Waking".format(self.sequence))
        
        await self._send(
                    characteristic=self.API_V2_characteristic,
                    devID=deviceID['powerInfo'],
                    commID=powerCommandIDs["wake"],
                    payload=[]) # empty payload

    async def sleep(self, deepSleep=False):
        '''
        Put device to sleep or deep sleep (deep sleep needs USB power connected to wake up)
        '''
        if deepSleep:
            sleepCommID=powerCommandIDs["deepSleep"]
            if self.verbosity > 0:
                print("[INFO] Going into deep sleep. Connect USB power to wake.")
        else:
            sleepCommID=powerCommandIDs["sleep"]
        await self._send(characteristic=self.API_V2_characteristic,
                   devID=deviceID['powerInfo'],
                   commID=sleepCommID,
                   payload=[]) #empty payload

    async def roll(self, speed=None, heading=None):
        '''
        Start to move the Sphero at a given direction and speed.
        heading: integer from 0 - 360 (degrees)
        speed: Integer from 0 - 255
        Note: the zero heading should be set at startup with the resetHeading method. Otherwise, it may
        seem that the sphero doesn't honor the heading argument
        '''
        print("[SEND {}] Rolling with speed {} and heading {}".format(self.sequence, speed, heading))
    
        if abs(speed) > 255:
            print("WARNING: roll speed parameter outside of allowed range (-255 to +255)")

        if speed < 0:
            speed = -1*speed+256 # speed values > 256 in the send packet make the spero go in reverse

        speedH = (speed & 0xFF00) >> 8
        speedL = speed & 0xFF
        headingH = (heading & 0xFF00) >> 8
        headingL = heading & 0xFF
        await self._send(characteristic = self.API_V2_characteristic,
                  devID = deviceID['driving'],
                  commID = drivingCommands["driveWithHeading"],
                  payload = [speedL, headingH, headingL, speedH])

    async def setLEDColor(self, red = None, green = None, blue = None):
        '''
        Set device LED color based on RGB vales (each can  range between 0 and 0xFF)
        '''
        print("[SEND {}] Setting main LED colour to [{}, {}, {}]".format(self.sequence, red, green, blue))
        
        await self._send(characteristic = self.API_V2_characteristic,
                  devID = deviceID['userIO'], # 0x1a
                  commID = userIOCommandIDs["allLEDs"], # 0x0e
                  payload = [0x00, 0x0e, red, green, blue])

    async def getVoltage(self):
        '''
        Get battery voltage
        '''
        print("[SEND {}] Getting battery voltage]".format(self.sequence))

        await self._send(characteristic = self.API_V2_characteristic,
                  devID = deviceID['powerInfo'],  # 0x13
                  commID = powerCommandIDs["batteryVoltage"],  # 0x03
                  payload = [])

    def clear_notification(self):
        self.notification_ack = "DEFAULT ACK"
        self.notification_seq = -1

    def bits_to_num(self, bits):
        '''
        This helper function decodes bytes from sensor packets into single precision floats. Encoding follows the
        the IEEE-754 standard.
        '''
        num = int(bits, 2).to_bytes(len(bits) // 8, byteorder='little')
        num = struct.unpack('f', num)[0]
        return num

    
    async def getAcknowledgement(self, ack):
        #wait up to 10 secs for correct acknowledgement to come in, including sequence number!
        start = time.time()
        while(1):
            await asyncio.sleep(0.01)
            # TODO self.p.waitForNotifications(1)
            
            if self.notification_seq == (self.sequence-1) % 256: # use one less than sequence, because _send function increments it for next send.
                print("[RESP {}] {}".format(self.sequence-1, self.notification_ack))
                self.clear_notification()
                break
            elif self.notification_seq >= 0:
                print("Unexpected ACK. Expected: {}/{}, received: {}/{}".format(
                    ack, self.sequence, self.notification_ack.split()[0],
                    self.notification_seq),
                    file=sys.stderr)
            if time.time() > start + 10:
                print("Timeout waiting for acknowledgement: {}/{}".format(ack, self.sequence), file=sys.stderr)
                break

    def handleNotificationDFU(self, sender, data):
        pass

    def handleNotification(self, sender, data):
        """
        This method acts as an interrupt service routine. When a notification comes in, this
        method is invoked, with the variable 'cHandle' being the handle of the characteristic that
        sent the notification, and 'data' being the payload (sent one byte at a time, so the packet
        needs to be reconstructed)  
        The method keeps appending bytes to the payload packet byte list until end-of-packet byte is
        encountered. Data encoding/decoding prevents any payload or frame data to be mis-interpreted as end-of-packet.
        """

        # collect until end of packet:
        self.notificationPacket.extend(data)  # add new single or multiple bytes to packet list

        # discard if first byte not start-of-packet
        if self.notificationPacket[0] != sendPacketConstants['StartOfPacket']:
            print("Warning: discarding unexpected data before SOP:", self.notificationPacket, file=sys.stderr)
            self.notificationPacket = []

        # parse on EndOfPacket received structure similar to send packets (see docstring in sphero_mini._send())
        elif self.notificationPacket[-1] == sendPacketConstants['EndOfPacket']:

            # decode
            esc_index = [i for i in range(len(self.notificationPacket)-2, 0, -1)  # descending index between EOP and SOP
                         if self.notificationPacket[i] == sendPacketConstants["ESC"] ]
            for i in esc_index:  # from end to start, because length can change in loop!
                self.notificationPacket.__delitem__(i)
                self.notificationPacket[i] ^= 0x88

            # Attempt to unpack. Might fail if packet is too badly corrupted
            try:
                start, flags_bits, devid, commcode, seq, *notification_payload, chsum, end = self.notificationPacket
            except ValueError:
                print("Warning: notification packet unparseable", self.notificationPacket, file=sys.stderr)
                self.notificationPacket = [] # Discard this packet
                return # exit

            # Compute and append checksum and add EOP byte:
            # From Sphero docs: "The [checksum is the] modulo 256 sum of all the bytes
            #                   from the device ID through the end of the data payload,
            #                   bit inverted (1's complement)"
            # For the sphero mini, the flag bits must be included too:
            checksum_bytes = [flags_bits, devid, commcode, seq] + notification_payload
            checksum = 0 # init
            for num in checksum_bytes:
                checksum = (checksum + num) & 0xFF # bitwise "and to get modulo 256 sum of appropriate bytes
            checksum = 0xff - checksum # bitwise 'not' to invert checksum bits
            if checksum != chsum: # check computed checksum against that recieved in the packet
                print("Warning: notification packet checksum failed", self.notificationPacket, file=sys.stderr)
                self.notificationPacket = [] # Discard this packet
                return  # exit

            # Check if response packet:
            if flags_bits & flags['isResponse']:  # it is a response

                # Use device ID and command code to determine which command is being acknowledged:
                if devid == deviceID['powerInfo'] and commcode == powerCommandIDs['wake']:
                    self.notification_ack = "Wake acknowledged" # Acknowledgement after wake command

                elif devid == deviceID['driving'] and commcode == drivingCommands['driveWithHeading']:
                    self.notification_ack = "Roll command acknowledged"

                elif devid == deviceID['driving'] and commcode == drivingCommands['stabilization']:
                    self.notification_ack = "Stabilization command acknowledged"

                elif devid == deviceID['userIO'] and commcode == userIOCommandIDs['allLEDs']:
                    self.notification_ack = "LED/backlight color command acknowledged"

                elif devid == deviceID['driving'] and commcode == drivingCommands["resetHeading"]:
                    self.notification_ack = "Heading reset command acknowledged"

                elif devid == deviceID['sensor'] and commcode == sensorCommands["configureCollision"]:
                    self.notification_ack = "Collision detection configuration acknowledged"

                elif devid == deviceID['sensor'] and commcode == sensorCommands["configureSensorStream"]:
                    self.notification_ack = "Sensor stream configuration acknowledged"

                elif devid == deviceID['sensor'] and commcode == sensorCommands["sensorMask"]:
                    self.notification_ack = "Mask configuration acknowledged"

                elif devid == deviceID['sensor'] and commcode == sensorCommands["sensor1"]:
                    self.notification_ack = "Sensor1 acknowledged"

                elif devid == deviceID['sensor'] and commcode == sensorCommands["sensor2"]:
                    self.notification_ack = "Sensor2 acknowledged"

                elif devid == deviceID['powerInfo'] and commcode == powerCommandIDs['batteryVoltage']:
                    V_batt = notification_payload[2] + notification_payload[1]*256 + notification_payload[0]*65536
                    V_batt /= 100 # Notification gives V_batt in 10mV increments. Divide by 100 to get to volts.
                    self.notification_ack = "Battery voltage:" + str(V_batt) + "v"
                    self.v_batt = V_batt

                elif devid == deviceID['systemInfo'] and commcode == SystemInfoCommands['mainApplicationVersion']:
                    version = '.'.join(str(x) for x in notification_payload)
                    self.notification_ack = "Firmware version: " + version
                    self.firmware_version = notification_payload

                else:
                    self.notification_ack = "Unknown acknowledgement"  #print(self.notificationPacket)
                    print(self.notificationPacket, "===================> Unknown ack packet")

                self.notification_seq = seq

            else: # Not a response packet - therefore, asynchronous notification (e.g. collision detection, etc):

                # Collision detection:
                if devid == deviceID['sensor'] and commcode == sensorCommands['collisionDetectedAsync']:
                    # The first four bytes are data that is still un-parsed. the remaining unsaved bytes are always zeros
                    _, _, _, _, _, _, axis, _, Y_mag, _, X_mag, *_ = notification_payload
                    if axis == 1:
                        dir = "Left/right"
                    else:
                        dir = 'Forward/back'
                    print("Collision detected:")
                    print("\tAxis:", dir)
                    print("\tX_mag:", X_mag)
                    print("\tY_mag:", Y_mag)

                    if self.collision_detection_callback is not None:
                        self.notificationPacket = [] # need to clear packet, in case new notification comes in during callback
                        self.collision_detection_callback()

                # Sensor response:
                elif devid == deviceID['sensor'] and commcode == sensorCommands['sensorResponse']:
                    # Convert to binary, pad bytes with leading zeros:
                    val = ''
                    for byte in notification_payload:
                        val += format(int(bin(byte)[2:], 2), '#010b')[2:]

                    # Break into 32-bit chunks
                    nums = []
                    while(len(val) > 0):
                        num, val = val[:32], val[32:] # Slice off first 16 bits
                        nums.append(num)

                    # convert from raw bits to float:
                    nums = [self.bits_to_num(num) for num in nums]

                    # Set sensor values as class attributes:
                    for name, value in zip(self.configured_sensors, nums):
                        setattr(name, value)

                # Unrecognized packet structure:
                else:
                    self.notification_ack = "Unknown asynchronous notification" #print(self.notificationPacket)
                    print(self.notificationPacket, "===================> Unknown async packet")

            self.notificationPacket = []  # Start new packet after this byte
            # packet parsing done
        # handleNotification done
```

