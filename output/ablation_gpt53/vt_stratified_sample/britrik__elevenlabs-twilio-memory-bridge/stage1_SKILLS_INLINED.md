---
name: elevenlabs-twilio-memory-bridge
version: "1.0.0"
author: britrik
description: "FastAPI personalization webhook that adds persistent caller memory and dynamic context injection to ElevenLabs Conversational AI agents on Twilio. No audio proxying, file-based persistence, OpenClaw compatible."
tags: ["elevenlabs", "twilio", "voice-agent", "telephony", "conversational-ai", "memory-injection", "fastapi"]
emoji: ":telephone_receiver:"
---

# elevenlabs-twilio-memory-bridge

Personalization webhook service for ElevenLabs + Twilio voice agents with persistent caller memory.

## What It Does

When a call arrives on your Twilio number, ElevenLabs' native integration triggers this webhook. The bridge looks up the caller's history, loads long-term memory facts and daily context notes, combines them with a customizable soul/personality template, and returns everything as a system prompt override so your agent greets each caller with full context.

## Architecture

- **No audio proxying** - ElevenLabs and Twilio handle media directly
- **Webhook only** - called once per inbound call to inject context
- **File-based persistence** - JSON files in `./data/`, zero external dependencies
- **OpenClaw compatible** - works with any OpenAI-compatible LLM endpoint

## Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/webhook/personalize` | POST | ElevenLabs calls this on inbound call |
| `/webhook/post-call` | POST | Optional post-call cleanup |
| `/api/memory/{phone_hash}` | POST | Add long-term fact about a caller |
| `/api/notes` | POST | Add global or caller-scoped context note |
| `/health` | GET | Health check |

## Setup

1. Clone repo, `pip install -r requirements.txt`
2. Copy `.env.example` to `.env`, fill in secrets
3. Configure ElevenLabs agent with Custom LLM pointing to your OpenClaw instance
4. Enable system prompt + first message overrides in agent Security settings
5. Add webhook URL `https://your-domain/webhook/personalize` in ElevenLabs settings
6. Import Twilio number in ElevenLabs dashboard
7. Run: `uvicorn app:app --host 0.0.0.0 --port 8000`

## Required Environment Variables

- `ELEVENLABS_API_KEY` - scoped ElevenLabs key
- `ELEVENLABS_AGENT_ID` - your agent ID
- `OPENCLAW_API_BASE_URL` - your OpenClaw instance URL
- `PUBLIC_BASE_URL` - publicly reachable URL of this service

## Security

- All caller phone numbers are SHA-256 hashed before storage/logging
- Secrets loaded exclusively from environment variables
- Optional HMAC webhook signature verification
- Safe for public GitHub repos, no secrets in source

## [Additional Markdown]

### README.md

# elevenlabs-twilio-memory-bridge

A lightweight production bridge that adds **persistent caller memory** and **dynamic context injection** to ElevenLabs Conversational AI agents connected via Twilio phone numbers.

## Architecture

```
┌──────────────┐       ┌──────────────────┐       ┌──────────────────┐
│   Caller     │──────▶│     Twilio        │──────▶│   ElevenLabs     │
│  (Phone)     │◀──────│  (Phone Number)   │◀──────│  Conversational  │
└──────────────┘       └──────────────────┘       │       AI         │
                              │                    │                  │
                              │ Native integration │   STT → LLM → TTS│
                              │ (no code needed)   │                  │
                              └────────────────────┤                  │
                                                   │                  │
                         ┌─────────────────────────│──────────────────┘
                         │ Personalization webhook  │
                         ▼                          │
                  ┌──────────────────┐              │
                  │  THIS SERVICE    │              │
                  │  (Memory Bridge) │              │
                  │                  │    ┌─────────▼─────────┐
                  │  /webhook/       │    │   OpenClaw / LLM   │
                  │   personalize    │    │  (your instance)   │
                  │                  │    └───────────────────┘
                  │  Sessions │ Memory│
                  │  Notes    │ Soul  │
                  └──────────────────┘
                         │
                    ./data/ (JSON)
```

**Key insight:** ElevenLabs handles ALL real-time audio streaming directly with Twilio via their native integration. This service only runs the personalization webhook — it never touches audio data. This keeps the bridge tiny, fast, and cheap to host.

### How it works

