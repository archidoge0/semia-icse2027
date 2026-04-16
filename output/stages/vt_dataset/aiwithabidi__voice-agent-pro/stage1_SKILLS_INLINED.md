---
name: voice-agent-builder
description: Build and manage Voice AI agents using Vapi, Bland.ai, or Retell. Create agents, configure voices, set prompts, make outbound calls, and retrieve transcripts. Includes platform comparison guide. Use when building phone agents, IVR systems, or voice-first customer service.
homepage: https://www.agxntsix.ai
license: MIT
compatibility: Python 3.10+, Vapi API key
metadata: {"openclaw": {"emoji": "\ud83d\udde3\ufe0f", "requires": {"env": ["VAPI_API_KEY"]}, "primaryEnv": "VAPI_API_KEY", "homepage": "https://www.agxntsix.ai"}}
---

# Voice Agent Builder

Build, configure, and manage Voice AI agents. Supports **Vapi** (primary), **Bland.ai**, and **Retell** platforms.

## Quick Start

```bash
export VAPI_API_KEY="your-vapi-api-key"

# Create a voice agent
python3 {baseDir}/scripts/vapi_agent.py create-agent '{"name":"Sales Agent","firstMessage":"Hi! How can I help you today?","systemPrompt":"You are a helpful sales assistant for Acme Corp."}'

# Make an outbound call
python3 {baseDir}/scripts/vapi_agent.py call '{"assistantId":"asst_xxx","phoneNumberId":"pn_xxx","customer":{"number":"+15551234567"}}'

# List agents
python3 {baseDir}/scripts/vapi_agent.py list-agents

# List calls
python3 {baseDir}/scripts/vapi_agent.py list-calls
```

## Platform Comparison

| Feature | Vapi | Bland.ai | Retell |
|---------|------|----------|--------|
| **Best For** | Custom agents, dev-friendly | Simple outbound campaigns | Enterprise, low latency |
| **Latency** | ~800ms | ~500ms | ~500ms |
| **Languages** | 100+ | 30+ | 30+ |
| **Custom LLM** | ✅ Any OpenAI-compatible | ✅ Limited | ✅ Via API |
| **Phone Numbers** | Buy/import | Buy/import | Buy/import |
| **Pricing** | $0.05/min + provider costs | $0.09/min all-in | $0.07-0.15/min |
| **WebSocket** | ✅ | ❌ | ✅ |
| **Knowledge Base** | ✅ Built-in | ✅ | ✅ |
| **Transfers** | ✅ | ✅ | ✅ |

**Recommendation:** Start with **Vapi** — most flexible, best docs, largest community. Use **Bland** for simple high-volume outbound. Use **Retell** for enterprise low-latency needs.

See `{baseDir}/scripts/voice_comparison.md` for detailed breakdown.

## Agent Creation Workflow

### 1. Choose a Voice
Vapi supports multiple TTS providers:
- **ElevenLabs** — Best quality, most natural (recommended)
- **PlayHT** — Good quality, lower cost
- **Deepgram** — Fast, good for real-time
- **Azure** — Enterprise, many languages

### 2. Configure the Agent
```json
{
  "name": "Appointment Setter",
  "firstMessage": "Hi! This is Sarah from Dr. Smith's office. I'm calling to help you schedule your appointment.",
  "systemPrompt": "You are Sarah, a friendly appointment scheduler...",
  "voice": {
    "provider": "11labs",
    "voiceId": "21m00Tcm4TlvDq8ikWAM"
  },
  "model": {
    "provider": "openai",
    "model": "gpt-4o",
    "temperature": 0.7
  },
  "endCallFunctionEnabled": true,
  "maxDurationSeconds": 300,
  "silenceTimeoutSeconds": 30
}
```

### 3. Prompt Engineering for Voice

Voice prompts differ from text. Key principles:
- **Keep responses SHORT** — 1-2 sentences max per turn
- **Be conversational** — use filler words naturally ("Sure thing!", "Got it!")
- **Handle interruptions** — voice agents get cut off, design for it
- **Confirm understanding** — repeat back key info (names, numbers, dates)
- **Include fallback** — "I didn't catch that, could you repeat?"

### 4. Phone Number Setup
```bash
# List available phone numbers
python3 {baseDir}/scripts/vapi_agent.py list-phones

# Buy a number (via Vapi dashboard or API)
# Import existing number (Twilio, Vonage)
python3 {baseDir}/scripts/vapi_agent.py import-phone '{"provider":"twilio","number":"+15551234567","twilioAccountSid":"AC...","twilioAuthToken":"..."}'
```

### 5. Call Handling

**Outbound calls:**
```bash
python3 {baseDir}/scripts/vapi_agent.py call '{"assistantId":"asst_xxx","phoneNumberId":"pn_xxx","customer":{"number":"+15551234567"}}'
```

