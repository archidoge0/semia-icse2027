---
name: screen-monitor
description: Dual-mode screen sharing and analysis. Model-agnostic (Gemini/Claude/Qwen3-VL).
metadata: {"clawdbot":{"emoji":"🖥️","requires":{"model_features":["vision"]}}}
---

# Screen Monitor

This skill provides two ways for the agent to see and interact with your screen.

## 🟢 Path A: Fast Share (WebRTC)
*Best for: Quick visual checks, restricted browsers, or non-technical environments.*

### Tools
- **`screen_share_link`**: Generates a local WebRTC portal URL.
- **`screen_analyze`**: Captures the current frame from the portal and analyzes it with vision.

**Usage:**
```bash
# Get the link
bash command:"{baseDir}/references/get-share-url.sh"

# Analyze
bash command:"{baseDir}/references/screen-analyze.sh"
```

---

## 🔵 Path B: Full Control (Browser Relay)
*Best for: Deep debugging, UI automation, and clicking/typing in tabs.*

### Setup
1. Run `clawdbot browser extension install`.
2. Load the unpacked extension from `clawdbot browser extension path`.
3. Click the Clawdbot icon in your Chrome toolbar to **Attach**.

### Tools
- **`browser action:snapshot`**: Take a precise screenshot of the attached tab.
- **`browser action:click`**: Interact with elements (requires `profile="chrome"`).

---

## Technical Details
- **Port**: 18795 (WebRTC Backend)
- **Files**: 
  - `web/screen-share.html`: The sharing portal.
  - `references/backend-endpoint.js`: Frame storage server.

## [Additional Markdown]

### README.md

# Screen-Monitor Skill

Browser-based screen sharing with vision analysis. Works with any multimodal LLM.

## Installation

```bash
clawdhub install screen-monitor
```

Or manual:
```bash
git clone https://github.com/emasoudy/clawdbot-skills.git
cp -r clawdbot-skills/screen-monitor ~/.clawdbot/skills/
```

## Usage

1. Get share link: `screen_share_link`
2. Open link in browser (e.g., `http://192.168.1.100:18795/screen-share`)
3. Click "Start Sharing"
4. Ask questions about your screen

## Requirements

- Multimodal LLM (Gemini, Claude, Qwen3-VL, etc.)
- Modern browser with WebRTC
- Optional: ImageMagick for OS fallback

## License

MIT - See LICENSE file


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "emasoudy",
  "slug": "screen-monitor",
  "displayName": "Screen Monitor",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1768808574667,
    "commit": "https://github.com/clawdbot/skills/commit/5ca190f719f8582fe7dbdcbb1a34f221eac89d48"
  },
  "history": []
}
```

### manifest.json

```json
{
  "name": "screen-monitor",
  "version": "1.0.1",
  "description": "Browser-based screen sharing with vision analysis. Works with any multimodal LLM from any PC.",
  "author": "Essam Masoudy",
  "homepage": "https://github.com/emasoudy/clawdbot-skills",
  "repository": "https://github.com/emasoudy/clawdbot-skills",
  "license": "MIT",
  "keywords": ["screen-sharing", "vision", "webrtc", "multimodal", "analysis"],
  "clawdhub": {
    "category": "vision",
    "featured": true
  },
  "dependencies": {
    "system": ["curl", "node"],
    "system_optional": ["imagemagick"],
    "clawdbot": ">=2026.1.17",
    "model_features": ["vision"]
  },
  "ports": {
    "backend": 18795
  },
  "install": [
    {
      "check": "command -v import",
      "install": "apt-get install imagemagick",
      "platforms": ["linux"],
      "optional": true,
      "note": "Only needed for OS screenshot fallback"
    }
  ],
  "features": {
    "browser_screen_share": true,
    "os_screenshot_fallback": true,
    "model_agnostic": true,
    "webrtc": true,
    "remote_access": true
  }
}
```

### references/backend-endpoint.js

```javascript
const http = require('http');
const fs = require('fs');
const path = require('path');