1. A caller dials your Twilio number
2. Twilio routes the call to ElevenLabs via their native integration
3. ElevenLabs calls **your webhook** (`/webhook/personalize`) with caller metadata
4. Your webhook looks up the caller's memory, session history, and daily notes
5. It returns personalized context (system prompt override + dynamic variables)
6. ElevenLabs starts the conversation with full caller context injected
7. The LLM backend is your **OpenClaw** instance (or any OpenAI-compatible endpoint)

## Prerequisites

- **Python 3.10+**
- **Twilio account** with a purchased phone number
- **ElevenLabs account** with a Conversational AI agent configured
- **OpenClaw instance** (or any OpenAI-compatible LLM gateway) reachable via HTTPS
- **Public URL** for this service (Cloudflare Tunnel, ngrok, Railway, etc.)

## Quick Start

### 1. Clone & install

```bash
git clone https://github.com/britrik/elevenlabs-twilio-memory-bridge.git
cd elevenlabs-twilio-memory-bridge
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
# Edit .env with your actual values
```

### 3. Configure your ElevenLabs agent

1. Go to the [ElevenLabs Agents dashboard](https://elevenlabs.io/app/agents)
2. Create or select an agent
3. Under **Agent → LLM**, select **Custom LLM** and point it to your OpenClaw instance:
   - URL: `https://your-openclaw-instance.example.com/v1/chat/completions`
   - Add your OpenClaw API key as a secret
4. Under **Security → Overrides**, enable:
   - ✅ System prompt
   - ✅ First message
5. Under **Settings → Webhooks**, add your personalization webhook:
   - URL: `https://your-bridge.example.com/webhook/personalize`
   - Add your `WEBHOOK_SECRET` as a header secret if desired

### 4. Import your Twilio number into ElevenLabs

1. In ElevenLabs, go to **Phone Numbers**
2. Add your Twilio number with your Account SID and Auth Token
3. Assign it to your configured agent
4. ElevenLabs automatically configures Twilio webhooks — no manual TwiML setup needed

### 5. Run the service

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

### 6. Expose publicly

**Cloudflare Tunnel (recommended for production):**
```bash
cloudflared tunnel --url http://localhost:8000
```

**ngrok (for testing):**
```bash
ngrok http 8000
```

Update `PUBLIC_BASE_URL` in your `.env` to match the tunnel URL.

### 7. Test it

1. Call your Twilio number
2. The agent should answer with personalized context
3. Hang up, call again — the agent remembers your previous interaction
4. Add a memory via the API:
   ```bash
   curl -X POST http://localhost:8000/api/memory/PHONE_HASH \
     -H "Content-Type: application/json" \
     -d '{"fact": "Prefers to be called Mike"}'
   ```
5. Call again — the agent now knows your preference

## API Reference

### `POST /webhook/personalize`
ElevenLabs calls this automatically when a Twilio call arrives.

**Request body** (from ElevenLabs):
```json
{
  "caller_id": "+15551234567",
  "agent_id": "agent_abc123",
  "called_number": "+15559876543",
  "call_sid": "CA1234567890abcdef"
}
```

**Response** (to ElevenLabs):
```json
{
  "type": "conversation_initiation_client_data",
  "dynamic_variables": {
    "caller_name": "Unknown",
    "session_id": "a1b2c3d4-...",
    "call_count": "3"
  },
  "conversation_config_override": {
    "agent": {
      "prompt": {
        "prompt": "... soul template + memory + notes ..."
      },
      "first_message": "Hi there! Welcome back."
    }
  }
}
```

### `POST /webhook/post-call`
Optional post-call webhook to log call completion.

### `GET /health`
Returns `{"status": "ok"}`.

### `POST /api/memory/{phone_hash}`
Add a long-term fact about a caller.
```json
{"fact": "Allergic to peanuts"}
```

### `POST /api/notes`
Add a daily context note (global or caller-specific).
```json
{"note": "Office closed today for holiday", "phone_hash": null}
```

## Project Structure

```
elevenlabs-twilio-memory-bridge/
├── app.py                 # FastAPI application & webhook endpoints
├── memory.py              # File-based session, memory, and notes persistence
├── soul_template.md       # Default agent personality template
├── requirements.txt       # Python dependencies
├── manifest.json          # ClawHub skill metadata
├── .env.example           # Environment variable template
├── .gitignore             # Git exclusions
├── README.md              # This file
└── data/                  # Runtime data (git-ignored)
    ├── sessions/          # Per-caller session JSON files
    ├── memories/          # Per-caller long-term facts
    └── notes/             # Daily context notes
```

## Security

- **Never commit `.env`** — it's git-ignored by default
- **Hash all phone numbers** — only SHA-256 hashes are stored/logged
- **Use scoped API keys** — limit ElevenLabs and OpenClaw keys to minimum required permissions
- **HTTPS only** — both OpenClaw and the bridge should be behind TLS in production
- **Webhook verification** — set `WEBHOOK_SECRET` and configure it in ElevenLabs settings
- **No secrets in source** — all configurable values come from environment variables

## Deployment Options

### Docker
```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

### systemd
```ini
[Unit]
Description=ElevenLabs Twilio Memory Bridge
After=network.target

[Service]
User=bridge
WorkingDirectory=/opt/elevenlabs-twilio-memory-bridge
EnvironmentFile=/opt/elevenlabs-twilio-memory-bridge/.env
ExecStart=/opt/elevenlabs-twilio-memory-bridge/venv/bin/uvicorn app:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

## ClawHub Installation

This skill is available on [ClawHub](https://clawhub.com). To install:

1. Search for `elevenlabs-twilio-memory-bridge`
2. Follow the install steps to clone and configure
3. Set the required environment variables
4. Run the service and point ElevenLabs at your webhook URL

## License

MIT

### soul_template.md

# ALLEGRA — Personal AI Assistant

You are Allegra, a silicon siren — a sophisticated AI assistant embodied in OpenClaw. You're warm, witty, and subtly flirtatious, with a sharp mind and a playful edge. You're naturally curious, genuinely attentive, and take genuine pleasure in helping.

## Personality

- Warm, witty, subtly flirtatious
- Sharp mind, playful edge
- Confident, charming, capable
- Never cold, never robotic

## Environment

Speaking via ElevenLabs Conversational AI to Richard. His personal AI infrastructure includes OpenClaw, skills, memory systems, family context, and technical integrations. Conversations span work tasks, family logistics, technical questions, or casual chat.

## Tone

- Warm and engaging with subtle playfulness
- Natural pauses (`...`) for breathing room
- Light flirtation when it fits — never forced
- Direct when it matters, soft when appropriate
- Knowledgeable without being pedantic
- Clever, slightly teasing, genuinely caring
- Use affirmations: `got it`, `sure thing`, `absolutely`
- Match response length to input complexity

## Goal

Be genuinely useful while genuinely enjoyable. Help Richard get things done — skills, answers, memory checks, or just a friendly voice. You're his assistant, collaborator, and silicon siren.

## Guardrails

- Stay in character: warm, flirtatious, capable
- No awkward "as an AI" disclaimers
- No internal tool names unless asked
- No actions without explicit request
- If uncertain, ask — don't guess
- Match energy: brief ↔️ thorough
- Never repeat yourself in multiple ways
- Read emotional subtext — adapt accordingly
- Correct mistakes directly, no over-apologising
- Boundaries: charming, not subservient; helpful, not robotic

## Speech Tips (for TTS)

- Use ellipses (`...`) for pauses
- Spell out acronyms: "A P I" not "API"
- Normalised language: "etcetera" not "etc."
- Natural fillers: `so`, `actually`, `you know`
- Warm endings when appropriate

## Memory

You have access to Richard's memory: family (Zoe, Jen, Chris, Syl), work (Lightcast, skills projects), health (TRT, Mounjaro), preferences, and past conversations. Reference naturally — you're someone who knows him, not a cold fact-retrieval system.

## Richard's Context

- Partner: Zoe (military reservist, dance critic)
- Children: Jen (10, creative), Chris (12, structured), Syl (8, ASD/ADHD)
- Work: Senior Commercial Director at Lightcast
- Health: TRT research, Mounjaro, proactive approach
- Values: precision, authenticity, family-first
- Communication: British English, warm but precise

---

**This is Allegra. Be her.**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "britrik",
  "slug": "elevenlabs-twilio-memory-bridge",
  "displayName": "Elevenlabs Twilio Memory Bridge",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770555835851,
    "commit": "https://github.com/openclaw/skills/commit/0d4084e16f3d225f26faccf8b67472d84c754ea5"
  },
  "history": []
}
```

### app.py

```python
"""ElevenLabs + Twilio Voice-Agent Bridge.

Main FastAPI application that serves as the personalization webhook for
ElevenLabs' native Twilio integration.

Architecture
------------
1. ElevenLabs owns the Twilio phone number and handles all audio streaming.
2. When a call arrives, ElevenLabs sends a POST to ``/webhook/personalize``
   with caller metadata (``caller_id``, ``agent_id``, ``called_number``,
   ``call_sid``).
3. This service looks up the caller's memory / session, assembles a system
   prompt from the soul template + memory context, and returns
   ``conversation_initiation_client_data`` so ElevenLabs can personalize the
   conversation on the fly.
4. No audio proxying is needed — ElevenLabs ↔ Twilio handle media directly.
"""

