---
name: browser-audio-capture
description: Capture audio from browser tabs (Zoom, Google Meet, Teams, etc.) via Chrome CDP and stream to a local transcription pipeline. Zero API keys, 100% local.
version: 1.0.0
---

# Browser Audio Capture

Capture tab audio from any browser-based meeting and stream PCM16 audio to a local endpoint for transcription.

## Prerequisites

Chrome must be running with remote debugging enabled:

```bash
# macOS
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome \
  --remote-debugging-port=9222 \
  --user-data-dir=$HOME/.chrome-debug-profile &
```

Python 3.9+ with `aiohttp` installed:

```bash
pip install aiohttp
```

## Quick Start

### List tabs and detect meetings

```bash
python3 -m browser_capture.cli tabs
```

Flags meeting tabs (Zoom, Meet, Teams, Webex, etc.) with 🎙️.

### Capture a tab

```bash
# Auto-detect meeting tab
python3 -m browser_capture.cli capture

# Specific tab
python3 -m browser_capture.cli capture --tab <TAB_ID>
```

### Auto-detect mode

```bash
python3 -m browser_capture.cli watch --interval 15
```

Continuously watches for meeting tabs and starts capture automatically.

### Stop / Status

```bash
python3 -m browser_capture.cli status
python3 -m browser_capture.cli stop
```

## Chrome Extension (fully automated)

For zero-interaction capture, install the bundled Chrome extension:

1. `chrome://extensions/` → Developer mode → Load unpacked
2. Select `scripts/extension/`
3. Click the Percept icon on any meeting tab → Start Capturing

The extension uses `chrome.tabCapture` (no screen picker needed) and persists via an offscreen document after popup closes.

## Audio Output

Audio streams as JSON POST to `http://127.0.0.1:8900/audio/browser`:

```json
{
  "sessionId": "browser_1234567890",
  "audio": "<base64 PCM16>",
  "sampleRate": 16000,
  "format": "pcm16",
  "source": "browser_extension",
  "tabUrl": "https://meet.google.com/abc-defg-hij",
  "tabTitle": "Meeting Title"
}
```

Configure the endpoint URL in `scripts/extension/offscreen.js` (`PERCEPT_URL` constant).

## Detected Meeting Platforms

Google Meet, Zoom (web), Microsoft Teams, Webex, Whereby, Around, Cal.com, Riverside, StreamYard, Ping, Daily.co, Jitsi, Discord.

## Troubleshooting

- **No tabs found**: Ensure Chrome launched with `--remote-debugging-port=9222`
- **Extension button won't click**: Reload extension on `chrome://extensions/`. MV3 requires external JS files (no inline scripts)
- **Audio not arriving**: Check receiver is running on port 8900. Extension sends to `/audio/browser` (JSON), not `/audio` (multipart)
- **Capture stops when popup closes**: Expected with CDP method. Use the Chrome extension for persistent capture (offscreen document survives popup close)

## [Additional Markdown]

### scripts/extension/README.md

# Percept Audio Capture Extension

Chrome extension for capturing tab audio and streaming to the Percept transcription pipeline. Zero configuration, fully local.

## Install

1. Open `chrome://extensions/`
2. Enable "Developer mode" (top right)
3. Click "Load unpacked"
4. Select this folder (`percept/src/browser_capture/extension/`)

## Use

1. Open a meeting tab (Zoom, Google Meet, Teams, etc.)
2. Click the Percept extension icon (red circle)
3. Click "Start Capturing This Tab"
4. Audio streams to Percept receiver at `localhost:8900`

The extension captures tab audio using `chrome.tabCapture` — no screen picker, no user gesture needed after the initial click.

## How It Works

```
Tab Audio → chrome.tabCapture → Offscreen Doc → PCM16 @ 16kHz → HTTP POST → Percept Receiver → Whisper → Pipeline
```

