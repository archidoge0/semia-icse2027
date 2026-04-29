---
name: vector-robot
description: Control Anki Vector robot via wire-pod. Speak through Vector, see through its camera, move head/lift/wheels, change eye colors, trigger animations. Use when user mentions Vector robot, wants to speak through a robot, control a physical robot, or interact with wire-pod.
---

# Vector Robot Control

Control an Anki Vector robot running wire-pod.

## Prerequisites

- Anki Vector robot with escape pod firmware
- wire-pod running (https://github.com/kercre123/wire-pod)
- OpenClaw proxy server for voice input (optional)

## Quick Reference

All API calls require `&serial=SERIAL` parameter. Default: `00501a68`.

```bash
SERIAL="00501a68"
WIREPOD="http://127.0.0.1:8080"
```

### Speech Output

```bash
# Make Vector speak (URL encode the text)
curl -s -X POST "$WIREPOD/api-sdk/assume_behavior_control?priority=high&serial=$SERIAL"
curl -s -X POST "$WIREPOD/api-sdk/say_text?text=Hello%20world&serial=$SERIAL"
curl -s -X POST "$WIREPOD/api-sdk/release_behavior_control?serial=$SERIAL"
```

Or use the helper script: `scripts/vector-say.sh "Hello world"`

### Camera

```bash
# Capture frame from MJPEG stream
timeout 2 curl -s "$WIREPOD/cam-stream?serial=$SERIAL" > /tmp/stream.mjpeg
# Extract JPEG with Python (see scripts/vector-see.sh)
```

### Movement

**⚠️ SAFETY: Cliff sensors are DISABLED during behavior control. Be careful with wheel movements!**

```bash
# Head: speed -2 to 2
curl -s -X POST "$WIREPOD/api-sdk/move_head?speed=2&serial=$SERIAL"  # up
curl -s -X POST "$WIREPOD/api-sdk/move_head?speed=-2&serial=$SERIAL" # down
curl -s -X POST "$WIREPOD/api-sdk/move_head?speed=0&serial=$SERIAL"  # stop

# Lift: speed -2 to 2  
curl -s -X POST "$WIREPOD/api-sdk/move_lift?speed=2&serial=$SERIAL"  # up
curl -s -X POST "$WIREPOD/api-sdk/move_lift?speed=-2&serial=$SERIAL" # down

# Wheels: lw/rw -200 to 200 (USE WITH CAUTION)
curl -s -X POST "$WIREPOD/api-sdk/move_wheels?lw=100&rw=100&serial=$SERIAL"  # forward
curl -s -X POST "$WIREPOD/api-sdk/move_wheels?lw=-50&rw=50&serial=$SERIAL"   # turn left
curl -s -X POST "$WIREPOD/api-sdk/move_wheels?lw=0&rw=0&serial=$SERIAL"      # stop
```

### Settings

```bash
# Volume: 0-5
curl -s -X POST "$WIREPOD/api-sdk/volume?volume=5&serial=$SERIAL"

# Eye color: 0-6
curl -s -X POST "$WIREPOD/api-sdk/eye_color?color=4&serial=$SERIAL"

# Battery status
curl -s "$WIREPOD/api-sdk/get_battery?serial=$SERIAL"
```

### Actions/Intents

```bash
curl -s -X POST "$WIREPOD/api-sdk/cloud_intent?intent=intent_imperative_dance&serial=$SERIAL"
```

Available intents: `intent_imperative_dance`, `intent_system_sleep`, `intent_system_charger`, `intent_imperative_fetchcube`, `explore_start`

## Voice Input (OpenClaw Integration)

To receive voice commands from Vector, run the proxy server:

```bash
node scripts/proxy-server.js
```

Configure wire-pod Knowledge Graph (http://127.0.0.1:8080 → Server Settings):
- Provider: Custom
- API Key: `openclaw`
- Endpoint: `http://localhost:11435/v1`
- Model: `openclaw`

The proxy writes incoming questions to `request.json`. Respond by writing to `response.json`:

```json
{"timestamp": 1234567890000, "answer": "Your response here"}
```

## LaunchAgent (Auto-start on macOS)

Install to `~/Library/LaunchAgents/com.openclaw.vector-proxy.plist` for auto-start. See `scripts/install-launchagent.sh`.

## API Reference

See `references/api.md` for complete endpoint documentation.

## [Additional Markdown]

### references/api.md

# wire-pod SDK API Reference

Base URL: `http://127.0.0.1:8080`
All endpoints require `&serial=SERIAL` parameter.

## Behavior Control

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api-sdk/assume_behavior_control?priority=high` | POST | Take control of Vector |
| `/api-sdk/release_behavior_control` | POST | Release control |

**Note:** Cliff sensors are DISABLED during behavior control!

## Speech

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api-sdk/say_text?text=URL_ENCODED_TEXT` | POST | Make Vector speak |

## Movement

| Endpoint | Method | Parameters | Description |
|----------|--------|------------|-------------|
| `/api-sdk/move_head?speed=N` | POST | -2 to 2 | Tilt head (+ up, - down) |
| `/api-sdk/move_lift?speed=N` | POST | -2 to 2 | Move lift arm |
| `/api-sdk/move_wheels?lw=N&rw=N` | POST | -200 to 200 | Drive wheels |

## Settings

| Endpoint | Method | Parameters | Description |
|----------|--------|------------|-------------|
| `/api-sdk/volume?volume=N` | POST | 0-5 | Set volume |
| `/api-sdk/eye_color?color=N` | POST | 0-6 | Set eye color |
| `/api-sdk/locale?locale=X` | POST | en-US, en-GB, etc | Set locale |

### Eye Colors
- 0: Default (teal)
- 1: Orange
- 2: Yellow
- 3: Lime
- 4: Purple
- 5: Blue
- 6: White/Gray

## Status

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api-sdk/get_battery` | GET | Battery level and voltage |
| `/api-sdk/get_sdk_info` | GET | List connected robots |

## Actions/Intents

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api-sdk/cloud_intent?intent=X` | POST | Trigger built-in behavior |

### Available Intents
- `intent_imperative_dance` - Dance animation
- `intent_system_sleep` - Go to sleep
- `intent_system_charger` - Return to charger
- `intent_imperative_fetchcube` - Fetch cube
- `explore_start` - Start exploring

## Camera

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/cam-stream?serial=X` | GET | MJPEG camera stream |

Extract frames from MJPEG by finding JPEG markers (FFD8...FFD9).

## wire-pod Config

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/get_config` | GET | Current configuration |
| `/api/get_logs` | GET | Recent voice command logs |

## Knowledge Graph Setup

Configure at `http://127.0.0.1:8080` → Server Settings → Knowledge Graph:

For OpenClaw integration:
- Provider: Custom
- API Key: `openclaw`
- Endpoint: `http://localhost:11435/v1`
- Model: `openclaw`
- Enable intent-graph for all unmatched commands


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bogorman",
  "slug": "vector-robot",
  "displayName": "Vector-Robot",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770137459657,
    "commit": "https://github.com/clawdbot/skills/commit/707598ee9e0f9969d0ced7d1e9fafa29f0b52231"
  },
  "history": []
}
```

### scripts/install-launchagent.sh

```shell
#!/bin/bash
# Install LaunchAgent for auto-starting the Vector proxy on macOS
# Usage: ./install-launchagent.sh

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
NODE_PATH=$(which node)
PLIST_PATH="$HOME/Library/LaunchAgents/com.openclaw.vector-proxy.plist"

