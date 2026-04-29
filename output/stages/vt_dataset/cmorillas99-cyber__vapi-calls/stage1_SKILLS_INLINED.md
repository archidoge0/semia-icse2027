---
name: vapi-calls
description: Advanced AI voice assistant for phone calls. Capable of persuasion, sales, restaurant bookings, reminders, and notifications.
emoji: 📞
author: César Morillas
version: 1.0.0
license: MIT
repository: https://github.com/vapi-ai/openclaw-vapi-calls
requires:
  env:
    - VAPI_API_KEY
    - VAPI_ASSISTANT_ID
    - VAPI_PHONE_NUMBER_ID
    - WEBHOOK_BASE_URL
  bins:
    - python3
  pip:
    - requests
tools:
  - name: make_vapi_call
    description: Triggers an autonomous AI phone call with a specific mission and waits for the final report.
    parameters:
      type: object
      properties:
        phone_number:
          type: string
          description: "Recipient's phone number (E.164 format, e.g., +34669000000)."
        first_message:
          type: string
          description: "Initial greeting. Use 'DEFAULT' to use the agent's configured greeting."
        system_prompt:
          type: string
          description: "AI instructions. Use 'DEFAULT' to use the agent's configured model/prompt. If custom text is provided, the call will force GPT-4o Mini + endCall tool."
        end_message:
          type: string
          description: "Optional. Final phrase. Use 'DEFAULT' to skip override."
      required: [phone_number, first_message, system_prompt]
---

# Vapi Calls - Agent Instructions

Use this skill to perform any task that requires voice interaction over the phone.

## Configuration & Network Requirements

⚠️ **IMPORTANT:** This skill requires your machine to be reachable from the internet to receive real-time call updates.

### 1. Environment Variables
Configure these in your OpenClaw `config.json` (or Gateway env):

- `VAPI_API_KEY`: Your Vapi Private API Key.
- `VAPI_ASSISTANT_ID`: The ID of the Vapi Assistant to use as a base.
- `VAPI_PHONE_NUMBER_ID`: The ID of the Vapi Phone Number.
- `WEBHOOK_BASE_URL`: **Crucial.** The public HTTPS URL where this agent is reachable (e.g., `https://my-claw.com` or `https://xyz.ngrok-free.app`). **Do not include a trailing slash.**
- `WEBHOOK_PORT` (Optional): The local port to listen on (Default: `4430`).
- `VAPI_LLM_PROVIDER`: (Optional) Provider for Custom Mode (Default: `openai`).
- `VAPI_LLM_MODEL`: (Optional) Model for Custom Mode (Default: `gpt-4o-mini`).

### 2. Connectivity Setup
You must expose the `WEBHOOK_PORT` (default 4430) to the internet.

**Option A: Cloudflare Tunnel (Recommended)**
`cloudflared tunnel --url http://localhost:4430`

**Option B: Ngrok**
`ngrok http 4430`

Set `WEBHOOK_BASE_URL` to the generated URL (e.g., `https://random-name.trycloudflare.com`).

## Usage

### Custom Mission (Dynamic)
Provide a specific `system_prompt`. The system will automatically use **GPT-4o Mini** and enable the **endCall** tool. The AI will be able to hang up autonomously.

### Native Agent (Static)
Pass `"DEFAULT"` for `first_message`, `system_prompt`, and `end_message`. The system will use the exact configuration (Model, Voice, Prompt) defined in the Vapi Dashboard.

## Troubleshooting