**Inbound:** Assign agent to phone number in Vapi dashboard, or via API:
```bash
python3 {baseDir}/scripts/vapi_agent.py update-phone '{"id":"pn_xxx","assistantId":"asst_xxx"}'
```

## Integration Patterns

### Voice + CRM (GHL)
1. Voice agent qualifies lead on call
2. Use Vapi's `serverUrl` webhook to capture call data
3. On call end → create/update GHL contact
4. Move opportunity to appropriate pipeline stage
5. Schedule follow-up if needed

### Voice + Calendar Booking
1. Agent checks availability via calendar API
2. Uses function calling to book appointment
3. Confirms date/time verbally
4. Sends SMS confirmation after call

### Voice + Knowledge Base
Upload documents to Vapi's knowledge base for RAG:
```bash
python3 {baseDir}/scripts/vapi_agent.py create-kb '{"name":"Product FAQ","files":["faq.pdf"]}'
```

## Available Commands

```bash
python3 {baseDir}/scripts/vapi_agent.py create-agent '{...}'     # Create new agent
python3 {baseDir}/scripts/vapi_agent.py get-agent <id>            # Get agent details
python3 {baseDir}/scripts/vapi_agent.py list-agents               # List all agents
python3 {baseDir}/scripts/vapi_agent.py update-agent <id> '{...}' # Update agent
python3 {baseDir}/scripts/vapi_agent.py delete-agent <id>         # Delete agent
python3 {baseDir}/scripts/vapi_agent.py call '{...}'              # Make outbound call
python3 {baseDir}/scripts/vapi_agent.py get-call <id>             # Get call details
python3 {baseDir}/scripts/vapi_agent.py list-calls                # List all calls
python3 {baseDir}/scripts/vapi_agent.py list-phones               # List phone numbers
python3 {baseDir}/scripts/vapi_agent.py import-phone '{...}'      # Import phone number
python3 {baseDir}/scripts/vapi_agent.py update-phone '{...}'      # Update phone config
```