- **Background (service worker):** Manages capture sessions, coordinates with popup
- **Offscreen document:** Processes audio (MV3 workers can't access MediaStream)  
- **Popup:** One-click start/stop UI

## Integration with CLI

```bash
# Auto-detect mode watches for meetings and prompts to capture
percept capture-browser watch

# Status shows active extension captures
percept capture-browser status
```

## Requirements

- Chrome 116+ (offscreen document support)
- Percept receiver running (`percept serve` or receiver on port 8900)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jarvis563",
  "slug": "browser-audio-capture",
  "displayName": "Browser Audio Capture",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772141548624,
    "commit": "https://github.com/openclaw/skills/commit/fcb43fa9113239690c60518262351ed93cbc4636"
  },
  "history": []
}
```

### scripts/browser_capture/__init__.py

```python
# Browser Audio Capture via Chrome CDP
```

### scripts/browser_capture/audio_capture.py

```python
"""
Browser tab audio capture via Chrome CDP.

Strategy: Use CDP to inject JavaScript that captures tab audio via
the Web Audio API + MediaRecorder, then streams PCM16 chunks back
to the Percept receiver via WebSocket or HTTP POST.

Key insight: We can't use tabCapture (extension-only), but we CAN use
getDisplayMedia({ audio: true, video: false }) which Chrome supports
for tab audio capture. The user sees a picker — we auto-select the
correct tab via CDP.

Alternative for meetings: Many meeting platforms expose audio via
Web Audio API's AudioContext destination. We tap into that directly.
"""

import asyncio
import json
import time
import struct
import base64
from typing import Optional
import aiohttp

from .cdp_client import (
    get_tabs, find_meeting_tabs, connect_tab, 
    send_cdp, evaluate_js, CDP_URL
)

PERCEPT_RECEIVER = "http://127.0.0.1:8900"
SAMPLE_RATE = 16000
CHUNK_DURATION_MS = 3000  # Send audio every 3 seconds


# JavaScript injected into the meeting tab to capture audio
CAPTURE_JS = """
(async () => {
    // Check if already capturing
    if (window.__perceptCapture) {
        return { status: 'already_capturing', sessionId: window.__perceptSessionId };
    }
    
    // Generate session ID
    const sessionId = 'browser_' + Date.now();
    window.__perceptSessionId = sessionId;
    
    // Try getDisplayMedia for tab audio (Chrome shows a picker)
    let stream;
    try {
        stream = await navigator.mediaDevices.getDisplayMedia({
            audio: {
                echoCancellation: false,
                noiseSuppression: false,
                autoGainControl: false,
                sampleRate: 16000,
            },
            video: false,  // Audio only
        });
    } catch (e) {
        // Fallback: try to capture from AudioContext destination
        // This works on some meeting platforms
        try {
            const ctx = new AudioContext({ sampleRate: 16000 });
            const dest = ctx.createMediaStreamDestination();
            
            // Try to find existing audio elements
            const audioElements = document.querySelectorAll('audio, video');
            if (audioElements.length === 0) {
                return { status: 'error', error: 'No audio sources found. Join a meeting first.' };
            }
            
            for (const el of audioElements) {
                try {
                    const source = ctx.createMediaElementSource(el);
                    source.connect(dest);
                    source.connect(ctx.destination); // Keep playing
                } catch (err) {
                    // Element might already be connected
                }
            }
            stream = dest.stream;
        } catch (e2) {
            return { status: 'error', error: e2.message };
        }
    }
    
    if (!stream || stream.getAudioTracks().length === 0) {
        return { status: 'error', error: 'No audio track in stream' };
    }
    
    // Set up AudioContext for PCM conversion
    const audioCtx = new AudioContext({ sampleRate: 16000 });
    const source = audioCtx.createMediaStreamSource(stream);
    const processor = audioCtx.createScriptProcessor(4096, 1, 1);
    
    let audioBuffer = [];
    let chunkStartTime = Date.now();
    const CHUNK_MS = CHUNK_DURATION_MS;
    
    processor.onaudioprocess = (e) => {
        const input = e.inputBuffer.getChannelData(0);
        // Convert float32 to int16
        const pcm16 = new Int16Array(input.length);
        for (let i = 0; i < input.length; i++) {
            pcm16[i] = Math.max(-32768, Math.min(32767, Math.round(input[i] * 32768)));
        }
        audioBuffer.push(pcm16);
        
        // Send chunk every CHUNK_MS
        if (Date.now() - chunkStartTime >= CHUNK_MS) {
            const totalLength = audioBuffer.reduce((acc, arr) => acc + arr.length, 0);
            const merged = new Int16Array(totalLength);
            let offset = 0;
            for (const arr of audioBuffer) {
                merged.set(arr, offset);
                offset += arr.length;
            }
            
            // Convert to base64 for transport
            const bytes = new Uint8Array(merged.buffer);
            let binary = '';
            for (let i = 0; i < bytes.length; i++) {
                binary += String.fromCharCode(bytes[i]);
            }
            const b64 = btoa(binary);
            
            // Post to Percept receiver
            fetch('PERCEPT_URL/audio/browser', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    sessionId: sessionId,
                    audio: b64,
                    sampleRate: 16000,
                    format: 'pcm16',
                    source: 'browser_cdp',
                    tabUrl: window.location.href,
                    tabTitle: document.title,
                }),
            }).catch(err => console.error('Percept send error:', err));
            
            audioBuffer = [];
            chunkStartTime = Date.now();
        }
    };
    
    source.connect(processor);
    processor.connect(audioCtx.destination);
    
    // Store for cleanup
    window.__perceptCapture = {
        stream, audioCtx, source, processor,
        stop: () => {
            processor.disconnect();
            source.disconnect();
            audioCtx.close();
            stream.getTracks().forEach(t => t.stop());
            delete window.__perceptCapture;
            delete window.__perceptSessionId;
        }
    };
    
    return { status: 'capturing', sessionId: sessionId, tracks: stream.getAudioTracks().length };
})()
""".replace("CHUNK_DURATION_MS", str(CHUNK_DURATION_MS)).replace("PERCEPT_URL", PERCEPT_RECEIVER)