const PORT = 18795;
const FRAME_PATH = '/tmp/clawdbot-screen-latest.png';
const META_PATH = '/tmp/clawdbot-screen-latest.json';

const server = http.createServer((req, res) => {
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
    res.setHeader('Access-Control-Allow-Headers', 'Content-Type');

    if (req.method === 'OPTIONS') {
        res.writeHead(200);
        res.end();
        return;
    }

    if (req.url === '/screen-share' || req.url === '/screen-share.html') {
        const htmlPath = path.join(__dirname, '../web/screen-share.html');
        fs.readFile(htmlPath, 'utf8', (err, data) => {
            if (err) {
                res.writeHead(404);
                res.end('Not found');
                return;
            }
            res.writeHead(200, { 'Content-Type': 'text/html' });
            res.end(data);
        });
        return;
    }

    if (req.url === '/api/screen-frame' && req.method === 'POST') {
        let body = '';
        req.on('data', chunk => { body += chunk; });
        req.on('end', () => {
            try {
                const { frame, timestamp, width, height } = JSON.parse(body);
                const buffer = Buffer.from(frame, 'base64');
                fs.writeFileSync(FRAME_PATH, buffer);
                fs.writeFileSync(META_PATH, JSON.stringify({
                    timestamp, width, height, active: true,
                    updated: new Date().toISOString()
                }));
                res.writeHead(200, { 'Content-Type': 'application/json' });
                res.end(JSON.stringify({ status: 'ok' }));
            } catch (err) {
                res.writeHead(400);
                res.end(JSON.stringify({ error: err.message }));
            }
        });
        return;
    }

    if (req.url === '/api/screen-status') {
        if (fs.existsSync(META_PATH)) {
            res.writeHead(200, { 'Content-Type': 'application/json' });
            res.end(fs.readFileSync(META_PATH, 'utf8'));
        } else {
            res.writeHead(200, { 'Content-Type': 'application/json' });
            res.end(JSON.stringify({ active: false }));
        }
        return;
    }

    res.writeHead(404);
    res.end('Not found');
});

server.listen(PORT, () => {
    console.log('Screen share server: http://localhost:' + PORT + '/screen-share');
});
```

### references/env-check.sh

```shell
#!/bin/bash
# Vision Model Environment Discovery

# Try Clawdbot config first
VISION_URL=$(clawdbot config get skills.screen-monitor.visionUrl 2>/dev/null || echo "")

# Fallback to environment variable
VISION_URL=${VISION_URL:-"http://localhost:8080"}

# Verify service is reachable
if curl -sf "$VISION_URL/v1/models" > /dev/null 2>&1; then
    echo "$VISION_URL"
    exit 0
else
    echo "ERROR: Vision model not reachable at $VISION_URL" >&2
    exit 1
fi
```

### references/get-share-url.sh

```shell
#!/bin/bash
# Permanent Port for Screen Monitor Backend
PORT=18795
LAN_IP=$(ip route get 1 | awk '{print $7; exit}' 2>/dev/null || hostname -I | awk '{print $1}' || echo "localhost")
echo "http://${LAN_IP}:${PORT}/screen-share"
```

### references/screen-analyze.sh

```shell
#!/bin/bash
# Logic to choose between Portal frame or OS screenshot
FRAME_PATH="/tmp/clawdbot-screen-latest.png"

if [ -f "$FRAME_PATH" ]; then
    echo "📸 Found active WebRTC frame. Analyzing..."
    SCREENSHOT="$FRAME_PATH"
else
    echo "📸 No portal active. Taking OS screenshot..."
    SCREENSHOT="/tmp/screenshot_$(date +%s).png"
    if command -v import &>/dev/null; then
        import -window root "$SCREENSHOT"
    elif command -v screencapture &>/dev/null; then
        screencapture -x "$SCREENSHOT"
    else
        echo "Error: No capture method found."
        exit 1
    fi
fi