## Credits
Built by [M. Abidi](https://www.linkedin.com/in/mohammad-ali-abidi) | [agxntsix.ai](https://www.agxntsix.ai)
[YouTube](https://youtube.com/@aiwithabidi) | [GitHub](https://github.com/aiwithabidi)
Part of the **AgxntSix Skill Suite** for OpenClaw agents.

📅 **Need help setting up OpenClaw for your business?** [Book a free consultation](https://cal.com/agxntsix/abidi-openclaw)

## [Additional Markdown]

### scripts/voice_comparison.md

# Voice AI Platform Comparison: Vapi vs Bland.ai vs Retell

## Overview

| | Vapi | Bland.ai | Retell |
|---|---|---|---|
| **Founded** | 2023 | 2023 | 2023 |
| **Focus** | Developer platform | Outbound automation | Enterprise voice |
| **API Style** | REST + WebSocket | REST | REST + WebSocket |
| **Open Source** | Partially | No | No |

## Pricing (as of 2026)

| | Vapi | Bland.ai | Retell |
|---|---|---|---|
| **Per-minute cost** | $0.05/min base + provider | $0.09/min all-inclusive | $0.07-0.15/min |
| **LLM cost** | Pass-through (your keys) | Included | Pass-through |
| **STT cost** | Pass-through | Included | Included |
| **TTS cost** | Pass-through | Included | Pass-through |
| **Phone cost** | ~$2/mo per number | ~$2/mo per number | ~$2-6/mo per number |
| **Free tier** | $10 credit | Limited testing | $10 credit |

### Cost Analysis
- **Cheapest for low volume:** Vapi (you control provider costs)
- **Cheapest for high volume:** Bland.ai (flat rate, predictable)
- **Most expensive but premium:** Retell (enterprise features justify cost)

## Features

| Feature | Vapi | Bland.ai | Retell |
|---|---|---|---|
| **Latency** | 600-1000ms | 400-700ms | 400-600ms |
| **Custom LLM** | ✅ Any OpenAI-compatible | ✅ Limited options | ✅ Via API |
| **BYO Keys** | ✅ Full control | ❌ | ✅ |
| **Function Calling** | ✅ Native | ✅ Via pathways | ✅ |
| **Knowledge Base** | ✅ Built-in RAG | ✅ | ✅ |
| **Call Transfer** | ✅ Warm/cold | ✅ | ✅ |
| **DTMF (keypad)** | ✅ | ✅ | ✅ |
| **Voicemail Detection** | ✅ | ✅ | ✅ |
| **Batch Calling** | Via API loop | ✅ Native campaigns | Via API |
| **Webhooks** | ✅ Rich events | ✅ | ✅ |
| **WebSocket Streaming** | ✅ | ❌ | ✅ |
| **Multi-language** | 100+ via providers | 30+ | 30+ |
| **Custom Voices** | ✅ ElevenLabs clones | ✅ Limited | ✅ |
| **Analytics** | ✅ Dashboard | ✅ Dashboard | ✅ Dashboard |
| **SOC 2** | In progress | No | Yes |
| **HIPAA** | BAA available | No | BAA available |

## Voice Provider Support

| Provider | Vapi | Bland.ai | Retell |
|---|---|---|---|
| ElevenLabs | ✅ | ❌ (own voices) | ✅ |
| PlayHT | ✅ | ❌ | ✅ |
| Deepgram TTS | ✅ | ❌ | ✅ |
| Azure TTS | ✅ | ❌ | ❌ |
| OpenAI TTS | ✅ | ❌ | ✅ |
| Custom/Cloned | ✅ | ✅ | ✅ |

## Best Use Cases

### Choose Vapi When:
- You want **maximum control** over the stack
- Building **complex conversational flows** with function calling
- Need **custom LLM integration** (fine-tuned models, local LLMs)
- Developer-first team comfortable with APIs
- Need **web-based voice** (browser SDK) + phone
- Want to use your own API keys to control costs

### Choose Bland.ai When:
- Running **high-volume outbound campaigns** (1000+ calls/day)
- Need **simple setup** — don't want to manage multiple providers
- **Predictable pricing** is important (flat per-minute)
- Building **appointment setting** or **lead qualification** flows
- Less technical team, want a more managed solution
- Pathways visual builder for call flows

### Choose Retell When:
- **Enterprise requirements** (SOC 2, HIPAA, SLAs)
- Need the **lowest latency** possible
- Building **customer support** or **IVR replacement**
- Need **on-prem deployment** option
- Want the most natural-sounding conversations
- High reliability and uptime requirements

## Integration Comparison

### CRM Integration
- **Vapi:** Webhook → your server → CRM API (most flexible)
- **Bland.ai:** Native Zapier, webhook support
- **Retell:** Webhook → your server → CRM API

### Calendar Booking
- **Vapi:** Function calling → calendar API (real-time)
- **Bland.ai:** Pathway nodes → Cal.com, Calendly
- **Retell:** Function calling → calendar API

### Knowledge Base
- **Vapi:** Upload docs, auto-RAG during calls
- **Bland.ai:** Upload docs or connect URLs
- **Retell:** Upload docs, knowledge base API

## Migration Considerations

Moving between platforms is relatively easy since all use similar concepts:
1. **Prompts** transfer directly (minor adjustments for voice style)
2. **Phone numbers** can usually be ported
3. **Webhooks** need endpoint updates
4. **Function calling** schemas are similar but not identical

## Recommendation

**For most OpenClaw users:** Start with **Vapi**. It offers the best developer experience, most flexibility, and the ability to use any LLM. The community is the largest, and docs are excellent.

Scale to Bland.ai if you need high-volume outbound campaigns with simple flows.
Consider Retell for enterprise deployments where compliance and latency are critical.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aiwithabidi",
  "slug": "voice-agent-pro",
  "displayName": "Voice Agent Builder Pro",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771147658437,
    "commit": "https://github.com/openclaw/skills/commit/1d137fe4c13ac320b7dbb297a6b66c789213ccd1"
  },
  "history": []
}
```

### scripts/vapi_agent.py

```python
#!/usr/bin/env python3
"""
Vapi Voice AI Agent API wrapper for OpenClaw.
Requires: VAPI_API_KEY environment variable.

Usage:
    python3 vapi_agent.py create-agent '{"name":"My Agent","firstMessage":"Hello!",...}'
    python3 vapi_agent.py list-agents
    python3 vapi_agent.py call '{"assistantId":"...","phoneNumberId":"...","customer":{"number":"+1..."}}'
    python3 vapi_agent.py list-calls
    python3 vapi_agent.py get-call <callId>
"""

import os
import sys
import json
import urllib.request
import urllib.error

BASE_URL = "https://api.vapi.ai"


def get_api_key():
    key = os.environ.get("VAPI_API_KEY")
    if not key:
        print(json.dumps({"error": "VAPI_API_KEY environment variable not set"}))
        sys.exit(1)
    return key


def api_request(method: str, path: str, data: dict = None) -> dict:
    """Make authenticated Vapi API request."""
    url = f"{BASE_URL}{path}"
    headers = {
        "Authorization": f"Bearer {get_api_key()}",
        "Content-Type": "application/json",
    }
    body = json.dumps(data).encode() if data else None

    try:
        req = urllib.request.Request(url, data=body, headers=headers, method=method)
        with urllib.request.urlopen(req, timeout=30) as resp:
            response_body = resp.read().decode()
            return json.loads(response_body) if response_body else {"status": "success"}
    except urllib.error.HTTPError as e:
        error_body = e.read().decode() if e.fp else ""
        try:
            return {"error": f"HTTP {e.code}", "details": json.loads(error_body)}
        except (json.JSONDecodeError, ValueError):
            return {"error": f"HTTP {e.code}", "details": error_body}
    except urllib.error.URLError as e:
        return {"error": f"Connection error: {e.reason}"}
    except Exception as e:
        return {"error": str(e)}


# ─── Assistant (Agent) Operations ───

def create_agent(config: dict) -> dict:
    """Create a new voice agent/assistant."""
    payload = {
        "name": config.get("name", "Unnamed Agent"),
        "firstMessage": config.get("firstMessage", "Hello! How can I help you?"),
        "model": config.get("model", {
            "provider": "openai",
            "model": "gpt-4o",
            "messages": [{"role": "system", "content": config.get("systemPrompt", "You are a helpful voice assistant. Keep responses brief and conversational.")}],
            "temperature": config.get("temperature", 0.7),
        }),
        "voice": config.get("voice", {
            "provider": "11labs",
            "voiceId": "21m00Tcm4TlvDq8ikWAM",  # Rachel - default
        }),
        "endCallFunctionEnabled": config.get("endCallFunctionEnabled", True),
        "maxDurationSeconds": config.get("maxDurationSeconds", 600),
        "silenceTimeoutSeconds": config.get("silenceTimeoutSeconds", 30),
    }

    # Add optional fields
    if "serverUrl" in config:
        payload["serverUrl"] = config["serverUrl"]
    if "transcriber" in config:
        payload["transcriber"] = config["transcriber"]
    if "forwardingPhoneNumber" in config:
        payload["forwardingPhoneNumber"] = config["forwardingPhoneNumber"]

    return api_request("POST", "/assistant", payload)


def get_agent(assistant_id: str) -> dict:
    return api_request("GET", f"/assistant/{assistant_id}")


def list_agents() -> dict:
    return api_request("GET", "/assistant")


def update_agent(assistant_id: str, updates: dict) -> dict:
    return api_request("PATCH", f"/assistant/{assistant_id}", updates)


def delete_agent(assistant_id: str) -> dict:
    return api_request("DELETE", f"/assistant/{assistant_id}")


# ─── Call Operations ───

def make_call(config: dict) -> dict:
    """Make an outbound call."""
    payload = {
        "assistantId": config["assistantId"],
        "customer": config["customer"],
    }
    if "phoneNumberId" in config:
        payload["phoneNumberId"] = config["phoneNumberId"]
    if "assistantOverrides" in config:
        payload["assistantOverrides"] = config["assistantOverrides"]
    return api_request("POST", "/call/phone", payload)


def get_call(call_id: str) -> dict:
    return api_request("GET", f"/call/{call_id}")


def list_calls() -> dict:
    return api_request("GET", "/call")


# ─── Phone Number Operations ───

def list_phones() -> dict:
    return api_request("GET", "/phone-number")


def import_phone(config: dict) -> dict:
    return api_request("POST", "/phone-number", config)


def update_phone(config: dict) -> dict:
    phone_id = config.pop("id")
    return api_request("PATCH", f"/phone-number/{phone_id}", config)


# ─── CLI Router ───

def main():
    if len(sys.argv) < 2:
        print("Usage: vapi_agent.py <command> [args...]")
        print("Commands: create-agent, get-agent, list-agents, update-agent, delete-agent,")
        print("          call, get-call, list-calls, list-phones, import-phone, update-phone")
        sys.exit(1)

    command = sys.argv[1]
    args = sys.argv[2:]

    commands = {
        "create-agent": lambda: create_agent(json.loads(args[0])),
        "get-agent": lambda: get_agent(args[0]),
        "list-agents": lambda: list_agents(),
        "update-agent": lambda: update_agent(args[0], json.loads(args[1])),
        "delete-agent": lambda: delete_agent(args[0]),
        "call": lambda: make_call(json.loads(args[0])),
        "get-call": lambda: get_call(args[0]),
        "list-calls": lambda: list_calls(),
        "list-phones": lambda: list_phones(),
        "import-phone": lambda: import_phone(json.loads(args[0])),
        "update-phone": lambda: update_phone(json.loads(args[0])),
    }

    if command not in commands:
        print(json.dumps({"error": f"Unknown command: {command}"}))
        sys.exit(1)

    try:
        result = commands[command]()
        print(json.dumps(result, indent=2))
    except IndexError:
        print(json.dumps({"error": f"Missing arguments for {command}"}))
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(json.dumps({"error": f"Invalid JSON: {e}"}))
        sys.exit(1)


if __name__ == "__main__":
    main()
```