STOP_JS = """
(() => {
    if (window.__perceptCapture) {
        window.__perceptCapture.stop();
        return { status: 'stopped' };
    }
    return { status: 'not_capturing' };
})()
"""

STATUS_JS = """
(() => {
    if (window.__perceptCapture) {
        return { 
            status: 'capturing', 
            sessionId: window.__perceptSessionId,
            url: window.location.href,
            title: document.title,
        };
    }
    return { status: 'idle' };
})()
"""


async def capture_tab(tab_id: Optional[str] = None, cdp_url: str = CDP_URL) -> dict:
    """Start capturing audio from a browser tab.
    
    If tab_id is None, auto-detects meeting tabs.
    """
    tabs = await get_tabs(cdp_url)
    
    if not tabs:
        return {"status": "error", "error": "No tabs open in CDP Chrome"}
    
    target_tab = None
    
    if tab_id:
        for tab in tabs:
            if tab["id"] == tab_id:
                target_tab = tab
                break
        if not target_tab:
            return {"status": "error", "error": f"Tab {tab_id} not found"}
    else:
        # Auto-detect meeting tab
        meetings = await find_meeting_tabs(cdp_url)
        if meetings:
            target_tab = meetings[0]
            print(f"🎯 Auto-detected meeting: {target_tab['title']}")
        else:
            # Default to active tab
            target_tab = tabs[0]
            print(f"📌 No meeting detected, using active tab: {target_tab['title']}")
    
    ws_url = target_tab["webSocketDebuggerUrl"]
    ws, session = await connect_tab(ws_url)
    
    try:
        # Enable Runtime domain
        await send_cdp(ws, "Runtime.enable", msg_id=1)
        
        # Inject capture script
        result = await evaluate_js(ws, CAPTURE_JS, msg_id=2)
        
        return {
            "status": "ok",
            "tab": {
                "id": target_tab["id"],
                "title": target_tab["title"],
                "url": target_tab["url"],
            },
            "capture": result,
        }
    finally:
        await ws.close()
        await session.close()


async def stop_capture(tab_id: Optional[str] = None, cdp_url: str = CDP_URL) -> dict:
    """Stop capturing audio from a browser tab."""
    tabs = await get_tabs(cdp_url)
    
    if tab_id:
        target_tabs = [t for t in tabs if t["id"] == tab_id]
    else:
        target_tabs = tabs  # Try all tabs
    
    results = []
    for tab in target_tabs:
        ws_url = tab["webSocketDebuggerUrl"]
        ws, session = await connect_tab(ws_url)
        try:
            await send_cdp(ws, "Runtime.enable", msg_id=1)
            result = await evaluate_js(ws, STOP_JS, msg_id=2)
            if result and result.get("status") == "stopped":
                results.append({"tab": tab["title"], "status": "stopped"})
        except Exception:
            pass
        finally:
            await ws.close()
            await session.close()
    
    return {"status": "ok", "stopped": results} if results else {"status": "none_capturing"}