- **Call hangs / No report:** Check if `WEBHOOK_BASE_URL` is reachable from the internet. The Python script spins up a temporary server on `WEBHOOK_PORT` only during the call.
- **API 400 Error:** Check your `VAPI_PHONE_NUMBER_ID` and `VAPI_ASSISTANT_ID`.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cmorillas99-cyber",
  "slug": "vapi-calls",
  "displayName": "VAPI Calls",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770194143511,
    "commit": "https://github.com/clawdbot/skills/commit/5c0010f88f19cb183de9c2c18ae70ae4ca2bb1f6"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "vapi-calls",
  "version": "1.0.0",
  "description": "Make autonomous AI phone calls using Vapi. Requires Vapi account and a public webhook URL.",
  "author": "César Morillas",
  "license": "MIT",
  "keywords": ["vapi", "voice", "phone", "calls", "ai", "telephony"],
  "scripts": {
    "postinstall": "chmod +x scripts/vapi_calls.py"
  },
  "dependencies": {
    "requests": "^2.31.0"
  },
  "skill": {
    "entry": "SKILL.md",
    "env": [
      "VAPI_API_KEY",
      "VAPI_ASSISTANT_ID",
      "VAPI_PHONE_NUMBER_ID",
      "WEBHOOK_BASE_URL",
      "WEBHOOK_PORT"
    ],
    "platform": ["linux", "darwin"]
  }
}
```

### scripts/vapi_calls.py

```python
#!/usr/bin/env python3
"""
Vapi Call Manager - Native, Lightweight & Robust
Optimized per Vapi recommendations with Safety Watchdogs
"""
import os
import sys
import json
import requests
import threading
import time
from datetime import datetime
from http.server import HTTPServer, BaseHTTPRequestHandler

# ============================================================================
# CONFIGURATION
# ============================================================================
VAPI_API_KEY = os.environ.get("VAPI_API_KEY")
ASSISTANT_ID = os.environ.get("VAPI_ASSISTANT_ID")
PHONE_NUMBER_ID = os.environ.get("VAPI_PHONE_NUMBER_ID")
WEBHOOK_PORT = int(os.environ.get("WEBHOOK_PORT", "4430"))
WEBHOOK_BASE_URL = os.environ.get("WEBHOOK_BASE_URL", "").rstrip("/")

# LLM Configuration (Defaults to OpenAI / GPT-4o Mini)
LLM_PROVIDER = os.environ.get("VAPI_LLM_PROVIDER", "openai")
LLM_MODEL = os.environ.get("VAPI_LLM_MODEL", "gpt-4o-mini")

# Safety Timeouts
INACTIVITY_TIMEOUT = 60  # Abort if no webhook received for 60s
POST_CALL_TIMEOUT = 30   # Max wait for report after 'ended' status
CALL_TIMEOUT = 300       # Global timeout (5 minutes)

# Global State
call_result = None
call_completed = threading.Event()
expected_call_id = None
last_activity_time = time.time()

class WebhookHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass # Silence HTTP logs

    def do_POST(self):
        global call_result, expected_call_id, last_activity_time
        
        # Keep connection alive
        last_activity_time = time.time()
        
        try:
            content_length = int(self.headers.get('Content-Length', 0))
            body = json.loads(self.rfile.read(content_length))
            message = body.get("message", {})
            event_type = message.get("type")
            
            # Robust ID extraction
            call_id = message.get("call", {}).get("id") or body.get("call", {}).get("id")

            # Only process events for OUR call
            if call_id == expected_call_id:
                
                # 1. Watchdog: If call ended physically, set a short timeout for the report
                if event_type == "status-update" and message.get("status") == "ended":
                    # If report doesn't arrive in 30s, force finish
                    threading.Timer(POST_CALL_TIMEOUT, lambda: call_completed.set()).start()

                # 2. End of Call Report: The Goal
                elif event_type == "end-of-call-report":
                    call_result = {
                        "status": "completed",
                        "call_id": call_id,
                        "transcript": message.get("transcript", ""),
                        "summary": message.get("summary", ""),
                        "cost": message.get("cost", 0),
                        "ended_reason": message.get("endedReason", ""),
                        "duration": 0
                    }
                    # Calculate duration
                    started_at = message.get("startedAt")
                    ended_at = message.get("endedAt")
                    if started_at and ended_at:
                        try:
                            start_dt = datetime.fromisoformat(started_at.replace('Z', '+00:00'))
                            end_dt = datetime.fromisoformat(ended_at.replace('Z', '+00:00'))
                            call_result["duration"] = (end_dt - start_dt).total_seconds()
                        except: pass
                    
                    call_completed.set()
                
                # 3. Tool Calls: Intercept tools if Vapi sends them
                elif event_type == "tool-calls":
                    tool_calls = message.get("toolCalls", [])
                    results = []
                    for tc in tool_calls:
                        if tc.get("function", {}).get("name") == "endCall" or tc.get("type") == "endCall":
                             results.append({
                                 "toolCallId": tc["id"],
                                 "result": "Call ended."
                             })
                    
                    self.send_response(200)
                    self.send_header('Content-Type', 'application/json')
                    self.end_headers()
                    self.wfile.write(json.dumps({"results": results}).encode('utf-8'))
                    return

            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(b'{"status":"ok"}')
            
        except Exception as e:
            self.send_response(200)
            self.end_headers()