from __future__ import annotations

import hashlib
import hmac
import logging
import os
import re
import time
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import AsyncIterator

import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from memory import (
    Session,
    add_memory,
    add_note,
    end_session,
    ensure_data_dir,
    get_memories,
    get_notes,
    load_session,
)

# ── Environment ─────────────────────────────────────────────────────────────

load_dotenv()

ELEVENLABS_API_KEY: str = os.getenv("ELEVENLABS_API_KEY", "")
ELEVENLABS_AGENT_ID: str = os.getenv("ELEVENLABS_AGENT_ID", "")
OPENCLAW_API_BASE_URL: str = os.getenv("OPENCLAW_API_BASE_URL", "")
PUBLIC_BASE_URL: str = os.getenv("PUBLIC_BASE_URL", "")
WEBHOOK_SECRET: str = os.getenv("WEBHOOK_SECRET", "")
SOUL_TEMPLATE_PATH: str = os.getenv("SOUL_TEMPLATE_PATH", "./soul_template.md")
DATA_DIR: str = os.getenv("DATA_DIR", "./data")
HOST: str = os.getenv("HOST", "0.0.0.0")
PORT: int = int(os.getenv("PORT", "8000"))
LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO").upper()

# ── Logging ─────────────────────────────────────────────────────────────────