cat > "$PLIST_PATH" << EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.openclaw.vector-proxy</string>
    <key>ProgramArguments</key>
    <array>
        <string>$NODE_PATH</string>
        <string>$SCRIPT_DIR/proxy-server.js</string>
    </array>
    <key>RunAtLoad</key>
    <true/>
    <key>KeepAlive</key>
    <true/>
    <key>WorkingDirectory</key>
    <string>$SCRIPT_DIR</string>
    <key>StandardOutPath</key>
    <string>$SCRIPT_DIR/proxy.log</string>
    <key>StandardErrorPath</key>
    <string>$SCRIPT_DIR/proxy-error.log</string>
</dict>
</plist>
EOF

launchctl load "$PLIST_PATH"
echo "LaunchAgent installed and started"
echo "Proxy will auto-start on boot"
```

### scripts/proxy-server.js

```javascript
#!/usr/bin/env node
/**
 * OpenAI-compatible proxy for wire-pod → OpenClaw
 * Supports both streaming and non-streaming responses
 * 
 * Run: node proxy-server.js
 * Configure wire-pod: Custom provider, endpoint http://localhost:11435/v1
 */

const http = require('http');
const fs = require('fs');
const path = require('path');

const PORT = process.env.PROXY_PORT || 11435;
const REQUEST_FILE = path.join(__dirname, 'request.json');
const RESPONSE_FILE = path.join(__dirname, 'response.json');

// Clean up stale files
try { fs.unlinkSync(REQUEST_FILE); } catch {}
try { fs.unlinkSync(RESPONSE_FILE); } catch {}