async def capture_status(cdp_url: str = CDP_URL) -> dict:
    """Check capture status across all tabs."""
    tabs = await get_tabs(cdp_url)
    active = []
    
    for tab in tabs:
        ws_url = tab.get("webSocketDebuggerUrl")
        if not ws_url:
            continue
        ws, session = await connect_tab(ws_url)
        try:
            await send_cdp(ws, "Runtime.enable", msg_id=1)
            result = await evaluate_js(ws, STATUS_JS, msg_id=2)
            if result and result.get("status") == "capturing":
                active.append({
                    "tab_id": tab["id"],
                    "title": result.get("title", tab["title"]),
                    "url": result.get("url", tab["url"]),
                    "sessionId": result.get("sessionId"),
                })
        except Exception:
            pass
        finally:
            await ws.close()
            await session.close()
    
    return {"status": "ok", "active_captures": active, "total_tabs": len(tabs)}


async def watch_meetings(cdp_url: str = CDP_URL, check_interval: int = 15):
    """Auto-detect and capture meeting tabs. Runs continuously."""
    print("👀 Watching for meeting tabs...")
    capturing = set()
    
    while True:
        try:
            meetings = await find_meeting_tabs(cdp_url)
            
            for tab in meetings:
                tab_id = tab["id"]
                if tab_id not in capturing:
                    print(f"🎙️ Meeting detected: {tab['title']} ({tab['url'][:60]})")
                    result = await capture_tab(tab_id, cdp_url)
                    if result.get("capture", {}).get("status") == "capturing":
                        capturing.add(tab_id)
                        print(f"✅ Capture started: {result['capture'].get('sessionId')}")
                    else:
                        print(f"⚠️ Capture failed: {result}")
            
            # Check if captured tabs are still open
            open_ids = {t["id"] for t in await get_tabs(cdp_url)}
            closed = capturing - open_ids
            if closed:
                for tab_id in closed:
                    print(f"📴 Tab closed, capture ended: {tab_id}")
                capturing -= closed
            
        except Exception as e:
            print(f"❌ Watch error: {e}")
        
        await asyncio.sleep(check_interval)
```

### scripts/browser_capture/cdp_client.py

```python
"""Chrome DevTools Protocol client for audio capture."""

import json
import asyncio
import aiohttp
from typing import Optional, Dict, Any, Callable

CDP_URL = "http://127.0.0.1:9222"

# Meeting URL patterns
MEETING_PATTERNS = [
    "meet.google.com",
    "zoom.us/wc",
    "zoom.us/j",
    "app.zoom.us",
    "teams.microsoft.com",
    "teams.live.com",
    "webex.com/meet",
    "whereby.com",
    "around.co",
    "cal.com/video",
    "riverside.fm",
    "streamyard.com",
]


async def get_tabs(cdp_url: str = CDP_URL) -> list:
    """List all open Chrome tabs."""
    async with aiohttp.ClientSession() as session:
        async with session.get(f"{cdp_url}/json") as resp:
            tabs = await resp.json()
            return [t for t in tabs if t.get("type") == "page"]


async def find_meeting_tabs(cdp_url: str = CDP_URL) -> list:
    """Find tabs running video meetings."""
    tabs = await get_tabs(cdp_url)
    meetings = []
    for tab in tabs:
        url = tab.get("url", "")
        for pattern in MEETING_PATTERNS:
            if pattern in url:
                meetings.append(tab)
                break
    return meetings


async def connect_tab(ws_url: str) -> aiohttp.ClientWebSocketResponse:
    """Connect to a tab's WebSocket debug URL."""
    session = aiohttp.ClientSession()
    ws = await session.ws_connect(ws_url)
    return ws, session


