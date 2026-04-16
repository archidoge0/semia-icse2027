---
name: voice-agent
display-name: AI Voice Agent Backend
version: 1.1.0
description: Local Voice Input/Output for Agents using the AI Voice Agent API.
author: trevisanricardo
homepage: https://github.com/ricardotrevisan/ai-conversational-skill
user-invocable: true
disable-model-invocation: false
---

# Voice Agent

This skill allows you to speak and listen to the user using a local Voice Agent API.
It is client-only and does not start containers or services.
It uses **local Whisper** for Speech-to-Text transcription and **AWS Polly** for Text-to-Speech generation.

## Prerequisite
Requires a running backend API at `http://localhost:8000`.
Backend setup instructions are in this repository:
- `README.md`
- `walkthrough.md`
- `DOCKER_README.md`

## Behavior Guidelines
-   **Audio First**: When the user communicates via audio (files), your PRIMARY mode of response is **Audio File**.
-   **Silent Delivery**: When sending an audio response, **DO NOT** send a text explanation like "I sent an audio". Just send the audio file.
-   **Workflow**:
    1.  User sends audio.
    2.  Use `transcribe` to read it.
    3.  You think of a response.
    4.  Use `synthesize` to generate the audio file.
    5.  You send the file.
    6.  **STOP**. Do not add text commentary.
-   **Failure Handling**: If `health` fails or connection errors occur, do not attempt service management from this skill. Ask the user to start or fix the backend using the repository docs.

## Tools

### Transcribe File
To transcribe an audio file with **local Whisper STT**, run the client script with the `transcribe` command.

```bash
python3 {baseDir}/scripts/client.py transcribe "/path/to/audio/file.ogg"
```

### Synthesize to File
To generate audio from text with **AWS Polly TTS** and save it to a file, run the client script with the `synthesize` command.

```bash
python3 {baseDir}/scripts/client.py synthesize "Text to speak" --output "/path/to/output.mp3"
```

### Health Check
To check if the voice agent API is running and healthy:

```bash
python3 {baseDir}/scripts/client.py health
```

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## [1.1.0] - 2026-02-12
### Changed
- Backend architecture now uses shared runtime services (`voice_runtime.py`) across API and local loop.
- API startup now owns runtime initialization through lifespan hooks.
- Added baseline API test scaffolding under `tests/`.

## [1.0.2] - 2026-02-12
### Changed
- Converted the skill to client-only operation; removed service startup from `SKILL.md`.
- Removed `scripts/start.sh` from the skill package path.
- Updated skill instructions to require a separately managed backend at `http://localhost:8000`.
- Cleaned `client.py` by removing dead multipart/experimental code.

## [1.0.0] - 2026-01-28
### Added
- Initial release of the Voice Agent Skill.
- Client script (`client.py`) with `transcribe`, `synthesize`, and `health` commands.
- Zero-dependency architecture using standard library `urllib`.
- Dockerized backend support (`ai-voice-backend` image).

### Changed
- Refactored `client.py` to remove live audio tools (`speak`/`listen`) in favor of a pure file-based file I/O interface for better compatibility with messaging platforms (WhatsApp/Telegram).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ricardotrevisan",
  "slug": "voice-agent",
  "displayName": "Voice Agent",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770938488331,
    "commit": "https://github.com/openclaw/skills/commit/4c823574e55aa39949822822202728e8141502f1"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1769888961682,
      "commit": "https://github.com/clawdbot/skills/commit/c710ee5645aaa2aafff7e4b45a2d529662d6e799"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769629143632,
      "commit": "https://github.com/clawdbot/skills/commit/218708baf652fe3bc266f7fe6b2018928f210a6d"
    }
  ]
}
```

### scripts/client.py

```python
import argparse
import sys
import json
import os
import urllib.request
import urllib.error
import uuid

API_URL = "http://localhost:8000"

def check_health():
    try:
        with urllib.request.urlopen(f"{API_URL}/health", timeout=2) as response:
            if response.status == 200:
                data = json.loads(response.read().decode())
                print(f"✅ Voice Agent API is UP ({data})")
                return True
            else:
                print(f"❌ Voice Agent API returned status {response.status}")
                return False
    except urllib.error.URLError:
        print("❌ Could not connect to Voice Agent API (localhost:8000). Is the Docker container running?")
        print("Ensure your Voice Agent backend service is running and reachable.")
        return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False

# --- LIVE TOOLS REMOVED ---


# --- FILE TOOLS (Zero Dependency) ---

def transcribe(filename):
    if not os.path.exists(filename):
        print(f"❌ File not found: {filename}")
        return

    try:
        print(f"📤 Transcribing {filename}...")
        
        # Multipart upload using standard library
        boundary = uuid.uuid4().hex
        headers = {'Content-Type': f'multipart/form-data; boundary={boundary}'}

        data = b''
        data += f'--{boundary}\r\n'.encode()
        data += f'Content-Disposition: form-data; name="file"; filename="{os.path.basename(filename)}"\r\n'.encode()
        data += b'Content-Type: application/octet-stream\r\n\r\n'
        with open(filename, 'rb') as f:
            data += f.read()
        data += f'\r\n--{boundary}--\r\n'.encode()

        req = urllib.request.Request(f"{API_URL}/transcribe", data=data, headers=headers)
        
        with urllib.request.urlopen(req) as response:
            if response.status == 200:
                resp_data = json.loads(response.read().decode())
                text = resp_data.get("text", "")
                print(f"📝 Transcription: \"{text}\"")
            else:
                print(f"❌ API Error: {response.read().decode()}")

    except Exception as e:
        print(f"❌ Error transcribing: {e}")

def synthesize(text, output_file):
    if not text:
        print("❌ No text provided.")
        return

    try:
        # Determine format from extension
        ext = os.path.splitext(output_file)[1].lower()
        fmt = "mp3"
        if ext == ".wav":
            fmt = "pcm"
        elif ext == ".ogg":
            # Force MP3 for OGG files to ensure WhatsApp mobile compatibility
            fmt = "mp3"
        elif ext == ".mp3":
            fmt = "mp3"
        
        print(f"🗣️  Synthesizing to {output_file} (format: {fmt})...")
        
        headers = {'Content-Type': 'application/json'}
        data = json.dumps({"text": text, "format": fmt}).encode('utf-8')
        req = urllib.request.Request(f"{API_URL}/tts", data=data, headers=headers)
        
        with urllib.request.urlopen(req) as response:
            with open(output_file, 'wb') as f:
                # Read safely
                while True:
                    chunk = response.read(8192)
                    if not chunk:
                        break
                    f.write(chunk)
                
        print(f"✅ Audio saved to {output_file}")

    except Exception as e:
        print(f"❌ Error synthesizing: {e}")

def main():
    parser = argparse.ArgumentParser(description="Voice Agent Skill Client")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    subparsers.add_parser("health", help="Check API health")
    
    transcribe_parser = subparsers.add_parser("transcribe", help="Transcribe audio file")
    transcribe_parser.add_argument("file", type=str, help="Path to audio file")
    
    synth_parser = subparsers.add_parser("synthesize", help="Synthesize text to file")
    synth_parser.add_argument("text", type=str, help="Text to speak")
    synth_parser.add_argument("--output", "-o", type=str, required=True, help="Output audio file path")
    
    args = parser.parse_args()
    
    # Simple direct calls
    if args.command == "health":
        if not check_health():
            sys.exit(1)
    elif args.command == "transcribe":
        transcribe(args.file)
    elif args.command == "synthesize":
        synthesize(args.text, args.output)

if __name__ == "__main__":
    main()
```

