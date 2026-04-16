---
name: gemini-stt
description: Transcribe audio files using Google's Gemini API or Vertex AI
metadata: {"clawdbot":{"emoji":"🎤","os":["linux","darwin"]}}
---

# Gemini Speech-to-Text Skill

Transcribe audio files using Google's Gemini API or Vertex AI. Default model is `gemini-2.0-flash-lite` for fastest transcription.

## Authentication (choose one)

### Option 1: Vertex AI with Application Default Credentials (Recommended)

```bash
gcloud auth application-default login
gcloud config set project YOUR_PROJECT_ID
```

The script will automatically detect and use ADC when available.

### Option 2: Direct Gemini API Key

Set `GEMINI_API_KEY` in environment (e.g., `~/.env` or `~/.clawdbot/.env`)

## Requirements

- Python 3.10+ (no external dependencies)
- Either GEMINI_API_KEY or gcloud CLI with ADC configured

## Supported Formats

- `.ogg` / `.opus` (Telegram voice messages)
- `.mp3`
- `.wav`
- `.m4a`

## Usage

```bash
# Auto-detect auth (tries ADC first, then GEMINI_API_KEY)
python ~/.claude/skills/gemini-stt/transcribe.py /path/to/audio.ogg

# Force Vertex AI
python ~/.claude/skills/gemini-stt/transcribe.py /path/to/audio.ogg --vertex

# With a specific model
python ~/.claude/skills/gemini-stt/transcribe.py /path/to/audio.ogg --model gemini-2.5-pro

# Vertex AI with specific project and region
python ~/.claude/skills/gemini-stt/transcribe.py /path/to/audio.ogg --vertex --project my-project --region us-central1

# With Clawdbot media
python ~/.claude/skills/gemini-stt/transcribe.py ~/.clawdbot/media/inbound/voice-message.ogg
```

## Options

| Option | Description |
|--------|-------------|
| `<audio_file>` | Path to the audio file (required) |
| `--model`, `-m` | Gemini model to use (default: `gemini-2.0-flash-lite`) |
| `--vertex`, `-v` | Force use of Vertex AI with ADC |
| `--project`, `-p` | GCP project ID (for Vertex, defaults to gcloud config) |
| `--region`, `-r` | GCP region (for Vertex, default: `us-central1`) |

## Supported Models

Any Gemini model that supports audio input can be used. Recommended models:

| Model | Notes |
|-------|-------|
| `gemini-2.0-flash-lite` | **Default.** Fastest transcription speed. |
| `gemini-2.0-flash` | Fast and cost-effective. |
| `gemini-2.5-flash-lite` | Lightweight 2.5 model. |
| `gemini-2.5-flash` | Balanced speed and quality. |
| `gemini-2.5-pro` | Higher quality, slower. |
| `gemini-3-flash-preview` | Latest flash model. |
| `gemini-3-pro-preview` | Latest pro model, best quality. |

See [Gemini API Models](https://ai.google.dev/gemini-api/docs/models) for the latest list.

## How It Works

1. Reads the audio file and base64 encodes it
2. Auto-detects authentication:
   - If ADC is available (gcloud), uses Vertex AI endpoint
   - Otherwise, uses GEMINI_API_KEY with direct Gemini API
3. Sends to the selected Gemini model with transcription prompt
4. Returns the transcribed text

## Example Integration

For Clawdbot voice message handling:

```bash
# Transcribe incoming voice message
TRANSCRIPT=$(python ~/.claude/skills/gemini-stt/transcribe.py "$AUDIO_PATH")
echo "User said: $TRANSCRIPT"
```

## Error Handling

The script exits with code 1 and prints to stderr on:
- No authentication available (neither ADC nor GEMINI_API_KEY)
- File not found
- API errors
- Missing GCP project (when using Vertex)

## Notes

- Uses Gemini 2.0 Flash Lite by default for fastest transcription
- No external Python dependencies (uses stdlib only)
- Automatically detects MIME type from file extension
- Prefers Vertex AI with ADC when available (no API key management needed)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "araa47",
  "slug": "gemini-stt",
  "displayName": "Gemini STT",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1768651581889,
    "commit": "https://github.com/clawdbot/skills/commit/5e2701cd3539395d6e2290dfeabc223874b370ee"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1768328310222,
      "commit": "https://github.com/clawdbot/skills/commit/56d5208ab9409d70af54df41788791ca957e9a3a"
    }
  ]
}
```

### transcribe.py

```python
#!/usr/bin/env python3
"""
Gemini-based Speech-to-Text transcription.

Supports two authentication methods:
1. GEMINI_API_KEY - Direct Gemini API access
2. Google Vertex AI - Using Application Default Credentials (ADC)

For Vertex AI, requires:
- gcloud auth application-default login
- GOOGLE_CLOUD_PROJECT or CLOUDSDK_CORE_PROJECT env var

Usage:
    python transcribe.py <audio_file> [--model MODEL] [--vertex] [--project PROJECT] [--region REGION]

Supports: audio/ogg (opus), audio/mp3, audio/wav, audio/m4a
"""

import argparse
import base64
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

DEFAULT_MODEL = "gemini-2.0-flash-lite"
DEFAULT_VERTEX_REGION = "us-central1"

SUPPORTED_EXTENSIONS = {
    ".ogg": "audio/ogg",
    ".opus": "audio/ogg",
    ".mp3": "audio/mpeg",
    ".wav": "audio/wav",
    ".m4a": "audio/mp4",
}


def get_mime_type(file_path: str) -> str:
    """Determine MIME type from file extension."""
    ext = os.path.splitext(file_path)[1].lower()
    return SUPPORTED_EXTENSIONS.get(ext, "audio/ogg")


