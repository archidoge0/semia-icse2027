---
name: chichi-speech
description: A RESTful service for high-quality text-to-speech using Qwen3 and specialized voice cloning. Optimized for reusing a specific voice prompt to avoid re-computation.
---

# Chichi Speech Service

This skill provides a FastAPI-based REST service for Qwen3 TTS, specifically configured for reusing a high-quality reference audio prompt for efficient and consistent voice cloning. This service is packaged as an installable CLI.

## Installation

Prerequisites: `python >= 3.10`.

```bash
pip install -e .
```

## Usage

### 1. Start the Service

The service runs on port **9090** by default.

```bash
# Start the server (runs in foreground, use & for background or a separate terminal)
# Optional: Uudate to your own reference audio and text for voice cloning
chichi-speech --port 9090 --host 127.0.0.1 --ref-audio "https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/clone_2.wav" --ref-text "Okay. Yeah. I resent you. I love you. I respect you. But you know what? You blew it! And thanks to you."
```

### 2. Verify Service is Running
Check the health/docs:
```bash
curl http://localhost:9090/docs
```

### 3. Generate Speech

Use cURL:
```bash
curl -X POST "http://localhost:9090/synthesize" \
     -H "Content-Type: application/json" \
     -d '{
           "text": "Nice to meet you",
           "language": "English"
         }' \
     --output output/nice_to_meet.wav
```

## Functionality

-   **Endpoint**: `POST /synthesize`
-   **Default Port**: 9090
-   **Voice Cloning**: Uses a pre-computed voice prompt from reference files to ensure the cloned voice is consistent and generation is fast.

## Requirements

-   Python 3.10+
-   `qwen-tts` (Qwen3 model library)
-   Access to a reference audio file for voice cloning.
    -   By default, it uses public sample audio from Qwen3.
    -   **CRITICAL**: You can provide your own reference audio using the `--ref-audio` and `--ref-text` flags.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hudeven",
  "slug": "chichi-speech",
  "displayName": "chichi-speech (local text-to-speech service with Qwen3-TTS model)",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770357202215,
    "commit": "https://github.com/openclaw/skills/commit/91fd9998b2edf0dff12401060ebd33346e97382e"
  },
  "history": []
}
```

### pyproject.toml

```toml
[project]
name = "chichi-speech"
version = "0.1.1"
description = "Qwen3 TTS Service with Voice Cloning"
readme = "README.md"
requires-python = ">=3.10"
dependencies = [
    "fastapi",
    "uvicorn",
    "requests",
    "torch",
    "soundfile",
    "pydantic",
    "qwen-tts",
    "numba>=0.59.0",
]

[project.optional-dependencies]
dev = [
    "pytest",
    "httpx",
    "build",
    "twine",
]

[project.scripts]
chichi-speech = "chichi_speech.server:main"
chichi-speech-client = "chichi_speech.client:main"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

### src/chichi_speech/__init__.py

```python
```

### src/chichi_speech/client.py

```python

import argparse
import requests
import sys
import os

def main():
    parser = argparse.ArgumentParser(description="Client for Qwen3 TTS Service")
    parser.add_argument("text", help="Text to synthesize")
    parser.add_argument("-l", "--language", default="Chinese", help="Language code (default: Chinese)")
    parser.add_argument("-o", "--output", default="output.wav", help="Output WAV file path")
    parser.add_argument("--url", default="http://localhost:9090", help="Service URL (default: http://localhost:9090)")
    
    args = parser.parse_args()
    
    endpoint = f"{args.url.rstrip('/')}/synthesize"
    payload = {
        "text": args.text,
        "language": args.language
    }
    
    print(f"Sending request to {endpoint}...")
    try:
        response = requests.post(endpoint, json=payload, stream=True)
        response.raise_for_status()
        
        with open(args.output, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        print(f"Success! Audio saved to: {os.path.abspath(args.output)}")
        
    except requests.exceptions.ConnectionError:
        print(f"Error: Could not connect to service at {args.url}. Is the server running?")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### src/chichi_speech/server.py

```python
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import torch
import soundfile as sf
import io
from qwen_tts import Qwen3TTSModel

# Initialize FastAPI app
app = FastAPI(title="ChiChi Speech Service")

# Global variables
model = None
VOICE_PROMPT = None

# Hardcoded reference constants for voice cloning
REF_AUDIO = "https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/clone_2.wav"
REF_TEXT = "Okay. Yeah. I resent you. I love you. I respect you. But you know what? You blew it! And thanks to you."

@app.on_event("startup")
async def startup_event():
    global model, VOICE_PROMPT
    print("Loading Qwen3 TTS Model...")
    # Initialize the model
    # Using the same parameters as voice_clone_basic.py
    model = Qwen3TTSModel.from_pretrained(
        "Qwen/Qwen3-TTS-12Hz-1.7B-Base",
        device_map="mps",
        dtype=torch.float32,
    )
    
    print("Creating Voice Clone Prompt...")
    # Pre-compute the prompt using the hardcoded reference audio and text
    # This corresponds to: prompt_items = tts.create_voice_clone_prompt(...)
    # We default x_vector_only_mode to False as the variable 'xvec_only' 
    # from the snippet is unknown, and typically such flags are optional.
    VOICE_PROMPT = model.create_voice_clone_prompt(
        ref_audio=REF_AUDIO,
        ref_text=REF_TEXT,
        # x_vector_only_mode=False
    )
    print("Service Ready.")

class SynthesisRequest(BaseModel):
    text: str
    language: str = "Chinese"

@app.post("/synthesize")
async def synthesize(request: SynthesisRequest):
    """
    Synthesize speech using the pre-loaded voice clone prompt.
    """
    if not model or VOICE_PROMPT is None:
        raise HTTPException(status_code=503, detail="Service not initialized")

    try:
        # Generate the voice clone
        # corresponding to: return tts.generate_voice_clone(...)
        wavs, sr = model.generate_voice_clone(
            text=request.text,
            language=request.language,
            voice_clone_prompt=VOICE_PROMPT,
        )
        
        # wavs[0] is the audio data. Ensure it's a numpy array for soundfile.
        audio_data = wavs[0]
        if hasattr(audio_data, "cpu"):
             audio_data = audio_data.cpu().float().numpy()
             
        # Write to an in-memory buffer
        buffer = io.BytesIO()
        sf.write(buffer, audio_data, sr, format='WAV')
        buffer.seek(0)
        
        return StreamingResponse(buffer, media_type="audio/wav")
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

def main():
    import argparse
    import os
    
    parser = argparse.ArgumentParser(description="Qwen3 TTS Service")
    parser.add_argument("--port", type=int, default=9090, help="Service port (default: 9090)")
    parser.add_argument("--host", type=str, default="0.0.0.0", help="Service host (default: 0.0.0.0)")
    parser.add_argument("--ref-audio", type=str, nargs="+", help="Path(s) to reference audio file(s) for voice cloning")
    parser.add_argument("--ref-text", type=str, nargs="+", help="Reference text content(s) corresponding to the audio")

    args = parser.parse_args()

    # Environment variable overrides
    if "PORT" in os.environ:
        args.port = int(os.environ["PORT"])

    # Update global configuration if arguments specific
    global REF_AUDIO, REF_TEXT
    if args.ref_audio:
        REF_AUDIO = args.ref_audio
    if args.ref_text:
        REF_TEXT = args.ref_text

    print(f"Starting server on {args.host}:{args.port}")
    if args.ref_audio:
        print(f"Overriding reference audio: {args.ref_audio}")

    # Run the server
    uvicorn.run(app, host=args.host, port=args.port)

if __name__ == "__main__":
    main()
```