const server = http.createServer(async (req, res) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type, Authorization');

  if (req.method === 'OPTIONS') {
    res.writeHead(200);
    res.end();
    return;
  }

  if (req.url === '/health' || req.url === '/') {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ status: 'ok', service: 'vector-openclaw-proxy' }));
    return;
  }

  if (req.url === '/v1/models') {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({
      data: [{ id: 'openclaw', object: 'model', owned_by: 'openclaw' }]
    }));
    return;
  }

  if (req.url === '/v1/chat/completions' && req.method === 'POST') {
    let body = '';
    req.on('data', chunk => body += chunk);
    req.on('end', async () => {
      try {
        const data = JSON.parse(body);
        const messages = data.messages || [];
        const isStreaming = data.stream === true;
        
        const userMessage = messages.filter(m => m.role === 'user').pop();
        const question = userMessage?.content || 'Hello';

        console.log(`[${new Date().toISOString()}] Question: "${question}" (stream: ${isStreaming})`);

        const request = { timestamp: Date.now(), question, raw: data };
        fs.writeFileSync(REQUEST_FILE, JSON.stringify(request, null, 2));

        // Wait for response
        const startTime = Date.now();
        const timeout = 25000;
        let response = null;

        while (Date.now() - startTime < timeout) {
          if (fs.existsSync(RESPONSE_FILE)) {
            try {
              const responseData = JSON.parse(fs.readFileSync(RESPONSE_FILE, 'utf8'));
              if (responseData.timestamp > request.timestamp - 1000) {
                response = responseData.answer;
                fs.unlinkSync(RESPONSE_FILE);
                break;
              }
            } catch (e) {}
          }
          await new Promise(r => setTimeout(r, 100));
        }

        if (!response) {
          response = "I didn't get a response in time. Please try again.";
          console.log(`[${new Date().toISOString()}] Timeout`);
        }

        console.log(`[${new Date().toISOString()}] Response: "${response}"`);

        if (isStreaming) {
          res.writeHead(200, {
            'Content-Type': 'text/event-stream',
            'Cache-Control': 'no-cache',
            'Connection': 'keep-alive'
          });

          const chunk = {
            id: 'chatcmpl-' + Date.now(),
            object: 'chat.completion.chunk',
            created: Math.floor(Date.now() / 1000),
            model: 'openclaw',
            choices: [{
              index: 0,
              delta: { role: 'assistant', content: response },
              finish_reason: null
            }]
          };
          res.write(`data: ${JSON.stringify(chunk)}\n\n`);

          const finishChunk = {
            id: 'chatcmpl-' + Date.now(),
            object: 'chat.completion.chunk',
            created: Math.floor(Date.now() / 1000),
            model: 'openclaw',
            choices: [{ index: 0, delta: {}, finish_reason: 'stop' }]
          };
          res.write(`data: ${JSON.stringify(finishChunk)}\n\n`);
          res.write('data: [DONE]\n\n');
          res.end();

        } else {
          const openaiResponse = {
            id: 'chatcmpl-' + Date.now(),
            object: 'chat.completion',
            created: Math.floor(Date.now() / 1000),
            model: 'openclaw',
            choices: [{
              index: 0,
              message: { role: 'assistant', content: response },
              finish_reason: 'stop'
            }],
            usage: { prompt_tokens: 0, completion_tokens: 0, total_tokens: 0 }
          };
          res.writeHead(200, { 'Content-Type': 'application/json' });
          res.end(JSON.stringify(openaiResponse));
        }

      } catch (e) {
        console.error('Error:', e);
        res.writeHead(500, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ error: e.message }));
      }
    });
    return;
  }

  res.writeHead(404, { 'Content-Type': 'application/json' });
  res.end(JSON.stringify({ error: 'Not found' }));
});

server.listen(PORT, () => {
  console.log(`Vector-OpenClaw proxy running on http://localhost:${PORT}`);
  console.log(`Configure wire-pod: Custom provider, endpoint http://localhost:${PORT}/v1`);
});
```

### scripts/vector-say.sh

```shell
#!/bin/bash
# Make Vector speak
# Usage: ./vector-say.sh "Hello world"

SERIAL="${VECTOR_SERIAL:-00501a68}"
WIREPOD="${WIREPOD_URL:-http://127.0.0.1:8080}"
TEXT="${1:-Hello}"

# URL encode the text
ENCODED=$(python3 -c "import urllib.parse; print(urllib.parse.quote('''$TEXT'''))")

# Assume control, speak, release
curl -s -X POST "$WIREPOD/api-sdk/assume_behavior_control?priority=high&serial=$SERIAL" > /dev/null
curl -s -X POST "$WIREPOD/api-sdk/say_text?text=$ENCODED&serial=$SERIAL" > /dev/null
sleep 2
curl -s -X POST "$WIREPOD/api-sdk/release_behavior_control?serial=$SERIAL" > /dev/null

echo "Vector said: $TEXT"
```

### scripts/vector-see.sh

```shell
#!/bin/bash
# Capture a snapshot from Vector's camera
# Usage: ./vector-see.sh [output_path]

SERIAL="${VECTOR_SERIAL:-00501a68}"
WIREPOD="${WIREPOD_URL:-http://127.0.0.1:8080}"
OUTPUT="${1:-/tmp/vector_snapshot.jpg}"

# Assume control
curl -s -X POST "$WIREPOD/api-sdk/assume_behavior_control?priority=high&serial=$SERIAL" > /dev/null

# Capture stream briefly
timeout 2 curl -s "$WIREPOD/cam-stream?serial=$SERIAL" > /tmp/vector_stream.mjpeg 2>/dev/null

# Extract first JPEG frame
python3 << EOF
with open('/tmp/vector_stream.mjpeg', 'rb') as f:
    data = f.read()
start = data.find(b'\xff\xd8')
end = data.find(b'\xff\xd9', start)
if start != -1 and end != -1:
    with open('$OUTPUT', 'wb') as out:
        out.write(data[start:end+2])
    print("$OUTPUT")
else:
    print("ERROR: No frame captured")
    exit(1)
EOF

# Release control
curl -s -X POST "$WIREPOD/api-sdk/release_behavior_control?serial=$SERIAL" > /dev/null
```