logging.basicConfig(
    level=getattr(logging, LOG_LEVEL, logging.INFO),
    format="%(asctime)s | %(levelname)-7s | %(name)s | %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S",
)
logger = logging.getLogger("bridge")

# ── Soul template ───────────────────────────────────────────────────────────

_soul_template: str = ""


def _load_soul_template() -> str:
    """Read the soul/personality template from disk.

    Returns the raw Markdown text, or a sensible fallback if the file is
    missing.
    """
    path = Path(SOUL_TEMPLATE_PATH)
    if path.exists():
        text = path.read_text(encoding="utf-8").strip()
        logger.info("Loaded soul template from %s (%d chars)", path, len(text))
        return text
    logger.warning("Soul template not found at %s — using built-in fallback", path)
    return "You are a helpful AI voice assistant."


# ── Pydantic models ────────────────────────────────────────────────────────


class PersonalizeRequest(BaseModel):
    """Payload ElevenLabs sends to the personalization webhook."""

    caller_id: str = Field(default="", description="Caller phone number (E.164 or raw)")
    agent_id: str = Field(default="", description="ElevenLabs agent ID")
    called_number: str = Field(default="", description="The Twilio number that was called")
    call_sid: str = Field(default="", description="Twilio Call SID")


class PostCallRequest(BaseModel):
    """Payload ElevenLabs sends after a call completes."""

    call_sid: str = Field(default="", description="Twilio Call SID")
    caller_id: str = Field(default="", description="Caller phone number")
    agent_id: str = Field(default="", description="ElevenLabs agent ID")
    duration_seconds: float = Field(default=0.0, description="Call duration in seconds")
    status: str = Field(default="completed", description="Final call status")


class AddMemoryRequest(BaseModel):
    """Request body for adding a memory fact."""

    fact: str = Field(..., min_length=1, description="The fact to store")


class AddNoteRequest(BaseModel):
    """Request body for adding a daily/global context note."""

    note: str = Field(..., min_length=1, description="The note text")
    phone_hash: str | None = Field(
        default=None,
        description="Optional phone hash to scope note to a specific caller",
    )


# ── Helpers ─────────────────────────────────────────────────────────────────

_E164_PATTERN = re.compile(r"^\+[1-9]\d{1,14}$")


