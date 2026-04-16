---
name: phone-caller
description: "Make AI-powered outbound phone calls using ElevenLabs voice + GPT brain + Twilio. Supports one-way pre-recorded messages AND live two-way conversations where the AI listens, thinks, and responds in real-time. Use when asked to call someone, leave a voice message, schedule a morning call, have an AI make a reservation or appointment, run a voice campaign, or set up interactive phone conversations. Requires Twilio + ElevenLabs credentials. Triggers on 'call', 'phone', 'voice message', 'reserve', 'book by phone', 'schedule a call', 'call and tell them'."
---

# phone-caller

Make AI-powered outbound calls via Twilio, voiced by ElevenLabs, with optional live GPT-powered conversation.

## Two Modes

**Mode 1: One-way message** — Generate audio with ElevenLabs, upload it, play it on a Twilio call. Simple, fast, no server needed.

**Mode 2: Interactive conversation** — Start `server.py`, call with a webhook URL. The AI listens to responses (Twilio STT), thinks (GPT), and speaks back (ElevenLabs) in real-time. Ends with auto-summary sent via iMessage.

## Required Credentials (env vars)

```bash
ELEVENLABS_API_KEY   # from elevenlabs.io
TWILIO_ACCOUNT_SID   # from console.twilio.com (starts with AC...)
TWILIO_AUTH_TOKEN    # from console.twilio.com
TWILIO_PHONE_NUMBER  # your Twilio number e.g. +12025551234
OPENAI_API_KEY       # for interactive mode brain
```

## Mode 1: One-way Call

```bash
python3 scripts/one_way_call.py \
  --to "+13105551234" \
  --text "Hey! Just calling to say good morning." \
  --voice "tyepWYJJwJM9TTFIg5U7"   # optional, defaults to Clara (Australian female)
```

See `references/voices.md` for curated voice IDs.

## Mode 2: Interactive Conversation

### Step 1 — Start a tunnel (needed so Twilio can reach your server)
```bash
npx localtunnel --port 5050 --subdomain my-caller
# Note the URL: https://my-caller.loca.lt
```

### Step 2 — Start the server
```bash
export CLARA_PUBLIC_URL="https://my-caller.loca.lt"
python3 scripts/server.py
```

### Step 3 — Make the call
```bash
python3 scripts/interactive_call.py \
  --to "+13105551234" \
  --url "https://my-caller.loca.lt" \
  --persona "You are calling a restaurant to book a table for 2 at 8pm tonight." \
  --opening "Hi! I'd like to make a reservation for two people this evening around 8pm. Do you have availability?"
```

When the call ends, a GPT-generated summary is automatically sent via iMessage to `MASTER_PHONE` env var.

## Scheduling a Call

Use macOS cron for timed calls:
```bash
# Add to crontab — this example calls at 8:45 AM
crontab -e
45 8 24 2 * python3 /path/to/scripts/one_way_call.py --to "+1..." --text "Good morning!" >> /tmp/call.log 2>&1
```

## Voice Selection

- Default: **Clara** `tyepWYJJwJM9TTFIg5U7` — Australian female, warm, clear, professional
- See `references/voices.md` for full curated list with IDs and descriptions

## Key Notes

- **Twilio trial accounts**: Can only call verified numbers. Upgrade or verify numbers at console.twilio.com → Verified Caller IDs
- **Audio hosting**: Scripts use tmpfiles.org for one-off calls (60 min TTL). For scheduled calls, server.py serves audio at `/audio/<file>` via the tunnel
- **localtunnel**: Free, no account needed. ngrok requires a free account + authtoken
- **Interactive mode latency**: ~3-5s per turn (ElevenLabs TTS + GPT + audio upload). Normal for phone conversations

## [Additional Markdown]

### references/voices.md

# ElevenLabs Voice Reference

Curated voices for phone calls. All tested with `eleven_turbo_v2_5`.

## Recommended Defaults

| Voice ID | Name | Description | Best For |
|----------|------|-------------|----------|
| `tyepWYJJwJM9TTFIg5U7` | **Clara** | Australian female, warm, professional | Default — works for most calls |
| `U9VgC8Xinl7nnNsyDd3J` | **Rachel** | Australian female, fun, casual | Friendly/personal calls |
| `JBFqnCBsd6RMkjVDRZzb` | **George** | British male, warm storyteller | Formal/professional calls |
| `EXAVITQu4vr4xnSDxMaL` | **Sarah** | American female, mature, confident | Customer service tone |
| `CwhRBWXzGAHq8TQ4Fs17` | **Roger** | American male, laid-back, casual | Relaxed outreach |

## All Premade Voices

