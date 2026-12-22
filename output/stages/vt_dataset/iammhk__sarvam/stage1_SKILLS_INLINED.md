---
name: sarvam
description: Use Sarvam AI for Indian language Text-to-Speech (TTS), Speech-to-Text (STT), Translation, and Chat.
metadata: {"clawdbot":{"emoji":"🧘","requires":{"env":["SARVAM_API_KEY"],"bins":["skills/sarvam/.venv/Scripts/python.exe"]},"primaryEnv":"SARVAM_API_KEY","installNotes":"Requires SARVAM_API_KEY. Local script execution may require explicit pathing (e.g., .\\skills\\sarvam\\.venv\\Scripts\\python.exe) due to current shell environment."}}
---

# Sarvam AI Skill

This skill provides access to Sarvam AI's suite of Indian language models.

## Usage

### Text to Speech (TTS)

Generate speech from text in various Indian languages.

```bash
python skills/sarvam/scripts/sarvam_cli.py tts "Namaste, kaise hain aap?" --lang hi-IN --speaker meera --output hello.wav
```

**Parameters:**
- `text`: The text to speak.
- `--lang`: Language code (e.g., `hi-IN` for Hindi, `bn-IN` for Bengali, etc.).
- `--speaker`: Voice ID (e.g., `meera`, `pavithra`, `arvind`).
- `--output`: Output file path (default: `output.wav`).

### Speech to Text (STT)

Transcribe audio files.

```bash
python skills/sarvam/scripts/sarvam_cli.py stt path/to/audio.wav --model saaras:v3
```

**Parameters:**
- `file`: Path to the audio file (wav, mp3).
- `--model`: Model to use (default: `saaras:v3`).
- `--mode`: STT Mode: `transcribe` (default), `translate` (to English), `verbatim`, `translit`, `codemix`.

### Translation

Translate text between Indian languages and English.

```bash
python skills/sarvam/scripts/sarvam_cli.py translate "Hello, how are you?" --source en-IN --target hi-IN
```

**Parameters:**
- `text`: Text to translate.
- `--source`: Source language code.
- `--target`: Target language code.

### Chat

Interact with Sarvam's LLM (sarvam-2g).

```bash
python skills/sarvam/scripts/sarvam_cli.py chat "What is the capital of India?"
```

**Parameters:**
- `message`: User message.
- `--model`: Model to use (default: `sarvam-2g`).
- `--system`: Optional system prompt.

## Setup

1.  **Environment Variable:**
    Ensure your API key is set in `.env` (already done for this workspace):
    ```bash
    SARVAM_API_KEY="sk_..."
    ```

2.  **Virtual Environment:**
    The skill uses a local virtual environment at `skills/sarvam/.venv`.
    Dependencies (`requests`) are pre-installed here.

## Usage

Use the virtual environment's Python to run commands:

### Text to Speech (TTS)

```bash
skills/sarvam/.venv/bin/python skills/sarvam/scripts/sarvam_cli.py tts "Namaste, kaise hain aap?" --lang hi-IN --speaker meera --output hello.wav
```

### Speech to Text (STT)

```bash
skills/sarvam/.venv/bin/python skills/sarvam/scripts/sarvam_cli.py stt path/to/audio.wav --model saaras:v3
```

### Translation

```bash
skills/sarvam/.venv/bin/python skills/sarvam/scripts/sarvam_cli.py translate "Hello, how are you?" --source en-IN --target hi-IN
```

### Chat

```bash
skills/sarvam/.venv/bin/python skills/sarvam/scripts/sarvam_cli.py chat "What is the capital of India?"
```

## [Inlined Source Files]

### .clawhub/origin.json

```json
{
  "version": 1,
  "registry": "https://clawhub.ai",
  "slug": "sarvam",
  "installedVersion": "1.0.0",
  "installedAt": 1771157291560
}
```

### _meta.json

```json
{
  "owner": "iammhk",
  "slug": "sarvam",
  "displayName": "Sarvam AI",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771433954406,
    "commit": "https://github.com/openclaw/skills/commit/a3117cc3fdde9ed2fe52a6792b0059b07ae5e9f9"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771137117218,
      "commit": "https://github.com/openclaw/skills/commit/d0546aeca5139694fa3533b4bce1ba814a150d75"
    }
  ]
}
```

### scripts/sarvam_cli.py