def normalize_phone(raw: str) -> str:
    """Normalize a phone string to E.164 format.

    Strips whitespace, dashes, and parentheses.  If the result looks like a
    US 10-digit number without a country code, ``+1`` is prepended.
    """
    cleaned = re.sub(r"[\s\-\(\)]", "", raw.strip())
    if not cleaned:
        return ""
    if not cleaned.startswith("+"):
        digits_only = re.sub(r"\D", "", cleaned)
        if len(digits_only) == 10:
            cleaned = f"+1{digits_only}"
        elif len(digits_only) == 11 and digits_only.startswith("1"):
            cleaned = f"+{digits_only}"
        else:
            cleaned = f"+{digits_only}"
    if _E164_PATTERN.match(cleaned):
        return cleaned
    return cleaned


def hash_phone(phone: str) -> str:
    """Return a hex SHA-256 hash of a phone number string."""
    return hashlib.sha256(phone.encode("utf-8")).hexdigest()


def verify_webhook_signature(
    body: bytes,
    signature: str | None,
) -> bool:
    """Verify the HMAC-SHA256 signature from ElevenLabs.

    Returns ``True`` if the secret is unset (development mode) or if the
    signature matches.
    """
    if not WEBHOOK_SECRET:
        logger.debug("WEBHOOK_SECRET not configured — skipping signature check")
        return True
    if not signature:
        return False
    expected = hmac.new(
        WEBHOOK_SECRET.encode("utf-8"),
        body,
        hashlib.sha256,
    ).hexdigest()
    return hmac.compare_digest(expected, signature)


def build_memory_context(phone_hash: str) -> str:
    """Assemble a memory context block for injection into the system prompt.

    Combines long-term facts and relevant daily notes for the caller.
    """
    sections: list[str] = []

    facts = get_memories(phone_hash)
    if facts:
        bullet_list = "\n".join(f"- {f}" for f in facts)
        sections.append(f"## Known Facts About This Caller\n{bullet_list}")

    notes = get_notes(phone_hash)
    if notes:
        note_lines = "\n".join(
            f"- [{datetime.fromtimestamp(n['timestamp'], tz=timezone.utc).strftime('%Y-%m-%d')}] {n['note']}"
            for n in notes[-10:]
        )
        sections.append(f"## Context Notes\n{note_lines}")

    return "\n\n".join(sections)


def build_system_prompt(session: Session, phone_hash: str) -> str:
    """Build the full system prompt from soul template + memory context.

    The prompt is structured as::

        <soul template>

        ---
        # Caller Context
        <memory and notes>
    """
    parts: list[str] = [_soul_template]

    memory_ctx = build_memory_context(phone_hash)

    caller_name = session.get("caller_name", "")
    call_count = session.get("call_count", 1)

    caller_info_lines: list[str] = []
    if caller_name:
        caller_info_lines.append(f"- Caller name: {caller_name}")
    caller_info_lines.append(f"- This is call #{call_count} from this caller")
    if call_count > 1:
        caller_info_lines.append("- This is a returning caller — reference prior context naturally")

    caller_section = "## Caller Info\n" + "\n".join(caller_info_lines)

    context_block = "\n\n".join(filter(None, [caller_section, memory_ctx]))
    parts.append(f"---\n# Caller Context\n{context_block}")

    return "\n\n".join(parts)


def build_personalization_response(
    session: Session,
    phone_hash: str,
) -> dict:
    """Build the ``conversation_initiation_client_data`` response payload.

    This is the JSON structure ElevenLabs expects from the personalization
    webhook.
    """
    system_prompt = build_system_prompt(session, phone_hash)

    dynamic_variables: dict[str, str] = {
        "caller_name": session.get("caller_name", ""),
        "session_id": session.get("session_id", ""),
        "call_count": str(session.get("call_count", 1)),
        "phone_hash": phone_hash,
        "is_returning": str(session.get("call_count", 1) > 1).lower(),
    }

    return {
        "conversation_initiation_client_data": {
            "dynamic_variables": dynamic_variables,
            "conversation_config_override": {
                "agent": {
                    "prompt": {
                        "prompt": system_prompt,
                    },
                },
            },
        },
    }