def get_gcloud_access_token() -> str | None:
    """Get access token from gcloud CLI (Application Default Credentials)."""
    try:
        result = subprocess.run(
            ["gcloud", "auth", "print-access-token"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except (subprocess.SubprocessError, FileNotFoundError):
        pass
    return None


def get_gcloud_project() -> str | None:
    """Get project ID from gcloud config."""
    # Check env vars first
    for env_var in ["GOOGLE_CLOUD_PROJECT", "CLOUDSDK_CORE_PROJECT", "GCLOUD_PROJECT"]:
        project = os.environ.get(env_var)
        if project:
            return project
    
    # Fall back to gcloud config
    try:
        result = subprocess.run(
            ["gcloud", "config", "get-value", "project"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
    except (subprocess.SubprocessError, FileNotFoundError):
        pass
    return None


def transcribe_with_api_key(file_path: str, api_key: str, model: str) -> str:
    """Transcribe using direct Gemini API with API key."""
    with open(file_path, "rb") as f:
        audio_data = f.read()

    b64_data = base64.b64encode(audio_data).decode("utf-8")
    mime_type = get_mime_type(file_path)

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"

    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": "Transcribe this audio file exactly. Return only the transcription text, no preamble."
                    },
                    {"inline_data": {"mime_type": mime_type, "data": b64_data}},
                ]
            }
        ]
    }

    headers = {"Content-Type": "application/json"}
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode("utf-8"), headers=headers
    )

    with urllib.request.urlopen(req) as response:
        result = json.loads(response.read().decode("utf-8"))
        return result["candidates"][0]["content"]["parts"][0]["text"]


def transcribe_with_vertex(file_path: str, access_token: str, project: str, region: str, model: str) -> str:
    """Transcribe using Google Vertex AI with ADC."""
    with open(file_path, "rb") as f:
        audio_data = f.read()

    b64_data = base64.b64encode(audio_data).decode("utf-8")
    mime_type = get_mime_type(file_path)

    url = f"https://{region}-aiplatform.googleapis.com/v1/projects/{project}/locations/{region}/publishers/google/models/{model}:generateContent"

    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": "Transcribe this audio file exactly. Return only the transcription text, no preamble."
                    },
                    {"inline_data": {"mime_type": mime_type, "data": b64_data}},
                ]
            }
        ]
    }

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {access_token}",
    }
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode("utf-8"), headers=headers
    )

    with urllib.request.urlopen(req) as response:
        result = json.loads(response.read().decode("utf-8"))
        return result["candidates"][0]["content"]["parts"][0]["text"]


def transcribe(file_path: str, api_key: str | None = None, model: str = DEFAULT_MODEL,
               use_vertex: bool = False, project: str | None = None, region: str = DEFAULT_VERTEX_REGION) -> str:
    """
    Transcribe an audio file using Gemini API or Vertex AI.

    Args:
        file_path: Path to the audio file
        api_key: Gemini API key (optional if using Vertex)
        model: Gemini model to use
        use_vertex: Force use of Vertex AI
        project: GCP project ID (for Vertex)
        region: GCP region (for Vertex, default: us-central1)

    Returns:
        Transcribed text

    Raises:
        FileNotFoundError: If audio file doesn't exist
        RuntimeError: If API call fails
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Audio file not found: {file_path}")

    try:
        # If API key is provided and not forcing Vertex, use direct API
        if api_key and not use_vertex:
            return transcribe_with_api_key(file_path, api_key, model)
        
        # Try Vertex AI with ADC
        access_token = get_gcloud_access_token()
        if access_token:
            project = project or get_gcloud_project()
            if not project:
                raise RuntimeError("No GCP project configured. Set GOOGLE_CLOUD_PROJECT or run 'gcloud config set project PROJECT_ID'")
            return transcribe_with_vertex(file_path, access_token, project, region, model)
        
        # Fall back to API key if available
        if api_key:
            return transcribe_with_api_key(file_path, api_key, model)
        
        raise RuntimeError("No authentication available. Set GEMINI_API_KEY or run 'gcloud auth application-default login'")
        
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8")
        raise RuntimeError(f"HTTP Error {e.code}: {error_body}")
    except (KeyError, IndexError) as e:
        raise RuntimeError(f"Unexpected API response format: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="Transcribe audio files using Google's Gemini API or Vertex AI"
    )
    parser.add_argument("audio_file", help="Path to the audio file to transcribe")
    parser.add_argument(
        "--model",
        "-m",
        default=DEFAULT_MODEL,
        help=f"Gemini model to use (default: {DEFAULT_MODEL})",
    )
    parser.add_argument(
        "--vertex",
        "-v",
        action="store_true",
        help="Force use of Vertex AI (uses ADC)",
    )
    parser.add_argument(
        "--project",
        "-p",
        help="GCP project ID (for Vertex AI, defaults to gcloud config)",
    )
    parser.add_argument(
        "--region",
        "-r",
        default=DEFAULT_VERTEX_REGION,
        help=f"GCP region (for Vertex AI, default: {DEFAULT_VERTEX_REGION})",
    )
    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY")
    
    # If no API key and not forcing vertex, auto-detect
    if not api_key and not args.vertex:
        # Check if ADC is available
        if get_gcloud_access_token():
            args.vertex = True
        else:
            print("Error: No authentication available.", file=sys.stderr)
            print("  Option 1: Set GEMINI_API_KEY environment variable", file=sys.stderr)
            print("  Option 2: Run 'gcloud auth application-default login' for Vertex AI", file=sys.stderr)
            sys.exit(1)

    try:
        text = transcribe(
            args.audio_file,
            api_key=api_key,
            model=args.model,
            use_vertex=args.vertex,
            project=args.project,
            region=args.region,
        )
        print(text)
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