```python
import os
import sys
import argparse
import requests
import json
import base64

# Set your API key here or in environment variable
API_KEY = os.environ.get("SARVAM_API_KEY")

if not API_KEY:
    print("Error: SARVAM_API_KEY environment variable not set.")
    sys.exit(1)

BASE_URL = "https://api.sarvam.ai"

def validate_filename(filepath, operation="read"):
    """Validates that a path is a simple filename and not attempting traversal."""
    normalized_path = os.path.normpath(filepath)
    
    # 1. Check for absolute path
    if os.path.isabs(normalized_path):
        print(f"Security Error: Absolute paths are not allowed for {operation}.")
        sys.exit(1)

    # 2. Check for traversal sequences (../)
    if ".." in normalized_path:
        print(f"Security Error: Path traversal sequences ('..') are not allowed for {operation}.")
        sys.exit(1)
        
    return filepath

def text_to_speech(text, target_language_code, speaker, output_file, model="bulbul:v3"):
    output_file = validate_filename(output_file, "write")
    url = f"{BASE_URL}/text-to-speech"
    headers = {
        "api-subscription-key": API_KEY,
        "Content-Type": "application/json"
    }
    payload = {
        "inputs": [text],
        "target_language_code": target_language_code,
        "speaker": speaker,
        "pace": 1.0,
        "speech_sample_rate": 8000,
        "enable_preprocessing": True,
        "model": model
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        
        audio_data = response.json()
        # The API returns base64 encoded audio in "audios" list
        if "audios" in audio_data and len(audio_data["audios"]) > 0:
            audio_bytes = base64.b64decode(audio_data["audios"][0])
            with open(output_file, "wb") as f:
                f.write(audio_bytes)
            print(f"Audio saved to {output_file}")
            print(f"MEDIA:{os.path.abspath(output_file)}")
        else:
             print("Error: No audio data received.")
             print(response.text)

    except requests.exceptions.RequestException as e:
        print(f"Error during TTS request: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(e.response.text)

def speech_to_text(audio_file, model="saaras:v3", mode="transcribe"): # Updated default model
    audio_file = validate_filename(audio_file, "read")
    url = f"{BASE_URL}/speech-to-text"
    headers = {
        "api-subscription-key": API_KEY,
    }
    
    # MIME type detection (basic)
    if audio_file.endswith(".wav"):
        mime_type = "audio/wav"
    elif audio_file.endswith(".mp3"):
        mime_type = "audio/mpeg"
    else:
        mime_type = "audio/wav" # Default
        
    try:
        with open(audio_file, "rb") as f:
            files = {
                "file": (os.path.basename(audio_file), f, mime_type)
            }
            data = {
                "model": model,
                "mode": mode
                 # "prompt": "" # Optional prompt
            }
            response = requests.post(url, headers=headers, files=files, data=data)
            response.raise_for_status()
            print(json.dumps(response.json(), indent=2))
            
    except requests.exceptions.RequestException as e:
        print(f"Error during STT request: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(e.response.text)
    except FileNotFoundError:
        print(f"Error: Audio file not found: {audio_file}")


def translate(text, source_lang, target_lang, speaker_gender="Male"):
    url = f"{BASE_URL}/translate"
    headers = {
        "api-subscription-key": API_KEY,
        "Content-Type": "application/json"
    }
    payload = {
        "input": text,
        "source_language_code": source_lang,
        "target_language_code": target_lang,
        "speaker_gender": speaker_gender,
        "mode": "formal", # formal/informal
        "model": "mayuri:v1"
    }

    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        print(json.dumps(response.json(), indent=2))

    except requests.exceptions.RequestException as e:
        print(f"Error during Translation request: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(e.response.text)

def chat_completion(message, model="sarvam-2g", system_prompt=None):
    url = "https://api.sarvam.ai/chat/completions"

    chat_headers = {
         "Authorization": f"Bearer {API_KEY}",
         "Content-Type": "application/json"
    }

    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    
    messages.append({"role": "user", "content": message})

    payload = {
        "model": model,
        "messages": messages,
        "max_tokens": 500,
        "temperature": 0.7
    }

    try:
        response = requests.post(url, json=payload, headers=chat_headers)
        response.raise_for_status()
        result = response.json()
        
        if "choices" in result and len(result["choices"]) > 0:
            content = result["choices"][0]["message"]["content"]
            print(content)
        else:
            print(json.dumps(result, indent=2))

    except requests.exceptions.RequestException as e:
        print(f"Error during Chat request: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(e.response.text)

def main():
    parser = argparse.ArgumentParser(description="Sarvam AI CLI")
    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # TTS Command
    tts_parser = subparsers.add_parser("tts", help="Text to Speech")
    tts_parser.add_argument("text", help="Text to convert to speech")
    tts_parser.add_argument("--lang", default="hi-IN", help="Target language code (e.g., hi-IN, bn-IN)")
    tts_parser.add_argument("--speaker", default="priya", help="Speaker voice (e.g., priya, amit, etc.)")
    tts_parser.add_argument("--model", default="bulbul:v3", help="Model (bulbul:v3)")
    tts_parser.add_argument("--output", "-o", default="output.wav", help="Output audio file path")

    # STT Command
    stt_parser = subparsers.add_parser("stt", help="Speech to Text")
    stt_parser.add_argument("file", help="Path to audio file")
    stt_parser.add_argument("--model", default="saaras:v3", help="Model to use (saaras:v3)") # Updated default
    stt_parser.add_argument("--mode", default="transcribe", choices=["transcribe", "translate", "verbatim", "translit", "codemix"], help="STT Mode") # Added mode

    # Translate Command
    trans_parser = subparsers.add_parser("translate", help="Translate text")
    trans_parser.add_argument("text", help="Text to translate")
    trans_parser.add_argument("--source", default="en-IN", help="Source language code")
    trans_parser.add_argument("--target", default="hi-IN", help="Target language code")

    # Chat Command
    chat_parser = subparsers.add_parser("chat", help="Chat Completion")
    chat_parser.add_argument("message", help="User message")
    chat_parser.add_argument("--model", default="sarvam-2g", help="Model (sarvam-2g)")
    chat_parser.add_argument("--system", help="System prompt (optional)")

    args = parser.parse_args()

    if args.command == "tts":
        text_to_speech(args.text, args.lang, args.speaker, args.output, args.model)
    elif args.command == "stt":
        speech_to_text(args.file, args.model, args.mode)
    elif args.command == "translate":
        translate(args.text, args.source, args.target)
    elif args.command == "chat":
        chat_completion(args.message, args.model, args.system)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
```