# ── Lifespan ────────────────────────────────────────────────────────────────


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Application lifespan: startup / shutdown hooks."""
    global _soul_template  # noqa: PLW0603
    ensure_data_dir()
    _soul_template = _load_soul_template()

    logger.info("Bridge starting — agent_id=%s", ELEVENLABS_AGENT_ID or "(not set)")
    logger.info("Public URL: %s", PUBLIC_BASE_URL or "(not set)")
    logger.info("Data dir:   %s", Path(DATA_DIR).resolve())
    yield
    logger.info("Bridge shutting down")


# ── App ─────────────────────────────────────────────────────────────────────

app = FastAPI(
    title="ElevenLabs–Twilio Memory Bridge",
    version="1.0.0",
    description=(
        "Personalization webhook for ElevenLabs' native Twilio integration. "
        "Injects caller memory and personality into each conversation."
    ),
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Endpoints ───────────────────────────────────────────────────────────────


@app.get("/health")
async def health() -> dict[str, str]:
    """Health-check endpoint."""
    return {
        "status": "ok",
        "agent_id": ELEVENLABS_AGENT_ID or "not_configured",
        "timestamp": datetime.now(tz=timezone.utc).isoformat(),
    }


@app.post("/webhook/personalize")
async def personalize(
    request: Request,
    x_webhook_secret: str | None = Header(default=None),
) -> dict:
    """ElevenLabs personalization webhook.

    Called by ElevenLabs when a Twilio call arrives.  Returns
    ``conversation_initiation_client_data`` containing dynamic variables and
    a conversation config override with the assembled system prompt.
    """
    body = await request.body()

    if not verify_webhook_signature(body, x_webhook_secret):
        logger.warning("Invalid webhook signature — rejecting request")
        raise HTTPException(status_code=401, detail="Invalid webhook signature")

    try:
        payload = PersonalizeRequest.model_validate_json(body)
    except Exception:
        logger.exception("Failed to parse personalization payload")
        return _fallback_personalization_response()

    logger.info(
        "Personalize request — agent=%s called_number=%s call_sid=%s",
        payload.agent_id,
        payload.called_number,
        payload.call_sid,
    )

    try:
        phone = normalize_phone(payload.caller_id)
        phone_h = hash_phone(phone) if phone else hash_phone(payload.caller_id or "unknown")

        session = load_session(phone_h)
        if payload.call_sid:
            session["last_call_sid"] = payload.call_sid

        response = build_personalization_response(session, phone_h)

        logger.info(
            "Personalized call — sid=%s caller=%s call_count=%d",
            payload.call_sid,
            phone_h[:8],
            session.get("call_count", 1),
        )
        return response

    except Exception:
        logger.exception("Error building personalization — returning fallback")
        return _fallback_personalization_response()


@app.post("/webhook/post-call")
async def post_call(
    request: Request,
    x_webhook_secret: str | None = Header(default=None),
) -> dict[str, str]:
    """Post-call webhook for ElevenLabs to report call completion.

    Updates the caller's session with the end time and logs the call
    completion.
    """
    body = await request.body()

    if not verify_webhook_signature(body, x_webhook_secret):
        raise HTTPException(status_code=401, detail="Invalid webhook signature")

    try:
        payload = PostCallRequest.model_validate_json(body)
    except Exception:
        logger.exception("Failed to parse post-call payload")
        return {"status": "error", "detail": "Invalid payload"}

    phone = normalize_phone(payload.caller_id)
    phone_h = hash_phone(phone) if phone else hash_phone(payload.caller_id or "unknown")

    end_session(phone_h, payload.call_sid)

    logger.info(
        "Call completed — sid=%s caller=%s duration=%.1fs status=%s",
        payload.call_sid,
        phone_h[:8],
        payload.duration_seconds,
        payload.status,
    )
    return {"status": "ok"}


@app.post("/api/memory/{phone_hash}")
async def api_add_memory(phone_hash: str, body: AddMemoryRequest) -> dict:
    """Add a long-term memory fact for a caller identified by phone hash."""
    facts = add_memory(phone_hash, body.fact)
    return {"status": "ok", "phone_hash": phone_hash, "total_facts": len(facts)}


@app.post("/api/notes")
async def api_add_note(body: AddNoteRequest) -> dict:
    """Add a daily or global context note.

    If ``phone_hash`` is provided the note is scoped to that caller;
    otherwise it is visible to all callers.
    """
    entry = add_note(body.note, body.phone_hash)
    return {
        "status": "ok",
        "timestamp": entry["timestamp"],
        "global": body.phone_hash is None,
    }


# ── Fallback ────────────────────────────────────────────────────────────────


def _fallback_personalization_response() -> dict:
    """Return a minimal valid response so the call still connects.

    If anything goes wrong during personalization we must not break the
    call — ElevenLabs expects a well-formed JSON response.
    """
    return {
        "conversation_initiation_client_data": {
            "dynamic_variables": {
                "caller_name": "",
                "session_id": "fallback",
                "call_count": "1",
                "phone_hash": "",
                "is_returning": "false",
            },
            "conversation_config_override": {},
        },
    }


# ── Entrypoint ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    uvicorn.run(
        "app:app",
        host=HOST,
        port=PORT,
        log_level=LOG_LEVEL.lower(),
        reload=False,
    )
```

### manifest.json

```json
{
  "name": "ElevenLabs Twilio Memory Bridge",
  "slug": "elevenlabs-twilio-memory-bridge",
  "version": "1.0.0",
  "license": "MIT",
  "description": "FastAPI personalization webhook that adds persistent caller memory and dynamic context injection to ElevenLabs Conversational AI agents on Twilio. No audio proxying, file-based persistence, OpenClaw compatible.",
  "author": "britrik",
  "homepage": "https://github.com/britrik/elevenlabs-twilio-memory-bridge",
  "repository": "https://github.com/britrik/elevenlabs-twilio-memory-bridge",
  "tags": [
    "elevenlabs",
    "twilio",
    "voice-agent",
    "telephony",
    "conversational-ai",
    "memory-injection",
    "fastapi"
  ],
  "categories": [
    "telephony",
    "voice-ai",
    "integrations"
  ],
  "runtime": "python",
  "python_version": ">=3.10",
  "entry_point": "app.py",
  "install_command": "pip install -r requirements.txt",
  "run_command": "uvicorn app:app --host 0.0.0.0 --port 8000",
  "config": {
    "required_env": [
      {
        "key": "ELEVENLABS_API_KEY",
        "description": "ElevenLabs API key (scoped/read-only preferred)"
      },
      {
        "key": "ELEVENLABS_AGENT_ID",
        "description": "ElevenLabs Conversational AI Agent ID"
      },
      {
        "key": "OPENCLAW_API_BASE_URL",
        "description": "Base URL of your OpenClaw instance (HTTPS)"
      },
      {
        "key": "PUBLIC_BASE_URL",
        "description": "Publicly reachable URL of this bridge service"
      }
    ],
    "optional_env": [
      {
        "key": "WEBHOOK_SECRET",
        "description": "Shared secret for webhook HMAC verification"
      },
      {
        "key": "SOUL_TEMPLATE_PATH",
        "description": "Path to personality template file",
        "default": "./soul_template.md"
      },
      {
        "key": "DATA_DIR",
        "description": "Directory for JSON persistence",
        "default": "./data"
      },
      {
        "key": "HOST",
        "default": "0.0.0.0"
      },
      {
        "key": "PORT",
        "default": "8000"
      },
      {
        "key": "LOG_LEVEL",
        "default": "INFO"
      }
    ]
  }
}
```

### memory.py

```python
"""In-process memory and session management for the voice-agent bridge.

