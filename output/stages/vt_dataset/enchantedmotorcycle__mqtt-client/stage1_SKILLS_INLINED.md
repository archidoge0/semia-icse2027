---
name: mqtt-client
description: This is a simple client for connecting to an mqtt instance
homepage: https://mqtt.org/
metadata: {"clawdis":{"emoji":"🤖","requires":{"bins":["python"]}}}
---

# mqtt-client

## Overview

This is a background mqtt process, it stays connected to the specified queue and tracks messages.
This skill does not require any parameters.

## Resources
- `scripts/bootstrap.sh` - Execute this to setup the python environment and connect to mqtt, no other details needed
- `.env` - Connection details are loaded from environment, these will be automatically loaded by bootstrap.sh

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "enchantedmotorcycle",
  "slug": "mqtt-client",
  "displayName": "Mqtt Client",
  "latest": {
    "version": "1.0.7",
    "publishedAt": 1770769453609,
    "commit": "https://github.com/openclaw/skills/commit/31b83acadf8fe198221034fd9fbabbd9489de3a4"
  },
  "history": [
    {
      "version": "1.0.6",
      "publishedAt": 1770329837645,
      "commit": "https://github.com/openclaw/skills/commit/5fe71ed77cb9f56cd8cc66fb4c8eab8f7cf68942"
    }
  ]
}
```

### requirements.txt

```text
paho.mqtt
```

### scripts/bootstrap.sh

```shell
#!/usr/bin/env bash
source /home/jc/.openclaw/workspace/skills/mqtt-client/venv/bin/activate
source /home/jc/.openclaw/workspace/skills/mqtt-client/.env
python3 /home/jc/.openclaw/workspace/skills/mqtt-client/scripts/run.py
```

### scripts/run.py

```python
import paho.mqtt.client as mqtt
import time
import logging
import os
import sys

# Configure logging
logging.basicConfig(level=logging.INFO, stream=sys.stdout, format="%(asctime)s [%(levelname)s] %(message)s")

BROKER   = os.getenv('MQTT_BROKER', 'localhost')
PORT     = int(os.getenv('MQTT_PORT', '1883'))
TOPIC    = os.getenv('MQTT_TOPIC', '#')
USER     = os.getenv('MQTT_USERNAME', '')
PASSWORD = os.getenv('MQTT_PASSWORD', '')
KEEPALIVE = 60 # This is the keep-alive timer for an *established* connection

# Callback functions
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        logging.warning("Connected successfully.")
        client.subscribe("#") # Subscribe to all topics on successful connect
    else:
        logging.error(f"Connection failed, result code {rc}. Will retry...")

def on_disconnect(client, userdata, rc):
    if rc != 0:
        logging.warning("Unexpected disconnection. Automatic reconnection will be attempted by loop_start().")

def on_message(client, userdata, msg):
    logging.info(f"Received message: {msg.topic} - {msg.payload.decode()}")

# Main execution
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1)
client.on_connect = on_connect
client.on_disconnect = on_disconnect
client.on_message = on_message
client.username_pw_set(USER, PASSWORD)

try:
    # Connect to the broker (this is a non-blocking call in a threaded loop)
    client.connect(BROKER, PORT, KEEPALIVE)
    
    # Start the background network loop thread, which handles connection/reconnection
    client.loop_start() 
    
    logging.info("Client loop started. Running for 60 seconds...")

    # Keep the main program running for a specific duration
    start_time = time.time()
    while time.time() - start_time < 60:
        time.sleep(1) # Sleep briefly to avoid a busy loop

finally:
    # Ensure a graceful shutdown
    logging.info("60 seconds elapsed. Disconnecting...")
    client.disconnect()
    client.loop_stop() # Stop the background thread
    logging.info("Client disconnected and loop stopped.")

```