async def send_cdp(ws, method: str, params: dict = None, msg_id: int = 1) -> dict:
    """Send a CDP command and wait for response."""
    msg = {"id": msg_id, "method": method}
    if params:
        msg["params"] = params
    await ws.send_json(msg)
    
    while True:
        resp = await ws.receive_json()
        if resp.get("id") == msg_id:
            return resp
        # Skip events
        if "method" in resp:
            continue


async def evaluate_js(ws, expression: str, msg_id: int = 1) -> Any:
    """Evaluate JavaScript in the tab context."""
    resp = await send_cdp(ws, "Runtime.evaluate", {
        "expression": expression,
        "awaitPromise": True,
        "returnByValue": True,
    }, msg_id)
    
    result = resp.get("result", {}).get("result", {})
    if result.get("type") == "object" and result.get("subtype") == "error":
        raise Exception(f"JS Error: {result.get('description', 'unknown')}")
    return result.get("value")
```

### scripts/browser_capture/cli.py

```python
"""CLI interface for browser audio capture."""

import asyncio
import argparse
import sys
import json

from .cdp_client import CDP_URL, get_tabs, find_meeting_tabs
from .audio_capture import capture_tab, stop_capture, capture_status, watch_meetings


def cmd_tabs(args):
    """List open browser tabs."""
    tabs = asyncio.run(get_tabs(args.cdp_url))
    meetings = asyncio.run(find_meeting_tabs(args.cdp_url))
    meeting_ids = {t["id"] for t in meetings}
    
    print(f"📑 {len(tabs)} tabs open ({len(meetings)} meetings detected)\n")
    for tab in tabs:
        is_meeting = "🎙️" if tab["id"] in meeting_ids else "  "
        title = tab.get("title", "Untitled")[:50]
        url = tab.get("url", "")[:60]
        tid = tab['id'][:12]
        print(f"{is_meeting} [{tid}] {title}")
        print(f"     {url}")
        print(f"     ID: {tab['id']}")


def cmd_capture(args):
    """Start capturing a tab."""
    result = asyncio.run(capture_tab(args.tab, args.cdp_url))
    
    if result.get("status") == "ok":
        capture = result.get("capture", {})
        tab = result.get("tab", {})
        if capture.get("status") == "capturing":
            print(f"✅ Capturing audio from: {tab.get('title')}")
            print(f"   Session: {capture.get('sessionId')}")
            print(f"   URL: {tab.get('url')}")
            print(f"\n   Audio streaming to Percept receiver...")
            print(f"   Run 'percept capture-browser stop' to end")
        elif capture.get("status") == "already_capturing":
            print(f"⚠️ Already capturing (session: {capture.get('sessionId')})")
        else:
            print(f"❌ {capture.get('error', 'Unknown error')}")
    else:
        print(f"❌ {result.get('error', 'Failed')}")


def cmd_stop(args):
    """Stop capturing."""
    result = asyncio.run(stop_capture(args.tab, args.cdp_url))
    if result.get("stopped"):
        for s in result["stopped"]:
            print(f"🛑 Stopped: {s['tab']}")
    else:
        print("No active captures found.")


def cmd_status(args):
    """Check capture status."""
    result = asyncio.run(capture_status(args.cdp_url))
    active = result.get("active_captures", [])
    
    if active:
        print(f"🎙️ {len(active)} active capture(s):\n")
        for cap in active:
            print(f"  Tab: {cap['title']}")
            print(f"  URL: {cap['url']}")
            print(f"  Session: {cap['sessionId']}")
            print()
    else:
        print(f"No active captures. ({result.get('total_tabs', 0)} tabs open)")


