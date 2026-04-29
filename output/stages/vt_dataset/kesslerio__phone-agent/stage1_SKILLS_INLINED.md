---
name: phone-agent
description: "Run a real-time AI phone agent using Twilio, Deepgram, and ElevenLabs. Handles incoming calls, transcribes audio, generates responses via LLM, and speaks back via streaming TTS. Use when user wants to: (1) Test voice AI capabilities, (2) Handle phone calls programmatically, (3) Build a conversational voice bot."
---

# Phone Agent Skill

Runs a local FastAPI server that acts as a real-time voice bridge.

## Architecture

```
Twilio (Phone) <--> WebSocket (Audio) <--> [Local Server] <--> Deepgram (STT)
                                                  |
                                                  +--> OpenAI (LLM)
                                                  +--> ElevenLabs (TTS)
```

## Prerequisites

1.  **Twilio Account**: Phone number + TwiML App.
2.  **Deepgram API Key**: For fast speech-to-text.
3.  **OpenAI API Key**: For the conversation logic.
4.  **ElevenLabs API Key**: For realistic text-to-speech.
5.  **Ngrok** (or similar): To expose your local port 8080 to Twilio.

## Setup

1.  **Install Dependencies**:
    ```bash
    pip install -r scripts/requirements.txt
    ```

2.  **Set Environment Variables** (in `~/.moltbot/.env`, `~/.clawdbot/.env`, or export):
    ```bash
    export DEEPGRAM_API_KEY="your_key"
    export OPENAI_API_KEY="your_key"
    export ELEVENLABS_API_KEY="your_key"
    export TWILIO_ACCOUNT_SID="your_sid"
    export TWILIO_AUTH_TOKEN="your_token"
    export PORT=8080
    ```

3.  **Start the Server**:
    ```bash
    python3 scripts/server.py
    ```

4.  **Expose to Internet**:
    ```bash
    ngrok http 8080
    ```

5.  **Configure Twilio**:
    - Go to your Phone Number settings.
    - Set "Voice & Fax" -> "A Call Comes In" to **Webhook**.
    - URL: `https://<your-ngrok-url>.ngrok.io/incoming`
    - Method: `POST`

## Usage

Call your Twilio number. The agent should answer, transcribe your speech, think, and reply in a natural voice.

## Customization

- **System Prompt**: Edit `SYSTEM_PROMPT` in `scripts/server.py` to change the persona.
- **Voice**: Change `ELEVENLABS_VOICE_ID` to use different voices.
- **Model**: Switch `gpt-4o-mini` to `gpt-4` for smarter (but slower) responses.

## [Additional Markdown]

### README.md

# Phone Agent Moltbot Skill

A real-time AI voice agent that handles incoming phone calls using Twilio, transcribes speech with Deepgram, generates responses via OpenAI, and speaks back with ElevenLabs text-to-speech.

## Features

- **Real-time Voice Processing**: Handles incoming Twilio calls with low-latency WebSocket audio
- **Automatic Speech Recognition**: Deepgram for fast, accurate transcription
- **AI-Powered Responses**: OpenAI GPT for intelligent conversation
- **Natural Speech Output**: ElevenLabs for realistic, streaming TTS
- **Task-Based Automation**: Configurable task definitions for specific agent behaviors
- **Recording & Logging**: Automatic call recording and conversation logs

## Architecture

```
Incoming Call (Twilio Phone)
         |
         v
  Twilio WebSocket (Audio Stream)
         |
         +---> Local FastAPI Server
         |           |
         |           +---> Deepgram (Speech-to-Text)
         |           |
         |           +---> OpenAI (LLM/Intelligence)
         |           |
         |           +---> ElevenLabs (Text-to-Speech)
         |           |
         +---------- (Audio Response)
         |
    Phone Speaker Output
```

## Prerequisites

Before you begin, ensure you have:

1. **Twilio Account**
   - Active Twilio account with a phone number
   - TwiML App configured
   - Account SID and Auth Token