| Voice ID | Name | Gender | Accent | Style |
|----------|------|--------|--------|-------|
| `CwhRBWXzGAHq8TQ4Fs17` | Roger | Male | American | Laid-back, casual |
| `EXAVITQu4vr4xnSDxMaL` | Sarah | Female | American | Mature, reassuring |
| `FGY2WhTYpPnrIDTdsKH5` | Laura | Female | American | Enthusiastic, quirky |
| `IKne3meq5aSn9XLyUdCD` | Charlie | Male | Australian | Deep, confident |
| `JBFqnCBsd6RMkjVDRZzb` | George | Male | British | Warm, captivating |
| `N2lVS1w4EtoT3dr4eOWO` | Callum | Male | American | Husky, edgy |
| `SAz9YHcvj6GT2YYXdXww` | River | Neutral | American | Relaxed, informative |
| `TX3LPaxmHKxFdv7VOQHJ` | Liam | Male | American | Energetic, social |
| `Xb7hH8MSUJpSbSDYk0k2` | Alice | Female | British | Clear, engaging |

## Australian Female (Shared Library)

| Voice ID | Name | Description |
|----------|------|-------------|
| `tyepWYJJwJM9TTFIg5U7` | Clara | Professional, warm, trustworthy |
| `U9VgC8Xinl7nnNsyDd3J` | Rachel | Fun, casual, natural |
| `TcrlBgVmqvmPFJi2o2AO` | Kylie | Advertising, upbeat, social |

## Voice Settings Guide

```json
{
  "stability": 0.45,        // Lower = more expressive, Higher = more consistent
  "similarity_boost": 0.8,  // Higher = closer to original voice character
  "style": 0.5              // Higher = more dramatic/expressive delivery
}
```

For phone calls: stability 0.4–0.5, similarity_boost 0.75–0.85, style 0.4–0.6 works well.

## Finding More Voices

```bash
# Search shared library by accent + gender
curl "https://api.elevenlabs.io/v1/shared-voices?accent=british&gender=female&page_size=10" \
  -H "xi-api-key: $ELEVENLABS_API_KEY" | python3 -m json.tool
```

Accent options: `american`, `british`, `australian`, `irish`, `indian`, `french`, `german`, etc.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "omerflo",
  "slug": "phone-caller",
  "displayName": "Phone Caller",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771971835750,
    "commit": "https://github.com/openclaw/skills/commit/c5c3bb25fa8102afa4b05bc0d303f220903e00d8"
  },
  "history": []
}
```

### scripts/interactive_call.py

```python
#!/usr/bin/env python3
"""
interactive_call.py — Launch a live AI phone conversation via Twilio webhook
Usage: python3 interactive_call.py --to "+13105551234" --url "https://abc.loca.lt"
       --persona "You are calling to book a dinner reservation for 2 at 8pm."
       --opening "Hi! I'd like to make a reservation for this evening..."
"""
import os, argparse
from twilio.rest import Client

TWILIO_ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID", "")
TWILIO_AUTH_TOKEN  = os.environ.get("TWILIO_AUTH_TOKEN", "")
TWILIO_FROM        = os.environ.get("TWILIO_PHONE_NUMBER", "")


def main():
    parser = argparse.ArgumentParser(description="Start an interactive AI phone call")
    parser.add_argument("--to",      required=True, help="Phone number to call")
    parser.add_argument("--url",     required=True, help="Public server URL (no trailing slash)")
    parser.add_argument("--persona", default="You are making a friendly, helpful phone call. Be concise and natural.",
                        help="System prompt describing the caller's goal and personality")
    parser.add_argument("--opening", default="Hello! I'm calling to have a quick chat.",
                        help="The caller's opening line")
    args = parser.parse_args()

    url = args.url.rstrip("/")

    import urllib.parse
    params = urllib.parse.urlencode({
        "persona": args.persona,
        "opening": args.opening
    })

    client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    call = client.calls.create(
        from_=TWILIO_FROM,
        to=args.to,
        url=f"{url}/call/start?{params}",
        method="POST",
        status_callback=f"{url}/call/status",
        status_callback_method="POST",
        status_callback_event=["completed", "busy", "no-answer", "failed"]
    )
    print(f"📞  Call initiated → {args.to}")
    print(f"    SID: {call.sid} | Status: {call.status}")


if __name__ == "__main__":
    main()
```

### scripts/one_way_call.py

```python
#!/usr/bin/env python3
"""
one_way_call.py — Generate ElevenLabs audio and play it on a Twilio call.
Usage: python3 one_way_call.py --to "+13105551234" --text "Hello!" [--voice VOICE_ID]
"""
import os, argparse, requests, tempfile
from twilio.rest import Client

ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY", "")
TWILIO_ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID", "")
TWILIO_AUTH_TOKEN  = os.environ.get("TWILIO_AUTH_TOKEN", "")
TWILIO_FROM        = os.environ.get("TWILIO_PHONE_NUMBER", "")
DEFAULT_VOICE      = "tyepWYJJwJM9TTFIg5U7"  # Clara — Australian female