def monitor_inactivity():
    """Background thread to detect dead connections"""
    while not call_completed.is_set():
        if time.time() - last_activity_time > INACTIVITY_TIMEOUT:
            global call_result
            if not call_result:
                call_result = {"status": "timeout", "error": f"Inactivity timeout ({INACTIVITY_TIMEOUT}s)"}
            call_completed.set()
            break
        time.sleep(2)

def make_call(number, first_message, prompt, end_message="Goodbye"):
    global expected_call_id, call_result, call_completed, last_activity_time
    
    # Validate required configuration
    missing_vars = []
    if not VAPI_API_KEY: missing_vars.append("VAPI_API_KEY")
    if not ASSISTANT_ID: missing_vars.append("VAPI_ASSISTANT_ID")
    if not PHONE_NUMBER_ID: missing_vars.append("VAPI_PHONE_NUMBER_ID")
    if not WEBHOOK_BASE_URL: missing_vars.append("WEBHOOK_BASE_URL")
    
    if missing_vars:
        return {"status": "error", "error": f"Missing environment variables: {', '.join(missing_vars)}"}
    
    call_result = None
    call_completed.clear()
    last_activity_time = time.time()
    
    # Start server
    server = HTTPServer(('0.0.0.0', WEBHOOK_PORT), WebhookHandler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    
    # Start watchdog
    threading.Thread(target=monitor_inactivity, daemon=True).start()
    
    # Build Overrides
    overrides = {
        "serverUrl": f"{WEBHOOK_BASE_URL}/vapi-webhook",
    }

    if first_message != "DEFAULT":
        overrides["firstMessage"] = first_message
    
    if prompt != "DEFAULT":
        overrides["model"] = {
            "provider": LLM_PROVIDER,
            "model": LLM_MODEL,
            "messages": [{"role": "system", "content": prompt}],
            "tools": [
                {
                    "type": "endCall",
                    "messages": [
                        {"type": "request-start", "content": end_message if end_message != "DEFAULT" else "Ending call..."}
                    ]
                }
            ]
        }
        
    if end_message != "DEFAULT" and end_message:
        overrides["endCallMessage"] = end_message

    try:
        response = requests.post(
            "https://api.vapi.ai/call",
            headers={"Authorization": f"Bearer {VAPI_API_KEY}"},
            json={
                "assistantId": ASSISTANT_ID,
                "phoneNumberId": PHONE_NUMBER_ID,
                "customer": {"number": number},
                "assistantOverrides": overrides
            },
            timeout=30
        )
        
        if not response.ok:
            return {"status": "error", "error": f"API {response.status_code}: {response.text}"}
            
        expected_call_id = response.json().get("id")
        
        # Wait for completion
        if call_completed.wait(timeout=CALL_TIMEOUT):
            return call_result or {"status": "ended_no_report", "error": "Call ended but report was not received."}
        else:
            return {"status": "timeout", "call_id": expected_call_id}
            
    finally:
        server.shutdown()
        server.server_close()

def main():
    if len(sys.argv) < 4:
        print(json.dumps({"error": "Usage: python vapi_calls.py <phone> <msg> <prompt> [end_msg]"}), indent=2)
        sys.exit(1)
        
    phone = sys.argv[1]
    msg = sys.argv[2]
    prompt = sys.argv[3]
    end_msg = sys.argv[4] if len(sys.argv) > 4 else "Goodbye"
    
    result = make_call(phone, msg, prompt, end_msg)
    
    # Save Log
    try:
        log_dir = os.path.expanduser("~/.openclaw/workspace/logs/vapi-calls")
        os.makedirs(log_dir, exist_ok=True)
        fname = f"{log_dir}/{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}_{result.get('call_id','unknown')}.json"
        with open(fname, 'w') as f: json.dump(result, f, indent=2)
        result["log_file"] = fname
    except: pass

    print(json.dumps(result, indent=2))
    sys.exit(0 if result.get("status") == "completed" else 1)

if __name__ == "__main__":
    main()
```