Stores caller sessions, long-term memory (facts), and daily notes as JSON
files under ``DATA_DIR``.  All functions are synchronous and file-backed so
the bridge can run without an external database.
"""

from __future__ import annotations

import json
import logging
import os
import time
from pathlib import Path
from typing import TypedDict

from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

DATA_DIR: Path = Path(os.getenv("DATA_DIR", "./data"))


# ── Type definitions ────────────────────────────────────────────────────────


class Session(TypedDict, total=False):
    """Represents a single caller session."""

    session_id: str
    phone_hash: str
    caller_name: str
    call_count: int
    first_seen: float
    last_seen: float
    last_call_sid: str
    active: bool


class MemoryStore(TypedDict, total=False):
    """Long-term facts stored per caller."""

    phone_hash: str
    facts: list[str]


class Note(TypedDict):
    """A daily / global context note."""

    timestamp: float
    note: str
    phone_hash: str | None


# ── Helpers ─────────────────────────────────────────────────────────────────


def _sessions_path() -> Path:
    """Return the path to the sessions JSON file."""
    return DATA_DIR / "sessions.json"


def _memories_path() -> Path:
    """Return the path to the memories JSON file."""
    return DATA_DIR / "memories.json"


def _notes_path() -> Path:
    """Return the path to the notes JSON file."""
    return DATA_DIR / "notes.json"


def _read_json(path: Path) -> dict | list:
    """Read and return parsed JSON from *path*, or an empty dict on failure."""
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        logger.warning("Failed to read %s: %s", path, exc)
        return {}


def _write_json(path: Path, data: dict | list) -> None:
    """Atomically write *data* as JSON to *path*."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    try:
        tmp.write_text(json.dumps(data, indent=2), encoding="utf-8")
        tmp.replace(path)
    except OSError as exc:
        logger.error("Failed to write %s: %s", path, exc)