def generate_audio(text: str, voice_id: str) -> bytes:
    r = requests.post(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}",
        headers={"xi-api-key": ELEVENLABS_API_KEY, "Content-Type": "application/json"},
        json={
            "text": text,
            "model_id": "eleven_turbo_v2_5",
            "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.5}
        }
    )
    r.raise_for_status()
    return r.content


def upload_audio(audio_bytes: bytes) -> str:
    """Upload to tmpfiles.org, return direct download URL (60 min TTL)."""
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as f:
        f.write(audio_bytes)
        tmp_path = f.name
    resp = requests.post("https://tmpfiles.org/api/v1/upload", files={"file": open(tmp_path, "rb")})
    resp.raise_for_status()
    url = resp.json()["data"]["url"].replace("tmpfiles.org/", "tmpfiles.org/dl/")
    return url


def make_call(to: str, audio_url: str) -> str:
    client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    call = client.calls.create(
        from_=TWILIO_FROM,
        to=to,
        twiml=f"<Response><Play>{audio_url}</Play></Response>"
    )
    return call.sid


def main():
    parser = argparse.ArgumentParser(description="Make an AI-voiced phone call")
    parser.add_argument("--to",    required=True,         help="Phone number to call e.g. +13105551234")
    parser.add_argument("--text",  required=True,         help="Message to speak")
    parser.add_argument("--voice", default=DEFAULT_VOICE, help="ElevenLabs voice ID")
    parser.add_argument("--file",  default=None,          help="Pre-generated MP3 file (skips TTS)")
    args = parser.parse_args()

    if args.file:
        with open(args.file, "rb") as f:
            audio_bytes = f.read()
    else:
        print(f"🎙️  Generating audio...")
        audio_bytes = generate_audio(args.text, args.voice)

    print(f"📤  Uploading audio...")
    url = upload_audio(audio_bytes)
    print(f"📡  Audio URL: {url}")

    print(f"📞  Calling {args.to}...")
    sid = make_call(args.to, url)
    print(f"✅  Call initiated: {sid}")


if __name__ == "__main__":
    main()
```

### scripts/server.py

```python
#!/usr/bin/env python3
"""
server.py — Interactive AI phone call server (Flask webhook for Twilio)
Handles real-time back-and-forth: Twilio STT → GPT brain → ElevenLabs TTS

Run: python3 server.py
Then start a call via interactive_call.py
"""
import os, uuid, subprocess, tempfile, requests
from openai import OpenAI
from flask import Flask, request, Response, send_file
from twilio.twiml.voice_response import VoiceResponse, Gather

app = Flask(__name__)

# ── Config ───────────────────────────────────────────────────────────────────
ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY", "")
OPENAI_API_KEY     = os.environ.get("OPENAI_API_KEY", "")
PUBLIC_URL         = os.environ.get("CALLER_PUBLIC_URL", "")
MASTER_PHONE       = os.environ.get("MASTER_PHONE", "")
DEFAULT_VOICE      = os.environ.get("CALLER_VOICE_ID", "tyepWYJJwJM9TTFIg5U7")

# In-memory state per call SID
conversations = {}   # call_sid → [{role, content}]
personas      = {}   # call_sid → system_prompt string
audio_files   = {}   # filename → path on disk

PORT = int(os.environ.get("CALLER_PORT", 5050))


# ── Helpers ──────────────────────────────────────────────────────────────────

def tts(text: str, voice_id: str = DEFAULT_VOICE) -> str:
    """Generate audio via ElevenLabs, serve it locally, return URL path."""
    r = requests.post(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}",
        headers={"xi-api-key": ELEVENLABS_API_KEY, "Content-Type": "application/json"},
        json={
            "text": text,
            "model_id": "eleven_turbo_v2_5",
            "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.5}
        }
    )
    r.raise_for_status()
    fname = f"audio_{uuid.uuid4().hex[:8]}.mp3"
    path  = f"/tmp/{fname}"
    with open(path, "wb") as f:
        f.write(r.content)
    audio_files[fname] = path
    print(f"🎙️  TTS: {text[:60]}...")
    return f"{PUBLIC_URL}/audio/{fname}"


def gpt_reply(call_sid: str, user_said: str) -> str:
    """Get the AI caller's next line from GPT."""
    conversations[call_sid].append({"role": "user", "content": user_said})
    client = OpenAI(api_key=OPENAI_API_KEY)
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        max_tokens=120,
        messages=[{"role": "system", "content": personas.get(call_sid, "")}] + conversations[call_sid]
    )
    reply = resp.choices[0].message.content.strip()
    conversations[call_sid].append({"role": "assistant", "content": reply})
    return reply