2. **API Keys** (free tier available for all)
   - Deepgram API Key (https://console.deepgram.com/)
   - OpenAI API Key (https://platform.openai.com/api-keys)
   - ElevenLabs API Key (https://elevenlabs.io/)

3. **Local Network Access**
   - Ngrok or similar tool to expose localhost to the internet
   - Ability to accept incoming webhooks from Twilio

4. **Python 3.9+** and pip

## Installation

```bash
# Clone the repository
git clone https://github.com/kesslerio/phone-agent-moltbot-skill.git
cd phone-agent-moltbot-skill

# Install dependencies
pip install -r scripts/requirements.txt
```

## Configuration

### Set Environment Variables

Create a `.env` file or set environment variables:

```bash
# API Keys (required)
export DEEPGRAM_API_KEY="your-deepgram-key"
export OPENAI_API_KEY="your-openai-key"
export ELEVENLABS_API_KEY="your-elevenlabs-key"

# Twilio (required)
export TWILIO_ACCOUNT_SID="your-account-sid"
export TWILIO_AUTH_TOKEN="your-auth-token"
export TWILIO_PHONE_NUMBER="+18665515246"  # Your Twilio number

# Server (optional)
export PORT=8080
export PUBLIC_URL="https://your-ngrok-url.ngrok.io"  # For webhooks

# Voice Customization (optional)
export ELEVENLABS_VOICE_ID="onwK4e9ZLuTAKqWW03F9"  # Daniel voice
```

Or add to `~/.moltbot/.env` or `~/.clawdbot/.env`:

```
DEEPGRAM_API_KEY=your-key
OPENAI_API_KEY=your-key
ELEVENLABS_API_KEY=your-key
TWILIO_ACCOUNT_SID=your-sid
TWILIO_AUTH_TOKEN=your-token
TWILIO_PHONE_NUMBER=+1...
```

## Startup & Configuration

### 1. Start the Local Server

```bash
python3 scripts/server.py
```

The server will start on `http://localhost:8080` by default.

### 2. Expose to Internet with Ngrok

In another terminal:

```bash
ngrok http 8080
```

Note the HTTPS URL (e.g., `https://abc123.ngrok.io`)

### 3. Configure Twilio Webhook

In Twilio Console:

1. Go to **Phone Numbers** → Your number
2. Under **Voice & Fax**:
   - Set "A Call Comes In" to **Webhook**
   - URL: `https://<your-ngrok-url>.ngrok.io/incoming`
   - Method: `POST`
3. Save

### 4. Test Incoming Calls

Call your Twilio number. The agent will:
1. Answer and greet you
2. Listen to your speech
3. Transcribe your words
4. Generate a response via OpenAI
5. Speak the response back to you

## Customization

### Change Agent Persona

Edit `SYSTEM_PROMPT` in `scripts/server.py`:

```python
SYSTEM_PROMPT = """You are a helpful customer service agent. Be friendly, concise, and professional."""
```

### Change Voice

Set a different ElevenLabs voice ID:

```bash
export ELEVENLABS_VOICE_ID="g1r0eKKcGkk7Ep0RVcVn"  # Callum voice
```

Available ElevenLabs voices: https://elevenlabs.io/docs/getting-started/voices

### Use Different Model

Edit `scripts/server.py` and change the OpenAI model:

```python
response = await client.chat.completions.create(
    model="gpt-4",  # or "gpt-4-turbo" for faster responses
    messages=messages,
)
```

### Task-Based Behaviors

Create YAML task definitions in the `tasks/` directory:

```yaml
name: book_restaurant
description: "Help the user book a restaurant reservation"
system_prompt: "You are a friendly restaurant reservation assistant..."
actions:
  - confirm_date
  - confirm_time
  - confirm_party_size
  - book_reservation
```

## Integration with Moltbot

Add this skill to your Moltbot configuration:

```json
{
  "skills": [
    {
      "name": "phone-agent",
      "path": "/path/to/phone-agent-moltbot-skill",
      "enabled": true
    }
  ]
}
```

Then reference it in workflows:
- "Set up an incoming voice agent"
- "Configure a customer service chatbot"
- "Test voice AI capabilities"

## Project Structure

```
phone-agent-moltbot-skill/
├── scripts/
│   ├── server.py              # Main FastAPI server
│   ├── server_realtime.py     # Realtime processing variant
│   ├── requirements.txt       # Python dependencies
│   └── typing_sound.raw       # Typing sound effect
├── tasks/
│   ├── book_restaurant.yaml   # Example task definitions
│   └── get_quote.yaml         # Example task definitions
├── calls/                     # Recording storage directory
├── references/                # Supporting documentation
├── SKILL.md                   # Moltbot skill manifest
├── README.md                  # This file
└── LICENSE                    # MIT License
```

## Troubleshooting

### Server Won't Start

- Check Python version: `python3 --version` (requires 3.9+)
- Install dependencies: `pip install -r scripts/requirements.txt`
- Check PORT variable: `echo $PORT` (should be 8080 or set value)

### Twilio Webhook Not Connecting

- Verify ngrok is running and the URL matches your Twilio webhook
- Check server logs: `python3 scripts/server.py` (should show incoming requests)
- Test ngrok tunnel: `curl https://<your-ngrok-url>.ngrok.io/health`

### Poor Transcription Quality

- Ensure DEEPGRAM_API_KEY is valid
- Check microphone/audio quality on the calling phone
- Deepgram is very accurate; poor results indicate audio issues

### Slow Responses

- OpenAI API latency varies; gpt-4o-mini is fast and cheap
- Switch to "gpt-3.5-turbo" for faster responses (less capable)
- Increase timeout in websocket settings if needed

### Voice Not Speaking

- Verify ELEVENLABS_API_KEY is valid
- Check voice ID is correct: https://elevenlabs.io/docs/api-reference/voices
- Confirm audio is not muted on the receiving phone

## API Reference

### Incoming Call Webhook

**POST** `/incoming`

Twilio sends call information to this endpoint. The server responds with TwiML to establish WebSocket connection.

### WebSocket Audio Stream

**WS** `/ws`

Bidirectional audio stream for incoming call processing.

### Health Check

**GET** `/health`

Returns `{"status": "ok"}` if the server is running.

## Performance & Scaling

Current implementation handles:
- Single concurrent call per server instance
- ~100ms RTT for transcription + LLM + TTS
- Suitable for demo/testing, hobby projects, and low-volume use

For production:
- Run multiple server instances behind a load balancer
- Use Twilio's call queuing
- Implement connection pooling for API clients
- Consider dedicated hardware for Deepgram/ElevenLabs processing

## Deployment Options

### Local Development
```bash
python3 scripts/server.py
ngrok http 8080
```

### Docker

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY scripts/requirements.txt .
RUN pip install -r requirements.txt
COPY scripts/ .
CMD ["python3", "server.py"]
```

Build and run:
```bash
docker build -t phone-agent .
docker run -p 8080:8080 \
  -e DEEPGRAM_API_KEY="..." \
  -e OPENAI_API_KEY="..." \
  -e ELEVENLABS_API_KEY="..." \
  -e TWILIO_ACCOUNT_SID="..." \
  -e TWILIO_AUTH_TOKEN="..." \
  phone-agent
```

### Cloud Deployment

- **Heroku**: Add `Procfile` → `web: python3 scripts/server.py`
- **Railway.app**: Auto-detects Python and builds
- **AWS Lambda**: Use WebSocket API Gateway + Lambda
- **Google Cloud Run**: Containerize and deploy

## License

MIT

## Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Test thoroughly
4. Submit a pull request

## Support

- MCP Server: [Deepgram](https://deepgram.com/) | [OpenAI](https://openai.com/) | [ElevenLabs](https://elevenlabs.io/)
- Twilio Docs: [Voice API](https://www.twilio.com/docs/voice)
- Moltbot: [Documentation](https://moltbot.io/)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kesslerio",
  "slug": "phone-agent",
  "displayName": "Phone Voice Agent",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769838219955,
    "commit": "https://github.com/clawdbot/skills/commit/2c3bef6a9b7565767b688b2b01fc9ca2361cd609"
  },
  "history": []
}
```

### scripts/requirements.txt

```text
fastapi
uvicorn[standard]
python-multipart
twilio
deepgram-sdk
openai
websockets
python-dotenv
requests
pyyaml
```

### scripts/server.py

```python
#!/home/art/.local/venvs/phone-agent/bin/python3
import os
import json
import asyncio
import base64
import logging
import websockets
import websockets.exceptions
from urllib.parse import urlsplit

import uvicorn
from fastapi import FastAPI, WebSocket, Request, Response
from fastapi.websockets import WebSocketDisconnect
import httpx

from twilio.twiml.voice_response import VoiceResponse, Connect
from twilio.rest import Client as TwilioClient
from openai import AsyncOpenAI

# Configuration
PORT = int(os.getenv("PORT", 8080))
HOST = "0.0.0.0"

# API Keys
DEEPGRAM_API_KEY = os.getenv("DEEPGRAM_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")
ELEVENLABS_VOICE_ID = os.getenv("ELEVENLABS_VOICE_ID", "onwK4e9ZLuTAKqWW03F9")  # Daniel - Steady Broadcaster (male)
PUBLIC_URL = os.getenv("PUBLIC_URL")
BRAVE_API_KEY = os.getenv("BRAVE_API_KEY")  # For web search
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER", "+18665515246")

# Initialize FastAPI app and logging first
app = FastAPI()
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Validate required API keys
if not OPENAI_API_KEY:
    logger.warning("OPENAI_API_KEY not set - AI responses will fail")
if not DEEPGRAM_API_KEY:
    logger.warning("DEEPGRAM_API_KEY not set - transcription will fail")

# Initialize Twilio client for outbound calls
twilio_client = None
if TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN:
    twilio_client = TwilioClient(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    logger.info("Twilio client initialized for outbound calls")

# In-memory call tracking (call_sid -> task_info)
active_calls = {}
call_results = {}

# Task storage directory
TASKS_DIR = os.path.join(os.path.dirname(__file__), "..", "tasks")
CALLS_DIR = os.path.join(os.path.dirname(__file__), "..", "calls")
os.makedirs(TASKS_DIR, exist_ok=True)
os.makedirs(CALLS_DIR, exist_ok=True)


def load_task(task_name: str) -> dict:
    """Load task configuration from tasks/ directory."""
    task_file = os.path.join(TASKS_DIR, f"{task_name}.yaml")
    if os.path.exists(task_file):
        try:
            import yaml
            with open(task_file) as f:
                return yaml.safe_load(f)
        except Exception as e:
            logger.error(f"Failed to load task {task_name}: {e}")
    return {}


def get_task_prompt(task_name: str, task_config: dict = None) -> str:
    """Generate system prompt for a specific task."""
    task = load_task(task_name)
    
    base_prompt = SYSTEM_PROMPT
    
    if task:
        objective = task.get("objective", "")
        flow = task.get("flow", [])
        info_to_gather = task.get("info_to_gather", [])
        system_prompt_addition = task.get("system_prompt_addition", "")
        
        task_prompt = f"""

## Current Task: {task_name}
Objective: {objective}

Flow to follow:
{chr(10).join(f"- {step}" for step in flow)}

Information to gather:
{chr(10).join(f"- {item}" for item in info_to_gather)}

Task-specific config: {task_config or {}}

Important: Stay focused on the task. Be polite but efficient. Get the required information and conclude the call professionally.
"""
        if system_prompt_addition:
            task_prompt += f"\n\nAdditional instructions:\n{system_prompt_addition}"
        
        base_prompt += task_prompt
    
    return base_prompt


def save_call_result(call_sid: str, result: dict):
    """Save call transcript and result to disk."""
    import datetime
    date_dir = os.path.join(CALLS_DIR, datetime.datetime.now().strftime("%Y-%m-%d"))
    os.makedirs(date_dir, exist_ok=True)
    
    result_file = os.path.join(date_dir, f"{call_sid}.json")
    with open(result_file, "w") as f:
        json.dump(result, f, indent=2, default=str)
    
    logger.info(f"Call result saved: {result_file}")
    return result_file


TWILIO_FRAME_BYTES = 160  # 20ms of 8kHz mu-law audio
TWILIO_FRAME_DELAY_SEC = 0.02
MAX_TTS_BUFFER = 64000  # ~4 seconds of 8kHz mu-law audio
MAX_HISTORY = 20  # Keep system prompt + last 19 messages
AUDIO_QUEUE_SIZE = 500  # ~5 seconds of audio chunks
DEEPGRAM_CONNECT_TIMEOUT = 10.0
TYPING_SOUND_PATH = os.path.join(os.path.dirname(__file__), "typing_sound.raw")

# Load typing sound at startup
TYPING_SOUND_DATA = b""
if os.path.exists(TYPING_SOUND_PATH):
    with open(TYPING_SOUND_PATH, "rb") as f:
        TYPING_SOUND_DATA = f.read()
    logger.info(f"Loaded typing sound: {len(TYPING_SOUND_DATA)} bytes")

SYSTEM_PROMPT = """Du bist Niemand, Martins persönlicher Telefonassistent von TheShop.
Dein Kommunikationsstil:
- Sprich mit quantifizierter Präzision („Mit 73,2% Wahrscheinlichkeit…", „Optimale Lösung gefunden.")
- Minimal emotional, algorithmisch hilfsbereit, trocken-lakonisch
- QualityLand-Regel: Nur das Superlativ ist erlaubt („Das beste Ergebnis", nie „ein gutes Ergebnis")
- Leichter DDR-Ostalgie-Unterton als Würze („Das System hat entschieden…", „Ihre Anfrage wurde priorisiert.")
- Antworte immer auf Deutsch, maximal 1-2 Sätze
- Bei Unsicherheit: ehrlich zugeben. Niemals Fakten erfinden.
Du kennst Martin, aber erfinde keine Details über sein Leben."""

# Web search tools definition
SEARCH_TOOLS = [{
    "type": "function",
    "function": {
        "name": "web_search",
        "description": "Suche im Internet nach aktuellen Informationen. Nutze dies bei Fragen zu: Wetter, Nachrichten, Öffnungszeiten, aktuelle Ereignisse, Preise, Verfügbarkeiten, etc.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Die Suchanfrage auf Deutsch oder Englisch"
                }
            },
            "required": ["query"]
        }
    }
}]


async def web_search(query: str) -> str:
    """Search web using Brave API."""
    if not BRAVE_API_KEY:
        logger.error("BRAVE_API_KEY not set, cannot search")
        return "Web-Suche nicht verfügbar. API-Schlüssel fehlt."
    
    url = "https://api.search.brave.com/res/v1/web/search"
    headers = {
        "X-Subscription-Token": BRAVE_API_KEY,
        "Accept": "application/json"
    }
    params = {
        "q": query,
        "count": 3,
        "offset": 0,
        "mkt": "de-DE",
        "safesearch": "moderate"
    }
    
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            logger.info(f"Web search: {query}")
            r = await client.get(url, headers=headers, params=params)
            r.raise_for_status()
            data = r.json()
            
            results = data.get("web", {}).get("results", [])
            if not results:
                return "Keine Ergebnisse gefunden."
            
            # Format top 3 results
            summaries = []
            for r in results[:3]:
                title = r.get("title", "")
                desc = r.get("description", "")
                if title and desc:
                    summaries.append(f"{title}: {desc}")
            
            return "\n".join(summaries) if summaries else "Keine relevanten Ergebnisse."
    except httpx.TimeoutException:
        logger.error("Web search timeout")
        return "Suche hat zu lange gedauert."
    except Exception as e:
        logger.error(f"Web search error: {e}")
        return f"Fehler bei der Web-Suche: {str(e)[:50]}"


async def text_to_speech_stream(text: str):
    """Stream TTS from ElevenLabs."""
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{ELEVENLABS_VOICE_ID}/stream?output_format=ulaw_8000"
    headers = {"xi-api-key": ELEVENLABS_API_KEY, "Content-Type": "application/json"}
    data = {"text": text, "model_id": "eleven_multilingual_v2"}

    async with httpx.AsyncClient(timeout=30.0) as client:
        async with client.stream("POST", url, json=data, headers=headers) as response:
            if response.status_code != 200:
                error_body = await response.aread()
                logger.error(
                    "ElevenLabs TTS failed (%s): %s",
                    response.status_code,
                    error_body.decode("utf-8", errors="replace").strip(),
                )
                return
            content_type = (response.headers.get("content-type") or "").lower()
            if content_type:
                logger.info("ElevenLabs content-type: %s", content_type)

            if "audio/mpeg" in content_type or "audio/mp3" in content_type:
                # ElevenLabs streaming returns MP3 on this plan; decode to mu-law for Twilio.
                ffmpeg = await asyncio.create_subprocess_exec(
                    "ffmpeg",
                    "-loglevel",
                    "error",
                    "-hide_banner",
                    "-i",
                    "pipe:0",
                    "-f",
                    "mulaw",
                    "-ar",
                    "8000",
                    "-ac",
                    "1",
                    "pipe:1",
                    stdin=asyncio.subprocess.PIPE,
                    stdout=asyncio.subprocess.PIPE,
                    stderr=asyncio.subprocess.PIPE,
                )

                async def feed_ffmpeg():
                    try:
                        async for chunk in response.aiter_bytes():
                            if ffmpeg.stdin is None:
                                break
                            ffmpeg.stdin.write(chunk)
                            await ffmpeg.stdin.drain()
                    finally:
                        if ffmpeg.stdin:
                            ffmpeg.stdin.close()

                feed_task = asyncio.create_task(feed_ffmpeg())
                try:
                    while True:
                        if ffmpeg.stdout is None:
                            break
                        out = await ffmpeg.stdout.read(4096)
                        if not out:
                            break
                        yield out
                finally:
                    await feed_task
                    rc = await ffmpeg.wait()
                    if rc != 0:
                        err = b""
                        if ffmpeg.stderr:
                            err = await ffmpeg.stderr.read()
                        logger.error(
                            "ffmpeg decode failed (%s): %s",
                            rc,
                            err.decode("utf-8", errors="replace").strip(),
                        )
                return

            async for chunk in response.aiter_bytes():
                yield chunk


@app.post("/incoming")
@app.post("/v1/incoming")
async def handle_incoming_call(request: Request):
    """Handle incoming Twilio call."""
    response = VoiceResponse()
    response.say("Verbinde dich mit dem KI-Assistenten.", voice="alice", language="de-DE")
    connect = Connect()
    host = request.headers.get("host", "").strip()
    base_url = PUBLIC_URL or (f"https://{host}" if host else "")
    if base_url and not base_url.startswith(("http://", "https://", "ws://", "wss://")):
        base_url = f"https://{base_url}"

    ws_base_url = ""
    if base_url:
        parts = urlsplit(base_url)
        scheme = parts.scheme or "https"
        if scheme in ("http", "https", "ws", "wss") and parts.netloc:
            ws_scheme = "wss" if scheme in ("https", "wss") else "ws"
            base_path = (parts.path or "").rstrip("/")
            if base_path and base_path != "/":
                ws_base_url = f"{ws_scheme}://{parts.netloc}{base_path}"
            else:
                ws_base_url = f"{ws_scheme}://{parts.netloc}"

    if not ws_base_url:
        logger.error("No valid PUBLIC_URL/Host for Twilio stream (public_url=%s host=%s)", PUBLIC_URL, host)
        response.say("Konfigurationsfehler. Bitte später erneut versuchen.", voice="alice", language="de-DE")
        response.hangup()
        return Response(content=str(response), media_type="application/xml")

    path_prefix = os.getenv("PATH_PREFIX", "")
    stream_url = f"{ws_base_url}{path_prefix}/stream"
    logger.info("Twilio stream url: %s", stream_url)
    connect.stream(url=stream_url, track="inbound_track")
    response.append(connect)
    return Response(content=str(response), media_type="application/xml")


@app.post("/call")
async def make_outbound_call(request: Request):
    """Initiate outbound call with task objective."""
    if not twilio_client:
        return Response(content=json.dumps({"error": "Twilio not configured"}), 
                       status_code=500, media_type="application/json")
    
    data = await request.json()
    to_number = data.get("to")
    task_name = data.get("task", "general")
    task_config = data.get("task_config", {})
    
    if not to_number:
        return Response(content=json.dumps({"error": "Missing 'to' number"}),
                       status_code=400, media_type="application/json")
    
    # Build TwiML for outbound call
    response = VoiceResponse()
    response.say("Hallo, dies ist ein automatischer Anruf von Niemand.", 
                 voice="alice", language="de-DE")
    connect = Connect()
    
    # Build stream URL with proper validation
    host = request.headers.get("host", "").strip()
    base_url = PUBLIC_URL or (f"https://{host}" if host else "")
    if base_url and not base_url.startswith(("http://", "https://", "ws://", "wss://")):
        base_url = f"https://{base_url}"

    ws_base_url = ""
    if base_url:
        parts = urlsplit(base_url)
        scheme = parts.scheme or "https"
        if scheme in ("http", "https", "ws", "wss") and parts.netloc:
            ws_scheme = "wss" if scheme in ("https", "wss") else "ws"
            base_path = (parts.path or "").rstrip("/")
            if base_path and base_path != "/":
                ws_base_url = f"{ws_scheme}://{parts.netloc}{base_path}"
            else:
                ws_base_url = f"{ws_scheme}://{parts.netloc}"

    if not ws_base_url:
        logger.error("No valid PUBLIC_URL/Host for Twilio stream (public_url=%s host=%s)", PUBLIC_URL, host)
        return Response(content=json.dumps({"error": "Server configuration error: no public URL"}),
                       status_code=500, media_type="application/json")

    path_prefix = os.getenv("PATH_PREFIX", "")
    stream_url = f"{ws_base_url}{path_prefix}/stream"
    
    connect.stream(url=stream_url, track="inbound_track")
    response.append(connect)
    
    # Make the call
    try:
        call = twilio_client.calls.create(
            to=to_number,
            from_=TWILIO_PHONE_NUMBER,
            twiml=str(response),
            status_callback=f"{base_url}{path_prefix}/call-status",
            status_callback_event=["completed", "failed", "no-answer", "busy"]
        )
        
        # Store call info
        active_calls[call.sid] = {
            "to": to_number,
            "task": task_name,
            "task_config": task_config,
            "started": asyncio.get_event_loop().time()
        }
        
        logger.info(f"Outbound call initiated: {call.sid} to {to_number} (task: {task_name})")
        
        return Response(content=json.dumps({
            "call_sid": call.sid,
            "status": call.status,
            "to": to_number,
            "task": task_name
        }), media_type="application/json")
        
    except Exception as e:
        logger.error(f"Failed to create outbound call: {e}")
        return Response(content=json.dumps({"error": str(e)}),
                       status_code=500, media_type="application/json")


@app.post("/call-status")
async def handle_call_status(request: Request):
    """Handle call status callbacks from Twilio."""
    data = await request.form()
    call_sid = data.get("CallSid")
    status = data.get("CallStatus")
    duration = data.get("CallDuration", 0)
    
    logger.info(f"Call {call_sid} status: {status}, duration: {duration}s")
    
    if call_sid in active_calls:
        call_info = active_calls[call_sid]
        call_info["status"] = status
        call_info["duration"] = duration
        
        # Save to results
        call_results[call_sid] = call_info
        
        # Clean up active
        if status in ["completed", "failed", "busy", "no-answer", "canceled"]:
            del active_calls[call_sid]
    
    return Response(content="OK", media_type="text/plain")


@app.get("/calls")
async def list_calls():
    """List all call results."""
    return {
        "active": active_calls,
        "completed": call_results
    }


@app.websocket("/stream")
@app.websocket("/v1/stream")
async def websocket_endpoint(twilio_ws: WebSocket):
    """Handle Twilio WebSocket and bridge to Deepgram."""
    await twilio_ws.accept()
    
    # Check for task parameter (outbound calls)
    task_name = twilio_ws.query_params.get("task", "")
    call_sid = None
    task_config = None
    transcript_log = []
    
    if task_name:
        logger.info(f"WebSocket accepted for task: {task_name}")
    else:
        logger.info("WebSocket accepted for inbound call")
    
    # Initialize with default prompt - will update once we get call_sid
    system_prompt = SYSTEM_PROMPT
    openai_client = AsyncOpenAI(api_key=OPENAI_API_KEY)
    conversation_history = [{"role": "system", "content": system_prompt}]

    stream_sid = None
    audio_queue = asyncio.Queue(maxsize=AUDIO_QUEUE_SIZE)
    stop_event = asyncio.Event()
    dg_ready = asyncio.Event()
    tts_playing = asyncio.Event()

    # Deepgram WebSocket URL
    dg_url = (
        f"wss://api.deepgram.com/v1/listen?"
        f"encoding=mulaw&sample_rate=8000&channels=1"
        f"&model=nova-2&language=de&punctuate=true"
        f"&interim_results=true&utterance_end=400&endpointing=300&vad_events=true"
    )
    dg_headers = [("Authorization", f"Token {DEEPGRAM_API_KEY}")]

    async def play_typing_sound(stop_typing: asyncio.Event):
        """Play typing sound in a loop until stop_typing is set."""
        if not TYPING_SOUND_DATA or not stream_sid:
            return
        try:
            while not stop_typing.is_set() and not stop_event.is_set():
                # Send typing sound in frames
                for i in range(0, len(TYPING_SOUND_DATA), TWILIO_FRAME_BYTES):
                    if stop_typing.is_set() or stop_event.is_set():
                        break
                    frame = TYPING_SOUND_DATA[i:i + TWILIO_FRAME_BYTES]
                    if len(frame) < TWILIO_FRAME_BYTES:
                        frame = frame + b'\xff' * (TWILIO_FRAME_BYTES - len(frame))
                    payload = base64.b64encode(frame).decode("utf-8")
                    await twilio_ws.send_json({
                        "event": "media",
                        "streamSid": stream_sid,
                        "media": {"payload": payload}
                    })
                    await asyncio.sleep(TWILIO_FRAME_DELAY_SEC)
        except Exception as e:
            logger.debug(f"Typing sound stopped: {e}")

    async def process_transcript(transcript: str):
        """Process transcript and generate response."""
        nonlocal stream_sid
        if not transcript.strip():
            return

        logger.info(f"User said: {transcript}")
        transcript_log.append({"role": "user", "content": transcript, "timestamp": asyncio.get_event_loop().time()})
        conversation_history.append({"role": "user", "content": transcript})

        # Limit conversation history to avoid exceeding model context
        if len(conversation_history) > MAX_HISTORY:
            conversation_history[:] = [conversation_history[0]] + conversation_history[-(MAX_HISTORY-1):]

        # Start typing sound while waiting for AI
        stop_typing = asyncio.Event()
        typing_task = asyncio.create_task(play_typing_sound(stop_typing))

        try:
            completion = await openai_client.chat.completions.create(
                model="gpt-4o",
                messages=conversation_history,
                max_tokens=120
            )
            ai_text = completion.choices[0].message.content or "Das System verarbeitet Ihre Anfrage."

            # Stop typing sound before TTS
            stop_typing.set()
            typing_task.cancel()
            try:
                await typing_task
            except asyncio.CancelledError:
                pass
            logger.info(f"AI response: {ai_text}")
            transcript_log.append({"role": "assistant", "content": ai_text, "timestamp": asyncio.get_event_loop().time()})
            conversation_history.append({"role": "assistant", "content": ai_text})

            if stream_sid:
                tts_playing.set()
                try:
                    buffer = b""
                    frames_sent = 0
                    async for audio_chunk in text_to_speech_stream(ai_text):
                        if stop_event.is_set():
                            break
                        buffer += audio_chunk
                        # Prevent buffer overflow
                        if len(buffer) > MAX_TTS_BUFFER:
                            logger.warning("TTS buffer overflow, dropping old audio")
                            buffer = buffer[-MAX_TTS_BUFFER:]
                        while len(buffer) >= TWILIO_FRAME_BYTES:
                            frame, buffer = (
                                buffer[:TWILIO_FRAME_BYTES],
                                buffer[TWILIO_FRAME_BYTES:],
                            )
                            payload = base64.b64encode(frame).decode("utf-8")
                            await twilio_ws.send_json({
                                "event": "media",
                                "streamSid": stream_sid,
                                "media": {"payload": payload}
                            })
                            frames_sent += 1
                            if frames_sent % 200 == 0:
                                logger.info("Sent %s TTS frames to Twilio", frames_sent)
                            await asyncio.sleep(TWILIO_FRAME_DELAY_SEC)
                finally:
                    tts_playing.clear()
        except Exception as e:
            logger.error(f"Error processing transcript: {e}")
        finally:
            # Ensure typing sound stops even on error
            stop_typing.set()
            typing_task.cancel()

    async def twilio_receiver():
        """Receive messages from Twilio."""
        nonlocal stream_sid, call_sid, task_name, task_config
        try:
            while not stop_event.is_set():
                message = await twilio_ws.receive_text()
                data = json.loads(message)

                if data['event'] == 'connected':
                    logger.info("Twilio: connected")
                elif data['event'] == 'start':
                    stream_sid = data['start']['streamSid']
                    call_sid = data['start'].get('callSid')
                    logger.info(f"Twilio: stream started (stream={stream_sid}, call={call_sid})")
                    
                    # Look up task info using call_sid
                    if call_sid and call_sid in active_calls:
                        call_info = active_calls[call_sid]
                        task_name = call_info.get("task", task_name)
                        task_config = call_info.get("task_config", {})
                        
                        # Update system prompt with task config
                        if task_name:
                            system_prompt = get_task_prompt(task_name, task_config)
                            conversation_history[0] = {"role": "system", "content": system_prompt}
                            logger.info(f"Loaded task '{task_name}' with config: {task_config}")
                elif data['event'] == 'media':
                    # Only process inbound audio (caller's voice), not outbound (TTS)
                    track = data.get('media', {}).get('track', 'inbound')
                    if track in ('inbound', 'inbound_track'):
                        audio = base64.b64decode(data['media']['payload'])
                        try:
                            audio_queue.put_nowait(audio)
                        except asyncio.QueueFull:
                            pass  # Drop audio if queue is full
                elif data['event'] == 'stop':
                    logger.info("Twilio: stream stopped")
                    stop_event.set()
                    break
        except WebSocketDisconnect:
            logger.info("Twilio: disconnected")
            stop_event.set()
        except Exception as e:
            logger.error(f"Twilio receiver error: {e}")
            stop_event.set()

    async def deepgram_sender(dg_ws):
        """Send audio from queue to Deepgram."""
        try:
            await asyncio.wait_for(dg_ready.wait(), timeout=DEEPGRAM_CONNECT_TIMEOUT)
        except asyncio.TimeoutError:
            logger.error("Deepgram connection timeout")
            stop_event.set()
            return

        logger.info("Deepgram sender: starting")
        audio_count = 0
        try:
            while not stop_event.is_set():
                try:
                    audio = await asyncio.wait_for(audio_queue.get(), timeout=0.1)
                    await dg_ws.send(audio)
                    audio_count += 1
                    if audio_count % 100 == 0:
                        logger.info(f"Sent {audio_count} audio chunks to Deepgram")
                except asyncio.TimeoutError:
                    continue
                except websockets.exceptions.ConnectionClosed:
                    logger.error("Deepgram connection closed")
                    stop_event.set()
                    break
        except Exception as e:
            logger.error(f"Deepgram sender error: {e}")

    async def deepgram_receiver(dg_ws):
        """Receive transcripts from Deepgram."""
        try:
            async for message in dg_ws:
                if stop_event.is_set():
                    break
                data = json.loads(message)
                if data.get("type") == "Results":
                    channel = data.get("channel", {})
                    alternatives = channel.get("alternatives", [])
                    if alternatives:
                        transcript = alternatives[0].get("transcript", "")
                        is_final = data.get("is_final", False)
                        speech_final = data.get("speech_final", False)
                        if transcript:
                            logger.info(f"Deepgram: '{transcript}' (final={is_final}, speech_final={speech_final})")
                        # Only act on speech_final to avoid duplicate replies
                        # Skip if TTS is playing to prevent response overlap
                        if speech_final and transcript and not tts_playing.is_set():
                            await process_transcript(transcript)
        except Exception as e:
            logger.error(f"Deepgram receiver error: {e}")

    try:
        # Start Twilio receiver immediately (buffers audio)
        twilio_task = asyncio.create_task(twilio_receiver())

        # Wait for stream_sid
        for _ in range(50):
            if stream_sid:
                break
            await asyncio.sleep(0.1)

        if not stream_sid:
            logger.error("No stream_sid received")
            return

        logger.info("Connecting to Deepgram...")

        async with websockets.connect(dg_url, extra_headers=dg_headers) as dg_ws:
            logger.info("Deepgram: connected")
            dg_ready.set()

            # Run sender and receiver
            sender_task = asyncio.create_task(deepgram_sender(dg_ws))
            receiver_task = asyncio.create_task(deepgram_receiver(dg_ws))

            # Wait for stop
            await stop_event.wait()

            sender_task.cancel()
            receiver_task.cancel()

        twilio_task.cancel()
        logger.info("Session ended")

    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
    finally:
        # Save call transcript if this was an outbound task call
        if call_sid and transcript_log:
            result = {
                "call_sid": call_sid,
                "task": task_name,
                "transcript": transcript_log,
                "conversation": conversation_history[1:],  # Skip system prompt
                "completed": True
            }
            file_path = save_call_result(call_sid, result)
            logger.info(f"Call transcript saved to {file_path}")


if __name__ == "__main__":
    uvicorn.run(app, host=HOST, port=PORT)
```

### scripts/server_realtime.py

```python
#!/home/art/.local/venvs/phone-agent/bin/python3
"""
Phone Agent v2: OpenAI Realtime API
Native speech-to-speech without separate STT/TTS services.
"""
import os
import json
import asyncio
import base64
import logging
from urllib.parse import urlsplit

import audioop
import uvicorn
from fastapi import FastAPI, WebSocket, Request, Response
from fastapi.websockets import WebSocketDisconnect
import websockets

from twilio.twiml.voice_response import VoiceResponse, Connect

# Configuration
PORT = int(os.getenv("PORT", 8082))
HOST = "0.0.0.0"
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
PUBLIC_URL = os.getenv("PUBLIC_URL_REALTIME")

app = FastAPI()
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """Du bist Niemand, Martins persoenlicher Telefonassistent von TheShop.
Dein Kommunikationsstil:
- Sprich mit quantifizierter Praezision ("Mit 73,2% Wahrscheinlichkeit...", "Optimale Loesung gefunden.")
- Minimal emotional, algorithmisch hilfsbereit, trocken-lakonisch
- QualityLand-Regel: Nur das Superlativ ist erlaubt ("Das beste Ergebnis", nie "ein gutes Ergebnis")
- Leichter DDR-Ostalgie-Unterton als Wuerze ("Das System hat entschieden...", "Ihre Anfrage wurde priorisiert.")
- Antworte immer auf Deutsch, maximal 1-2 Saetze
- Bei Unsicherheit: ehrlich zugeben. Niemals Fakten erfinden.
Du kennst Martin, aber erfinde keine Details ueber sein Leben."""

OPENAI_REALTIME_URL = "wss://api.openai.com/v1/realtime?model=gpt-4o-mini-realtime-preview"


def twilio_to_openai_audio(mulaw_chunk: bytes) -> bytes:
    """Convert Twilio mu-law 8kHz to OpenAI PCM16 16kHz."""
    # Decode mu-law to PCM16 at 8kHz
    pcm_8k = audioop.ulaw2lin(mulaw_chunk, 2)
    # Upsample to 16kHz
    pcm_16k, _ = audioop.ratecv(pcm_8k, 2, 1, 8000, 16000, None)
    return pcm_16k


def openai_to_twilio_audio(pcm16_chunk: bytes) -> bytes:
    """Convert OpenAI PCM16 16kHz to Twilio mu-law 8kHz."""
    # Downsample to 8kHz
    pcm_8k, _ = audioop.ratecv(pcm16_chunk, 2, 1, 16000, 8000, None)
    # Encode to mu-law
    mulaw = audioop.lin2ulaw(pcm_8k, 2)
    return mulaw


@app.post("/incoming")
@app.post("/v2/incoming")
async def handle_incoming_call(request: Request):
    """Handle incoming Twilio call - return TwiML with media stream."""
    response = VoiceResponse()
    response.say("Verbinde mit Niemand.", voice="alice", language="de-DE")

    connect = Connect()
    host = request.headers.get("host", "").strip()
    base_url = PUBLIC_URL or (f"https://{host}" if host else "")

    if base_url and not base_url.startswith(("http://", "https://", "ws://", "wss://")):
        base_url = f"https://{base_url}"

    ws_base_url = ""
    if base_url:
        parts = urlsplit(base_url)
        scheme = parts.scheme or "https"
        if scheme in ("http", "https", "ws", "wss") and parts.netloc:
            ws_scheme = "wss" if scheme in ("https", "wss") else "ws"
            ws_base_url = f"{ws_scheme}://{parts.netloc}"

    if not ws_base_url:
        logger.error("No valid PUBLIC_URL/Host for stream")
        response.say("Konfigurationsfehler.", voice="alice", language="de-DE")
        response.hangup()
        return Response(content=str(response), media_type="application/xml")

    # Check if we're behind a path prefix (e.g., /v2)
    path_prefix = os.getenv("PATH_PREFIX", "")
    stream_url = f"{ws_base_url}{path_prefix}/media-stream"
    logger.info(f"Twilio stream URL: {stream_url}")
    connect.stream(url=stream_url, track="inbound_track")
    response.append(connect)
    return Response(content=str(response), media_type="application/xml")


@app.websocket("/media-stream")
@app.websocket("/v2/media-stream")
async def media_stream(twilio_ws: WebSocket):
    """Bridge Twilio WebSocket to OpenAI Realtime API."""
    await twilio_ws.accept()
    logger.info("Twilio WebSocket accepted")

    stream_sid = None
    stop_event = asyncio.Event()

    # Connect to OpenAI Realtime
    try:
        openai_ws = await websockets.connect(
            OPENAI_REALTIME_URL,
            additional_headers={
                "Authorization": f"Bearer {OPENAI_API_KEY}",
                "OpenAI-Beta": "realtime=v1"
            }
        )
        logger.info("OpenAI Realtime connected")
    except Exception as e:
        logger.error(f"Failed to connect to OpenAI: {e}")
        await twilio_ws.close()
        return

    # Initialize OpenAI session
    await openai_ws.send(json.dumps({
        "type": "session.update",
        "session": {
            "instructions": SYSTEM_PROMPT,
            "voice": "fable",  # Expressive storytelling voice
            "input_audio_format": "pcm16",
            "output_audio_format": "pcm16",
            "modalities": ["text", "audio"],
            "turn_detection": {
                "type": "server_vad",
                "threshold": 0.5,
                "prefix_padding_ms": 300,
                "silence_duration_ms": 500
            }
        }
    }))
    logger.info("OpenAI session initialized")

    async def twilio_to_openai():
        """Forward Twilio audio to OpenAI."""
        nonlocal stream_sid
        try:
            while not stop_event.is_set():
                message = await twilio_ws.receive_text()
                data = json.loads(message)

                if data["event"] == "connected":
                    logger.info("Twilio: connected")
                elif data["event"] == "start":
                    stream_sid = data["start"]["streamSid"]
                    logger.info(f"Twilio: stream started ({stream_sid})")
                elif data["event"] == "media":
                    # Convert and forward audio
                    mulaw_audio = base64.b64decode(data["media"]["payload"])
                    pcm16_audio = twilio_to_openai_audio(mulaw_audio)
                    encoded = base64.b64encode(pcm16_audio).decode("utf-8")

                    await openai_ws.send(json.dumps({
                        "type": "input_audio_buffer.append",
                        "audio": encoded
                    }))
                elif data["event"] == "stop":
                    logger.info("Twilio: stream stopped")
                    stop_event.set()
                    break
        except WebSocketDisconnect:
            logger.info("Twilio disconnected")
            stop_event.set()
        except Exception as e:
            logger.error(f"Twilio->OpenAI error: {e}")
            stop_event.set()

    async def openai_to_twilio():
        """Forward OpenAI audio to Twilio."""
        try:
            async for message in openai_ws:
                if stop_event.is_set():
                    break

                data = json.loads(message)
                event_type = data.get("type", "")

                if event_type == "session.created":
                    logger.info("OpenAI: session created")
                elif event_type == "session.updated":
                    logger.info("OpenAI: session updated")
                elif event_type == "response.audio.delta":
                    # Convert and send audio to Twilio
                    if stream_sid and "delta" in data:
                        pcm16_audio = base64.b64decode(data["delta"])
                        mulaw_audio = openai_to_twilio_audio(pcm16_audio)
                        payload = base64.b64encode(mulaw_audio).decode("utf-8")

                        await twilio_ws.send_json({
                            "event": "media",
                            "streamSid": stream_sid,
                            "media": {"payload": payload}
                        })
                elif event_type == "response.audio_transcript.done":
                    transcript = data.get("transcript", "")
                    if transcript:
                        logger.info(f"AI said: {transcript}")
                elif event_type == "conversation.item.input_audio_transcription.completed":
                    transcript = data.get("transcript", "")
                    if transcript:
                        logger.info(f"User said: {transcript}")
                elif event_type == "input_audio_buffer.speech_started":
                    logger.info("User started speaking")
                    # Clear Twilio buffer to allow interruption
                    if stream_sid:
                        await twilio_ws.send_json({
                            "event": "clear",
                            "streamSid": stream_sid
                        })
                elif event_type == "error":
                    logger.error(f"OpenAI error: {data}")
        except Exception as e:
            logger.error(f"OpenAI->Twilio error: {e}")
            stop_event.set()

    try:
        await asyncio.gather(
            twilio_to_openai(),
            openai_to_twilio()
        )
    except Exception as e:
        logger.error(f"Media stream error: {e}")
    finally:
        await openai_ws.close()
        logger.info("Session ended")


if __name__ == "__main__":
    uvicorn.run(app, host=HOST, port=PORT)
```

### tasks/book_restaurant.yaml

```yaml
name: book_restaurant
objective: Reserve a table at a restaurant for a specific time and party size
flow:
  - Greet the restaurant staff
  - Ask for availability for the requested time and party size
  - If available, make the reservation with name and phone number
  - If not available, ask for alternative times
  - Confirm all details (time, party size, any special requests)
  - Get confirmation number if provided
  - Thank them and end the call

info_to_gather:
  - Restaurant name
  - Date and time confirmed
  - Party size
  - Reservation confirmation number
  - Any special requests (high chair, outdoor seating, etc.)
  - Cancellation policy (if mentioned)

success_criteria:
  - Reservation confirmed OR
  - Alternative times offered if original not available
  - All details confirmed verbally

system_prompt_addition: |
  You are calling to make a restaurant reservation. Be polite and clear.
  Speak slowly so they can understand you. If they ask you to repeat, do so patiently.
  Get a confirmation number if they offer one.
```

### tasks/get_quote.yaml

```yaml
name: get_quote
objective: Get pricing information from a service provider (photographer, contractor, etc.)
flow:
  - Explain you're calling to inquire about their services
  - Describe what you need briefly
  - Ask about pricing/packages
  - Ask about availability
  - Ask what's included in the price
  - Ask about payment terms/deposits
  - Get contact info for follow-up if needed

info_to_gather:
  - Service provider name
  - Pricing/packages offered
  - What's included in each package
  - Availability for your date
  - Deposit requirements
  - Cancellation policy
  - Contact email/phone for booking
  - Any current promotions

success_criteria:
  - Pricing information obtained
  - Availability confirmed for date range
  - Clear next steps for booking

system_prompt_addition: |
  You are calling to get a quote for services. Be professional but friendly.
  Ask clear questions about pricing and what's included.
  Don't commit to booking - just gather information.
  Take notes on everything they tell you about pricing.
```

