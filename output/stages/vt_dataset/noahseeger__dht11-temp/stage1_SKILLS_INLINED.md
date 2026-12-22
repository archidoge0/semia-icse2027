---
name: dht11-temp
description: Read temperature and humidity from DHT11 sensor. Supports custom GPIO pins via CLI argument or environment variable.
metadata: {"openclaw": {"emoji": "🌡️", "requires": {"bins": ["python3", "sudo", "RPi.GPIO"]}}}
---

# DHT11 Temperature & Humidity Sensor

Read temperature and humidity from a DHT11 sensor.

## Hardware Setup

**Wiring (adjust pin as needed):**
```
DHT11 Pinout:
─────────────
1. VCC     → 5V (Pin 2 oder 4)
2. DATA    → GPIO <PIN> + 10K Pull-Up Widerstand → 5V
3. GND     → GND (Pin 6)
```

**Important:** The 10K pull-up resistor must be connected between DATA and VCC (5V)!

## Installation

```bash
# Install dependencies
pip3 install RPi.GPIO
```

## Usage

### Read Sensor (default pin 19)
```bash
sudo python3 scripts/dht/main.py
```

### Read Sensor (custom pin)
```bash
sudo python3 scripts/dht/main.py 4     # Uses GPIO 4
```

### Using Environment Variable
```bash
export DHT_PIN=4
sudo python3 scripts/dht/main.py
```

## Output

- Line 1: Temperature (°C)
- Line 2: Humidity (%)

## Customization

| Variable | Default | Description |
|----------|---------|-------------|
| DHT_PIN | 19 | GPIO pin number |

## Example crontab entry

```bash
# Read every 30 minutes
*/30 * * * * sudo python3 ~/scripts/dht/main.py >> /var/log/dht.log 2>&1
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "noahseeger",
  "slug": "dht11-temp",
  "displayName": "Dht11 Temp",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771322999943,
    "commit": "https://github.com/openclaw/skills/commit/fffe397eea77826a5bb67133f9292fd706eee139"
  },
  "history": []
}
```

### scripts/main.py

```python
#!/usr/bin/env python3
"""
DHT11 Temperature & Humidity Sensor Script
Reads data from DHT11 sensor on specified GPIO pin

Usage:
    python3 main.py [pin]          # Read sensor (default pin 19)
"""

import RPi.GPIO as GPIO
import time
import sys
import os

# Configuration
DHT_PIN = int(os.environ.get('DHT_PIN', 19))  # Default GPIO 19

def read_dht11():
    """Read DHT11 sensor"""
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(DHT_PIN, GPIO.OUT)
    
    # Send start signal
    GPIO.output(DHT_PIN, GPIO.LOW)
    time.sleep(0.018)
    GPIO.output(DHT_PIN, GPIO.HIGH)
    GPIO.setup(DHT_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)
    
    # Wait for response
    timeout = 50
    while GPIO.input(DHT_PIN) == GPIO.LOW:
        if timeout == 0:
            GPIO.cleanup()
            return None, None
        timeout -= 1
        time.sleep(0.00002)
    
    timeout = 50
    while GPIO.input(DHT_PIN) == GPIO.HIGH:
        if timeout == 0:
            GPIO.cleanup()
            return None, None
        timeout -= 1
        time.sleep(0.00002)
    
    # Read data
    data = []
    for i in range(40):
        while GPIO.input(DHT_PIN) == GPIO.LOW:
            pass
        start = time.time()
        while GPIO.input(DHT_PIN) == GPIO.HIGH:
            pass
        end = time.time()
        duration = end - start
        data.append(0 if duration < 0.00004 else 1)
    
    GPIO.cleanup()
    
    # Parse data
    if len(data) != 40:
        return None, None
    
    humidity = int(''.join([str(d) for d in data[0:8]]), 2)
    humidity_int = int(''.join([str(d) for d in data[8:16]]), 2)
    temperature = int(''.join([str(d) for d in data[16:24]]), 2)
    temperature_int = int(''.join([str(d) for d in data[24:32]]), 2)
    
    # Check checksum
    checksum = int(''.join([str(d) for d in data[32:40]]), 2)
    expected = (humidity + humidity_int + temperature + temperature_int) & 0xFF
    
    if checksum != expected:
        return None, None
    
    return temperature, humidity

if __name__ == "__main__":
    # Check for pin argument
    if len(sys.argv) > 1 and sys.argv[1].isdigit():
        DHT_PIN = int(sys.argv[1])
    
    # Read sensor
    for attempt in range(10):
        h, t = read_dht11()
        if h is not None and t is not None:
            print(f"{t}")
            print(f"{h}")
            break
        time.sleep(1)
    else:
        print("ERROR: Could not read sensor values")
        sys.exit(1)
```