def send_summary(call_sid: str):
    """Generate call summary and send via iMessage."""
    convo = conversations.get(call_sid, [])
    if not convo:
        return
    transcript = "\n".join(
        f"{'Caller' if m['role']=='assistant' else 'Recipient'}: {m['content']}"
        for m in convo
    )
    client = OpenAI(api_key=OPENAI_API_KEY)
    summary = client.chat.completions.create(
        model="gpt-4o-mini",
        max_tokens=120,
        messages=[
            {"role": "system", "content": "Summarize this phone call in 2-3 sentences. Was the goal achieved? Any key details (time, name, outcome)?"},
            {"role": "user", "content": transcript}
        ]
    ).choices[0].message.content.strip()

    log_path = f"/tmp/call_{call_sid[:8]}.txt"
    with open(log_path, "w") as f:
        f.write(f"SUMMARY\n{summary}\n\nTRANSCRIPT\n{transcript}")
    print(f"📋  Summary: {summary}")

    msg = f"📞 Call summary:\n\n{summary}"
    subprocess.run(["imsg", "send", "--to", MASTER_PHONE, "--text", msg], capture_output=True)


# ── Routes ───────────────────────────────────────────────────────────────────

@app.route("/audio/<filename>")
def serve_audio(filename):
    path = audio_files.get(filename) or f"/tmp/{filename}"
    if os.path.exists(path):
        return send_file(path, mimetype="audio/mpeg")
    return ("Not found", 404)


@app.route("/static-audio/<filename>")
def serve_static_audio(filename):
    """Serve pre-generated audio from the script directory."""
    base = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(base, "..", "assets", filename)
    if os.path.exists(path):
        return send_file(os.path.abspath(path), mimetype="audio/mpeg")
    return ("Not found", 404)


@app.route("/call/start", methods=["GET", "POST"])
def call_start():
    call_sid = request.values.get("CallSid", "unknown")
    opening  = request.values.get("opening", "Hi there! I'm calling to speak with you.")
    persona  = request.values.get("persona", "You are making a friendly phone call. Be concise, warm, and natural.")

    personas[call_sid]      = persona
    conversations[call_sid] = [{"role": "assistant", "content": opening}]

    audio_url = tts(opening)
    resp = VoiceResponse()
    gather = Gather(
        input="speech",
        action=f"{PUBLIC_URL}/call/respond",
        method="POST",
        speech_timeout="auto",
        language="en-US"
    )
    gather.play(audio_url)
    resp.append(gather)
    resp.redirect(f"{PUBLIC_URL}/call/start")
    return Response(str(resp), mimetype="text/xml")


@app.route("/call/respond", methods=["POST"])
def call_respond():
    call_sid  = request.values.get("CallSid", "unknown")
    user_said = request.values.get("SpeechResult", "").strip()

    if not user_said:
        resp = VoiceResponse()
        gather = Gather(input="speech", action=f"{PUBLIC_URL}/call/respond",
                        method="POST", speech_timeout="auto")
        gather.play(tts("Sorry, I didn't catch that — could you say that again?"))
        resp.append(gather)
        return Response(str(resp), mimetype="text/xml")

    print(f"👂  Heard: {user_said}")
    ai_reply  = gpt_reply(call_sid, user_said)
    audio_url = tts(ai_reply)

    ending = any(p in ai_reply.lower() for p in
                 ["thank you", "goodbye", "bye", "see you", "take care",
                  "look forward", "all set", "confirmed", "have a great"])

    resp = VoiceResponse()
    if ending:
        resp.play(audio_url)
        resp.hangup()
    else:
        gather = Gather(input="speech", action=f"{PUBLIC_URL}/call/respond",
                        method="POST", speech_timeout="auto", language="en-US")
        gather.play(audio_url)
        resp.append(gather)
    return Response(str(resp), mimetype="text/xml")


@app.route("/call/status", methods=["POST"])
def call_status():
    call_sid = request.values.get("CallSid", "unknown")
    status   = request.values.get("CallStatus", "")
    print(f"📵  Call ended: {status}")
    if status in ("completed", "busy", "no-answer", "failed"):
        send_summary(call_sid)
    return ("", 204)


if __name__ == "__main__":
    if not PUBLIC_URL:
        print("⚠️  Set CALLER_PUBLIC_URL (e.g. https://abc.loca.lt)")
    print(f"🚀  Phone caller server on port {PORT}")
    app.run(host="0.0.0.0", port=PORT, debug=False)
```