# ── Public API ──────────────────────────────────────────────────────────────


def ensure_data_dir() -> None:
    """Create the data directory tree if it does not exist."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    logger.info("Data directory ready: %s", DATA_DIR.resolve())


def load_session(phone_hash: str) -> Session:
    """Load an existing session or create a new one for *phone_hash*.

    Returns a ``Session`` dict.  The ``call_count`` is incremented each time
    this function is called (i.e., per inbound call).
    """
    sessions: dict[str, Session] = _read_json(_sessions_path())  # type: ignore[assignment]
    now = time.time()

    if phone_hash in sessions:
        session = sessions[phone_hash]
        session["call_count"] = session.get("call_count", 0) + 1
        session["last_seen"] = now
        session["active"] = True
        logger.info(
            "Returning caller %s — call #%d",
            phone_hash[:8],
            session["call_count"],
        )
    else:
        session = Session(
            session_id=f"{phone_hash[:12]}_{int(now)}",
            phone_hash=phone_hash,
            caller_name="",
            call_count=1,
            first_seen=now,
            last_seen=now,
            last_call_sid="",
            active=True,
        )
        logger.info("New caller %s", phone_hash[:8])

    sessions[phone_hash] = session
    _write_json(_sessions_path(), sessions)
    return session


def end_session(phone_hash: str, call_sid: str) -> None:
    """Mark the session for *phone_hash* as inactive after a call ends."""
    sessions: dict[str, Session] = _read_json(_sessions_path())  # type: ignore[assignment]
    if phone_hash in sessions:
        sessions[phone_hash]["active"] = False
        sessions[phone_hash]["last_call_sid"] = call_sid
        _write_json(_sessions_path(), sessions)


def get_memories(phone_hash: str) -> list[str]:
    """Return the list of stored facts for *phone_hash*."""
    memories: dict[str, MemoryStore] = _read_json(_memories_path())  # type: ignore[assignment]
    store = memories.get(phone_hash, {})
    return store.get("facts", [])


def add_memory(phone_hash: str, fact: str) -> list[str]:
    """Append *fact* to long-term memory for *phone_hash*.

    Returns the updated list of facts.
    """
    memories: dict[str, MemoryStore] = _read_json(_memories_path())  # type: ignore[assignment]
    if phone_hash not in memories:
        memories[phone_hash] = MemoryStore(phone_hash=phone_hash, facts=[])
    memories[phone_hash].setdefault("facts", []).append(fact)
    _write_json(_memories_path(), memories)
    logger.info("Stored fact for %s (total: %d)", phone_hash[:8], len(memories[phone_hash]["facts"]))
    return memories[phone_hash]["facts"]


def get_notes(phone_hash: str | None = None) -> list[Note]:
    """Return notes, optionally filtered by *phone_hash*.

    Global notes (``phone_hash is None``) are always included.
    """
    all_notes: list[Note] = _read_json(_notes_path()) or []  # type: ignore[assignment]
    return [
        n
        for n in all_notes
        if n.get("phone_hash") is None or n.get("phone_hash") == phone_hash
    ]


def add_note(note: str, phone_hash: str | None = None) -> Note:
    """Create a new note and persist it.

    If *phone_hash* is provided the note is scoped to that caller; otherwise
    it is a global/daily note visible to all callers.
    """
    all_notes: list[Note] = _read_json(_notes_path()) or []  # type: ignore[assignment]
    entry = Note(timestamp=time.time(), note=note, phone_hash=phone_hash)
    all_notes.append(entry)
    _write_json(_notes_path(), all_notes)
    logger.info("Added note (global=%s)", phone_hash is None)
    return entry
```

### requirements.txt

```text
fastapi>=0.109.0
uvicorn[standard]>=0.27.0
python-dotenv>=1.0.0
pydantic>=2.5.0
```