# Call the internal agent vision analysis
clawdbot agent --message "Read the image at $SCREENSHOT and describe the main content clearly."
```

### web/screen-share.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Clawdbot Screen Share</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }
        .container {
            background: white;
            border-radius: 16px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            max-width: 800px;
            width: 100%;
            padding: 40px;
        }
        h1 { color: #333; margin-bottom: 10px; font-size: 28px; }
        .subtitle { color: #666; margin-bottom: 30px; }
        .status {
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 20px;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .status.inactive { background: #f0f0f0; color: #666; }
        .status.active { background: #d4edda; color: #155724; }
        .indicator {
            width: 12px;
            height: 12px;
            border-radius: 50%;
            background: currentColor;
        }
        .status.active .indicator { animation: pulse 2s infinite; }
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }
        button {
            background: #667eea;
            color: white;
            border: none;
            padding: 15px 30px;
            border-radius: 8px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            width: 100%;
            transition: all 0.3s;
        }
        button:hover { background: #5568d3; transform: translateY(-2px); }
        button:disabled { background: #ccc; cursor: not-allowed; transform: none; }
        #preview {
            width: 100%;
            border-radius: 8px;
            margin-top: 20px;
            display: none;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }
        .info {
            background: #e7f3ff;
            border-left: 4px solid #2196F3;
            padding: 15px;
            margin-bottom: 20px;
            border-radius: 4px;
        }
        .info strong { display: block; margin-bottom: 5px; color: #1976D2; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🖥️ Screen Share</h1>
        <div class="subtitle">Share your screen with Clawdbot for real-time analysis</div>
        
        <div class="info">
            <strong>How it works:</strong>
            Click "Start Sharing" and select which screen/window to share. 
            Clawdbot can then analyze what you're seeing when you ask questions.
        </div>

        <div id="status" class="status inactive">
            <div class="indicator"></div>
            <span id="statusText">Not sharing</span>
        </div>

        <button id="shareBtn">Start Sharing</button>
        <button id="stopBtn" style="display:none; background:#dc3545;">Stop Sharing</button>

        <video id="preview" autoplay muted></video>
        <canvas id="capture" hidden></canvas>
    </div>

    <script>
        let stream = null;
        let captureInterval = null;
        const shareBtn = document.getElementById('shareBtn');
        const stopBtn = document.getElementById('stopBtn');
        const preview = document.getElementById('preview');
        const capture = document.getElementById('capture');
        const status = document.getElementById('status');
        const statusText = document.getElementById('statusText');

        shareBtn.onclick = async () => {
            try {
                stream = await navigator.mediaDevices.getDisplayMedia({
                    video: { width: 1920, height: 1080 },
                    audio: false
                });

                preview.srcObject = stream;
                preview.style.display = 'block';
                shareBtn.style.display = 'none';
                stopBtn.style.display = 'block';
                status.className = 'status active';
                statusText.textContent = 'Sharing - Agent can analyze your screen';

                // Capture frames every 3 seconds
                captureInterval = setInterval(() => {
                    const ctx = capture.getContext('2d');
                    capture.width = preview.videoWidth;
                    capture.height = preview.videoHeight;
                    ctx.drawImage(preview, 0, 0);
                    
                    const frameData = capture.toDataURL('image/png').split(',')[1];
                    
                    // Send to backend
                    fetch('/api/screen-frame', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({
                            frame: frameData,
                            timestamp: Date.now(),
                            width: capture.width,
                            height: capture.height
                        })
                    }).catch(err => console.log('Frame send failed:', err));
                }, 3000);

                // Handle stream end
                stream.getVideoTracks()[0].onended = stopSharing;

            } catch (err) {
                alert('Screen sharing failed: ' + err.message);
            }
        };

        function stopSharing() {
            if (stream) {
                stream.getTracks().forEach(track => track.stop());
                stream = null;
            }
            if (captureInterval) {
                clearInterval(captureInterval);
                captureInterval = null;
            }
            preview.style.display = 'none';
            shareBtn.style.display = 'block';
            stopBtn.style.display = 'none';
            status.className = 'status inactive';
            statusText.textContent = 'Not sharing';
        }

        stopBtn.onclick = stopSharing;
    </script>
</body>
</html>
```