def cmd_watch(args):
    """Auto-detect and capture meetings."""
    print("👀 Meeting auto-detect mode")
    print(f"   Checking every {args.interval}s for: Zoom, Google Meet, Teams, Webex, etc.")
    print(f"   CDP: {args.cdp_url}")
    print(f"   Press Ctrl+C to stop\n")
    
    try:
        asyncio.run(watch_meetings(args.cdp_url, args.interval))
    except KeyboardInterrupt:
        print("\n🛑 Stopped watching.")


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="percept capture-browser",
        description="Capture audio from browser tabs via Chrome CDP"
    )
    parser.add_argument("--cdp-url", default=CDP_URL, help="Chrome CDP URL")
    
    sub = parser.add_subparsers(dest="command")
    
    # tabs
    sub.add_parser("tabs", help="List open browser tabs")
    
    # capture
    p_cap = sub.add_parser("capture", help="Start capturing a tab")
    p_cap.add_argument("--tab", help="Tab ID (auto-detects meeting if omitted)")
    
    # stop
    p_stop = sub.add_parser("stop", help="Stop capturing")
    p_stop.add_argument("--tab", help="Tab ID (stops all if omitted)")
    
    # status
    sub.add_parser("status", help="Check capture status")
    
    # watch
    p_watch = sub.add_parser("watch", help="Auto-detect and capture meetings")
    p_watch.add_argument("--interval", type=int, default=15, help="Check interval (seconds)")
    
    args = parser.parse_args(argv)
    
    if args.command == "tabs":
        cmd_tabs(args)
    elif args.command == "capture":
        cmd_capture(args)
    elif args.command == "stop":
        cmd_stop(args)
    elif args.command == "status":
        cmd_status(args)
    elif args.command == "watch":
        cmd_watch(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

### scripts/extension/background.js

```javascript
/**
 * Background service worker.
 * 
 * Flow: popup clicks Start → popup calls chrome.tabCapture.getMediaStreamId() 
 * (must be from extension page with user gesture) → sends streamId to background
 * → background creates offscreen doc → offscreen doc does the actual audio capture.
 */

let activeCapture = null; // { sessionId, tabId, tabTitle, tabUrl }

chrome.runtime.onMessage.addListener((msg, sender, sendResponse) => {
  if (msg.action === "startCapture") {
    activeCapture = {
      sessionId: "browser_" + Date.now(),
      tabId: msg.tabId,
      tabTitle: msg.tabTitle || "",
      tabUrl: msg.tabUrl || "",
    };
    
    ensureOffscreen().then(() => {
      chrome.runtime.sendMessage({
        action: "offscreen_start",
        streamId: msg.streamId,
        sessionId: activeCapture.sessionId,
        tabTitle: activeCapture.tabTitle,
        tabUrl: activeCapture.tabUrl,
      });
      chrome.action.setBadgeText({ text: "REC" });
      chrome.action.setBadgeBackgroundColor({ color: "#e74c3c" });
      sendResponse({ status: "capturing", sessionId: activeCapture.sessionId });
    }).catch(err => {
      sendResponse({ status: "error", error: err.message });
    });
    
    return true; // async response
  }
  
  if (msg.action === "stopCapture") {
    chrome.runtime.sendMessage({ action: "offscreen_stop" });
    activeCapture = null;
    chrome.action.setBadgeText({ text: "" });
    sendResponse({ status: "stopped" });
    return false;
  }
  
  if (msg.action === "getStatus") {
    sendResponse({ active: activeCapture });
    return false;
  }
});

async function ensureOffscreen() {
  if (await chrome.offscreen.hasDocument()) return;
  await chrome.offscreen.createDocument({
    url: "offscreen.html",
    reasons: ["USER_MEDIA"],
    justification: "Process tab audio capture for transcription",
  });
}

// Clean up when tab closes
chrome.tabs.onRemoved.addListener((tabId) => {
  if (activeCapture && activeCapture.tabId === tabId) {
    chrome.runtime.sendMessage({ action: "offscreen_stop" });
    activeCapture = null;
    chrome.action.setBadgeText({ text: "" });
  }
});
```

### scripts/extension/manifest.json

```json
{
  "manifest_version": 3,
  "name": "Percept Audio Capture",
  "version": "1.0.2",
  "description": "Capture tab audio for Percept AI transcription pipeline",
  "permissions": [
    "tabCapture",
    "activeTab",
    "offscreen"
  ],
  "action": {
    "default_popup": "popup.html",
    "default_icon": {
      "16": "icons/icon16.png",
      "48": "icons/icon48.png",
      "128": "icons/icon128.png"
    }
  },
  "background": {
    "service_worker": "background.js",
    "type": "module"
  },
  "icons": {
    "16": "icons/icon16.png",
    "48": "icons/icon48.png",
    "128": "icons/icon128.png"
  }
}
```

### scripts/extension/offscreen.html

```html
<!DOCTYPE html>
<html><head><title>Percept Audio Processor</title></head>
<body><script src="offscreen.js"></script></body>
</html>
```

### scripts/extension/offscreen.js

```javascript
/**
 * Offscreen document — persists after popup closes.
 * Handles actual audio capture and streaming to Percept.
 */

const PERCEPT_URL = "http://127.0.0.1:8900";
const SAMPLE_RATE = 16000;
const CHUNK_MS = 3000;

let stream = null;
let audioCtx = null;
let processor = null;
let currentSessionId = null;
let currentTabUrl = "";
let currentTabTitle = "";

chrome.runtime.onMessage.addListener((msg) => {
  if (msg.action === "offscreen_start") {
    startCapture(msg.streamId, msg.sessionId, msg.tabUrl, msg.tabTitle);
  }
  if (msg.action === "offscreen_stop") {
    stopCapture();
  }
});

async function startCapture(streamId, sessionId, tabUrl, tabTitle) {
  try {
    currentSessionId = sessionId;
    currentTabUrl = tabUrl;
    currentTabTitle = tabTitle;

    stream = await navigator.mediaDevices.getUserMedia({
      audio: {
        mandatory: {
          chromeMediaSource: "tab",
          chromeMediaSourceId: streamId,
        },
      },
    });

    audioCtx = new AudioContext({ sampleRate: SAMPLE_RATE });
    const source = audioCtx.createMediaStreamSource(stream);
    processor = audioCtx.createScriptProcessor(4096, 1, 1);

    let audioBuffer = [];
    let chunkStart = Date.now();

    processor.onaudioprocess = (e) => {
      const input = e.inputBuffer.getChannelData(0);
      const pcm16 = new Int16Array(input.length);
      for (let i = 0; i < input.length; i++) {
        const s = Math.max(-1, Math.min(1, input[i]));
        pcm16[i] = s < 0 ? s * 0x8000 : s * 0x7FFF;
      }
      audioBuffer.push(pcm16);

      if (Date.now() - chunkStart >= CHUNK_MS) {
        sendChunk(audioBuffer);
        audioBuffer = [];
        chunkStart = Date.now();
      }
    };

    source.connect(processor);
    processor.connect(audioCtx.destination);

    console.log("[Percept Offscreen] Capturing:", tabTitle, sessionId);
  } catch (err) {
    console.error("[Percept Offscreen] Error:", err);
  }
}

function stopCapture() {
  try {
    if (processor) processor.disconnect();
    if (audioCtx) audioCtx.close();
    if (stream) stream.getTracks().forEach(t => t.stop());
  } catch (e) {}
  processor = null;
  audioCtx = null;
  stream = null;
  currentSessionId = null;
  console.log("[Percept Offscreen] Stopped");
}

function sendChunk(buffers) {
  const totalLen = buffers.reduce((a, b) => a + b.length, 0);
  if (totalLen === 0) return;

  const merged = new Int16Array(totalLen);
  let off = 0;
  for (const b of buffers) { merged.set(b, off); off += b.length; }

  const bytes = new Uint8Array(merged.buffer);
  let bin = "";
  for (let i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
  const b64 = btoa(bin);

  fetch(PERCEPT_URL + "/audio/browser", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      sessionId: currentSessionId,
      audio: b64,
      sampleRate: SAMPLE_RATE,
      format: "pcm16",
      source: "browser_extension",
      tabUrl: currentTabUrl,
      tabTitle: currentTabTitle,
    }),
  }).catch(err => console.error("[Percept Offscreen] Send error:", err));
}
```

### scripts/extension/popup.html

```html
<!DOCTYPE html>
<html>
<head>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body { width: 320px; font-family: -apple-system, system-ui, sans-serif; padding: 16px; background: #1a1a2e; color: #eee; }
  h1 { font-size: 16px; margin-bottom: 12px; display: flex; align-items: center; gap: 8px; }
  h1 span { font-size: 20px; }
  .status { padding: 8px 12px; border-radius: 8px; margin-bottom: 12px; font-size: 13px; }
  .status.idle { background: #16213e; color: #8892b0; }
  .status.active { background: #1b4332; color: #52b788; }
  .status.error { background: #3d0000; color: #e74c3c; }
  button { width: 100%; padding: 10px; border: none; border-radius: 8px; font-size: 14px; font-weight: 600; cursor: pointer; transition: all 0.2s; }
  button.start { background: #e74c3c; color: white; }
  button.start:hover { background: #c0392b; }
  button.stop { background: #2c3e50; color: #ecf0f1; }
  button.stop:hover { background: #34495e; }
  button:disabled { opacity: 0.5; cursor: not-allowed; }
  .info { font-size: 11px; color: #555; margin-top: 10px; text-align: center; }
  .debug { font-size: 10px; color: #666; margin-top: 6px; word-break: break-all; max-height: 60px; overflow-y: auto; }
</style>
</head>
<body>
  <h1><span>🎧</span> Percept Capture</h1>
  <div id="status" class="status idle">Loading...</div>
  <button id="toggleBtn" class="start">Start Capturing This Tab</button>
  <div class="info">Audio → Percept → Transcription → AI</div>
  <div id="debug" class="debug"></div>
  <script src="popup.js"></script>
</body>
</html>
```

### scripts/extension/popup.js

```javascript
/**
 * Popup — gets user gesture for tabCapture, hands off to background/offscreen.
 * Can close safely after starting — offscreen doc keeps capturing.
 */

let capturing = false;

function log(msg) {
  document.getElementById("debug").textContent = msg;
  console.log("[Percept Popup]", msg);
}

function showStatus(text, cls) {
  const el = document.getElementById("status");
  el.className = "status " + cls;
  el.textContent = text;
}

async function init() {
  try {
    // Check if already capturing
    const status = await chrome.runtime.sendMessage({ action: "getStatus" });
    if (status.active) {
      capturing = true;
      showStatus("🎙️ Capturing: " + (status.active.tabTitle || "").substring(0, 30), "active");
      document.getElementById("toggleBtn").className = "stop";
      document.getElementById("toggleBtn").textContent = "Stop Capturing";
      log("Session: " + status.active.sessionId);
    } else {
      showStatus("Ready to capture", "idle");
      log("Click Start on a meeting tab");
    }
  } catch (err) {
    log("Init: " + err.message);
  }
}

document.getElementById("toggleBtn").addEventListener("click", async function() {
  this.disabled = true;

  if (capturing) {
    // Stop
    await chrome.runtime.sendMessage({ action: "stopCapture" });
    capturing = false;
    showStatus("Ready to capture", "idle");
    this.className = "start";
    this.textContent = "Start Capturing This Tab";
    this.disabled = false;
    log("Stopped.");
    return;
  }

  try {
    // Get active tab
    log("Getting tab...");
    const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
    if (!tab) {
      showStatus("No active tab", "error");
      this.disabled = false;
      return;
    }
    log("Tab: " + (tab.title || "").substring(0, 30));

    // Get stream ID — MUST be called from popup (user gesture context)
    log("Requesting audio access...");
    const streamId = await new Promise((resolve, reject) => {
      chrome.tabCapture.getMediaStreamId({ targetTabId: tab.id }, (id) => {
        if (chrome.runtime.lastError) {
          reject(new Error(chrome.runtime.lastError.message));
        } else {
          resolve(id);
        }
      });
    });
    log("Got stream ID, handing to background...");

    // Hand off to background → offscreen (persists after popup closes)
    const result = await chrome.runtime.sendMessage({
      action: "startCapture",
      streamId: streamId,
      tabId: tab.id,
      tabTitle: tab.title || "",
      tabUrl: tab.url || "",
    });

    if (result.status === "capturing") {
      capturing = true;
      showStatus("🎙️ Capturing! You can close this popup.", "active");
      this.className = "stop";
      this.textContent = "Stop Capturing";
      log("Session: " + result.sessionId);
    } else {
      showStatus("Error: " + (result.error || "Unknown"), "error");
      log("Failed: " + JSON.stringify(result));
    }
  } catch (err) {
    showStatus("Error: " + err.message, "error");
    log(err.message);
  }

  this.disabled = false;
});

init();
```

